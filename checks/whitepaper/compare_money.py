#!/usr/bin/env python3
"""
compare_money.py: my program for one ledger (money_stranger.py) against
numbers.json, every number and every field of the state after every block.
Written after the program and the notes, when I had looked at the file's layout.
Written by Claude, a model made by Anthropic (30 December 2026). No person has
checked it yet.
"""

import json
import sys

from money_stranger import Ledger, Numbers, Payment


def state(L):
    """My state, laid out as the file has it."""
    return {
        "clock": L.clock,
        "places": L.next_place,
        "wages": L.wages,
        "prizes": L.prizes,
        "dust": L.dust,
        "blocks": L.c,
        "misses": L.m,
        "book": {str(k): list(v) for k, v in L.book.items()},
        "idle": {str(k): v for k, v in L.idle.items() if v},
        "coins": {str(k): list(v) for k, v in L.coins.items()},
    }


def numbers_of(rules):
    r = {k: int(v) for k, v in rules.items()}
    return Numbers(CAP=r["CAP"], BLOCK=r["BLOCK"], DAY=r["DAY"], PERIOD=r["P"] * r["DAY"],
                   PACE=r["PACE"], END=r["END"], FINDER=r["FINDER"], PRIZE=r["PRIZE"],
                   BACK=r["BACK"])


def main(path="numbers.json"):
    d = json.load(open(path))
    tried = wrong = 0

    def same(name, mine, theirs):
        nonlocal tried, wrong
        tried += 1
        if mine != theirs:
            wrong += 1
            print("DIFFERS: %s\n   mine   %r\n   theirs %r" % (name, mine, theirs))

    real = Numbers()
    given = numbers_of(d["rules"])
    for name in ("CAP", "BLOCK", "DAY", "PERIOD", "P", "PACE", "END", "FINDER", "PRIZE", "BACK"):
        same("rules " + name, getattr(real, name), getattr(given, name))
    same("rules STEPS", real.DAY // real.BLOCK, d["rules"]["STEPS"])
    for t, v in d["out"].items():
        same("out(%s)" % t, real.out(int(t) * real.DAY), int(v))
    for t, v in d["new"].items():
        same("new(%s)" % t, real.new(int(t)), int(v))
    for a, v in d["left"].items():
        same("left(10^60, %s)" % a, real.left(10**60, int(a)), int(v))
    for va, v in d["left_small"].items():
        amount, a = (int(i) for i in va.split(","))
        same("left(%s)" % va, real.left(amount, a), int(v))
    cases = {"new(0), 16384 blocks, 1048576 near misses": (16384, 1048576),
             "new(0), 15000 blocks, 961384 near misses and stale blocks": (15000, 961384),
             "new(0), 16384 blocks, no near miss": (16384, 0)}
    same("shares: the cases", sorted(cases), sorted(d["shares"]))
    for name, (c, m) in cases.items():
        p, e, q = Ledger(real).shares(wages=real.new(0), c=c, m=m)
        same(name + ": finder", e, int(d["shares"][name]["finder"]))
        same(name + ": near miss", q, int(d["shares"][name]["near_miss"]))
    print("numbers: %d of %d agree" % (tried - wrong, tried))

    small = numbers_of(d["small_rules"])
    L = Ledger(small)
    same("small STEPS", L.STEPS, d["small_rules"]["STEPS"])
    good = payments = 0
    for b in d["small_story"]:
        before = wrong
        named, stale = b["named"], b["stale"]
        # `named` holds the finders of all near misses and stale blocks together,
        # and `stale` only says how many of them are stale blocks.
        near, gone = named[:len(named) - stale], named[len(named) - stale:]
        pays = [Payment(spend=c["spends"], make=[(m["lock"], m["amount"]) for m in c["makes"]],
                        tip=c["tip"], lost=c["to_nobody"]) for c in b["contents"]]
        worth, places = [], []
        t = (L.clock + stale * L.BLOCK) // small.DAY
        for c in b["contents"]:
            payments += 1
        first = None
        # what each coin brings, worked out before the payments, on the block's day
        look = {p: L.coins.get(p) for c in b["contents"] for p in c["spends"]}
        answers = L.block(finder=b["finder"], near=near, stale=gone, payments=pays)
        same("block %d: the day" % b["block"], L.day, b["day"])
        for c, a in zip(b["contents"], answers):
            same("block %d: does the payment count" % b["block"], a, None)
            same("block %d: worth" % b["block"],
                 [small.left(look[p][0], small.age(t, look[p][1])) for p in c["spends"]],
                 c["worth"])
            for m, place in zip(c["makes"], c["places"]):
                same("block %d: place %d" % (b["block"], place), L.coins.get(place),
                     (m["amount"], t, m["lock"]))
        mine = state(L)
        same("block %d: the fields" % b["block"], sorted(mine), sorted(b["after"]))
        for field in b["after"]:
            same("block %d: %s" % (b["block"], field), mine[field], b["after"][field])
        L.check()
        good += wrong == before
    print("small story: %d of %d blocks agree, %d payments" % (good, len(d["small_story"]), payments))
    print("all in all: %d of %d comparisons agree" % (tried - wrong, tried))
    return wrong


if __name__ == "__main__":
    sys.exit(1 if main(*sys.argv[1:]) else 0)
