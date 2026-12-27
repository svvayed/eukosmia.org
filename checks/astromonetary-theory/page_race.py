#!/usr/bin/env python3
"""One ledger for two stars: how long until a page is safe? ("About ten crossings", section 6 and Appendix A.)

Astromonetary Theory: Money Constrained by Physical Law. Needs nothing but Python 3.
Run it with:   python3 page_race.py        (about a quarter of a minute)

Two stars are one crossing of light apart. Each has half of the computing power, nobody cheats, and everybody builds on the
longest version of the ledger that has reached them. Now and then both write a page of the same number before they have
heard of each other's. Then there are two versions until one side pulls ahead by more than light can hide.
"""
import math, random
from collections import deque

def rate(pages_per_crossing):
    """The chance that two versions are still both alive after w crossings falls like exp(-rate * w)."""
    L = pages_per_crossing / 2                              # pages that one star writes per crossing
    lo, hi = 1e-9, math.pi / 2 - 1e-9
    for _ in range(200):                                    # solve z / cos z = L
        z = (lo + hi) / 2
        lo, hi = (z, hi) if z / math.cos(z) < L else (lo, z)
    return 2 * (L - z * math.tan(z))

def write(pages, every, seed):
    """Let a computer write that many pages, one every `every` crossings on average. How late is a page undone?"""
    rnd = random.Random(seed)
    before, number, home, born, undone = [-1], [0], [-1], [0.0], [None]
    newest = [0, 0]                                         # the page that each star builds on
    post = [deque(), deque()]                               # pages on their way to each star
    now = rnd.expovariate(1 / every)
    def arrives(star, page, when):
        old = newest[star]
        if number[page] <= number[old]: return
        a, b = old, page
        while a != b:                                       # walk back to the last page that both versions share
            if number[a] >= number[b]:
                if home[a] == star and undone[a] is None: undone[a] = when - born[a]
                a = before[a]
            else: b = before[b]
        newest[star] = page
    for _ in range(pages):
        while True:                                         # first deliver whatever lands before the next page is written
            waiting = [(post[s][0][0], s) for s in (0, 1) if post[s]]
            if not waiting or min(waiting)[0] > now: break
            when, s = min(waiting); arrives(s, post[s].popleft()[1], when)
        s = rnd.random() < 0.5
        before.append(newest[s]); number.append(number[newest[s]] + 1); home.append(s); born.append(now); undone.append(None)
        page = len(before) - 1; newest[s] = page; post[1 - s].append((now + 1.0, page))
        now += rnd.expovariate(1 / every)
    last = max(newest, key=lambda p: number[p]); kept = bytearray(len(before))
    while last != -1: kept[last] = 1; last = before[last]
    cut = len(before) - 200                                 # the last few may still be undone, so leave them out
    return cut, [undone[p] or 0 for p in range(1, cut) if not kept[p]]

print("How fast the chance falls that two versions are still both alive, for each crossing:")
print(f"  one page for every crossing    {rate(1):.3f}   (paper 0.565)")
print(f"  two pages for every crossing   {rate(2):.3f}   (paper 0.653)")
for every, paper in ((1.0, "more than 11"), (0.5, "more than 10")):
    total, late = 0, []
    for seed in range(4):
        n, l = write(700_000, every, seed); total += n; late += l
    per = [(w, round(1000 * sum(x > w for x in late) / total, 2)) for w in range(8, 14)]
    print(f"\n{total:,} pages, one every {every:g} crossings. Undone more than w crossings after they were written, per thousand:")
    print("  " + ", ".join(f"{w}: {p}" for w, p in per) + f"\n  fewer than one in a thousand at {next(w for w, p in per if p < 1)}   (paper: {paper})")
print(f"\nFor one payment in a million: about {math.log(1e6 * 0.7) / rate(1):.0f} crossings with one page each, {math.log(1e6 * 0.7) / rate(2):.0f} with two   (paper: about twenty)")
