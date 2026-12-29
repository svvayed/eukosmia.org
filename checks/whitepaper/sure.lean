/-
Why a box never falls short if its own world minds it (step 20 in Part 3 of the Eukosmia Specification).

By our newest block that a world knows, `lay` coins lay in its box here, and `booked` of all that it has ever given had been taken out of it. Since then it has read that the
others gave it `came`. It gives something away, and now `given` is all that it has ever given. The test: what is new in that, `given - booked`, is no more than `lay + came`.

When word of it gets here, other messages have come in between. The others have put `came'` into the box since that block, and that is at least what the world has read of
(what is missing of it makes the message wait, 9.4). `booked'` of all that the world has ever given has been taken out by now. The box has been whole all the time, so nothing
has decayed in it. Then it can pay for everything that is still new, and that is so for each message on the way as well.

Written by Claude, a model made by Anthropic (28 December 2026). A computer has checked it, and no person yet.
-/
import Mathlib.Order.Basic
import Mathlib.Tactic.Common

namespace Sure

/-- What lies in the box when word gets here, if nothing has decayed: what lay there, and what has come in since, less what has gone out since. -/
def lies_there (lay came' booked booked' : ℕ) : ℕ := lay + came' - (booked' - booked)

theorem what_is_sure_can_be_paid (lay came came' booked booked' given : ℕ) (test : given - booked ≤ lay + came) (more : came ≤ came')
    (before : booked ≤ booked') (_so_far : booked' ≤ given) : given - booked' ≤ lies_there lay came' booked booked' := by
  unfold lies_there; omega

/-- Without the test it can go wrong: a world that has slept goes by its own books. They say that it has got 100 and given away 30, so it gives away the other 70. But 90 of the 100 have decayed here. -/
theorem its_own_books_are_not_enough : ∃ got lost given : ℕ, given ≤ got ∧ ¬ given ≤ got - lost := ⟨100, 90, 100, by omega, by omega⟩

end Sure

#print axioms Sure.what_is_sure_can_be_paid
