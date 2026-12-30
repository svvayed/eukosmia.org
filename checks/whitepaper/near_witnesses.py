"""Tree or network: whose word does a receiver wait for?

A gift goes from one world to another. The receiver wants to know that its giver has not given the same coins to somebody else as well.
In a TREE he asks one place, and that is Earth. In a NETWORK every world has named a few others beforehand (here its four nearest neighbors),
and he waits until three of the four have confirmed the page on which his gift stands. (Four, because then one of them may be broken or silent.)
How much longer than the light takes does he have to wait, one way and the other? And because that only works if Earth's box for the giver waits for the same
three (see the proof), how much longer do the giver's gifts to Earth take then? Nothing here but distances: no ledgers, no coins, nobody who cheats.

The real star systems around us: "The 10 parsec sample" by Reyle and others, in the version of 2023, free at https://gruze.org/10pc/
Python 3, no packages:   python3 near_witnesses.py The10pcSample_v2.csv
Written by Claude, a model made by Anthropic (28 and 29 December 2026). No person has checked it yet."""
import csv, math, random, statistics as st, sys

T = 2**60 / 1420405751.768 / 86400 / 365.25                                     # one period, 25.72 years
LY = 3.261563777

def systems(catalog):
    s = {}
    for x in csv.DictReader(open(catalog, encoding="utf-8", errors="replace")):
        if x["OBJ_CAT"] == "Planet": continue
        try: p, ra, de = float(x["PARALLAX"]), math.radians(float(x["RA"])), math.radians(float(x["DEC"]))
        except ValueError: continue
        e = float(x["PARALLAX_ERROR"] or 99); y = s.setdefault(x["NB_SYS"], [1e9, None, set()]); y[2].add(x["OBJ_CAT"])
        if e < y[0]: d = 1000 / p * LY; y[0], y[1] = e, (d * math.cos(de) * math.cos(ra), d * math.cos(de) * math.sin(ra), d * math.sin(de))
    return [y[1] for y in s.values() if y[2] - {"BD", "BD?"}]                    # with a star or a white dwarf

def waits(worlds, reach, names, enough):
    """For every pair of worlds within `reach` of Earth: the light's own time, and how much longer it takes to hear from Earth, and from `enough` of the giver's `names` nearest neighbors"""
    E = (0.0, 0.0, 0.0); all_of_them = worlds + [E]; near = [w for w in worlds if math.dist(w, E) <= reach]; out = []
    for w in near:
        U = sorted((u for u in all_of_them if u is not w), key=lambda u: math.dist(w, u))[:names]
        for v in near:
            if v is w: continue
            d = math.dist(w, v); tree = math.dist(w, E) + math.dist(E, v)
            net = sorted(d if u is v else math.dist(w, u) + math.dist(u, v) for u in U)[enough - 1]
            assert net <= d + 2 * math.dist(w, U[-1]) + 1e-9                    # never more than twice the way to the farthest of the names
            out.append((math.dist(w, E), math.dist(v, E), d, tree - d, net - d))
    return out

def home(worlds, reach, names, enough):
    """The price: for every world within `reach`, the way to Earth, and how much longer a gift home takes if Earth waits for `enough` of the names as well. (If Earth is one of the names, it need not wait for itself.)"""
    E = (0.0, 0.0, 0.0); out = []
    for w in worlds:
        d = math.dist(w, E)
        if d > reach: continue
        U = sorted((u for u in worlds + [E] if u is not w), key=lambda u: math.dist(w, u))[:names]
        out.append((d, sorted(d if u is E else math.dist(w, u) + math.dist(u, E) for u in U)[enough - 1] - d))
    return out

def say_home(what, a):
    x = sorted(y[1] for y in a); print("%-58s %6d worlds | the way home: %4.1f years | a gift home takes longer by %3.1f years (one in ten by more than %4.1f)" % (what, len(a), st.median(y[0] for y in a), st.median(x), x[int(.9 * len(x))]))

def say(what, a):
    q = lambda k: (st.median(x[k] for x in a), sorted(x[k] for x in a)[int(.9 * len(a))])
    d, t, n = q(2), q(3), q(4)
    print("%-58s %6d pairs | light alone: %4.1f years | longer, if Earth is asked: %4.1f (one in ten more than %4.1f) | if the neighbors are: %4.1f (%4.1f) | the neighbors are sooner: %3.0f%%"
          % (what, len(a), d[0], t[0], t[1], n[0], n[1], 100 * sum(x[4] < x[3] for x in a) / len(a)))

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit("Usage: python3 near_witnesses.py The10pcSample_v2.csv. That is the list of all known stars within 10 parsecs, free at https://gruze.org/10pc/. Save it in this folder.")
    S = systems(sys.argv[1]); print("%d star systems within 32.6 light-years, %d of them within %.1f" % (len(S), sum(math.hypot(*p) <= T for p in S), T))
    for names, enough in ((4, 3), (7, 5)):
        print("\n%d of %d" % (enough, names)); a = waits(S, T, names, enough); say("Every one of these is inhabited, pairs within 25.7", a)
        say("   both within 13 light-years of Earth", [x for x in a if max(x[:2]) <= 13]); say("   both farther than 13", [x for x in a if min(x[:2]) > 13])
        say("   both farther than 13, and next to each other (up to 7)", [x for x in a if min(x[:2]) > 13 and x[2] <= 7])
        b = []; r = random.Random(1)
        for _ in range(300):
            some = [p for p in S if r.random() < 1 / 8]
            if len(some) > names: b += waits(some, T, names, enough)
        h = home(S, T, names, enough); say_home("Every one is inhabited: the price for gifts home", h); say_home("   from within 13 light-years", [x for x in h if x[0] <= 13]); say_home("   from farther than 13", [x for x in h if x[0] > 13])
        c = []; r = random.Random(1)
        for _ in range(300):
            some = [p for p in S if r.random() < 1 / 8]
            if len(some) > names: c += home(some, T, names, enough)
        say("One in eight is inhabited (300 draws), pairs within 25.7", b); say("   both farther than 13, and next to each other (up to 13)", [x for x in b if min(x[:2]) > 13 and x[2] <= 13]); say_home("   the price for gifts home, from farther than 13", [x for x in c if x[0] > 13])
