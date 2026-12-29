import Mathlib

/-!
# Boxes that fall silent, and which networks of ledgers are safe

Many ledgers share one money. A gift is crossed off on one ledger and taken in on another.
The giver's ledger keeps a box for the receiver's: it says how much may still come back from there.

1. From one ledger, nobody can tell a dead world from one whose messages are ignored.
2. So one rule has to do for both. Exactly one rule leaves nobody at home with a larger share
   of all coins: pay nobody, and take nothing from the world out there.
3. With that rule, the ledgers may form any network. All coins on all honest ledgers together never come
   to more than were made, plus what honest ledgers have let liars overdraw, however old the news is,
   and whoever ignores whom. And whoever has believed a liar can make up for it, all by himself.
   Lies can hit only those who trusted somebody: a group of worlds that trusts nobody outside never holds too many.
4. The coins on a world change only by what that world's own ledger does.
5. Paying the miners for a silent box, by contrast, makes coins twice.
6. If all coins on a world are worth the same, and a liar hurts only coins that came from him,
   then all of them came the same way: the books are a tree.
-/

open Finset

/-! ## 1. Silent or ignored -/

/-- A ledger's rules can go only by its own record, by the messages that its miners have let in.
If they leave out all messages of one world, the record is the same as if that world had never written. -/
theorem ignored_looks_dead {Msg Outcome : Type} (fromThere : Msg → Bool)
    (rule : List Msg → Outcome) (dead alive : List Msg)
    (h : alive.filter (fun m => !fromThere m) = dead) :
    rule (alive.filter (fun m => !fromThere m)) = rule dead := by
  rw [h]

/-! ## 2. The rule for a silent box is forced -/

/-- `e` coins lie on our ledger, and `S` on all of them together. One world falls silent. The rule pays `p` to
people here, and lowers the coins over there by `l`. If nobody here ends up with a larger share of all coins,
then `p` and `l` are both nothing. -/
theorem only_rule_for_a_silent_box (e S p l : ℚ) (he : 0 < e) (hS : e < S) (hp : 0 ≤ p) (hl : 0 ≤ l)
    (hleft : 0 < S + p - l) (h : (e + p) / (S + p - l) ≤ e / S) : p = 0 ∧ l = 0 := by
  have hSpos : 0 < S := lt_trans he hS
  rw [div_le_div_iff₀ hleft hSpos] at h
  have h1 : (S - e) * p + e * l ≤ 0 := by nlinarith
  have h2 : 0 ≤ (S - e) * p := mul_nonneg (by linarith) hp
  have h3 : 0 ≤ e * l := mul_nonneg he.le hl
  constructor
  · have h4 : (S - e) * p = 0 := by linarith
    rcases mul_eq_zero.mp h4 with h5 | h5
    · linarith
    · exact h5
  · have h4 : e * l = 0 := by linarith
    rcases mul_eq_zero.mp h4 with h5 | h5
    · linarith
    · exact h5

/-- And with that rule, nobody's share changes at all. -/
theorem nobody_gains (e S : ℚ) : (e + 0) / (S + 0 - 0) = e / S := by simp

/-! ## 3. A whole network of ledgers -/

/-- What stands in all the books together. -/
structure Books (L : Type) where
  /-- what the people on a ledger hold -/
  held : L → ℤ
  /-- `box (i, j)`: ledger `i`'s note of how much may still come back from `j`. Below zero: `j` has overdrawn it -/
  box : L × L → ℤ
  /-- `way (i, j)`: what `i` has given to `j`, and `j` has not taken in yet -/
  way : L × L → ℤ
  /-- all coins that were ever made -/
  made : ℤ

variable {L : Type} [Fintype L] [DecidableEq L]

/-- What a ledger can do. `Step honest limit i s t`: ledger `i` acts, and `s` becomes `t`.
`limit i j` is how far `i` believes `j`: how much more it takes in from `j` than it has ever given to it.
Nothing says when, in what order, or whether at all. A ledger that ignores another just never takes in anything. -/
inductive Step (honest : L → Prop) (limit : L → L → ℤ) : L → Books L → Books L → Prop
  /-- new coins -/
  | mint (s : Books L) (i : L) (x : ℤ) (hx : 0 ≤ x) (hi : honest i) :
      Step honest limit i s ⟨s.held + Pi.single i x, s.box, s.way, s.made + x⟩
  /-- a gift: crossed off here, noted in the box, and on its way -/
  | give (s : Books L) (i j : L) (x : ℤ) (hx : 0 ≤ x) (hh : x ≤ s.held i) (hi : honest i) :
      Step honest limit i s
        ⟨s.held + Pi.single i (-x), s.box + Pi.single (i, j) x, s.way + Pi.single (i, j) x, s.made⟩
  /-- `i` takes in what `j` gives, as far as its note and its limit allow -/
  | take (s : Books L) (i j : L) (y : ℤ) (hy : 0 ≤ y) (hw : y ≤ s.way (j, i))
      (hb : y ≤ s.box (i, j) + limit i j) (hi : honest i) :
      Step honest limit i s
        ⟨s.held + Pi.single i y, s.box + Pi.single (i, j) (-y), s.way + Pi.single (j, i) (-y), s.made⟩
  /-- `j` turns out to have lied. `i` destroys some of its own coins, and its note for `j` goes up again -/
  | makeUp (s : Books L) (i j : L) (y : ℤ) (hy : 0 ≤ y) (hh : y ≤ s.held i) (hi : honest i) :
      Step honest limit i s ⟨s.held + Pi.single i (-y), s.box + Pi.single (i, j) y, s.way, s.made⟩
  /-- a box runs out, because the world is silent, or because it is ignored. Nobody is paid -/
  | runOut (s : Books L) (i j : L) (y : ℤ) (hy : 0 ≤ y) (hb : y ≤ s.box (i, j)) :
      Step honest limit i s ⟨s.held, s.box + Pi.single (i, j) (-y), s.way, s.made⟩
  /-- a gift that never gets there -/
  | lost (s : Books L) (i j : L) (y : ℤ) (hy : 0 ≤ y) (hw : y ≤ s.way (j, i)) :
      Step honest limit i s ⟨s.held, s.box, s.way + Pi.single (j, i) (-y), s.made⟩
  /-- a liar gives away what he does not have, as often as he likes -/
  | lie (s : Books L) (i j : L) (x : ℤ) (hx : 0 ≤ x) (hi : ¬ honest i) :
      Step honest limit i s ⟨s.held, s.box, s.way + Pi.single (i, j) x, s.made⟩

/-- Any number of steps, by any ledgers, in any order. -/
inductive Run (honest : L → Prop) (limit : L → L → ℤ) : Books L → Books L → Prop
  | rest (s : Books L) : Run honest limit s s
  | next {s t u : Books L} (i : L) : Run honest limit s t → Step honest limit i t u → Run honest limit s u

lemma weighted_single {ι : Type} [Fintype ι] [DecidableEq ι] (w f : ι → ℤ) (q : ι) (y : ℤ) :
    ∑ p, w p * (f + (Pi.single q y : ι → ℤ)) p = ∑ p, w p * f p + w q * y := by
  simp [mul_add, Finset.sum_add_distrib, Pi.single_apply]

section network
variable (honest : L → Prop) [DecidablePred honest]

/-- counts honest ledgers -/
def hw (i : L) : ℤ := if honest i then 1 else 0
/-- counts ways between honest ledgers -/
def ww (p : L × L) : ℤ := if honest p.1 ∧ honest p.2 then 1 else 0
/-- counts the notes that an honest ledger keeps for a liar -/
def bw (p : L × L) : ℤ := if honest p.1 ∧ ¬ honest p.2 then 1 else 0

/-- What honest people hold, what is on its way between them, and what liars may still bring back. -/
def all (s : Books L) : ℤ :=
  ∑ i, hw honest i * s.held i + ∑ p, ww honest p * s.way p + ∑ p, bw honest p * s.box p

lemma step_keeps (limit : L → L → ℤ) (i : L) (s t : Books L) (h : Step honest limit i s t)
    (hs : all honest s ≤ s.made) : all honest t ≤ t.made := by
  unfold all at *
  cases h with
  | mint _ _ x hx hi =>
      simp only [weighted_single]
      have : hw honest i = 1 := by simp [hw, hi]
      rw [this]; linarith
  | give _ _ j x hx hh hi =>
      simp only [weighted_single]
      have h1 : hw honest i = 1 := by simp [hw, hi]
      by_cases hj : honest j
      · have h2 : ww honest (i, j) = 1 := by simp [ww, hi, hj]
        have h3 : bw honest (i, j) = 0 := by simp [bw, hj]
        rw [h1, h2, h3]; linarith
      · have h2 : ww honest (i, j) = 0 := by simp [ww, hj]
        have h3 : bw honest (i, j) = 1 := by simp [bw, hi, hj]
        rw [h1, h2, h3]; linarith
  | take _ _ j y hy hw' hbx hi =>
      simp only [weighted_single]
      have h1 : hw honest i = 1 := by simp [hw, hi]
      by_cases hj : honest j
      · have h2 : ww honest (j, i) = 1 := by simp [ww, hi, hj]
        have h3 : bw honest (i, j) = 0 := by simp [bw, hj]
        rw [h1, h2, h3]; linarith
      · have h2 : ww honest (j, i) = 0 := by simp [ww, hj]
        have h3 : bw honest (i, j) = 1 := by simp [bw, hi, hj]
        rw [h1, h2, h3]; linarith
  | makeUp _ _ j y hy hh hi =>
      simp only [weighted_single]
      have h1 : hw honest i = 1 := by simp [hw, hi]
      have h3 : bw honest (i, j) ≤ 1 := by unfold bw; split <;> norm_num
      rw [h1]; nlinarith [mul_le_mul_of_nonneg_right h3 hy]
  | runOut _ _ j y hy hbx =>
      simp only [weighted_single]
      have h3 : 0 ≤ bw honest (i, j) := by unfold bw; split <;> norm_num
      nlinarith [mul_nonneg h3 hy]
  | lost _ _ j y hy hw' =>
      simp only [weighted_single]
      have h3 : 0 ≤ ww honest (j, i) := by unfold ww; split <;> norm_num
      nlinarith [mul_nonneg h3 hy]
  | lie _ _ j x hx hi =>
      simp only [weighted_single]
      have h2 : ww honest (i, j) = 0 := by simp [ww, hi]
      rw [h2]; linarith

lemma single_above {ι : Type} [DecidableEq ι] (f g : ι → ℤ) (hf : ∀ p, g p ≤ f p) (q : ι) (y : ℤ)
    (hy : g q ≤ f q + y) : ∀ p, g p ≤ (f + (Pi.single q y : ι → ℤ)) p := by
  intro p
  by_cases h : p = q
  · subst h; simpa using hy
  · simpa [Pi.single_apply, h] using hf p

omit [Fintype L] [DecidablePred honest] in
lemma step_bounds (limit : L → L → ℤ) (hl : ∀ i j, 0 ≤ limit i j) (i : L) (s t : Books L)
    (h : Step honest limit i s t)
    (hs : (∀ p : L × L, -limit p.1 p.2 ≤ s.box p) ∧ (∀ p : L × L, (fun _ => (0 : ℤ)) p ≤ s.way p)) :
    (∀ p : L × L, -limit p.1 p.2 ≤ t.box p) ∧ (∀ p : L × L, (fun _ => (0 : ℤ)) p ≤ t.way p) := by
  obtain ⟨h1, h2⟩ := hs
  cases h with
  | mint _ _ x hx hi => exact ⟨h1, h2⟩
  | give _ _ j x hx hh hi =>
      exact ⟨single_above _ _ h1 _ _ (by have := h1 (i, j); simp only at this ⊢; linarith),
             single_above _ _ h2 _ _ (by have := h2 (i, j); simp only at this ⊢; linarith)⟩
  | take _ _ j y hy hw' hbx hi =>
      exact ⟨single_above _ _ h1 _ _ (by first | linarith | (simp only; linarith)), single_above _ _ h2 _ _ (by first | linarith | (simp only; linarith))⟩
  | makeUp _ _ j y hy hh hi =>
      exact ⟨single_above _ _ h1 _ _ (by have := h1 (i, j); simp only at this ⊢; linarith), h2⟩
  | runOut _ _ j y hy hbx =>
      exact ⟨single_above _ _ h1 _ _ (by have := hl i j; first | linarith | (simp only; linarith)), h2⟩
  | lost _ _ j y hy hw' => exact ⟨h1, single_above _ _ h2 _ _ (by first | linarith | (simp only; linarith))⟩
  | lie _ _ j x hx hi => exact ⟨h1, single_above _ _ h2 _ _ (by have := h2 (i, j); simp only at this ⊢; linarith)⟩

/-- The books before anything has happened. -/
def empty : Books L := ⟨0, 0, 0, 0⟩

lemma run_keeps (limit : L → L → ℤ) (hl : ∀ i j, 0 ≤ limit i j) (t : Books L) (h : Run honest limit empty t) :
    all honest t ≤ t.made ∧ (∀ p : L × L, -limit p.1 p.2 ≤ t.box p) ∧
      (∀ p : L × L, (fun _ => (0 : ℤ)) p ≤ t.way p) := by
  induction h with
  | rest => exact ⟨by simp [all, empty], by intro p; simpa [empty] using hl p.1 p.2, by intro p; simp [empty]⟩
  | next i _ hstep ih =>
      obtain ⟨a, b⟩ := ih
      exact ⟨step_keeps honest limit i _ _ hstep a, step_bounds honest limit hl i _ _ hstep b⟩

/-- **Any network is safe, up to what it lets liars overdraw.** Whoever believes whom, whoever ignores whom, however
late the news is, and however many liars there are: the coins on all honest ledgers together never come to more than
were ever made, plus the limits that honest ledgers have given to liars. -/
theorem any_network (limit : L → L → ℤ) (hl : ∀ i j, 0 ≤ limit i j) (t : Books L)
    (h : Run honest limit empty t) :
    ∑ i, (if honest i then t.held i else 0) ≤
      t.made + ∑ p : L × L, (if honest p.1 ∧ ¬ honest p.2 then limit p.1 p.2 else 0) := by
  obtain ⟨h1, h2, h3⟩ := run_keeps honest limit hl t h
  unfold all at h1
  have h4 : 0 ≤ ∑ p, ww honest p * t.way p :=
    Finset.sum_nonneg (fun p _ => mul_nonneg (by unfold ww; split <;> norm_num) (h3 p))
  have h5 : -(∑ p : L × L, (if honest p.1 ∧ ¬ honest p.2 then limit p.1 p.2 else 0)) ≤ ∑ p, bw honest p * t.box p := by
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_le_sum (fun p _ => ?_)
    unfold bw
    split
    · simpa using h2 p
    · simp
  have h6 : ∑ i, (if honest i then t.held i else 0) = ∑ i, hw honest i * t.held i :=
    Finset.sum_congr rfl (fun i _ => by unfold hw; split <;> simp)
  rw [h6]; linarith

/-- **It corrects itself.** As soon as every honest ledger has made up for what liars have overdrawn, there are no
more coins than were made. Nobody else has to do anything for that, or even hear of it. -/
theorem made_up (limit : L → L → ℤ) (hl : ∀ i j, 0 ≤ limit i j) (t : Books L)
    (h : Run honest limit empty t) (hup : ∀ i j, honest i → ¬ honest j → 0 ≤ t.box (i, j)) :
    ∑ i, (if honest i then t.held i else 0) ≤ t.made := by
  obtain ⟨h1, _, h3⟩ := run_keeps honest limit hl t h
  unfold all at h1
  have h4 : 0 ≤ ∑ p, ww honest p * t.way p :=
    Finset.sum_nonneg (fun p _ => mul_nonneg (by unfold ww; split <;> norm_num) (h3 p))
  have h5 : 0 ≤ ∑ p, bw honest p * t.box p := by
    refine Finset.sum_nonneg (fun p _ => ?_)
    unfold bw
    split
    · next hp => simpa using hup p.1 p.2 hp.1 hp.2
    · simp
  have h6 : ∑ i, (if honest i then t.held i else 0) = ∑ i, hw honest i * t.held i :=
    Finset.sum_congr rfl (fun i _ => by unfold hw; split <;> simp)
  rw [h6]; linarith

omit [DecidablePred honest] in
/-- **Our ledger believes nobody.** Then the people on it never hold more coins than were made on it, even if every
other ledger lies. (Of all others, only its own rules matter: take `honest` to be this one ledger.) -/
theorem believe_nobody (e : L) (limit : L → L → ℤ) (hl : ∀ i j, 0 ≤ limit i j) (h0 : ∀ j, limit e j = 0)
    (t : Books L) (h : Run (fun i => i = e) limit empty t) : t.held e ≤ t.made := by
  have := any_network (fun i => i = e) limit hl t h
  have h7 : ∑ p : L × L, (if p.1 = e ∧ ¬ p.2 = e then limit p.1 p.2 else 0) = 0 := by
    refine Finset.sum_eq_zero (fun p _ => ?_)
    split
    · next hp => rw [hp.1]; exact h0 _
    · rfl
  rw [h7] at this
  simpa using this

/-- **Lies can hit only those who trusted somebody.** Take any group of worlds that keep their own rules and trust nobody outside of the group (their limits for all others are zero). Whatever goes on out there, and whoever lies or has believed a liar, the group never holds more coins than were made. -/
theorem group_that_trusts_nobody (S : L → Prop) [DecidablePred S] (limit : L → L → ℤ) (hl : ∀ i j, 0 ≤ limit i j)
    (h0 : ∀ i j, S i → ¬ S j → limit i j = 0) (t : Books L) (h : Run S limit empty t) :
    ∑ i, (if S i then t.held i else 0) ≤ t.made := by
  have := any_network S limit hl t h
  have h7 : ∑ p : L × L, (if S p.1 ∧ ¬ S p.2 then limit p.1 p.2 else 0) = 0 := by
    refine Finset.sum_eq_zero (fun p _ => ?_)
    split
    · next hp => exact h0 _ _ hp.1 hp.2
    · rfl
  rw [h7] at this
  simpa using this

omit [Fintype L] [DecidablePred honest] in
/-- **Nobody else can touch them.** What the people on a world hold changes only by what their own ledger does. -/
theorem only_its_own_ledger (limit : L → L → ℤ) (i j : L) (hij : i ≠ j) (s t : Books L)
    (h : Step honest limit i s t) : t.held j = s.held j := by
  cases h <;> simp [Ne.symm hij]

end network

/-! ## 4. What was wrong with paying the miners -/

/-- What runs out in the box is paid to the people at home. -/
def payOut (s : Books L) (i j : L) (y : ℤ) : Books L :=
  ⟨s.held + Pi.single i y, s.box + Pi.single (i, j) (-y), s.way, s.made⟩

/-- A hundred coins are made at home (0), and 99 go to a far world (1), which takes them in. -/
def afterTheGift : Books (Fin 2) := ⟨![1, 99], fun p => if p = (0, 1) then 99 else if p = (1, 0) then -99 else 0, 0, 100⟩

/-- These books can really come about, with everybody honest. (The far world believes ours, up to a hundred coins.) -/
theorem it_can_happen : Run (fun _ => True) (fun i j => if i = 1 ∧ j = 0 then 100 else 0) empty afterTheGift := by
  have h1 := Run.next 0 (Run.rest empty)
    (Step.mint (honest := fun _ : Fin 2 => True) (limit := fun i j => if i = 1 ∧ j = 0 then 100 else 0)
      empty 0 100 (by norm_num) trivial)
  have h2 := Run.next 0 h1 (Step.give _ 0 1 99 (by norm_num) (by simp [empty]) trivial)
  have h3 := Run.next 1 h2 (Step.take _ 1 0 99 (by norm_num) (by simp [empty]) (by simp [empty, Pi.single_apply]) trivial)
  convert h3 using 1
  unfold afterTheGift empty
  congr 1
  · funext i; fin_cases i <;> simp
  · funext p; obtain ⟨a, b⟩ := p; fin_cases a <;> fin_cases b <;> simp [Pi.single_apply]
  · funext p; obtain ⟨a, b⟩ := p; fin_cases a <;> fin_cases b <;> simp [Pi.single_apply]

/-- Then the world is ignored, and what runs out in its box is paid to the miners at home. Now people hold 199 coins,
though only a hundred were ever made. -/
theorem paying_makes_coins_twice :
    ∑ i, (payOut afterTheGift 0 1 99).held i = 199 ∧ (payOut afterTheGift 0 1 99).made = 100 := by
  constructor
  · rw [Fin.sum_univ_two]; rfl
  · rfl

/-! ## 5. Equal coins and contained failures make a tree -/

/-- On a world lie coins from several ledgers, `a s` from each `s` in `S`. One of them, `p`, has lied, so what came from
it stands for nothing. The rest is all that the coins there can be worth together. If they are all worth the same, and
coins that came another way lose nothing, then there was no other way. -/
theorem one_source {ι : Type} [DecidableEq ι] (S : Finset ι) (a v : ι → ℚ) (p : ι) (hp : p ∈ S)
    (ha : ∀ s ∈ S, 0 < a s)
    (hrest : ∑ s ∈ S, a s * v s = ∑ s ∈ S.erase p, a s)
    (hequal : ∀ s ∈ S, ∀ t ∈ S, v s = v t)
    (hcontained : ∀ s ∈ S, s ≠ p → v s = 1) : S = {p} := by
  by_contra hne
  obtain ⟨q, hq, hqp⟩ : ∃ q ∈ S, q ≠ p := by
    by_contra hno
    push Not at hno
    exact hne (Finset.eq_singleton_iff_unique_mem.mpr ⟨hp, hno⟩)
  have hv : ∀ s ∈ S, v s = 1 := fun s hs => by rw [hequal s hs q hq, hcontained q hq hqp]
  have h1 : ∑ s ∈ S, a s * v s = ∑ s ∈ S, a s :=
    Finset.sum_congr rfl (fun s hs => by rw [hv s hs, mul_one])
  have h2 : a p + ∑ s ∈ S.erase p, a s = ∑ s ∈ S, a s := Finset.add_sum_erase S a hp
  have := ha p hp
  linarith

/-- **Any two, but never all three.** The coins on a world are all worth the same. A liar hurts only the coins that came
from him. And if one of the ledgers from which its coins came fails, there is another way out. This cannot be. -/
theorem never_all_three {ι : Type} [DecidableEq ι] (S : Finset ι) (a : ι → ℚ) (p : ι) (hp : p ∈ S)
    (ha : ∀ s ∈ S, 0 < a s) :
    ¬ ∃ v : ι → ℚ, (∑ s ∈ S, a s * v s = ∑ s ∈ S.erase p, a s) ∧
      (∀ s ∈ S, ∀ t ∈ S, v s = v t) ∧ (∀ s ∈ S, s ≠ p → v s = 1) ∧ (S.erase p).Nonempty := by
  rintro ⟨v, h1, h2, h3, h4⟩
  rw [one_source S a v p hp ha h1 h2 h3] at h4
  simp at h4

/-- `ways W` are the ways by which coins can have come to ledger `W`: the ledgers on the way, `W` itself first and the
place where they were made last. Whatever has come to `W` by way of `X` had come to `X` before, and no ledger stands
twice on a way. If all coins on each ledger hang on the same ledgers, then all of them came the same way. -/
theorem books_are_a_tree {L : Type} (ways : L → Set (List L))
    (hfirst : ∀ W w, w ∈ ways W → ∃ t, w = W :: t)
    (hbefore : ∀ W X t, (W :: X :: t) ∈ ways W → (X :: t) ∈ ways X)
    (hnodup : ∀ W w, w ∈ ways W → w.Nodup)
    (hsame : ∀ W, ∀ w ∈ ways W, ∀ w' ∈ ways W, ∀ A, A ∈ w → A ∈ w') :
    ∀ (n : ℕ) (W : L) (w w' : List L), w.length ≤ n → w ∈ ways W → w' ∈ ways W → w = w' := by
  -- whatever lies further down a way is itself a way
  have hdown : ∀ (w : List L) (W : L), w ∈ ways W → ∀ Y ∈ w, ∃ u, (Y :: u) ∈ ways Y ∧ (Y :: u) <:+ w := by
    intro w
    induction w with
    | nil => intro W _ Y hY; simp at hY
    | cons a t ih =>
        intro W hw Y hY
        obtain ⟨t', ht'⟩ := hfirst W _ hw
        have haW : a = W := by simpa using congrArg List.head? ht'
        subst haW
        rcases List.mem_cons.mp hY with h | h
        · subst h; exact ⟨t, hw, List.suffix_refl _⟩
        · cases t with
          | nil => simp at h
          | cons X r =>
              obtain ⟨u, hu1, hu2⟩ := ih X (hbefore _ X r hw) Y h
              exact ⟨u, hu1, hu2.trans (List.suffix_cons _ _)⟩
  intro n
  induction n with
  | zero =>
      intro W w w' hlen hw _
      obtain ⟨t, ht⟩ := hfirst W w hw
      subst ht; simp at hlen
  | succ n ih =>
      intro W w w' hlen hw hw'
      obtain ⟨t, rfl⟩ := hfirst W w hw
      obtain ⟨t', rfl⟩ := hfirst W w' hw'
      have nd := hnodup W _ hw
      have nd' := hnodup W _ hw'
      cases t with
      | nil =>
          cases t' with
          | nil => rfl
          | cons Y u' =>
              have hY : Y ∈ [W] := hsame W _ hw' _ hw Y (by simp)
              have : Y = W := by simpa using hY
              subst this; simp at nd'
      | cons X u =>
          cases t' with
          | nil =>
              have hX : X ∈ [W] := hsame W _ hw _ hw' X (by simp)
              have : X = W := by simpa using hX
              subst this; simp at nd
          | cons Y u' =>
              have wX := hbefore W X u hw
              have wY := hbefore W Y u' hw'
              have hXY : X = Y := by
                by_contra hne
                have hXW : X ≠ W := by rintro rfl; simp at nd
                have hYW : Y ≠ W := by rintro rfl; simp at nd'
                -- X lies on the other way, below Y, and Y on this one, below X
                have hX : X ∈ Y :: u' := by
                  have : X ∈ W :: Y :: u' := hsame W _ hw _ hw' X (by simp)
                  rcases List.mem_cons.mp this with h | h
                  · exact absurd h hXW
                  · exact h
                have hY : Y ∈ u := by
                  have : Y ∈ W :: X :: u := hsame W _ hw' _ hw Y (by simp)
                  rcases List.mem_cons.mp this with h | h
                  · exact absurd h hYW
                  · rcases List.mem_cons.mp h with h | h
                    · exact absurd h.symm hne
                    · exact h
                -- the coins that came to X by way of Y lay on Y before, without X
                have hYin : Y ∈ X :: u := List.mem_cons_of_mem _ hY
                obtain ⟨v, hv1, hv2⟩ := hdown _ X wX Y hYin
                have hXv : X ∈ Y :: v := hsame Y _ wY _ hv1 X hX
                have hsuf : (Y :: v) <:+ u := by
                  rcases List.suffix_cons_iff.mp hv2 with h | h
                  · exact absurd (by simpa using congrArg List.head? h : Y = X).symm hne
                  · exact h
                have : X ∈ u := hsuf.subset hXv
                have ndX := hnodup X _ wX
                exact (List.nodup_cons.mp ndX).1 this
              subst hXY
              have := ih X (X :: u) (X :: u') (by simp at hlen ⊢; omega) wX wY
              rw [this]

#print axioms only_rule_for_a_silent_box
#print axioms any_network
#print axioms made_up
#print axioms believe_nobody
#print axioms group_that_trusts_nobody
#print axioms only_its_own_ledger
#print axioms it_can_happen
#print axioms paying_makes_coins_twice
#print axioms one_source
#print axioms never_all_three
#print axioms books_are_a_tree
