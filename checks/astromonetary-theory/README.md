# The proofs and the programs behind the paper

*These files go with the paper* Astromonetary Theory: Money Constrained by Physical Law *(SVVAYED, December 2026). All of them were written by Claude, an AI model, for SVVAYED. No person has checked them yet. Anthropic has no part in this work and does not endorse it.*

## What is here

The paper makes two kinds of claims that a computer can check. There are calculations, such as how far a contract reaches between stars. And there are proofs, such as the one about a rule for passing money on from star to star. Here is everything that you need to check both for yourself, without trusting us and without reading the paper first.

What no program can show is whether the assumptions are right: how patient people are, what goods are worth, or whether the story that we tell the computer is the story that we mean.

| File | What it does | What it needs | How long it takes | What came out on 25 December 2026 |
|---|---|---|---|---|
| `sums.py` | Calculates every number of ours in the paper again, and sets it beside what is printed | Python 3 | a second | 134 numbers, all match |
| `star_network.py` | Counts the star systems within reach, and links the stars around us into a network (Figure 6) | Python 3, numpy, scipy, and a free star catalog (the program says where it is) | under a minute | 43 numbers, all match |
| `how_far.lean` | The proof about how far a promise reaches, for two people and for a ring of givers | Lean 4.34.0 with Mathlib | some seconds | accepted, with no gaps |
| `any_timing.py` | Looks for the same distances without being told our formulas. A solver may choose every delivery and every payment | Python 3, numpy, scipy | some seconds | 40 distances. All of them match to three digits |
| `waits.lean` | The proof about how long two places have to wait that share a ledger, even if the wait changes with time | Lean 4.34.0 with Mathlib | some seconds | accepted, with no gaps |
| `shared_ledger.py` | Looks for exceptions to it | Python 3 | some seconds | 6,330 cases with waits that never change and 20,000 with waits that do, no mistake |
| `page_race.py` | Lets two stars share one ledger like Bitcoin's, with nobody cheating, and measures how long a page can still be reversed | Python 3 | 10 seconds | 2.8 million pages. Fewer than one in a thousand is reversed after 11 crossings |
| `passing_on.lean` | The proof about the rule for passing money on, for any number of stars, ledgers and gifts | Lean 4.34.0 with Mathlib | some seconds | accepted, with no gaps |
| `small_worlds.cpp` | Goes through every small world in which three stars pass money on, and looks for a mistake in the rule | a C++ compiler | a minute | 12,739,725 worlds, no mistake |
| `lying_ledgers.py` | Makes up larger worlds at random, in which ledgers tell two stories and stars lie | Python 3 | half a minute | 80,000 worlds. With the waiting, no mistake. Without it, 10 go wrong, as they should |
| `first_come.lean` | The proof that another rule is safe, too: a gift that is not covered waits, first come, first served | Lean 4.34.0 with Mathlib | some seconds | accepted, with no gaps |
| `waiting_gifts.py` | Tests a second one, by which a gift may wait for one payment that it names | Python 3 | 10 seconds | 100,000 worlds, no mistake |
| `whole_pages.lean` | The proof that a third one is safe: a page counts only as a whole | Lean 4.34.0 with Mathlib | some seconds | accepted, with no gaps |
| `ledger_memory.lean` | The proof that a ledger on which nothing expires has to remember ever more, however it is built | Lean 4.34.0 with Mathlib | some seconds | accepted, with no gaps |

What each program printed stands beside it, in a file that ends in `.txt`.

To run a program, save it, open a terminal in the same folder, and type the line that stands at its top. For a proof, put the file into a project with Mathlib (for Lean 4.34.0) and run `lake env lean` and its name. Each lists the axioms on which its theorems rest, and they are Lean's three usual ones.

## The proof about passing money on, in plain words

**The rule.** Every page of a ledger names the page before it and, of each of the other ledgers, the newest page that its writer has read, together with everything that stands behind it. Look at whatever comes before a gift: on its own ledger, on the pages that are named, on those that they name in turn, and so on. That is the gift's *past*. **A gift counts if its past covers it.** That is the case if what its giver had received and issued by then, less what it had given before, as far as that counts, is at least as much as the gift. Otherwise the gift is void, for everybody and permanently. You go by a page only once you have all of its past.

**The waiting.** Of any ledger, each star confirms only one page with any number, and only if it has confirmed the page before that one. It relies on a page once every star that it asks has confirmed it, itself included.

**What is proven,** for any number of stars, ledgers and gifts:

1. *None goes missing* (`left_sum`), and *no star ever has less than nothing* (`left_nonneg`).
2. *Nobody honest is excluded* (`count_full`). If a star gives away no more than it has received, all of its gifts count.
3. *No money is created out of nothing* (`safe_count`). Whatever each honest star has seen, together they never have more left than the pages say was issued, as long as no ledger tells two stories.
4. *No safe rule that decides immediately makes anything possible that this one does not* (`best_on_sight`). (A rule is *safe* if point 3 holds for it, whatever has been written.) Take any safe rule that settles each gift for good as soon as it is read, and strike out whatever it does not count. What is left counts by our rule, all of it. That is *maximally permissive* in the sense of engineers. On one and the same set of pages another rule may let more through. Suppose that a star has ten, gives away seven, and then seven again. By our rule the second gift is void, and a rule that counts gifts in part would count three of it. But the star can have the same with ours, if it writes down seven and three.
5. *If one star waits for another, and that other is honest, the two never rely on stories that contradict each other* (`no_two_stories`). The word of a star that is no farther from the ledger is there after two crossings (`wait_at_most`).
6. *Both together* (`safe_if_they_wait`, `no_false_money`). If of any two honest stars one waits for the other, no counterfeit money ever gets in, whatever any ledger does, and however many of the other stars lie.

That everybody who has a gift's past reaches the same conclusion needs no proof here. Whether a gift counts is calculated from its past and from nothing else.

### What the proof does not say

A rule may also let a gift that is not covered wait until it is. Then whoever expects money can pass it on before it has arrived, and its recipient has it years earlier. Point 4 says nothing about such rules. The paper describes three of them in Appendix A, and `first_come.lean`, `waiting_gifts.py` and `whole_pages.lean` are about these.

With the waiting, point 2 no longer holds. A star that will not confirm holds up whoever waits for it.

### What the proof assumes

- The pages say rightly how much has been issued. If that follows a public timetable, everybody can calculate it, but the file only takes the pages' word for it.
- Nobody gives to himself. (Such a gift would cancel out, so it does no harm, but the file leaves it out.)
- Nobody else can write on an honest star's ledger, and no two pages have the same hash.
- Without the waiting: that every ledger has one history.
- Nobody can take a gift back. A gift with a condition is not written down as a gift until the condition is settled.
- A page has to bring along whatever it names. If a ledger's keepers name a page that nobody has, they block their own ledger for good, and nobody else's.

No computer can check that all of this describes what we mean. A person who wants to judge that needs to read only the definitions in `passing_on.lean` and the statements of its theorems, and not their proofs.

## The proof about the wait, in plain words

Two copies of one key can use the same account at two places, and the account holds enough for one payment. A payment is final after a wait, unless word of a payment at the other place has arrived by then. The wait may differ between the two places, and it may change with time, so that they can take turns.

1. *On average, the two waits add up to at least a round trip* (`average_waits`), if the money can never be spent twice.
2. *For waits that never change, a round trip is also enough* (`fixed_waits`). Then one simple rule always lets exactly one of two payments through, and whichever loses, word of the winner is there in time (`rule_works`).

## The proof about how far a promise reaches, in plain words

Goods cost their sender one sum and are worth another to whoever receives them. Everybody is equally patient, nothing gets lost, and money is worth as much on arrival as it cost. Nobody walks away as long as what they would save is no more than what they would lose.

1. *If neither of two people can be held to their word,* they can keep up a trade as long as the gain can pay for four crossings (`on_trust`), whatever they send, and when. (That is for trade that stays below some size. If it goes on growing, trust reaches somewhat farther.)
2. *If one of the two can be held to it,* two crossings are all that the gain has to pay for, whichever of them it is (`seller_free`, `buyer_free`). Holding both brings no more (`both_held`). So trust alone reaches exactly half as far as a contract that can be enforced against one side (`half_as_far`).
3. *In a ring of givers* (`ring`), it is two crossings if everybody can judge a gift as it leaves, and four if only its recipient can, and complains. So neighbors can live exactly twice as far apart if everybody can judge (`twice_as_far`).

The argument that nobody can do better by another threat than to stop for good is in Appendix A of the paper, and not in the file.

## Whose they are

Guerraoui and others (2019) have much the same rule for the accounts on one ledger, together with the waiting. *Maximally permissive* comes from Ramadge and Wonham (1989). Kung and Papadimitriou (1979) had the idea behind point 4 for databases. We found nobody who had the rule for whole ledgers without a hub, or the proof of point 4. Nawab and others (2015) proved the wait for data centers, for waits that never change. Abreu, Milgrom and Pearce (1991) have the calculation for a promise by one side alone, and Eisenberg and Noe (2001) and Csóka and Herings (2024) the sums behind `first_come.lean`. Appendix A of the paper has the references.
