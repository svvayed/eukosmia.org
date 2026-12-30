"""Does a tree or a network of ledgers hold together better when some of them fail? (Eukosmia, draft 0.1: section 9 of the whitepaper, and Part 7 of the Specification, *A network of neighbors*.)

Python 3 with NumPy and SciPy. Run it with:   python3 network_of_worlds.py      (a few seconds)

100,000 worlds lie at random in space, as densely as if one star system in eight around the Sun were inhabited. Coins can go from one ledger to the next, along connections.
Then some ledgers fail, picked at random, and each connection of theirs is dead. How many of the others can a typical world still reach, over any number of steps?
 - A tree: each world is connected to the world that founded it, and to those that it has founded itself. In one kind, that is the nearest world closer to the middle.
   In the other, the steps are as long as they can be, so there are as few worlds on the way as possible: of all worlds within 26 light-years, the one that is closest to the middle.
 - A network: each world is connected to its six nearest neighbors, as long as they are within 26 light-years. (With three, four and eight as well, to compare.)
And the same for the real map of the stars around us, which the whitepaper shows. Their places are in stars_within_33_light_years.csv (x, y and z in light-years, with the Sun in the middle).
What it leaves out: how many coins can take a detour (that depends on how far neighbors trust each other), worlds that fail together because they lie together, and ledgers that are mended.
Written by Claude, a model made by Anthropic (December 2026). No person has checked it yet."""
import csv
import math
import os
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

N = 100_000
REACH = 2**60 / 1420405751.768 / 86400 / 365.25                     # one period of light, 25.72 light-years
DENSITY = 268 / (4 / 3 * math.pi * 32.6156**3) / 8                  # 268 star systems with a star or a white dwarf within 32.6 light-years, and one in eight inhabited
RADIUS = (N / DENSITY / (4 / 3 * math.pi)) ** (1 / 3)
FAILED = (.001, .01, .05, .1, .2, .3, .5, .6, .7)

def worlds(rng):
    p = rng.normal(size=(N, 3)); p *= (RADIUS * rng.random(N) ** (1 / 3) / np.linalg.norm(p, axis=1))[:, None]; p[0] = 0
    return p, cKDTree(p), np.linalg.norm(p, axis=1)

def trees(p, tree, out):
    d, near = tree.query(p, k=65); closer = out[near] < out[:, None]; first = closer.argmax(1); mother = near[np.arange(N), first]; mother[~closer.any(1)] = 0      # the nearest world closer to the middle
    far = np.where(d <= REACH, out[near], np.inf); best = near[np.arange(N), far.argmin(1)]; longest = np.where(out[best] < out, best, mother)                        # the longest step toward the middle
    i = np.arange(1, N); return (i, mother[1:]), (i, longest[1:])

def network(p, tree, k):
    d, near = tree.query(p, k=k + 1); close = d[:, 1:].ravel() <= REACH; return np.repeat(np.arange(N), k)[close], near[:, 1:].ravel()[close]                    # a neighbor farther off than 26 light-years doesn't count

def typical(ways, alive):
    """Of all worlds that are left, how many can a typical one (the median) still reach?"""
    a, b = ways; ok = alive[a] & alive[b]; g = coo_matrix((np.ones(ok.sum(), dtype=np.int8), (a[ok], b[ok])), shape=(N, N)); piece = connected_components(g, directed=False)[1]
    size = np.bincount(piece[alive], minlength=piece.max() + 1); return np.median(size[piece[alive]]) / alive.sum()

def real_map(file="stars_within_33_light_years.csv", draws=1000):
    """The picture in the whitepaper (Figure 5): the 268 star systems within 33 light-years at their real places, from the catalog of Reyle and others (2021, in its update of 2023), and 27 ledgers that have failed."""
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), file); p = np.array([(0., 0., 0.)] + [tuple(map(float, row[1:])) for row in list(csv.reader(open(here, encoding="utf8")))[1:]])
    n = len(p); r = np.linalg.norm(p, axis=1); apart = np.linalg.norm(p[:, None] - p[None], axis=2); near = np.argsort(apart, axis=1); bad = round((n - 1) / 10)
    tree = [(i, next(j for j in near[i] if r[j] < r[i])) for i in range(1, n)]; net = sorted({tuple(sorted((i, int(j)))) for i in range(n) for j in near[i][1:7]})
    longest = [max(apart[a, b] for a, b in ways) for ways in (tree, net)]; assert max(longest) <= REACH                                                              # no connection is longer than 26 light-years
    lost = []
    for seed in range(draws):
        dead = set((1 + np.random.default_rng(seed).permutation(n - 1)[:bad]).tolist()); lost.append([])
        for ways in (tree, net):
            a, b = zip(*[(a, b) for a, b in ways if a not in dead and b not in dead]); piece = connected_components(coo_matrix((np.ones(len(a)), (a, b)), shape=(n, n)), directed=False)[1]
            lost[-1].append(sum(piece[i] != piece[0] for i in range(n) if i not in dead))
    lost = np.array(lost); usual = np.median(lost, axis=0); return n - 1, bad, len(net), longest, usual, np.quantile(lost, (.25, .75), axis=0), lost[:, 1].max(), next(k for k in range(draws) if tuple(lost[k]) == tuple(usual))

def percent(x): return "%.0f%%" % (100 * x) if x > .9995 or .01 <= x < .985 else "%.1f%%" % (100 * x) if x >= .001 else "%.2f%%" % (100 * x)

if __name__ == "__main__":
    rng = np.random.default_rng(2026); p, tree, out = worlds(rng); near, long = trees(p, tree, out)
    shapes = [("a tree, nearest neighbors", near), ("a tree, longest steps", long)] + [("a network, %s neighbors each" % n, network(p, tree, k)) for n, k in (("3", 3), ("4", 4), ("6", 6), ("8", 8))]
    depth = np.zeros(N, dtype=int); at = np.arange(N); up = np.zeros(N, dtype=int); up[long[0]] = long[1]
    while at.any(): depth += at > 0; at = up[at]
    print("100,000 worlds, up to %.0f light-years from the middle. By the longest steps, a typical one is %d steps away from it" % (RADIUS, np.median(depth)))
    print("Of all ledgers that are left, a typical one can still reach:")
    print("%-28s" % "ledgers that have failed" + "".join("%8s" % ("%g%%" % (100 * f)) for f in FAILED))
    order = rng.permutation(N)
    for name, ways in shapes:
        line = []
        for f in FAILED: alive = np.ones(N, dtype=bool); alive[order[:int(f * N)]] = False; line.append(typical(ways, alive))
        print("%-28s" % name + "".join("%8s" % percent(x) for x in line))
    stars, bad, ways, longest, usual, middle, most, draw = real_map()
    print("Figure 5, the real map: %d star systems within 33 light-years, %d of them with a failed ledger. The longest connection is %.1f light-years in the tree, and %.1f in the network (which has %d of them)" % (stars, bad, *longest, ways))
    print("In the usual one of 1,000 draws, %d others are cut off from Earth in the tree (in the middle half of the draws, %d to %d), and %d in the network (%d at most). The picture shows draw %d" % (usual[0], *middle[:, 0], usual[1], most, draw))
