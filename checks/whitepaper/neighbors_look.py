"""Does a ledger that looks for itself whether a neighbor's box can pay ever turn down an honest gift? And what if it doesn't look? (Step 20, point 4, of the Eukosmia Specification, and rule 2.5.)

It needs money_ref.py, worlds_ref.py and test_worlds.py beside it, and changes none of them. It reads test_worlds.py, puts the look into a copy in memory, and plays the same made-up histories.

usage: python3 neighbors_look.py 40        (40 histories for each case, about three minutes. neighbors_look.txt holds what it prints)

What comes out: (1) If nobody looks, a neighbor's broken ledger that holds 10 in its box here and says that it has given B 1,000 costs somebody on B who never dealt with it: his 100 coins bring 10. (2) In 280 histories of good worlds, the look turns down none of some 555,000 gifts. (3) In 40 in which a world has slept and then goes by its own books, it turns down more than a fifth.
Written by Claude, a model made by Anthropic (29 December 2026). No person has checked it yet."""
import sys, os, types, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)

def once(text, old, new):
    assert text.count(old) == 1, "test_worlds.py has changed: " + old[:70]
    return text.replace(old, new)

def with_the_look():
    s = open(os.path.join(HERE, "test_worlds.py"), encoding="utf8").read()
    s = once(s, "    for i in range(days * 4):\n        t = i // 4\n        if E.opened == 3 and any(", '''    def covered(m, j, by):
        """Step 16, gone through by the receiver: by our block `by`, and with the newest block of each world on which it builds, can m's box pay for all that its block j says?"""
        ours = shown.get(by, {}); need = {m: j}; todo = [m]
        while todo:
            q = todo.pop()
            for k, h in W[q].blocks[need[q]][1].items():
                if h > need.get(k, -1): need[k] = h; todo.append(k)
        need = {q: h for q, h in need.items() if q in ours}
        if m not in need: return False
        new = {q: {to: g - ours[q][3].get(to, 0) for to, g in W[q].blocks[h][0].items() if g > ours[q][3].get(to, 0)} for q, h in need.items()}
        paid = Worlds.shared(new, {q: ours[q][1] for q in need}); return paid[m][0] == paid[m][1]
    for i in range(days * 4):
        t = i // 4
        if E.opened == 3 and any(''')
    s = once(s, "                    if j > w.read.get(m, -1): w.read[m] = j\n", '''                    if j > w.read.get(m, -1):
                        if W[m].blocks[j][0].get(n, 0) > (W[m].blocks[w.read[m]][0].get(n, 0) if m in w.read else 0):
                            res["seen"] = res.get("seen", 0) + 1
                            res["no"] = res.get("no", 0) + (not (covered(m, j, w.home) and E.age(w.home // 4, shown[w.home][m][2]) <= P))
                        w.read[m] = j
''')
    s = once(s, 'if __name__ == "__main__":', 'if False:')
    T = types.ModuleType("looking"); exec(compile(s, "test_worlds.py with the look", "exec"), T.__dict__); return T

T = with_the_look()
def one(x): return T.honest(x[0], **x[1])

def broken_neighbor():
    from money_ref import Rules
    from worlds_ref import Worlds
    E = Worlds(Rules(cap=10**30, tick_block=1, day=4, period=96, half=192, end=6144)); E.START = 10**9
    for _ in range(8): E.block(finder="m", named=["m"], work=1)
    def pay(E):
        x = E.spend(next(k for k, c in E.coins.items() if c[2] == "m" and E.worth(k) > 10**20)); E.open(E.today() - 1); E.open(E.today() - 1)
        E.give(1, 10); E.give(2, 100); E.make(x - 110, "m")
    E.block(finder="m", named=["m"], contents=pay, work=1)
    def home(E):
        d = E.today(); assert E.messages({1: dict(height=5, day=d, given={2: 1000}, knows={}), 2: dict(height=5, day=d, given={0: 1100}, knows={1: 5})})
    E.block(finder="m", named=["m"], contents=home, work=1); assert E.check(); l = E.lots[2, 1100]; return 100 * l[1] // (1100 - l[0])

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    print("1. A neighbor's broken ledger, and nobody looks: 100 coins of somebody who never dealt with it bring", broken_neighbor())
    good = (("far apart, no message gets lost", {}), ("near neighbors", dict(near=True)), ("far apart, 40% lost", dict(lose=.4)), ("near, hardly anything in the boxes", dict(near=True, thin=True)), ("the same, 40% lost", dict(near=True, thin=True, lose=.4)),
            ("near, one falls silent for good", dict(near=True, dies=True, along=True)), ("one sleeps, and does what step 20 says", dict(naps=True, days=800, along=True)))
    bad = (("one sleeps, and goes by its own books", dict(naps=True, days=800, along=True, minds=False)),)
    with multiprocessing.Pool() as crew:
        for head, cases in (("2. Good worlds", good), ("3. And", bad)):
            seen = no = 0
            for name, k in cases:
                r = crew.map(one, [(sd, k) for sd in range(n)]); a, b = sum(x.get("seen", 0) for x in r), sum(x.get("no", 0) for x in r); seen += a; no += b
                print("   %s: %d gifts looked at, %d turned down" % (name, a, b), flush=True)
            print("%s: %d of %d turned down (%d histories)" % (head, no, seen, n * len(cases)), flush=True)
