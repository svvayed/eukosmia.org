import Mathlib

/-!
# A gift that is not covered waits, first come, first served

This goes with *Astromonetary Theory: Money Constrained by Physical Law*, Appendix A, the first of
the *three other ways* to decide which gifts between ledgers count.

Every star writes its gifts down on a ledger of its own, one after the other. How much of a gift
counts? As much of it as its giver could cover. The giver has what it made, and whatever counts of
the gifts that it got. With that it covers its own gifts in the order in which it wrote them down,
until nothing is left. The rest waits until more comes in. What is left over at the end is what the
star is *good for*.

* `adds_up`       whatever somebody has heard, all that the stars are good for adds up to exactly
                  what has been made. Nothing is ever lost, and nothing comes from nowhere
* `safe`          even if every star has heard something else, together they are never good for more
                  than has been made
* `news_takes_nothing_away`
                  with more news, no gift ever counts for less
* `counts_at_once`
                  whatever a star is good for it can give, and the gift counts in full
* `no_safe_rule_allows_more`
                  a rule that never allows any star less than this one, and is safe, is this very rule

What is taken for granted: every ledger has one history, and gifts are never taken back. Nothing is
assumed about time, distance or lost news, or about how many of the stars cheat.

The paper prefers another rule all the same, because with this one a false page lays claim to all
that its star will ever get.

To run it: put it into a project with Mathlib (for Lean 4.34.0), and type
`lake env lean first_come.lean`. It ends with a list of the axioms used.
Written by an AI (Claude, December 2026). A computer has checked it, and no person yet.
-/

set_option linter.unusedSectionVars false

open Finset

namespace Most

/-- A gift: which star gets it, and how many pieces of money it is. -/
structure Gift (S : Type*) where
  who : S
  amt : ℕ

/-- What somebody has heard: how much each star may have made by then,
and the gifts on its ledger, the oldest first. -/
structure View (S : Type*) where
  made : S → ℕ
  gifts : S → List (Gift S)

variable {S : Type*}

/-- All that these gifts give away. -/
def given : List (Gift S) → ℕ
  | [] => 0
  | g :: l => g.amt + given l

/-- How much of these gifts counts for star `b`, if their giver has `x` pieces:
one gift after the other is covered, until nothing is left. -/
def counts [DecidableEq S] (b : S) : List (Gift S) → ℕ → ℕ
  | [], _ => 0
  | g :: l, x => (if g.who = b then min g.amt x else 0) + counts b l (x - g.amt)

variable [Fintype S] [DecidableEq S]

/-- If each star had as many pieces to give as `x` says, then star `b` would have had this much:
what it made, and whatever counts of the gifts to it. -/
def View.had (v : View S) (x : S → ℕ) (b : S) : ℕ :=
  v.made b + ∑ a, counts b (v.gifts a) (x a)

/-! ## Sums over one ledger -/

lemma given_append (l r : List (Gift S)) : given (l ++ r) = given l + given r := by
  induction l with
  | nil => simp [given]
  | cons g l ih => simp [given, ih, add_assoc]

lemma counts_mono (b : S) (l : List (Gift S)) {x y : ℕ} (h : x ≤ y) :
    counts b l x ≤ counts b l y := by
  induction l generalizing x y with
  | nil => simp [counts]
  | cons g l ih =>
    have := ih (Nat.sub_le_sub_right h g.amt)
    simp only [counts]
    split_ifs <;> omega

lemma counts_append (b : S) (l r : List (Gift S)) (x : ℕ) :
    counts b (l ++ r) x = counts b l x + counts b r (x - given l) := by
  induction l generalizing x with
  | nil => simp [counts, given]
  | cons g l ih => simp [counts, given, ih, Nat.sub_sub, add_assoc]

/-- What counts of a ledger's gifts, for all stars together. -/
lemma sum_counts (l : List (Gift S)) (x : ℕ) : ∑ b, counts b l x = min (given l) x := by
  induction l generalizing x with
  | nil => simp [counts, given]
  | cons g l ih =>
    simp only [counts, Finset.sum_add_distrib, ih, given]
    rw [Finset.sum_ite_eq]
    simp only [Finset.mem_univ, ite_true]
    omega

lemma counts_le_given (b : S) (l : List (Gift S)) (x : ℕ) : counts b l x ≤ given l := by
  have h := Finset.single_le_sum (f := fun b => counts b l x) (fun _ _ => Nat.zero_le _)
    (Finset.mem_univ b)
  rw [sum_counts] at h
  exact h.trans (min_le_left _ _)

/-! ## What a star has had, and what it is good for -/

lemma View.had_mono (v : View S) {x y : S → ℕ} (h : x ≤ y) : v.had x ≤ v.had y := fun b =>
  Nat.add_le_add_left (Finset.sum_le_sum fun a _ => counts_mono b _ (h a)) _

/-- What the stars have had depends on what the others have had, and so on around.
There is always a way to make these sums come out, and among all such ways a smallest one. -/
theorem exists_income (v : View S) : ∃ x : S → ℕ, v.had x = x ∧ ∀ y, v.had y ≤ y → x ≤ y := by
  let P : Set (S → ℕ) := {y | v.had y ≤ y}
  have ne : P.Nonempty := by
    refine ⟨fun _ => ∑ a, v.made a + ∑ a, given (v.gifts a), fun b => ?_⟩
    exact Nat.add_le_add
      (Finset.single_le_sum (f := v.made) (fun _ _ => Nat.zero_le _) (Finset.mem_univ b))
      (Finset.sum_le_sum fun a _ => counts_le_given b _ _)
  let x : S → ℕ := fun b => sInf ((fun y : S → ℕ => y b) '' P)
  have below : ∀ y ∈ P, x ≤ y := fun y hy b => Nat.sInf_le ⟨y, hy, rfl⟩
  have pre : v.had x ≤ x := by
    intro b
    obtain ⟨y, hy, hb⟩ := Nat.sInf_mem (ne.image fun y : S → ℕ => y b)
    calc v.had x b ≤ v.had y b := v.had_mono (below y hy) b
      _ ≤ y b := hy b
      _ = x b := hb
  exact ⟨x, le_antisymm pre (below _ (v.had_mono pre)), below⟩

/-- **What each star has had,** as far as it counts for somebody who has heard `v`. -/
noncomputable def View.income (v : View S) : S → ℕ := (exists_income v).choose

/-- **What a star is good for:** what it has had, less all that it has given away.
(It is never less than zero. A star that gave away more than it had is good for nothing.) -/
noncomputable def View.goodFor (v : View S) (b : S) : ℕ := v.income b - given (v.gifts b)

lemma View.income_eq (v : View S) : v.had v.income = v.income := (exists_income v).choose_spec.1

lemma View.income_least (v : View S) {y : S → ℕ} (h : v.had y ≤ y) : v.income ≤ y :=
  (exists_income v).choose_spec.2 y h

/-- Somebody with `w` has heard all that somebody with `v` has heard, and perhaps more. -/
def View.Within (v w : View S) : Prop :=
  (∀ a, v.made a ≤ w.made a) ∧ ∀ a, v.gifts a <+: w.gifts a

/-! ## The claims -/

/-- However the sums are made to come out, what is left over adds up to what was made. -/
theorem adds_up_for_any (v : View S) {x : S → ℕ} (h : v.had x = x) :
    ∑ b, (x b - given (v.gifts b)) = ∑ a, v.made a := by
  have h1 : ∑ b, x b = ∑ a, v.made a + ∑ a, min (given (v.gifts a)) (x a) := by
    calc ∑ b, x b = ∑ b, v.had x b := by rw [h]
      _ = ∑ a, v.made a + ∑ b, ∑ a, counts b (v.gifts a) (x a) := by
          simp only [View.had, Finset.sum_add_distrib]
      _ = ∑ a, v.made a + ∑ a, min (given (v.gifts a)) (x a) := by
          rw [Finset.sum_comm]; simp only [sum_counts]
  have h2 : ∑ b, x b = ∑ b, min (given (v.gifts b)) (x b) + ∑ b, (x b - given (v.gifts b)) := by
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun b _ => by omega
  omega

/-- **Claim 1.** Whatever somebody has heard, all that the stars are good for adds up to exactly
what has been made. -/
theorem adds_up (v : View S) : ∑ b, v.goodFor b = ∑ a, v.made a :=
  adds_up_for_any v v.income_eq

/-- It does not matter in which way the sums are made to come out: each star is good for the same. -/
theorem one_answer (v : View S) {x : S → ℕ} (h : v.had x = x) (b : S) :
    x b - given (v.gifts b) = v.goodFor b := by
  have le : ∀ b ∈ Finset.univ, v.goodFor b ≤ x b - given (v.gifts b) := fun b _ =>
    Nat.sub_le_sub_right (v.income_least h.le b) _
  have eq := (adds_up v).trans (adds_up_for_any v h).symm
  exact ((Finset.sum_eq_sum_iff_of_le le).1 eq b (Finset.mem_univ b)).symm

/-- **Claim 3.** With more news, no star has ever had less. -/
theorem news_takes_nothing_away {v w : View S} (h : v.Within w) : v.income ≤ w.income := by
  refine v.income_least fun b => ?_
  calc v.had w.income b ≤ w.had w.income b := by
        refine Nat.add_le_add (h.1 b) (Finset.sum_le_sum fun a _ => ?_)
        obtain ⟨r, hr⟩ := h.2 a
        rw [← hr, counts_append]
        exact Nat.le_add_right _ _
    _ = w.income b := congrFun w.income_eq b

/-- So no gift ever counts for less, either: here for the gifts from `a` to `b`. -/
theorem no_gift_counts_for_less {v w : View S} (h : v.Within w) (a b : S) :
    counts b (v.gifts a) (v.income a) ≤ counts b (v.gifts a) (w.income a) :=
  counts_mono b _ (news_takes_nothing_away h a)

/-- **Claim 2.** Let `w` be all that has happened, and let each star in `H` have heard only a part
of it, each a different one, but know its own ledger. Together they are never good for more than
has been made. -/
theorem safe {w : View S} (H : Finset S) (heard : S → View S)
    (part : ∀ h ∈ H, (heard h).Within w) (own : ∀ h ∈ H, (heard h).gifts h = w.gifts h) :
    ∑ h ∈ H, (heard h).goodFor h ≤ ∑ a, w.made a := by
  calc ∑ h ∈ H, (heard h).goodFor h ≤ ∑ h ∈ H, w.goodFor h := by
        refine Finset.sum_le_sum fun h hh => ?_
        unfold View.goodFor
        rw [own h hh]
        exact Nat.sub_le_sub_right (news_takes_nothing_away (part h hh) h) _
    _ ≤ ∑ h, w.goodFor h := Finset.sum_le_univ_sum_of_nonneg fun _ => Nat.zero_le _
    _ = ∑ a, w.made a := adds_up w

/-- The world after star `b` has written down one more gift. -/
def View.write (v : View S) (b : S) (g : Gift S) : View S :=
  { v with gifts := Function.update v.gifts b (v.gifts b ++ [g]) }

omit [Fintype S] in
lemma View.within_write (v : View S) (b : S) (g : Gift S) : v.Within (v.write b g) := by
  refine ⟨fun _ => le_rfl, fun a => ?_⟩
  by_cases h : a = b
  · subst h; simp [View.write]
  · simp [View.write, Function.update_of_ne h]

/-- **Claim 4.** Whatever a star is good for it can give away, and the gift counts in full at once:
the star `c` that gets `z` pieces has had `z` more than before. -/
theorem counts_at_once (v : View S) (b c : S) (z : ℕ) (hz : z ≤ v.goodFor b) :
    v.income c + z ≤ (v.write b ⟨c, z⟩).income c := by
  set w := v.write b ⟨c, z⟩ with hw
  have more : v.income ≤ w.income := news_takes_nothing_away (v.within_write b ⟨c, z⟩)
  have hb : z ≤ w.income b - given (v.gifts b) := hz.trans (Nat.sub_le_sub_right (more b) _)
  have e1 : w.income c = v.made c + ∑ a, counts c (w.gifts a) (w.income a) :=
    (congrFun w.income_eq c).symm
  have e2 : v.income c = v.made c + ∑ a, counts c (v.gifts a) (v.income a) :=
    (congrFun v.income_eq c).symm
  have key : ∑ a, counts c (v.gifts a) (v.income a) + z ≤
      ∑ a, counts c (w.gifts a) (w.income a) := by
    rw [← Finset.add_sum_erase Finset.univ (fun a => counts c (v.gifts a) (v.income a))
        (Finset.mem_univ b),
      ← Finset.add_sum_erase Finset.univ (fun a => counts c (w.gifts a) (w.income a))
        (Finset.mem_univ b)]
    have h1 : counts c (v.gifts b) (v.income b) + z ≤ counts c (w.gifts b) (w.income b) := by
      have : w.gifts b = v.gifts b ++ [⟨c, z⟩] := by simp [hw, View.write]
      rw [this, counts_append]
      refine Nat.add_le_add (counts_mono c _ (more b)) ?_
      simp only [counts, ite_true]
      omega
    have h2 : ∑ a ∈ Finset.univ.erase b, counts c (v.gifts a) (v.income a) ≤
        ∑ a ∈ Finset.univ.erase b, counts c (w.gifts a) (w.income a) := by
      refine Finset.sum_le_sum fun a ha => ?_
      have hne : a ≠ b := Finset.ne_of_mem_erase ha
      have : w.gifts a = v.gifts a := by simp [hw, View.write, Function.update_of_ne hne]
      rw [this]
      exact counts_mono c _ (more a)
    omega
  omega

/-- A *rule* says how much each star is good for, by what somebody has heard. It is *safe* only if
that never adds up to more than has been made. (If it did, all the stars could give it away at the
same moment, and whoever got it would hold money that was never made.) -/
def Safe (rule : View S → S → ℕ) : Prop := ∀ v, ∑ b, rule v b ≤ ∑ a, v.made a

/-- **Claim 5.** No safe rule allows all that this one allows, and anything more. -/
theorem no_safe_rule_allows_more (rule : View S → S → ℕ) (is_safe : Safe rule)
    (never_less : ∀ v b, v.goodFor b ≤ rule v b) : ∀ v b, rule v b = v.goodFor b := by
  intro v b
  have le : ∑ b, v.goodFor b ≤ ∑ b, rule v b := Finset.sum_le_sum fun b _ => never_less v b
  have eq : ∑ b, v.goodFor b = ∑ b, rule v b :=
    le_antisymm le ((is_safe v).trans (adds_up v).ge)
  exact ((Finset.sum_eq_sum_iff_of_le fun b _ => never_less v b).1 eq b (Finset.mem_univ b)).symm

end Most

#print axioms Most.safe
#print axioms Most.counts_at_once
#print axioms Most.no_safe_rule_allows_more
