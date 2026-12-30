#!/usr/bin/env python3
"""
worlds_stranger.py

Boxes and other worlds, after steps 11 to 22 of "The Eukosmia Specification"
(version 0.1), on top of money_stranger.py. Written from the text alone, by
somebody who has seen no other program for it. It agreed with all of the story of
that day on its first run. Three places have changed since, together with the
text: `examine`, `count_work`, and, when stale blocks came to count in rule 5.6,
`day_begins` with `step_done`.
Written by Claude, a model made by Anthropic (30 December 2026). No person has
checked it yet.

Python 3, standard library only. Whole numbers without a fixed width, and no
floating point anywhere.

    L = WorldLedger(WorldNumbers())
    L.block(finder=b"a", work=5, payments=[WorldPayment(...)])
"""

from money_stranger import Ledger, Numbers, Payment, Void


# ---------------------------------------------------------------------------
# Step 11: the new numbers
# ---------------------------------------------------------------------------

class WorldNumbers(Numbers):

    def __init__(self, START=3200, SHARE=16, WEEK=8, LONG=64, **rest):
        super().__init__(**rest)
        self.START = START
        self.SHARE = SHARE
        self.WEEK = WEEK
        self.LONG = LONG


# ---------------------------------------------------------------------------
# Step 12: what the ledger remembers about other ledgers
# ---------------------------------------------------------------------------

class Box:

    def __init__(self, check, named, date):
        self.check = check
        self.date = date
        self.named = named
        self.coins = 0
        self.into = 0
        self.given = {}         # receiver (0 or a box) -> the sum booked here
        self.height = -1
        self.work = None
        self.work_day = None
        self.booked = 0
        self.least = 0
        self.room = []          # `most` of each of the last LONG days, oldest first


class Lot:
    """One list of gifts that has come home."""

    def __init__(self, box, start, end, y, d, fingerprint):
        self.box = box
        self.start = start      # "from"
        self.end = end          # "to"
        self.y = y
        self.d = d
        self.fingerprint = fingerprint
        self.spent = {}         # s -> v, one for each gift that has been spent


class Message:
    """
    box     n, the box that it speaks for
    h       a block over there
    day     the newest day of ours that was known there
    lines   the sums for our own ledger, one (sum, fingerprint) for each new list,
            or None/empty if it names none
    others  {another box: the sum for it}
    knows   {another box: the newest block of it on which the message builds}
    work    all the work that its blocks have ever held, or None
    proven  whether its proof is right (these steps leave that to others)
    """

    def __init__(self, box, h, day, lines=None, others=None, knows=None,
                 work=None, proven=True):
        self.box = box
        self.h = h
        self.day = day
        self.lines = [tuple(line) for line in (lines or [])]
        self.others = dict(others or {})
        self.knows = dict(knows or {})
        self.work = work
        self.proven = proven

    def names_sums(self):
        return bool(self.lines) or bool(self.others)

    def sums(self):
        """{receiver: sum}. For our own ledger, the last line counts."""
        out = dict(self.others)
        if self.lines:
            out[0] = self.lines[-1][0]
        return out


class Fetch:
    """
    A gift on a list that has come home, which a payment spends (step 17).
    It stands on the list of the lot with that number, and goes from s to s + v
    in the giver's count. If its lock is another box, `into` names that box, and
    all that the gift brings goes there.
    """

    def __init__(self, lot, s, v, into=None):
        self.lot = lot
        self.s = s
        self.v = v
        self.into = into


class WorldPayment(Payment):
    """
    What a Payment says, and besides:

    gifts     what it puts into boxes that are there already: pairs (box, amount)
    opens     the boxes that it opens: pairs (check, [amounts of its gifts into it])
    messages  the messages from other worlds that it brings
    fetches   the gifts on lists that have come home that it spends
    """

    def __init__(self, gifts=(), opens=(), messages=(), fetches=(), **rest):
        super().__init__(**rest)
        self.gifts = list(gifts)
        self.opens = list(opens)
        self.messages = list(messages)
        self.fetches = list(fetches)


# ---------------------------------------------------------------------------
# The ledger with boxes
# ---------------------------------------------------------------------------

class WorldLedger(Ledger):

    FIRST_LOT = 0       # lots have no numbers in the text; these are only mine

    def __init__(self, numbers=None):
        super().__init__(numbers or WorldNumbers())
        self.boxes = {}                 # number -> Box
        self.next_box = 1
        self.lots = {}                  # my own number -> Lot
        self.next_lot = self.FIRST_LOT
        self.pay = {}                   # day -> `pay` at its end
        self.done = {}                  # day -> `done` at its end
        self.expired = 0
        self.work_today = 0             # the work in today's blocks so far
        self.gone_today = 0             # today's new coins that went to other worlds

    # -- step 13 --------------------------------------------------------
    def renew(self, box, t):
        box.date = min(t, box.named + self.n.P)

    def run_out(self, box, a, b):
        """The age of a box goes up from a to b."""
        n = self.n
        if b <= a:
            return
        fa = n.f(a)
        rest = box.coins * n.f(b) // fa if fa else 0
        self.expired += box.coins - rest
        box.coins = rest

    # -- step 14 --------------------------------------------------------
    def day_begins(self, t):
        c, steps = self.c, self.STEPS   # yesterday's, before step 6 empties the book
        super().day_begins(t)
        n = self.n
        P = n.P
        # 1. Yesterday's sums.
        if t > 0:
            self.done[t - 1] = self.done.get(t - 2, 0) + self.work_today
            self.pay[t - 1] = self.pay.get(t - 2, 0) + (n.new(t - 1) - self.gone_today) * c // steps
        self.work_today = 0
        self.gone_today = 0
        # 2. What runs out.
        for number in sorted(self.boxes):
            box = self.boxes[number]
            before, after = n.age(t - 1, box.date), n.age(t, box.date)
            self.run_out(box, before, after)
            if after >= 2 * P:
                del self.boxes[number]
        for number in [i for i, lot in self.lots.items() if n.age(t, lot.d) >= 2 * P]:
            del self.lots[number]
        # 3. New coins for the miners there.
        for number in sorted(self.boxes):
            box = self.boxes[number]
            most = n.new(t) * box.least // n.out(t * n.DAY) if t > 0 else 0
            x = min(box.booked, most)
            box.room.append(most)
            box.room = box.room[-n.LONG:]
            box.booked = min(box.booked - x, sum(box.room))
            box.coins += x
            box.into += x
            box.least = box.coins
            self.gone_today += x
        # 4. All of it comes out of today's wages.
        self.wages -= self.gone_today

    # -- the block ------------------------------------------------------
    def step_done(self, step, work=0, **more):
        self.work_today += work[step] if isinstance(work, (list, tuple)) else work

    def before_payments(self, now, work=0, **more):
        super().before_payments(now, **more)
        now.box_coins = {number: box.coins for number, box in self.boxes.items()}
        now.heights = {number: box.height for number, box in self.boxes.items()}
        now.first_new_lot = self.next_lot
        now.heard = set()               # the worlds from which a message has come

    def block_is_over(self, now):
        super().block_is_over(now)
        for box in self.boxes.values():
            box.least = min(box.least, box.coins)

    # -- what a payment brings in and makes -----------------------------
    def fetched(self, fetch, now):
        """(z, w) of a gift that has come home. Raises Void if it cannot be spent."""
        n = self.n
        lot = self.lots.get(fetch.lot)
        if lot is None:
            raise Void("fetches a gift from a list that is not there")
        if fetch.lot >= now.first_new_lot:
            raise Void("fetches a gift from a list that came with this block")
        if fetch.v < 1 or not (lot.start <= fetch.s and fetch.s + fetch.v <= lot.end):
            raise Void("fetches a gift that does not lie within its lot")
        if fetch.s in lot.spent:
            raise Void("fetches a gift that has been spent")
        z = fetch.v * lot.y // (lot.end - lot.start)
        return z, n.left(z, n.age(now.t, lot.d))

    def brings(self, pay, now):
        total = super().brings(pay, now)
        seen = set()
        for fetch in pay.fetches:
            if (fetch.lot, fetch.s) in seen:
                raise Void("fetches the same gift twice")
            seen.add((fetch.lot, fetch.s))
            z, w = self.fetched(fetch, now)
            if fetch.into is None:
                total += w
            elif fetch.into not in now.box_coins:
                raise Void("fetches a gift for a box that is not on the list")
            # otherwise all of it goes into that box, and nothing is left to pay with
        return total

    def makes(self, pay, now):
        total = super().makes(pay, now)
        CAP = self.n.CAP
        for number, amount in pay.gifts:
            if number not in now.box_coins:
                raise Void("puts coins into a box that was not on the list")
            if not 1 <= amount <= CAP:
                raise Void("puts an amount into a box that is not from 1 to CAP")
            total += amount
        for check, amounts in pay.opens:
            if not amounts:
                raise Void("opens a box without a gift")
            if pay.day is None:
                raise Void("opens a box and names no day")
            for amount in amounts:
                if not 1 <= amount <= CAP:
                    raise Void("puts an amount into a box that is not from 1 to CAP")
                total += amount
        return total

    def examine(self, pay, now):
        super().examine(pay, now)
        here = set()
        for msg in pay.messages:
            if not msg.proven:
                raise Void("brings a message whose proof is not right")
            if msg.box not in now.box_coins:
                raise Void("brings a message for a box that was not on the list")
            if msg.day > now.t:
                raise Void("brings a message that names a day later than today")
            if msg.box in msg.others:       # added on 30 December, as it was to the text
                raise Void("brings a message that names its own box as a receiver")
            for (one, _), (two, _) in zip(msg.lines, msg.lines[1:]):
                if two <= one:
                    raise Void("brings a message whose lines do not grow")
            if msg.box in now.heard or msg.box in here:
                raise Void("brings a second message from the same world in this block")
            here.add(msg.box)

    # -- what a payment does --------------------------------------------
    def carry_out(self, pay, now):
        super().carry_out(pay, now)
        t = now.t
        for number, amount in pay.gifts:
            self.into_box(self.boxes[number], amount, t)
        for check, amounts in pay.opens:
            box = Box(check, pay.day, min(t, pay.day + self.n.P))
            self.boxes[self.next_box] = box
            self.next_box += 1
            for amount in amounts:
                self.into_box(box, amount, t)
        for fetch in pay.fetches:
            z, w = self.fetched(fetch, now)
            lot = self.lots[fetch.lot]
            self.take_out(z, lot.d, t)
            lot.spent[fetch.s] = fetch.v
            if fetch.into is not None and w > 0:
                self.into_box(self.boxes[fetch.into], w, t)
        self.take_in(pay.messages, now)

    def into_box(self, box, amount, t):
        """Step 15: a gift from our own ledger."""
        box.coins += amount
        box.into += amount
        self.renew(box, t)

    # -- step 16 --------------------------------------------------------
    def take_in(self, messages, now):
        t = now.t
        # Each message is a sign of life, and its work counts.
        for msg in messages:
            now.heard.add(msg.box)
            box = self.boxes[msg.box]
            box.named = max(box.named, msg.day)
            self.renew(box, t)
            if msg.work is not None:
                self.count_work(box, msg.work, msg.day, t)
        # Then the sums, for those that name any.
        msgs = {msg.box: msg for msg in messages if msg.names_sums()}
        if not msgs:
            return
        # 1. What is new.
        x = {}
        for k, msg in msgs.items():
            given = self.boxes[k].given
            x[k] = {}
            for m, g in msg.sums().items():
                more = g - given.get(m, 0)
                if more > 0:
                    x[k][m] = more
        X = {k: sum(x[k].values()) for k in msgs}
        # 2. What can be paid.
        Y = self.what_can_be_paid(x, X, now)
        # 3. Do they have to wait?
        for k, msg in msgs.items():
            if Y[k] < X[k] and self.something_is_missing(msg, msgs, now):
                return
        # 4. What moves.
        for k, msg in msgs.items():
            box = self.boxes[k]
            for m, new in x[k].items():
                g0 = box.given.get(m, 0)
                if m == 0:
                    start = g0
                    for end, fingerprint in msg.lines:
                        if end <= start:
                            continue            # not new
                        y = (end - start) * Y[k] // X[k]
                        self.lots[self.next_lot] = Lot(k, start, end, y, t, fingerprint)
                        self.next_lot += 1
                        self.add_idle(t, y)
                        box.coins -= y
                        start = end
                else:
                    y = new * Y[k] // X[k]
                    box.coins -= y
                    if m in now.box_coins:      # on the list before this block
                        self.boxes[m].coins += y
                        self.renew(self.boxes[m], t)
                    else:
                        self.expired += y
                box.given[m] = g0 + new
        # 5. Up to which block all of that has been done.
        for k, msg in msgs.items():
            self.boxes[k].height = max(self.boxes[k].height, msg.h)

    @staticmethod
    def something_is_missing(msg, msgs, now):
        for k, block in msg.knows.items():
            if k not in now.heights:            # its box is not on the list
                continue
            if block <= now.heights[k]:         # booked already
                continue
            if k in msgs and block <= msgs[k].h:        # comes in with this payment
                continue
            return True
        return False

    @staticmethod
    def what_can_be_paid(x, X, now):
        """Y(n) for each world n in the payment whose message names sums."""
        short = set()                           # those who fall short

        def S(n, Y):
            total = now.box_coins[n]
            for k in x:
                if k == n:
                    continue
                part = x[k].get(n, 0)
                if part and k in short:
                    part = part * Y[k] // X[k]
                total += part
            return total

        while True:
            Y = {n: 0 for n in short}
            for _ in range(len(x)):
                Y = {n: min(X[n], S(n, Y)) for n in short}
            more = {n for n in x if n not in short and S(n, Y) < X[n]}
            if not more:
                break
            short |= more
        for n in x:
            if n not in short:
                Y[n] = X[n]
        return Y

    # -- step 18 --------------------------------------------------------
    def growth(self, last, days):
        """The growth of `pay` and of `done` over the days that end with `last`."""
        return (self.pay.get(last, 0) - self.pay.get(last - days, 0),
                self.done.get(last, 0) - self.done.get(last - days, 0))

    def count_work(self, box, w, day, t):
        n = self.n
        if day < n.START:               # changed on 30 December, as the text was: before, it went by today
            return
        if box.work is None:
            box.work, box.work_day = w, day
            return
        if w <= box.work:
            return
        N, D = self.growth(t - 1, n.WEEK)
        # Only whole runs of LONG days, so none that would begin before day 0.
        for last in range(max(box.work_day, n.LONG - 1), t):
            N2, D2 = self.growth(last, n.LONG)
            if N2 * D < N * D2:
                N, D = N2, D2
        if D > 0:
            box.booked += (w - box.work) * N * (n.SHARE - 1) // (D * n.SHARE)
        box.work_day = max(box.work_day, day)
        box.work = w

    # -- step 19 --------------------------------------------------------
    def also_there(self):
        return self.expired + sum(box.coins for box in self.boxes.values())

    def on_lists(self, by_date):
        """What lies in lots and has not been fetched lies in idle[d] as well."""
        for lot in self.lots.values():
            gone = sum(v * lot.y // (lot.end - lot.start) for v in lot.spent.values())
            by_date[lot.d] = by_date.get(lot.d, 0) + lot.y - gone

    def check(self):
        super().check()
        for number, box in self.boxes.items():
            for amount in (box.coins, box.booked, box.least, self.expired):
                assert amount >= 0, "box %d holds less than nothing" % number
            assert box.least <= box.coins, "least is more than what lies there"
            assert box.date <= box.named + self.n.P


# ---------------------------------------------------------------------------
# Step 21, the part of it that stands in the document itself
# ---------------------------------------------------------------------------

def document_checks():
    n = WorldNumbers()
    L = WorldLedger(n)
    box = Box(None, 0, 0)
    box.coins = 10**60
    out = []
    L.run_out(box, 8192, 8193)
    out.append(("a box from day 8192 to 8193",
                box.coins == 999999985098838806152343750000000000000000000000000000000000))
    L.run_out(box, 8193, 8194)
    out.append(("... and one day later",
                box.coins == 999999940395355224609375000000000000000000000000000000000000))
    return out


if __name__ == "__main__":
    bad = 0
    for name, right in document_checks():
        print("%-34s %s" % (name, "agrees" if right else "DIFFERS"))
        bad += not right
    print("all agree" if not bad else "%d differ" % bad)
