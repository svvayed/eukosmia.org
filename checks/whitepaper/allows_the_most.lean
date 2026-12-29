import Mathlib

/-!
# Which of our rules allow the most?

For the *Eukosmia Specification*, draft 0.1. (Its Part 6 says which of the rules this is about.)
Written by Claude, a model made by Anthropic (December 2026). A computer has checked it, and no person yet.

A rule *keeps a promise* if nothing that it lets happen breaks the promise. It *allows the most* if whatever
any other rule with the same promise lets happen, it lets happen too.

1. On one ledger, a rule that refuses a step only because that very step would break the promise allows the most.
   The same holds for any number of such promises together.
2. Rules of that form, whatever the numbers in them are: a coin moves only if its lock opens, and only once; a box
   never pays out more than it has taken in; and a limit on all coins. (Our rule on new coins is stricter than
   the limit alone, because it also says when they come.)
3. If all that a ledger promises is to be done with a coin after `N` days, the rule that allows the most leaves the
   coin whole until then, and takes all of it on that day.
4. If it also promises that each further day costs the owner at most a fixed bit more than the day before, that is
   no longer allowed. Of all rules that keep both promises, ours leaves the owner the most, on every single day.
-/

namespace AllowsTheMost

/-! ## 1. Refuse a step only if that very step breaks the promise -/

section one_ledger
variable {Step : Type*}

/-- What can happen on a ledger is a list of steps, the newest one first. A rule says which steps may come next. -/
inductive Happens (rule : List Step → Step → Prop) : List Step → Prop
  | nothing : Happens rule []
  | step {h : List Step} {s : Step} : Happens rule h → rule h s → Happens rule (s :: h)

/-- A rule keeps a promise if nothing that it lets happen breaks it. -/
def Keeps (rule : List Step → Step → Prop) (promise : List Step → Prop) : Prop :=
  ∀ h, Happens rule h → promise h

/-- Refuse a step only if that very step breaks the promise. -/
def onlyWhatBreaks (promise : List Step → Prop) : List Step → Step → Prop :=
  fun h s => promise (s :: h)

/-- Such a rule keeps its promise ... -/
theorem keeps_it (promise : List Step → Prop) (start : promise []) :
    Keeps (onlyWhatBreaks promise) promise := by
  intro h hh
  cases hh with
  | nothing => exact start
  | step _ hs => exact hs

/-- ... and whatever any other rule with that promise lets happen, it lets happen too. -/
theorem allows_the_most (promise : List Step → Prop) (other : List Step → Step → Prop)
    (h_other : Keeps other promise) :
    ∀ h, Happens other h → Happens (onlyWhatBreaks promise) h := by
  intro h hh
  induction hh with
  | nothing => exact .nothing
  | step hh hs ih => exact .step ih (h_other _ (.step hh hs))

/-- Any number of promises together: the rule that refuses a step only if it breaks one of them keeps them all,
and allows the most of all rules that do. So rules of this kind do not get in each other's way. -/
theorem together {I : Type*} (promise : I → List Step → Prop) (start : ∀ i, promise i []) :
    (∀ i, Keeps (fun h s => ∀ j, onlyWhatBreaks (promise j) h s) (promise i)) ∧
    ∀ other : List Step → Step → Prop, (∀ i, Keeps other (promise i)) →
      ∀ h, Happens other h → Happens (fun h s => ∀ j, onlyWhatBreaks (promise j) h s) h := by
  constructor
  · intro i h hh
    cases hh with
    | nothing => exact start i
    | step _ hs => exact hs i
  · intro other h_other h hh
    induction hh with
    | nothing => exact .nothing
    | step hh hs ih => exact .step ih (fun j => h_other j _ (.step hh hs))

end one_ledger

/-! ## 2. Locks, boxes, and a limit -/

section coins
variable {Coin Key : Type*}

/-- A payment names a coin and brings a key. The promise: every key opened the lock of its coin, and no coin went twice. -/
def onceAndWithItsKey (opens : Coin → Key → Prop) (h : List (Coin × Key)) : Prop :=
  (∀ p ∈ h, opens p.1 p.2) ∧ (h.map Prod.fst).Nodup

/-- Our rule: the key has to open the lock, and the coin must not have been spent. Nothing else is asked. -/
def spendRule (opens : Coin → Key → Prop) : List (Coin × Key) → Coin × Key → Prop :=
  fun h p => opens p.1 p.2 ∧ p.1 ∉ h.map Prod.fst

theorem spendRule_allows_the_most (opens : Coin → Key → Prop) :
    Keeps (spendRule opens) (onceAndWithItsKey opens) ∧
    ∀ other, Keeps other (onceAndWithItsKey opens) → ∀ h, Happens other h → Happens (spendRule opens) h := by
  constructor
  · intro h hh
    induction hh with
    | nothing => simp [onceAndWithItsKey]
    | step _ hs ih =>
      obtain ⟨h1, h2⟩ := ih
      refine ⟨?_, ?_⟩
      · intro p hp
        rcases List.mem_cons.mp hp with rfl | hp
        · exact hs.1
        · exact h1 p hp
      · simpa using ⟨by simpa using hs.2, h2⟩
  · intro other h_other h hh
    induction hh with
    | nothing => exact .nothing
    | step hh hs ih =>
      have hp := h_other _ (.step hh hs)
      refine .step ih ⟨hp.1 _ (by simp), ?_⟩
      have := hp.2
      rw [List.map_cons, List.nodup_cons] at this
      exact this.1

end coins

/-- Something goes into a box, or something is paid out of it. -/
inductive Move
  | into (a : ℕ)
  | out (a : ℕ)

def came : List Move → ℕ
  | [] => 0
  | .into a :: h => came h + a
  | .out _ :: h => came h

def went : List Move → ℕ
  | [] => 0
  | .into _ :: h => went h
  | .out a :: h => went h + a

/-- Our rule for a box: it never refuses what goes in, and it pays out whatever it still holds. -/
def boxRule : List Move → Move → Prop
  | _, .into _ => True
  | h, .out a => went h + a ≤ came h

/-- Of all rules by which a box never pays out more than it has taken in, ours allows the most. -/
theorem boxRule_allows_the_most :
    Keeps boxRule (fun h => went h ≤ came h) ∧
    ∀ other, Keeps other (fun h => went h ≤ came h) → ∀ h, Happens other h → Happens boxRule h := by
  constructor
  · intro h hh
    induction hh with
    | nothing => simp [went, came]
    | @step h s _ hs ih =>
      cases s with
      | into a => simp only [went, came]; omega
      | out a => simpa [went, came, boxRule] using hs
  · intro other h_other h hh
    induction hh with
    | nothing => exact .nothing
    | @step h s hh hs ih =>
      refine .step ih ?_
      cases s with
      | into a => trivial
      | out a => simpa [went, came, boxRule] using h_other _ (.step hh hs)

/-- The limit on all coins, whatever number `n` it is: new coins are refused only if they would go past it. -/
def limitRule (n : ℕ) : List ℕ → ℕ → Prop := fun h a => h.sum + a ≤ n

theorem limitRule_allows_the_most (n : ℕ) :
    Keeps (limitRule n) (fun h => h.sum ≤ n) ∧
    ∀ other, Keeps other (fun h => h.sum ≤ n) → ∀ h, Happens other h → Happens (limitRule n) h := by
  constructor
  · intro h hh
    cases hh with
    | nothing => simp
    | step _ hs => simpa [limitRule, add_comm] using hs
  · intro other h_other h hh
    induction hh with
    | nothing => exact .nothing
    | step hh hs ih =>
      refine .step ih ?_
      simpa [limitRule, add_comm] using h_other _ (.step hh hs)

/-! ## 3. Only one promise: done with a coin after `N` days -/

/-- What is left of a coin that has lain still for `t` days, if all of it is taken on day `N`. -/
noncomputable def cutoff (N : ℕ) (t : ℕ) : ℝ := if t < N then 1 else 0

/-- Of all rules that leave nothing after `N` days, the hard cutoff leaves the most, on every day. -/
theorem cutoff_allows_the_most (N : ℕ) (left : ℕ → ℝ) (no_more : ∀ t, left t ≤ 1) (done : ∀ t, N ≤ t → left t ≤ 0) :
    ∀ t, left t ≤ cutoff N t := by
  intro t
  unfold cutoff
  split_ifs with h
  · exact no_more t
  · exact done t (not_lt.mp h)

/-! ## 4. A second promise: no day costs much more than the day before -/

/-- Each further day costs the owner at most `b` more than the day before. -/
def Gentle (b : ℝ) (left : ℕ → ℝ) : Prop :=
  ∀ t, left (t + 1) - left (t + 2) ≤ (left t - left (t + 1)) + b

/-- Our rule leaves all of the coin for `s` days. After that, the square of the days late is gone, and after `m`
more days the whole coin is. On our ledger both numbers are the same, the 26 years of the dormancy period. -/
noncomputable def ours (s m : ℕ) (t : ℕ) : ℝ := if t ≤ s + m then 1 - (((t - s : ℕ) : ℝ) / m) ^ 2 else 0

/-- The hard cutoff breaks the second promise: its last day costs the whole coin. -/
theorem cutoff_is_not_gentle (N : ℕ) (hN : 2 ≤ N) (b : ℝ) (hb : b < 1) : ¬ Gentle b (cutoff N) := by
  intro h
  have h1 := h (N - 2)
  have e0 : N - 2 < N := by omega
  have e1 : N - 2 + 1 < N := by omega
  have e2 : ¬ N - 2 + 2 < N := by omega
  simp only [cutoff, e0, e1, e2, ite_true, ite_false] at h1
  linarith

/-- If a list of numbers bends only downward, and is not below zero at either end, it is nowhere below zero. -/
theorem nowhere_below {m : ℕ} (g : ℕ → ℝ) (first : 0 ≤ g 0) (last : 0 ≤ g m)
    (bends : ∀ k, k + 2 ≤ m → g (k + 2) + g k ≤ 2 * g (k + 1)) : ∀ k, k ≤ m → 0 ≤ g k := by
  have falls : ∀ k, k + 1 ≤ m → g k < 0 → g (k + 1) < g k := by
    intro k
    induction k with
    | zero => intro _ h; linarith
    | succ k ih =>
      intro hk h
      have hb := bends k (by omega)
      by_cases h0 : g k < 0
      · have := ih (by omega) h0
        linarith
      · linarith [not_lt.mp h0]
  have stays : ∀ j k, k + j = m → g k < 0 → g m < 0 := by
    intro j
    induction j with
    | zero => intro k hk h; have : k = m := by omega
              rwa [this] at h
    | succ j ih =>
      intro k hk h
      exact ih (k + 1) (by omega) (lt_trans (falls k (by omega) h) h)
  intro k hk
  by_contra h
  exact absurd (stays (m - k) k (by omega) (not_le.mp h)) (not_lt.mpr last)

/-- Our rule keeps both promises: nothing is left after `s + m` days, and no day costs much more than the one before. -/
theorem ours_keeps_both (s m : ℕ) (hm : 0 < m) :
    (∀ t, ours s m t ≤ 1) ∧ (∀ t, s + m ≤ t → ours s m t ≤ 0) ∧ Gentle (2 / (m : ℝ) ^ 2) (ours s m) := by
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  refine ⟨?_, ?_, ?_⟩
  · intro t
    unfold ours
    split_ifs
    · have := sq_nonneg (((t - s : ℕ) : ℝ) / m)
      linarith
    · norm_num
  · intro t ht
    unfold ours
    split_ifs with h
    · have : t - s = m := by omega
      rw [this, div_self hm'.ne']
      norm_num
    · exact le_refl _
  · intro t
    unfold ours
    have hsq : (0 : ℝ) < (m : ℝ) ^ 2 := by positivity
    by_cases h2 : t + 2 ≤ s
    · have a0 : t ≤ s + m := by omega
      have a1 : t + 1 ≤ s + m := by omega
      have a2 : t + 2 ≤ s + m := by omega
      have b0 : t - s = 0 := by omega
      have b1 : t + 1 - s = 0 := by omega
      have b2 : t + 2 - s = 0 := by omega
      simp only [a0, a1, a2, ite_true, b0, b1, b2]
      have : (0 : ℝ) ≤ 2 / (m : ℝ) ^ 2 := by positivity
      norm_num
      exact this
    · by_cases h1 : t + 1 = s
      · have a0 : t ≤ s + m := by omega
        have a1 : t + 1 ≤ s + m := by omega
        have a2 : t + 2 ≤ s + m := by omega
        have b0 : t - s = 0 := by omega
        have b1 : t + 1 - s = 0 := by omega
        have b2 : t + 2 - s = 1 := by omega
        simp only [a0, a1, a2, ite_true, b0, b1, b2, div_pow]
        have : (1 : ℝ) / (m : ℝ) ^ 2 ≤ 2 / (m : ℝ) ^ 2 := by gcongr; norm_num
        norm_num at this ⊢
        linarith
      · obtain ⟨k, rfl⟩ : ∃ k, t = s + k := ⟨t - s, by omega⟩
        have b0 : s + k - s = k := by omega
        have b1 : s + k + 1 - s = k + 1 := by omega
        have b2 : s + k + 2 - s = k + 2 := by omega
        rw [b0, b1, b2]
        by_cases c2 : k + 2 ≤ m
        · have a0 : s + k ≤ s + m := by omega
          have a1 : s + k + 1 ≤ s + m := by omega
          have a2 : s + k + 2 ≤ s + m := by omega
          simp only [a0, a1, a2, ite_true, div_pow]
          push_cast
          rw [show ((1 : ℝ) - (k + 1) ^ 2 / (m : ℝ) ^ 2 - (1 - (k + 2) ^ 2 / (m : ℝ) ^ 2)) = (2 * k + 3) / (m : ℝ) ^ 2 by ring,
            show ((1 : ℝ) - k ^ 2 / (m : ℝ) ^ 2 - (1 - (k + 1) ^ 2 / (m : ℝ) ^ 2) + 2 / (m : ℝ) ^ 2) = (2 * k + 3) / (m : ℝ) ^ 2 by ring]
        · by_cases c1 : k + 1 = m
          · have a0 : s + k ≤ s + m := by omega
            have a1 : s + k + 1 ≤ s + m := by omega
            have a2 : ¬ s + k + 2 ≤ s + m := by omega
            have e : ((k + 1 : ℕ) : ℝ) = m := by exact_mod_cast c1
            have hk : (k : ℝ) / m ≤ 1 := by
              rw [div_le_one hm']; exact_mod_cast (by omega : k ≤ m)
            have hk0 : (0 : ℝ) ≤ (k : ℝ) / m := by positivity
            simp only [a0, a1, a2, ite_true, ite_false]
            rw [e, div_self hm'.ne']
            have h3 : ((k : ℝ) / m) ^ 2 ≤ 1 := by nlinarith
            have : (0 : ℝ) ≤ 2 / (m : ℝ) ^ 2 := by positivity
            linarith
          · by_cases c0 : k = m
            · have a0 : s + k ≤ s + m := by omega
              have a1 : ¬ s + k + 1 ≤ s + m := by omega
              have a2 : ¬ s + k + 2 ≤ s + m := by omega
              simp only [a0, a1, a2, ite_true, ite_false]
              rw [c0, div_self hm'.ne']
              have : (0 : ℝ) ≤ 2 / (m : ℝ) ^ 2 := by positivity
              linarith
            · have a0 : ¬ s + k ≤ s + m := by omega
              have a1 : ¬ s + k + 1 ≤ s + m := by omega
              have a2 : ¬ s + k + 2 ≤ s + m := by omega
              simp only [a0, a1, a2, ite_false]
              have : (0 : ℝ) ≤ 2 / (m : ℝ) ^ 2 := by positivity
              linarith

/-- Of all rules that keep both promises, ours leaves the owner the most, on every single day. The two numbers can be
any: only they are chosen, and the shape follows. -/
theorem ours_allows_the_most (s m : ℕ) (hm : 0 < m) (left : ℕ → ℝ)
    (no_more : ∀ t, left t ≤ 1) (done : ∀ t, s + m ≤ t → left t ≤ 0) (gentle : Gentle (2 / (m : ℝ) ^ 2) left) :
    ∀ t, left t ≤ ours s m t := by
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  intro t
  unfold ours
  split_ifs with h
  · by_cases hs : t ≤ s
    · have : t - s = 0 := by omega
      rw [this]
      norm_num
      exact no_more t
    · obtain ⟨k, rfl⟩ : ∃ k, t = s + k := ⟨t - s, by omega⟩
      have hk : k ≤ m := by omega
      have key := nowhere_below (m := m) (fun k => 1 - left (s + k) - ((k : ℝ) / m) ^ 2)
        (by simpa using no_more s)
        (by
          have := done (s + m) (le_refl _)
          simp only [div_self hm'.ne']
          linarith)
        (by
          intro j _
          have hg := gentle (s + j)
          have e : (((j + 2 : ℕ) : ℝ) / m) ^ 2 + ((j : ℝ) / m) ^ 2 = 2 * (((j + 1 : ℕ) : ℝ) / m) ^ 2 + 2 / (m : ℝ) ^ 2 := by
            push_cast
            field_simp
            ring
          have e1 : s + (j + 1) = s + j + 1 := by omega
          have e2 : s + (j + 2) = s + j + 2 := by omega
          simp only [e1, e2]
          linarith)
        k hk
      have b0 : s + k - s = k := by omega
      rw [b0]
      have key' : 0 ≤ 1 - left (s + k) - ((k : ℝ) / m) ^ 2 := key
      linarith
  · exact done t (by omega)

end AllowsTheMost

open AllowsTheMost in
#print axioms ours_allows_the_most
open AllowsTheMost in
#print axioms spendRule_allows_the_most
open AllowsTheMost in
#print axioms together
