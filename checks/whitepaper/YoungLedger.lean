import Mathlib

/-!
# What does it take to pay the miners of a young ledger?

(Eukosmia, draft 0.1: Appendix B of the whitepaper, *What a young ledger lacks*.)

On a new ledger, lost coins begin to pay the miners only after a *term* of 26 years, and so do the fees,
which belong to nobody. (New coins can help, and `new_coins.py` says how much. They're left out here.) So suppose that
whoever brings coins there adds a small share `q` of them to the miners' *pot*, as long as the pot
holds less than that share of all the coins there. Out of the pot, the miners get a fixed share of the coins in use in every step,
the *low mark*. When is that enough?

* `never_dry`    the pot never runs dry, however fast the ledger grows or shrinks, if in every single
                 step at least as much gets lost as the low mark asks for beyond the fees, and if `q`
                 is at least what it costs to protect a coin until what got lost has come back
* `decayed_sum`     by our rule for how lost coins come back, that time comes to no more than five thirds
                 of a term
* `one_in_sixty` so with our numbers a sixtieth is enough. (Our fees decay like lost coins, so they
                 count as `lost`, and `fees`, which would reach the pot at once, is 0)
* `share_of_pot` the pot may also pay out a fixed share of what it holds, if that's more
* `simple`       whatever comes, there is such a ledger, so all of this is about something

The steps may be as short or as long as you like: blocks, days or months. *What it leaves out:* a real
ledger can't tell lost coins from those in use until they've come back, so its pot would have to
protect both. For that we have only calculations, and no proof.

To run it: put it into a project with Mathlib (for Lean 4.34.0), and type
`lake env lean YoungLedger.lean`. It ends with a list of the axioms used.
Written by Claude, a model made by Anthropic (December 2026). A computer has checked it, and no person yet.
-/

open Finset

namespace YoungLedger

/-- What happens on a ledger, step by step. `shed j` is the share of its worth that a lost coin has
given back to the pot `j` steps after it got lost. -/
structure Ledger (q mark fees : ℝ) (shed : ℕ → ℝ) where
  /-- the coins in use when a step begins -/
  use : ℕ → ℝ
  /-- the coins that come from elsewhere in this step -/
  come : ℕ → ℝ
  /-- how many of those go into the pot -/
  toll : ℕ → ℝ
  /-- the coins that leave -/
  go : ℕ → ℝ
  /-- the coins in use once all have come and gone -/
  here : ℕ → ℝ
  /-- the coins that get lost -/
  lost : ℕ → ℝ
  /-- what the pot pays the miners beyond the low mark, if it's rich enough -/
  extra : ℕ → ℝ
  /-- what the pot holds when a step begins -/
  pot : ℕ → ℝ
  use_nonneg : ∀ n, 0 ≤ use n
  come_nonneg : ∀ n, 0 ≤ come n
  toll_nonneg : ∀ n, 0 ≤ toll n
  go_nonneg : ∀ n, 0 ≤ go n
  here_nonneg : ∀ n, 0 ≤ here n
  extra_nonneg : ∀ n, 0 ≤ extra n
  here_eq : ∀ n, here n = use n + come n - toll n - go n
  /-- at the start the pot holds its share, for instance because there's nothing there yet -/
  start : q * use 0 ≤ pot 0
  /-- **the toll** is due as long as the pot holds less than its share of all the coins there, those
  that are just arriving included -/
  toll_on : ∀ n, pot n < q * (use n + come n) → q * come n ≤ toll n
  /-- in every single step, at least so much gets lost -/
  lost_enough : ∀ n, (mark - fees) * here n ≤ lost n
  /-- fees go out of use, the miners' pay comes into use, and what gets lost is out of use -/
  use_next : ∀ n, use (n + 1) = here n - fees * here n + (mark * here n + extra n) - lost n
  /-- the pot gets the toll, the fees, and what all lost coins shed in this step, and pays the miners -/
  pot_next : ∀ n, pot (n + 1) = pot n + toll n + fees * here n
    + (∑ s ∈ range (n + 1), lost s * shed (n + 1 - s) - ∑ s ∈ range n, lost s * shed (n - s))
    - (mark * here n + extra n)
  /-- it pays more than the low mark only if it still holds its share afterwards -/
  rich : ∀ n, 0 < extra n → q * use (n + 1) ≤ pot (n + 1)

variable {q mark fees : ℝ} {shed : ℕ → ℝ}

/-- **The pot never runs dry.** So the miners always get the low mark, whatever comes and goes. -/
theorem never_dry (hq : 0 ≤ q) (hm : 0 ≤ mark - fees) (mono : Monotone shed)
    (nonneg : ∀ j, 0 ≤ shed j) (le_one : ∀ j, shed j ≤ 1)
    (enough : ∀ N, (mark - fees) * ∑ j ∈ range N, (1 - shed (j + 1)) ≤ q)
    (L : Ledger q mark fees shed) (n : ℕ) : 0 ≤ L.pot n := by
  classical
  by_cases good : q * L.use n ≤ L.pot n
  · exact (mul_nonneg hq (L.use_nonneg n)).trans good
  -- the clock starts at the last step `k` at which the pot held its share
  let P : ℕ → Prop := fun k => q * L.use k ≤ L.pot k
  let k := Nat.findGreatest P n
  have hk : P k := Nat.findGreatest_spec (P := P) (Nat.zero_le n) L.start
  have hkn : k ≤ n := Nat.findGreatest_le n
  have bad : ∀ s, k < s → s ≤ n → L.pot s < q * L.use s := fun s h1 h2 =>
    not_le.1 (Nat.findGreatest_is_greatest (P := P) h1 h2)
  have hkn' : k < n := lt_of_le_of_ne hkn fun e => good (e ▸ hk)
  -- since then the pot has paid no more than the low mark, and all who came have paid the toll
  have noextra : ∀ s, k ≤ s → s < n → L.extra s = 0 := fun s h1 h2 =>
    le_antisymm (not_lt.1 fun h => absurd (L.rich s h) (not_le.2 (bad (s + 1) (by omega) (by omega))))
      (L.extra_nonneg s)
  have on : ∀ s, k < s → s < n → q * L.come s ≤ L.toll s := fun s h1 h2 =>
    L.toll_on s ((bad s h1 h2.le).trans_le
      (mul_le_mul_of_nonneg_left (by linarith [L.come_nonneg s]) hq))
  have first : q * (L.use k + L.come k) ≤ L.pot k + L.toll k := by
    by_cases h : L.pot k < q * (L.use k + L.come k)
    · have h1 := L.toll_on k h
      have h2 : q * L.use k ≤ L.pot k := hk
      rw [mul_add]
      linarith
    · linarith [L.toll_nonneg k, not_lt.1 h]
  have lost_nonneg : ∀ s, 0 ≤ L.lost s := fun s =>
    (mul_nonneg hm (L.here_nonneg s)).trans (L.lost_enough s)
  -- the coins in use have grown only by those who came
  have grown : ∀ s, k ≤ s → s ≤ n → L.use s ≤ L.use k + ∑ i ∈ Ico k s, L.come i := by
    intro s hs
    induction s, hs using Nat.le_induction with
    | base => intro _; simp
    | succ s hs ih =>
      intro h
      have h1 := ih (by omega)
      have h2 := L.use_next s
      have h3 := L.lost_enough s
      have h4 := L.here_eq s
      rw [noextra s hs (by omega)] at h2
      rw [sum_Ico_succ_top hs]
      have h5 : (mark - fees) * L.here s = mark * L.here s - fees * L.here s := by ring
      linarith [L.toll_nonneg s, L.go_nonneg s]
  have most : ∀ s ∈ Ico k n, L.here s ≤ L.use k + ∑ i ∈ Ico k n, L.come i := by
    intro s hs
    rw [mem_Ico] at hs
    have h1 := grown s hs.1 hs.2.le
    have h2 := L.here_eq s
    have h3 : ∑ i ∈ Ico k (s + 1), L.come i ≤ ∑ i ∈ Ico k n, L.come i :=
      sum_le_sum_of_subset_of_nonneg (Ico_subset_Ico le_rfl (by omega))
        fun i _ _ => L.come_nonneg i
    rw [sum_Ico_succ_top hs.1] at h3
    linarith [L.toll_nonneg s, L.go_nonneg s]
  -- so the pot has got its share of the largest number of coins in use
  have tolls : ∀ s, k + 1 ≤ s → s ≤ n →
      q * (L.use k + ∑ i ∈ Ico k s, L.come i) ≤ L.pot k + ∑ i ∈ Ico k s, L.toll i := by
    intro s hs
    induction s, hs using Nat.le_induction with
    | base => intro _; simpa using first
    | succ s hs ih =>
      intro h
      have h1 := ih (by omega)
      have h2 := on s (by omega) (by omega)
      rw [sum_Ico_succ_top (by omega), sum_Ico_succ_top (by omega)]
      have h3 : q * (L.use k + (∑ i ∈ Ico k s, L.come i + L.come s))
          = q * (L.use k + ∑ i ∈ Ico k s, L.come i) + q * L.come s := by ring
      linarith
  let back : ℕ → ℝ := fun s => ∑ i ∈ range s, L.lost i * shed (s - i)
  have sum : ∀ s, k ≤ s → s ≤ n → L.pot s = L.pot k + ∑ i ∈ Ico k s, L.toll i
      - (mark - fees) * ∑ i ∈ Ico k s, L.here i + (back s - back k) := by
    intro s hs
    induction s, hs using Nat.le_induction with
    | base => intro _; simp
    | succ s hs ih =>
      intro h
      have h1 := L.pot_next s
      rw [noextra s hs (by omega), ih (by omega)] at h1
      rw [h1, sum_Ico_succ_top hs, sum_Ico_succ_top hs]
      change _ + (back (s + 1) - back s) - _ = _
      ring
  -- what got lost since then has come back in part, and what got lost before only adds to that
  have came : ∑ i ∈ Ico k n, (mark - fees) * L.here i * shed (n - i) ≤ back n - back k := by
    have h1 : back n = ∑ i ∈ range k, L.lost i * shed (n - i)
        + ∑ i ∈ Ico k n, L.lost i * shed (n - i) := (sum_range_add_sum_Ico _ hkn).symm
    have h2 : back k ≤ ∑ i ∈ range k, L.lost i * shed (n - i) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (mono (by omega)) (lost_nonneg i)
    have h3 : ∑ i ∈ Ico k n, (mark - fees) * L.here i * shed (n - i)
        ≤ ∑ i ∈ Ico k n, L.lost i * shed (n - i) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (L.lost_enough i) (nonneg _)
    linarith
  -- so no more is missing than the protection of all these coins until what got lost comes back
  have missing : (mark - fees) * ∑ i ∈ Ico k n, L.here i
      - ∑ i ∈ Ico k n, (mark - fees) * L.here i * shed (n - i)
      ≤ (L.use k + ∑ i ∈ Ico k n, L.come i) * q := by
    have h1 : (mark - fees) * ∑ i ∈ Ico k n, L.here i
        - ∑ i ∈ Ico k n, (mark - fees) * L.here i * shed (n - i)
        = ∑ i ∈ Ico k n, (mark - fees) * (1 - shed (n - i)) * L.here i := by
      rw [mul_sum, ← sum_sub_distrib]
      exact sum_congr rfl fun i _ => by ring
    have h2 : ∑ i ∈ Ico k n, (mark - fees) * (1 - shed (n - i)) * L.here i
        ≤ ∑ i ∈ Ico k n, (mark - fees) * (1 - shed (n - i)) * (L.use k + ∑ i ∈ Ico k n, L.come i) :=
      sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (most i hi)
        (mul_nonneg hm (by linarith [le_one (n - i)]))
    have h3 : ∑ i ∈ Ico k n, (1 - shed (n - i)) = ∑ j ∈ range (n - k), (1 - shed (j + 1)) := by
      rw [sum_Ico_eq_sum_range, ← sum_range_reflect]
      refine sum_congr rfl fun j hj => ?_
      rw [mem_range] at hj
      congr 2
      omega
    rw [h1]
    refine h2.trans ?_
    rw [← sum_mul, ← mul_sum, h3, mul_comm]
    exact mul_le_mul_of_nonneg_left (enough _)
      (add_nonneg (L.use_nonneg k) (sum_nonneg fun i _ => L.come_nonneg i))
  have h1 := sum n hkn le_rfl
  have h2 := tolls n hkn' le_rfl
  have h3 : q * (L.use k + ∑ i ∈ Ico k n, L.come i) = (L.use k + ∑ i ∈ Ico k n, L.come i) * q :=
    mul_comm _ _
  linarith

/-- **Our rule for how lost coins come back:** nothing for one term of `S` steps, and then, over one
more, the square of the share of that second term that's over. -/
noncomputable def decayed (S j : ℕ) : ℝ :=
  if j ≤ S then 0 else if 2 * S ≤ j then 1 else ((j : ℝ) / S - 1) ^ 2

lemma decayed_nonneg (S j : ℕ) : 0 ≤ decayed S j := by
  unfold decayed
  split_ifs <;> positivity

lemma decayed_le_one {S : ℕ} (hS : 0 < S) (j : ℕ) : decayed S j ≤ 1 := by
  unfold decayed
  split_ifs with h1 h2
  · exact zero_le_one
  · exact le_rfl
  · have hS' : (0 : ℝ) < S := by exact_mod_cast hS
    have h3 : (S : ℝ) < j := by exact_mod_cast not_le.1 h1
    have h4 : (j : ℝ) < 2 * S := by exact_mod_cast not_le.1 h2
    have h5 : 1 < (j : ℝ) / S := (one_lt_div hS').2 h3
    have h6 : (j : ℝ) / S < 2 := (div_lt_iff₀ hS').2 h4
    nlinarith

lemma decayed_mono {S : ℕ} (hS : 0 < S) : Monotone (decayed S) := by
  intro i j hij
  by_cases h1 : i ≤ S
  · have : decayed S i = 0 := by simp [decayed, h1]
    exact this ▸ decayed_nonneg S j
  by_cases h2 : 2 * S ≤ j
  · have : decayed S j = 1 := by simp [decayed, h2, show ¬ j ≤ S by omega]
    exact this ▸ decayed_le_one hS i
  have hS' : (0 : ℝ) < S := by exact_mod_cast hS
  have h3 : (S : ℝ) < i := by exact_mod_cast not_le.1 h1
  have h4 : (i : ℝ) ≤ j := by exact_mod_cast hij
  have h5 : 1 < (i : ℝ) / S := (one_lt_div hS').2 h3
  have h6 : (i : ℝ) / S ≤ (j : ℝ) / S := by gcongr
  simp only [decayed, h1, h2, show ¬ j ≤ S by omega, show ¬ 2 * S ≤ i by omega, ite_false]
  nlinarith

/-- What's missing until all of a lost coin has come back is no more than five thirds of a term. -/
lemma decayed_sum {S : ℕ} (hS : 0 < S) (N : ℕ) : ∑ j ∈ range N, (1 - decayed S (j + 1)) ≤ 5 / 3 * S := by
  have hS' : (0 : ℝ) < S := by exact_mod_cast hS
  have squares : ∀ n : ℕ, ∑ i ∈ range n, ((i : ℝ) + 1) ^ 2
      = (n : ℝ) * (n + 1) * (2 * n + 1) / 6 := by
    intro n
    induction n with
    | zero => simp
    | succ n ih => rw [sum_range_succ, ih]; push_cast; ring
  have two : ∑ j ∈ range (2 * S), (1 - decayed S (j + 1)) ≤ 5 / 3 * S := by
    rw [two_mul, sum_range_add]
    have h1 : ∑ j ∈ range S, (1 - decayed S (j + 1)) = S := by
      rw [sum_congr rfl fun j hj => show 1 - decayed S (j + 1) = 1 by
        rw [mem_range] at hj; simp [decayed, show j + 1 ≤ S by omega]]
      simp
    have h2 : ∑ j ∈ range S, (1 - decayed S (S + j + 1))
        = ∑ j ∈ range S, (1 - ((j : ℝ) + 1) ^ 2 / S ^ 2) := by
      refine sum_congr rfl fun j hj => ?_
      rw [mem_range] at hj
      congr 1
      unfold decayed
      rw [ite_eq_right (by omega)]
      split_ifs with h
      · have : (j : ℝ) + 1 = S := by exact_mod_cast (show j + 1 = S by omega)
        rw [this, div_self (by positivity)]
      · push_cast
        field_simp
        ring
    rw [h1, h2, sum_sub_distrib, ← sum_div, squares]
    simp only [sum_const, card_range, nsmul_eq_mul, mul_one]
    have h3 : (S : ℝ) * (S + 1) * (2 * S + 1) / 6 / S ^ 2 ≥ S / 3 := by
      rw [ge_iff_le, div_div, div_le_div_iff₀ (by norm_num) (by positivity)]
      nlinarith [sq_nonneg (S : ℝ)]
    linarith
  have term : ∀ j, 0 ≤ 1 - decayed S (j + 1) := fun j => by linarith [decayed_le_one hS (j + 1)]
  rcases Nat.le_total N (2 * S) with h | h
  · exact (sum_le_sum_of_subset_of_nonneg (range_subset_range.2 h) fun j _ _ => term j).trans two
  · rw [← sum_range_add_sum_Ico _ h, sum_eq_zero (s := Ico (2 * S) N), add_zero]
    · exact two
    · intro j hj
      rw [mem_Ico] at hj
      simp [decayed, show ¬ j + 1 ≤ S by omega, show 2 * S ≤ j + 1 by omega]

/-- **A sixtieth is enough.** `mark - fees` is what the protection of a coin costs in one step beyond the
fees, and a term has `S` steps. Whatever the length of a step, the two together come to at most
0.000366 a year times 25.73 years. -/
theorem one_in_sixty {S : ℕ} (hS : 0 < S) (hm : 0 ≤ mark - fees)
    (small : (mark - fees) * S ≤ 0.000366 * 25.73) (L : Ledger (1 / 60) mark fees (decayed S)) (n : ℕ) :
    0 ≤ L.pot n := by
  refine never_dry (by norm_num) hm (decayed_mono hS) (decayed_nonneg S) (decayed_le_one hS) (fun N => ?_) L n
  have h1 := mul_le_mul_of_nonneg_left (decayed_sum hS N) hm
  have h2 : (mark - fees) * (5 / 3 * S) = 5 / 3 * ((mark - fees) * S) := by ring
  have h3 : (5 / 3 : ℝ) * (0.000366 * 25.73) ≤ 1 / 60 := by norm_num
  linarith

/-- **The pot may also pay out a share `R` of what it holds, `B`, if that's more than the low mark.**
Then it still holds its share of the coins in use afterwards, as `rich` asks for, as long as `R` isn't
much larger than the low mark. (Ours is half a percent a year, and the low mark 0.037%.) -/
theorem share_of_pot {R B V lost : ℝ} (hq : 0 ≤ q) (hmark : 0 < mark) (hB : 0 ≤ B) (hV : 0 ≤ V)
    (hR : q * R * (1 + mark) ≤ mark * (1 - R)) (h : (mark - fees) * V ≤ lost)
    (more : mark * V < R * B) : q * (V - fees * V + R * B - lost) ≤ (1 - R) * B := by
  have h1 : q * (V - fees * V + R * B - lost) ≤ q * (V + R * B) :=
    mul_le_mul_of_nonneg_left (by nlinarith) hq
  have h2 : mark * (q * (V + R * B)) ≤ mark * ((1 - R) * B) := by
    have h3 : mark * (q * (V + R * B)) = q * (mark * V) + q * mark * (R * B) := by ring
    have h4 : q * (mark * V) ≤ q * (R * B) := mul_le_mul_of_nonneg_left more.le hq
    have h5 : q * R * (1 + mark) * B ≤ mark * (1 - R) * B := mul_le_mul_of_nonneg_right hR hB
    nlinarith
  exact h1.trans (le_of_mul_le_mul_left h2 hmark)

/-- The coins in use on a ledger that nobody leaves, if the share `l` of them gets lost in each step
and whoever comes always pays the toll. -/
def useOf (q mark fees l : ℝ) (come : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | n + 1 => (useOf q mark fees l come n + (1 - q) * come n) * (1 + (mark - fees) - l)

/-- What such a ledger's pot holds. -/
def potOf (q mark fees l : ℝ) (shed come : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | n + 1 =>
    let here := fun s => useOf q mark fees l come s + (1 - q) * come s
    potOf q mark fees l shed come n + q * come n + fees * here n
      + (∑ s ∈ range (n + 1), l * here s * shed (n + 1 - s) - ∑ s ∈ range n, l * here s * shed (n - s))
      - (mark * here n + 0)

/-- **Whatever comes, there is such a ledger,** so all of the above is about something. -/
theorem simple {l : ℝ} (hq : 0 ≤ q) (hq1 : q ≤ 1) (hm : 0 ≤ mark - fees) (h1 : mark - fees ≤ l)
    (h2 : l ≤ 1) (come : ℕ → ℝ) (h : ∀ n, 0 ≤ come n) :
    ∃ L : Ledger q mark fees shed, L.come = come := by
  have use_nonneg : ∀ n, 0 ≤ useOf q mark fees l come n := by
    intro n
    induction n with
    | zero => exact le_rfl
    | succ n ih =>
      exact mul_nonneg (add_nonneg ih (mul_nonneg (by linarith) (h n))) (by linarith)
  have here_nonneg : ∀ n, 0 ≤ useOf q mark fees l come n + (1 - q) * come n := fun n =>
    add_nonneg (use_nonneg n) (mul_nonneg (by linarith) (h n))
  exact ⟨{
    use := useOf q mark fees l come
    come := come
    toll := fun n => q * come n
    go := fun _ => 0
    here := fun n => useOf q mark fees l come n + (1 - q) * come n
    lost := fun n => l * (useOf q mark fees l come n + (1 - q) * come n)
    extra := fun _ => 0
    pot := potOf q mark fees l shed come
    use_nonneg := use_nonneg
    come_nonneg := h
    toll_nonneg := fun n => mul_nonneg hq (h n)
    go_nonneg := fun _ => le_rfl
    here_nonneg := here_nonneg
    extra_nonneg := fun _ => le_rfl
    here_eq := fun n => by ring
    start := by simp [useOf, potOf]
    toll_on := fun _ _ => le_rfl
    lost_enough := fun n => mul_le_mul_of_nonneg_right h1 (here_nonneg n)
    use_next := fun n => by simp only [useOf]; ring
    pot_next := fun n => rfl
    rich := fun _ h => absurd h (lt_irrefl _) }, rfl⟩

end YoungLedger

#print axioms YoungLedger.never_dry
#print axioms YoungLedger.decayed_sum
#print axioms YoungLedger.one_in_sixty
#print axioms YoungLedger.share_of_pot
#print axioms YoungLedger.simple
