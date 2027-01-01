"""Do the checks have teeth? One rule after the other is broken on purpose, and the same lives run again.     python3 broken_rules.py 24 200     (some seven minutes)
Each time, first 24 lives, and if nobody notices, up to 200, and then those among poor neighbors.
Written by an AI (Claude, December 2026). No person has checked it yet."""
import subprocess, sys, os, re, tempfile, shutil
src = open("all_the_rules.py").read(); uni = open("made_up_lives.py").read()
M = [("1.2 the formula goes on after the last day", " if c < r.END else r.CAP", ""),
     ("2.2 a coin counts twice", 'if len(set(p.spends + p.shows)) < len(p.spends + p.shows): raise', 'if False: raise'),
     ("2.2 a coin of this very block counts", 'if n not in s.coins or n >= start:', 'if n not in s.coins:'),
     ("2.2 a box of this very block counts", 'target[1] not in s.before[0]: raise Void("2.2', 'target[1] not in s.boxes: raise Void("2.2'),
     ("2.3 a box pays more than it holds", "        while short - set(Y): ", "        short = set()\n        while short - set(Y): "),
     ("2.4 a sum counts as often as it is named", "gave = lambda n, to: s.boxes[n].gave.get(to, (0, 0))[:2]", "gave = lambda n, to: (0, 0)"),
     ("2.4 a gift can be fetched twice", "not l.i <= k < l.j or k in l.spent: raise", "not l.i <= k < l.j: raise"),
     ("2.5 a world may pass on what it likes", "if home and home > s.may_pass_on(): raise", "if False: raise"),
     ("3.2 a lock opens too early", "        if not s.opened(lock, d, t): raise Void(\"3.2 the lock doesn't open yet\")\n", ""),
     ("4.1 what rounding cuts off is forgotten", "        s.dust += (v - w) * s.r.P**2 - v * max(0, a - s.r.P)**2; return w\n    def brings", "        return w\n    def brings"),
     ("4.1 a coin that has lain still too long can still be spent whole", "return s.r.left(v, age(t, d))", "return v"),
     ("4.3 the base fee vanishes", "        s.lay(t, base)\n", ""),
     ("4.3 lost deposits vanish", "s.lay(t, s.off(n, t)); s.count", "s.off(n, t); s.count"),
     ("4.5 what runs out in a box pays the miners here", "gone = b.decay(t); s.expired += gone;", "gone = b.decay(t); decayed += gone;"),
     ("4.5 what runs out in a box is treated like a lost coin", "gone = b.decay(t); s.expired += gone;", "gone = b.decay(t); s.lay(t, gone);"),
     ("4.4 a payment never gets too old", "or age(t, p.day) > r.P: raise", "or False: raise"),
     ("4.5 what runs out in a box is not written down", "gone = b.decay(t); s.expired += gone;", "gone = b.decay(t);"),
     ("4.5 a box has no second limit", "b.day = max(b.day, min(t, b.named + b.r.P))", "b.day = max(b.day, t)"),
     ("5.2 a near miss counts twice", 'if x.name in s.heard: raise', 'if False: raise'),
     ("5.3 stale blocks' pay is shared out as well", "q = s.c * (p - e) // s.n if s.n else 0", "q = (s.r.DAY // s.BLOCK) * (p - e) // s.n if s.n else 0"),
     ("5.3 the first block pays its finder", "first = h == 0; finder = None if first else finder", "first = h == 0"),
     ("5.4 work of the first ten years counts", "or work is None or day < s.r.ALONE: return", "or work is None: return"),
     ("5.5 the work of stale blocks does not count", "s.worked += w; s.work += w; s.cum_work[-1] += w; s.clock", "s.worked += w; s.clock"),
     ("5.6 what stale blocks stand for counts as if a miner had got it", "got = new * s.c // (s.r.DAY // s.BLOCK)", "got = new"),
     ("5.7 the box counts as it is now, and not the least of the day before", "new * b.low // every", "new * b.coins // max(1, min(every, b.coins + 1))"),
     ("5.7 no limit", "most = new * b.low // every", "most = new"),
     ("6.3 a payment pays more than it said", "if base > p.most: raise", "if False: raise"),
     ("6.4 coins, boxes and sums do not count", "places = len(p.makes) + (p.rest is not None) + new - len(p.spends) - len(p.shows)", "places = 0"),
     ("6.4 only coins that a payment makes count, and not what is left for the payer", "len(p.makes) + (p.rest is not None) + new", "len(p.makes) + new"),
     ("6.4 a sum that comes home does not count", " + sum(len(m.lines(0, *s.boxes[m.box].gave.get(0, (0, 0))[:2])) for m in p.messages if 0 in m.sums)", ""),
     ("6.4 a world that is named for the first time does not count", " + sum(to != 0 and g > 0 and to not in s.boxes[m.box].gave for m in p.messages for to, (g, _, _) in m.sums.items())", ""),
     ("6.4 several lists of gifts count as one entry", "sum(len(m.lines(0, *s.boxes[m.box].gave.get(0, (0, 0))[:2])) for m", "sum(len(m.lines(0, *s.boxes[m.box].gave.get(0, (0, 0))[:2])) > 0 for m"),
     ("6.4 new entries cost nothing", " + two_to(s.z, r.DOUBLE * ONE, max(0, places))", ""),
     ("6.4 they cost what a byte costs", "two_to(s.z, r.DOUBLE * ONE, max(0, places))", "two_to(s.s, r.DOUBLE * ONE, max(0, places))"),
     ("6.4 their price never climbs", "s.z = max(0, s.z + -(-seats * r.PLACE * ONE // s.aim) - took)", "s.z = 0"),
     ("6.4 it does not fall when the list gets shorter", "-(-seats * r.PLACE * ONE // s.aim)", "-(-max(0, seats) * r.PLACE * ONE // s.aim)"),
     ("6.4 each payment by itself may use up the limit", "r.FULL * s.aim // r.PLACE - seats)", "r.FULL * s.aim // r.PLACE)"),
     ("6.4 no limit on new entries", "if 0 < places > seats: raise", "if False: raise"),
     ("6.1 the base fee never climbs", "s.s = max(0, s.s + -(-used * ONE // s.aim) - took)", "s.s = 0"),
     ("6.1 the base fee does not fall with time", "s.s = max(0, s.s + -(-used * ONE // s.aim) - took)", "s.s = s.s + -(-used * ONE // s.aim)"),
     ("7.2 stale blocks do not count for the difficulty", 's.clock += s.BLOCK; s.late -= ONE; s.count["stale blocks"] += 1', 's.clock += s.BLOCK; s.count["stale blocks"] += 1'),
     ("7.2 a wait counts in full, however long", "s.late += min(wait, r.PAUSE) * ONE // s.BLOCK", "s.late += wait * ONE // s.BLOCK"),
     ("7.2 for half or twice the difficulty, it takes twice as many blocks", "s.EASE * ONE, 1 << 80", "2 * s.EASE * ONE, 1 << 80"),
     ("7.5 each payment by itself may fill a block", "r.FULL * s.aim - used,", "r.FULL * s.aim,"),
     ("7.4 a block may stand for a whole day", "s.BLOCK < r.DAY // 4", "s.BLOCK < r.DAY"),
     ("7.5 a simple majority lets blocks grow", "4 * more >= 3 * n", "2 * more > n"),
     ("7.5 a quarter can make blocks smaller", "2 * less > n", "4 * less > n"),
     ("7.5 half the time means half the size, however small", "s.aim = max(r.AIM, s.aim // 2)", "s.aim = s.aim // 2"),
     ("9.2 a gift that is to go on comes out here", 'if (w, target) not in on: raise Void("9.2 this gift is to go on")\n                on.remove((w, target))', "pass"),
     ("9.3 a message is no sign of life", "b.named = max(b.named, day); b.anew(t); s.earn", "s.earn"),
     ("9.4 what one world gives another stays in its own box", "elif to in s.before[0]: c = s.boxes[to]; c.coins += y; c.came", "elif to in s.before[0]: c = s.boxes[to]; b.coins += y; c.came"),
     ("9.4 what goes into a box that is gone pays the miners here", "else: s.expired += y; s.count", "else: s.lay(t, y); s.count"),
     ("9.4 sums never wait", 'if any(k in s.before[0] and there > max', 'if False and any(k in s.before[0] and there > max'),
     ("10.1 what comes back is not taken off the prizes", "s.prizes -= back ", "pass ")]
if __name__ == "__main__":
    some, most = (int(x) for x in (sys.argv[1:3] + ["24", "200"][len(sys.argv) - 1:])); missed = tried = 0
    for name, old, new in M:
        if len(sys.argv) > 3 and sys.argv[3] not in name: continue
        tried += 1; assert src.count(old) == 1, (name, src.count(old)); d = tempfile.mkdtemp(); open(d + "/all_the_rules.py", "w").write(src.replace(old, new)); open(d + "/made_up_lives.py", "w").write(uni); a, b = 0, some
        while True:                                                                 # first some lives, and if nobody notices, up to `most`
            out = subprocess.run([sys.executable, "made_up_lives.py", str(a), str(b)], cwd=d, capture_output=True, text=True); broke = re.findall(r"life \d+: (.*)", out.stdout)
            if broke or out.returncode or b >= most: break
            a, b = b, min(most, b + 44)
        if not broke and not out.returncode:                                        # some things happen only among neighbors that pass on nearly all they have
            out = subprocess.run([sys.executable, "made_up_lives.py", "poor", "0", "120"], cwd=d, capture_output=True, text=True)
        if "AssertionError" in out.stderr: says = "noticed among the poor neighbors: " + out.stderr.strip().splitlines()[-1][16:120]
        elif out.returncode: says = "noticed at once: the program stops (%s)" % out.stderr.strip().splitlines()[-1][:40]
        elif broke: says = "noticed in %d of %d lives: %s" % (len(broke), b, re.sub(r"\d{5,}", "...", broke[0])[:100])
        else: says = "NOT NOTICED in %d lives" % b; missed += 1
        print("%-72s %s" % (name, says), flush=True); shutil.rmtree(d)
    print("%d rules broken on purpose, one at a time. Not noticed: %d" % (tried, missed))
