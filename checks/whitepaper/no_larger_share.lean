/-!
# No other limit on a world's part of a day's new coins allows more

(Eukosmia Specification, draft 0.1: rule 5.7.)

`S` is the number of all coins that are out, and `N` that of a day's new coins.
`L c` is the most that a world whose box holds `c` coins may get on that day. So the limit goes only by what lies in that world's own box, and nobody has to compare the worlds.
We ask two things of it:

* `total`: all worlds together never get more than the day's new coins, however the coins are spread among their boxes,
* `joined`: two worlds gain nothing by posing as one.

Then no world can be allowed more than its share of the new coins, `N * c / S` (`no_larger_share`). Our rule allows just that.
Without the second wish, a limit could give everything to whoever has more than half of all coins, and nothing to anybody else.

In whole numbers, with everything rounded down as in our program, `ours_total` shows the first wish for our rule. Rounding can cost two worlds one electron against a joined one (`ours_joined`), and nothing if it comes out even (`even_joined`).

To run it: `lean no_larger_share.lean` (Lean 4, without any library).
Written by Claude, a model made by Anthropic (December 2026). A computer has checked it, and no person yet.
-/

namespace Share

structure Limit (S N : Nat) (L : Nat → Nat) : Prop where
  total : ∀ boxes : List Nat, boxes.sum ≤ S → (boxes.map L).sum ≤ N
  joined : ∀ a b, a + b ≤ S → L (a + b) ≤ L a + L b

variable {S N : Nat} {L : Nat → Nat}

/-- Many boxes with the same number of coins. -/
theorem same (L : Nat → Nat) (x : Nat) : ∀ n, ((List.replicate n x).map L).sum = n * L x ∧ (List.replicate n x).sum = n * x := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    simp only [List.replicate_succ, List.map_cons, List.sum_cons]
    rw [ih.1, ih.2, Nat.succ_mul, Nat.succ_mul]
    omega

/-- An empty box gets nothing. Otherwise enough empty ones would get more than there is. -/
theorem Limit.zero (f : Limit S N L) : L 0 = 0 := by
  have h := f.total (List.replicate (N + 1) 0) (by rw [(same L 0 (N + 1)).2]; omega)
  rw [(same L 0 (N + 1)).1, Nat.succ_mul] at h
  cases hz : L 0 with
  | zero => rfl
  | succ k =>
    have : N * 1 ≤ N * L 0 := Nat.mul_le_mul_left N (by omega)
    omega

/-- A box gets at most as many times what a single electron gets as it holds electrons. -/
theorem Limit.part (f : Limit S N L) : ∀ c, c ≤ S → L c ≤ c * L 1 := by
  intro c
  induction c with
  | zero => intro _; rw [f.zero]; exact Nat.zero_le _
  | succ c ih =>
    intro h
    have a := f.joined c 1 h
    have b := ih (by omega)
    rw [Nat.succ_mul]
    omega

/-- **No such limit allows any world more than its share.** -/
theorem no_larger_share (f : Limit S N L) {c : Nat} (h : c ≤ S) : L c * S ≤ N * c := by
  have one : S * L 1 ≤ N := by
    have t := f.total (List.replicate S 1) (by rw [(same L 1 S).2]; omega)
    rwa [(same L 1 S).1] at t
  calc L c * S ≤ c * L 1 * S := Nat.mul_le_mul_right S (f.part c h)
    _ = c * (S * L 1) := by rw [Nat.mul_assoc, Nat.mul_comm (L 1) S]
    _ ≤ c * N := Nat.mul_le_mul_left c one
    _ = N * c := Nat.mul_comm c N

/-- Two sums rounded down are never more than both together rounded down. -/
theorem add_div_le (x y S : Nat) : x / S + y / S ≤ (x + y) / S := by
  cases Nat.eq_zero_or_pos S with
  | inl h => subst h; simp
  | inr h =>
    rw [Nat.le_div_iff_mul_le h, Nat.add_mul]
    exact Nat.add_le_add (Nat.div_mul_le_self x S) (Nat.div_mul_le_self y S)

/-- Our rule, just as the program has it: all worlds together never get more than the day's new coins, and never more than the share of what lies in all their boxes. -/
theorem ours_share (S N : Nat) : ∀ boxes : List Nat, (boxes.map (fun c => N * c / S)).sum ≤ N * boxes.sum / S := by
  intro boxes
  induction boxes with
  | nil => simp
  | cons a rest ih =>
    simp only [List.map_cons, List.sum_cons]
    rw [Nat.mul_add]
    exact Nat.le_trans (Nat.add_le_add_left ih _) (add_div_le _ _ _)

theorem ours_total (S N : Nat) (boxes : List Nat) (h : boxes.sum ≤ S) : (boxes.map (fun c => N * c / S)).sum ≤ N :=
  Nat.le_trans (ours_share S N boxes) (Nat.div_le_of_le_mul (by rw [Nat.mul_comm S N]; exact Nat.mul_le_mul_left N h))

/-- Two worlds that pose as one gain at most a single electron by it, from rounding. -/
theorem ours_joined (S N a b : Nat) (h : 0 < S) : N * (a + b) / S ≤ N * a / S + N * b / S + 1 := by
  rw [Nat.mul_add, Nat.div_le_iff_le_mul_add_pred h]
  have x := Nat.lt_div_mul_add (a := N * a) h
  have y := Nat.lt_div_mul_add (a := N * b) h
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm S (N * a / S), Nat.mul_comm S (N * b / S)]
  omega

/-- And if it comes out even, with `k` new coins for each one that is out, our rule grants both wishes, and reaches the bound for every world. -/
theorem even_joined (S k : Nat) : Limit S (k * S) (fun c => k * c) where
  joined := fun a b _ => Nat.le_of_eq (Nat.mul_add k a b)
  total := by
    intro boxes h
    have e : ∀ l : List Nat, (l.map (fun c => k * c)).sum = k * l.sum := by
      intro l
      induction l with
      | nil => simp
      | cons a rest ih => simp only [List.map_cons, List.sum_cons]; rw [ih, Nat.mul_add]
    rw [e]
    exact Nat.mul_le_mul_left k h

theorem even_reaches_it (S k c : Nat) : k * c * S = k * S * c := by
  rw [Nat.mul_assoc, Nat.mul_comm c S, ← Nat.mul_assoc]

end Share

#print axioms Share.no_larger_share
#print axioms Share.ours_total
#print axioms Share.ours_joined
#print axioms Share.even_joined
#print axioms Share.even_reaches_it
