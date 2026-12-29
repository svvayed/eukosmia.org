/-!
# How long may a signature count?

For the *Eukosmia Specification*, draft 0.1, rule 4.4.
Written by Claude, a model made by Anthropic (December 2026). A computer has checked it, and no person yet.

A coin is gone two periods after it last moved (rule 4.1). But its owner may have signed payments to himself ahead of
time, as many as he likes, each building on the one before, and anybody can hand them in after his death.

*The promise:* three periods after the last evening of signing, nothing is left.

1. If a signature counts for one period, as ours does, the promise is kept, however many payments he has signed.
2. No other rule that keeps this promise allows more: whatever any of them lets happen after that evening, ours lets
   happen, too. (Such a rule may also look at how old the coin is.)
3. If signatures never expired, one evening of signing could keep a coin awake for as long as one likes.

Days are counted from that last evening, which is day 0. `T` is the number of days in a period.
-/

namespace HowLongASignatureCounts

/-- A rule says whether a payment that was signed on day 0 still counts on day `d`, if the coin that it spends
last moved on day `c`. -/
def Rule := Nat → Nat → Prop

/-- `Moved T rule c`: with that rule, day `c` can be the day on which the coin last moved. A payment has to be handed
in before the coin that it spends is gone. -/
inductive Moved (T : Nat) (rule : Rule) : Nat → Prop
  | signed : Moved T rule 0
  | handed_in {c d : Nat} : Moved T rule c → c < d → d < c + 2 * T → rule c d → Moved T rule d

/-- The promise: three periods after the last evening of signing, nothing is left. -/
def KeepsThePromise (T : Nat) (rule : Rule) : Prop := ∀ c, Moved T rule c → c + 2 * T ≤ 3 * T

/-- Our rule: a signature counts for one period. -/
def ours (T : Nat) : Rule := fun _ d => d ≤ T

theorem ours_keeps_the_promise (T : Nat) : KeepsThePromise T (ours T) := by
  intro c h
  cases h with
  | signed => omega
  | handed_in _ _ _ h => unfold ours at h; omega

/-- Whatever any other rule with that promise lets happen, ours lets happen too. -/
theorem ours_allows_the_most (T : Nat) (other : Rule) (h : KeepsThePromise T other) :
    ∀ c, Moved T other c → Moved T (ours T) c := by
  intro c hc
  induction hc with
  | signed => exact .signed
  | handed_in hc h1 h2 h3 ih =>
    have := h _ (.handed_in hc h1 h2 h3)
    exact .handed_in ih h1 h2 (by unfold ours; omega)

/-- If signatures never expired, one evening of signing could keep a coin awake until any day `n`. -/
theorem without_an_end (T : Nat) (hT : 0 < T) : ∀ n, Moved T (fun _ _ => True) n := by
  intro n
  induction n with
  | zero => exact .signed
  | succ n ih => exact .handed_in ih (by omega) (by omega) trivial

end HowLongASignatureCounts

#print axioms HowLongASignatureCounts.ours_keeps_the_promise
#print axioms HowLongASignatureCounts.ours_allows_the_most
#print axioms HowLongASignatureCounts.without_an_end
