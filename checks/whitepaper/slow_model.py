"""A second model of the same text, as different as possible: every coin decays by itself, in exact fractions, nothing is summed by date, and the miners' heap fills step by step.
Slow, and only for tests."""
from fractions import Fraction as Fr
from money_ref import Rules

class Slow:
    def __init__(s, r):
        s.r, s.steps, s.items = r, 0, []                         # items: [amount, date, place on the list or None, lock]
        s.places = 0; s.prizes = 0; s.unpaid = Fr(0); s.wages = 0; s.diary = []
    def day(s): return s.steps // s.r.STEPS
    def share(s, it, t):                                         # which part of an item is left on day t
        gone = t - it[1] - 1 - s.r.P
        return Fr(1) if gone <= 0 else Fr(0) if gone >= s.r.P else 1 - Fr(gone * gone, s.r.P**2)
    def end(s, t):                                               # go through the diary of the day, line by line
        p = s.wages // s.r.STEPS; twentieth = p // s.r.FINDER; heap = 0; tickets = []; got = {}
        for who, near, tips in s.diary:
            if who is not None: got[who] = got.get(who, 0) + twentieth
            for lock, x in tips: got[lock] = got.get(lock, 0) + x
            heap += p - twentieth; tickets += near
        for lock in tickets: got[lock] = got.get(lock, 0) + heap // len(tickets)
        tips = sum(x for _, _, tt in s.diary for _, x in tt)
        s.items.append([s.wages - (sum(got.values()) - tips), t, None, None])      # what is left belongs to nobody
        for lock in sorted(got):
            if got[lock]: s.items.append([got[lock], t, s.places, lock]); s.places += 1
        s.diary = []
    def begin(s, t):
        if t: s.end(t - 1)
        a = s.unpaid + sum(it[0] * (s.share(it, t - 1) - s.share(it, t)) for it in s.items)
        fa = int(a); s.unpaid = a - fa
        s.items = [it for it in s.items if s.share(it, t) > 0]
        s.prizes += fa // s.r.PRIZE; back = s.prizes // (s.r.BACK * s.r.P); s.prizes -= back
        s.wages = s.r.new(t) + fa - fa // s.r.PRIZE + back
    def block(s, stale, finder, named, contents):
        for i in range(stale + 1):
            if s.steps % s.r.STEPS == 0: s.begin(s.day())
            if i == stale: s.now = []; contents(s); s.diary.append((finder, list(named), s.now))
            s.steps += 1
    def make(s, a, lock=0):
        if a: s.items.append([a, s.day(), s.places, lock]); s.places += 1; return s.places - 1
    def tip(s, a, lock): s.now.append((lock, a))
    def to_nobody(s, a):
        if a: s.items.append([a, s.day(), None, None])
    def find(s, k): return next(it for it in s.items if it[2] == k)
    def worth(s, k): it = s.find(k); return int(it[0] * s.share(it, s.day()))
    def spend(s, k):
        it = s.find(k); exact = it[0] * s.share(it, s.day()); w = int(exact); s.unpaid += exact - w; s.items.remove(it); return w
    def list(s): return {it[2]: (it[0], it[1], it[3]) for it in s.items if it[2] is not None}
