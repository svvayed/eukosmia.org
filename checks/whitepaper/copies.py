"""One purse, and more than one copy of its owner. How often is a bill paid twice, and what stops it?

Plain Python 3, no packages:   python3 copies.py      (about a minute)

The world, minute by minute, for ten years, four times over:
 - A program lives on a rented machine and is backed up once a day. Eight bills a day come in by mail, and whoever is awake sees all of them.
 - About once a month its machine crashes. An hour later a new one starts it again from the last backup, so it has forgotten up to a day.
 - About once a month its machine freezes, for an hour to three days. After two hours the host takes it for dead and starts another one from the
   last backup. When the frozen one thaws, it goes on as if nothing had happened. Then two copies are awake, and neither knows of the other,
   until somebody notices after two days and switches one of them off.
 - Each copy goes through its mail every half hour. It looks up what it needs, thinks for a minute, and sends the payment, which is in the ledger
   a minute later.
Four kinds of wallet:
 notes   pays whatever its own notes call unpaid, out of any coin
 look    before it pays, it looks in the ledger whether that bill has been paid (each bill has a number, or an address, of its own)
 purse   pays every bill out of one coin, the purse, and the change goes back into it. So each payment names the purse as it stood when the copy
         looked, and if somebody else has paid out of it since, the ledger turns the payment away
 both    purse and look together
The numbers for crashes and freezes are guesses. What does not depend on them is the last line (see no_bill_twice.lean).
Written by Claude, a model made by Anthropic (26 December 2026). No person has checked it."""
import random

DAY = 1440
class Copy: pass

def run(kind, seed, years=10, crash=30, freeze=30):
    R = random.Random(seed); ids = 0
    def start(at, notes):
        nonlocal ids; ids += 1; c = Copy()
        c.id, c.awake, c.notes, c.plan, c.phase, c.off = ids, at, set(notes), None, R.randrange(30), 10**9
        return c
    ledger, sent, bills, came = {}, [], [], {}             # bill -> times paid; (arrives, copy, bill, state of the purse that it names)
    state = 0; copies, backup, pending = [start(0, ())], set(), []
    void = waits = overlap = 0
    purse, look = kind in ("purse", "both"), kind in ("look", "both")
    for t in range(years * 365 * DAY):
        if R.random() < 8 / DAY: came[len(bills)] = t; bills.append(len(bills))
        if sent and sent[0][0] <= t:
            for m in [m for m in sent if m[0] <= t]:
                sent.remove(m); _, who, bill, n = m
                if purse and n != state:                   # the coin that it names is spent: the ledger turns the payment away
                    void += 1
                    for c in copies:
                        if c.id == who: c.notes.discard(bill)
                    continue
                state += 1; ledger[bill] = ledger.get(bill, 0) + 1
                if ledger[bill] == 1: waits += t - came[bill]
        for p in [p for p in pending if p <= t]: pending.remove(p); copies.append(start(t, backup))
        copies = [c for c in copies if c.off > t]
        overlap += sum(t >= c.awake for c in copies) > 1
        if t % DAY == 0 and copies: backup = set(copies[0].notes)
        if len(copies) == 1 and not pending and copies[0].awake <= t:
            c = copies[0]; x = R.random()
            if x < 1 / (crash * DAY): copies = []; pending.append(t + 60); continue
            if x < 1 / (crash * DAY) + 1 / (freeze * DAY):
                c.awake = t + R.randrange(60, 3 * DAY)     # frozen, wherever it stands
                if c.awake > t + 120:
                    pending.append(t + 120); c.gone = R.random() < 0.5
                    if c.gone: c.off = c.awake + 2 * DAY
        if len(copies) == 2 and all(c.off > 10**8 for c in copies): copies[1].off = max(c.awake for c in copies) + 2 * DAY   # the new one goes instead
        for c in copies:
            if t < c.awake: continue
            if c.plan is not None:                         # it decided a minute ago, and sends now
                bill, n = c.plan; c.plan = None; sent.append((t + 1, c.id, bill, n)); c.notes.add(bill); continue
            if (t + c.phase) % 30 or any(m[1] == c.id for m in sent): continue
            due = [b for b in bills[-400:] if b not in c.notes]
            if look:
                c.notes.update(b for b in due if b in ledger); due = [b for b in due if b not in ledger]
            if due: c.plan = (due[0], state)
    twice = sum(v - 1 for v in ledger.values())
    return len(bills), len(bills) - len(ledger), twice, void, waits / max(len(ledger), 1), overlap / (years * 365 * DAY)

if __name__ == "__main__":
    print("%-7s %-8s %-10s %-12s %-22s %-28s %-28s %s" % ("wallet", "bills", "left over", "paid twice", "of a thousand bills", "turned away by the ledger", "hours until a bill is paid", "two copies awake"))
    for kind in ("notes", "look", "purse", "both"):
        rows = [run(kind, s) for s in range(4)]
        b, l, w, v = (sum(r[k] for r in rows) for k in range(4)); h = sum(r[4] for r in rows) / len(rows) / 60; o = sum(r[5] for r in rows) / len(rows)
        print("%-7s %-8d %-10d %-12d %-22.1f %-28d %-28.1f %.0f%% of the time" % (kind, b, l, w, 1000 * w / b, v, h, 100 * o))
