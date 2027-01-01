#!/usr/bin/env python3
"""
compare_worlds.py: my program for boxes and other worlds (worlds_stranger.py)
against numbers_worlds.json, every field of the state after every block, and which
payments do not count. Written after the program and the notes, when I had looked
at the file's layout. (Changed later that day for the new story, which has claims to
prizes, and no finder for the very first block.)
Written by Claude, a model made by Anthropic (30 December 2026). No person has
checked it yet.

    python3 compare_worlds.py                  as the file describes its story
    python3 compare_worlds.py --reasons        also prints my reason beside the file's
"""

import json
import sys

from worlds_stranger import (Fetch, Message, WorldLedger, WorldNumbers,
                             WorldPayment)


class Watched(WorldLedger):
    """My ledger, with a note of whether the sums of a payment had to wait."""

    def __init__(self, numbers):
        super().__init__(numbers)
        self.waited = False

    def something_is_missing(self, msg, msgs, now):
        missing = WorldLedger.something_is_missing(msg, msgs, now)
        self.waited = self.waited or missing
        return missing

    def try_payment(self, pay, now):
        self.waited = False
        answer = super().try_payment(pay, now)
        pay.waited = self.waited
        return answer


class FileFetch(Fetch):
    """The file names a gift by its box and its place in the count, not by a lot."""

    def __init__(self, ledger, box, s, v):
        self.ledger, self.box, self.s, self.v, self.into = ledger, box, s, v, None

    @property
    def lot(self):
        for number, lot in self.ledger.lots.items():
            if lot.box == self.box and lot.start <= self.s and self.s + self.v <= lot.end:
                return number
        return None


def payment_of(L, entry):
    """What the file says of a payment, in the words of my program."""
    if "messages" in entry:
        messages = []
        for m in entry["messages"]:
            given = {r: g for r, g in m["given"]}
            lines = [(g, None) for g in m["lists"]]
            assert given.get(0) == (m["lists"][-1] if lines else None), "the last line is the sum"
            messages.append(Message(m["box"], m["height"], m["day"], lines=lines,
                                    others={r: g for r, g in given.items() if r != 0},
                                    knows={k: h for k, h in m["knows"]}, work=m["work"]))
        return WorldPayment(messages=messages)
    p = entry["payment"]
    named = {box: day for box, day in p["opens"]}
    return WorldPayment(
        spend=[p["spends"]] if "spends" in p else [],
        fetches=[FileFetch(L, *p["spends_gift"])] if "spends_gift" in p else [],
        make=[(lock, amount) for amount, lock in p["makes"]],
        gifts=[(box, amount) for box, amount in p["gives"] if box not in named],
        opens=[(None, [a for b, a in p["gives"] if b == box]) for box in named],
        day=p["opens"][0][1] if p["opens"] else None,
        claim=p.get("claims", 0), donate=p.get("into_prizes", 0))


def state(L):
    """My state, laid out as the file has it."""
    boxes = {}
    for k, b in L.boxes.items():
        boxes[str(k)] = {
            "date": b.date, "named": b.named, "coins": b.coins, "into": b.into,
            "given": {str(m): g for m, g in sorted(b.given.items())},
            "height": b.height, "work": b.work, "work_day": b.work_day,
            "booked": b.booked, "least": b.least, "room": list(b.room)}
    return {
        "clock": L.clock,
        "coins": {str(k): list(v) for k, v in L.coins.items()},
        "idle": {str(k): v for k, v in sorted(L.idle.items())},
        "dust": L.dust, "prizes": L.prizes, "wages": L.wages, "expired": L.expired,
        "boxes": boxes,
        "lots": sorted([l.box, l.start, l.end, l.y, l.d, sorted(l.spent)] for l in L.lots.values()),
        "pay": L.pay.get(L.day - 1, 0), "done": L.done.get(L.day - 1, 0),
        "places": L.next_place, "opened": L.next_box - 1,
        "work_today": L.work_today, "gone_today": L.gone_today,
        "book": {"blocks": L.c, "misses": L.m, "locks": {str(k): list(v) for k, v in sorted(L.book.items())}},
    }


def compare(path="numbers_worlds.json", reasons=False, quiet=False, ledger=Watched):
    """Answers with (blocks that agree, blocks, first block that differs, differences)."""
    d = json.load(open(path))
    r = d["rules"]
    n = WorldNumbers(CAP=r["CAP"], BLOCK=r["BLOCK"], DAY=r["DAY"], PERIOD=r["P"] * r["DAY"],
                     PACE=r["PACE"], END=r["END"], FINDER=r["FINDER"], PRIZE=r["PRIZE"],
                     BACK=r["BACK"], START=r["START"], SHARE=r["SHARE"], WEEK=r["WEEK"],
                     LONG=r["LONG"])
    L = ledger(n)
    good, first, differences, payments, void = 0, None, [], 0, 0
    for b in d["story"]:
        wrong = []
        pays = [payment_of(L, entry) for entry in b["does"]]
        next_box = L.next_box
        answers = L.block(finder="f", near=["b"] if b["stale"] else ["a", "b"],
                          stale=["a"] * b["stale"], payments=pays, work=b["work"])
        for i, (entry, pay, answer) in enumerate(zip(b["does"], pays, answers)):
            payments += 1
            void += "void" in entry
            if (answer is not None) != ("void" in entry):
                wrong.append(("payment %d counts" % i, answer or "yes", entry.get("void", "yes")))
            elif reasons and answer:
                print("block %2d   mine: %-62s file: %s" % (b["block"], answer, entry["void"]))
            if answer is None and "sums_count" in entry and entry["sums_count"] == pay.waited:
                wrong.append(("payment %d, sums count" % i, not pay.waited, entry["sums_count"]))
            if answer is None and "payment" in entry:
                for box, day in entry["payment"]["opens"]:
                    if box != next_box:
                        wrong.append(("payment %d opens box" % i, next_box, box))
                    next_box += 1
        mine, theirs = state(L), b["then"]
        for field in sorted(set(mine) | set(theirs)):
            if mine.get(field) != theirs.get(field):
                wrong.append((field, mine.get(field), theirs.get(field)))
        try:
            L.check()
        except AssertionError as why:
            wrong.append(("my own check", str(why), ""))
        if wrong:
            first = b["block"] if first is None else first
            differences.append((b["block"], wrong))
        else:
            good += 1
    if not quiet:
        for block, wrong in differences[:3]:
            for field, mine, theirs in wrong:
                print("block %d DIFFERS in %s\n   mine   %s\n   theirs %s" % (block, field, mine, theirs))
        print("worlds story: %d of %d blocks agree, %d payments, %d of them void in the file%s"
              % (good, len(d["story"]), payments, void,
                 "" if first is None else ", first difference in block %d" % first))
    return good, len(d["story"]), first, differences


if __name__ == "__main__":
    result = compare(reasons="--reasons" in sys.argv)
    sys.exit(0 if result[0] == result[1] else 1)
