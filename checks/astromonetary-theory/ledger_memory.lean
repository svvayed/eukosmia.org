/-
Astromonetary Theory, section 12 and Appendix A: "Dead money has to be remembered".

n holdings have been handed out, and their owners may fall silent. Some holdings are spent later on, any of them.
An owner who comes back brings only what he had when he was paid. So whether he is paid out depends on nothing else than
  * which holding it is (i), and
  * everything that all who stayed awake still remember, together (m).
Nothing is assumed about how the ledger is built, who remembers what, or which cryptography it uses.
The bound is known for blockchains, in a more general form: M. Christ and J. Bonneau (2023), "Limits on revocable proof systems,
with implications for stateless blockchains". Here it counts what everybody keeps, and not only what the ledger itself stores.
-/
import Mathlib

open Finset Classical

variable {n : ℕ} {M : Type*} [Fintype M]

/-- `right mem pays A`: after exactly the holdings in `A` have been spent, everybody who comes back is treated rightly:
    whoever has not spent his holding is paid, and whoever has spent it is not paid again. -/
def right (mem : Finset (Fin n) → M) (pays : M → Fin n → Prop) (A : Finset (Fin n)) : Prop :=
  ∀ i, pays (mem A) i ↔ i ∉ A

omit [Fintype M] in
/-- Two histories that leave the same memory cannot both be treated rightly, unless they are the same. -/
theorem same_memory_same_history (mem : Finset (Fin n) → M) (pays : M → Fin n → Prop) {A B : Finset (Fin n)}
    (hA : right mem pays A) (hB : right mem pays B) (h : mem A = mem B) : A = B := by
  ext i
  have a := hA i
  have b := hB i
  rw [h] at a
  exact not_iff_not.mp (a.symm.trans b)

/-- **At most as many histories can be treated rightly as there are states of memory.** -/
theorem right_histories_le_memories (mem : Finset (Fin n) → M) (pays : M → Fin n → Prop) :
    (univ.filter (right mem pays)).card ≤ Fintype.card M := by
  have : (univ.filter (right mem pays)).card ≤ (univ : Finset M).card :=
    card_le_card_of_injOn mem (fun _ _ => mem_univ _) (by
      intro A hA B hB h
      exact same_memory_same_history mem pays (by simpa using hA) (by simpa using hB) h)
  simpa using this

/-- With `b` bits of memory, at most `2^b` of the `2^n` histories are treated rightly. -/
theorem with_b_bits {b : ℕ} (mem : Finset (Fin n) → (Fin b → Bool)) (pays : (Fin b → Bool) → Fin n → Prop) :
    (univ.filter (right mem pays)).card ≤ 2 ^ b := by
  simpa using right_histories_le_memories mem pays

/-- **A ledger that treats everybody rightly, whatever has been spent, needs a bit for every holding.** -/
theorem one_bit_each {b : ℕ} (mem : Finset (Fin n) → (Fin b → Bool)) (pays : (Fin b → Bool) → Fin n → Prop)
    (h : ∀ A, right mem pays A) : n ≤ b := by
  have h1 : (univ.filter (right mem pays)).card = 2 ^ n := by
    rw [filter_true_of_mem (fun A _ => h A)]; simp
  have h2 := with_b_bits mem pays
  rw [h1] at h2
  exact (Nat.pow_le_pow_iff_right (by norm_num)).mp h2

/-- **If only `d` of the `n` holdings are still unspent** (dead, asleep or awake: nobody can tell), and it is not known
    beforehand which, the memory needs at least `n.choose d` states. -/
theorem dead_among_spent {d : ℕ} (mem : Finset (Fin n) → M) (pays : M → Fin n → Prop)
    (h : ∀ A, (Aᶜ).card = d → right mem pays A) : n.choose d ≤ Fintype.card M := by
  have h1 : (univ.filter fun A : Finset (Fin n) => (Aᶜ).card = d).card = n.choose d := by
    have : (univ.filter fun A : Finset (Fin n) => (Aᶜ).card = d) = (powersetCard d univ).image compl := by
      ext A; simp only [mem_filter, mem_univ, true_and, mem_image, mem_powersetCard, subset_univ]
      constructor
      · intro hA; exact ⟨Aᶜ, hA, compl_compl A⟩
      · rintro ⟨B, hB, rfl⟩; simpa using hB
    rw [this, card_image_of_injective _ compl_injective, card_powersetCard]; simp
  rw [← h1]
  exact (card_le_card (fun A hA => by simp at hA ⊢; exact h A hA)).trans (right_histories_le_memories mem pays)

/-- **No amount of memory is enough forever.** However many bits `b` there are, `b + 1` holdings are too many. -/
theorem never_enough (b : ℕ) (mem : Finset (Fin (b + 1)) → (Fin b → Bool)) (pays : (Fin b → Bool) → Fin (b + 1) → Prop) :
    ∃ A, ¬ right mem pays A := by
  by_contra h
  push Not at h
  exact absurd (one_bit_each mem pays h) (by omega)

#print axioms one_bit_each
#print axioms dead_among_spent
#print axioms never_enough
