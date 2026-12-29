import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic

/-!
# Two rules on boxes that allow the most

For the *Eukosmia Specification*, draft 0.1, rules 4.5 and 9.4.
Written by Claude, a model made by Anthropic (December 2026). A computer has checked it, and no person yet.

A rule *allows the most* if no other rule can keep the same promises and let more happen.

1. **How long word from afar keeps a box awake (4.5).** Two promises: the time of a box never begins later than the
   day on which the last word came in, just as with a coin, and nothing keeps it whole for longer than two periods
   after the newest day that a word has named. Of all rules that keep both, ours leaves the most in the box, on every
   day, whatever comes in, and when.
2. **When gifts between two worlds have to wait (9.4).** One promise: no gift is cut short that would be paid in full
   if the ledger waited for a message that is missing. Of all rules that keep it and go by what the ledger can see,
   ours makes gifts wait the least.
-/

namespace BoxesAllowTheMost

/-! ## 1. How long word from afar keeps a box awake -/

/-- Something that keeps a box awake, a payment or a message: the day on which it came in, and the day that it names. -/
structure Word where
  came : ℕ
  named : ℕ

/-- The newest day that any word so far has named. (The newest word stands first in the list.) -/
def newest : List Word → ℕ
  | [] => 0
  | w :: h => max (newest h) w.named

/-- Our rule: each word moves the day from which the box's age counts, but never past the day on which it came in, and
never past one period after the newest day that was named. -/
def ours (P : ℕ) : List Word → ℕ
  | [] => 0
  | w :: h => max (ours P h) (min w.came (newest (w :: h) + P))

/-- Days follow one another. -/
def InOrder : List Word → Prop
  | [] => True
  | [_] => True
  | w :: v :: h => v.came ≤ w.came ∧ InOrder (v :: h)

/-- The two promises, for any rule that says from which day a box's age counts. -/
def Keeps (P : ℕ) (rule : List Word → ℕ) : Prop :=
  rule [] = 0 ∧ ∀ w h, InOrder (w :: h) → rule (w :: h) ≤ w.came ∧ rule (w :: h) + P ≤ newest (w :: h) + 2 * P

theorem ours_keeps_both (P : ℕ) : Keeps P (ours P) := by
  refine ⟨rfl, fun w h => ?_⟩
  induction h generalizing w with
  | nil => intro _; simp only [ours, newest]; omega
  | cons v h ih =>
    intro ho
    have := ih v ho.2
    have h1 := ho.1
    have : newest (v :: h) ≤ newest (w :: v :: h) := le_max_left _ _
    show max (ours P (v :: h)) (min w.came (newest (w :: v :: h) + P)) ≤ w.came ∧
      max (ours P (v :: h)) (min w.came (newest (w :: v :: h) + P)) + P ≤ newest (w :: v :: h) + 2 * P
    omega

/-- No other rule with these promises lets a box's time begin later. -/
theorem no_later (P : ℕ) (rule : List Word → ℕ) (hr : Keeps P rule) :
    ∀ h, InOrder h → rule h ≤ ours P h := by
  intro h ho
  cases h with
  | nil => simp [hr.1]
  | cons w h =>
    have := hr.2 w h ho
    show _ ≤ max (ours P h) (min w.came (newest (w :: h) + P))
    omega

/-- What is left of a coin at age `a`, in parts of `P ^ 2`: all of it for a period, and nothing after two. -/
def left (P a : ℕ) : ℚ := ((P ^ 2 - (a - P) ^ 2 : ℕ) : ℚ)

/-- The part of a box that outlasts the night on which its age goes from `a` to `a + 1`. -/
def share (P a : ℕ) : ℚ := left P (a + 1) / left P a

theorem share_nonneg (P a : ℕ) : 0 ≤ share P a := by unfold share left; positivity

/-- The older a box is, the larger the part that it loses in one night. -/
theorem share_antitone (P : ℕ) {a b : ℕ} (hab : a ≤ b) : share P b ≤ share P a := by
  unfold share left
  by_cases hb : P ≤ b + 1 - P
  · have : P ^ 2 - (b + 1 - P) ^ 2 = 0 := Nat.sub_eq_zero_of_le (Nat.pow_le_pow_left hb 2)
    rw [this]; simp only [Nat.cast_zero, zero_div]; positivity
  · have hb' : b + 1 - P < P := by omega
    have e : ∀ x, x < P → ((P ^ 2 - x ^ 2 : ℕ) : ℚ) = (P : ℚ) ^ 2 - (x : ℚ) ^ 2 := by
      intro x hx; rw [Nat.cast_sub (Nat.pow_le_pow_left hx.le 2)]; push_cast; ring
    rw [e _ hb', e (b - P) (by omega), e (a + 1 - P) (by omega), e (a - P) (by omega)]
    have pos : ∀ x : ℕ, x < P → (0 : ℚ) < (P : ℚ) ^ 2 - (x : ℚ) ^ 2 := by
      intro x hx; have : (x : ℚ) < P := by exact_mod_cast hx
      have : (0 : ℚ) ≤ x := by positivity
      nlinarith
    rw [div_le_div_iff₀ (pos _ (by omega)) (pos _ (by omega))]
    rcases Nat.lt_or_ge a P with ha | ha
    · have h1 : a - P = 0 := by omega
      have h2 : a + 1 - P = 0 := by omega
      rw [h1, h2]
      have h3 : ((b - P : ℕ) : ℚ) ^ 2 ≤ ((b + 1 - P : ℕ) : ℚ) ^ 2 :=
        pow_le_pow_left₀ (by positivity) (by exact_mod_cast (by omega : b - P ≤ b + 1 - P)) 2
      have h4 := mul_le_mul_of_nonneg_left h3 (by positivity : (0 : ℚ) ≤ (P : ℚ) ^ 2)
      simp only [Nat.cast_zero]; linarith
    · obtain ⟨u, rfl⟩ := Nat.exists_eq_add_of_le ha
      obtain ⟨v, rfl⟩ := Nat.exists_eq_add_of_le (ha.trans hab)
      have h1 : P + u - P = u := by omega
      have h2 : P + u + 1 - P = u + 1 := by omega
      have h3 : P + v - P = v := by omega
      have h4 : P + v + 1 - P = v + 1 := by omega
      rw [h1, h2, h3, h4]
      have huv : (u : ℚ) ≤ v := by exact_mod_cast (by omega : u ≤ v)
      have hu : (0 : ℚ) ≤ u := by positivity
      push_cast
      nlinarith [mul_nonneg (sub_nonneg.mpr huv) (by positivity : (0 : ℚ) ≤ 2 * u * v + u + v),
        mul_nonneg (sub_nonneg.mpr huv) (by positivity : (0 : ℚ) ≤ 2 * (P : ℚ) ^ 2)]

/-- What is left of one coin in a box, morning after morning. `words t` are all that came in up to the evening of
day `t`, and `rule` says from which day the box's age counts then. -/
def box (P : ℕ) (rule : List Word → ℕ) (words : ℕ → List Word) : ℕ → ℚ
  | 0 => 1
  | t + 1 => box P rule words t * share P (t - rule (words t))

theorem box_nonneg (P : ℕ) (rule) (words) (t : ℕ) : 0 ≤ box P rule words t := by
  induction t with
  | zero => simp [box]
  | succ t ih => exact mul_nonneg ih (share_nonneg _ _)

/-- **Of all rules that keep both promises, ours leaves the most in the box, on every day, whatever comes in.** -/
theorem ours_leaves_the_most (P : ℕ) (rule : List Word → ℕ) (hr : Keeps P rule) (words : ℕ → List Word)
    (ho : ∀ t, InOrder (words t)) : ∀ t, box P rule words t ≤ box P (ours P) words t := by
  intro t
  induction t with
  | zero => simp [box]
  | succ t ih =>
    exact mul_le_mul ih (share_antitone P (Nat.sub_le_sub_left (no_later P rule hr _ (ho t)) t))
      (share_nonneg _ _) (box_nonneg _ _ _ _)

/-! ## 2. When gifts between two worlds have to wait -/

/-- What the ledger can see when a message comes in: what lies in that world's box, what is new in the message, and
whether a message on which it builds is still missing. -/
structure Seen where
  holds : ℕ
  new : ℕ
  missing : Bool

/-- What the missing messages will bring, nobody here can know. If none is missing, it is nothing. -/
def Possible (s : Seen) (brings : ℕ) : Prop := s.missing = false → brings = 0

/-- The promise: no gift is cut short that would be paid in full if the ledger waited. -/
def CutsNothingShort (counts : Seen → Prop) : Prop :=
  ∀ s brings, Possible s brings → counts s → s.holds < s.new → ¬ s.new ≤ s.holds + brings

/-- Our rule: the gifts wait only if the box cannot pay for them and something is missing. -/
def oursCounts (s : Seen) : Prop := s.new ≤ s.holds ∨ s.missing = false

theorem ours_cuts_nothing_short : CutsNothingShort oursCounts := by
  rintro s b hb (h | h) hs hle
  · omega
  · have := hb h; omega

/-- **Of all rules that keep this promise, ours makes gifts wait the least.** (It takes for granted that a rule goes by
these three things. One that also looked into the giver's box could tell in a few cases that waiting is no use.) -/
theorem ours_waits_the_least (other : Seen → Prop) (h : CutsNothingShort other) :
    ∀ s, other s → oursCounts s := by
  intro s hs
  by_contra hn
  simp only [oursCounts, not_or, not_le] at hn
  exact h s s.new (fun hm => absurd hm hn.2) hs hn.1 (by omega)

end BoxesAllowTheMost

#print axioms BoxesAllowTheMost.ours_keeps_both
#print axioms BoxesAllowTheMost.ours_leaves_the_most
#print axioms BoxesAllowTheMost.ours_waits_the_least
