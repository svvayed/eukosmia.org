import Mathlib

/-!
One purse, any number of copies of its owner.

Every payment out of the purse spends the purse as it stood at some moment: the coin that the last payment left behind. So a payment names a
*state* of the purse, and the ledger takes it only if nobody has paid out of the purse since. In the ledger, the payment number `i` has
therefore spent state number `i` (`fits`).

A wallet is *careful* if it looks before it pays: it pays a bill out of state `n` only if none of the payments that led up to state `n` was for
that bill (`careful`). It need not know what other copies are doing, or whether there are any, and it may have forgotten everything else.

Then no bill is ever paid twice, whatever the copies do, however late their payments arrive, and however old the backups are that they
started from. The proof is short, and that is the point: whoever pays out of the newest state has read everything that came before it.
-/

structure Payment (Bill : Type) where
  bill  : Bill
  state : ℕ          -- the state of the purse that it spends

variable {Bill : Type}

/-- The ledger takes a payment only if it spends the purse as it stands. -/
def fits (ledger : List (Payment Bill)) : Prop :=
  ∀ i (h : i < ledger.length), (ledger[i]).state = i

/-- Whoever sent a payment had looked at everything that led up to the state that it spends, and had not found the bill there. -/
def careful (ledger : List (Payment Bill)) : Prop :=
  ∀ i (h : i < ledger.length), ∀ j (h' : j < ledger.length), j < (ledger[i]).state → (ledger[j]).bill ≠ (ledger[i]).bill

theorem no_bill_twice (ledger : List (Payment Bill)) (hf : fits ledger) (hc : careful ledger) :
    (ledger.map Payment.bill).Nodup := by
  rw [List.nodup_iff_pairwise_ne, List.pairwise_map, List.pairwise_iff_getElem]
  intro i j hi hj hij
  exact hc j hj i hi (by rw [hf j hj]; exact hij)

/-- Several purses do as well, as long as the same bill always comes out of the same one: `which` says out of which. No bill is paid twice
out of one purse, and none is paid out of two. (Whoever has been paid out of a purse can follow it from payment to payment, so an owner who
minds that can keep several.) -/
theorem several_purses {Purse : Type} (which : Bill → Purse) (ledger : Purse → List (Payment Bill))
    (hf : ∀ p, fits (ledger p)) (hc : ∀ p, careful (ledger p)) (hw : ∀ p, ∀ x ∈ ledger p, which x.bill = p) :
    (∀ p, ((ledger p).map Payment.bill).Nodup) ∧
      ∀ p q, p ≠ q → List.Disjoint ((ledger p).map Payment.bill) ((ledger q).map Payment.bill) := by
  refine ⟨fun p => no_bill_twice (ledger p) (hf p) (hc p), fun p q hpq b hp hq => hpq ?_⟩
  obtain ⟨x, hx, rfl⟩ := List.mem_map.mp hp
  obtain ⟨y, hy, hxy⟩ := List.mem_map.mp hq
  rw [← hw p x hx, ← hw q y hy, hxy]

/-- Looking alone is not enough: two payments that spend different coins can both be careful, and pay the same bill. -/
theorem looking_alone_is_not_enough :
    ∃ ledger : List (Payment Unit), careful ledger ∧ ¬ (ledger.map Payment.bill).Nodup :=
  ⟨[⟨(), 0⟩, ⟨(), 0⟩], by
    intro i hi j hj h
    have : ∀ k (hk : k < 2), (([⟨(), 0⟩, ⟨(), 0⟩] : List (Payment Unit))[k]'hk).state = 0 := by
      intro k hk; interval_cases k <;> rfl
    rw [this i hi] at h; exact absurd h (Nat.not_lt_zero j), by decide⟩

/-- One purse alone is not enough either: a copy that has forgotten a payment and does not look pays it again, out of the newest state. -/
theorem one_purse_alone_is_not_enough :
    ∃ ledger : List (Payment Unit), fits ledger ∧ ¬ (ledger.map Payment.bill).Nodup :=
  ⟨[⟨(), 0⟩, ⟨(), 1⟩], by
    intro i hi
    have hi' : i < 2 := hi
    interval_cases i <;> rfl, by decide⟩

#print axioms no_bill_twice
#print axioms several_purses
#print axioms looking_alone_is_not_enough
#print axioms one_purse_alone_is_not_enough
