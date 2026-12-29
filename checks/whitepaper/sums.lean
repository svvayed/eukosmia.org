import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic

/-!
# When does a message from another world have to wait?

(Eukosmia Specification, draft 0.1: rules 2.4 and 9.2 to 9.4, and in Part 7 *The heartbeat* and *No gift can get lost on the way*.)

*Home* keeps a box for each other world. Whatever goes there, goes into the box, and whatever a world gives away, to home or straight to another world, comes out of its box as soon as home hears of it.
A world doesn't name single gifts. Its message says how much it has *ever* given to each of the others, up to a block of its own. And news takes time, so home may hear of a gift long after the receiver has passed it on. Can a box then look empty, though everybody was honest? And when does a message have to wait for others?

**The results.**

* `if_it_cannot_pay_something_is_missing`  only if the box can't pay for all that's new in it. Then a message is missing on which this one builds. So nobody ever has to wait while his box can pay
* `together_they_are_paid_in_full`         messages that come in together count together. If each of them builds only on what's here already or on one of the others, no box ends up short, whatever has counted before, and in whatever order
* `one_day_fits_together`                  nobody has to arrange anything for that. If each world speaks of its last block that didn't know anything of ours after some block `d`, all their messages fit together, near or far
* the two examples after that show that both halves of the rule are needed: if a message counts although the box can't pay and something is missing, two honest worlds are enough for a box that owes a coin. And if messages can't come in together, two honest worlds that pass the same coin back and forth are enough to wait for each other forever

**What it takes for granted** is written down in `Books`: each ledger passes on no more than it has received, by what it has read of the others itself, and whoever reads a block also learns what it knew of ours. Nothing decays here. (If something has decayed in a box, or if a ledger breaks its own rules, the box may well hold too little. Then its receivers share what there is.)

To run it: put it into a project with Mathlib (for Lean 4.34.0), and type `lake env lean sums.lean`. It ends with a list of the axioms used.
Written by Claude, a model made by Anthropic (December 2026). A computer has checked it, and no person yet.
-/

open Finset

namespace Sums

variable {W F : Type*} [Fintype W] [AddCommGroup F] [PartialOrder F]

/-- The books of all ledgers. `W` are the worlds other than home, and a world's blocks are counted 0, 1, 2, ... -/
structure Books (W F : Type*) [Fintype W] [AddCommGroup F] [PartialOrder F] where
  /-- all that home has ever put into the box of `n`, up to home's block `t` -/
  into : W → ℕ → F
  /-- all that `n` has ever given to home, up to its own block `h` -/
  home : W → ℕ → F
  /-- all that `n` has ever given straight to `m`, up to its own block `h` -/
  out : W → W → ℕ → F
  /-- the newest block of home's that `n` knows in its block `h` -/
  knows : W → ℕ → ℕ
  /-- the newest block of `m` that `n` has read by its own block `h` -/
  read : W → W → ℕ → ℕ
  /-- sums over all time never shrink -/
  into_mono : ∀ n, Monotone (into n)
  out_mono : ∀ n m, Monotone (out n m)
  /-- nobody gives to himself -/
  self : ∀ n h, out n n h = 0
  /-- **Each ledger passes on no more than it has received,** by what it has read of home's and of the others' blocks. -/
  honest : ∀ n h, home n h + ∑ m, out n m h ≤ into n (knows n h) + ∑ m, out m n (read n m h)
  /-- Whoever reads a block of `m` also learns which of home's blocks it knew. -/
  through : ∀ n m h, m ≠ n → knows m (read n m h) ≤ knows n h

/-- What lies in the box of `n` at home's block `t`, if `H m` is the newest block of each world `m` up to which its sums have counted here. If it's less than 0, the box owes something. -/
def Books.box (b : Books W F) (t : ℕ) (H : W → ℕ) (n : W) : F := b.into n t + ∑ m, b.out m n (H m) - (b.home n (H n) + ∑ m, b.out n m (H n))

/-- What's new in a message of `n` that names its block `h`: all that it has given away since the last one that counted, to home and to all others together. -/
def Books.fresh (b : Books W F) (H : W → ℕ) (n : W) (h : ℕ) : F := (b.home n h + ∑ m, b.out n m h) - (b.home n (H n) + ∑ m, b.out n m (H n))

/-- What a ledger has given away by its block `h` is never more than home has put into its box by now and all that others have given it, if the blocks of theirs that count here are at least as new as the ones that it had read. (`past`: whatever a world knew of home's is in the past here, and it always is.) -/
theorem covered [IsOrderedAddMonoid F] (b : Books W F) {t h : ℕ} {H : W → ℕ} {n : W} (past : b.knows n h ≤ t) (here : ∀ m, m ≠ n → b.read n m h ≤ H m) :
    b.home n h + ∑ m, b.out n m h ≤ b.into n t + ∑ m, b.out m n (H m) := by
  refine (b.honest n h).trans (add_le_add (b.into_mono n past) (sum_le_sum fun m _ => ?_))
  by_cases e : m = n
  · subst e; rw [b.self, b.self]
  · exact b.out_mono m n (here m e)

/-- **If a box can't pay, something is missing.** Say that what's new in a message of `n` isn't covered by what lies in its box. Then `n` had read a block of some other world that is newer than whatever of that world has counted here. -/
theorem if_it_cannot_pay_something_is_missing [IsOrderedAddMonoid F] (b : Books W F) {t h : ℕ} {H : W → ℕ} {n : W} (past : b.knows n h ≤ t) (short : ¬ b.fresh H n h ≤ b.box t H n) : ∃ m, m ≠ n ∧ H m < b.read n m h := by
  by_contra none
  push Not at none
  exact short (sub_le_sub_right (covered b past none) _)

/-- **Messages that come in together are paid in full.** `c m` is the block of `m` that is named in this set of messages (0, or any old block, if there's none of `m` in it). Say that each new one builds only on what's here already or on one of the others (`closed`). If no box owed anything before, none owes anything once all of them have been booked. -/
theorem together_they_are_paid_in_full [IsOrderedAddMonoid F] (b : Books W F) {t : ℕ} {H c : W → ℕ} (past : ∀ m, H m < c m → b.knows m (c m) ≤ t)
    (closed : ∀ m k, H m < c m → k ≠ m → b.read m k (c m) ≤ max (H k) (c k)) (fine : ∀ m, 0 ≤ b.box t H m) : ∀ m, 0 ≤ b.box t (fun k => max (H k) (c k)) m := by
  intro m
  unfold Books.box
  rw [sub_nonneg]
  rcases lt_or_ge (H m) (c m) with new | old
  · simp only [max_eq_right new.le]
    exact covered b (H := fun k => max (H k) (c k)) (past m new) (fun k ne => closed m k new ne)
  · simp only [max_eq_left old]
    have h1 := fine m
    unfold Books.box at h1
    rw [sub_nonneg] at h1
    exact h1.trans (add_le_add le_rfl (sum_le_sum fun k _ => b.out_mono k m (le_max_left _ _)))

/-- **The messages of one day always fit together.** Let each world speak of its last block that didn't know anything of ours after our block `d`. Then each message builds only on blocks that are covered by the others', however near or far the worlds are, and however often they hear from each other. -/
theorem one_day_fits_together (b : Books W F) {d : ℕ} {c : W → ℕ} (knew : ∀ n, b.knows n (c n) ≤ d) (last : ∀ n h, b.knows n h ≤ d → h ≤ c n) : ∀ m k, k ≠ m → b.read m k (c m) ≤ c k :=
  fun m k ne => last k _ ((b.through m k (c m) ne).trans (knew m))

/-- Two honest worlds, `true` and `false`, and one coin, which home has put into the box of `false`. In its block 1, `false` gives it to `true`. In its block 2, `true` gives it back. In its block 3, `false` gives it to `true` again, and in its block 4, `true` gives it home. Each of them has read what the other one did just before. -/
def coin : Books Bool ℤ where
  into n _ := if n then 0 else 1
  home n h := if n = true ∧ 4 ≤ h then 1 else 0
  out n m h := if n = false ∧ m = true then (if 3 ≤ h then 2 else if 1 ≤ h then 1 else 0) else if n = true ∧ m = false ∧ 2 ≤ h then 1 else 0
  knows _ _ := 0
  read n _ h := if n then (if 4 ≤ h then 3 else if 2 ≤ h then 1 else 0) else (if 3 ≤ h then 2 else 0)
  into_mono _ := monotone_const
  out_mono n m x y hxy := by cases n <;> cases m <;> simp <;> split_ifs <;> omega
  self n h := by cases n <;> simp
  honest n h := by
    rw [Fintype.sum_bool, Fintype.sum_bool]
    cases n <;> simp <;> split_ifs <;> simp_all
  through _ _ _ _ := le_refl _

/-- **A message that counts too early.** If the message of `true` about its block 4 counts before anything of `false` has, its box is two coins below zero. -/
example : coin.box 0 (fun n => if n then 4 else 0) true = -2 := by simp [coin, Books.box]

/-- **Two that need each other.** Neither box can pay for what's new in its own world's message alone, and both together are paid in full. -/
example : ¬ coin.fresh (fun _ => 0) true 4 ≤ coin.box 0 (fun _ => 0) true ∧ ¬ coin.fresh (fun _ => 0) false 3 ≤ coin.box 0 (fun _ => 0) false ∧ ∀ n, coin.box 0 (fun k => if k then 4 else 3) n = 0 := by
  refine ⟨by simp [coin, Books.box, Books.fresh], by simp [coin, Books.box, Books.fresh], fun n => ?_⟩
  simp only [coin, Books.box, Fintype.sum_bool]
  cases n <;> simp

end Sums

#print axioms Sums.if_it_cannot_pay_something_is_missing
#print axioms Sums.together_they_are_paid_in_full
#print axioms Sums.one_day_fits_together
