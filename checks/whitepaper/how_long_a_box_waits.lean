import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic

/-!
# How long does a box wait? As long as a coin.

(Eukosmia, draft 0.1: section 9 of the whitepaper, *When a world falls silent*; and the Specification, rules 4.5, 9.2 and 9.3, and in Part 7 *How far does one step reach?*)

Coins that go to another world stay behind in a box on the ledger that they left, which is called *home* here. If nobody hears from that world anymore, the box decays in the end. It has the same two limits as a coin.
Any payment into the box, and any message from its world, keeps it awake for one more period `T` (25.72 years). But nothing keeps it awake for longer than two periods after the newest day of home's that such a
message has named. (Before the first one, it is the day that was named by the payment that opened the box.) As long as a box is awake, nothing in it decays.

**The results.**

* `the_same_as_a_coin`           a box gets just what a coin gets
* `nobody_sleeps_longer`         whatever somebody writes and signs by day `P`, for others to hand in, keeps no box awake after day `P + 2 * T`, however many worlds of his own he makes up
* `without_it_no_limit`          why a gift that goes on by itself cannot open a new box (9.2), and why a box goes by the day that was named, and not by the one on which it was opened (4.5): with neither, there would be no limit, and `n` made-up worlds would do for `2 * n` periods
* `a_living_world_loses_nothing` a world that sends word regularly loses nothing,
  `as_far_as_one_period`         as long as it is no farther away than light goes in one period, less half of the pause between two messages
* `no_farther`                   a message with news that is older than two periods keeps no box awake
* `held_back_looks_like_far_away` nobody can tell a message that somebody has held back from one that has come from far away
* `look_ahead_is_right`          a ledger can tell how long the box of a neighbor will be awake, if each of its own messages takes the neighbor's newest one along

*What it does not say:* whether a message is genuine, or what the proof looks like that comes with it. A message is one here that has passed that check.

To run it: put it into a project with Mathlib (for Lean 4.34.0), and type `lake env lean how_long_a_box_waits.lean`. It ends with a list of the axioms used.
Written by Claude, a model made by Anthropic (December 2026). A computer has checked it, and no person yet.
-/

/-! ## Clocks

A box has two dates: `till`, the day up to which it is awake, and `named`, the newest day of home's that a message from its world has named. (At first that is the day that was named by the payment that opened it.) -/

namespace Clocks

variable {F : Type*} [Field F] [LinearOrder F] [IsStrictOrderedRing F]

@[ext] structure Box (F : Type*) where
  till : F
  named : F

/-- Something is paid into the box on day `r`. It is awake for one period `T` from then on, but never for longer than two periods after the newest day that its world has named. (`till` never goes back.) -/
def Box.payment (T : F) (b : Box F) (r : F) : Box F := ⟨max b.till (min (r + T) (b.named + 2 * T)), b.named⟩

/-- A message from its world comes in on day `r`, and names day `q` of home's. -/
def Box.message (T : F) (b : Box F) (r q : F) : Box F := Box.payment T ⟨b.till, max b.named q⟩ r

/-- **A box gets just what a coin gets.** An owner signs a renewal that names day `q`, and a friend hands it in on day `r`. The signature counts for one period, so `r ≤ q + T`, and the coin is whole for one more, until `r + T`. A box would be awake just as long. -/
theorem the_same_as_a_coin {T q r : F} (h : r ≤ q + T) : min (r + T) (q + 2 * T) = r + T := min_eq_left (by linarith)

/-- What can become of the box of somebody who writes and signs nothing anymore after day `P`. Whatever he has left behind, others hand in, whenever they like and as often as they like, and they may pay into the box, too. (The payment that opens it on day `r` may have been signed earlier. What counts is the day `q` that it names.) -/
inductive Left (T P : F) : Box F → Prop
  | opened (r q : F) (h : q ≤ P) : Left T P ⟨min (r + T) (q + 2 * T), q⟩
  | payment (b : Box F) (r : F) (l : Left T P b) : Left T P (b.payment T r)
  | message (b : Box F) (r q : F) (h : q ≤ P) (l : Left T P b) : Left T P (b.message T r q)

omit [IsStrictOrderedRing F] in
theorem Left.named_le {T P : F} {b : Box F} (l : Left T P b) : b.named ≤ P := by
  induction l with
  | opened r q h => exact h
  | payment b r _ ih => exact ih
  | message b r q h _ ih => exact max_le ih h

/-- **Nothing keeps a box awake for longer than two periods after the newest day that its world has named,** no payment into it, and no old message that somebody hands in again. -/
theorem never_longer {T P : F} {b : Box F} (l : Left T P b) : b.till ≤ b.named + 2 * T := by
  induction l with
  | opened r q h => exact min_le_right _ _
  | payment b r _ ih => exact max_le ih (min_le_right _ _)
  | message b r q h _ ih => exact max_le (ih.trans (by have := le_max_left b.named q; show b.named + 2 * T ≤ max b.named q + 2 * T; linarith)) (min_le_right _ _)

/-- **Nobody sleeps forever.** Whoever signs and writes his last on day `P` has no box that is awake after day `P + 2 * T`, however many messages, payments and worlds of his own he leaves behind, and however old his boxes are. That holds for each box on the way, if his coins go on from the box of one made-up world into that of the next. What comes out at home by then is whole for one more period, like any other coin. After that, only a new signature helps. -/
theorem nobody_sleeps_longer {T P : F} {b : Box F} (l : Left T P b) : b.till ≤ P + 2 * T := by linarith [never_longer l, l.named_le]

/-- What if a gift that goes on by itself could open a new box, and that box went by the day on which it is opened? Somebody has made up some worlds in one evening, and written a message for each, by which his coins go on into the box of the next one. Others hand in each message on the last day on which it helps, and pay one electron into each box, as late as that helps. This is the day up to which his coins are awake once they have been through `n` worlds. -/
def tour (T : F) : ℕ → F
  | 0 => 0
  | n + 1 => (Box.payment T ⟨min (tour T n + T) (tour T n + 2 * T), tour T n⟩ (tour T n + T)).till

/-- **Then there would be no limit.** With `n` made-up worlds, his coins would be awake for `2 * n` periods. -/
theorem without_it_no_limit {T : F} (hT : 0 ≤ T) (n : ℕ) : tour T n = 2 * n * T := by
  induction n with
  | zero => simp [tour]
  | succ n ih =>
    show max (min (tour T n + T) (tour T n + 2 * T)) (min (tour T n + T + T) (tour T n + 2 * T)) = _
    rw [min_eq_left (show tour T n + T ≤ tour T n + 2 * T by linarith), min_eq_left (show tour T n + T + T ≤ tour T n + 2 * T by linarith), max_eq_right (by linarith), ih]
    push_cast; ring

/-- **A living world loses nothing.** Its messages come in on the days `r 0`, `r 1`, ..., at least every `g` days, and each names a day `q i` that is no longer ago than two periods less `g`. Then the box is still awake whenever the next one comes. (It may have been opened long ago: all that counts is that it is awake when the first message comes.) -/
theorem a_living_world_loses_nothing {T g : F} (hg : g ≤ T) (r q : ℕ → F) (b : ℕ → Box F) (step : ∀ i, b (i + 1) = (b i).message T (r i) (q i))
    (first : r 0 ≤ (b 0).till) (often : ∀ i, r (i + 1) ≤ r i + g) (fresh : ∀ i, r i - q i ≤ 2 * T - g) (i : ℕ) : r i ≤ (b i).till := by
  cases i with
  | zero => exact first
  | succ i =>
    rw [step i]
    refine (often i).trans (le_trans ?_ (le_max_right _ _))
    refine le_min (by linarith) ?_
    have := fresh i; have := le_max_right (b i).named (q i)
    show r i + g ≤ max (b i).named (q i) + 2 * T; linarith

/-- **So a world may be as far away as light goes in one period, less half of the pause between two messages, however fast it has gone there.** On day `w` it writes a message and names the newest day of home's that it knows of, which was no more than `D` days before. Its own gets home no more than `D` days after. -/
theorem as_far_as_one_period {T g D w q r : F} (near : 2 * D + g ≤ 2 * T) (news : w - D ≤ q) (home : r ≤ w + D) : r - q ≤ 2 * T - g := by linarith

/-- **But no farther.** A message with news that is older than two periods keeps no box awake. -/
theorem no_farther {T q r : F} (far : 2 * T < r - q) : min (r + T) (q + 2 * T) < r := (min_le_right _ _).trans_lt (by linarith)

omit [LinearOrder F] [IsStrictOrderedRing F] in
/-- **Nobody can tell a message that somebody has held back from one that has come from far away.** Home sees two things: the day on which a message comes in, and the day that it names. A world that is `D` light-days away writes one on day `P + D`, and names day `P`, because no later one can have reached it. Somebody next door writes his on day `P`, names that same day, and hands it in `2 * D` days later. Home sees the same. So a rule that never takes anything from the one lets the other sleep for that long. -/
theorem held_back_looks_like_far_away (P D : F) : ((P + D) + D, (P + D) - D) = (P + 2 * D, P) := by
  ext
  · show P + D + D = P + 2 * D; ring
  · show P + D - D = P; ring

/-- **A ledger can tell how long a neighbor's box at home will be awake.** (It wants to know that before it counts on what the neighbor gives it.) Each message that it has sent home itself took the neighbor's newest one along. It reckons that number `i` is read on day `d i`, and in truth it is read on day `r i`, at most `e` days earlier or later. `m i` is the newest day of home's that the neighbor's messages have named by then. By its reckoning, the neighbor's box is awake up to day `w i` when number `i` comes, and in truth up to day `t i`, which other messages and payments may have made later. If each day `d i` leaves a margin of `2 * e`, the box is awake in truth without a break, until each of those messages is there. (The last one is the one that it sends off now.) -/
theorem look_ahead_is_right {T e : F} (he : 0 ≤ e) (n : ℕ) (m d r w t : ℕ → F) (start : w 0 ≤ t 0) (near : ∀ i < n, r i ≤ d i + e ∧ d i ≤ r i + e)
    (margin : ∀ i < n, d i + 2 * e ≤ w i) (reckoned : ∀ i < n, w (i + 1) = max (w i) (min (d i + T) (m i + 2 * T)))
    (truth : ∀ i < n, r i ≤ t i → max (t i) (min (r i + T) (m i + 2 * T)) ≤ t (i + 1)) : ∀ i < n, r i ≤ t i := by
  have key : ∀ i ≤ n, w i ≤ t i + e := fun i => by
    induction i with
    | zero => intro _; linarith
    | succ i ih =>
      intro hi
      have hi' : i < n := hi
      have := ih hi'.le; have mg := margin i hi'; have nr := near i hi'
      have aw : r i ≤ t i := by linarith [nr.1]
      have tr := truth i hi' aw
      rw [reckoned i hi']
      refine max_le ?_ ?_
      · linarith [le_max_left (t i) (min (r i + T) (m i + 2 * T))]
      · have h1 := le_max_right (t i) (min (r i + T) (m i + 2 * T))
        rcases min_cases (r i + T) (m i + 2 * T) with ⟨h2, _⟩ | ⟨h2, _⟩ <;> rw [h2] at h1 tr
        · linarith [min_le_left (d i + T) (m i + 2 * T)]
        · linarith [min_le_right (d i + T) (m i + 2 * T)]
  intro i hi
  linarith [key i hi.le, margin i hi, (near i hi).1]

end Clocks

#print axioms Clocks.nobody_sleeps_longer
#print axioms Clocks.without_it_no_limit
#print axioms Clocks.a_living_world_loses_nothing
#print axioms Clocks.as_far_as_one_period
#print axioms Clocks.no_farther
#print axioms Clocks.held_back_looks_like_far_away
#print axioms Clocks.look_ahead_is_right
