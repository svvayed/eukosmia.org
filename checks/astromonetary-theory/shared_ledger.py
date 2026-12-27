#!/usr/bin/env python3
"""On average, what two places wait that share one ledger adds up to at least a round trip. (Section 6 and Appendix A.)

Astromonetary Theory: Money Constrained by Physical Law. Needs nothing but Python 3.
Run it with:   python3 shared_ledger.py        (some seconds)

Two copies of one key can use the same account at two places, d apart, and the account holds enough for one payment. A
payment at the first place is final after a wait of a, one at the second after a wait of b, unless word of another
payment has arrived by then. For every d, a and b up to a limit we go through all the times at which the two payments
can be made, and ask two things.

1. If a + b is less than 2d, is there always a pair of payments of which neither place has heard when it has to decide?
   Then no rule can help, because each place sees exactly what it would see without the other payment.
2. If a + b is at least 2d, does the rule of the paper always let exactly one of the two payments through? (Every payment
   at the second place counts as made d - a later than it was, and the earlier one wins.)

3. The waits may also change with time. The two places can take turns, so that during its own turn neither has to wait.
   For many patterns of waits at the first place, each repeating itself forever, we work out the least that the second
   place then has to wait at every moment, and add up the two averages. (Time goes in whole steps here, so the least sum
   that is possible is 2d - 1 steps, and not quite 2d. The finer the steps, the less that matters.)
"""
import random
cases = blind = wrong = never = 0
for d in range(1, 13):
    for a in range(0, 3 * d + 1):
        for b in range(0, 3 * d + 1):
            cases += 1
            neither_heard = both = none = False
            for t in range(-6 * d, 6 * d + 1):                  # the first payment is made at time 0, the second at time t
                first_hears, second_hears = t + d, d            # when word of the other payment arrives
                if first_hears > a and second_hears > t + b: neither_heard = True
                shifted = t + (d - a)                           # when the second payment counts as made
                first_final = not (first_hears <= a and shifted <= 0)
                second_final = not (second_hears <= t + b and 0 < shifted)
                both |= first_final and second_final
                none |= not first_final and not second_final
            if a + b < 2 * d:
                blind += neither_heard
                # at whole numbers of steps the gap can be too narrow to hit, so count only gaps of two steps or more
                if not neither_heard and 2 * d - a - b >= 2: wrong += 1
            else:
                never += 1
                if neither_heard or both or none: wrong += 1
print(f"{cases:,} combinations of a distance and two waits")
print(f"less than a round trip in all: {cases - never:,}, and in {blind:,} of them a pair of payments that neither place can see in time")
print(f"a round trip or more:          {never:,}, and the rule lets exactly one of two payments through in all of them")

def least_waits(a, d):
    """The first place waits a[s] at step s (over and over). What does the second place have to wait at least?"""
    n = len(a); b = [0] * n
    for t in range(n):
        for s in range(t - d + 1, t + d):                       # payments at the first place that neither has heard of yet
            if a[s % n] < t + d - s:                            # final there before word of the one at t arrives,
                b[t] = max(b[t], s + d - t)                     # so the one at t has to wait for word of it
    return b

rnd = random.Random(2026); least = 9.0; at_once = 0.0; patterns = 20_000
for k in range(patterns):
    d = rnd.randint(2, 12); n = rnd.randint(2 * d, 8 * d)
    if k % 3 == 0: a = [rnd.randint(0, 2 * d) for _ in range(n)]                 # any waits at all
    elif k % 3 == 1: a = [rnd.randint(0, 2 * d)] * n                             # always the same
    else: turn = rnd.randint(1, n); a = [0 if s < turn else min(2 * d, n - s) for s in range(n)]     # taking turns
    b = least_waits(a, d); total = (sum(a) + sum(b)) / n
    least = min(least, total / (2 * d - 1)); wrong += total < 2 * d - 1 - 1e-9
    at_once = max(at_once, min(a.count(0), b.count(0)) / n)
print(f"{patterns:,} patterns of waits that change with time: the two averages add up to at least {least:.3f} times the least that is possible")
print(f"by taking turns, up to {100 * at_once:.0f}% of the payments at both places were final at once")
print(f"mistakes: {wrong}")
raise SystemExit(1 if wrong else 0)
