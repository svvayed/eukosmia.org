#!/usr/bin/env python3
"""
money_stranger.py

One ledger, after steps 1 to 10 of "The Eukosmia Specification" (version 0.1),
written from the text alone by somebody who has seen no other program for it.
It agreed with all of the numbers of that day on its first run. One place has
changed since, together with the text: the curve of new coins (`still`).
Written by Claude, a model made by Anthropic (30 December 2026). No person has
checked it yet.

Python 3, standard library only. Whole numbers without a fixed width, and no
floating point anywhere.

How to use it:

    L = Ledger(Numbers())                    # the real numbers
    L.block(finder=None)                     # the very first block
    L.block(finder=b"a", near=[b"b"], stale=[b"c"], payments=[Payment(...)])

`block` answers with one entry for each payment: None if it counted, and
otherwise the reason why it is void. A void payment changes nothing.
"""


class Void(Exception):
    """Raised for a payment that does not count. The text says why."""


# ---------------------------------------------------------------------------
# Steps 1, 3 and 4: the numbers and the formulas
# ---------------------------------------------------------------------------

class Numbers:
    """Step 1. Without arguments, these are the real numbers."""

    def __init__(self, CAP=2**236, COIN=10**60, BLOCK=2**33, DAY=2**47,
                 PERIOD=2**60, PACE=11, END=2**64,
                 FINDER=20, PRIZE=16, BACK=8):
        self.CAP = CAP
        self.COIN = COIN
        self.BLOCK = BLOCK          # at the start; a vote may change it (rule 7.4)
        self.DAY = DAY
        self.PERIOD = PERIOD
        self.P = PERIOD // DAY
        self.PACE = PACE
        self.END = END
        self.FINDER = FINDER
        self.PRIZE = PRIZE
        self.BACK = BACK

    # Step 3 ------------------------------------------------------------
    def still(self, c):
        """What is still to come when the clock stands at c."""
        # changed on 31 December, as the text was: another curve
        if c >= self.END:
            return 0
        above = self.CAP * (self.END - c) ** self.PACE
        below = self.END ** self.PACE
        return above // below

    def out(self, c):
        return self.CAP - self.still(c)

    def new(self, t):
        """The new coins of day t."""
        return self.out((t + 1) * self.DAY) - self.out(t * self.DAY)

    # Step 4 ------------------------------------------------------------
    @staticmethod
    def age(t, d):
        """Whole days between day d and day t."""
        return max(0, t - d - 1)

    def f(self, a):
        """What is left of 1, in parts of P*P, at the age of a days (also step 13)."""
        P = self.P
        if a >= 2 * P:
            return 0
        return P * P - max(0, a - P) ** 2

    def left(self, v, a):
        """What a coin of the amount v is worth at the age of a days."""
        P = self.P
        if a <= P:
            return v
        if a >= 2 * P:
            return 0
        return v * (P * P - (a - P) ** 2) // (P * P)


# ---------------------------------------------------------------------------
# What a payment says
# ---------------------------------------------------------------------------

class Payment:
    """
    spend   places on the list of the coins that it spends
    make    the coins that it makes, as pairs (lock, amount), in their order
    fee     its base fee                          (comes to belong to nobody)
    lost    whatever else comes to belong to nobody
    tip     for the finder of the block
    donate  what it pays into the prizes
    claim   what it brings out of the prizes
    day     the day that it names (rule 4.4), or None if that is not told
    """

    def __init__(self, spend=(), make=(), fee=0, lost=0, tip=0,
                 donate=0, claim=0, day=None):
        self.spend = list(spend)
        self.make = list(make)
        self.fee = fee
        self.lost = lost
        self.tip = tip
        self.donate = donate
        self.claim = claim
        self.day = day


class Now:
    """What was there before the payments of the block that is being worked on."""

    def __init__(self, first_new_place):
        # Every coin from this place on came onto the list with this very block,
        # by a payment or as pay, and cannot be spent in it (step 7, rule 2.2).
        self.first_new_place = first_new_place
        self.t = None
        self.finder = None
        self.prizes = 0         # what the prizes held before the payments
        self.claimed = 0        # what claims of this block have brought so far


def lock_order(lock):
    """Step 6: locks are ordered as strings of bytes."""
    if isinstance(lock, int):
        return lock.to_bytes(max(1, (lock.bit_length() + 7) // 8), "big")
    if isinstance(lock, str):
        return lock.encode()
    return bytes(lock)


# ---------------------------------------------------------------------------
# The ledger: steps 2 and 5 to 8
# ---------------------------------------------------------------------------

class Ledger:

    FIRST_PLACE = 0     # a guess: the text does not say where the places begin

    def __init__(self, numbers=None):
        self.n = numbers or Numbers()
        self.clock = 0
        self.BLOCK = self.n.BLOCK
        self.STEPS = self.n.DAY // self.BLOCK
        self.next_BLOCK = None          # what a vote has set for the next day
        self.day = None                 # the day that began last
        self.blocks = 0                 # how many blocks there are so far

        self.coins = {}                 # place -> (v, d, lock)
        self.next_place = self.FIRST_PLACE
        self.idle = {}                  # d -> sum of what lies still since day d
        self.prizes = 0
        self.wages = 0
        self.dust = 0
        self.c = 0                      # the book: today's blocks,
        self.m = 0                      # today's near misses and stale blocks,
        self.book = {}                  # lock -> [blocks, near misses, tips]

    # -- small helpers --------------------------------------------------
    def add_idle(self, d, amount):
        now = self.idle.get(d, 0) + amount
        if now:
            self.idle[d] = now
        else:
            self.idle.pop(d, None)

    def line(self, lock):
        return self.book.setdefault(lock, [0, 0, 0])

    def change_block_time(self, ticks):
        """Rule 7.4 and step 2: it changes at the beginning of the next day."""
        self.next_BLOCK = ticks

    # -- step 6 ---------------------------------------------------------
    def shares(self, wages=None, steps=None, c=None, m=None):
        """p, e and q of a day."""
        wages = self.wages if wages is None else wages
        steps = self.STEPS if steps is None else steps
        c = self.c if c is None else c
        m = self.m if m is None else m
        p = wages // steps
        e = p // self.n.FINDER
        q = c * (p - e) // m if m else 0
        return p, e, q

    def day_is_over(self, t):
        p, e, q = self.shares()
        for lock in sorted(self.book, key=lock_order):
            b, m, tips = self.book[lock]
            amount = b * e + m * q + tips
            if amount:
                self.coins[self.next_place] = (amount, t, lock)
                self.next_place += 1
        self.add_idle(t, self.wages)    # the tips are in idle[t] already
        self.wages = 0
        self.c = 0
        self.m = 0
        self.book = {}

    # -- step 5 ---------------------------------------------------------
    def day_begins(self, t):
        n = self.n
        P = n.P
        # 1. Yesterday is over.
        if t > 0:
            self.day_is_over(t - 1)
        if self.next_BLOCK is not None:         # only now: step 6 used the old STEPS
            self.BLOCK = self.next_BLOCK
            self.next_BLOCK = None
        self.STEPS = n.DAY // self.BLOCK
        self.day = t
        # 2. What decays today.
        x = self.dust
        for d, amount in self.idle.items():
            k = n.age(t, d) - P
            if 1 <= k <= P:
                x += amount * (2 * k - 1)
        decayed = x // (P * P)
        self.dust = x % (P * P)
        # 3. Forget what is over.
        for place in [i for i, (v, d, lock) in self.coins.items()
                      if n.age(t, d) >= 2 * P]:
            del self.coins[place]
        for d in [d for d in self.idle if n.age(t, d) >= 2 * P]:
            del self.idle[d]
        # 4. The prizes.
        to_prizes = decayed // n.PRIZE
        self.prizes += to_prizes
        back = self.prizes // (n.BACK * P)
        self.prizes -= back
        # 5. What today pays.
        self.wages = n.new(t) + (decayed - to_prizes) + back

    # -- step 7 ---------------------------------------------------------
    def block(self, finder=None, near=(), stale=(), payments=(), **more):
        """
        One block. `finder`, `near` and `stale` are locks (finder is None for the
        very first block, which has none). Answers with a list that holds None for
        each payment that counts, and the reason for each one that is void.
        """
        near, stale, payments = list(near), list(stale), list(payments)
        now = Now(self.next_place)
        answers = []
        for step in range(len(stale) + 1):
            if self.clock % self.n.DAY == 0:
                self.day_begins(self.clock // self.n.DAY)
            if step == len(stale):              # the block's own step
                now.t = self.clock // self.n.DAY
                now.finder = finder if self.blocks else None
                self.write_book(now.finder, near, stale)
                self.before_payments(now, **more)
                answers = [self.try_payment(pay, now) for pay in payments]
                self.block_is_over(now)
                self.blocks += 1
            self.clock += self.BLOCK
            self.step_done(step, **more)
        return answers

    def step_done(self, step, **more):
        pass

    def write_book(self, finder, near, stale):
        self.c += 1
        if finder is not None:
            self.line(finder)[0] += 1
        for lock in near + stale:
            self.m += 1
            self.line(lock)[1] += 1

    def before_payments(self, now, **more):
        if more:
            raise TypeError("one ledger alone knows nothing of %s" % sorted(more))
        now.prizes = self.prizes

    def block_is_over(self, now):
        pass

    # -- one payment ----------------------------------------------------
    def try_payment(self, pay, now):
        try:
            self.examine(pay, now)
        except Void as why:
            return str(why)
        self.carry_out(pay, now)
        return None

    def brings(self, pay, now):
        """What the payment brings in: old coins, and what a claim brings."""
        n = self.n
        total = 0
        seen = set()
        for place in pay.spend:
            if place in seen:
                raise Void("spends the same coin twice")
            seen.add(place)
            if place not in self.coins:
                raise Void("spends a coin that is not on the list")
            if place >= now.first_new_place:
                raise Void("spends a coin that came onto the list with this block")
            v, d, lock = self.coins[place]
            total += n.left(v, n.age(now.t, d))
        if pay.claim < 0:
            raise Void("claims less than nothing")
        if now.claimed + pay.claim > now.prizes:
            raise Void("claims more than the prizes held before the block's payments")
        return total + pay.claim

    def makes(self, pay, now):
        """What the payment makes of it."""
        total = 0
        for lock, amount in pay.make:
            if not 1 <= amount <= self.n.CAP:
                raise Void("makes a coin whose amount is not from 1 to CAP")
            total += amount
        for amount in (pay.fee, pay.lost, pay.tip, pay.donate):
            if amount < 0:
                raise Void("pays less than nothing")
            total += amount
        return total

    def examine(self, pay, now):
        """Raises Void if the payment does not count. Changes nothing."""
        if pay.day is not None:                 # rule 4.4
            if pay.day >= now.t:
                raise Void("names a day that is not over")
            if self.n.age(now.t, pay.day) > self.n.P:
                raise Void("names a day that is more than one period back")
        if self.brings(pay, now) != self.makes(pay, now):
            raise Void("does not add up")

    def take_out(self, v, d, t):
        """An amount v that lay still since day d is spent on day t. Answers with w."""
        n = self.n
        P = n.P
        a = n.age(t, d)
        w = n.left(v, a)
        self.add_idle(d, -v)
        self.dust += (v - w) * P * P - v * max(0, a - P) ** 2
        return w

    def carry_out(self, pay, now):
        t = now.t
        for place in pay.spend:
            v, d, lock = self.coins.pop(place)
            self.take_out(v, d, t)
        for lock, amount in pay.make:
            self.coins[self.next_place] = (amount, t, lock)
            self.next_place += 1
            self.add_idle(t, amount)
        if pay.tip:
            self.add_idle(t, pay.tip)
            if now.finder is not None:
                self.line(now.finder)[2] += pay.tip
        self.add_idle(t, pay.fee + pay.lost)
        self.prizes += pay.donate - pay.claim
        now.claimed += pay.claim

    # -- step 8 ---------------------------------------------------------
    def also_there(self):
        """What the other steps add to prizes and wages in the sum of step 8."""
        return 0

    def check(self):
        """What always holds. Raises AssertionError if it does not."""
        n = self.n
        P2 = n.P ** 2
        t = self.day
        have = sum(v * n.f(n.age(t, d)) for d, v in self.idle.items())
        have += self.dust + P2 * (self.prizes + self.wages + self.also_there())
        assert have == P2 * n.out((t + 1) * n.DAY), "the sum of step 8 is off"
        by_date = {}
        for v, d, lock in self.coins.values():
            by_date[d] = by_date.get(d, 0) + v
        self.on_lists(by_date)
        for d, v in by_date.items():
            assert v <= self.idle.get(d, 0), "more coins than idle[%d]" % d
        for amount in [self.dust, self.prizes, self.wages] + list(self.idle.values()):
            assert amount >= 0, "something is less than nothing"

    def on_lists(self, by_date):
        pass


# ---------------------------------------------------------------------------
# Step 9, the part of it that stands in the document itself
# ---------------------------------------------------------------------------

def document_checks():
    """The numbers that step 9 prints. Answers with a list of (name, right?)."""
    n = Numbers()
    out = []

    def same(name, mine, theirs):
        out.append((name, mine == theirs))

    same("new(0)", n.new(0), 14320721924985124596209265521659462008161212335531508161738557917212)
    L = Ledger(n)
    L.block()
    same("wages on day 0", L.wages, n.new(0))
    p, e, q = L.shares(c=16384, m=1048576)
    same("p on day 0", p, 874067500304267858655350678812223022959058370088593027449863154)
    same("e on day 0", e, 43703375015213392932767533940611151147952918504429651372493157)
    same("q, 16384 and 1048576", q, 12974439457641476026915361638618935497048522681002552751208906)
    p, e, q = L.shares(c=15000, m=961384)
    same("q, 15000 and 961384", q, 12955761568047540822229980083997838613048045082675029583559274)
    same("out after 8192 days", n.out(8192 * n.DAY),
         58610924054385490913606090799180677084487151974603204573919248681795584)
    same("... as parts of CAP", n.out(8192 * n.DAY) * 2048, 1087 * n.CAP)
    same("new(262143)", n.new(262143), 48695272378972934829895327872672069986727160467821920605133)
    same("nothing is left", n.out(262144 * n.DAY), n.CAP)
    same("no new coins after that", n.new(262144), 0)
    same("left(10^60, 8193)", n.left(10**60, 8193), 999999985098838806152343750000000000000000000000000000000000)
    same("left(10^60, 12288)", n.left(10**60, 12288), 750000000000000000000000000000000000000000000000000000000000)
    same("left(10^60, 16383)", n.left(10**60, 16383), 244125723838806152343750000000000000000000000000000000000)
    same("left(1, 8192)", n.left(1, 8192), 1)
    same("left(1, 8193)", n.left(1, 8193), 0)
    same("left(2, 13984)", n.left(2, 13984), 1)
    same("left(2, 13985)", n.left(2, 13985), 0)

    # The first day of the small story, "by hand". The text gives the sums, and not
    # which block named what, so any order with the same sums has to do.
    s = Numbers(CAP=1000000, COIN=1, BLOCK=1, DAY=4, PERIOD=12, PACE=3, END=48)
    L = Ledger(s)
    L.block()
    same("small: wages", L.wages, 279762)
    L.block(finder=9, near=[9, 9, 2])
    L.block(finder=13, near=[9, 9], stale=[2])
    same("small: p, e, q", L.shares(), (69940, 3497, 33221))
    L.block(finder=9)
    pay = {lock: v for v, d, lock in L.coins.values()}
    same("small: pay of the first day", pay, {9: 136381, 2: 66442, 13: 3497})
    same("small: what belongs to nobody", L.idle[0] - sum(pay.values()), 73442)
    return out


if __name__ == "__main__":
    bad = 0
    for name, right in document_checks():
        print("%-34s %s" % (name, "agrees" if right else "DIFFERS"))
        bad += not right
    print("all agree" if not bad else "%d differ" % bad)
