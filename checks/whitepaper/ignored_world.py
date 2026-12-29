"""What becomes of the coins on a far world if Earth's miners never let in a message from it? With the rule for silent boxes, and with the one that we had until 29 December 2026, by which what runs out in a box pays the miners.
usage: python3 ignored_world.py
Written by Claude, a model made by Anthropic (29 December 2026). No person has checked it yet."""
from money_ref import Rules
from worlds_ref import Worlds

class Before(Worlds):
    """The old rule: what runs out in a box belongs to nobody at first, and comes to the miners a period later."""
    def begin_day(s, t):
        was = s.expired; Worlds.begin_day(s, t)
        s.add(t, s.expired - was); s.expired = was

def small(P=64, steps=4, cap=10**30): return Rules(cap=cap, tick_block=1, day=steps, period=P * steps, half=2 * P * steps, end=64 * P * steps)

def run(kind, part, years=5):
    """One world gets `part` of all coins that are out on day 40, and takes them in. Then it is ignored for five periods. Who has how much, in hundredths of all coins that are out?"""
    E = kind(small()); P = E.r.P; there = 0
    for i in range((40 + years * P) * E.r.STEPS if hasattr(E.r, "STEPS") else (40 + years * P) * 4):
        def contents(E):
            nonlocal there
            t = E.today()
            if t == 40 and not E.boxes and i % 4 == 1:
                n = E.open(t); want = int(part * E.r.out(40 * E.r.DAY))
                for k in sorted(E.coins, key=lambda k: -E.worth(k)):
                    if there >= want: break
                    w = E.worth(k); x = min(w, want - there); E.spend(k); E.give(n, x); there += x
                    if w > x: E.make(w - x, "m")
            for k in [k for k, c in E.coins.items() if t - c[1] > P // 2]: w = E.spend(k); E.make(w, "awake")                 # people on Earth look after their coins
        E.block(finder="m", named=["m"] * 3, contents=contents, work=1000); assert E.check()
    out = E.r.out(E.clock); box = sum(b.coins for b in E.boxes.values())
    return there / out, (out - box - E.expired) / out, box / out, E.expired / out

if __name__ == "__main__":
    print("A world that is ignored for five periods. In hundredths of all coins that are out: what its people hold | what the people and miners on Earth hold or will get | together | the box | struck off")
    for part in (.1, .5, .9):
        for name, kind in (("the rule", Worlds), ("before", Before)):
            w, e, b, x = run(kind, part); print(f"  {name:9s} {100*w:6.1f} | {100*e:6.1f} | {100*(w+e):6.1f} | {100*b:5.1f} | {100*x:5.1f}")
