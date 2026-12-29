/-!
# However much money somebody has, the fee holds blocks to their size

(Eukosmia Specification, draft 0.1: rules 6.1 and 6.4, and Part 6.)

Every byte in a block pays `2 ^ (s / 11)` electrons. The number `s` begins at 0. Each block adds its size to it, as a multiple of the size that
blocks aim at, and takes off the time that it took, as a multiple of the time that a block is meant to take. It never falls below 0.

**The result** (`however_rich`): over any stretch of the chain, the blocks together never take in more than what they aim at in that time, but for
2,615 blocks' worth, some four and a half hours. That holds for all the money there is. By then a single byte would cost more than all the
coins that will ever exist, `2 ^ 236` electrons. So whoever runs a node knows beforehand how much can come at most.

* `size_le`        what comes in is never more than what the time allows, and what `s` has grown by
* `s_is_bounded`   `s` never gets above 2,615, because nobody could pay for a single byte anymore
* `however_rich`   the two together
* `list_le`        the same for the list of coins (rule 6.4): a payment counts as at least 4,096 bytes for each coin that it adds,
                   so over any stretch, the list grows by no more coins than there are such pieces in what the blocks may take in

Whole numbers throughout: `u` units are one block's worth, of size or of time. So nothing hangs on what blocks aim at on which day.
*What it doesn't say:* anything about who gets in, or what an honest payer pays. And it takes the times in the blocks as they stand there.

To run it: `lean fee_holds_the_size.lean` (Lean 4.33 or newer, without any library). It ends with the axioms used.
Written by Claude, a model made by Anthropic (December 2026). A computer has checked it, and no person yet.
-/

/-- One block. `x` is how much it takes in, and `t` how long it took, both in units of which `u` make up one block's worth. `coins` is how many coins it adds to the list. -/
structure Block where
  x : Nat
  t : Nat
  coins : Nat

/-- The number `s` after one more block. (Among these whole numbers, whatever would be below 0 is 0.) -/
def step (s : Nat) (b : Block) : Nat := s + b.x - b.t

/-- … and after a stretch of blocks. -/
def after (s : Nat) : List Block → Nat
  | [] => s
  | b :: rest => after (step s b) rest

/-- How much a stretch of blocks takes in, how long it took, and how many coins it adds to the list. -/
def size : List Block → Nat
  | [] => 0
  | b :: rest => b.x + size rest

def time : List Block → Nat
  | [] => 0
  | b :: rest => b.t + time rest

def coins : List Block → Nat
  | [] => 0
  | b :: rest => b.coins + coins rest

/-- What has come in is never more than what the time allows, and what `s` has grown by. -/
theorem size_le (s : Nat) (c : List Block) : s + size c ≤ time c + after s c := by
  induction c generalizing s with
  | nil => simp [size, time, after]
  | cons b rest ih =>
    have h := ih (step s b)
    have k : s + b.x ≤ b.t + step s b := by unfold step; omega
    simp only [size, time, after]
    omega

/-- A block can stand only if what it holds could be paid for, by somebody who owns every electron that will ever exist, and if it's at most eight times as full as blocks aim at. -/
def Payable (u s : Nat) (b : Block) : Prop :=
  (0 < b.x → 2 ^ (s / (11 * u)) ≤ 2 ^ 236) ∧ b.x ≤ 8 * u

def AllPayable (u s : Nat) : List Block → Prop
  | [] => True
  | b :: rest => Payable u s b ∧ AllPayable u (step s b) rest

/-- `s` never gets above 2,615 blocks' worth. -/
theorem s_is_bounded (u : Nat) (hu : 0 < u) (s : Nat) (c : List Block) (hs : s ≤ 2615 * u) (h : AllPayable u s c) :
    after s c ≤ 2615 * u := by
  induction c generalizing s with
  | nil => simpa [after] using hs
  | cons b rest ih =>
    obtain ⟨⟨pay, full⟩, others⟩ := h
    apply ih (step s b) _ others
    unfold step
    by_cases empty : b.x = 0
    · omega
    · have a : s / (11 * u) ≤ 236 := (Nat.pow_le_pow_iff_right (by decide)).mp (pay (Nat.pos_of_ne_zero empty))
      have b' : s < 237 * (11 * u) := (Nat.div_lt_iff_lt_mul (by omega)).mp (Nat.lt_succ_of_le a)
      omega

theorem allPayable_append (u s : Nat) (a c : List Block) (h : AllPayable u s (a ++ c)) : AllPayable u s a ∧ AllPayable u (after s a) c := by
  induction a generalizing s with
  | nil => exact ⟨trivial, by simpa [after] using h⟩
  | cons b rest ih =>
    obtain ⟨p, q⟩ := h
    obtain ⟨r, t⟩ := ih (step s b) q
    exact ⟨⟨p, r⟩, t⟩

/-- **However rich somebody is:** from any block to any later one, no more comes in than what blocks aim at in that time, but for 2,615 blocks' worth. -/
theorem however_rich (u : Nat) (hu : 0 < u) (before c : List Block) (h : AllPayable u 0 (before ++ c)) :
    size c ≤ time c + 2615 * u := by
  obtain ⟨h1, h2⟩ := allPayable_append u 0 before c h
  have b1 := s_is_bounded u hu 0 before (Nat.zero_le _) h1
  have b2 := s_is_bounded u hu (after 0 before) c b1 h2
  have := size_le (after 0 before) c
  omega

/-- The same for the list of coins. If each coin that a block adds counts for at least `k` units of its size, the list grows by at most a `k`-th of that. -/
theorem list_le (u k : Nat) (hu : 0 < u) (before c : List Block) (h : AllPayable u 0 (before ++ c))
    (counts : ∀ b ∈ c, k * b.coins ≤ b.x) : k * coins c ≤ time c + 2615 * u := by
  have g : k * coins c ≤ size c := by
    clear h
    induction c with
    | nil => simp [coins, size]
    | cons b rest ih =>
      have one := counts b (by simp)
      have others := ih (fun d hd => counts d (by simp [hd]))
      simp only [coins, size, Nat.mul_add]
      omega
  exact Nat.le_trans g (however_rich u hu before c h)

#print axioms however_rich
#print axioms list_le
