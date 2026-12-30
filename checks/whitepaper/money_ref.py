"""The money, step by step. The reference program to Part 3 of the Eukosmia Specification.
It follows the text line by line. Where the two disagree, the text is right. No cryptography, no network: only the sums.
Python 3.8 or later, nothing to install."""

class Rules:
    """The numbers of step 1. For tests they can be made small."""
    def __init__(s, cap=2**236, tick_block=2**33, day=2**47, period=2**60, half=2**60, end=2**65, prize=16, back=8, finder=20):
        assert day % tick_block == 0 and period % day == 0
        s.CAP, s.BLOCK, s.DAY, s.HALF, s.END, s.PRIZE, s.BACK, s.FINDER = cap, tick_block, day, half, end, prize, back, finder
        s.P = period // day                                      # days that a coin stays whole
        s.STEPS = day // tick_block                              # steps in a day

    def still(s, clock):                                         # step 3: what is still to come
        c = min(clock, s.END)
        return s.CAP * s.HALF * (s.END - c)**2 // ((c + s.HALF) * s.END**2)

    def out(s, clock):
        return s.CAP - s.still(clock)

    def new(s, t):
        return s.still(t * s.DAY) - s.still((t + 1) * s.DAY)

    def left(s, v, age):                                         # step 4
        if age <= s.P: return v
        if age >= 2 * s.P: return 0
        return v * (s.P**2 - (age - s.P)**2) // s.P**2


class Money:
    def __init__(s, rules):
        s.r = rules
        s.clock = 0
        s.coins = {}                                             # place on the list -> (amount, date, lock)
        s.places = 0                                             # the next free place
        s.idle = {}                                              # date -> sum of all that has lain still since then, nobody's money included
        s.dust = s.prizes = s.wages = 0
        s.blocks = s.misses = 0                                  # today's book: c and n
        s.book = {}                                              # and for each lock: [its blocks, its near misses, its tips]

    def today(s): return s.clock // s.r.DAY

    @staticmethod
    def age(t, d): return max(0, t - d - 1)

    # ---- step 5
    def begin_day(s, t):
        r, P = s.r, s.r.P
        if t: s.end_day(t - 1)
        x = s.dust + sum(S * (2 * (s.age(t, d) - P) - 1) for d, S in s.idle.items() if P < s.age(t, d) <= 2 * P)
        decayed, s.dust = divmod(x, P**2)
        s.idle = {d: S for d, S in s.idle.items() if s.age(t, d) < 2 * P}
        s.coins = {k: c for k, c in s.coins.items() if s.age(t, c[1]) < 2 * P}
        to_prizes = decayed // r.PRIZE
        s.prizes += to_prizes
        back = s.prizes // (r.BACK * P)
        s.prizes -= back
        s.wages = r.new(t) + decayed - to_prizes + back

    # ---- step 6
    def shares(s):
        """What a block's finder and a near miss of this day get, if it ended now."""
        p = s.wages // s.r.STEPS; e = p // s.r.FINDER
        return e, (s.blocks * (p - e) // s.misses if s.misses else 0)

    def end_day(s, t):
        e, q = s.shares()
        for lock, (b, m, tips) in sorted(s.book.items()):        # in the order of the locks
            amount = b * e + m * q + tips
            if amount: s.list((amount, t, lock))
        s.add(t, s.wages)                                        # all of it lies still from now on, whoever gets it. The tips are in there already
        s.wages = s.blocks = s.misses = 0; s.book = {}

    # ---- step 7
    def block(s, stale=0, finder=None, named=(), contents=None):
        """One block. `stale` is the number of stale blocks that it names, `finder` the lock of whoever found it (nobody's for the first block of all), `named` the locks of all the near misses and stale blocks that it names, one for each. `contents` does everything else that is in the block, on the block's day."""
        for i in range(stale + 1):
            if s.clock % s.r.DAY == 0: s.begin_day(s.today())
            if i == stale:
                s.blocks += 1; s.misses += len(named)
                if finder is not None: s.entry(finder)[0] += 1
                for lock in named: s.entry(lock)[1] += 1
                if contents: contents(s)
            s.clock += s.r.BLOCK; s.counted(i)

    def counted(s, i): pass                                      # for `worlds_ref.py`: step i of this block is done

    def entry(s, lock): return s.book.setdefault(lock, [0, 0, 0])

    def add(s, d, amount):
        if amount: s.idle[d] = s.idle.get(d, 0) + amount

    def list(s, coin): s.coins[s.places] = coin; s.places += 1; return s.places - 1

    def make(s, amount, lock=0):                                 # a coin that a payment makes
        if amount == 0: return None
        s.add(s.today(), amount); return s.list((amount, s.today(), lock))

    def tip(s, amount, lock):                                    # it waits in the book until the day is over
        s.add(s.today(), amount); s.entry(lock)[2] += amount

    def to_nobody(s, amount): s.add(s.today(), amount)           # like a coin that nobody can move: it isn't on the list, but it lies still and decays like one

    def worth(s, k):
        v, d, _ = s.coins[k]
        return s.r.left(v, s.age(s.today(), d))

    def spend(s, k):
        P = s.r.P; w = s.worth(k); v, d, _ = s.coins.pop(k)
        s.idle[d] -= v
        s.dust += (v - w) * P**2 - v * max(0, s.age(s.today(), d) - P)**2
        return w

    # ---- step 8
    def check(s):
        """After a block: is every electron that is out accounted for? (Works in parts of 1/P^2 of an electron.)"""
        r, P = s.r, s.r.P
        t = (s.clock - r.BLOCK) // r.DAY                         # the day of the last block
        x = sum(S * (P**2 - max(0, s.age(t, d) - P)**2) for d, S in s.idle.items())
        return x + s.dust + P**2 * (s.prizes + s.wages) == P**2 * r.out((t + 1) * r.DAY)
