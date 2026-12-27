"""The calculations of our own behind the open problems in section 15 of
"Astromonetary Theory: Money Constrained by Physical Law" (SVVAYED, December 2026), with Appendix A and one sentence in section 8.

Python 3 with NumPy (and with pandas and openpyxl for parts 6 and 7). Run it with:   python3 open_problems.py     (some twenty seconds)
Parts 6 and 7 need free data. Put the files beside this program, or it leaves the two parts out:
  6: wp1392-global-database-historical-currencies-dataset-november-2026.xlsx, from the page of BIS Working Paper 1392 (Aldasoro and others 2026)
  7: data.csv, from https://github.com/D-PLACE/dplace-data, folder datasets/SCCS
Written by an AI (Claude, December 2026). No person has checked it yet."""
import cmath, math, os
from itertools import combinations, permutations, product
import numpy as np

# ------------------------------------------------------------------------------------------------ 1. How long a lag can a fixed supply bear? (problem 4)
def growing(m, b, T, opposite):
    """How many ways a small deviation can grow: the zeros with a positive real part of the equation in Appendix A, counted by how often it winds around zero."""
    def f(s):
        z = cmath.exp(-s * T)
        return s + m * (1 + z) * (b + (b - 1) * z) if opposite else 1 + m * (1 - z) * (b - (b - 1) * z) / s     # the second one always has the zero s = 0, because the sum of all money stays. It is divided out
    R, eps = 2.2 * m * (abs(b) + abs(b - 1)), 1e-6 * m             # no zero lies farther out than R
    n = int(4000 + 40 * R * T)
    path = [complex(eps, y) for y in np.linspace(R, -R, n)] + [eps + R * cmath.exp(1j * a) for a in np.linspace(-math.pi / 2, math.pi / 2, n)]
    v = [f(s) for s in path] + [f(path[0])]
    return round(sum(cmath.phase(v[i + 1] / v[i]) for i in range(len(v) - 1)) / (2 * math.pi))
settles = lambda m, b, T: growing(m, b, T, True) == 0 and growing(m, b, T, False) == 0
def longest(m, b):                                                    # the formula in Appendix A
    theta = math.acos(-1 / (2 * (b - 1))); return theta / (2 * m * (b - 1) * math.sin(theta))
def by_trying(m, b):
    lo, hi = 0.01 / m, 1000 / m
    while hi / lo > 1.0005:
        mid = math.sqrt(lo * hi); lo, hi = (mid, hi) if settles(m, b, mid) else (lo, mid)
    return lo
print("1. Two equal economies with a fixed supply of money (problem 4)")
print("   the longest lag at which they settle, for a share of 2%% a year and an elasticity of 5: %.1f years by the formula, %.1f by trying" % (longest(.02, 5), by_trying(.02, 5)))
print("   the same for elasticities of 1.6, 2 and 3: " + ", ".join("%.1f and %.1f" % (longest(.02, b), by_trying(.02, b)) for b in (1.6, 2, 3)))
print("   elasticities from 0.51 to 1.49, lags up to 5,000 years: they settle in", sum(settles(.02, b, T) for b in np.linspace(.51, 1.49, 8) for T in (1, 10, 100, 1000, 5000)), "of 40 cases")
print("   elasticities from 0.1 to 0.49, lags from a day on: in", sum(settles(.02, b, T) for b in np.linspace(.1, .49, 8) for T in (.003, 1, 10, 100, 1000)), "of 40")

# ------------------------------------------------------------------------------------------------ 2. What does old news cost a market? (problem 20)
print("\n2. A market that clears on old values (problem 20)")
g = np.random.default_rng(1)
for rho in (.9, .7, .4):
    A = B = C = D = E = 0.
    for _ in range(300):
        old = g.normal(size=2000); new = rho * old + math.sqrt(1 - rho**2) * g.normal(size=2000)     # what each is willing to pay, on departure and on arrival
        A += new[np.argsort(-old)[:1000]].sum() - new.sum() / 2; B += np.sort(new)[1000:].sum() - new.sum() / 2      # half as many pieces as people
        q = old - old.mean()
        C += (new * rho * q - (rho * q)**2 / 2).sum(); E += (new * q - q**2 / 2).sum(); D += ((new - new.mean())**2 / 2).sum()
    print("   correlation %.1f: single pieces keep %.2f of the gains. Goods that can be divided keep %.2f (its square is %.2f), and %.2f if everybody orders as if it were today (2 x correlation - 1 = %.1f)" % (rho, A / B, C / D, rho**2, E / D, 2 * rho - 1))

# ------------------------------------------------------------------------------------------------ 3. When do stars open their courts? (problem 21)
print("\n3. Open courts (problem 21): every map of two to six stars on which each can be reached from each other one, every choice of open courts, every price of a court")
maps = states = shut = linked = other = 0
for n in range(2, 7):
    E = list(combinations(range(n), 2)); full = (1 << n) - 1
    for k in range(1 << len(E)):
        near = [0] * n
        for e, (i, j) in enumerate(E):
            if k >> e & 1: near[i] |= 1 << j; near[j] |= 1 << i
        seen = todo = 1                                               # can everybody be reached at all?
        while todo:
            i = (todo & -todo).bit_length() - 1; todo &= todo - 1; fresh = near[i] & ~seen; seen |= fresh; todo |= fresh
        if seen != full: continue
        maps += 1; reach = []                                         # reach[S][i]: how many others i can reach if the courts of S are open
        for S in range(1 << n):
            r = [0] * n; left = full
            while left:
                group = todo = left & -left
                while todo:
                    i = (todo & -todo).bit_length() - 1; todo &= todo - 1
                    fresh = (near[i] if S >> i & 1 else near[i] & S) & ~group; group |= fresh; todo |= fresh
                left &= ~group; size = bin(group).count("1") - 1
                for i in range(n):
                    if group >> i & 1: r[i] = size
            reach.append(r)
        for S in range(1 << n):
            keep = min((reach[S][i] - reach[S ^ 1 << i][i] for i in range(n) if S >> i & 1), default=n)     # whoever has an open court keeps it if it costs at most this
            open_ = max((reach[S | 1 << i][i] - reach[S][i] for i in range(n) if not S >> i & 1), default=0)  # whoever has none opens one if it costs less than this
            if keep <= 0 or open_ > keep: continue                    # no price makes this choice stable
            states += 1
            if S == 0: shut += 1
            elif reach[S][0] == n - 1: linked += 1
            else: other += 1
print("   %d maps, %d choices that are stable at some price: %d with all courts closed, %d with everybody linked, %d of any other kind" % (maps, states, shut, linked, other))

# ------------------------------------------------------------------------------------------------ 4. How many have to agree? (problem 25)
def discerning(states, ops, allowed):
    """Ruppert's recipe (2000, Definition 13): is there a first state, a split into two teams and an operation for each party, so that everybody can tell afterward which team began?"""
    n = len(allowed); orders = [s for a in range(1, n + 1) for s in permutations(range(n), a)]
    for start in states:
        for names in product(*allowed):
            seen = []
            for order in orders:
                q, answer = start, {}
                for i in order: answer[i], q = ops[names[i]](q)
                seen.append((order[0], [(i, (answer[i], q)) for i in order]))
            for split in range(1, 2 ** (n - 1)):
                team = {0} | {i for i in range(1, n) if not split >> (i - 1) & 1}
                saw = [(set(), set()) for _ in range(n)]
                for first, views in seen:
                    for i, v in views: saw[i][first in team].add(v)
                if all(not (a & b) for a, b in saw): return True
    return False
def number(states, ops, roles, most):
    best = 1
    for n in range(2, min(most, len(roles)) + 1):
        if not any(discerning(states, ops, [list(r) for r in who]) for who in sorted({tuple(sorted(map(tuple, c))) for c in combinations(roles, n)})): break
        best = n
    return best
yes, no, B = "yes", "no", 7
take = lambda x: lambda b: (yes, b - x) if b >= x else (no, b)
give = lambda x: lambda b: ("done", b + x)
account = {**{"pay%d" % x: take(x) for x in range(1, 7)}, "get1": give(1), "get2": give(2)}; pays, gets = ["pay%d" % x for x in range(1, 7)], ["get1", "get2"]
D = [(w, t) for w in ("locked", "claimed", "returned") for t in ("before", "after")]
claim = lambda q: (yes, ("claimed", q[1])) if q == ("locked", "before") else (no, q)
back  = lambda q: (yes, ("returned", q[1])) if q == ("locked", "after") else (no, q)
bell  = lambda q: ("done", (q[0], "after"))
tools = [
 ("known: a register that anybody can write", "1", [0, 1], {"w0": lambda q: ("done", 0), "w1": lambda q: ("done", 1)}, [["w0", "w1"]] * 4, 4),
 ("known: test-and-set", "2", [0, 1], {"t": lambda q: (q, 1)}, [["t"]] * 4, 4),
 ("known: an account with one owner", "1", range(B + 1), account, [pays, gets, gets, gets], 4),
 ("known: an account with two owners", "2", range(B + 1), account, [pays, pays, gets, gets], 4),
 ("known: an account with three owners", "3", range(B + 1), account, [pays, pays, pays, gets], 4),
 ("a deposit with a deadline, once everybody agrees on the time", "1", D, {"claim": claim, "back": back}, [["claim"], ["back"]], 4),
 ("the same, if one party says when the time is up", "2", D, {"claim": claim, "back": back, "bell": bell}, [["claim"], ["back"], ["bell"]], 4),
 ("the same, if either of two parties may say it", "3", [(w, t) for w in ("locked", "claimed", "returned") for t in ("before", "after, said a", "after, said b")],
  {"claim": claim, "back": lambda q: (yes, ("returned", q[1])) if q[0] == "locked" and q[1] != "before" else (no, q),
   "a": lambda q: ("done", (q[0], "after, said a")) if q[1] == "before" else ("done", q), "b": lambda q: ("done", (q[0], "after, said b")) if q[1] == "before" else ("done", q)},
  [["claim"], ["back"], ["a"], ["b"]], 4),
 ("new money, each from a share of his own", "1", list(product((0, 1), repeat=4)), {"m%d" % i: (lambda i: lambda q: (yes, tuple(1 if j == i else q[j] for j in range(4))) if not q[i] else (no, q))(i) for i in range(4)}, [["m0"], ["m1"], ["m2"], ["m3"]], 4),
 ("new money from one common rest, as much as each likes", "all", range(B + 1), account, [pays] * 4, 4),
]
print("\n4. How many have to agree (problem 25). \"All\" means as many as take part, here four")
for name, paper, S, ops, roles, most in tools: print("   %-66s expected %-4s here %d" % (name, paper, number(S, ops, roles, most)))

# ------------------------------------------------------------------------------------------------ 5. Where stars stand close enough for trust alone (section 8)
print("\n5. Trust alone in the middle of the galaxy (section 8), with the map of Balbi, Hami & Kovacevic 2020")
reach = math.log(2) / (4 * .05); needed = 2.743 / (4 / 3 * math.pi * reach**3)                    # 2.743 neighbors within reach join everybody into one network (Torquato & Jiao 2012)
here = 1.844e-3                                                                                    # star systems in a cubic light-year around us (star_network.py)
def density(x, y, z=0):                                                                            # in kiloparsecs, with z toward the galaxy's poles, as a multiple of the one around the Sun
    r = math.hypot(x, y); bulge = 13.7 * math.exp(-math.sqrt(((x / 1.59)**2 + (y / .424)**2)**2 + (z / .424)**4) / 2) if r < 2.5 else 0
    return (bulge + .14 * math.exp((8.3 - r) / 3.5 - abs(z) / .325)) / .14
edge = lambda ux, uy, uz=0: next(k / 1000 for k in range(1, 8300) if density(ux * k / 1000, uy * k / 1000, uz * k / 1000) < needed / here) * 3261.56
print("   goods worth twice their cost reach %.2f light-years on trust, so stars have to stand %.1f times as densely as here" % (reach, needed / here))
print("   that is so up to %.0f light-years from the center along the longest direction, up to %.0f across it, and up to %.0f toward the galaxy's poles" % (edge(1, 0), edge(0, 1), edge(0, 0, 1)))

# ------------------------------------------------------------------------------------------------ 6. How currencies die (problem 55)
f = "wp1392-global-database-historical-currencies-dataset-november-2026.xlsx"
if os.path.exists(f):
    import pandas as pd
    d = pd.read_excel(f, sheet_name="Data"); born, died = (pd.to_numeric(d[c], errors="coerce") for c in ("Issue year", "Discontinuation year"))
    print("\n6. How currencies die (problem 55): %d official currencies. Only what happened since 1850 counts" % len(d))
    for lo, hi in ((0, 10), (10, 20), (20, 150)):
        years = deaths = 0
        for a, b in zip(born, died):
            end = b if b == b else 2026; years += max(0, min(hi, end - a) - max(lo, 1850 - a))
            deaths += b == b and end >= 1850 and (lo < end - a <= hi or lo == end - a == 0)
        print("   from %2d to %3d years of age: %3d ended in %5.0f years, or %.1f%% a year" % (lo, hi, deaths, years, 100 * deaths / years))
else: print("\n6. (left out: the file with the currencies is not here)")

# ------------------------------------------------------------------------------------------------ 7. Peoples with fewer than a thousand members (problem 58)
if os.path.exists("data.csv"):
    import pandas as pd
    d = pd.read_csv("data.csv", usecols=["soc_id", "var_id", "code"], low_memory=False); d["code"] = pd.to_numeric(d["code"], errors="coerce")
    size = d[d.var_id == "SCCS1122"].set_index("soc_id")["code"]; money = d[d.var_id == "SCCS17"].set_index("soc_id")["code"]
    small = money[size[size < 3].index]                               # codes 1 and 2 of the first: 10 to 99, and 100 to 999. Codes of the second: 1 no money, 3 tokens of conventional value
    print("\n7. Money among small peoples (problem 58), in the Standard Cross-Cultural Sample:\n   %d of %d had fewer than a thousand members. Of these, %d had tokens such as shells, and %d no money at all" % (len(small), len(size), (small == 3).sum(), (small == 1).sum()))
else: print("\n7. (left out: the file with the peoples is not here)")
