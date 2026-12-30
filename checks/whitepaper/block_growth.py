"""Why does it take three quarters of the miners to let blocks grow, and not simply more than half (rule 7.5 of the Eukosmia Specification)?
A game: there are 20 groups of miners, and each has a largest block with which it can still keep up. Once blocks get larger than that, the group has to leave, and its work is missing from then on. The groups vote on every step up. Whoever is still there at the end gains, because he then has a larger part of all the mining, and whoever has to leave loses everything.
Part 1. Everybody looks ahead: he votes for a step only if he will still be there when it's all over. Where does that end?
Part 2. Nobody looks ahead: he votes for every step that he survives himself.
Part 3. The proof for part 1 in a few lines, and a test of it: with a threshold of u, at least the part u of the mining is still there at the end.
usage: python3 block_growth.py        (some 5 seconds. Python 3.8 or later, nothing to install)
Assumes: invented groups, of which the smaller ones have the slower lines (part 1 and 2) or any lines at all (part 3), and that everybody knows everybody's line. Leaves out: that lines get faster, that whoever leaves may join another group, and lies.
The game is known: it was published for Bitcoin in 2017 (Zhang and Preneel). This program was written from a description of it. Written by Claude, a model made by Anthropic (30 December 2026). No person has checked it yet."""
import random
from fractions import Fraction as F

def looks_ahead(power, u):
    """`power`: the mining of each group, the one with the slowest line first. Returns the first group that is still there at the end."""
    n = len(power); rest = [0] * (n + 1)
    for i in range(n - 1, -1, -1): rest[i] = rest[i + 1] + power[i]
    ends = n - 1                                                 # with only the last group left, there's nobody to push out: that lasts
    for i in range(n - 2, -1, -1):
        if rest[ends] < u * rest[i]: ends = i                    # the groups that would survive are too few to vote it through, so this lasts as well. Otherwise it goes on to the state `ends`
    return ends
def lives_for_today(power, u):
    i = 0
    while i < len(power) - 1 and sum(power[i + 1:]) >= u * sum(power[i:]): i += 1
    return i

if __name__ == "__main__":
    print("If this part of the mining is enough for a step up | everybody looks ahead: mining still there (the worst case), groups of 20 | nobody does: groups of 20")
    for u in (F(1, 2), F(3, 4), F(7, 8)):
        r = random.Random(1); there = []; groups = []; today = []
        for _ in range(4000):
            p = sorted(r.paretovariate(1.2) for _ in range(20)); a = looks_ahead(p, u); there.append(sum(p[a:]) / sum(p)); groups.append(20 - a); today.append(20 - lives_for_today(p, u))
        m = lambda x: sum(x) / len(x); print("  %-3s | %.0f%% (%.0f%%), %.1f groups | %.1f groups" % (u, 100 * m(there), 100 * min(there), m(groups), m(today)))
    r = random.Random(2); tried = 0
    for _ in range(20000):                                       # part 3: groups of any size in any order, and any threshold
        n = r.randint(1, 12); p = [r.randint(1, 30) for _ in range(n)]; u = F(r.randint(1, 100), 100); a = looks_ahead(p, u); assert sum(p[a:]) >= u * sum(p), (p, u); tried += 1
    print("Part 3. In %d made-up cases, never less than the threshold was still there. Why: from the first state, the vote leads either nowhere, and then all are still there, or straight to a state that lasts. Whoever votes for that is whoever will be left in it, and they have to be at least that part of the mining, or it wouldn't pass." % tried)
