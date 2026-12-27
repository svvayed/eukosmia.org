#!/usr/bin/env python3
"""Every number that we calculated for the paper, calculated again.

Astromonetary Theory: Money Constrained by Physical Law.
You need nothing but Python 3. Run it with:   python3 sums.py
Each line shows where the number stands, what it is, what the paper prints and what comes out here. If one of them does
not match, the line says so, and the program ends with an error. (The numbers about the stars around us are in
star_network.py, and the distances of Table 5 come out a second time, without our formulas, in any_timing.py.)

Two things run through all of it. A gain that comes t years late counts exp(-r*t) times as much as one today, where r is
the interest rate, 0.05 a year unless we say otherwise. And d is a distance in light-years, so one crossing of light
takes d years.
"""
from math import exp, log, sqrt, ceil, sin, cos, sinh, radians, pi
from datetime import datetime, timedelta

r = 0.05                       # the interest rate, 5% a year
NEAR = 4.25                    # light-years to the nearest star
bad = count = 0

def show(where, what, paper, value, tol):
    """paper: the number as printed. tol: how far off rounding may be."""
    global bad, count
    count += 1
    ok = abs(value - paper) <= tol
    bad += not ok
    print(f"{where:<14} {what:<80} paper {paper:<10g} here {value:<12.6g} {'ok' if ok else '<<< DOES NOT MATCH'}")

def whole_way(times, rate=r):
    """D: how many years pass until goods worth `times` their cost have lost all their gain."""
    return log(times) / rate

print("\n--- Section 1")
c = 299_792_458.0
joules = (1 / sqrt(1 - 0.1 ** 2) - 1) * c ** 2         # one kilogram at a tenth of light, by Einstein's formula
kwh = joules / 3.6e6
show("1", "years for a question to the nearest star and its answer", 8.5, 2 * NEAR, 0.01)
show("1, App. A", "years that a ship at a tenth of the speed of light is under way to Alpha Centauri", 43.7, 4.37 / 0.1, 0.05)
show("App. A", "energy to get 1 kg up to that speed, in 10^14 joules", 4.5, joules / 1e14, 0.05)
show("App. A", "the same in million kilowatt-hours", 126, kwh / 1e6, 0.6)
show("1, App. A", "its price at 5 cents a kilowatt-hour, in million dollars", 6.3, kwh * 0.05 / 1e6, 0.05)
show("1", "times the price of a kilogram of gold ($120,000): 'about fifty'", 50, kwh * 0.05 / 120_000, 4)

print("\n--- Section 3")
AU = 149_597_870_700.0
show("Table 1", "seconds from the Earth to the Moon (384,400 km)", 1.3, 384_400e3 / c, 0.05)
show("Table 1", "minutes to Mars at its nearest (54.6 million km)", 3, 54.6e9 / c / 60, 0.1)
show("Table 1", "minutes to Mars at its farthest (401 million km)", 22, 401e9 / c / 60, 0.4)
show("Table 1", "hours from the Sun to Neptune (30.07 times as far as the Earth)", 4, 30.07 * AU / c / 3600, 0.3)
show("3", "years after which a gain is worth half", 14, log(2) / r, 0.2)
show("3", "worth ten times its cost: years until the gain is gone", 46, whole_way(10), 0.1)
show("3", "worth a thousand times its cost", 138, whole_way(1000), 0.2)
show("3", "how much wider every sphere of patience is at 2.6% in place of 5%: 'nearly twice'", 2, 5 / 2.6, 0.1)
show("Table 2", "a program that waits 45 seconds, two crossings, in light-seconds", 22.5, 45 / 2, 0)
show("Table 2", "an alarm 20 years ahead, two crossings, in light-years", 10, 20 / 2, 0)

print("\n--- Section 4")
sank = datetime(1686, 8, 16, 21, 0)
known = sank + timedelta(hours=595 / 1.5)
ok = known == datetime(1686, 9, 2, 9, 40); bad += not ok; count += 1
print(f"4              the Saint Andre, 595 leagues at a league and a half an hour: known in Paris on {known:%-d %B at %H:%M}   {'ok' if ok else '<<<'}")
show("4", "seconds that light needs through the whole Earth: less than a twentieth", 0.0425, 12_742e3 / c, 0.0005)

print("\n--- Section 6, Table 3")
D2 = whole_way(2)
show("6", "hours for a coffee on a ledger that the Earth and Mars share: 'nearly four'", 4, 22 * 10 / 60, 0.4)
for crossings, printed in ((1, 3000), (2, 1500), (10, 300)):
    show("Table 3", f"a hundredth of a second, {crossings} crossings, in km", printed, 0.01 / crossings * c / 1e3, 3)
    show("Table 3", f"a minute, {crossings} crossings, in light-seconds", 60 / crossings, 60 / crossings, 0)
show("Table 3", "four days, ten crossings, in light-hours", 10, 96 / 10, 0.5)
for crossings, printed, tol in ((1, 14, 0.2), (2, 6.9, 0.05), (10, 1.4, 0.05)):
    show("Table 3", f"goods worth twice what they cost, {crossings} crossings, in light-years", printed, D2 / crossings, tol)
show("6", "interest rate at which the nearest star can share a ledger by competing, in %", 1.6, 100 * log(2) / (10 * NEAR), 0.05)

print("\n--- Section 7")
show("7, App. A", "farthest star that can have confirmed when the stranger lands, in light-years", 19, (43.7 - 4.37) / 2, 0.8)
# To be heard at the nearest star: Shannon's limit, dishes of 100 m at both ends that catch 70%, 3 cm waves, 20 kelvin
bits, k_B, T, eta, diam, lam = 23_000.0, 1.380649e-23, 20.0, 0.7, 100.0, 0.03
ly = 9.4607e15
need = bits * k_B * T * log(2)                         # watts that have to arrive
area = eta * pi * (diam / 2) ** 2
all_round = need * 4 * pi * (NEAR * ly) ** 2 / area
gain = eta * (pi * diam / lam) ** 2
show("App. A", "watts to be heard at 4.25 light-years, sent in all directions, in 10^13", 1.6, all_round / 1e13, 0.1)
show("App. A", "the same in a beam, in kilowatts", 210, all_round / gain / 1e3, 6)
show("7", "electric kettles of 2 kilowatts: 'a hundred'", 100, all_round / gain / 2e3, 6)
book = 8e6 / bits                                      # seconds for a million letters of eight bits each
show("App. A", "minutes for a book of a million letters in that beam", 6, book / 60, 0.3)
show("App. A", "its electricity, in kilowatt-hours", 20, book / 3600 * all_round / gain / 1e3, 0.6)
show("App. A", "and what that costs at 5 cents each, in dollars", 1, book / 3600 * all_round / gain / 1e3 * 0.05, 0.05)
def place(ra_h, dec, dist):
    a, b = radians(ra_h * 15), radians(dec)
    return dist * cos(b) * cos(a), dist * cos(b) * sin(a), dist * sin(b)
def apart(p, q): return sqrt(sum((x - y) ** 2 for x, y in zip(p, q)))
sun, tau, vega = (0, 0, 0), place(1.7345, -15.937, 11.91), place(18.6156, 38.784, 25.04)
show("Figure 2", "light-years from the Earth to Tau Ceti", 12, apart(sun, tau), 0.5)
show("Figure 2", "light-years from the Earth to Vega", 25, apart(sun, vega), 0.5)
show("Figure 2", "light-years from Tau Ceti to Vega", 32, apart(tau, vega), 0.5)
show("Figure 2", "years from the Earth by way of Tau Ceti to Vega (rounded to 44 in Appendix A)", 43.5, apart(sun, tau) + apart(tau, vega), 0.05)
show("App. A", "years if both messages leave in the same year", 32, max(apart(sun, tau), apart(tau, vega)), 0.6)

print("\n--- Section 8, Table 5")
for times, enforced, trust, gift in ((2, 6.9, 3.5, 14), (10, 23, 11.5, 46), (1000, 69, 35, 138)):
    D = whole_way(times)
    show("Table 5", f"worth {times} times its cost: a sale that can be enforced against one side", enforced, D / 2, 0.5 if times > 2 else 0.05)
    show("Table 5", f"worth {times} times: a sale on trust", trust, D / 4, 0.5 if times > 10 else 0.05)
    show("Table 5", f"worth {times} times: a pure gift", gift, D, 0.5)
show("8", "enforceable against one side, at an interest rate of 4%", 8.7, whole_way(2, 0.04) / 2, 0.05)
show("8", "how far such goods get by ship at a tenth of the speed of light, as a gift, in light-years", 1.4, whole_way(2) * 0.1, 0.05)
# A payment that is worth m to the seller on arrival for each unit that it cost: v * m takes the place of v (Appendix A).
def reach(crossings, m, v=2.0):                        # the farthest d with v * m(d) >= e^(crossings * r * d)
    lo, hi = 0.0, 1000.0
    for _ in range(100):
        d = (lo + hi) / 2
        lo, hi = (d, hi) if v * m(d) >= exp(crossings * r * d) else (lo, d)
    return lo
for what, m, enforced, trust in (("in goods that are worth twice what they cost, too", lambda d: 2.0, 14, 6.9),
                                 ("with money that is good only for ordering something from the buyer's star", lambda d: exp(-2 * r * d), 3.5, 2.3),
                                 ("with money that lies at the seller's star already, and earns interest", lambda d: exp(r * d), 14, 4.6)):
    show("8, App. A", f"paid {what}: enforceable", enforced, reach(2, m), 0.15)
    show("8, App. A", "    the same on trust", trust, reach(4, m), 0.05)

print("\n--- Section 8, the example of Figure 4, and a trade that grows")
for d, seller, buyer in ((3, 135, 148), (NEAR, 153, 131)):
    show("8", f"dollars that Sara needs at the least for goods that cost $100, {d} light-years away", seller, 100 * exp(r * 2 * d), 0.5)
    show("8", "    dollars that Ben pays at the most for them, if they are worth $200 to him", buyer, 200 * exp(-r * 2 * d), 0.5)
show("8", "how far trust alone reaches if the trade grows by 2.5% a year, in light-years", 4.6, log(2) / (4 * r - 2 * 0.025), 0.05)
for times, printed in ((2, 0.69), (10, 2.3), (1000, 6.9)):
    show("App. A", f"what the interest rate divides, for goods worth {times} times their cost", printed, log(times), 0.01)
show("App. A", "how much less a gain counts if it comes a year later, in %", 4.9, 100 * (1 - exp(-r)), 0.05)

print("\n--- Section 9")
for years, moved in ((8.5, 29), (17, 41), (28, 53)):
    show("9, App. A", f"how far a currency that moves by 10% in a typical year has moved after {years} years, in %", moved, 10 * sqrt(years), 0.5)
show("9", "a dollar that has to be ordered from the nearest star", 0.65, exp(-r * 8.5), 0.005)
show("9", "goods worth ten times their cost, paid with money that is good only for orders from the buyer's star: enforceable", 11.5, reach(2, lambda d: exp(-2 * r * d), 10.0), 0.05)
show("9, App. A", "the same if goods come on a ship at a tenth of the speed of light (46.7 years)", 0.10, exp(-r * (NEAR + 42.5)), 0.005)
show("9, App. A", "the same if it buys something worth twice as much there", 1.31, 2 * exp(-r * 8.5), 0.005)
show("9", "exchange rates among 1,000 currencies: 'half a million'", 500_000, 1000 * 999 / 2, 600)
show("9", "the same by way of one of them", 999, 1000 - 1, 0)
show("App. B", "rates among a hundred kinds of goods (Jevons)", 4950, 100 * 99 / 2, 0)
lost = lambda d, k=1: 1 - exp(-2 * k * r * d)          # share of a trade's worth that k rounds of negotiations consume
show("9, App. A", "share lost to one round of negotiations, nearest neighbors, in %", 35, 100 * lost(NEAR), 0.5)
show("9, App. A", "the same at 14 light-years", 75, 100 * lost(14), 0.5)
show("App. A", "what is left at a hundred light-years: one part in", 22_000, 1 / (1 - lost(100)), 100)
best = lambda f: max((f(i / 1000), i / 1000) for i in range(1, 60_000))[1]
show("9, App. A", "where sharing saves the most in today's money, one round, in light-years", 11, best(lambda d: exp(-r * d) * lost(d)), 0.05)
show("App. A", "by the formula ln(1+2k)/(2kr)", 11, log(3) / (2 * r), 0.05)
at = lambda d: exp(-r * d) * lost(d)
show("App. A", "what it saves at a hundred light-years, against that: 'less than a fiftieth'", 0.0175, at(100) / at(11), 0.0005)
show("App. A", "for two rounds", 8, best(lambda d: exp(-r * d) * lost(d, 2)), 0.06)
sale = lambda v: (lambda d: max(0.0, v - exp(2 * r * d)) * exp(-r * d) * lost(d))
show("App. A", "the same for a sale of goods worth twice their cost", 3.2, best(sale(2)), 0.05)
show("App. A", "the same for ten times", 8.2, best(sale(10)), 0.05)

print("\n--- Section 8, Table 6: the waiting ratio")
DAY, MINUTE = 1 / 365.25, 1 / (365.25 * 24 * 60)      # in years
def least_gain(crossings, one_way, rate=r):
    """How much more than their cost goods have to be worth, in %, so that a deal can wait for that many crossings."""
    return 100 * (exp(rate * crossings * one_way) - 1)
liverpool = (36 + 24) / 2 * DAY                        # Laakso 2007: 36 days to New York in 1825, 24 back
calcutta = (137 + 141) / 2 * DAY                       # and 137 days to Calcutta around 1833, 141 back
show("8, App. A", "days for one crossing between Liverpool and New York, on average", 30, liverpool / DAY, 0)
show("8, App. A", "months for one crossing between Britain and Calcutta: 'four and a half'", 4.5, calcutta * 12, 0.1)
show("Table 6", "Mars at its farthest, on trust, in %: 'less than a thousandth'", 0.0008, least_gain(4, 22 * MINUTE), 0.0002)
show("Table 6", "Liverpool and New York, on trust, in %", 1.7, least_gain(4, liverpool), 0.05)
show("Table 6", "with a court at one end, in %", 0.8, least_gain(2, liverpool), 0.05)
show("Table 6", "Britain and Calcutta, on trust, in %", 8, least_gain(4, calcutta), 0.5)
show("Table 6", "with a court at one end, in %", 4, least_gain(2, calcutta), 0.5)
show("Table 6", "the Sun and the nearest star, on trust, in %", 134, least_gain(4, NEAR), 0.5)
show("Table 6", "with a court at one end, in %", 53, least_gain(2, NEAR), 0.5)
show("8", "Calcutta at 10% interest, against the number at 5%: 'about twice'", 2, least_gain(4, calcutta, 0.10) / least_gain(4, calcutta), 0.2)
show("8", "the same with a court at one end", 2, least_gain(2, calcutta, 0.10) / least_gain(2, calcutta), 0.2)
show("App. A", "thousandths of a second for light from New York to Chicago (1,150 km)", 3.8, 1150e3 / c * 1000, 0.05)
show("App. A", "crossings until a chance that halves in ten thousandths is worth half", 2.6, 10 / (1150e3 / c * 1000), 0.05)
show("App. A", "crossings until goods worth twice their cost have lost their gain, at the nearest star", 3.3, whole_way(2) / NEAR, 0.05)

print("\n--- Steering from afar (Table 2, section 14, Appendix A)")
def left(swing, delay, hand=1.0):
    """What is left of a regular swing (1 = all of it) if somebody takes off `hand` times what he saw `delay` ago."""
    x = 2 * pi * delay / swing
    return sqrt((1 - hand * cos(x)) ** 2 + (hand * sin(x)) ** 2)
def best_hand(swing, delay):
    return min(left(swing, delay, h / 1000) for h in range(0, 2001))
show("App. A", "whoever undoes all that he saw: what is left if the swing lasts six times the delay", 1, left(6, 1), 1e-9)
show("App. A", "and if it lasts twice the delay", 2, left(2, 1), 1e-9)
show("App. A", "and if it lasts just as long as the delay, so that he undoes the swing before it", 0, left(1, 1), 1e-9)
show("App. A", "with the lightest hand: what is left if the swing lasts four times the delay", 1, best_hand(4, 1), 1e-6)
show("App. A", "taken off at the best, in %, if it lasts five times the delay", 5, 100 * (1 - best_hand(5, 1)), 0.2)
show("App. A", "taken off at the best, in %, if it lasts six times the delay", 13, 100 * (1 - best_hand(6, 1)), 0.5)
show("App. A", "light-years from which a swing of eight years can be undone", 0.67, 8 / 12, 0.005)
show("App. A", "and with the lightest hand", 1, 8 / 8, 0)
show("Table 2", "months that the news and the answer may take together", 16, 8 / 6 * 12, 1e-9)

print("\n--- Section 10")
show("10, App. A", "what the hundredth acquaintance's gain counts for, out of $75, in dollars", 9, 84 / (1 + 0.083 * 100), 0.05)
show("10, App. A", "that is one part in", 8, 75 / (84 / (1 + 0.083 * 100)), 0.4)
show("10", "how far a discovery worth 1,000 times its cost is worth giving to them: 'nearly 100'", 97, log(1000 / 8) / r, 0.5)
for n, printed, what in ((1, 81, "accepted as it comes"), (2, 65, "voted on"), (10, 12, "if they compete as miners do"), (3, 53, "confirmed by a star just as near")):
    show("10", f"cents left of a dollar at the nearest star, {what}", printed, 100 * exp(-r * n * NEAR), 0.5)

print("\n--- Section 11")
show("11", "years until the hundred nearest star systems have all changed a rule: 'more than 60'", 63, 21 + 42, 0)

print("\n--- Section 12")
loss = 0.001                                           # a thousandth of what is in use is lost each year
show("12", "years until the last of Bitcoin's 2.1 quadrillion smallest units is gone", 35_000, log(2.1e15) / loss, 400)
show("App. B", "years after which one more zero makes up for the losses", 2300, log(10) / loss, 5)
show("12", "years until half of it belongs to nobody", 700, log(2) / loss, 10)
show("App. A", "dead money for each unit in use after 1,000 years", 1.7, exp(1) - 1, 0.05)
show("12", "the same after 10,000 years", 22_000, exp(10) - 1, 50)
show("App. A", "digits of the whole, against what is in use, after a million years", 435, ceil(1e6 * loss / log(10)), 0)
show("12", "dead accounts for each live one after 1,000 years, if their number stays the same", 1, loss * 1000, 0)
show("12", "the same after 10,000 years", 10, loss * 10_000, 1e-9)
show("12", "kinds of old locks after a million years, one a century", 10_000, 1e6 / 100, 0)
century = 2 * sinh(50 * loss)                          # what a century loses, against what was in use in its middle
show("App. A", "what was lost in one century, against what was in use in its middle", 0.1, century, 0.0005)
show("12, App. A", "years after which that is worth more than all that is in use: 'some 2,300'", 2300, log(1 / century) / loss, 5)

print("\n--- Appendices")
show("App. A", "of a small keeper's pages on Mars, in vain at the least, in %", 45, 100 * (1 - exp(-2 * 3 / 10)), 0.5)
show("App. A", "and at the most", 99, 100 * (1 - exp(-2 * 22 / 10)), 0.5)
show("App. B", "hours by which two calendars differ, 4.25 light-years apart, at 30 km/s: 'a few'", 4, 30e3 / c * NEAR * 365.25 * 24, 0.5)
show("App. B", "light-years between Procyon and Luyten's Star: 'only about one'", 1, apart(place(7.655, 5.225, 11.46), place(7.4568, 5.2258, 12.35)), 0.15)
show("App. B", "digits in the number of the newest page after a billion years", 14, len(str(int(1e9 * 365.25 * 24 * 6))), 0)

print(f"\n{count} numbers, {bad} that do not match")
raise SystemExit(1 if bad else 0)
