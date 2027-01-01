"""New coins for miners on other worlds: the figures in section 9 and Appendix B of
"Eukosmia: An Interstellar Currency for Self-Sovereign Superintelligence" (draft 0.1, 1 January 2027).

Python 3 with NumPy. Run it with:   python3 new_coins.py     (it takes about half a minute)
The rule: a world reports now and then how much work has been done on its ledger. Earth's ledger pays 15/16 of what the same work
earned here in new coins (over the past 8 of the chain's days, which are 9 of ours, or, if that is less, over the worst 64, which are 73 of ours, that
have ended since the block of ours that the report before it named). On no day does a world get a larger part of that day's new coins than the part of all coins that lies in its box.
The rest waits, up to what that world could have been paid over the past 73 days.
It assumes that all mining grows by 3% a year, going up and down by 0.67% a day, and that each world sends one report a day.
It leaves out worlds that fall silent, and in points 1 and 3 the fees and tips that miners earn besides. Elsewhere all fees are base fees. They belong to
nobody, so they count as lost: whole for one period, and paid out over the next.
Written by Claude, a model made by Anthropic (December 2026). No person has checked it yet."""
import math, random
import numpy as np

YEAR = 365.25                                   # days
T    = 2**60 / 1420405751.768 / 86400 / YEAR    # one period, 25.72 years
PACE = 11                                       # THE CURVE behind the paper's numbers (it is not decided yet): each day brings so many times as much as if the coins still to come were spread evenly over the days that are left ...
END  = 16 * T                                   # ... and after 412 years, the last one is out
LOSS, FEES, MARK = 5.57 / 4200, 0.000028, 0.000365   # a year, as parts of all coins in use: what gets lost, what is paid in fees, and our modest standard of security
still = lambda t: (1 - np.minimum(np.maximum(t, 0), END) / END)**PACE      # the part of all coins that is still to come after t years
out  = lambda t: 1 - still(t)                   # and the part that is out
STAR, TWELVE = int(4.25 * YEAR), 12 * 365       # days that light takes to the nearest star, and to a star 12 light-years away

class Least:
    """The least of the last w values, for many histories at once."""
    def __init__(self, w): self.w, self.new, self.old, self.low = w, [], [], np.inf
    def add(self, x):
        self.new.append(x); self.low = np.minimum(self.low, x)
        if len(self.new) + len(self.old) > self.w:
            if not self.old:
                least = np.inf
                while self.new: least = np.minimum(least, self.new.pop()); self.old.append(least)
                self.low = np.inf
            self.old.pop()                      # the oldest value leaves
        return np.minimum(self.low, self.old[-1]) if self.old else self.low

def histories(worlds, runs=300, first=100, years=60, growth=.03, swing=.0067, seed=1):
    """Every day from 30 years before the first one, for many random histories of mining. worlds: {name: (its part of all coins and of all work, days that light takes)}.
    For each world: what the same work earns there (1 is what it would have earned here on the day when it was done), and its part of all new coins. Then the most that all of them together got of one day's."""
    lead = int(30 * YEAR); days = lead + int(years * YEAR)
    when  = first + (np.arange(days) - lead) / YEAR; coins = still(when) - still(when + 1 / YEAR)      # the new coins of each day
    work  = np.exp(np.cumsum(np.random.default_rng(seed).normal(growth / YEAR, swing, (days, runs)), axis=0))   # all the work of each day
    home  = 1 - sum(p for p, _ in worlds.values())
    done  = np.concatenate([np.zeros((1, runs)), np.cumsum(home * work, axis=0)]); paid = np.zeros((days + 1, runs))   # sums for Earth's miners alone
    rate  = lambda t, w: (paid[t] - paid[max(0, t - w)]) / (done[t] - done[max(0, t - w)])           # what a piece of work earned here over the last w days
    owed  = {k: np.zeros(runs) for k in worlds}; got = {k: np.zeros(runs) for k in worlds}; worst = {k: Least(2 * d + 1) for k, (p, d) in worlds.items()}; most = 0.
    for t in range(1, days):
        short, long, away = rate(t, 9), rate(t, 73), 0.
        for k, (p, d) in worlds.items():
            low = worst[k].add(long)
            if t >= 2 * d + 2: owed[k] += 15 / 16 * p * work[t - d] * np.minimum(short, low)         # today's report left d days ago. The one before it named a block of ours from 2d + 1 days ago, so 2d + 1 evenings have passed since
            x = np.minimum(owed[k], p * coins[t]); owed[k] = np.minimum(owed[k] - x, p * coins[max(0, t - 72):t + 1].sum()); away = away + x
            if t >= lead: got[k] += x
        paid[t + 1] = paid[t] + coins[t] - away; most = max(most, float(np.max(away)) / coins[t])    # each of the day's blocks pays Earth's miners that much less
    same = {k: float(np.mean(got[k] / (p * (paid[days - d] - paid[lead - d]) / home))) for k, (p, d) in worlds.items()}   # what is paid on one day is for work done d days before
    return same, {k: float(np.mean(got[k])) / coins[lead:].sum() for k in worlds}, most

print("1. A world with a tenth of all coins in year 100, whose miners do a tenth of all the work from then on. Its part in the long run:")
print("   if only Earth's miners earn new coins   %.1f%%" % (10 * out(100)))
for name, d in (("on Mars", 0), ("at the nearest star", STAR), ("12 light-years away", TWELVE)):
    print("   with the rule, %-24s %.1f%%" % (name, 100 * (out(100) / 10 + histories({"it": (.1, d)})[1]["it"] * (1 - out(100)))))
print("   (new coins that are still to come after 200 years: %.1f%%, and after 300: %.3f%%)" % (100 * (1 - out(200)), 100 * (1 - out(300))))

def earths_miners(years=1101, steps=200):
    """For each step of time: the year, and what miners earn in it from new coins, and from coins that decay (lost ones, and fees)."""
    dt = T / steps; lost, held, rows, decaying, moment = [], 0.0, [], 0.0, 0.0
    for i in range(int(years / dt) + 1):
        t = i * dt                              # a coin lost at time s is whole until s + T, and has 1 - ((t - s - T) / T)^2 left after that
        if i >= steps:     decaying += lost[i - steps];     moment += lost[i - steps] * (i - steps) * dt
        if i >= 2 * steps: decaying -= lost[i - 2 * steps]; moment -= lost[i - 2 * steps] * (i - 2 * steps) * dt
        decayed = ((2 * (t - T) + dt) * decaying - 2 * moment) * dt / T**2
        fresh = out(t + dt) - out(t); gone = held * (LOSS + FEES) * dt
        held += fresh + decayed - gone; lost.append(gone)
        rows.append((t + dt, fresh / dt / held, decayed / dt / held))
    return np.array(rows)
R = earths_miners(); part = R[:, 1] / R[:, 1:].sum(axis=1)
print("2. New coins, as a part of all that miners earn, in the years 26, 50, 100 and 200:",
      ", ".join("%.0f%%" % (100 * part[np.argmin(abs(R[:, 0] - y))]) for y in (26, 50, 100, 200)))

far, _, most = histories({"Mars": (.1, 0), "the nearest star": (.05, STAR), "12 light-years": (.05, TWELVE)})
print("3. What the same work earns there, compared with what it would have earned here on the day when it was done (from year 100 to year 160, 300 random histories):\n  ", ", ".join("%s %.0f%%" % (k, 100 * v) for k, v in far.items()))
print("   (the largest part of one day's new coins that all three got together: %.0f%%. A fifth of all coins lies there)" % (100 * most))
wild, _, _ = histories({"Mars": (.1, 0), "the nearest star": (.05, STAR), "12 light-years": (.05, TWELVE)}, swing=.015)
print("   (Here mining goes up and down by two thirds of a percent a day. If it's 1.5%, as with Bitcoin since 2019:", ", ".join("%s %.0f%%" % (k, 100 * v) for k, v in wild.items()) + ")")

print("4. What a young ledger lacks in its first 26 years, when neither lost coins nor fees come back yet, and how much of it new coins cover, if a piece of work costs a tenth more there")
print("   for every $1,000 that comes there, it lacks at most $%.0f" % (1000 * MARK * T * 5 / 3))
for start in (50, 100, 200):
    a = part[(R[:, 0] >= start) & (R[:, 0] < start + T)].mean(); need = 1.1
    print("   if it begins in year %-3d: %.0f%% on Mars, and %.0f%% at the nearest star" % (start, 100 * a * far["Mars"] / need, 100 * a * far["the nearest star"] / need))

print("5. Whatever the worlds report, does the pay stay within the timetable?")
rnd = random.Random(1); worst = 0.
for _ in range(20000):                          # one day each: up to nine boxes with random parts of all coins, and random claims
    cut = sorted(rnd.random() for _ in range(rnd.randint(1, 9))); parts = [b - a for a, b in zip([0] + cut, cut)]
    worst = max(worst, sum(min(10 * rnd.random(), p) for p in parts))
print("   In 20,000 random cases, all worlds together got at most %.4f of the day's new coins" % worst)

print("6. A small world, where whole wallets get lost by chance, on a ledger that begins in year 100 with all its coins. In how many of the next 1,000 years do its miners earn less than our low mark (0.0365% of the coins in use a year)?")
def small_world(wallets, new_coins, pot, door, steps=4, years=1000, runs=300):
    """The wallets hold 1, 1/2, 1/3 ... of the largest one. pot: what decays goes into it, and it pays whatever is missing to the low mark, or an eighth of itself in a period if that is more.
    door: the part of all coins that it gets on the first day. new_coins: Earth pays for the work that is done there, as long as mining there pays. Returns the part of the years in percent, and the same for the first 26."""
    g = np.random.default_rng(5); dt = 1 / steps; n = years * steps; size = 1 / np.arange(1, wallets + 1); size /= size.sum()
    left = lambda x: np.clip(x - 1, 0, 1)**2; ages = int(2 * T / dt) + 2; K = left(np.arange(1, ages + 1) * dt / T) - left(np.arange(ages) * dt / T)   # the part of a lost coin that decays in each quarter of a year
    lost, use, total, store, short = np.zeros((n, runs)), np.full(runs, 1 - door), np.ones(runs), np.full(runs, door), np.zeros(n)
    for i in range(n):
        past = np.arange(max(0, i - ages + 1), i); decay = K[i - past] @ lost[past] if i else np.zeros(runs)
        year = 100 + i * dt; help_ = far["Mars"] * part[int(year / T * 200)] / 1.1 if new_coins else 0.   # what new coins cover of the cost of a piece of work
        mark = MARK * use * dt; own = decay
        if pot: store = store + decay; own = np.minimum(store, np.maximum(mark * (1 - help_), store * (1 - (7 / 8)**(dt / T)))); store = store - own
        earth = np.minimum(own * help_ / (1 - help_), total * (out(year + dt) - out(year))); short[i] = np.mean(own + earth < 0.99 * mark)
        use = use + own + earth; total = total + earth
        lost[i] = use * np.minimum(FEES * dt + size @ (g.random((wallets, runs)) < LOSS * dt), .95); use = use - lost[i]
    return 100 * short.mean(), 100 * short[:int(T / dt)].mean()
for w in (30, 100, 1000):
    print("   %4d wallets: %2.0f%% of all years if what decays goes straight to the miners, %2.0f%% with new coins from Earth, %2.0f%% if there is a pot as well, and %.1f%% if that begins with a 64th of all coins" % (w, small_world(w, False, False, 0)[0], small_world(w, True, False, 0)[0], small_world(w, True, True, 0)[0], small_world(w, True, True, 1 / 64)[0]))
