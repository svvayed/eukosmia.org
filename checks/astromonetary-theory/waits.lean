import Mathlib

/-!
# What two places wait that share one ledger

Two copies of one key can use the same account at two places. Light takes `d` years from one to the
other, and the account holds enough for one payment. A payment that is made at the first place at time
`s` becomes final after a wait of `a s`, and one at the second place at time `t` after a wait of `b t`,
unless word of a payment at the other place has arrived by then. The waits may change with time. So
the two places can take turns, for example.

What is proven:

* `average_waits` if the money can never be spent twice, then the two waits add up, on average, to at
                  least a round trip, however they change with time
* `fixed_waits`   for waits that never change, that is so exactly if they add up to a round trip or more
* `rule_works`    and then one simple rule always lets exactly one of two payments through
-/

open MeasureTheory Set

namespace Waits

/-- The money is never spent twice: of any two payments, one at each place, word of the other arrives
at one of the two places by the time that its own payment would become final. -/
def NeverTwice (d : ℝ) (a b : ℝ → ℝ) : Prop :=
  ∀ s t : ℝ, t + d ≤ s + a s ∨ s + d ≤ t + b t

/-- For waits that never change: the money is never spent twice exactly if the two waits add up to a
round trip or more. -/
theorem fixed_waits (d a b : ℝ) : NeverTwice d (fun _ => a) (fun _ => b) ↔ 2 * d ≤ a + b := by
  constructor
  · intro h
    by_contra hlt
    rcases h 0 (((a - d) + (d - b)) / 2) with h1 | h1 <;> simp only at h1 <;> linarith
  · intro h s t
    simp only
    by_cases h1 : t + d ≤ s + a
    · exact Or.inl h1
    · exact Or.inr (by linarith)

/-- The rule: every payment at the second place counts as made `d - a` later than it was, and the
earlier one wins. Whichever loses, word of the winner is there in time. -/
theorem rule_works (d a b : ℝ) (h : 2 * d ≤ a + b) (s t : ℝ) :
    (t + (d - a) < s → t + d ≤ s + a) ∧ (s ≤ t + (d - a) → s + d ≤ t + b) := by
  constructor <;> intro _ <;> linarith

/-- On average the two waits add up to at least a round trip. Take any stretch of time, `T` years long.
Add up the waits at the first place over that stretch, and those at the second place from one crossing
before it begins until one crossing after it ends. Together that comes to at least `2 * d * T`. (Over a
long time the two crossings more do not matter, so divide by `T`.) -/
theorem average_waits {d T : ℝ} (hT : 0 ≤ T) {a b : ℝ → ℝ} (ha : Measurable a)
    (hb : Measurable b) (h : NeverTwice d a b) :
    ENNReal.ofReal (2 * d * T) ≤
      (∫⁻ s in Icc 0 T, ENNReal.ofReal (a s)) + ∫⁻ t in Icc (-d) (T + d), ENNReal.ofReal (b t) := by
  classical
  -- `f s x` is 1 if the wait at time `s` is at least `x`, and `g t x` if the one at `t` is at least `2d - x`
  set f : ℝ → ℝ → ENNReal := fun s x => if x ≤ a s then 1 else 0 with hf
  set g : ℝ → ℝ → ENNReal := fun t x => if 2 * d - x ≤ b t then 1 else 0 with hg
  have mf : Measurable (Function.uncurry f) :=
    Measurable.ite (measurableSet_le measurable_snd (ha.comp measurable_fst)) measurable_const
      measurable_const
  have mg : Measurable (Function.uncurry g) :=
    Measurable.ite (measurableSet_le (measurable_const.sub measurable_snd) (hb.comp measurable_fst))
      measurable_const measurable_const
  -- each wait is at least what it adds up to over all `x` from 0 to `2d`
  have h1 : ∀ s, (∫⁻ x in Ioc 0 (2 * d), f s x) ≤ ENNReal.ofReal (a s) := by
    intro s
    have e : (fun x => f s x) = (Iic (a s)).indicator 1 := by
      ext x; simp [hf, indicator]
    rw [e, lintegral_indicator_one measurableSet_Iic, Measure.restrict_apply measurableSet_Iic]
    calc volume (Iic (a s) ∩ Ioc 0 (2 * d)) ≤ volume (Ioc 0 (a s)) :=
          measure_mono (fun x hx => ⟨hx.2.1, hx.1⟩)
      _ = ENNReal.ofReal (a s) := by simp [Real.volume_Ioc]
  have h2 : ∀ t, (∫⁻ x in Ioc 0 (2 * d), g t x) ≤ ENNReal.ofReal (b t) := by
    intro t
    have e : (fun x => g t x) = (Ici (2 * d - b t)).indicator 1 := by
      ext x
      change (if 2 * d - x ≤ b t then (1 : ENNReal) else 0) = _
      by_cases hx : 2 * d - x ≤ b t
      · have hm : x ∈ Ici (2 * d - b t) := by change 2 * d - b t ≤ x; linarith
        rw [ite_eq_left hx, indicator_of_mem hm]; rfl
      · have hm : x ∉ Ici (2 * d - b t) := by
          intro h'; change 2 * d - b t ≤ x at h'; exact hx (by linarith)
        rw [ite_eq_right hx, indicator_of_notMem hm]
    rw [e, lintegral_indicator_one measurableSet_Ici, Measure.restrict_apply measurableSet_Ici]
    calc volume (Ici (2 * d - b t) ∩ Ioc 0 (2 * d)) ≤ volume (Icc (2 * d - b t) (2 * d)) :=
          measure_mono (fun x hx => ⟨hx.1, hx.2.2⟩)
      _ = ENNReal.ofReal (b t) := by rw [Real.volume_Icc]; congr 1; ring
  -- for each `x`, at every moment one of the two waits is long enough
  have h3 : ∀ x ∈ Ioc 0 (2 * d), ENNReal.ofReal T ≤
      (∫⁻ s in Icc 0 T, f s x) + ∫⁻ t in Icc (-d) (T + d), g t x := by
    intro x hx
    have mA : MeasurableSet {s | x ≤ a s} := measurableSet_le measurable_const ha
    have mB : MeasurableSet {t | 2 * d - x ≤ b t} := measurableSet_le measurable_const hb
    have eA : (fun s => f s x) = ({s | x ≤ a s}).indicator 1 := by
      ext s; simp [hf, indicator]
    have eB : (fun t => g t x) = ({t | 2 * d - x ≤ b t}).indicator 1 := by
      ext t; simp [hg, indicator]
    rw [eA, eB, lintegral_indicator_one mA, lintegral_indicator_one mB, Measure.restrict_apply mA,
      Measure.restrict_apply mB]
    have cover : Icc 0 T ⊆ ({s | x ≤ a s} ∩ Icc 0 T) ∪
        (fun s => s + (x - d)) ⁻¹' ({t | 2 * d - x ≤ b t} ∩ Icc (-d) (T + d)) := by
      intro s hs
      rcases h s (s + (x - d)) with h' | h'
      · left; exact ⟨by simp only [mem_ofPred_eq]; linarith, hs⟩
      · right
        refine ⟨by simp only [mem_ofPred_eq]; linarith, ?_, ?_⟩
        · have := hs.1; have := hx.1; simp only; linarith
        · have := hs.2; have := hx.2; simp only; linarith
    calc ENNReal.ofReal T = volume (Icc (0 : ℝ) T) := by simp [Real.volume_Icc]
      _ ≤ volume (({s | x ≤ a s} ∩ Icc 0 T) ∪
            (fun s => s + (x - d)) ⁻¹' ({t | 2 * d - x ≤ b t} ∩ Icc (-d) (T + d))) :=
          measure_mono cover
      _ ≤ _ := measure_union_le _ _
      _ = _ := by rw [measure_preimage_add_right]
  -- add that up over all `x`, and change the order in which one adds
  calc ENNReal.ofReal (2 * d * T) = ∫⁻ _ in Ioc 0 (2 * d), ENNReal.ofReal T := by
        rw [lintegral_const, Measure.restrict_apply MeasurableSet.univ, univ_inter, Real.volume_Ioc,
          ← ENNReal.ofReal_mul hT]
        congr 1; ring
    _ ≤ ∫⁻ x in Ioc 0 (2 * d), ((∫⁻ s in Icc 0 T, f s x) + ∫⁻ t in Icc (-d) (T + d), g t x) :=
        setLIntegral_mono' measurableSet_Ioc h3
    _ = (∫⁻ x in Ioc 0 (2 * d), ∫⁻ s in Icc 0 T, f s x) +
          ∫⁻ x in Ioc 0 (2 * d), ∫⁻ t in Icc (-d) (T + d), g t x :=
        lintegral_add_left (by exact mf.lintegral_prod_left') _
    _ = (∫⁻ s in Icc 0 T, ∫⁻ x in Ioc 0 (2 * d), f s x) +
          ∫⁻ t in Icc (-d) (T + d), ∫⁻ x in Ioc 0 (2 * d), g t x := by
        rw [lintegral_lintegral_swap mf.aemeasurable, lintegral_lintegral_swap mg.aemeasurable]
    _ ≤ _ := add_le_add (lintegral_mono h1) (lintegral_mono h2)

end Waits

#print axioms Waits.fixed_waits
#print axioms Waits.rule_works
#print axioms Waits.average_waits
