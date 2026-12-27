#!/usr/bin/env python3
"""How many star systems lie within reach, and when do the stars around us become one network? (Section 8, Appendix A.)

Astromonetary Theory: Money Constrained by Physical Law. Needs numpy and scipy, and the list of all known stars and
brown dwarfs within 10 parsecs by Reyle and others (2021, updated in 2023), The10pcSample_v2.csv, from
https://gruze.org/10pc/. Run it with:   python3 star_network.py The10pcSample_v2.csv        (a minute or two)

Each star system gets one position, from its most exact parallax. The Sun stands in the middle. Two systems are linked if
a deal can reach from one to the other. For goods worth twice what they cost, at an interest rate of 5%, that is 3.5
light-years on trust alone, 6.9 if the contract can be enforced against one side, and 13.9 for a gift (Table 5).
"""
import csv, math, sys, collections
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

LY = 3.2615637771674333                                  # light-years in a parsec
EDGE = 10 * LY                                           # where the list ends
NEIGHBORS = 2.743                                        # at the threshold, Torquato & Jiao 2012: 8 times 0.34289
bad = count = 0

def show(what, paper, value, tol, unit=""):
    global bad, count
    ok = abs(value - paper) <= tol; bad += not ok; count += 1
    print(f"  {what:<76} paper {paper:<8g} here {value:<9.4g}{unit} {'ok' if ok else '<<< DOES NOT MATCH'}")

def read(path):
    systems = collections.defaultdict(list)
    try: rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    except FileNotFoundError: sys.exit(f"{path} is not here. It is the list of all known stars within 10 parsecs, free at https://gruze.org/10pc/. Save it in this folder.")
    for row in rows:
        if row["OBJ_CAT"] != "Planet": systems[row["NB_SYS"]].append(row)
    out = []
    for rows in systems.values():
        best = min(rows, key=lambda r: float(r["PARALLAX_ERROR"] or 99))
        far = 1000 / float(best["PARALLAX"]) * LY
        if far > EDGE: continue
        ra, dec = math.radians(float(best["RA"])), math.radians(float(best["DEC"]))
        place = (far * math.cos(dec) * math.cos(ra), far * math.cos(dec) * math.sin(ra), far * math.sin(dec))
        shines = any(r["OBJ_CAT"] not in ("BD", "BD?") for r in rows)
        out.append((rows[0]["SYSTEM_NAME"], shines, place))
    return out

def clusters(X, reach, hears=None, trust=0.0):
    """Join all that are linked. hears: which systems have courts that hear strangers (all of them, if left out)."""
    parent = list(range(len(X)))
    def root(i):
        while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
        return i
    alone = np.ones(len(X), bool)
    for i, j in cKDTree(X).query_pairs(reach):
        if hears is not None and not (hears[i] or hears[j]) and np.linalg.norm(X[i] - X[j]) > trust: continue
        parent[root(i)] = root(j); alone[i] = alone[j] = False
    roots = [root(i) for i in range(len(X))]
    return roots, collections.Counter(roots), int(alone.sum())

def share_at_random(points, density, reach):
    """Points strewn at random in a ball, as thinly as the stars: the share of them in the largest cluster."""
    ball = (points / (4 / 3 * math.pi * density)) ** (1 / 3)
    u = rng.normal(size=(points, 3)); u *= (ball * rng.random(points) ** (1 / 3) / np.linalg.norm(u, axis=1))[:, None]
    pairs = cKDTree(u).query_pairs(reach, output_type="ndarray")
    links = coo_matrix((np.ones(len(pairs)), (pairs[:, 0], pairs[:, 1])), shape=(points, points))
    return np.bincount(connected_components(links, directed=False)[1]).max() / points

reach = lambda worth, interest, crossings: math.log(worth) / interest / crossings
TRUST, COURT, GIFT = (reach(2, 0.05, k) for k in (4, 2, 1))
stars = read(sys.argv[1] if len(sys.argv) > 1 else "The10pcSample_v2.csv")
rng = np.random.default_rng(2026)

print("How many other star systems lie that close to the Sun (Tables 2, 3 and 5; without brown dwarfs)")
far = sorted(math.dist((0, 0, 0), p) for _, shines, p in stars if shines)
inside = lambda r: sum(f <= r for f in far)
density = len(far) / (4 / 3 * math.pi * EDGE ** 3); spread = lambda r: density * 4 / 3 * math.pi * r ** 3
for r, paper in ((1.4, 0), (TRUST, 0), (COURT, 2), (10, 7), (reach(10, .05, 4), 15), (GIFT, 29), (reach(10, .05, 2), 108)):
    show(f"within {r:.1f} light-years", paper, inside(r), 0)
for r, paper, tol in ((reach(1000, .05, 4), 320, 10), (reach(10, .05, 1), 750, 20), (reach(1000, .05, 2), 2500, 60), (reach(1000, .05, 1), 20000, 400)):
    show(f"within {r:.0f} light-years, if stars are spread as evenly there", paper, spread(r), tol)

for brown in (False, True):
    chosen = [(n, p) for n, shines, p in stars if shines or brown]
    X = np.array([(0, 0, 0)] + [p for _, p in chosen]); names = ["Sun"] + [n for n, _ in chosen]; n = len(chosen)
    print(f"\n{'With' if brown else 'Without'} brown dwarfs")
    show("star systems within 10 parsecs, besides ours", 338 if brown else 268, n, 0)
    rho = n / (4 / 3 * math.pi * EDGE ** 3); threshold = (NEIGHBORS / (4 / 3 * math.pi * rho)) ** (1 / 3)
    show("systems in 1,000 cubic light-years", 2.33 if brown else 1.84, 1000 * rho, 0.006)
    show("the threshold for points strewn as thinly, in light-years", 6.55 if brown else 7.1, threshold, 0.05)
    if not brown:
        for paper, k, what in ((2.45, 4, "trust alone"), (4.9, 2, "enforcement against one side"), (9.8, 1, "a gift")):
            show(f"interest rate in % at which {what} just reaches it", paper, 100 * math.log(2) / k / threshold, 0.05)
    for what, r, share in (("on trust alone", TRUST, None), ("with enforcement against one side", COURT, 75 if brown else 35), ("with gifts", GIFT, 100)):
        roots, size, alone = clusters(X, r); largest = max(size.values())
        if r == TRUST: show(f"{what}: systems in the largest cluster", 5 if brown else 4, largest, 0)
        else: show(f"{what}: largest cluster, in % of all systems", share, 100 * largest / (n + 1), 0.6)
        if r == TRUST and not brown: show("   systems with nobody within reach (of 269 with ours)", 195, alone, 0)
        if r == COURT and not brown:
            show("   systems in it", 95, largest, 0)
            print("   the Sun hangs together with:", ", ".join(names[i] for i in range(1, n + 1) if roots[i] == roots[0]))
        if r == COURT and brown: print("   the Sun belongs to it" if size[roots[0]] == largest else "   the Sun does not belong to it")
        if r == COURT:                                   # as many points strewn at random
            shares = []
            for _ in range(2000):
                u = rng.normal(size=(n, 3)); u *= (EDGE * rng.random(n) ** (1 / 3) / np.linalg.norm(u, axis=1))[:, None]
                shares.append(max(clusters(np.vstack([[0, 0, 0], u]), r)[1].values()) / (n + 1))
            lo, hi = 100 * np.quantile(shares, 0.05), 100 * np.quantile(shares, 0.95)
            show("   as many points at random, nine maps in ten: from ... %", 20 if brown else 10, lo, 4); show("   to ... %", 70 if brown else 40, hi, 4)
            show("   neighbors that a system has on average at that reach", 3.2 if brown else 2.6, rho * 4 / 3 * math.pi * r ** 3, 0.05)
            if not brown: show("   on a larger map, 30,000 points at random: largest cluster, in %", 3.5, 100 * float(np.mean([share_at_random(30_000, rho, r) for _ in range(20)])), 0.6)
            show("   and on a map of a million points", 80 if brown else 0.33, 100 * share_at_random(1_000_000, rho, r), 2 if brown else 0.1)
    if not brown:
        for r in np.arange(COURT, 8, 0.01):
            roots, size, _ = clusters(X, r)
            if size[roots[0]] > n / 4: show("the Sun joins the large cluster when deals reach so many light-years", 7.4, r, 0.05); break
    for interest, share, paper in ((.04, 1 / 3, (50, 77)), (.03, .1, (67, 81)), (.05, 1 / 3, (10, None))):
        if paper[brown] is None: continue
        got = [max(clusters(X, reach(2, interest, 2), rng.random(n + 1) < share, reach(2, interest, 4))[1].values()) / (n + 1) for _ in range(1000)]
        show(f"at {100 * interest:.0f}% interest, one star in {1 / share:.0f} hears strangers: largest cluster, in %", paper[brown], 100 * float(np.median(got)), 2.5)

print(f"\n{count} numbers, {bad} that do not match")
raise SystemExit(1 if bad else 0)
