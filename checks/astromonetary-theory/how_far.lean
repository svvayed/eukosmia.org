import Mathlib

/-!
# How far does a promise reach, if nobody can enforce it?

Goods cost their sender `c` and are worth `v` to whoever receives them. They take `s` steps to cross
to the other place, and word and money take `d`. A gain counts `δ` times as much for each step that
it comes later. The steps may be as short as you like: years, days or seconds.

Whoever walks away gets nothing more, except what the other side has sent before it could know. So
nobody walks away only if, at every step, what they would save is no more than what they would lose.

* `on_trust`     if neither of two people can be held to their word, they can keep up a trade exactly
                 as long as `c` is at most `v * δ ^ (2 * (s + d))`, whatever they send, and when. That
                 is for trades that stay below some size. If they may grow by the factor `γ` in each
                 step, it is `v * δ ^ (s + d) * (δ * γ) ^ (s + d)`, so trust reaches somewhat farther
* `seller_free`, `buyer_free`
                 if one of the two can be held to their word, it is `v * δ ^ (s + d)`, whichever it is
* `both_held`    and if both can be held to it, it is no more than that. So one is enough
* `half_as_far`  so for goods that travel as fast as word does, trust reaches exactly half as far as a
                 contract that can be enforced against one side
* `ring`         in a ring of givers, where each gives to the next one, and whoever gives to somebody
                 hears `w` steps later that they have stopped, it is `v * δ ^ (d + w)`
* `twice_as_far` so if everybody can judge a gift as it leaves (`w = d`), neighbors can live exactly
                 twice as far apart as if only its receiver can judge it, and complains (`w = 3 * d`)

What it takes for granted: that everybody is equally patient, that nothing gets lost, that whatever
arrives can be judged at once, that money earns nothing on its way, and that the trade has no last
day. The argument that nobody can do better by another threat than to stop for good is in the paper.

To run it: put it into a project with Mathlib (for Lean 4.34.0), and type
`lake env lean how_far.lean`. It ends with a list of the axioms used.
Written by an AI (Claude, December 2026). A computer has checked it, and no person yet.
-/

open Finset

namespace HowFar

/-- What all that is still to be sent from step `t` on is worth as of step 0, if a gain counts `δ`
times as much for each step that it comes later. -/
noncomputable def rest (δ : ℝ) (x : ℕ → ℝ) (t : ℕ) : ℝ := ∑' n, δ ^ (t + n) * x (t + n)

/-- What somebody sends, step by step. It may grow, but by no more than the factor `γ` a step. -/
structure Stream (γ : ℝ) where
  sent : ℕ → ℝ
  nonneg : ∀ n, 0 ≤ sent n
  most : ℝ
  le : ∀ n, sent n ≤ most * γ ^ n

variable {δ γ c v : ℝ} {s d w : ℕ}

section
variable (hδ : 0 < δ) (hγ : 0 < γ) (h1 : δ * γ < 1)
include hδ hγ h1

lemma Stream.summable (x : Stream γ) (t : ℕ) : Summable fun n => δ ^ (t + n) * x.sent (t + n) := by
  refine Summable.of_nonneg_of_le (fun n => mul_nonneg (by positivity) (x.nonneg _)) (fun n => ?_)
    ((summable_geometric_of_lt_one (by positivity) h1).mul_left (x.most * (δ * γ) ^ t))
  calc δ ^ (t + n) * x.sent (t + n) ≤ δ ^ (t + n) * (x.most * γ ^ (t + n)) :=
        mul_le_mul_of_nonneg_left (x.le _) (by positivity)
    _ = x.most * (δ * γ) ^ t * (δ * γ) ^ n := by rw [mul_assoc, ← pow_add, mul_pow]; ring

lemma Stream.rest_le (x : Stream γ) (t : ℕ) :
    rest δ x.sent t ≤ x.most / (1 - δ * γ) * (δ * γ) ^ t := by
  have h := (summable_geometric_of_lt_one (by positivity) h1).mul_left (x.most * (δ * γ) ^ t)
  calc rest δ x.sent t ≤ ∑' n, x.most * (δ * γ) ^ t * (δ * γ) ^ n := by
        refine (x.summable hδ hγ h1 t).tsum_le_tsum (fun n => ?_) h
        calc δ ^ (t + n) * x.sent (t + n) ≤ δ ^ (t + n) * (x.most * γ ^ (t + n)) :=
              mul_le_mul_of_nonneg_left (x.le _) (by positivity)
          _ = x.most * (δ * γ) ^ t * (δ * γ) ^ n := by rw [mul_assoc, ← pow_add, mul_pow]; ring
    _ = x.most / (1 - δ * γ) * (δ * γ) ^ t := by
        rw [tsum_mul_left, tsum_geometric_of_lt_one (by positivity) h1]; ring

lemma Stream.rest_pos (x : Stream γ) {n : ℕ} (h : 0 < x.sent n) : 0 < rest δ x.sent 0 := by
  refine (x.summable hδ hγ h1 0).tsum_pos (fun i => mul_nonneg (by positivity) (x.nonneg _)) n ?_
  rw [zero_add]
  positivity

lemma Stream.rest_anti (x : Stream γ) : Antitone (rest δ x.sent) := by
  refine antitone_nat_of_succ_le fun t => ?_
  have h := (x.summable hδ hγ h1 t).tsum_eq_zero_add
  have h2 : rest δ x.sent (t + 1) = ∑' n, δ ^ (t + (n + 1)) * x.sent (t + (n + 1)) := by
    unfold rest
    exact tsum_congr fun n => by rw [show t + 1 + n = t + (n + 1) by omega]
  have h3 : 0 ≤ δ ^ (t + 0) * x.sent (t + 0) := mul_nonneg (by positivity) (x.nonneg _)
  rw [h2]
  unfold rest
  linarith

end

/-- Sending `a` in the first step, and `γ` times as much in each step as in the one before. -/
def steady (a : ℝ) (ha : 0 ≤ a) (hγ : 0 < γ) : Stream γ where
  sent n := a * γ ^ n
  nonneg n := by positivity
  most := a
  le _ := le_rfl

lemma rest_steady (hδ : 0 < δ) (h1 : δ * γ < 1) (a : ℝ) (ha : 0 ≤ a) (hγ : 0 < γ) (t : ℕ) :
    rest δ (steady a ha hγ).sent t = a / (1 - δ * γ) * (δ * γ) ^ t := by
  have h : ∀ n, δ ^ (t + n) * (steady a ha hγ).sent (t + n) = a * (δ * γ) ^ t * (δ * γ) ^ n := by
    intro n
    change δ ^ (t + n) * (a * γ ^ (t + n)) = _
    rw [mul_assoc, ← pow_add, mul_pow]
    ring
  unfold rest
  rw [tsum_congr h, tsum_mul_left, tsum_geometric_of_lt_one (by positivity) h1]
  ring

/-- Sending `a`, once, in step `m`. -/
noncomputable def once (m : ℕ) (a : ℝ) (ha : 0 ≤ a) (hγ : 0 < γ) : Stream γ where
  sent n := if n = m then a else 0
  nonneg n := by split_ifs <;> simp [ha]
  most := a / γ ^ m
  le n := by
    split_ifs with h
    · rw [h, div_mul_cancel₀ _ (by positivity)]
    · positivity

lemma rest_once (m : ℕ) (a : ℝ) (ha : 0 ≤ a) (hγ : 0 < γ) (t : ℕ) :
    rest δ (once m a ha hγ).sent t = if t ≤ m then δ ^ m * a else 0 := by
  have h : ∀ n, (once m a ha hγ).sent n = if n = m then a else 0 := fun _ => rfl
  unfold rest
  by_cases ht : t ≤ m
  · rw [ite_eq_left ht, tsum_eq_single (m - t)]
    · rw [show t + (m - t) = m by omega, h, ite_eq_left rfl]
    · intro n hn
      rw [h, ite_eq_right (by omega), mul_zero]
  · rw [ite_eq_right ht]
    refine (tsum_congr fun n => ?_).trans tsum_zero
    rw [h, ite_eq_right (by omega), mul_zero]

/-- **The one step behind all of it.** If what somebody would still give from step `t` on is worth it
only for the sake of what comes `b` steps later, and so on without end, then the gain has to pay for
all those waits, because nothing grows beyond every bound. -/
lemma wait {S : ℕ → ℝ} {k K ρ : ℝ} {b : ℕ} (hc : 0 < c) (hk : 0 ≤ k) (hρ : 0 ≤ ρ)
    (start : 0 < S 0) (le : ∀ t, S t ≤ K * ρ ^ t) (step : ∀ t, c * S t ≤ k * S (t + b)) :
    c ≤ k * ρ ^ b := by
  by_contra h
  have h : k * ρ ^ b < c := not_le.1 h
  have far : ∀ n : ℕ, S 0 ≤ (k / c) ^ n * S (n * b) := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      have h2 : S (n * b) ≤ k / c * S ((n + 1) * b) := by
        rw [div_mul_eq_mul_div, le_div_iff₀ hc, add_mul, one_mul, mul_comm]
        exact step (n * b)
      calc S 0 ≤ (k / c) ^ n * S (n * b) := ih
        _ ≤ (k / c) ^ n * (k / c * S ((n + 1) * b)) :=
            mul_le_mul_of_nonneg_left h2 (by positivity)
        _ = (k / c) ^ (n + 1) * S ((n + 1) * b) := by ring
  have small : ∀ n : ℕ, S 0 ≤ K * (k * ρ ^ b / c) ^ n := by
    intro n
    calc S 0 ≤ (k / c) ^ n * S (n * b) := far n
      _ ≤ (k / c) ^ n * (K * ρ ^ (n * b)) := mul_le_mul_of_nonneg_left (le _) (by positivity)
      _ = K * (k * ρ ^ b / c) ^ n := by
          rw [mul_comm n b, pow_mul, mul_div_right_comm, mul_pow (k / c)]; ring
  have lim : Filter.Tendsto (fun n : ℕ => K * (k * ρ ^ b / c) ^ n) Filter.atTop (nhds (K * 0)) :=
    (tendsto_pow_atTop_nhds_zero_of_lt_one (by positivity) ((div_lt_one hc).2 h)).const_mul K
  rw [mul_zero] at lim
  exact absurd (ge_of_tendsto' lim small) (not_le.2 start)

/-- A plan for a trade: which goods leave in each step, and how much money. -/
structure Trade (γ : ℝ) where
  goods : Stream γ
  money : Stream γ
  something : ∃ n, 0 < goods.sent n

/-- **The seller never gains by walking away.** If she sends nothing from step `t` on, the buyer sees
it `s` steps later, when the goods fail to come. All the money that he has sent before that still
reaches her. So she saves what her goods would have cost, and loses the money that he would have sent
from step `t + s` on, which takes `d` steps to reach her. -/
def Trade.SellerStays (D : Trade γ) (δ c : ℝ) (s d : ℕ) : Prop :=
  ∀ t, c * rest δ D.goods.sent t ≤ δ ^ d * rest δ D.money.sent (t + s)

/-- **The buyer never gains by walking away.** If he pays nothing from step `t` on, the seller sees it
`d` steps later, and the goods that she has sent before that still reach him. -/
def Trade.BuyerStays (D : Trade γ) (δ v : ℝ) (s d : ℕ) : Prop :=
  ∀ t, rest δ D.money.sent t ≤ v * δ ^ s * rest δ D.goods.sent (t + d)

/-- The seller gains, reckoned from the first day. -/
def Trade.SellerGains (D : Trade γ) (δ c : ℝ) (d : ℕ) : Prop :=
  c * rest δ D.goods.sent 0 ≤ δ ^ d * rest δ D.money.sent 0

/-- The buyer gains, reckoned from the first day. -/
def Trade.BuyerGains (D : Trade γ) (δ v : ℝ) (s : ℕ) : Prop :=
  rest δ D.money.sent 0 ≤ v * δ ^ s * rest δ D.goods.sent 0

variable (hv : 0 < v) (hδ : 0 < δ) (hγ : 0 < γ) (h1 : δ * γ < 1)
include hv hδ hγ h1

/-- **On trust.** Neither can be held to their word, so neither may ever gain by walking away. -/
theorem on_trust (hc : 0 < c) : (∃ D : Trade γ, D.SellerStays δ c s d ∧ D.BuyerStays δ v s d)
    ↔ c ≤ v * δ ^ (s + d) * (δ * γ) ^ (s + d) := by
  constructor
  · rintro ⟨D, seller, buyer⟩
    obtain ⟨n, hn⟩ := D.something
    refine wait hc (by positivity) (by positivity) (D.goods.rest_pos hδ hγ h1 hn)
      (D.goods.rest_le hδ hγ h1) fun t => ?_
    calc c * rest δ D.goods.sent t ≤ δ ^ d * rest δ D.money.sent (t + s) := seller t
      _ ≤ δ ^ d * (v * δ ^ s * rest δ D.goods.sent (t + s + d)) :=
          mul_le_mul_of_nonneg_left (buyer _) (by positivity)
      _ = v * δ ^ (s + d) * rest δ D.goods.sent (t + (s + d)) := by rw [add_assoc, pow_add]; ring
  · intro h
    have h2 : 0 < 1 - δ * γ := by linarith
    refine ⟨⟨steady 1 zero_le_one hγ, steady (v * δ ^ s * (δ * γ) ^ d) (by positivity) hγ,
      0, by norm_num [steady]⟩, fun t => ?_, fun t => ?_⟩
    · simp only [rest_steady hδ h1]
      have h3 : 0 ≤ (δ * γ) ^ t / (1 - δ * γ) := by positivity
      have h4 := mul_le_mul_of_nonneg_right h h3
      calc c * (1 / (1 - δ * γ) * (δ * γ) ^ t) = c * ((δ * γ) ^ t / (1 - δ * γ)) := by ring
        _ ≤ _ := h4
        _ = _ := by rw [pow_add, pow_add, pow_add]; ring
    · simp only [rest_steady hδ h1]
      exact le_of_eq (by rw [pow_add]; ring)

/-- **The buyer can be held to his word, and the seller cannot.** Then he only has to gain when they
begin, and she must never gain by walking away. -/
theorem seller_free : (∃ D : Trade γ, D.SellerStays δ c s d ∧ D.BuyerGains δ v s)
    ↔ c ≤ v * δ ^ (s + d) := by
  constructor
  · rintro ⟨D, seller, buyer⟩
    obtain ⟨n, hn⟩ := D.something
    have pos := D.goods.rest_pos hδ hγ h1 hn
    refine le_of_mul_le_mul_right ?_ pos
    calc c * rest δ D.goods.sent 0 ≤ δ ^ d * rest δ D.money.sent (0 + s) := seller 0
      _ ≤ δ ^ d * rest δ D.money.sent 0 :=
          mul_le_mul_of_nonneg_left (D.money.rest_anti hδ hγ h1 (Nat.zero_le _)) (by positivity)
      _ ≤ δ ^ d * (v * δ ^ s * rest δ D.goods.sent 0) :=
          mul_le_mul_of_nonneg_left buyer (by positivity)
      _ = v * δ ^ (s + d) * rest δ D.goods.sent 0 := by rw [pow_add]; ring
  · -- she sends the goods, and he pays all that they're worth to him as soon as they have come
    intro h
    refine ⟨⟨once 0 1 zero_le_one hγ, once s v hv.le hγ, 0, by simp [once]⟩, fun t => ?_, ?_⟩
    · simp only [rest_once]
      rcases Nat.eq_zero_or_pos t with rfl | ht
      · simp only [le_refl, ite_true, zero_add]
        calc c * (δ ^ 0 * 1) = c := by ring
          _ ≤ v * δ ^ (s + d) := h
          _ = δ ^ d * (δ ^ s * v) := by rw [pow_add]; ring
      · rw [ite_eq_right (by omega), ite_eq_right (by omega)]; simp
    · simp only [Trade.BuyerGains, rest_once, Nat.zero_le, ite_true]
      exact le_of_eq (by ring)

/-- **The seller can be held to her word, and the buyer cannot.** Then he goes first. -/
theorem buyer_free : (∃ D : Trade γ, D.SellerGains δ c d ∧ D.BuyerStays δ v s d)
    ↔ c ≤ v * δ ^ (s + d) := by
  constructor
  · rintro ⟨D, seller, buyer⟩
    obtain ⟨n, hn⟩ := D.something
    have pos := D.goods.rest_pos hδ hγ h1 hn
    refine le_of_mul_le_mul_right ?_ pos
    calc c * rest δ D.goods.sent 0 ≤ δ ^ d * rest δ D.money.sent 0 := seller
      _ ≤ δ ^ d * (v * δ ^ s * rest δ D.goods.sent (0 + d)) :=
          mul_le_mul_of_nonneg_left (buyer 0) (by positivity)
      _ ≤ δ ^ d * (v * δ ^ s * rest δ D.goods.sent 0) := by
          gcongr
          exact D.goods.rest_anti hδ hγ h1 (Nat.zero_le _)
      _ = v * δ ^ (s + d) * rest δ D.goods.sent 0 := by rw [pow_add]; ring
  · -- he pays as much as he can, and she sends the goods as soon as the money has come
    intro h
    refine ⟨⟨once d 1 zero_le_one hγ, once 0 (v * δ ^ (s + d)) (by positivity) hγ,
      d, by simp [once]⟩, ?_, fun t => ?_⟩
    · simp only [Trade.SellerGains, rest_once, Nat.zero_le, ite_true]
      calc c * (δ ^ d * 1) ≤ v * δ ^ (s + d) * (δ ^ d * 1) :=
            mul_le_mul_of_nonneg_right h (by positivity)
        _ = _ := by ring
    · simp only [rest_once]
      rcases Nat.eq_zero_or_pos t with rfl | ht
      · simp only [le_refl, ite_true, zero_add]
        exact le_of_eq (by rw [pow_add]; ring)
      · rw [ite_eq_right (by omega), ite_eq_right (by omega)]; simp

/-- **Holding both to their word brings no more than holding one of them.** -/
theorem both_held : (∃ D : Trade γ, D.SellerGains δ c d ∧ D.BuyerGains δ v s)
    ↔ c ≤ v * δ ^ (s + d) := by
  constructor
  · rintro ⟨D, seller, buyer⟩
    obtain ⟨n, hn⟩ := D.something
    refine le_of_mul_le_mul_right ?_ (D.goods.rest_pos hδ hγ h1 hn)
    calc c * rest δ D.goods.sent 0 ≤ δ ^ d * rest δ D.money.sent 0 := seller
      _ ≤ δ ^ d * (v * δ ^ s * rest δ D.goods.sent 0) :=
          mul_le_mul_of_nonneg_left buyer (by positivity)
      _ = v * δ ^ (s + d) * rest δ D.goods.sent 0 := by rw [pow_add]; ring
  · intro h
    obtain ⟨D, seller, buyer⟩ := (seller_free hv hδ hγ h1).2 h
    refine ⟨D, (seller 0).trans ?_, buyer⟩
    exact mul_le_mul_of_nonneg_left (D.money.rest_anti hδ hγ h1 (Nat.zero_le _)) (by positivity)

/-- **A ring of givers.** Everybody gives to the next one, and `giver i` is the one who gives to `i`.
If `i` stops in step `t`, that one hears of it `w` steps later, and its last gifts take another `d` to
arrive. So `i` saves what its own gifts cost, and loses what would have been sent to it from step
`t + w` on. It makes no difference how many there are. -/
theorem ring {ι : Type*} [Fintype ι] [Nonempty ι] (giver : Equiv.Perm ι) (hc : 0 < c) :
    (∃ x : ι → Stream γ, (∃ i n, 0 < (x i).sent n) ∧
      ∀ i t, c * rest δ (x i).sent t ≤ v * δ ^ d * rest δ (x (giver i)).sent (t + w))
    ↔ c ≤ v * δ ^ d * (δ * γ) ^ w := by
  constructor
  · rintro ⟨x, ⟨i, n, hn⟩, stays⟩
    have nonneg : ∀ j t, 0 ≤ rest δ (x j).sent t := fun j t =>
      tsum_nonneg fun n => mul_nonneg (by positivity) ((x j).nonneg _)
    refine wait (S := fun t => ∑ j, rest δ (x j).sent t) (K := ∑ j, (x j).most / (1 - δ * γ))
      hc (by positivity) (by positivity) ?_ (fun t => ?_) fun t => ?_
    · exact sum_pos' (fun j _ => nonneg j 0) ⟨i, mem_univ i, (x i).rest_pos hδ hγ h1 hn⟩
    · rw [sum_mul]
      exact sum_le_sum fun j _ => (x j).rest_le hδ hγ h1 t
    · rw [mul_sum, ← Equiv.sum_comp giver fun j => rest δ (x j).sent (t + w), mul_sum]
      exact sum_le_sum fun j _ => stays j t
  · intro h
    have h2 : 0 < 1 - δ * γ := by linarith
    refine ⟨fun _ => steady 1 zero_le_one hγ, ⟨Classical.arbitrary ι, 0, by norm_num [steady]⟩,
      fun _ t => ?_⟩
    simp only [rest_steady hδ h1]
    have h3 : 0 ≤ (δ * γ) ^ t / (1 - δ * γ) := by positivity
    calc c * (1 / (1 - δ * γ) * (δ * γ) ^ t) = c * ((δ * γ) ^ t / (1 - δ * γ)) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right h h3
      _ = _ := by rw [pow_add]; ring

omit hγ h1 in
/-- **Trust reaches half as far.** For goods that travel as fast as word does, and trades that stay
below some size: two people can keep up a trade on trust across `d` steps exactly if they could do so
across twice as many with one of them held to their word. -/
theorem half_as_far (hc : 0 < c) (hδ1 : δ < 1) (d : ℕ) :
    (∃ D : Trade 1, D.SellerStays δ c d d ∧ D.BuyerStays δ v d d)
    ↔ ∃ D : Trade 1, D.SellerStays δ c (2 * d) (2 * d) ∧ D.BuyerGains δ v (2 * d) := by
  have h : δ * 1 < 1 := by linarith
  rw [on_trust hv hδ one_pos h hc, seller_free hv hδ one_pos h, mul_one, mul_assoc, ← pow_add]
  rw [show d + d + (d + d) = 2 * d + 2 * d by ring]

omit hγ h1 in
/-- **Neighbors in a ring can live twice as far apart if everybody can judge.** If only the receiver
of a gift can judge it, and complains, then word of a stop takes `3 * d` steps to whoever gives to the
one who has stopped: one crossing until the receiver sees it, and two until the complaint is there.
If everybody can judge a gift as it leaves, it takes `d`. -/
theorem twice_as_far {ι : Type*} [Fintype ι] [Nonempty ι] (giver : Equiv.Perm ι) (hc : 0 < c)
    (hδ1 : δ < 1) (d : ℕ) :
    (∃ x : ι → Stream 1, (∃ i n, 0 < (x i).sent n) ∧
      ∀ i t, c * rest δ (x i).sent t ≤ v * δ ^ d * rest δ (x (giver i)).sent (t + 3 * d))
    ↔ ∃ x : ι → Stream 1, (∃ i n, 0 < (x i).sent n) ∧
      ∀ i t, c * rest δ (x i).sent t ≤ v * δ ^ (2 * d) * rest δ (x (giver i)).sent (t + 2 * d) := by
  have h : δ * 1 < 1 := by linarith
  rw [ring hv hδ one_pos h giver hc, ring hv hδ one_pos h giver hc, mul_one, mul_assoc, mul_assoc,
    ← pow_add, ← pow_add]
  rw [show d + 3 * d = 2 * d + 2 * d by ring]

end HowFar

#print axioms HowFar.on_trust
#print axioms HowFar.seller_free
#print axioms HowFar.buyer_free
#print axioms HowFar.both_held
#print axioms HowFar.half_as_far
#print axioms HowFar.ring
#print axioms HowFar.twice_as_far
