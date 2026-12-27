#!/usr/bin/env python3
"""How far does a contract reach, and how far a ring of givers? Found without the formulas of the paper.

Astromonetary Theory: Money Constrained by Physical Law. Sections 8 and 10, Table 5 and Appendix A.
Needs numpy and scipy. Run it with:   python3 any_timing.py        (some seconds)

Part 1. A solver may choose every delivery and every payment, as large or small as it likes and whenever it likes. It is
told only the story: what the goods cost and what they are worth, how patient people are, when light brings the news, and
that nobody may ever gain by walking away. For each kind of contract we look for the greatest distance at which it still
finds a plan that works.

Part 2. A ring of stars is played out step by step. One star stops giving, and we count the crossings of light until it
goes short itself. Then the solver looks for the greatest distance between neighbors at which nobody gains by stopping.

Distances are given as shares of D = ln(value / cost) / interest rate, which is how far a pure gift reaches from somebody
who counts the other's gain as their own.
"""
import math, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix

# ---------- Part 1: a contract between two stars ----------

def works(x, v, enforced_against=(), N=6, start=60, pattern=12, worth=lambda x: 1.0):
    """Is there any plan at all? One crossing takes N steps. Goods cost 1 and are worth v on arrival.
    x is the interest rate times the years of one crossing. After `start` steps the plan repeats itself every
    `pattern` steps, forever. worth(x): what a payment is worth to the seller on arrival, for each unit that it cost."""
    q = math.exp(-x / N); T = start + pattern; goods, money = 0, T; n = 2 * T

    def tail(kind, first, shift, times=1.0):            # everything of one kind that leaves from step `first` on
        row = np.zeros(n); first = max(first, 0)        # and arrives `shift` steps later, as counted at step 0
        for s in range(first, start): row[kind + s] += times * q ** (s + shift)
        for k in range(pattern):
            s = start + k
            if s < first: s += pattern * math.ceil((first - s) / pattern)
            row[kind + start + k] += times * q ** (s + shift) / (1 - q ** pattern)
        return row

    m = worth(x)
    A = [tail(goods, 0, 0) - tail(money, 0, N, m),      # on the first day, both have to gain (rows must not be above zero)
         tail(money, 0, 0) - tail(goods, 0, N, v)]
    for t in range(start + 2 * pattern + 1):            # whoever stops at step t loses what the other sends from t + N on
        if "seller" not in enforced_against: A.append((tail(goods, t, 0) - tail(money, t + N, N, m)) * q ** -t)
        if "buyer" not in enforced_against: A.append((tail(money, t, 0) - tail(goods, t + N, N, v)) * q ** -t)
    M = np.array(A); size = np.abs(M).max(axis=1); size[size == 0] = 1
    some_trade = tail(goods, 0, 0) * (1 - q)            # there has to be some trade
    res = linprog(np.zeros(n), A_ub=M / size[:, None], b_ub=np.zeros(len(M)), A_eq=[some_trade], b_eq=[1.0],
                  bounds=(0, None), method="highs")
    return res.status == 0

def farthest(v, **k):
    lo, hi = 1e-4, 1.5 * math.log(v)
    for _ in range(13):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if works(x, v, **k) else (lo, x)
    return lo / math.log(v)

# ---------- Part 2: a ring of stars, each giving to the next ----------

def crossings_until_short(n, how, steps=10):
    """Star 0 stops giving at time 0 and goes on taking. Star i gives to star i + 1. After how many crossings of light
    do the gifts to star 0 stop arriving? Everybody else follows one simple rule: give as long as you get, and as long as
    you know of nothing against the star that you give to. If the stars pay, whoever gets goods pays for them with money
    that it got for its own, and whoever is not paid stops. One crossing between neighbors takes `steps` steps, and the
    way from the star after a cheat to the star before it is as long as the way by the cheat (or by the rest of the ring,
    if that is shorter)."""
    far = steps * min(2, n - 2); end = 40 * steps
    gives = [[True] * end for _ in range(n)]; pays = [[True] * end for _ in range(n)]
    before = lambda table, i, t: True if t < 0 else table[i][t]       # until time 0 everything was in order
    for t in range(end):
        for i in range(n):
            gets = before(gives, (i - 1) % n, t - steps)              # goods from the star before
            if i == 0: gives[0][t] = False
            else:
                ok = gets
                if how == "complaints" and i == n - 1: ok &= before(gives, 0, t - steps - far)   # star 1 went short, and says so
                if how in ("record", "money and record") and i == n - 1: ok &= before(gives, 0, t - steps)
                if how == "money": ok &= before(pays, (i + 1) % n, t - steps)                    # was it paid?
                gives[i][t] = ok
            # a star pays for what arrives with what it was paid itself. Without goods it has no use for money, and stops
            pays[i][t] = gets and before(pays, (i + 1) % n, t - steps)
    stop = next(t for t in range(end) if not before(gives, n - 1, t - steps))
    return stop / steps

def ring(v, x, stars, lag, N=70, k=4):
    """Is there any plan by which nobody gains by stopping? x is the interest rate times one crossing, which takes k steps.
    lag: crossings from a stop until the giver before stops as well (its last gifts take one more)."""
    q = math.exp(-x / k); cols = 2 * stars * (N + 1); lag = round(lag * k)
    give = lambda i, t: i * (N + 1) + t                               # what star i gives at step t (steady after step N)
    rest = lambda i, t: (stars + i) * (N + 1) + min(t, N)             # all that it gives from then on, counted as of step t
    E = lil_matrix((stars * (N + 1), cols)); A = lil_matrix((stars * (N + 1), cols)); row = 0
    for i in range(stars):
        for t in range(N + 1):
            E[row, rest(i, t)] = 1 - q if t == N else 1
            E[row, give(i, t)] = -1
            if t < N: E[row, rest(i, t + 1)] = -q
            A[row, rest(i, t)] += 1
            A[row, rest((i - 1) % stars, t + lag)] -= v * q ** (lag + k)
            row += 1
    goal = np.zeros(cols); goal[:stars * (N + 1)] = -1
    res = linprog(goal, A_ub=csr_matrix(A), b_ub=np.zeros(row), A_eq=csr_matrix(E), b_eq=np.zeros(row),
                  bounds=[(0, 1)] * (stars * (N + 1)) + [(0, None)] * (stars * (N + 1)), method="highs")
    return res.status == 0 and -res.fun > 1e-6

def ring_reach(v, stars, lag):
    lo, hi = 1e-3, 1.5 * math.log(v)
    for _ in range(16):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if ring(v, x, stars, lag) else (lo, x)
    return lo / math.log(v)

if __name__ == "__main__":
    t0 = time.time(); worst = 0.0
    def line(what, got, want):
        global worst
        worst = max(worst, abs(got - want))
        print(f"{what:<92} {got:.3f} D   paper {want:.3f}")
    for v in (2.0, 10.0, 1000.0):
        print(f"\nGoods worth {v:.0f} times what they cost")
        line("a sale that can be enforced against the buyer", farthest(v, enforced_against=("buyer",)), 1 / 2)
        line("a sale that can be enforced against the seller", farthest(v, enforced_against=("seller",)), 1 / 2)
        line("a sale on trust", farthest(v), 1 / 4)
    print("\nGoods worth twice what they cost, if the payment is worth more or less on arrival than it cost")
    for what, worth, enforced, trust in (("paid in goods that are worth twice what they cost, too", lambda x: 2.0, 1, 1 / 2),
                                         ("paid with money that is good only for ordering something from the buyer's star", lambda x: math.exp(-2 * x), 1 / 4, 1 / 6),
                                         ("paid with money that lies at the seller's star already, and earns interest", lambda x: math.exp(x), 1, 1 / 3)):
        line(f"{what}: enforceable", farthest(2.0, enforced_against=("buyer",), worth=worth), enforced)
        line("    the same on trust", farthest(2.0, worth=worth), trust)
    print("\nA ring of stars, each giving to the next: crossings until a cheat goes short, and the reach of each link")
    for n in (3, 4, 5, 6, 8):
        for how, what, want in (("silence", "nobody says anything", n), ("complaints", "only the recipient can judge, and complains", min(4, n)),
                                ("record", "everybody can judge, and it is on record", 2), ("money", "they pay, and only the recipient can judge", min(4, n)),
                                ("money and record", "they pay, and everybody can judge", 2)):
            c = crossings_until_short(n, how)
            line(f"{n} stars, {what}: {c:g} crossings", ring_reach(2.0, n, c - 1), 1 / want)
    print(f"\nlargest difference {worst:.3f} D, {time.time() - t0:.0f} s")
    raise SystemExit(worst > 0.01)
