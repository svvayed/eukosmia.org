/-
Does one capped money for many worlds need a root?

Five small theorems. (1) A cap needs one beginning. (2) From there on, coins can move through any network of
ledgers, and the sum never changes; once the last new coin is out, no ledger is special anymore. (3) What endangers
the cap is a ledger that tells everybody something else: if gifts count at once, no rule can stop it from giving the
same coins to everybody. (4) One place that everybody asks stops it (a tree). (5) So do enough confirmations by the
others (a network). What each ledger accepts as its own record is taken as given.
-/
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace TreeOrNetwork

/-! ### 1. A cap needs one beginning -/

/-- `mint p h` is how many coins the ledger `p` has made if `h` is all that it has heard. If a cap is to hold for
ledgers that have heard nothing of each other, then at most `cap` of them can be allowed to make a coin at all. So
the rule itself has to say which ones, before anybody leaves. -/
theorem few_can_begin {History : Type} (mint : ℕ → History → ℕ) (alone : History) (cap : ℕ)
    (holds : ∀ places : Finset ℕ, ∑ p ∈ places, mint p alone ≤ cap)
    (places : Finset ℕ) (each : ∀ p ∈ places, 1 ≤ mint p alone) : places.card ≤ cap := by
  calc places.card = ∑ _p ∈ places, 1 := by simp
    _ ≤ ∑ p ∈ places, mint p alone := Finset.sum_le_sum each
    _ ≤ cap := holds places

/-- And if the rule treats every place alike, a ledger that has heard of nobody makes no coin at all. -/
theorem nobody_begins_alone {History : Type} (mint : History → ℕ) (alone : History) (cap : ℕ)
    (holds : ∀ places : Finset ℕ, ∑ _p ∈ places, mint alone ≤ cap) : mint alone = 0 := by
  by_contra h
  have few := few_can_begin (fun _ => mint) alone cap holds (Finset.range (cap + 1))
    (fun _ _ => Nat.one_le_iff_ne_zero.mpr h)
  rw [Finset.card_range] at few
  omega

/-! ### 2. Any network keeps the sum -/

/-- What every ledger counts as in use, the gifts on their way (to whom, how many), and the coins still to come. -/
structure World where
  on : ℕ → ℕ
  way : List (ℕ × ℕ)
  still : ℕ

/-- One step. New coins come out at the place `mint`. Anybody can give to anybody, but nobody more than he has. -/
inductive Step (mint : ℕ) : World → World → Prop
  | comes_out (w : World) (x : ℕ) (h : x ≤ w.still) :
      Step mint w ⟨Function.update w.on mint (w.on mint + x), w.way, w.still - x⟩
  | gives (w : World) (i j x : ℕ) (h : x ≤ w.on i) :
      Step mint w ⟨Function.update w.on i (w.on i - x), (j, x) :: w.way, w.still⟩
  | arrives (w : World) (j x : ℕ) (before after : List (ℕ × ℕ)) (h : w.way = before ++ (j, x) :: after) :
      Step mint w ⟨Function.update w.on j (w.on j + x), before ++ after, w.still⟩

/-- All coins that the ledgers in `all` count, those on their way, and those still to come. -/
def total (all : Finset ℕ) (w : World) : ℕ := ∑ i ∈ all, w.on i + (w.way.map Prod.snd).sum + w.still

theorem sum_update (all : Finset ℕ) (f : ℕ → ℕ) (i v : ℕ) (hi : i ∈ all) :
    ∑ k ∈ all, Function.update f i v k + f i = ∑ k ∈ all, f k + v := by
  rw [Finset.sum_update_of_mem hi, ← Finset.add_sum_erase all f hi, Finset.sdiff_singleton_eq_erase]
  omega

/-- The ledgers that a step touches are among `all`. -/
def Inside (all : Finset ℕ) (mint : ℕ) (w w' : World) : Prop :=
  mint ∈ all ∧ (∀ i, w.on i ≠ w'.on i → i ∈ all)

/-- Whoever gives to whom, over whatever ways: no step changes the sum. -/
theorem no_step_changes_the_sum (all : Finset ℕ) (mint : ℕ) (w w' : World) (s : Step mint w w')
    (inside : Inside all mint w w') : total all w' = total all w := by
  obtain ⟨hm, touched⟩ := inside
  cases s with
  | comes_out x h =>
    have e := sum_update all w.on mint (w.on mint + x) hm
    simp only [total]; omega
  | gives i j x h =>
    by_cases hx : x = 0
    · subst hx
      have : Function.update w.on i (w.on i - 0) = w.on := by simp
      simp only [total, this, List.map_cons, List.sum_cons]; omega
    · have hi : i ∈ all := touched i (by simp only [Function.update_self]; omega)
      have e := sum_update all w.on i (w.on i - x) hi
      simp only [total, List.map_cons, List.sum_cons]; omega
  | arrives j x before after h =>
    by_cases hx : x = 0
    · subst hx
      have : Function.update w.on j (w.on j + 0) = w.on := by simp
      simp only [total, this, h, List.map_append, List.sum_append, List.map_cons, List.sum_cons]; omega
    · have hj : j ∈ all := touched j (by simp only [Function.update_self]; omega)
      have e := sum_update all w.on j (w.on j + x) hj
      simp only [total, h, List.map_append, List.sum_append, List.map_cons, List.sum_cons]; omega

/-- Any number of steps. -/
inductive Run (all : Finset ℕ) (mint : ℕ) : World → World → Prop
  | rest (w : World) : Run all mint w w
  | step (w w' w'' : World) (r : Run all mint w w') (s : Step mint w' w'') (i : Inside all mint w' w'') :
      Run all mint w w''

/-- So in every network of ledgers that keep their own books rightly, there are never more coins than the cap. No
ledger has to stand above the others for it. -/
theorem any_network_keeps_the_cap (all : Finset ℕ) (mint cap : ℕ) (w w' : World) (r : Run all mint w w')
    (start : total all w = cap) : total all w' = cap := by
  induction r with
  | rest => exact start
  | step w₁ w₂ _ s i ih => rw [no_step_changes_the_sum all mint w₁ w₂ s i]; exact ih

/-- Once the last new coin is out, the place where they came from has no part of its own anymore: whatever can happen
with one place in that role can happen with any other. -/
theorem no_place_is_special_after_the_last_new_coin (a b : ℕ) (w w' : World) (none_left : w.still = 0) :
    Step a w w' ↔ Step b w w' := by
  have key : ∀ c d : ℕ, Step c w w' → Step d w w' := by
    intro c d s
    cases s with
    | comes_out x h =>
      have hx : x = 0 := by omega
      subst hx
      have t := Step.comes_out (mint := d) w 0 (Nat.zero_le _)
      simpa using t
    | gives i j x h => exact Step.gives w i j x h
    | arrives j x before after h => exact Step.arrives w j x before after h
  exact ⟨key a b, key b a⟩

/-! ### 3. A ledger that tells everybody something else -/

/-- `counts me chain` is what the ledger `me` counts as received when a giver shows it the record `chain`. If every
honest gift counts at once, then a broken giver that had only `had` coins can give all of them to everybody. -/
theorem without_waiting_the_same_coins_go_to_everybody (counts : ℕ → List (ℕ × ℕ) → ℕ) (had : ℕ)
    (at_once : ∀ me x, x ≤ had → counts me [(me, x)] = x) (receivers : Finset ℕ) :
    ∑ r ∈ receivers, counts r [(r, had)] = receivers.card * had := by
  rw [Finset.sum_congr rfl (fun r _ => at_once r had le_rfl)]; simp

/-- Two receivers are enough to break the cap. -/
theorem two_receivers_are_enough (counts : ℕ → List (ℕ × ℕ) → ℕ) (had : ℕ) (some_coins : 0 < had)
    (at_once : ∀ me x, x ≤ had → counts me [(me, x)] = x) (a b : ℕ) (_different : a ≠ b) :
    had < counts a [(a, had)] + counts b [(b, had)] := by
  rw [at_once a had le_rfl, at_once b had le_rfl]; omega

/-! ### 4. One place to ask -/

/-- The home of the coins looks at the claims in the order in which they reach it, and grants each only what is left. -/
def grants : ℕ → List ℕ → List ℕ
  | _, [] => []
  | left, claim :: rest => min left claim :: grants (left - min left claim) rest

/-- However many claims come in, together they get no more than there was. -/
theorem one_place_to_ask (had : ℕ) (claims : List ℕ) : (grants had claims).sum ≤ had := by
  induction claims generalizing had with
  | nil => simp [grants]
  | cons c rest ih =>
    have := ih (had - min had c)
    simp only [grants, List.sum_cons]; omega

/-- And an honest giver's gifts, which are no more than he had, are all granted in full. -/
theorem an_honest_giver_is_not_cut (had : ℕ) (claims : List ℕ) (honest : claims.sum ≤ had) :
    grants had claims = claims := by
  induction claims generalizing had with
  | nil => rfl
  | cons c rest ih =>
    simp only [List.sum_cons] at honest
    have hc : min had c = c := by omega
    simp only [grants, hc]
    rw [ih (had - c) (by omega)]

/-! ### 5. Enough confirmations -/

/-- `confirms l` is the one record of the giver that a sound ledger `l` confirms. If two receivers each wait for
confirmations from `enough` of all ledgers, and at most `broken` ledgers confirm whatever anybody likes, then both were
shown the same record, as long as twice `enough` is more than all ledgers and the broken ones together. -/
theorem enough_confirmations_name_one_record {Record : Type} (all bad A B : Finset ℕ) (confirms : ℕ → Record)
    (a b : Record) (enough broken : ℕ) (hA : A ⊆ all) (hB : B ⊆ all) (few : bad.card ≤ broken)
    (cA : enough ≤ A.card) (cB : enough ≤ B.card) (many : all.card + broken < 2 * enough)
    (sayA : ∀ l ∈ A, l ∉ bad → confirms l = a) (sayB : ∀ l ∈ B, l ∉ bad → confirms l = b) : a = b := by
  have both : (A ∪ B).card + (A ∩ B).card = A.card + B.card := Finset.card_union_add_card_inter A B
  have inAll : (A ∪ B).card ≤ all.card := Finset.card_le_card (Finset.union_subset hA hB)
  have more : bad.card < (A ∩ B).card := by omega
  obtain ⟨l, hl, sound⟩ := Finset.exists_mem_notMem_of_card_lt_card more
  rw [Finset.mem_inter] at hl
  rw [← sayA l hl.1 sound, sayB l hl.2 sound]

end TreeOrNetwork

#print axioms TreeOrNetwork.few_can_begin
#print axioms TreeOrNetwork.nobody_begins_alone
#print axioms TreeOrNetwork.any_network_keeps_the_cap
#print axioms TreeOrNetwork.no_place_is_special_after_the_last_new_coin
#print axioms TreeOrNetwork.without_waiting_the_same_coins_go_to_everybody
#print axioms TreeOrNetwork.two_receivers_are_enough
#print axioms TreeOrNetwork.one_place_to_ask
#print axioms TreeOrNetwork.an_honest_giver_is_not_cut
#print axioms TreeOrNetwork.enough_confirmations_name_one_record
