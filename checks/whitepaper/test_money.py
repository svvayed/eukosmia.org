"""Random lives with small numbers, on both models at once. Every electron has to be accounted for after every block, and both have to agree on everything."""
import random, sys, time
from fractions import Fraction
from money_ref import Rules, Money
from slow_model import Slow

def curve(r, days):
    """The new coins, day by day, beside the formula in exact fractions: never more than an electron apart, never more in a day than the day before, and after the last day exactly the cap."""
    last = None
    for t in days:
        c = t * r.DAY; exact = 1 - Fraction(r.HALF, c + r.HALF) * (1 - Fraction(min(c, r.END), r.END))**2
        assert 0 <= r.out(c) - r.CAP * exact < 1 and r.new(t) >= 0 and (r.out(c) == r.CAP or c < r.END)
        assert r.new(t) <= r.new(t - 1) + 1 if t else r.out(0) == 0
    assert r.out(r.END) == r.out(9 * r.END) == r.CAP and r.new(r.END // r.DAY) == 0

def life(seed):
    R = random.Random(seed)
    block = R.choice([1, 2, 3]); steps = R.choice([2, 3, 5, 8]); P = R.choice([2, 3, 5, 8]); day = block * steps
    r = Rules(cap=R.choice([1, 97, 10**3, 10**6, 10**12, 2**236]), tick_block=block, day=day, period=P * day, half=R.choice([1, 2, 7]) * P * day, end=random.Random(-seed - 1).choice([1, 2, 5, 40]) * P * day, prize=R.choice([1, 2, 16]), back=R.choice([1, 8]), finder=R.choice([2, 20]))
    a, b, n = Money(r), Slow(r), 0
    curve(r, range(r.END // day + 2))
    miners = [R.randrange(1000) for _ in range(R.choice([1, 3, 10]))]
    for _ in range(steps * P * R.choice([3, 5])):
        plan = R.random(); seed2 = R.random(); finder = R.choice(miners) if n else None
        named = [R.choice(miners) for _ in range(R.choice([0, 1, 3, 9]))] if n else []
        first = a.places                                         # nothing can be spent in the very block with which it comes onto the list
        def contents(m):
            Q = random.Random(seed2); ks = sorted(m.coins if isinstance(m, Money) else m.list())
            take = [k for k in ks if Q.random() < plan * 0.3 and k < first]
            w = sum(m.spend(k) for k in take)
            if take:
                fee = Q.randrange(0, w // 9 + 1); tip = Q.randrange(0, w // 9 + 1) if finder is not None else 0; x = Q.randrange(0, w - fee - tip + 1)
                m.to_nobody(fee); m.make(x); m.make(w - fee - tip - x)
                if tip: m.tip(tip, finder)
        stale = min(R.choice([0] * 6 + [1, 2, 7]), len(named))
        a.block(stale, finder, named, contents); b.block(stale, finder, named, contents); n += 1
        assert a.check(), ('not accounted for', seed, n)
        assert (a.wages, a.prizes) == (b.wages, b.prizes), ('the pay differs', seed, n)
        assert a.coins == b.list(), ('the lists differ', seed, n)
        on_list = {}
        for v, d, _ in a.coins.values(): on_list[d] = on_list.get(d, 0) + v
        assert all(v <= a.idle[d] for d, v in on_list.items()), ('a coin that no sum knows', seed, n)
        assert sum(r.left(v, a.age((a.clock - 1) // r.DAY, d)) for v, d, _ in a.coins.values()) <= r.out(a.clock + r.DAY)
    return n

if __name__ == '__main__':
    r = Rules(); last = r.END // r.DAY; curve(r, [*range(400), *(last - k for k in range(400)), *(random.Random(1).randrange(last) for _ in range(20000)), last + 1, 10**9])
    t = time.time(); L = int(sys.argv[1]) if len(sys.argv) > 1 else 3000; N = sum(life(seed) for seed in range(L))
    print(N, 'blocks in', L, 'made-up lives: both models agree to the last electron, and none is missing. ', round(time.time() - t, 1), 's')
