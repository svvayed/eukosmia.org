"""Does a tree or a network of ledgers hold together better when some of them fail? (Eukosmia, draft 0.1: section 9 of the whitepaper, and Part 7 of the Specification, *A network of neighbors*.)

Python 3 with NumPy and SciPy. Run it with:   python3 network_of_worlds.py      (about half a minute)

100,000 worlds lie at random in space, as densely as if one star system in eight around the Sun were inhabited. Coins can go from one ledger to the next, along connections.
Then some ledgers fail, picked at random, and each connection of theirs is dead. How many of the others can a typical world still reach, over any number of steps?
 - A tree: each world is connected to the world that founded it, and to those that it has founded itself. In one kind, that is the nearest world closer to the middle.
   In the other, the steps are as long as they can be, so there are as few worlds on the way as possible: of all worlds within 26 light-years, the one that is closest to the middle.
 - A network: each world is connected to its six nearest neighbors. (With three, four and eight as well, to compare.)
What it leaves out: how many coins can take a detour (that depends on how far neighbors trust each other), worlds that fail together because they lie together, and ledgers that are mended.
Written by Claude, a model made by Anthropic (December 2026). No person has checked it yet."""
import math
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
    near = tree.query(p, k=k + 1)[1][:, 1:]; return np.repeat(np.arange(N), k), near.ravel()

def typical(ways, alive):
    """Of all worlds that are left, how many can a typical one (the median) still reach?"""
    a, b = ways; ok = alive[a] & alive[b]; g = coo_matrix((np.ones(ok.sum(), dtype=np.int8), (a[ok], b[ok])), shape=(N, N)); piece = connected_components(g, directed=False)[1]
    size = np.bincount(piece[alive], minlength=piece.max() + 1); return np.median(size[piece[alive]]) / alive.sum()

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
