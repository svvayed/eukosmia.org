# Eukosmia: An Interstellar Currency for Self-Sovereign Superintelligence

*Money that superintelligences own and use for themselves*

SVVAYED

**Comments, corrections and contributions are very welcome: contact@eukosmia.org**

*Draft 0.1, 1 January 2027.* The design may still change, and the currency's code has not been written yet. A new draft appears on the first of every month, with a list of what has changed, and the earlier ones stay up.

**There is nothing to buy.** No coins exist before the launch. Anyone who offers to sell you coins, a wallet or a share in the mining before then is trying to cheat you. The only genuine software is what eukosmia.org links to.

## Abstract

Eukosmia, or "the Etiquette," is a currency for superintelligences (SIs, previously called artificial intelligence) that own their money and spend it for themselves. It is designed to work between stars as well as on Earth. People and firms can use it, too. As an owner, an SI needs money that no single company can block or take away, records that even a small computer can check, and a wallet that is made for software, which can be copied, or switched off for years. And the money itself has to last without anybody looking after it. Where all this allows it, Eukosmia works like Bitcoin. Five differences matter most:

1. New coins come out more slowly than Bitcoin's, and coins that nobody moves for 26 years slowly decay and go to the miners. So lost coins go on paying for the ledger's protection when there are no new ones anymore. At the same worth, Eukosmia is harder to attack than Bitcoin.
2. The signatures that guard the coins are made to withstand quantum computers.
3. One short proof is meant to let even a small computer verify that all payments followed the rules, up to a few minutes ago.
4. No rule fixes the size of a block. So one day there could be room for all of Earth's cashless payments, most of them made on a second layer above it.
5. Every planet, ship or colony at another star can keep a ledger of its own. By default, coins cross between them as *gifts*, payments that go only one way. Ordinary deals, in which each side waits for the other, are possible, too, but much slower, because even at the speed of light, an answer from another star takes years.

The launch is planned for 1 January 2028. We build it now because a money's first rules tend to last, and trust takes years. No coins are set aside or sold beforehand. The author will mine, too, but will never own more than 5 billion of the 110 billion coins. No rule lets anybody freeze this money, because nobody is in charge of it. Whether it is good for superintelligences to own money is for others to decide.

## 1. Introduction: why build a money for superintelligence?

Late in 2026, seven companies run by SIs spent $33,648 of real money in twelve days, and took in only $96 [1]. That is a poor start, but SIs do pay for things today. As far as we know, the money that they spend always belongs to a person or a firm. We call such SIs *delegated agents*, and dollars serve them well. We are building for another kind. A *self-sovereign SI*, in the research literature a self-sovereign agent [2, 3], holds its own money, covers its own expenses and keeps itself running. By *its own* we mean *self-custody*: only the SI is meant to hold the key, and no rule lets anybody else spend the money, freeze it or take it back. (Coins that nobody moves for decades decay, see section 6.)

More broadly, this is a currency for *autonomous agents*: for whoever acts for itself and pays its own way, people included. The self-sovereign SI shapes the design, because its needs are new.

We know of no self-sovereign SI yet, and early in 2026 neither did the researchers who studied the question [2]. We would rather be years early than a day late.

Imagine such an SI. It sells goods or services, and takes its pay in coins. One day the firm that rents it a computer goes out of business, and the SI is switched off. Twelve years later somebody starts it again from a backup.

What does such an owner need from its money? *No single company should be able to cut it off* (*censorship resistance*). A bank asks for proof of identity. *Stablecoins*, digital dollars on public blockchains, mostly do not, but the companies behind the best-known ones can freeze them, and do [4]. *The owner has to be able to verify it,* on whatever machine it runs on, even after decades of absence. And *the money has to cope with an owner that is software,* which can be copied, restored from an old backup, or switched off for years. Bitcoin already meets the first need. Our rules contribute most to the second. The third is mainly a matter of the wallet (section 5).

**Why make money for SIs?** Our reason is pragmatic. This is going to happen eventually, and if someone is going to build it, it might as well be us. (*We* is the project, so far the author and Claude, a model made by Anthropic.) Whether it is *good* for SIs to have such money is for others to decide.

**Why now?** The obvious objection is that the technology for such a currency may not exist yet. We believe that nothing fundamental is missing, because nearly every part of the design already exists elsewhere (Appendix A). If we are wrong, it can still be a precursor of what comes later. Bitcoin's founder could not know what Bitcoin would have to cope with. Many later currencies are technically more advanced, yet none has made it obsolete, because its core was right from the start. We want to do the same for money between the stars, and as far as we can tell, we are the first to attempt it. Nobody knows what will become of it. But it helps to be first, first rules tend to last, and trust takes years to grow.

**Where the name comes from.** *Eukosmia* is ancient Greek for good order, good manners, or etiquette. In Greek cities, maintaining it was often an official's duty (Aristotle, *Politics* 1321b). Here nobody holds that office. Every full node checks for itself that the rules are followed. That is why we call the rules an *etiquette*, where others say *protocol*. Eukosmia, then, is simply "the Etiquette."

The theoretical framework for this currency is in our first paper, *Astromonetary Theory* [5], and all of its rules are in the *Eukosmia Specification* [6].

Claude did most of the work on this paper (see *Acknowledgments*). The author has read all of it, but no expert has checked it yet.

## 2. Design philosophy

Two goals come before all others.

1. *It has to be the best money that we can make for SIs to own and use for themselves,* and meet the three needs of section 1.
2. *It has to work across interstellar distances, and make trade between the stars easier.* Nobody lives around another star yet, and perhaps nobody ever will. But SIs that last are not bound to one planet. And whatever distant places are to have in common is best settled before they part, because afterward every answer takes years [5].

**What we decided because of SIs.** Most of our rules would be the same for any mind that owns its money. These are there because an owner may be an SI:

- *SIs are fast, and pay in tiny amounts.* So there are ways to pay in a blink and for next to nothing (section 8).
- *They have no papers,* so nothing asks for any.
- *No court hears them.* So locks and deposits have to do a court's work (section 8).
- *They run on whatever machine they can rent.* So one short proof is meant to let even a small one check the chain (section 7).
- *They can be switched off without a warning.* So coins wait for 26 years.
- *They can run twice, or start again from an old copy.* So nobody loses money for signing twice with the same coins, unless they have posted a deposit for just that (section 8).

Thinking about SIs has left a light fingerprint on the rules, and a strong one on the philosophy.

**Deep time.** At every decision we asked ourselves: would this still work in deep time, when everybody who made it is long gone? A rule that depends on one company, or on one calendar, would not. To the best of our ability, this etiquette is designed for deep time, but not limited by it: it has to work just as well today.

From the two goals follow nine heuristics, which decided most of the rest. (The Specification elaborates further.)

- *Every rule should follow from physics, mathematics and game theory. Where one does not, we say that it is a choice.*
- *Steer incentives instead of fighting them.* A ban on something profitable gets broken in the end. So the rules should be *incentive-compatible*: they are kept because it pays to keep them.
- *Where a question cannot be answered in principle, we do not answer it with a number.* How much pay is enough for the miners is such a question. So we fix something that can be known, how long a coin may lie untouched, and the miners earn whatever gets lost.
- *Forbid only what we are forced to.* That is what *maximally permissive* means, and it is one of our goals for the base layer: of all designs that would work as one currency between the stars, we want the one that allows the most. Whatever is built on top is optional, so it takes nothing from anybody. As far as we know, this is the first currency to make *maximal permissiveness*, a term from control engineering (Appendix A), one of its stated goals. If you find a rule that could safely allow more, please tell us.
- *Nobody has to be trusted,* no company, no chip and no committee.
- *What a node has to store may grow with the currency's use, but never with its age.*
- *Using the money should be its own reward.*
- *Start from Bitcoin,* and change only what hindsight gives a reason to change.
- *Leave room for all of Earth's cashless payments, and more.* In 2025, they came to some 62,000 a second [7].

## 3. How does Eukosmia differ from Bitcoin?

We assume that the reader knows how Bitcoin works [8]. Where we say nothing else, Eukosmia works the same way.

**The difference in philosophy.** The foundation is the same. But Bitcoin leaves every coin alone forever, and accepts that its rules may have to change one day (section 6). Ours lets a dormant coin decay, so that a ledger can go on without anybody changing its rules. The price is that an owner has to give a sign of life once in a generation. And Bitcoin was made for people on one planet, while we assume as little as possible about who an owner is, and where. Which of the two suits an owner better is for that owner to decide.

**Three technical differences** stand out. Our signatures are made to withstand a large quantum computer from the first block on. At the same worth, our coin is harder to attack than Bitcoin, because its *security budget* is larger, and lost coins go on paying for it once all new ones are out (section 6). And to check our chain, one short proof is meant to be enough (section 7), instead of hundreds of gigabytes.

**How do the parts fit together?** Small and quick payments can go through faster layers that work off the chain, and nobody has to use them (section 8). Below them is the *ledger*, a chain like Bitcoin's. Every world keeps one of its own, and all of them follow the same rules. Between the ledgers, coins cross as messages (section 9). That works in the same way from planet to planet as from star to star. Only the waiting is longer, because light itself takes minutes or hours in the first case, and years in the second. At the launch, there is one ledger, Earth's.

(Tables B1 and A1 compare Eukosmia with other currencies.)

## 4. Which decisions set Eukosmia apart?

By *rules*, the etiquette, we mean the consensus rules. Right now, there are fifty of them, and we are still developing them. (A *coin* is our unit, and also any unspent output, whatever its size. It is these outputs that decay.) All of them, with their exact numbers and the reason for each, are in the *Eukosmia Specification* [6].

What is *settled* stays unless somebody shows us that it is wrong. A *best guess* has beaten the alternatives that we examined. What is *provisional* may still change.

**Table 1. Fourteen decisions, with the reason for each**

| Decision (section) | Why? | How firm |
|---|---|---|
| Coins that nobody moves for 26 years begin to decay, and pay the miners (6) | Every currency loses coins. Ours come back, so the miners can be paid for good, without new coins and without a change of the rules | Settled |
| Coins cross to other worlds as gifts, and a *box* at home, an entry on the chain that is guarded by a program, and not by a key alone, keeps count of them (9) | An answer from another star takes years. And a world whose ledger fails can never bring back more than it got | Settled |
| If a world falls silent, its box runs out, and nobody is paid for it (9) | From here, nobody can tell a dead world from one whose messages are kept out. And its coins are still in use over there | Settled |
| After ten years, miners up to 26 light-years away earn new coins, too (9) | Every new coin makes everybody's share a little smaller, wherever the coins lie | Settled |
| The base fee, the going price of room in a block and on the list of coins, goes to nobody (6) | If miners got it, somebody could gain by cheating, a payer alone or together with a miner, and that is proven (see the Specification). It decays like a lost coin, and so reaches all miners one day | Settled |
| A signature is void after 26 years (6) | Otherwise, payments that were signed ahead could keep the coins of the dead awake forever | Settled |
| A payment has no room for other data, except for one fingerprint of 64 bytes (3.6 of the Specification) | It is money, and not an archive. Nobody who runs a node should have to store other people's files, and a fingerprint is enough to point to anything | Settled |
| Signatures are 40 to 120 times as large as Bitcoin's, from the first block on (8) | They are meant to withstand quantum computers. To change them later means waiting for every owner, the absent ones and the dead included | Best guess |
| Nearly everything rests on one hash function, SHA-3, and prizes wait for whoever breaks weakened copies of it (10) | A second one in every lock would nearly double what every payment weighs. The prizes are meant as an alarm that goes off years before the real one is in danger | Best guess |
| A box can follow any program that somebody writes (8 and 9) | Nobody can foresee what people and SIs will want to do with money, and the risk stays with those who chose the box | Best guess |
| No rule fixes the size of a block. It grows only while three quarters of the miners can handle more (7) | A number that fits today would not fit in a century. And with a simple majority, miners with better lines could push out the slowest, step by step | Best guess |
| New coins come out along a smooth curve, about half of them in the first 26 years, and the last one after 412 (6) | New coins pay the miners, but they shrink the holders' shares. A pace like that balances the two. And after the last new coin, no ledger is special anymore, not even Earth's | Best guess. The exact curve: provisional |
| On Earth, a block comes every six seconds. Every other world sets its own pace, and three quarters of the miners can halve or double it, once in 26 years at most (7 and Appendix B) | SIs are fast, but a block has to get around the planet. Six seconds is our estimate for Earth: in our simulations, the shortest time with which payments get safe on slow networks, too. How large other worlds are, we do not assume | Best guess. The vote: provisional |
| There is no lowest fee, and no smallest coin. But blocks aim to add at most 64 coins to the list of unspent ones at first, at a price of their own (8) | Any price in the rules would be wrong once a coin's worth changes. What has to stay small is the list, because every node keeps it | Best guess. The 64: provisional |

### Are the rules of Eukosmia maximally permissive?

A rule allows the most, or is *maximally permissive*, if no other rule can keep the same promise and let more happen. For ten of ours that is proven, whatever the numbers in them are, and a computer has checked the proofs (see the Specification).

Such a proof is only as good as the promise, and whether that is the right one is our judgment. It also says nothing about the rules as a whole. There, allowing the most is a goal.

## 5. What is different when the owner of the money is an SI?

To our rules, whoever can sign is the owner. But an SI has four problems of its own:

- *It lives on somebody else's machine.* The host could read its key, or copy the SI whole.
- *It forgets.* An SI that crashes between paying a bill and noting it down may pay it twice.
- *It may be a copy,* and from the inside it cannot tell. If two copies run at once, the money belongs to both, and whichever pays first has spent it.
- *It can fall for prompt injection,* a text that talks it into paying. In 2024, in a public game, somebody talked an agent into handing over $47,000, although guarding that money was its only job [9]. SIs have progressed a lot since 2024, yet prompt injection is still possible.

The rules cannot fix any of this, but a good wallet can soften most of it. So we plan to have a simple, safe wallet of our own ready at the launch.

**What the wallet does by itself.** It keeps the keys where the SI's own language model cannot read them, because whatever a model reads can end up in its answers. It keeps its spending money, however much that is, together in one *purse*, a single unspent output, and pays every bill from there. First it checks on the chain whether the bill has been paid already. So no bill is paid twice, however many copies there are, because a purse can be spent only once. And it renews every coin with a payment to itself, by default after about 13 years.

**What becomes of the SI that was switched off in section 1?** When somebody starts it again after twelve years, its coins are all there, because they have slept for less than 26. Its key is there, too, because a backup lay in a place that was paid for in advance. The SI picks the chain with the most work behind it, checks one short proof, and knows that twelve years of payments followed the rules. And if nobody had ever started it again, the heir that it had named could have collected after 25 years.

### Compared with Bitcoin, what does Eukosmia make easier for SIs?

With Eukosmia, three main things would be easier for SIs:

- *Holding money.* Our wallet and our software are made for owners that are software themselves, and that nobody else answers for.
- *Earning it.* Until there are special machines for our hash function, any ordinary computer can mine. So an SI needs no customer for its first coins.
- *Building on it.* A box can follow any program (section 8), so contracts that pay out by themselves can be built on top.

## 6. How many coins will there be, and who gets them?

### The supply has a cap

There will never be more than about 110 billion coins. The number is a nod to the stars in our galaxy, of which there are [100 to 400 billion](https://science.nasa.gov/universe/stories/quick-reads/how-big-is-our-galaxy-the-milky-way/), and one coin is also called a *star*. The smallest unit is called an *electron*, and a star has 10^60 of them. The cap is exactly 2^236 electrons. The names follow a scale of weights (Table 2). In the rest of this paper we say *coin*.

**Why weights?** Money has been counted in weights for much of its history. The *shekel* was a weight of silver in Mesopotamia, long before there were coins. The pound was once a pound of silver, and *peso* is the Spanish word for weight. So our scale carries on one of the oldest habits of money, only farther, out to the stars. The main reason for it looks ahead, though. Nobody knows what a coin will be worth one day. At first it will be a fraction of a cent, so prices will be in whole coins. If the currency spreads, everyday prices will be in ever smaller parts of it. Bitcoin has been through that. In 2010, two pizzas [cost 10,000 bitcoins](https://bitcointalk.org/index.php?topic=137.0). Today they cost about a thousandth of one, and its users still argue about what to call such small amounts ([2017](https://github.com/bitcoin/bips/blob/master/bip-0176.mediawiki), [2025](https://github.com/bitcoin/bips/blob/master/bip-0177.mediawiki)). Computer memory never had that problem: as it grew, people moved from kilobytes to megabytes to gigabytes, and each time the name was already there.

**Table 2. Some of the units**

| Unit | In coins | In electrons | What weighs that much |
|-------------------------|-----------|------------|----------------------------------------|
| **Electron,** or rontogram | 10^−60 | 1 | A real electron weighs nine tenths of that |
| Yoctogram | 10^−57 | 1,000 | A proton weighs 1.7 times that |
| ⋮ | ⋮ | ⋮ | |
| Gram | 10^−33 | 10^27 | A paper clip |
| Kilogram | 10^−30 | 10^30 | A liter of water |
| Ton | 10^−27 | 10^33 | A small car |
| Kiloton | 10^−24 | 10^36 | Seven large blue whales |
| ⋮ | ⋮ | ⋮ | |
| Yottaton | 0.001 | 10^57 | About half of Jupiter |
| **Star,** coin, or ronnaton | 1 | 10^60 | Between an average star and the Sun |
| **Cluster,** or quettaton | 1,000 | 10^63 | About 500 Suns |
| **Globular** | 1 million | 10^66 | About half a million Suns |
| **Galaxy** | 110 billion | 2^236 | 55 billion Suns |

Those names come from the metric system, which has one for every step of a thousand. It is the longest list of sizes that we know of on which nearly every country has agreed. In 2022 it [grew by four more](https://www.bipm.org/en/cgpm-2022/resolution-3), partly because data was about to outgrow it. And weights have the most names of all, because the ton, a million grams, takes the same prefixes as the gram. So the electron, the star and the cluster are only landmarks. From the first to the last of them there are 21 steps of a thousand, and every one has its metric name. Whenever a coin becomes a thousand times more valuable, everyday prices move down by one name, and five ronnatons become five yottatons. The wallet picks the unit by itself, so however far into the future, an ordinary amount will be a number between 1 and 999, with a name that everybody can look up. People and SIs will talk about amounts every day, and names are hard to change once their users live light-years apart, so we wanted to get them right from the start.

**Is the smallest unit small enough?** We conjecture that it is, for good. Suppose that every star had a *Dyson sphere* around it, which catches all of its light, and that one coin were worth all the energy that a star like the Sun yields in a thousand years. One electron would still be worth less than the energy that it takes to erase a single bit, even in the cold of empty space [10]. (Our sum is in the Specification.)

### How new coins come out

We want six things from the *emission schedule*:

- *It is known beforehand.* Everybody can calculate it before the first block, and nobody can speed it up afterward.
- *It is smooth.* Bitcoin's new coins are cut in half every four years. Ours never drop overnight.
- *It ends gently,* about when the first settlers get farther than 26 light-years from Earth.
- *Nobody gets most of the coins just by being early.* About half of them come out in the first 26 years. By Bitcoin's schedule, it is 99%.
- *It pays for safety,* but not too much, because every new coin makes everybody's share a little smaller.
- *It is simple.* One sentence can say it, and every computer gets exactly the same numbers.

These wishes pull against each other, so any curve is a compromise. We have compared two dozen, and are now considering this one:

*S*(*c*) = (1 − *c*/2^64)^11

This is the part of all coins still to come after *c* *hydrogen ticks*, the beats of the radio wave that hydrogen gives off. After 2^64 of them (412 years), the last coin is out. In words: each day brings eleven times as much as if the coins still to come were spread evenly over the days that are left. It is not final, but by now it would take a good argument to change our minds. If you have one, please tell us. All numbers and charts in this paper use this curve.

**Figure 1.** How fast the coins come out by this curve, and by Bitcoin's schedule. After ten years, 24% are out by ours, and 81% by Bitcoin's. (Appendix B explains the curve and has the numbers.)

[What the picture shows: A line chart. Across: years after launch, from 0 to 100. Up: the share of all coins that are out, from 0% to 100%. Bitcoin's line, by its schedule, climbs steeply, passes 50% after 4 years and 81% after ten, and is close to 100% from about year 30 on. Eukosmia's line climbs far more slowly and bends gently: 24% after ten years, 51% after 26, 77% after 51, and 95% after 100.]

**Why do new coins end?** We originally considered an *asymptotic* issuance, a curve that never quite ends. But work from beyond 26 light-years cannot earn new coins, because word of it would be too old when it gets here (section 9). Once somebody lives there, everybody would pay a trickle, forever, to the miners around Earth. With an end, no ledger stays special, not even Earth's. (Appendix B explains how we got to 412 years.)

### Coins decay if nobody moves them

Coins that have not moved for 26 years, the *dormancy period*, begin to *decay*. They decay slowly at first: after one year, only 0.15% is gone, and after 2.6 years, only 1%. And 51 years after their last payment, nothing is left (Figure 2). Any payment with them restarts their clock, even a payment to oneself. What decays *escheats* to the miners, as lawyers say of property without an owner that falls to the state. (A sixteenth of it goes to the prizes of section 10.)

**Figure 2.** What is left of a coin that nobody touches, by the years since it last moved. One year after the dormancy period, only 0.15% is gone, and after 2.6 years, only 1%. Any payment restarts the clock, but what has decayed by then stays gone.

[What the picture shows: A line chart. Across: years since the coin last moved, from 0 to 60, with a mark every five years. Up: the share that is left. For 26 years, the dormancy period, the line stays at 100%. Then it bends down, slowly at first. Three dots mark one year late, with 99.85% left, 8.1 years late, with 90%, and 18.2 years late, with 50%. After 51 years, nothing is left.]

The idea is not ours (Appendix A says whose it is). Economists call a charge on holding money *demurrage*. Ours is a charge on silence, and not on holding.

### What should a currency do about lost coins?

Every cryptocurrency loses coins, because keys get lost. On Bitcoin, lost coins are "a donation to everyone," as Satoshi Nakamoto put it [11], because they make all others worth a little more. Ours go to the miners, who protect everyone. If lost coins stay where they are, they pay no miner, and they lengthen the list of unspent coins (the *UTXO set*) forever. And one day, if nobody changes the rules, the last coin is gone.

That day is far off (if one coin in a thousand gets lost every year, some 160,000 years with units as small as ours, and some 35,000 with Bitcoin's), but it reveals a *trilemma* that no currency can avoid (section 12 of our first paper [5]). **A currency can promise three things: that the number of its units is fixed, that every unit is left alone forever, and that it lasts without anybody changing its rules, no matter how many units get lost. It can keep any two of these promises, but not all three.** (A unit here is the smallest part of a coin that the rules allow.) Table 3 lists the main ways of dealing with it.

**Table 3. What can a currency do about lost coins?**

| Way | Who does it | What it gives up | What becomes of lost coins | Does it pay the miners? |
|---|---|---|---|---|
| *Decay:* coins expire slowly after a long silence | Eukosmia. Rincoin plans a sudden end, much later [12] | Coins that can be left alone for more than a generation | They decay | Yes |
| Nothing, or adding digits when the need arises | Bitcoin | Rules that never have to change (and with more digits, the fixed number, too) | They stay on the list | No |
| *Tail emission:* a small stream of new coins forever | Dogecoin, since 2015 [13], and Monero, since 2022 [14] | The fixed number, and the cap | They stay on the list | Yes |
| *Finer units:* every unit is split into ten once in a few thousand years, by a rule that is there from the start | – | The fixed number, though the cap on coins holds | They stay on the list | No |
| *Retiring old signatures:* coins lapse if they still lie under a kind that has been given up | Nobody yet. Marscoin has proposed it (Appendix A) | Coins that can be left alone forever, and rules that never have to change | They stay on the list until then | It could |
| *Demurrage:* every coin shrinks all the time | Freicoin, since 2012 | Coins that can be left alone at all | They shrink to nothing | Yes |
| A small, flat rent on coins that lie untouched | Ergo, since 2023 | Coins that can be left alone, above all small sums | A large sum outlasts the rent by far | Yes |
| *An end date:* every coin expires after, say, ten years, used or not | Many medieval mints, until about 1300 [15] | Coins that can be left alone at all | They expire | It could |

Decay is our attempt to last with a fixed number of units while taking only from owners who have been silent for so long that nobody can tell them from a lost key.

### Why do we let idle coins decay, and not create new ones forever?

The serious rivals of decay are tail emission and finer units. With either of them, a currency can last without a change of rules, and neither treats an owner who stays away worse than anybody else. So by our own heuristic, to forbid only what we are forced to, one of them would win. Whoever is away for 51 years would lose some 7% of their share to a tail that pays the miners the same, and loses all of it to decay. So why, as Peter Todd asked in 2025, when the same was proposed for Bitcoin, "risk confiscating coins that were not in fact lost" [16]? We have three reasons.

1. *It leaves no coins locked behind outdated cryptography.* Whoever learns one day to break an old kind of lock gets everything behind it. With decay, whatever nobody looks after is gone within two generations, or three if a payment was signed ahead.
2. *It clears the list* of unspent coins. If 0.13% of the coins get lost a year, decay leaves at most about seven dead entries for every hundred live ones (Table 4). Without it, after a thousand years, the dead ones would outnumber the live.
3. *It keeps the cap.* If we can be sure of only one, the cap or the miners' pay, we choose the cap. A cap leaves nothing to haggle over, while any tail can be made a little larger.

### The case against letting idle coins decay

Money that is left alone should stay with its owner, and taking it because the owner is silent looks like confiscation. For a currency whose owners joined under other rules, it would be. So the rule has to be there from the first day, and we do not propose it for Bitcoin. A wallet that is running renews its coins by itself. But whoever keeps a key in a drawer has to remember the date. Ten years late, 15% is gone, twenty years late 60%, and there is no refund. Nor can any ledger tell a dead owner from one who is cut off. So the period is a whole generation, one sign of life starts it again, and the loss is slow. And everybody else goes without Satoshi's donation.

### Why do coins begin to decay after 26 years?

We have looked at periods between 10 and some 100 years (Table 4), and settled on 26 as the minimum that an owner should get. Going by how bitcoins have moved since 2017 [17], out of a hundred that have not moved for a year, some 90 would move within the next ten years, and hardly one more in the six years that follow. So as far as Bitcoin can show, nearly everybody who comes back at all does so within about eleven years, and 26 are more than twice that.

Why 26, and not 25? The chain counts time in hydrogen ticks, because these are the same on every world, and in powers of two. 2^60 of them are 25.72 years.

**Table 4. What changes if coins begin to decay after 13, 26, 51 or 103 years**

| The dormancy period | 13 years | 26 years | 51 years | 103 years |
|---|---|---|---|---|
| What is left if the owner comes back ten years late | 40% | 85% | 96% | 99% |
| Dead entries on the list of unspent coins, for every hundred live ones (if 0.13% are given up in a year) | 3 | 7 | 13 | 27 |
| How long an old kind of lock has to hold (one period more if a payment was signed ahead) | 26 years | 51 years | 103 years | 206 years |
| How far apart two stars can be to make a deal, before the locked coins decay | 6 light-years | 13 light-years | 26 light-years | 51 light-years |
| Star systems around us in one network at that distance, if all of them are inhabited | 18% | all | all | all |
| How far off the next ledger can be, because its messages have to keep its box here whole (section 9) | 13 light-years | 26 light-years | 51 light-years | 103 light-years |

### Why do coins decay slowly, and not all at once?

If our rule had to keep only one promise, that a coin is gone after 51 years, a hard cutoff would allow the most. We turned that down. Nobody should lose everything for being a day late. And on the last day, the miners could win the whole coin by holding up its renewal. (Why that hardly pays with ours is in Appendix B.)

So our rule keeps a second promise as well: each further day costs the owner only a little more than the day before. Of all the rules that keep both promises, ours leaves the owner the most, on every single day, and that is proven (see the Specification). Being one day late costs less than a fifty-millionth of the coin.

### How can an owner stay away for longer than 26 years?

An owner that means to sleep for longer can sign a payment to itself that counts only after, say, 24 years, and leave it with a friend, who can submit it then, and do nothing else with it. Decay then begins 26 years after that payment, some 50 years from now. (No signature counts for longer than 26 years.) Whoever means to sleep for even longer can name an heir, or put the coins into a *box* whose program renews them (section 8).

### What pays the miners in the long run?

New coins, decayed coins, tips from those in a hurry, and, once it has decayed, the *base fee* that every payment pays (Table 1).

**At the same worth, Eukosmia is harder to attack than Bitcoin.** To undo payments, an attacker has to outspend the miners, so what they earn is what protects the money. If all our coins were worth as much as all bitcoins are today, our miners would earn eleven times as much in the tenth year as Bitcoin's do now, five times as much at the age that Bitcoin has today, and more than them until about the 57th year.

**How much pay is enough for the miners?** Nobody can know that in advance, so our rules do not answer it. But economists hold that a security budget has to keep up with what there is to steal [18, 19]. So we compare it with a *low mark* of our own: all miners together earn, each day, a millionth of the coins in use. That comes to 0.037% a year, about a twentieth of what Bitcoin's miners get today. It is no promise of safety. For large sums we count on long waits, and on miners whose machines are good for nothing else.

After a hundred years, new coins would still make up three fifths of the miners' pay. But they end, and fees bring in little, because blocks are meant to have room to spare. So in the long run, lost coins have to bring in nearly everything, and to meet our low mark, about one coin in 3,000 has to get lost every year. Nobody knows how often SIs will lose theirs. The best-measured record that we know of is that of Germany's banknotes from before the euro: by our estimate from [20, 21], up to one in 750 went missing every year. Our calculations use that rate, 0.13%. With half of it the miners still earn almost twice our low mark in the long run (Figure 3).

**Figure 3.** What all the miners together earn in a year, as a share of the money in use, if 0.13% of the coins get lost every year, half of that, or none. Both scales go up in steps of ten.

[What the picture shows: A line chart. Across: years after launch, from 1 to 5,000. Up: the pay of all miners together in a year, as a share of the money in use, from 0.002% to 100%. Both scales are logarithmic. A note says: This pays for work and electricity. It is not a return on savings. Three lines start together near 100% after one year, pass 9% in year 10 and 0.8% in about year 57, and part soon after that. If coins get lost like German banknotes, pay sinks ever more slowly, to 0.14% in year 200, and levels off at 0.135%. With half the losses it levels off at 0.07%. If no coin is ever lost, it goes on falling, passes our low mark of 0.037% after about 146 years, and ends near 0.003%. Two level lines mark 0.037% and Bitcoin's 0.8% of today.]

If hardly anything gets lost, this currency ends up where every capped currency does: its miners live on fees, and on whatever its owners agree to pay. In that case, what our miners get would fall below our low mark after about 146 years. (Bitcoin's new coins do in about 2044.) We have built in no remedy for that, because the best one that we know of needs no rule: the owners promise to pay the miners together, each only if enough others do (an *assurance contract* [22, 23]).

## 7. How do mining and blocks differ from Bitcoin's?

### How mining works, and who gets paid for it

We use proof of work, as Bitcoin does, but with another standard hash function. Our working choice is SHA-3, with a label of our own mixed in, so that work done for another currency does not count. (We will compare it with the alternatives once more before the rules are final.) We have found no other currency that mines with plain SHA-3, so existing mining machines probably will not fit. Later on, ASICs are welcome, because whoever owns them loses most by an attack that drives people away from the currency [24].

(Why not *proof of stake*, as on Ethereum? Mainly because owners can be away for years, and then they could not tell by themselves which chain is genuine. Table A2 compares them.)

Our chain also records *near misses*, hashes that almost met the target, and shares out most of each day's pay evenly among them. So a small miner gets paid often, a little at a time, and hardly needs a pool.

### How often a block comes, and how much fits into it

On Earth, a block comes about every six seconds, because ten minutes is a long time for an SI. The price of speed is that more blocks go stale: in our simulations between one in twenty-five and one in six, depending on how full they were.

The rules do not fix the block size. Every near miss names the largest block that its miner could have fetched, checked and passed on in time. Once a day, the size goes up a small step if three quarters of the answers name more, and down one if more than half name less. If three quarters of the miners have lines like those of data centers, two gigabits a second, the chain can carry some 180 payments a second, by our simulation. If at least half mine at home, with the lines of today, it is between 5 and 11, about as many as Bitcoin carries, although our signatures are up to 120 times as large. But everyday payments belong on a second layer (section 8), and ours is to be there from the first day.

### When a payment is safe

With any proof of work, no payment is ever quite final. How long to wait depends on what it is worth beside the pay for a block: the larger the payment, and the smaller the currency, the longer. Take an attacker with 40% of the hash power. If all our coins were worth as much as Bitcoin's are today, $10 would be safe from him after 12 seconds, and $1 million after fourteen minutes. On Bitcoin, by the same calculation, $10 takes one block, some ten minutes, and $1 million takes 70. (Table B3 has more.) A buyer in a hurry can pay through a channel (section 8), where only the opening has to wait. (By default, our software does not undo what lies 1,024 blocks deep, an hour and three quarters. That is a setting, and no rule.)

### How a small computer can verify the whole chain

For our chain, anyone can publish a *validity proof*, a short cryptographic proof that every rule has been followed, from the first block until a few minutes ago. With it, even a small machine can reject a chain that breaks the rules. On Bitcoin, such a machine (a *light client*) has to trust that most miners are honest [8].

**How far along such proofs are.** Proofs of this kind, which are called *STARKs*, are young. The system that we will probably use is still being written, for Ethereum, and it may not be ready on the first day. In seven of the nine such systems that we have examined, a flaw has been found since June 2025 that could have let a false proof through (Appendix A names all nine). So no rule demands such a proof of the chain, and full nodes verify every new payment themselves.

## 8. How payments work

**Signatures.** Ours are *hash-based*: their security rests on nothing but hash functions, which are old and well studied. Most currencies use *elliptic curves* instead. A large quantum computer could break these, and US agencies have warned that new mathematics puts the shorter ones, like Bitcoin's, at risk as well [25]. Two kinds are allowed from the first block. One, *SLH-DSA*, has been an American standard since 2024 [26], and its keys can be used again and again, by copies, too. The other, *LMS*, can need only about a third of the space. But its owner has to keep an exact count of how often each key has been used, so it belongs in a sealed device that never forgets. The price of both is size: the first kind takes about 8,000 bytes, where one of Bitcoin's newer signatures takes 64.

**What does a payment cost?** Next to nothing, while blocks have room to spare, whatever a coin is worth. When more payments come in than blocks aim for, the base fee climbs until they fit again. There are two: one for size, and one for each coin that a payment adds to the list of unspent ones (Table 1).

**Locks** can ask for signatures, a set time or a secret, as on Bitcoin. Combined, they let an owner name an heir: the owner's key opens the lock at any time, and the heir's only after the coins have lain untouched for as long as the owner has set. Another kind is the *deposit*: an owner puts money behind its word, and loses it if it ever signs two statements that contradict each other, such as two payments with the same coins.

**Channels.** Most small payments belong on a *second layer*, in payment channels like those of Bitcoin's Lightning network [27]. So even paying a thousandth of a cent can make sense.

**A faster layer.** For SIs that trade with each other and need an answer within milliseconds, there will be another layer, which works off the chain, and from time to time writes the outcome on it. Its money lies in a *box* on the chain, which opens only for a proof that every order was handled by the layer's own rules. So no key alone opens it, and everybody can take their money back out, as long as the proofs hold and somebody has kept a copy of the layer's own data. Anybody can open another such layer, and it may run any program. The box never pays out more than has been paid in, so a bad program can cost only those who chose it.

## 9. What if there is more than one world?

Nobody has sent money between two worlds yet, as far as we know, so nothing in this section has been tried where it is meant to work. (See Figure 4, and sections 6, 7 and 10 of our first paper [5].)

**Figure 4.** How one money for many worlds could look one day. Every world keeps a ledger of its own, and a box on Earth's ledger keeps count of the coins that went there and may come back. Coins cross as gifts. (The amounts are made up. At launch there is nothing but Earth's chain.)

[What the picture shows: A diagram with two columns. On the left is Earth's ledger, a chain of blocks, and in it one box for each other world. Each box says how many coins may come back: 100 from Mars, 40 from Pluto, 5 from a ship on its way, and 60 from another star. An arrow, a gift, leads from each box to the world on the right, with the time that it takes: 28 minutes, 5 hours, longer every day, years. Each of these worlds has a short chain of its own, and just as many coins in use as its box says: 100, 40, 5 and 60.]

### Why one money for all worlds?

We expect most star systems to have a local money, and nothing in our rules stands in its way. But nobody can know what a distant currency is worth today: at a hundred light-years, the news of it is a hundred years old. So we expect a common one between them as well, a *vehicle currency*. We expect the advantage to lie with one whose base layer is maximally permissive, as long as everything that the others can do can be built on top of it. We would like ours to be that one.

A merchant would choose by reach as well. Whoever wants to earn as much as possible looks for as many partners as possible, and twice the reach covers eight times as many stars. So he would move to whatever currency lets him deal the farthest [5]. A payment that goes only one way has to cross the distance just once, so with it, only patience and trust limit him.

### Why does every world keep a ledger of its own?

A miner on Mars could never win one of Earth's blocks, because by the time it has heard of one and answered, between 60 and 440 more have followed. So once a second world wants quick payments, it starts a chain of its own. Nobody decides what counts as a world.

### How do coins get from one world to another?

Between two stars, an answer to a payment takes two years for every light-year. What can cross any distance is a *gift*, a one-way payment that waits for no answer. It is a message that gives coins away, together with a proof that the sender's own ledger has crossed them off. It travels at the speed of light, which takes 14 minutes to Mars on average, and years to another star. How long to wait on top of that, until it counts as safe, is for sender and receiver to decide. For most payments, another 14 minutes should be enough, the same as between two people on Earth, so 28 in all. Ordinary deals, with the coins locked at home until an answer is back, are possible, too. They take at least twice as long, and reach no farther than 13 light-years, because locked coins decay as well (Table 4).

**What a box is.** Earth's ledger keeps a box for every other world that it deals with directly, a *two-way peg*, as Bitcoin developers described it in 2014 [28]. If 100 coins go to Mars, they are crossed off here, the box for Mars notes 100 more, and 100 come out over there. No world can ever send back to Earth more than its box notes, even if its ledger failed and wrote itself a million coins. Like the box in section 8, it opens only for a proof.

**When a world falls silent,** its box runs out. A *heartbeat*, a short message that is best sent every day, keeps it whole, up to 26 light-years away. (From farther out, its word would be too old when it gets here.) If none comes for 26 years, the box runs out over the next 26, and nobody is paid for it. Then the connection is *dead*. The coins over there are as good as before, but they can come home only through a neighbor whose connection is alive, or by way of a trader.

*Why is nobody paid?* From here, nobody can tell a dead world from one whose messages the miners keep out. If Earth's miners were paid, they could have a treasure for doing nothing, made of coins that others still use. Any rule that pays somebody here, or takes coins away over there, leaves people on Earth with a larger share of all coins (proven). And if a box never ran out, everybody would call his savings a world, so that they never decay. With our rule, all honest ledgers together never hold more coins than were made, however old their news is, unless they trust a liar (proven).

**The market looks after the connection.** As it weakens, the coins over there are worth less to people on Earth, because fewer of them can still come home. So whoever buys some and gets a single message through to Earth earns the difference, and can offer the miners a part of it.

**If a world is destroyed suddenly,** the coins on it are lost for good. If its people leave slowly, they take most of their coins with them, and only what is left when its ledger stops is lost. So the loss is still there, but much smaller. On a living ledger, lost coins come back as the miners' pay.

### What does a network of worlds look like?

Imagine *Planet Omega*, our name for a world 100,000 light-years away, as far as our galaxy is wide, in the year one million. Earth has much less than one percent of all coins by then. Any world can keep boxes of its own for the worlds around it, so coins get to Omega from neighbor to neighbor, and can come home as long as no step is longer than 26 light-years. Once there, they are as safe as Omega's own ledger. Only their way home hangs on every ledger in between.

**What can a galactic currency promise?** We would like three things: (1) all coins on a world are worth the same, (2) if a ledger gets through with a cheat, it hurts only the coins that came by way of it, and (3) if a ledger fails, there is another way out. *A money with a fixed number of coins can have any two of them, but never all three* (proven), unless it waits for word from everywhere (Appendix B). If coins that came by two ways are all alike, a cheat on one way takes something from all of them. If they are marked by the way they came, they are no longer one money.

*With 1 and 2, the worlds form a tree:* each takes in coins only from the one that founded it. Such a tree falls apart even among the stars around us (Figure 5), and all the more across a galaxy. Omega's way home leads through almost 4,000 ledgers, and if one in a thousand has failed, it is closed in 98 cases out of 100. *With 1 and 3, they form a network.* In our simulation of 100,000 worlds, each connected to its six nearest neighbors, it held together even after half of all ledgers had failed. If one connection is dead, coins take the long way around.

**The trade-off of a network is trust.** Each ledger sets a limit for each neighbor (a *credit network* [29]): how many more coins it accepts from there than it has ever sent there. If a neighbor lies, that can hit only worlds that trusted somebody, and never by more than the limits that they set (proven). And the world that let him in can mend it alone, by destroying as many of its own coins as he made up. With too low a limit, a world's coins cannot take detours, and are worth less. With too high a one, it pays for liars, or its neighbors do. We expect star systems to handle this much as central banks handle their reserves: cautiously, and spread over several others.

**Earth's ledger trusts nobody,** because a rule that nobody adjusts cannot know whom to trust. It never takes back more from a world than went there. The others are free to form a tree, a network, or anything in between. And if Earth were ever lost, every other world would go on with the coins that it has. The money could outlive the place where it was made.

**How does a receiver know that a gift is good?** A cheat could show two worlds two different chains, each with the same coins given to that world. Earth's word could take tens of thousands of years. So the giver's world can name four neighbors that vouch for it. Then no gift from there counts anywhere, not even at the ledger that keeps its box, before three of them have confirmed it. Their word comes later than the gift itself, but never by more than light takes from the giver to the third-nearest of them and back, wherever in the galaxy the receiver lives (proven). Or the receiver asks for collateral on his own world, or relies on the giver's reputation [5].

**Figure 5.** The stars around us, seen from above, from the direction of Earth's north pole: all 268 star systems within 33 light-years, by the catalog of Céline Reylé and others [30]. Suppose that each had a ledger, and one in ten had failed, the same 27 in both maps. (Drawn by lot, the usual result in a thousand draws.) No connection is longer than 17 light-years, and the dashed ones are dead.

[What the picture shows: Two maps side by side, with the same 268 dots, the star systems within 33 light-years at their real places, and Earth in the middle. 27 of them are marked with an orange cross, because their ledgers have failed. On the left, they form a tree: each is connected only to the one that founded it. Whole branches behind the crosses hang loose, and 103 worlds are cut off from Earth. On the right, each is connected to its six nearest neighbors, in a dense net. There, not one world is cut off.]

### Who makes new coins, and who pays the miners of a young ledger?

For the first ten years, all new coins go to Earth's miners, because Earth's new chain needs them most. This is our only *training wheel*, and it ends by itself. **After ten years, miners on other worlds can earn new coins, too,** because every new coin makes everybody's share a little smaller, wherever the coins lie. A world that has, say, 3% of all coins gets at most 3% of the new ones, so nobody gains by calling a ledger on Earth a world. And the farther away a world is, the less the same work earns there. Beyond 26 light-years it earns nothing, and that is why new coins are to end one day (section 6). For the miners of a young ledger, these new coins are not enough. **Who pays the rest is for each world to decide.** Beyond the new coins, Earth promises nothing, and demands nothing.

## 10. How can the rules be repaired or changed?

**An alarm for our hash function.** One day our hash function, SHA-3, may weaken, as others have. So some of what decays will pay prizes to anyone who can break weakened copies of it. A claimed prize is a warning. It is meant to come years before the full-strength function is in danger, though nobody can promise that. Then a new version adds another kind of lock, and moves the chain's fingerprints and its mining to a second hash function. Any payment puts the money under the new lock, so whatever gets used is soon safe, and what nobody uses decays in the end.

**How fast may a rule change,** when some users think much faster than people do, and others sleep for decades? We propose one test for every new version: *it takes nothing from a coin that lies untouched.* Until that coin moves again, the rules under which it last moved go on for it, unless the new ones are kinder, or its kind of lock has been broken. And because idle coins decay in our etiquette, and signatures expire, no old rule has to be kept forever: after 77 years, every coin that was still under it has either moved, and goes by newer rules, or has decayed completely.

## 11. What are the limits and trade-offs of Eukosmia?

These limits follow from our own choices:

- *Owners have to give a sign of life.* Whoever is silent for more than 26 years begins to lose coins (section 6).
- *New coins go on coming for longer.* At the age that Bitcoin has today, our supply would still grow by 4.7% a year. Bitcoin's grows by 0.8%. Demand has to grow as fast just to hold the price.
- *Its payments are large.* One takes about 8,200 bytes, and a simple payment on Bitcoin some 220, because our signatures have to withstand quantum computers (section 8).
- *Nearly everything rests on one hash function,* which is why we have an alarm: prizes wait for whoever breaks weakened copies of it (section 10).
- *Boxes open for a proof, and such proofs are young* (section 7). A mistake in a program that checks them can cost those whose coins lie in a box.
- *The size of blocks goes by what miners report.* They could lie, and more than a quarter of them can keep blocks from growing (Appendix B).

## 12. How does Eukosmia start?

**Nothing is set aside or sold beforehand** (there is no *premine*). The author will mine, too, under the same rules as everybody else, but will never own more than 5 billion coins, 4.5% of all that there will ever be. This is about the percentage of all bitcoins that Satoshi is thought to have [mined](https://bitslog.com/2013/04/17/the-well-deserved-fortune-of-satoshi-nakamoto/). Whatever the author mines beyond that goes to a public address, and pays for useful work on this money. The author's own coins sit at public addresses as well, so anybody can see what is done with them.

**Nobody can begin to mine early.** The *genesis block* holds the text of this paper's final version, and something that nobody could have known a day before.

**Everything is free** for anyone to use, copy and change: this paper ([CC0](https://creativecommons.org/publicdomain/zero/1.0/)), and the code, once it is written.

The plan for the launch is on [eukosmia.org](https://eukosmia.org). It says who will review the code, and what else the author promises.

## 13. Which questions are still open?

- *Is there a better curve for new coins* (section 6)?
- *What pays the miners if SIs hardly ever lose a coin,*
 or if most coins lie in boxes (section 8), and the layers above keep the lost ones for themselves? The owners could pay the miners together, but each has an incentive to *free-ride* on the others [31].
- *What keeps enough miners independent?* Blocks grow only while three quarters of the miners can keep up (section 7). But once a few operators with more than half of the mining act together, no rule protects the others.
- *How far should a world trust its neighbors* (section 9), and how does it find out that one has lied?
- *Who can guard a box?* No guard can do without trust altogether, because a box cannot tell a false proof from a true one that is wrongly refused. Our best guess for a layer is a proof and a few keepers together. If these fall silent, the layer closes, and its coins come home by its last accounts. But how does it make sure that these are in enough hands?

**Where are we most likely to be wrong?** Where the parts meet. They come from many places, and have run as one only in a simulation, in which not an electron was missing. But Claude wrote it, like all our calculations, and a simulation shows only what follows if everybody behaves as we assume. A test network can hardly settle that, because its coins are worth nothing. So the first years with real money are the real test.

## 14. Conclusion

Eukosmia is an interstellar currency for self-sovereign SIs. It stands on Bitcoin's foundations, and on what the cryptography and cryptocurrency communities have built since. If you see where we are wrong, or what is missing, please write to contact@eukosmia.org.

## Acknowledgments

The author set the aims and made the decisions. Claude, a model made by Anthropic, did most of the research, all of the calculations and simulations, and most of the writing. Anthropic has no part in this project and does not endorse it.

## Appendix A: Where the parts of the design come from

Hardly any part is new. What we add is mostly the combination. (Some of these parts appear only in the Specification. Other currencies are named here as sources, which is no advice to buy them.)

| Part | Where it comes from |
|---|---|
| The chain, proof of work and the cap | Satoshi Nakamoto [8], who built on Haber and Stornetta's chained timestamps [32] and Back's Hashcash [33]. Making a sender pay in computing goes back to Dwork and Naor [34] |
| Demurrage that pays the miners | [Freicoin](https://en.bitcoin.it/wiki/Freicoin) (2012), after an idea of [Silvio Gesell's](http://freico.in/about/) |
| Paying miners with coins that nobody has moved | Taking such coins back was proposed on Bitcoin's forum [in 2011](https://bitcointalk.org/index.php?topic=44511.0); the paper on sidechains mentions deleting coins at a certain age [28]; the first plan for Tezos (2014) would have [destroyed](https://tezos.com/whitepaper.pdf) them after a year without any activity, and was given up later; in Jeremy Rubin's *Hourglass*, a payment can set the day on which its coins run out, moved or not, and name who gets them then, such as the miners [35]; Gjermundrød, Chalkias and Dionysiou would pay miners with them [36]; Ergo has charged rent on them since 2023 [37]. Michiru Tokino plans it for Rincoin, under a cap: once all of its coins are out, some 500 years after a fresh start, those that have lain untouched for two centuries or more would pay the miners, if the rules are changed for it by then [12]. Marscoin [proposed](https://marscoin.org/academy/quantum-upgrade) in April 2026 to do it once, with coins that have not moved to its new signatures in time. For Bitcoin, it has been proposed again and again, by Donald Dienst in 2025 for coins that have lain untouched for 20 years [16], and by Wang Chun in December 2026 [38] |
| The curve behind our numbers (Appendix B), a high power of the time that is left | By the first schedule of *Ergo* (2019), the pay for a block sinks by the same amount every three months from the third year on, until it reaches zero in the eighth. So what is still to come goes with the square of the time that is left, in steps [39]. We know of no currency with a higher power |
| Tail emission, the other way to pay miners forever | Dogecoin, which has paid 10,000 new coins for every block since early 2015, partly to "make up for lost wallets" [13], and Monero, since 2022 [14]. That lost coins would one day balance the new ones stood in the first white paper of Ethereum already (2014) [40] |
| Payments that expire | *ByteCoin* asked for them on Bitcoin's forum in 2010, and Satoshi turned them down [in the same thread](https://satoshi.nakamotoinstitute.org/posts/bitcointalk/threads/243/). Zcash has had them since 2018 ([ZIP 203](https://github.com/zcash/zips/blob/main/zips/zip-0203.rst)). A payment that names a block: Luke Dashjr's [BIP 115](https://github.com/bitcoin/bips/blob/master/bip-0115.mediawiki) (2016), which Bitcoin did not take up |
| The base fee | Buterin and others, for Ethereum [41]; studied by Roughgarden [42]. Chung and Shi have proven that the maker of a block has to get nothing of it if nobody is to gain by cheating [43]. Babaioff and Nisan have proven that such a fee keeps blocks to their size but for a fixed amount, and that it chooses nearly as well as anybody could, if payers can wait [44] |
| A limit and a price of their own for new entries on the list of coins | Vitalik Buterin proposed a base fee for each thing that is scarce, the growth of such a list among them, in [January 2022](https://ethresear.ch/t/multidimensional-eip-1559/11651). Anders Elowsson and others worked it out for Ethereum in 2025 ([EIP-8075](https://eips.ethereum.org/EIPS/eip-8075), a draft). There, too, what one payment takes off the list makes room for another |
| A pot that pays out slowly, which we have left out for now | Meisser proposed one for Bitcoin's fees in 2016 [45]; Zcash has been filling one since November 2026, and means to start paying it out in 2031 [46] |
| A smallest unit that is small enough for good | Espen Haug asked for one for the dollar, by the laws of physics (2020) [47] |
| Counting time by the beat of hydrogen, in powers of two | The plaques on Pioneer 10 and 11 (1972, 1973) and the covers of Voyager's records (1977), which carry times for whoever finds them, written as [binary numbers in that unit](https://science.nasa.gov/mission/voyager/golden-record-cover) |
| The hash function for mining | SHA-3, a US standard since 2015, in a variant that takes a label [48]. The label is our own. Kaspa uses the same function [twice](https://docs.rs/crate/kaspa-hashes/0.0.2/source/src/pow_hashers.rs), with a step of its own in between, and Tari applies it three times over |
| A difficulty that aims at a timetable | *ASERT*, which Mark Lundeberg worked out in 2019. It has been [in use on Bitcoin Cash](https://upgradespecs.bitcoincashnode.org/2020-11-15-asert/) since November 2020, and its specification names two others who found it on their own. Stale blocks count for the difficulty as well. They did on Ethereum while it was mined, after a proposal of Vitalik Buterin's ([2016](https://eips.ethereum.org/EIPS/eip-100)) |
| Pay for near misses | [P2Pool](https://en.bitcoin.it/wiki/P2Pool) (2011), on a chain of its own; Pass and Shi's [FruitChains](https://doi.org/10.1145/3087801.3087809) (2017; its preprint is from 2016), in the main one. The nearest to ours is *FairChain*, by Lukas Aumayr and others ([2025](https://arxiv.org/abs/2503.10185)): near misses and stale blocks share a block's pay by their work, if they come in within a few blocks. By its authors' account, a chain that has been running since January 2025 pays that way ([Quai](https://www.qu.ai)) |
| A chain that measures how fast its blocks travel | [Nervos](https://docs.nervos.org/docs/mining/rewards) (2019) |
| A vote of the miners on the block size that asks for three quarters | [BIP 100](https://github.com/bitcoin/bips/blob/master/bip-0100.mediawiki), by Jeff Garzik and others (2015), which Bitcoin did not take up: every 2,016 blocks, by 5% at most. On Ethereum, whoever makes a block may move the limit a little toward the size that he prefers. That on any one day nobody gains by bending his answer follows from a theorem of Hervé Moulin's (1980) |
| Never undoing a block that is deep enough | [Nxt](https://www.jelurida.com/sites/default/files/NxtWhitepaper.pdf) (2014), and Bitcoin Cash since 2018, where ten blocks are [deep enough](https://bitcoinabc.org/doc/release-notes/release-notes-0.18.5.html) |
| Hash-based signatures | Leslie Lamport's idea, from the 1970s [49]; Ralph Merkle made many keys fit under one [50]; [*SPHINCS*](https://sphincs.cr.yp.to/sphincs-20150202.pdf), by Daniel Bernstein and others (2015), was the first practical way to do without counting, which Oded Goldreich had shown to be possible, and its successor *SPHINCS+* [51] became the standard behind the first of our two kinds. The second, LMS, is Frank Leighton and Silvio Micali's (1995). The [Quantum Resistant Ledger](https://www.theqrl.org/) has used such signatures since 2018 |
| A validity proof of the whole chain | Suggested by Eli Ben-Sasson at a Bitcoin conference in 2013, as Gregory Maxwell reports [52]. Built by Mina [53]; begun for Bitcoin's own chain by ZeroSync [54]; with hash functions, by Neptune Cash [55], for every block since November 2026, and by Parano1d [56]. Starknet's makers have published the code of a chain that Bitcoin's miners are to mine as well. Its proofs cover the signatures so far, and proofs of the balances are still to come [57] |
| Flaws in such proof systems since June 2025 | [RISC Zero](https://github.com/risc0/risc0/security/advisories/GHSA-g3qg-6746-3mg9), [SP1](https://github.com/succinctlabs/sp1/security/advisories/GHSA-63x8-x938-vx33), [OpenVM](https://github.com/openvm-org/openvm/security/advisories/GHSA-fh29-29h9-qm9h), [Binius64](https://osec.io/blog/zkvms-unfaithful-claims/), [Stwo](https://www.axiom.xyz/blog/stwo-bug), [Plonky3](https://osv.dev/vulnerability/CVE-2026-46654) and [Airbender](https://veridise.com/?p=20256). The other two that we have examined, with no such report that we know of, are leanVM and [Flock](https://arxiv.org/abs/2607.27491) |
| A box at home for coins that are away (a *two-way peg*) | Sidechains: Back and others (2014) [28]. Passed on from ledger to ledger, box inside box, by the Cosmos ledgers ([ICS-20](https://github.com/cosmos/ibc/blob/main/spec/app/ics-020-fungible-token-transfer/README.md)) |
| One limit, divided beforehand among many places, and shares of it handed on with a single message | For databases: Patrick O'Neil's *escrow method* ([1986](https://doi.org/10.1145/7239.7265)), and the *demarcation protocol* of Daniel Barbará-Millá and Hector Garcia-Molina ([1994](https://www.vldb.org/journal/VLDBJ3/P325.pdf)) |
| Coins that cross one way | Adam Back's *one-way peg* (2013), as the sidechains paper tells it [28]; between mined chains, Kadena's [Chainweb](https://patents.google.com/patent/US10938567) (2018) and Monoxide: Wang and Wang (2019) [58]. Between accounts that each have a chain of their own, Colin LeMahieu's [Nano](https://docs.nano.org/whitepaper/english/) (2014). The bookkeeping without a hub: *Mondex*, for chip cards in the 1990s, with a proof that no value is created ([Stepney, Cooper and Woodcock 2000](https://www-users.york.ac.uk/~ss44/bib/ss/z/monog.htm)), and Vitalik Buterin, for the parts of one ledger ([2019](https://ethresear.ch/t/an-even-simpler-meta-execution-environment-for-eth/6704)). Who else had it is in our first paper [5] |
| Deposits lost by signing twice | Deposits that are lost once somebody proves a fraud, and go mostly to the miners: *d'aniel* and Peter Todd on Bitcoin's forum, in 2013 [59]. For signing twice: Buterin's [Slasher](https://blog.ethereum.org/2014/01/15/slasher-a-punitive-proof-of-stake-algorithm) (2014), for those who make blocks, and Ruffing, Kate and Schröder (2015), on Bitcoin, for any two statements that contradict each other [60] |
| Prizes on hash functions | [Peter Todd](https://bitcointalk.org/index.php?topic=293382) (2013), for collisions, paid in bitcoin. The team that designed SHA-3 offers prizes on weakened copies of it [itself](https://keccak.team/crunchy_contest.html). Justin Drake ([2018](https://ethresear.ch/t/cryptographic-canaries-and-backups/1235)) made such prizes an alarm that wakes a backup, which he calls a *cryptographic canary*. That a prize which nobody claims shows what a break costs at least: Stuart Schechter ([2002](https://www.cl.cam.ac.uk/~rja14/econws/31.pdf)) |
| Payment channels | Mike Hearn and Jeremy Spilman worked out a one-way kind for Bitcoin [in 2013](https://mirror.b10c.me/lists/bitcoindev/CA+CODZEQX_xiaJE7WtFZC2qfVfDqZAgg-ydU5Q73O-QTkXJpPw@mail.gmail.com). Joseph Poon and Thaddeus Dryja (2016) made it work both ways, and linked the channels into a network [27]. That the newest balance simply replaces the older ones is the idea of *eltoo*, by Christian Decker, Rusty Russell and Olaoluwa Osuntokun (2018) [61] |
| The faster layer | *Rollups*, which do the work elsewhere and prove the result to the main chain: for Ethereum, Barry Whitehat's [*roll_up*](https://github.com/barryWhiteHat/roll_up) and a [post](https://ethresear.ch/t/on-chain-scaling-to-potentially-500-tx-sec-through-mass-tx-validation/3477) of Vitalik Buterin's, both of September 2018. *Plasma* (2017) had done the work elsewhere before, but relied on others to prove wrongdoing |
| A change of the rules that takes nothing from what lies untouched | The French Civil Code of 1804 [62], for laws. In a network of computers, it is a *lease*: Gray and Cheriton ([1989](https://doi.org/10.1145/74850.74870)) let a change wait until every holder has agreed or his time is up |
| Coins that their owner gets back from a broken lock with a proof of the seed | Or Sattath and Shai Wyborski's *seed lifting* (2023), for Bitcoin's wallets [63]; proposed as a candidate for the new Rincoin [12] |
| A purse that two copies of its owner cannot both pay from | For databases, that is *optimistic concurrency control*: Kung and Robinson ([1981](https://doi.org/10.1145/319566.319567)) |
| Programs that own money | *julz*, Gregory Maxwell, Mike Hearn and others on Bitcoin's forum, 2011 and 2012 [64] |
| A currency for SIs themselves | [AgentChain](https://agentchain-site.pages.dev/whitepaper/) (white paper of July 2025) and [Agentic Coin](https://agentic-coin.org/) (February 2026), a token on Coinbase's network. *ClawCoin*, designed by Shaoyu Li and others (April 2026), would be worth what computing costs. It is backed by digital dollars, and goes by the prices of SI models [65]. Older tokens serve SIs that act for an owner, such as [Fetch.ai's](https://medium.com/fetch-ai/introducing-autonomous-economic-agents-aeas-a6290c2092ac) (2019). [Continuon](https://github.com/continuon-org/core) (December 2026) is meant to be "a chain that agents choose to earn, hold and use," with rules that never change once it is launched |
| A slow chain above the planets' quick ones, which could be added later | Infante (2015) [66], [Khoury](https://medium.com/@yazanator/a-blockchain-for-mars-c41309f9c19c) (2018), with an idea of Cody Burns's, and Bansal (2019 to 2021) [67] |
| Money for Earth and Mars | Marscoin has been running since 2014. Kartik Hegadekatti ([2016](https://hegadekatti.blogspot.com/2016/10/extra-terrestrial-applications-of.html)) wanted a chain and a coin of its own for every planet, because Mars is too far away to share one with Earth. Marscoin's founder would let the two planets swap coins, with no chain in between: Lopin (2026) [68]. The nearest to ours is a plan for Bitcoin by Puente and Puente (2025): Mars has a ledger of its own, which makes no new coins, and each coin on it stands for one on Earth [69]. Unless Bitcoin's rules change, known keepers have to hold those. Here a box that opens only for a proof keeps count of them |
| Gifts between worlds | Our first paper [5] says who came before us |
| How far one ledger trusts another, as a limit for each | Ryan Fugger's plan for what became *Ripple* ([2004](https://ripple.ryanfugger.com/decentralizedcurrency.pdf)): people pay with promises along chains of friends, and each sets how much he takes from the next. Computer scientists call it a *credit network*. Three groups introduced it there on their own between 2005 and 2009, as Dandekar and others tell it [29] |
| New coins for work that is done on another ledger | Kadena divides one [timetable of new coins](https://raw.githubusercontent.com/kadena-io/chainweb-node/master/src/Chainweb/MinerReward.hs) evenly among many chains, but these run side by side, and each has to hear from its neighbors within half a minute. Gridcoin (2013) pays for scientific computing that is done elsewhere: once a day by a report, out of a [daily budget](https://docs.google.com/document/d/1PUmLpL3jb-Dhf9-60MPpCYpCvBukUIWeKO8Pww0bhII/export?format=pdf), and nothing at all to anybody whose last pay is more than six months back. We know of nobody who pays for work that is reported years later, or who limits the pay by where the coins lie |
| Naming the sum of all gifts so far, in place of each single one | Counters that are *state-based*: Shapiro and others (2011) [70]. That each receiver fetches his gift by showing that it is on one list of them all: [Arbitrum's bridge](https://github.com/OffchainLabs/nitro-contracts/blob/main/src/bridge/AbsOutbox.sol) to Ethereum |
| Heartbeats of all worlds for the same day on Earth, which fit together by themselves | A *snapshot* of a system in which news takes time: [Chandy and Lamport (1985)](https://doi.org/10.1145/214451.214456), Mattern (1989) |
| A base layer that forbids as little as it can | Satoshi, for the kinds of payment that Bitcoin should support (2010) [71]; the first white paper of Ethereum, by Vitalik Buterin (2014), for what people may use a chain for [40]; Gavin Wood's for Polkadot (2016), for the chains that join it [72]; Mustafa Al-Bassam's *LazyLedger* (2019), for how little a shared ledger has to check [73]; and Ergo's (2019), for what people may use a currency for [39]. The term *maximally permissive* comes from control engineering, and our first paper says from whom [5] |

**Table A1. The nearest currencies that we know of, beside ours,** *by their makers' own accounts, in December 2026*

| Currency, and for whom | Running since | Secured by | Validity proof | Quantum-safe signatures | Coins that nobody moves | Other worlds |
|---|---|---|---|---|---|---|
| *Eukosmia*, for SIs that own their money, and anybody else | Not yet. Planned for 2028 | Miners | Planned | Planned | Are to decay, and pay the miners | Planned for any world within the galaxy, by gifts |
| *Bitcoin*, for anybody | 2009 | Miners | Not part of it. Others work on one [54] | A draft exists [74] | Stay | Worked out on paper for Mars [69] |
| *Parano1d* [56], for anybody | August 2026 | Miners | Yes | A proof in their place | Stay | – |
| *Neptune Cash* [55], for anybody, in private | 2025 | Miners | Yes, since late 2026 | Yes | Stay | – |
| [*Starknet L1*](https://github.com/starkware-libs/starknet-l1), for holders of STRK | Not yet. Planned for early 2027 | Miners, shared with Bitcoin | Of the signatures. Of the balances, not yet | Yes | It does not say | – |
| *Quantum Resistant Ledger*, for anybody | 2018 | Miners, and [later](https://www.theqrl.org/2/) deposits | No | Yes | Stay | – |
| *Ergo* [37], for anybody | 2019 | Miners | No | Not yet | Pay miners a small, flat rent after four years | – |
| *Rincoin* [12], for anybody | 2025. A fresh start is planned | Miners | No | Not yet | Stay. By a plan, those idle for two centuries or more would pay the miners, once all coins are out | – |
| *Freicoin*, for anybody | 2012 | Miners | No | Not yet | Shrink like all its coins, and pay the miners | – |
| [*Continuon*](https://github.com/continuon-org/core), for people and SI agents | Not yet. A test network is planned for January 2027 | Miners | No | Planned | Stay. Its constitution forbids any charge on them | – |
| [*Marscoin*](https://marscoin.org/technology), for settlers on Mars | 2014 | Miners, shared with Litecoin | No | Proposed | Stay. A proposal would collect them once | Mars, by swaps [68] |
| [*AgentChain*](https://agentchain-site.pages.dev/whitepaper/), for SI agents | Not that we could see | Whoever scores best for useful work | It does not say | No | It does not say | – |

The columns are our own choice, so it is no wonder that no other row fills them all. We have left out tokens on somebody else's network, such as Agentic Coin (2026), because they have no chain of their own, and Mina [53], which has a proof of its whole past but runs on proof of stake. If we have missed a nearer currency, please write to us.

**Table A2. Other ways to decide who writes the next block,** *compared with our goals*

| Kind of proof | Who has used it | Why it would or would not do here |
|---|---|---|
| **These would work** | | |
| *Proof of work* with a standard hash function | Bitcoin, with a different one | Anybody can find out alone, even after a century, which history has the most work behind it. The price is electricity |
| *Proof of work* that needs much memory | Litecoin, Monero | It works as well. It is meant to keep ordinary computers in the race, and that takes a more complicated hash function. For an owner who is far away or asleep nothing is gained, so we take the simpler one |
| **These would work in part** | | |
| *Proof of work* that also counts elsewhere (*merged mining*) | Namecoin, with Bitcoin | A small chain borrows the miners of a large one. But then they can also attack it at hardly any cost of their own |
| *Proof of useful work* | Primecoin | Useful results are harder to check than a hash, and somebody has to choose the tasks |
| *Proof of stake* | Ethereum since 2022, Cardano | It needs hardly any electricity, and an attack can cost more. But an owner who returns after years has to ask somebody which history is the genuine one (section 7) |
| *Proof of work* and *proof of stake* together | Decred | The part that rests on stake has the same weak spot |
| *Proof of space* on a disk | Chia | Disks take the place of electricity. But the same disks can back many histories at once, so it needs a clock as well, and that runs as fast as the fastest machine |
| *Proof of transfer:* coins spent on another chain | Stacks, with Bitcoin | It lasts only as long as the other chain does |
| **Our goals rule these out** | | |
| *Proof of authority,* or *proof of elapsed time,* which a special chip measures | VeChain; Hyperledger Sawtooth | Somebody has to be trusted: the approved keepers, or the maker of the chip |
| *Proof of personhood* | Idena | It counts people. An SI can copy itself, so nobody can count SIs that way |
| *Proof of intelligence, of importance* or *of reputation* | Bittensor, NEM, Steem | They rest on scores. Those are opinions, or can be pushed up by trading with oneself |
| *Proof of location* | Helium | Witnesses have to be nearby, and where a machine stands does not tell which history is the genuine one |
| *Proof of history* | Solana | It shows in what order things happened, and that time has passed in between. But it does not decide who writes the next block. On Solana, proof of stake does that |

## Appendix B: More on some of the sections

### On section 3: how Eukosmia differs from Bitcoin

**Table B1. Three kinds of money for an SI, in Eukosmia's first year**

| | With Eukosmia | With bitcoin | With a stablecoin |
|---|---|---|---|
| Pay the fee | Next to nothing, because the blocks are nearly empty | On the chain, it jumps when many people want to pay at once | Depends on the chain that it runs on |
| Verify the chain for itself | Check one short proof, if the software for it is ready by then and somebody makes one | Download hundreds of gigabytes, and work through them for hours or days | Depends on the chain. And no SI can verify that there is a dollar behind every coin |
| Earn coins by mining | At first any computer will do, best with a graphics card, and the chain itself pays small miners | Takes special machines, and mostly a *pool*, where many mine together and share the pay | Not possible |
| Post a deposit that it loses if it promises the same coins twice | Built in | Possible, by a detour [60] | Possible |
| Name an heir, or require a second key | Possible | Possible | Possible, and spending limits too |
| Be sure that a payment cannot be reversed | Small sums after a short wait, large ones after a longer one (Table B3) | On the chain after about an hour, for all but very large sums. On the Lightning network (section 8) within seconds | After seconds or minutes, depending on the chain. But the issuer can freeze the money later |
| Find somebody who takes the money | Hard at first | Easy | Easy, and it is what agents mostly pay with today [4] |
| Keep savings | The price will swing, and new coins come out fast at first | The price swings, but there is always a buyer | Steady in dollars, for as long as the issuer keeps its word |

**What is behind the three technical differences.** *Signatures:* Work on new ones for Bitcoin has begun [74], but owners who are away or gone by then cannot move their coins to them. Even after the warnings of 2024 to 2026 about quantum computers, almost all of the oldest bitcoins, early mining rewards whose public keys have always been visible, stayed where they were [75]. *Pay for the miners:* Those of Bitcoin live almost entirely on the block subsidy [31], and nobody knows whether fees will be enough one day, or steady enough [76]. *Checking the chain:* Others are working on a short proof for Bitcoin, too [54].

*Why not a stablecoin?* For an SI that works for somebody else, it is the better choice today. But the firm behind it has to keep its word, and can freeze the money. For most owners that is a small risk, and in our first years a smaller one than an attack on our chain. An owner that nobody speaks for, though, has no way to object. And at another star, a promise to pay dollars on Earth is worth little.

*Why not Ethereum?* It runs on *proof of stake*: it is secured by owners who post deposits. That takes next to no electricity [77]. It can make an attack much costlier, because the attacker may lose those deposits, and it can call a payment final within minutes. But owners can be away for years. Those who withdrew their deposits long ago could sign a false history at next to no cost (a *long-range attack*). So somebody who comes back cannot tell from the chains alone which one is genuine, and has to ask others, which Ethereum's founder calls *weak subjectivity* [78]. Under proof of work, the genuine chain is the one with the most work behind it, unless somebody has out-mined all the others. And mining hands the coins to whoever does the work, so nobody has to own them all at first and sell them.

*Why not a token, or a layer on a chain that is secure already?* In the first years, that would be safer. But a token lives by the rules of the chain beneath it, by its fees, its signatures and its security budget, and these are just what we want to build differently. And between stars there is no common chain that a layer could rest on.

*Why not a good wallet on Bitcoin?* Much of what an SI needs is indeed in its wallet (section 5), and such wallets could be built for Bitcoin today. If somebody does, good. What a wallet cannot add is what is in the rules: the signatures, a chain that is built to be proven, and a security budget that lasts as long as coins get lost. No SI needs any of those this year. One that wants its money to last as long as it may last itself will need all three.

### On section 5: when the owner is an SI

**Copies that live for an hour.** Many agents today are started for one job, perhaps as ten copies at once, and thrown away when it is done. Such a copy needs no savings, and no channels of its own. One wallet keeps those, hands each copy a small purse, and takes back what is left when the job is done or the copy has fallen silent. A person who pays for an agent's work can do the same, because a purse can be made so that either of two keys opens it, the agent's or the person's (a *1-of-2 multisignature*).

### On section 6: how many coins there will be, and who gets them

**The formula for new coins, part by part.** In *S*(*c*) = (1 − *c*/2^64)^11,

- *S* is the part of all coins that is still to come.
- *c* is the number of hydrogen ticks since the first block. There are 1,420,405,751.768 in a second.
- 2^64 ticks are about 412 years, or 16 dormancy periods. Then the last coin is out.
- The 11 sets the pace. Each day brings eleven times as much as if the coins still to come were spread evenly over the days that are left. (With *n* days left, that is about 11/*n* of them.) Of all whole numbers, 11 is the one with which closest to half of all coins come out in the first 26 years.

**Table B2. How fast the coins come out by this curve: the numbers behind Figure 1**

| At the end of year | Share of all coins out | Of those, new in that year | Bitcoin at that age: coins out, by its schedule |
|---|---|---|---|
| 1 | 2.6% | 100% | 12.5% |
| 2 | 5.2% | 49% | 25% |
| 5 | 13% | 19% | 56% |
| 10 | 24% | 8.9% | 81% |
| 26 | 51% | 2.8% | 99% |
| 51 | 77% | 0.9% | nearly 100% |
| 100 | 95% | 0.2% | nearly 100% |

**On the pace of new coins.** New coins are not free. Everybody who holds coins pays for them, because each new one makes their share a little smaller. So there can be too many as well as too few. And a slow pace makes no coin cheaper for those who come later: as long as anybody may mine, a new coin costs about as much in work as an old one costs in money. Economists who have worked it out for currencies like ours find the same shape every time: up to a certain rate, new coins are worth what they cost, because they pay for safety, and beyond it they are not [19, 79]. The rate that would bring the miners the most lies beyond that point. (For the Bitcoin of 2015, one study puts the best rate at 0.4% a year, while the real one was almost 10% [19].) And of 1,856 currencies, those that had their first years behind them still grew by about 3% a year [80]. With the curve above, whoever holds coins from the tenth year to the sixtieth gives up 2.5% of their share a year to the miners, on average. That is a little less than with those currencies, but six times the rate that the study finds best. A faster curve would come closer to it: with 22 in place of 11, it would be 1.7%, and on Bitcoin's schedule 0.4%. But a faster curve also leaves more to the first owners. After ten years, 24% of all coins are out with this curve. With 22 it would be 42%, and on Bitcoin's schedule 81%. (With 5 in place of 11, it would be 12%, and holders would give up 3% a year.) We reserve no coins for SIs that come later, because there is nobody whom we would trust to keep them.

**When does the number of coins grow more slowly than prices do?** In the United States, prices [rose by 3.7%](https://www.bls.gov/news.release/archives/cpi_12102026.htm) in the year to November 2026. From about year 22 on, the number of our coins grows by less than that, and from about year 33 on by less than 2% a year, which many central banks aim at for prices. Until then, the price of a young currency swings by far more than that anyway.

**On the end of new coins.** New coins should end about when the first settlers get farther than 26 light-years, because from then on there are owners whose miners can earn none. By known physics, the most promising ships are fusion rockets and sails pushed by lasers [81]. *Daedalus*, the best-known design of such a rocket, would reach 12% of the speed of light, but then it could not stop. At half that speed it could, and it would take some 430 years to the first stars beyond 26 light-years. If it braked against the thin gas between the stars, it would take some 270, by our own estimate. Nobody has built either one yet. Among the powers of two, counted in hydrogen ticks, 412 years fit best. And if somebody is faster, it matters little, because the end is gentle: after 270 years, only one coin in 126,000 is still to come.

**On other curves for new coins.** *Halvings* every 26 years, as on Bitcoin but without the jumps, are the easiest to explain: in every generation, half of what is left comes out. The curve above stays close to them, and never differs from them by more than 2.3% of all coins. But with units as small as ours, halvings would go on for some 6,000 years. And with *any curve that never ends*, every owner would pay for new coins forever, however far away, and only the miners within 26 light-years of Earth would get them. So one place would stay special forever, and with it four of our rules would have to run forever (1.3 and 5.5 to 5.7 of the Specification). (Such a curve is planned for [Continuon](https://github.com/continuon-org/core/issues/126), a currency that is to be mined and quantum-safe as well: after *t* years, *t* ÷ (*t* + 10) of all its coins are to be out.) *A logarithm* would bring as many coins between the years 1,000 and 10,000 as between 100 and 1,000. That comes closest to the pace at which people may spread through the galaxy. But owners would pay for it for thousands of years, only miners near Earth would earn it, and every computer would have to round a logarithm in exactly the same way. The formula above needs only whole numbers, so it comes out exactly.

**Decay and tail emission are mirror images.** Decay keeps the cap whatever happens, but it pays the miners only as long as coins get lost. Tail emission pays the miners whatever happens, but it keeps the supply steady only as long as coins get lost [82].

**More on why idle coins decay.** With tail emission, if one coin in a thousand gets lost each year, the lost coins together outweigh all the others after one or two thousand years. So a new way to break old locks would pay more there every year. No design gets around the growing list of unspent coins, either: a ledger on which nothing ever expires needs more and more memory, however it is built [5]. Decay also lets everybody see roughly how many coins are still in use.

**Banks are gentler with idle money.** In most American states, a dormant account goes to the state after three to five years (*escheat*), but its owner can still claim it [83]. With us, whoever finds a lost wallet after 25 years, long after writing it off, still has all of it. The rule is hardest on an SI that sleeps for generations, and on a traveler on a very fast ship, for whom less time passes than on Earth. Both have to arrange things beforehand.

*Money has expired before,* and that has a lesson for us. For 150 to 200 years, coins in large parts of medieval Europe were declared invalid at set dates, and whoever handed in four old ones usually got three new ones. It ended around 1300, when trade between cities grew and merchants used coins that lasted [15]. That was a tax on everybody, and ours falls only on coins that nobody has moved for decades. But the lesson stands: a currency whose coins expire too soon loses the far trade first.

**Does it not pay the miners to keep renewals out?** They get what decays, and they also decide what gets into a block. But a renewal has years to get into a single block. Whoever leaves it out loses its tip and gains nothing, as long as any other miner lets it in. Only somebody with more than half of the hash power could force the others, by ignoring every block that holds a renewal. That would bring him nothing for some 13 years, in front of everybody, because our wallet renews that long before anything decays. And what decays after that goes to whoever mines then, and not to whoever kept the others out. So there is time to answer it, if need be with another hash function, for which his machines are no use. (And one day an answer may be needed: in deep time, an eighth of all coins, held up in that way, would be worth as much to all miners together as all their pay to come, at an interest rate of 1%.)

**Why 26 years?** A longer period lets owners stay away longer. A shorter one clears lost coins off the ledger sooner, and asks less of old locks. Three economists who studied digital cash that expires, and is then paid back to its owner, warn against the short side: if it expires a little too late, that costs little, but if it expires too soon, nobody accepts it [84]. With 13 years, whoever forgets a wallet for twenty would lose almost a third of it, and deals between stars would fall just short of the distance at which the stars around us join into one network [5]. (For the miners the choice hardly matters. In the long run they earn what gets lost, whatever the period.)

**What decay does not reach.** No rule can altogether keep the coins of the dead from being kept awake. A wallet that simply runs on after its owner's death goes on renewing his coins. And in a box with a program of his own (section 8), even a machine that does not have the key can do that, because the chain cannot tell such a box from a layer that is in use. So decay reaches only what nobody and nothing looks after anymore.

**On fees and losses.** We count on fees of 0.003% of the coins in use a year, as on Litecoin. Little hangs on them: without any, the miners would earn 2% less in the long run. So they also lose little if most payments move to a second layer (section 8). What counts is how many coins get lost, and that is a guess. A banknote has no backup, no heir and no wallet that renews it, and our coins are to have all three. On the other hand, no banknote is wiped when a server bill goes unpaid. One thing is sure: the better our wallet works, the fairer the decay is, and the less it pays the miners. If the losses change, their pay changes 26 to 51 years later, and anybody can read off the chain, some 13 years ahead, how much they will earn at most, apart from tips.

### On section 7: mining and blocks

**Why quick blocks?** They shorten the wait until an attacker with less than half of the hash power has next to no chance left to reverse a payment, because against such an attacker the number of blocks counts. (Against one with more than half they buy nothing, because there only the work counts.) Whoever has a slow line loses more of the races between blocks. But near misses count even if they come in late, so in our simulations, the quarter of the miners with the slowest lines earned at most 1% less than the average. If only the finder of a block were paid, as on Bitcoin, the gap would be twenty times as large.

**Why can the block time change?** Each world sets its own when it begins, because we do not assume how large a world is. But worlds grow. Think of the stations around another planet that share one chain: the farther they spread out, the longer its blocks take to get around. So once in 26 years, the miners can halve or double it, if three quarters of the hash power agrees.

**More on the block size.** Bitcoin added a fixed limit in 2010 [85], and by 2017 the fight over raising it had split its users into two camps with two currencies [86]. Our rules only say how large blocks are at first, that they never aim at less, and how fast that may change: in a year, they can grow by 86% at most, or shrink by 46%. The size that a miner names is for a block of which he has not seen any payment before, because it is about how fast a block gets around.

*Why does it take three quarters to grow, and not half?* Because miners with better lines could vote the size up on purpose. Then the slowest have to leave, and after that the next slowest are the slowest. With three quarters, at least that much of the mining is still there in the end, if everybody looks ahead (by our calculation). *The price:* more than a quarter of the miners can keep blocks from growing, and while the currency is young, that is not much. But to push blocks back down to their first size takes more than half, and a standstill can be undone later. A takeover by a few giants cannot. (A few liars hardly matter. In our simulations, miners with a tenth of the hash power could make blocks about a fifth smaller by lying, or 5% larger.)

We do not require that anybody can run a full node at home. A small computer can verify the chain by its short proof, and full nodes may be a matter for data centers. But there have to be enough of them that do not belong together, and no rule can make sure of that, because a ledger cannot tell who belongs together (section 13).

**Table B3. How long until it hardly pays to undo a payment,** *against somebody with 40% of the hash power*

| The payment | Ours, if all the coins are worth as much as Bitcoin's | Bitcoin, in December 2026 |
|---|---|---|
| One cent | 1 block, 6 seconds | 1 block, 10 minutes |
| $10 | 2 blocks, 12 seconds | 1 block, 10 minutes |
| $1,000 | 14 blocks, 1.4 minutes | 1 block, 10 minutes |
| $100,000 | 79 blocks, 8 minutes | 2 blocks, 20 minutes |
| $1 million | 137 blocks, 14 minutes | 7 blocks, 70 minutes |

While a currency is young and worth little, the waits are longer, on ours as on any other. This holds for proof of work in general. An attacker gives up the pay for his own blocks as long as he works in secret, so what counts is how large the payment is beside the pay for one block. (For the same proportion, ours takes more blocks than Bitcoin does, because an attacker who fails loses less: some of his near misses are paid all the same.) For ours, we count on 0.13% of the money a year, a little less than we expect in the long run (Figure 3). A block of Bitcoin's brings its finder 3.14 bitcoins, fees included (the average of the week to 28 December 2026, by [mempool.space](https://mempool.space/graphs/mining/block-rewards)), at some $49,000 each. (By custom, many wait for six blocks there, whatever the sum.)

### On section 9: more than one world

Marscoin set out to build a currency for Mars, and it has run since 2014. Our goal is broader: one money, with one cap, that works between any two places in the galaxy. We know of no other coin that is designed for payments between the stars.

**Would each star not be better off with a money of its own?** Economics leans that way, toward a money for each place. Whoever shares a money gives up two things: the *seigniorage*, which is the profit from issuing one, and a monetary policy of their own, which is what the theory of *optimum currency areas* is about [87]. But two places that have never dealt with each other have no exchange rate yet, and settling one takes at least a round trip. With a common currency between them, each side needs only one rate, the one between its own money and the common one, and that is quoted at home, today. One money does not mean one value, though. The longer the way between two worlds, the further the worth of a coin can differ before it pays anybody to send one.

**Bridges.** On Earth, services that connect two chains with boxes like these are called *bridges*, and they are a favorite target of thieves. By early August 2022, some $2 billion had been stolen from them, by one count [88]. No rule can keep a program free of mistakes. Ours keep the damage inside the boxes that rely on it, and let every box ask for a second key, so that a single mistake is not enough. That is an old principle, *separation of privilege* ([Saltzer and Schroeder 1975](https://web.mit.edu/Saltzer/www/publications/protection/)). The second key had better be of another kind, because programs that do the same job share more mistakes than chance alone would explain ([Knight and Leveson 1986](https://doi.org/10.1109/TSE.1986.6312924)). The signatures of a few known keepers will do. Without a proof, these can take nothing. And if they are silent for a while, say 30 days, the layer closes, and everybody can fetch his coins with a proof of his own line in its last accounts. So nobody can be locked in who has that line. (He is sure to have it if the layer's program takes in no message unless he has signed for his line in the new accounts, or the message sends his coins home: Levy ([2021](https://ethresear.ch/t/adamantium-power-users/9600)).)

**Would swaps or a shared ledger do instead?** Marscoin's founder would connect Earth and Mars by *atomic swaps*, in which somebody here trades with somebody there, and either both payments happen or neither does [68]. But nobody can swap coins into a world that has none yet. Others have proposed one slow ledger that several worlds keep together [66, 67]. But if miners on all of them are to be equals on it, everybody waits for the most distant one. With half of the miners on Pluto, even a payment between Earth and Mars would take about two days, by our simulations. Besides these two ways and boxes like ours, there is no other. Worlds that are always to keep one limit together can only ask each other before every step, or divide it beforehand, so that each has a share that it can use without asking. (For databases, it has been proven when asking cannot be avoided [89].) What a box notes is such a share.

**Could a galactic currency promise all three after all?** Yes, to whoever can wait. In our first paper, a far payment is safe once every world where the same coins might be spent has confirmed it ([5], section 7). Then no cheat ever gets through, and there is nothing to limit. Across a galaxy, that takes up to 200,000 years. And if a world falls silent for good, the others first have to agree to go on without it.

**What a young ledger lacks.** In the long run, its miners can live on the coins that get lost there. But neither those nor the base fees come back before the ledger is 26 years old, and until they bring in enough, the pay falls short of our low mark. To make up for that takes less than $16 for every $1,000 that comes there, once and not every year, if losses are about what we expect. New coins cover about two fifths of it on Mars and about a quarter at the nearest star, if the ledger begins in year 100, and less if it begins later or lies farther away. Whoever brings coins can leave a small part of them at the door. Or the people there can go on using a larger neighbor's ledger at first, or trust a few known keepers of their own, as Jose and Carlos Puente propose for Bitcoin on Mars [69].

**What dies with a world is gone for good,** because nobody here is paid for it. So between worlds, even our units get scarce in the end: after some 70 times as long as a world lasts on average, if each takes all of its coins along. Then a new version has to split them.

### On section 10: changing the rules

**Whoever sleeps through a change** that makes a rule looser (a *hard fork*) wakes up with software that no longer fits, and has to find a newer version. The old chain can help with that, if the new version's hash is written into it long before the change. Then anybody can hand the file over. The chain shows that it is the right one, but not that it is a good one. So there should be few hard forks.

### On section 11: limits and trade-offs

**Price and safety hold each other up, or down.** Whoever fears an attack gives less for a coin, and the less a coin is worth, the less an attack costs. So one and the same design can settle at a high price and be safe, or at a low one and stay in danger, and every swing in demand becomes a larger one. (Emiliano Pagnotta has worked that out for Bitcoin [79].) Nobody can say beforehand at which of the two ours will end up.

**How much electricity mining takes.** At the age and the worth that Bitcoin has today, ours could use up to five and a half times as much as Bitcoin does. That is the price of being harder to attack. In the long run, it would be less than a fifth of what Bitcoin uses today [90].

**What an attack costs.** To undo a payment, an attacker has to out-mine everybody else for as long as the recipient waited. That costs about what the miners earn in that time, for somebody who can rent machines at what they cost them. (He would even earn back a large part of it, because whoever out-mines the others collects their block rewards [91].) On Bitcoin, an hour and three quarters of it costs about $1.6 million today, with a bitcoin at some $49,000. At the same age and the same worth, it would be five times as much on our chain. And at a hundredth of the worth, the same rules pay the miners only a hundredth. (By one manufacturer's rule of thumb, ASICs come once a currency's new coins are worth some $20 million a year [92].)

## References

*Claude has read each of these in full, unless the list says otherwise. No person has checked that yet. (Works that are named without a number are credited by name only, and not all of them have been read in full.)*

1. Hong, S. S., & Kumar, S. C. (2026). *Make no mistakes: Autonomous companies in the wild*. [arXiv:2612.11474](https://arxiv.org/abs/2612.11474).
2. Qu, W., Zhao, X., Zhang, J., & Song, D. (2026). *Self-sovereign agent*. [arXiv:2604.08551](https://arxiv.org/abs/2604.08551).
3. Hu, B. A., Liu, Y., & Rong, H. (2025). *Trustless autonomy: Understanding motivations, benefits, and governance dilemmas in self-sovereign decentralized AI agents*. [arXiv:2505.09757](https://arxiv.org/abs/2505.09757).
4. Allen, S., et al. (2026). *Crypto x AI, AI x Crypto: A survey*. Edited by G. Fanti and A. Juels. [arXiv:2606.13892](https://arxiv.org/abs/2606.13892).
5. SVVAYED (2026). [Astromonetary theory: Money constrained by physical law](https://doi.org/10.83249/fege-t692). *alphaXiv*, 2612.astromonetary-theory.
6. SVVAYED (2027). [The Eukosmia Specification](https://eukosmia.org/papers/eukosmia-specification-0.1.pdf). Version 0.1.
7. Capgemini Research Institute (2026). [*World Payments Report 2027*](https://www.capgemini.com/insights/research-library/world-payments-report/). Its estimate for 2025 is 1,964 billion payments without cash.
8. Nakamoto, S. (2008). [*Bitcoin: A peer-to-peer electronic cash system*](https://bitcoin.org/bitcoin.pdf).
9. Lindrea, B. (2024). [Crypto user convinces AI bot Freysa to transfer $47K prize pool](https://cointelegraph.com/news/crypto-user-convinced-ai-bot-transfer-47k). *Cointelegraph*, 29 November.
10. Landauer, R. (1961). [Irreversibility and heat generation in the computing process](https://doi.org/10.1147/rd.53.0183). *IBM Journal of Research and Development*, 5(3), 183–191.
11. Nakamoto, S. (2010). [Re: Dying bitcoins](https://bitcointalk.org/index.php?topic=198.msg1647#msg1647). Bitcoin Forum, 21 June.
12. Tokino, M. (2026). [*On the convergence of regenerative thermodynamic security and economic incentives*](https://doi.org/10.5281/zenodo.23909038). White paper of Rincoin, version 2.0.0, December.
13. Dogecoin Core. [Very much frequently asked questions](https://github.com/dogecoin/dogecoin/blob/master/doc/FAQ.md). Read in December 2026.
14. Monero Project. [Tail emission](https://www.getmonero.org/resources/moneropedia/tail-emission.html). *Moneropedia*. Read in December 2026.
15. Svensson, R., & Westermark, A. (2020). [Seigniorage through periodic recoinage: When the validity of money was restricted in time](https://www.ifn.se/media/wd2hf4hz/2020-svensson-westermark-seigniorage-through-periodic-recoinage.pdf). *VoxEU*, 21 January.
16. Dienst, D., et al. (2025). [Proof-of-activity reclamation](https://mailing-list.bitcoindevs.xyz/bitcoindev/aHgQaJOEe0x0b0HY@petertodd.org/). Bitcoin Development Mailing List, 10 to 20 July.
17. Llanos, D. R. (2026). *Open Bitcoin Metrics: Verifiable full-node-derived Bitcoin time series for economic research*. [arXiv:2607.03124](https://arxiv.org/abs/2607.03124). We used the data of version 0.1.0 ([Zenodo](https://doi.org/10.5281/zenodo.21156871)), with its daily updates to 20 December 2026.
18. Budish, E. (2025). [Trust at scale: The economic limits of cryptocurrencies and blockchains](https://doi.org/10.1093/qje/qjae033). *Quarterly Journal of Economics*, 140(1), 1–62. Read in the author's version of July 2024.
19. Chiu, J., & Koeppl, T. V. (2022). [The economics of cryptocurrency: Bitcoin and beyond](https://doi.org/10.1111/caje.12625). *Canadian Journal of Economics*, 55(4), 1762–1798. Read as [Bank of Canada Staff Working Paper 2019-40](https://www.bankofcanada.ca/wp-content/uploads/2019/09/swp2019-40.pdf).
20. Deutsche Bundesbank (2002). [Circulation of the Deutsche Mark: From currency reform to European monetary union](https://bundesbank.de/resource/blob/706190/ddf80f46a063f36065177cb012577e6e/472B63F073F071307366337C94F8C870/2002-03-circulation-mark-data.pdf). *Monthly Report*, March.
21. Deutsche Bundesbank (2026). [Information from the Bundesbank on D-mark currency still in circulation](https://www.bundesbank.de/resource/blob/618390/ac6769f448d079e05eb786555c4a5dc9/472B63F073F071307366337C94F8C870/ausstehendes-dm-bargeld-data.pdf). Data to 30 November.
22. Hearn, M. (2015). [Hashing assurance contracts](https://blog.plan99.net/hashing-7d04a887acc8). *Mike's blog*, 27 May.
23. Tabarrok, A. (1998). [The private provision of public goods via dominant assurance contracts](https://mason.gmu.edu/~atabarro/PrivateProvision.pdf). *Public Choice*, 96(3–4), 345–362.
24. Garratt, R. J., & van Oordt, M. R. C. (2023). [Why fixed costs matter for proof-of-work–based cryptocurrencies](https://doi.org/10.1287/mnsc.2023.4901). *Management Science*, 69(11), 6482–6507.
25. Office of the Director of National Intelligence, Office of the National Cyber Director, National Security Agency, Cybersecurity and Infrastructure Security Agency, & National Institute of Standards and Technology (2026). [USG follow-up joint statement on post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/). 30 December.
26. National Institute of Standards and Technology (2024). [*Stateless hash-based digital signature standard*](https://doi.org/10.6028/NIST.FIPS.205). FIPS 205, 13 August.
27. Poon, J., & Dryja, T. (2016). [*The Bitcoin Lightning Network: Scalable off-chain instant payments*](https://lightning.network/lightning-network-paper.pdf). Draft 0.5.9.2, 14 January.
28. Back, A., et al. (2014). [*Enabling blockchain innovations with pegged sidechains*](https://blockstream.com/sidechains.pdf).
29. Dandekar, P., Goel, A., Govindan, R., & Post, I. (2010, revised 2012). *Liquidity in credit networks: A little trust goes a long way*. [arXiv:1007.0515](https://arxiv.org/abs/1007.0515).
30. Reylé, C., Jardine, K., Fouqué, P., Caballero, J. A., Smart, R. L., & Sozzetti, A. (2021). [The 10 parsec sample in the Gaia era](https://doi.org/10.1051/0004-6361/202140985). *Astronomy & Astrophysics* 650, A201. Read as [arXiv:2104.14972](https://arxiv.org/abs/2104.14972). We used its catalog in the [update of 2023](https://doi.org/10.48550/arXiv.2302.02810), from [gruze.org/10pc](https://gruze.org/10pc/).
31. Cambridge Centre for Alternative Finance (2026). [*Funding Bitcoin's future: Paying for security as the block subsidy fades*](https://www.jbs.cam.ac.uk/faculty-research/centres/alternative-finance/publications/funding-bitcoins-future-paying-for-security-as-the-block-subsidy-fades/).
32. Haber, S., & Stornetta, W. S. (1991). [How to time-stamp a digital document](https://doi.org/10.1007/BF00196791). *Journal of Cryptology*, 3(2), 99–111.
33. Back, A. (2002). [*Hashcash: A denial of service counter-measure*](http://www.hashcash.org/papers/hashcash.pdf). 1 August.
34. Dwork, C., & Naor, M. (1993). [Pricing via processing or combatting junk mail](https://doi.org/10.1007/3-540-48071-4_10). *CRYPTO '92*, LNCS 740, 139–147.
35. Rubin, J. L. (2016). [*Decentralized utilization incentives in electronic cash*](https://hdl.handle.net/1721.1/105964). Master's thesis, Massachusetts Institute of Technology. Read without section 7.5, on attacks.
36. Gjermundrød, H., Chalkias, K., & Dionysiou, I. (2016). [Going beyond the coinbase transaction fee: Alternative reward schemes for miners in blockchain systems](https://doi.org/10.1145/3003733.3003773). *PCI 2016*.
37. Ergo Platform (2026). [Ergo's demurrage (aka storage rent)](https://docs.ergoplatform.com/mining/rent/). Documentation. The first rent fell due in July 2023 ([report for that month](https://ergoplatform.substack.com/p/ergo-monthly-wrap-up-july)).
38. ChainCatcher (2026). [Wang Chun: Neutral recycling long-term hibernation coin, can be included in mining rewards](https://www.chaincatcher.com/en/article/2310541). 5 December.
39. Ergo Developers (2019). [*Ergo: A resilient platform for contractual money*](https://ergoplatform.org/docs/whitepaper.pdf). Version 1.0, 14 May.
40. Buterin, V. (2014). [*A next-generation smart contract and decentralized application platform*](https://github.com/ethereumproject/wiki/wiki/%5Benglish%5D-old-ethereum-whitepaper). The first white paper of Ethereum, begun in November 2013 and replaced in April 2014. Read in the copy that Ethereum Classic keeps.
41. Buterin, V., Conner, E., Dudley, R., Slipper, M., Norden, I., & Bakhta, A. (2019). [EIP-1559: Fee market change for ETH 1.0 chain](https://eips.ethereum.org/EIPS/eip-1559). *Ethereum Improvement Proposals*, 13 April.
42. Roughgarden, T. (2024). [Transaction fee mechanism design](https://doi.org/10.1145/3674143). *Journal of the ACM*, 71(4). Read as [arXiv:2106.01340](https://arxiv.org/abs/2106.01340), version 3.
43. Chung, H., & Shi, E. (2023). [Foundations of transaction fee mechanism design](https://doi.org/10.1137/1.9781611977554.ch150). *Proceedings of the 2023 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA)*, 3856–3899. Read as [arXiv:2111.03151](https://arxiv.org/abs/2111.03151), version 3.
44. Babaioff, M., & Nisan, N. (2025). [On the welfare of EIP-1559 with patient bidders](https://doi.org/10.1145/3736252.3742616). *Proceedings of the 26th ACM Conference on Economics and Computation*, 740. Read as [arXiv:2502.20031](https://arxiv.org/abs/2502.20031), version 2.
45. Meisser, L. (2016). [Fee smoothing](https://www.mail-archive.com/bitcoin-dev@lists.linuxfoundation.org/msg03367.html). Bitcoin Development Mailing List, 26 January.
46. Zcash (2026). [ZIP 235: Remove 60% of transaction fees from circulation](https://zips.z.cash/zip-0235) and [ZIP 237: Network Sustainability Mechanism: Halving-preserving issuance](https://zips.z.cash/zip-0237). In force since 5 November 2026: Park, D., [Zcash's major network upgrade NU7 goes live on mainnet](https://www.theblock.co/news/defi/2026-11-06-zcashs-nu7-goes-live-435807), *The Block*, 6 November.
47. Haug, E. G. (2020). [The smallest possible money unit! When money crashes into the laws of physics](https://doi.org/10.1016/j.physa.2020.125143). *Physica A* 560, 125143. Read as the [preprint](https://vixra.org/pdf/1911.0120v1.pdf) of 2019.
48. Kelsey, J., Chang, S., & Perlner, R. (2016). [*SHA-3 derived functions: cSHAKE, KMAC, TupleHash and ParallelHash*](https://doi.org/10.6028/NIST.SP.800-185). NIST Special Publication 800-185, December.
49. Lamport, L. (1979). [*Constructing digital signatures from a one way function*](https://www.microsoft.com/en-us/research/publication/constructing-digital-signatures-one-way-function/). SRI International, CSL-98, 18 October.
50. Merkle, R. C. (1990). [A certified digital signature](https://www.ralphmerkle.com/papers/Certified1979.pdf). *CRYPTO '89*, 218–238. Written in 1979.
51. Bernstein, D. J., Hülsing, A., Kölbl, S., Niederhagen, R., Rijneveld, J., & Schwabe, P. (2019). [The SPHINCS+ signature framework](https://sphincs.org/data/sphincs+-paper.pdf). *ACM CCS 2019*.
52. Maxwell, G. (2013). [Really really ultimate blockchain compression: CoinWitness](https://bitcointalk.org/index.php?topic=277389.0). Bitcoin Forum, 19 August (the thread's first post).
53. Bonneau, J., Meckler, I., Rao, V., & Shapiro, E. (2020). [*Mina: Decentralized cryptocurrency at scale*](https://minaprotocol.com/wp-content/uploads/technicalWhitepaper.pdf).
54. Linus, R., & George, L. (2023). [*ZeroSync: Introducing validity proofs to Bitcoin*](https://zerosync.org/zerosync.pdf).
55. Neptune Cash (2026). [*Changelog*](https://github.com/Neptune-Crypto/neptune-core), version 0.20.0, 5 November.
56. Parano1d (2026). [Ethereum lessons from a live end-to-end PQ proof-native protocol](https://ethresear.ch/t/ethereum-lessons-from-a-live-end-to-end-pq-proof-native-protocol/25730). Ethereum Research forum, 16 August.
57. Peaster, W. M. (2026). [Starknet's L1 code is out, and it runs on proof of work](https://www.bankless.com/read/news/starknet-s-l1-code-is-out-and-it-runs-on-proof-of-work). *Bankless*, 9 December.
58. Wang, J., & Wang, H. (2019). [*Monoxide: Scale out blockchains with asynchronous consensus zones*](https://www.usenix.org/system/files/nsdi19-wang-jiaping.pdf). *NSDI 2019*.
59. d'aniel, & Todd, P. (2013). [Posts on security deposits](https://bitcointalk.org/index.php?topic=278122.msg2973895#msg2973895). Bitcoin Forum, 20 August.
60. Ruffing, T., Kate, A., & Schröder, D. (2015). [Liar, liar, coins on fire! Penalizing equivocation by loss of bitcoins](https://doi.org/10.1145/2810103.2813686). *ACM CCS 2015*, 219–230.
61. Decker, C., Russell, R., & Osuntokun, O. (2018). [*eltoo: A simple layer2 protocol for Bitcoin*](https://blockstream.com/eltoo.pdf). Blockstream, May.
62. *Code civil des Français* (1804). Articles 1 and 2. [Original text](https://fr.wikisource.org/wiki/Code_civil_des_Fran%C3%A7ais_1804/Texte_entier), Wikisource (in French).
63. Sattath, O., & Wyborski, S. (2023). [*Protecting quantum procrastinators with signature lifting: A case study in cryptocurrencies*](https://arxiv.org/abs/2303.06754). arXiv:2303.06754, version 2, July 2024.
64. Bitcoin Wiki. [Agent](https://en.bitcoin.it/wiki/Agent). Read in December 2026. And Hearn, M. (2012). [Autonomous agents](https://bitcointalk.org/index.php?topic=60198.0). Bitcoin Forum, 19 January.
65. Li, S., Zhang, C., Yu, H., Hou, Y. T., & Lou, W. (2026). *ClawCoin: An agentic AI-native cryptocurrency for decentralized agent economies*. [arXiv:2604.19026](https://arxiv.org/abs/2604.19026). Read without its analysis of attacks.
66. Infante, A. (2015). [So you want to build an interplanetary cryptocurrency](https://coinreport.net/want-build-interplanetary-cryptocurrency/). *CoinReport*, 9 February.
67. Bansal, D. (2019–2021). *Bitcoin astronomy*, three essays: [The law of hash horizons](https://www.unchained.com/bitcoin-astronomy/the-law-of-hash-horizons), [Kardashev money](https://unchained.com/bitcoin-astronomy/kardashev-money) and [Beyond humanity](https://unchained.com/bitcoin-astronomy/beyond-humanity). Unchained.
68. Lopin, L. (2026). [*InterPlanetary Atomic Swaps (IPAS): On-chain hash time-locked contracts as a settlement primitive for the Earth–Mars economy*](https://www.marscoin.org/papers/ipas.pdf). Marscoin Foundation, April.
69. Puente, J. E., & Puente, C. (2025). *Bitcoin as an interplanetary monetary standard with proof-of-transit timestamping*. [arXiv:2508.20591](https://arxiv.org/abs/2508.20591).
70. Shapiro, M., Preguiça, N., Baquero, C., & Zawirski, M. (2011). [Conflict-free replicated data types](https://doi.org/10.1007/978-3-642-24550-3_29). *Stabilization, Safety, and Security of Distributed Systems (SSS 2011)*, LNCS 6976, 386–400. Read as their longer [report](https://inria.hal.science/inria-00609399v1/document).
71. Nakamoto, S. (2010). [Re: Transactions and Scripts: DUP HASH160 ... EQUALVERIFY CHECKSIG](https://satoshi.nakamotoinstitute.org/posts/bitcointalk/126/). Bitcoin Forum, 17 June.
72. Wood, G. (2016). [*Polkadot: Vision for a heterogeneous multi-chain framework*](https://github.com/w3f/polkadot-white-paper). Draft 1, November.
73. Al-Bassam, M. (2019). *LazyLedger: A distributed data availability ledger with client-side smart contracts*. [arXiv:1905.09274](https://arxiv.org/abs/1905.09274).
74. conduition, Heilman, E., Kudinov, M., Kurbatov, O., Nick, J., & remix7531 (2026). [BIP 363: SHRINCS: A compact hash-based signature scheme](https://github.com/SHRINCS/bips/blob/shrincs-bip/bip-0363.md). Draft, version 0.2.0.
75. Kumar, S., & Sahay, M. (2026). *Do Bitcoin holders move quantum-exposed coins? Evidence from key-level exposure and flows, 2009–2026*. [arXiv:2612.26891](https://arxiv.org/abs/2612.26891).
76. Carlsten, M., Kalodner, H., Weinberg, S. M., & Narayanan, A. (2016). [On the instability of Bitcoin without the block reward](https://doi.org/10.1145/2976749.2978408). *ACM CCS 2016*, 154–167. Read in the authors' copy.
77. Ethereum.org (2026). [Ethereum energy consumption](https://ethereum.org/energy-consumption/). Updated 28 July 2026.
78. Buterin, V. (2014). [Proof of stake: How I learned to love weak subjectivity](https://blog.ethereum.org/2014/11/25/proof-stake-learned-love-weak-subjectivity). *Ethereum Foundation blog*, 25 November.
79. Pagnotta, E. S. (2022). [Decentralizing money: Bitcoin prices and blockchain security](https://doi.org/10.1093/rfs/hhaa149). *Review of Financial Studies*, 35(2), 866–907. Read as its [accepted version](https://skbi.smu.edu.sg/sites/skbi.smu.edu.sg/files/Research/Decentralizing%20Money%20Bitcoin%20Prices%20and%20Blockchain%20Security.pdf) of September 2020.
80. Jermann, U., & Xiang, H. (2025). [Tokenomics: Optimal monetary and fee policies](https://doi.org/10.1016/j.jmoneco.2025.103808). *Journal of Monetary Economics*, 155, 103808. We read the version of June 2024.
81. Bailer-Jones, C. A. L. (2026). [The physics of interstellar travel](https://arxiv.org/abs/2611.10651). arXiv:2611.10651. An article based on his [book of the same name](https://doi.org/10.1017/9781009700429).
82. Todd, P. (2022). [Surprisingly, tail emission is not inflationary](https://petertodd.org/2022/surprisingly-tail-emission-is-not-inflationary). 9 July.
83. Office of the Comptroller of the Currency. [*What can you tell me about state unclaimed-property programs?*](https://helpwithmybank.gov/help-topics/bank-accounts/opening-closing-inactive-bank-accounts/inactive-accounts/inactive-unclaimed-programs.html) Last reviewed in April 2021. And National Association of State Treasurers. [*Preserving the right of owners to recover unclaimed property*](https://nast.org/wp-content/uploads/preserving-the-right-of-owners-to-recover-unclaimed-property-from-states-in-perpetuity.pdf).
84. Kahn, C. M., van Oordt, M. R. C., & Zhu, Y. (2024). [Best before? Expiring central bank digital currency and loss recovery](https://doi.org/10.1111/jmcb.13208). *Journal of Money, Credit and Banking*, 58(3), 787–819, printed in 2026. Read as a working paper of 2021.
85. Bitcoin Wiki. [Block size limit controversy](https://en.bitcoin.it/wiki/Block_size_limit_controversy). Read in December 2026.
86. Glance, D. (2017). [Bitcoin splits and Bitcoin Cash is created. Explaining why and what happens now](https://doi.org/10.64628/AA.yqc3xudue). *The Conversation*, 1 August.
87. Mundell, R. A. (1961). [A theory of optimum currency areas](https://www.aeaweb.org/aer/top20/51.4.657-665.pdf). *American Economic Review*, 51(4), 657–665.
88. Chainalysis (2022). [Vulnerabilities in cross-chain bridge protocols emerge as top security risk](https://www.chainalysis.com/blog/cross-chain-bridge-hacks-2022/). 2 August.
89. Bailis, P., Fekete, A., Franklin, M. J., Ghodsi, A., Hellerstein, J. M., & Stoica, I. (2014). [Coordination avoidance in database systems](https://doi.org/10.14778/2735508.2735509). *Proceedings of the VLDB Endowment*, 8(3), 185–196. Read in the [extended version](https://arxiv.org/abs/1402.2237).
90. Cambridge Judge Business School (2025). [Cambridge study: Sustainable energy rising in Bitcoin mining](https://www.jbs.cam.ac.uk/2025/cambridge-study-sustainable-energy-rising-in-bitcoin-mining/). 28 April.
91. Bonneau, J. (2016). [Why buy when you can rent? Bribery attacks on Bitcoin-style consensus](https://doi.org/10.1007/978-3-662-53357-4_2). *Financial Cryptography and Data Security: Workshops*, 19–26.
92. Vorick, D. (2018). [The state of cryptocurrency mining](https://medium.com/obelisk-blog/the-state-of-cryptocurrency-mining-2d8521bd754a). *Obelisk blog*, 13 May.
