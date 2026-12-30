"""Why does work on another world earn a sixteenth less than here, and why do stale blocks count (rules 5.5 and 5.6 of the Eukosmia Specification)?
Part 1. Somebody on Earth pretends that his machines stand on Mars. No ledger can find out, so each day he may choose between two kinds of pay: what the day itself pays here, and the average by which work from elsewhere is paid. The average lags behind. So whenever mining has just grown faster than usual, it pays more than the day does. How much could he gain, if he knew each day exactly how much is mined, and how much would each discount leave him?
Part 2. The same man on days that are all alike, but some of the blocks here go stale. What does his work earn, next to that of honest miners, if stale blocks count, and what if they didn't? (With the reference program, worlds_ref.py.)
usage: python3 a_sixteenth_less.py        (10 seconds. Python 3.8 or later, nothing to install)
Assumes: mining grows by 54% a year and goes up and down by some 1.5% a day, by chance. That's our estimate for Bitcoin from January 2019 to May 2026, from the daily numbers that Coin Metrics has published, with the luck of finding blocks taken out. Leaves out: tips, decayed coins (only miners here get those), and what it costs to run a ledger of one's own.
Written by Claude, a model made by Anthropic (30 December 2026), after a study by another copy of Claude. No person has checked it yet."""
import math, random
from fractions import Fraction as F
from worlds_ref import Rules, Worlds

def gains(swing, discounts, growth=.54, days=120000, week=8, long=64, seed=1):
    """For each discount: by how much somebody who always picks the better pay earns more, and on how many days he pretends."""
    r = random.Random(seed); length = 27.5 / 24; step = math.log(1 + growth) / 365.25 * length; s = swing * math.sqrt(length); mined = []; x = 0.0
    for _ in range(days): x += step + s * r.gauss(0, 1); mined.append(x)                     # the logarithm of all the work of a day
    won = {d: [0.0, 0] for d in discounts}
    for t in range(long, days):
        short = week / sum(math.exp(y - mined[t]) for y in mined[t - week:t]); far = long / sum(math.exp(y - mined[t]) for y in mined[t - long:t])        # what the same work earns by each average, if it earns 1 today
        for d in discounts:
            v = min(short, far) * (1 - d) - 1
            if v > 0: won[d][0] += v; won[d][1] += 1
    return {d: (100 * v / (days - long), 100 * k / (days - long)) for d, (v, k) in won.items()}

class Without(Worlds):
    """As if stale blocks didn't count: neither the work that went into them, nor that nobody gets what they stand for."""
    def begin_day(s, t):
        new = s.today_new; Worlds.begin_day(s, t)
        if t: s.pay[-1] = s.pay[-2] + new
    def counted(s, i): s.today_work += s.works[i] if i == len(s.works) - 1 else 0

def pretends(kind, stale, days=60, steps=420):
    """By how many percent a piece of his work earns more than the same work of honest miners here, if one block in `stale` goes stale (0: none)."""
    E = kind(Rules(cap=10**60, tick_block=1, day=steps, period=2**17 * steps, half=2**17 * steps, end=2**22 * steps)); E.START = 0; booked = {}
    def contents(E):
        t = E.today()
        if not E.boxes and E.coins: x = E.spend(min(E.coins)); E.give(E.open(t - 1), x)                       # his ledger gets a box, and he puts some coins into it
        elif E.boxes and t not in booked: b = E.boxes[1]; was = b.booked; E.message(1, t, t, work=t); booked[t] = b.booked - was          # once a day, he reports one more piece of work. (Too little to change what others earn)
    k = 0
    while E.clock < days * steps: k += 1; late = int(stale > 0 and k % (stale - 1) == 0); E.block(stale=late, finder="m", named=["m"] * 3, contents=contents, work=10**6)
    last = range(days // 2, days); reaches = 1 - F(1, stale) if stale else 1                                   # this part of a day's new coins reaches a miner here, for all of the day's work
    return float(sum(booked[t] for t in last) / (sum(E.r.new(t - 1) for t in last) * reaches / (steps * 10**6)) - 1) * 100

if __name__ == "__main__":
    D = (0, F(1, 64), F(1, 32), F(1, 16), F(1, 8), F(1, 4))
    print("Part 1. If mining goes up and down by 1.5% a day, or by twice as much:")
    a, b = gains(.0155, D), gains(.031, D)
    for d in D: print("  %-6s less: he gains %.3f%%, and pretends on %4.1f%% of all days    | %.3f%% and %4.1f%%" % ((d or "nothing",) + a[d] + b[d]))
    print("Part 2. What the pretender's work earns, next to the same work of honest miners here:")
    for q in (0, 25, 20, 12, 7): print("  %-18s stale blocks count: %+.2f%%    if they didn't: %+.2f%%" % ("one in %d stale" % q if q else "no stale blocks", pretends(Worlds, q), pretends(Without, q)))
