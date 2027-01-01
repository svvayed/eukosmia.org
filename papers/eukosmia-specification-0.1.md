# The Eukosmia Specification

*Every rule of the currency, with its numbers and the reason for it*

SVVAYED

**Comments, corrections and contributions are very welcome: contact@eukosmia.org**

*Version 0.1, 1 January 2027.* This document belongs to the whitepaper, *Eukosmia: An Interstellar Currency for Self-Sovereign Superintelligence* [1]. The whitepaper says what the currency is for and why it looks as it does. This one says exactly what its rules are. The design may still change, and the currency's code has not been written yet. Claude, a model made by Anthropic, did most of the work. The author has read the rules, but no expert has checked them yet. A new version appears together with each new draft of the whitepaper, and the earlier ones stay up as they were.

**There is nothing to buy.** No coins exist, and none will exist before the launch.

## Part 1. How to read this specification

A *rule* is something that every node checks before it accepts a block. Right now, there are fifty of them, and we are still developing them. They are sorted under ten sentences and a last group about changes, and nothing else is a rule. Five only spell out what follows from others, and say so. Thirteen come into play only once there is a second world, or a layer above the chain (2.4 to 2.6, 3.5, 4.5, 5.4 to 5.7, and everything under 9). The other 32 are enough for one world alone. (How a payment or a block is written down, byte by byte, will be settled with the code, and will bring a few small rules of its own.) Below each rule stands the strongest reason that we know today, and then the strongest that speaks against it. (Against 2.1 and 7.3, we know of nothing.) Part 4 lists whatever is not settled yet in the rules. Most of it is marked as *open* in its rule, too. If you miss a rule here, or find one that says something other than the whitepaper, please tell us.

*Section* always means a section of the whitepaper, unless another paper is named, and *Part* a part of this document.

**A few words that come up everywhere.**

- An *SI* is a superintelligence, which used to be called an artificial intelligence.
- A *tick* is one beat of the hydrogen line, of which there are 1,420,405,751.768 in a second. Nearly every length of time in the rules is a power of two of them.
- A *day* is one of the chain's own days: 2^47 ticks, some 27.5 hours, the power of two that comes closest to a day on Earth. At first, it has 16,384 blocks. The *dormancy period* is 2^60 ticks, 25.72 years.
- A *lock* is what a payment has to open to spend a coin. A *box* is a coin that can be topped up, and whose lock asks for a proof that some program has been followed. For another world, or for a layer above the chain, it is our note of how much may still come back from there (4.5).
- A *gift* is a payment from one ledger to another. It goes one way, and nobody waits for an answer.
- The *base fee* is what the rules ask for room in a block (6.1), and for each new entry on the list of coins (6.4). A *tip* is what somebody adds for whoever finds the block.
- The *prizes* are a pot for whoever breaks a weakened copy of our hash function (10). A *channel* is a coin that two people share out between them by signing balances, without the chain (3.4).
- A *near miss* is a hash that almost met the target. A *stale block* is a good block that lost the race against another one.
- A *world* is any place that keeps a ledger of its own. Its *heartbeat* is the message that keeps its box here awake.
- Our *low mark* is a yardstick of our own for what the miners earn: every 24 hours, a millionth of all the coins in use, or 0.037% a year. No rule uses it, and it is no promise that this is enough.

## Part 2. The rules, each with its reason

### 1. New coins come out on one ledger, by one formula, and the formula has a limit

None exist before the first block, and on all worlds together there are never more than some 110 billion. The formula that they follow on the way there is provisional (1.2). Nobody can hurry them, neither by mining more nor by a vote.

**1.1** Every amount is a whole number of electrons, and a coin is 10^60 of them. Where a formula gives a fraction, it is rounded down, and what that leaves over is not lost.

*Why?* Whole numbers come out the same on every machine, and fractions do not. Two nodes that differ by one electron would split the chain. There are 10^60 electrons in a coin so that the smallest unit never gets too coarse: even if a coin were worth all that the Sun gives off in a thousand years, an electron would be worth less than erasing a single bit.

*What speaks against it?* Nobody can picture a number with 60 zeros. That is what the names in steps are for (cluster, globular, and the weights below a coin).

**1.2** How many of the 2^236 electrons are still to come follows from the chain's own clock (7.1) by one formula, and after 412 years none are. They come out on Earth's ledger alone. When *c* ticks have passed since the first block, 2^236 · (1 − *c*/2^64)^11 electrons are still to come. 2^64 ticks are 412 years, or 16 dormancy periods, and then all electrons are out. (*Provisional:* the formula. We have compared two dozen, and this is the one that we are considering now. Section 6 of the whitepaper says what we want from it.)

*Why?* *A formula:* between stars nobody could adjust the supply in time, because news takes years. And if every world could make more, the gain would be its own and the loss everybody's ([2], section 9). *The limit:* nobody can print money, and in deep time any steady growth would bury what people have saved. *A smooth curve:* there should be no day on which the new coins are cut in half, as on Bitcoin, or stop at once. *An end:* work earns new coins only up to 26 light-years away, because no box here stays awake for a world farther out (4.5). So they should end about when the first settlers get farther than that. By our estimate, the most promising ships of known physics take some 270 to 430 years for it, and nobody has built one yet (Appendix B of the whitepaper). If new coins went on forever, everybody in the galaxy would pay for them, and only the miners around Earth would get them. With an end, no ledger stays special, and rules 1.3 and 5.5 to 5.7 have nothing left to do one day. *The 412 years and the 11 in the formula above:* 412 years are a power of two in ticks, and 16 times a number that we have already, the dormancy period. With the 11, each day brings eleven times as much as if the coins still to come were spread evenly over the days that are left, and 51% of all coins come out in the first dormancy period. No other whole number comes closer to half. That lies between what is best for the holders and what brings the miners the most. If all our coins were worth as much as all bitcoins, our miners would earn five times as much at Bitcoin's present age, and if nobody ever lost a coin, our low mark would hold for 146 years. *One ledger:* nobody knows beforehand how much work will be done where. So if the new coins were shared out among the worlds, the same work would earn more in one place than in another.

*What speaks against it?* Whoever comes early gets more coins for the same work, and the 11 in the formula above is a judgment and not a calculation. With 22, holders would give up less of their share to the miners (1.7% a year in place of 2.5%, from the tenth year to the sixtieth), but 42% of all coins would be out after ten years, and not 24%. With 5, they would give up 3% a year. But as a share of the money in use, the miners would get some 60% more between the years 30 and 100, so a currency that stays small would have enough for longer. *And whoever comes late?* A ledger that begins in year 100 finds less than 5% of the coins still to come, and one that begins in year 200 finds next to none. *And the end?* Nobody knows how fast anybody will spread through space. But an error matters little: after 270 years, only one coin in 126,000 is still to come. And nobody can add money when people suddenly want more of it, so the price swings.

**1.3** The new coins of a day pay the miners of that day, less what goes to other worlds for theirs (5.7) and what stale blocks would have paid (5.3). How many there are is known before the day begins. *(Follows from 5.3.)*

*Why?* The miners protect everybody's money, and in the first decades new coins are nearly all that pays them. Work is also the only thing that nobody can fake: if new coins went to people, one person could pose as a thousand. The sum is known beforehand, so nobody can influence it. And nobody has to own all the coins at first and sell them.

*What speaks against it?* It makes electricity the way to new money. That is the price of not having to ask anybody who is who.


### 2. Nothing pays out more than it has taken in, and everything counts once

This holds for a payment, for the *box* of another layer or another world, and for a world as a whole. So no coin is made from nothing (rule 1 is the only source), and none can be spent twice.

**2.1** The coins and gifts that a payment makes, what it adds to the prizes, its base fee and its tip come to just what it brings in: what the coins that it spends are worth on the day of the block (4.1), among them gifts that have come in from another ledger (9.2), and what it takes out of the prizes (10.2). If something of it comes to belong to nobody, such as a lost deposit (3.3), that counts among what it makes.

*Why?* Otherwise anybody could make money out of nothing. In August 2010, a single payment on Bitcoin that slipped past this check made 184 billion coins.

**2.2** A coin can be spent once, and only from the block after the one that made it. There is no other wait. (What a miner earns becomes a coin only when the day is over, see 5.3.)

*Why?* Spending the same coin twice is the one cheat that digital money without a bank has to rule out. *Only from the next block on,* because then each payment can be checked by itself, and by many processors at once. The order within a block makes no difference, so nobody gains by changing it, and whoever puts a block together has little more to do than sort by price. *And no longer wait,* because that would only protect people who have chosen to take fresh coins without waiting.

*What speaks against it?* Bitcoin makes miners wait for 100 blocks. Ours wait until their day is over. But for the day's last coins that is a single block. If it gets replaced, all of the day's coins change a little. So our wallet waits for the usual 140 blocks.

**2.3** A box never pays out more than lay in it before the block's payments, or comes into it with the same payment. The prizes never pay out more than lay in them before the block's payments (10.2). *(Follows from 2.1, 2.2 and 4.5.)*

*Why?* So whatever goes wrong on another world, or in a program that somebody wrote for a second layer, it can never cost more than what was sent there.

*What speaks against it?* If something is missing over there, whoever comes home last gets nothing. Our ledger cannot mend that by paying everybody the same share, because it knows only what the proof tells it, and a broken ledger can name any total. The program over there can, because it sees all of its coins (Part 3, step 20).

**2.4** What one ledger has given to another counts once. Its messages name the sum of everything that it has ever given there, and only what is new in that sum moves.

*Why?* With sums, the next message makes up for one that got lost, and an old one that is handed in again changes no sum. So no gift needs a number, and no ledger has to remember which ones it has seen (Shapiro and others [3]).

*What speaks against it?* If a ledger's count is ever wrong, it stays wrong, because a smaller sum changes nothing. But no box pays out more than lies in it (2.3).

**2.5** A world can pass on only what the ledgers show that it has received. To a world that has a box here too, it can give no more than its own box here still allows (4.5). Two worlds can also keep boxes for each other (9.4). Coins that came that way do not count here, because our box has no note of them. (On our ledger, this rule follows from 2.3. For a gift that goes straight from one world to another, the ledger that takes it has to check it for itself.)

*Why?* It keeps counterfeit money out without anybody having to ask back and wait for years. And it is the best that can be had: among all rules that decide immediately, go only by the payment's own past, and keep counterfeits out, this is the only one that nothing can be added to (proven, and checked by a computer).

*What speaks against it?* Honest coins whose proof is still on its way have to wait, too. And between two other worlds, a message counts by its sums, whole or not at all. So a single gift that is not covered holds up every honest one beside it and after it. (A good program never lets one into a message.)

**2.6** The work of a block, or of a near miss, counts for one ledger only, the one that it names.

*Why?* Otherwise the same work would be paid on every world at once, and somebody could attack a small chain with work that a large one is already paying for.

*What speaks against it?* Work that counts twice (*merged mining*) would lend a young ledger Earth's protection for free. But then Earth's miners could overrule it for free, too.


### 3. Only whoever can open its lock can move a coin

The menu of locks is short: signatures, dates, waiting times, secrets, deposits, and boxes that open for a proof that some program has been followed. So no rule lets anybody freeze money or seize it, us included. No programs run on the chain itself. But a box can go by any program, so whatever the menu lacks can be built on a layer above.

**3.1** Two kinds of signature count: SLH-DSA-SHAKE-128s, and LMS with SHAKE256 (and later ones, see 11.3). Whatever is signed carries a label that says what it is and for which chain, so no signature can count for something else. (Which forms of LMS count, and where the label goes, stands in Part 7.)

*Why?* Both rest on nothing but the hash function that mining and the fingerprints use anyway, and both are finished public standards. A quantum computer could break the signatures that most currencies use today, and these are built to resist one [4]. Two, because the key of the first may be copied without danger, and signatures of the second can be only a third as large.

*What speaks against it?* A payment takes 8,200 bytes, almost forty times as much as on Bitcoin. And if the hash function falls, everything falls together: signatures, mining, fingerprints and proof. That is what the alarm is for (10). We take that risk on purpose, because a second function in every lock would nearly double what every payment weighs. And the short kind is unsafe the moment one of its keys signs twice at the same count, so NIST allows it only in a sealed device that never lets the key out (SP 800-208).

**3.2** A lock can ask for a signature, for some number of signatures out of several, for a secret of 64 bytes that belongs to a given fingerprint, for a day to have come, or for the coins to have lain untouched for a given time. Both are counted in the chain's own days (7.1). (For a box, the time runs from the newest block of ours that a message from its ledger, or the payment that opened it, had named before this block, as in 4.5. It does not run from the last payment into the box. Otherwise, somebody could stop it from ever running out by paying in single electrons. In either case, the time is the `age` of step 4 in Part 3.) These can be combined. (For secrets, only SHA3-512 counts, see 8.1. So a direct swap with bitcoin belongs on a layer above, see 3.5.) If several coins of a payment lie under the same lock, showing once what opens it is enough. (How long each of them has lain untouched counts for each by itself.)

*Why?* These few are enough for heirs, shared wallets, channels, savings with a wait, and safe swaps, and each can be checked in a moment. *Why not Bitcoin's hash function as well?* Every node would have to carry it in deep time, for the sake of one other currency. *Why once is enough:* a signature covers the whole payment, so a second one under the same lock would say nothing new. Without this, a miner who gets a coin a day would need 210 kilobytes to spend a month of pay, and not some 8. (Nervos and Cardano do it this way.)

*What speaks against it?* "Allow as much as possible" would ask for any condition at all. That is what 3.5 is for.

**3.3** A lock can also be a deposit, which is lost if its key ever signs two different statements about the same thing, such as two payments with the same coins. (What a statement is about stands in it, so any program can compare the two.) Anybody who finds them can show them to the chain, for as long as the coins lie behind that lock. Its owner can take them back only once they have lain untouched for a time that the lock names. What is lost belongs to nobody (4.3).

*Why?* It makes a lie expensive where nobody can wait for the truth: with somebody who runs a fast layer, or who sends a gift straight from star to star. And it needs no judge, because the two signatures are the proof.

*What speaks against it?* A wallet that runs twice by accident loses its deposit. So the wallet keeps the keys for deposits apart, in one sealed place. And whoever shows the two signatures gets nothing for it, because otherwise the cheat would show them himself. And once the wait is over, the owner can take the deposit back on any day, so whoever relies on it checks that enough of the time is left, and the owner renews it now and then by paying it to himself.

**3.4** In a channel, the newest balance that both sides have signed takes the place of all older ones. Each balance carries a number, and one that is handed in can be replaced by one with a higher number, until a wait that the lock names is over. (Such a balance is signed without naming the coin that it spends, but with how much that coin holds, and only with keys that the lock marks for that. It opens that one coin only, even if others in the payment lie under the same lock.) In a one-way channel, the next link of a hash chain can stand for the payer's signature, and only the payee can close with one, under his own signature.

*Why?* The chain itself carries 5 to 11 payments a second. A channel allows thousands between two wallets, with only two entries on the chain. And because the newest balance replaces all older ones, handing in an old one by mistake costs at most what has come in since. (On Bitcoin's Lightning, it can cost everything.) In a one-way channel, a link of 64 bytes stands for a signature of 8,000.

*What speaks against it?* Somebody has to watch the chain while a channel is open.

**3.5** A box can ask for a proof that a program has been followed, the one that was named when the box was opened. Such a proof counts like a signature, so a box can ask for several keys, as any lock can (3.2). The program can be any that is written for one of the few proof systems that the chain accepts. (*Open:* which those are.) Whoever wants other programs later moves the coins into a new box.

*Why?* Nobody can foresee what people will want to do with money. So one rule lets anybody build it on top, in any program: second layers, privacy, contracts, other worlds. The base does not have to know what the program does. It is the rule that makes the whole design as permissive as it is.

*What speaks against it?* The proof systems are young: none is a finished standard yet, and seven of the nine that we have looked at have had a flaw. But a flaw costs only what lies in the boxes that rely on it (2.3), and a box can ask for a second key of another kind. (Our wallet does, until a proof system is a finished standard, see Part 5.) Whoever holds that second key can refuse, and one day it is gone. So the lock should have a way without it once no message has come for a while, such as 30 days (counted as in 3.2): for another world the proof alone, and for a layer on Earth a proof that sends everybody home by its last accounts (Part 6). (For another world, that comes on top of the light's way there and back, because the newest block of ours that its messages can name is that old.) And each proof system that the chain accepts is code that every node carries for as long as a box relies on it.

**3.6** Beyond that, a payment has room for one fingerprint of 64 bytes and for no other data, and no program runs on the chain itself. (What opens a lock, a message from another ledger, and a claim to a prize do not count as data here, because the chain checks them.)

*Why?* Nobody who runs a node should have to store or pass on somebody else's files. And a program on the chain itself would have to be run by everybody, so everybody would pay for it. This is money, and not an archive, so it is simply not made for more. One fingerprint is enough to date any document, however large. (Without any slot, people would hide it in made-up locks, and those stay on everybody's list for 51 years.) If our own hash function ever moves to longer fingerprints, the slot grows with it.

*What speaks against it?* Since the fee goes by size, a file would do little harm to the disks. And whoever really wants to can hide data in made-up locks. He pays for the bytes and for each entry on the list (6.1, 6.4), and after 51 years it is off the list.


### 4. What nobody moves begins to decay after 26 years, and pays the miners

After 51 years it is gone. Any payment starts its time anew, even one to oneself.

**4.1** For one period *T* of 25.72 years, its *dormancy period*, a coin is worth all of its amount. When it has lain untouched for *t* years, and *t* is more than *T*, it is worth 1 − (*t*/*T* − 1)^2 of it, and after two periods nothing. Then it leaves the list of unspent coins. (Only whole days count.)

*Why?* Coins get lost all the time, and nobody ever brings them back. In deep time, nearly all of them would lie dead on a list that every node has to keep, behind old locks that somebody learns to break one day, and the miners would have nothing left but fees. This rule turns what is lost into what protects the rest, without new money, and without taking a coin from anybody who shows up once in 26 years. *Why 26:* on Bitcoin, nearly all coins that move again at all do so within eleven years, and this is more than twice that. It is also a generation, and nearly everything else that is slow goes by it. With half of the 26 years, deals between stars would fall just short of the distance at which the stars around us hang together. *Why slowly:* with a hard cutoff, one day late would cost everything, and on the last day the miners could win the whole coin by holding up its renewal. Of all rules that are done with a coin after 51 years, and by which each further day costs only a little more than the day before, ours leaves the owner the most, on every day (proven, see Part 6).

*What speaks against it?* "It is my money, and you take it because I was silent." It hurts whoever cannot move for 26 years, like the crew of a lost ship. The strongest that we know: a small stream of new coins forever would hold the miners at our low mark as well, and take only 0.04% a year from everybody, in place of everything from somebody who is only asleep [5]. But it would leave the old locks and the long list. Section 6 has the whole case.

**4.2** The time of the coins that a payment leaves behind begins on that day, however old the ones were that it spent. Locked coins age like all others, and every coin ages by the clock of the ledger on which it lies. *(Follows from 4.1.)*

*Why?* A single sign of life in 26 years is enough. Locked coins age as well, because otherwise the money in every forgotten deal would lie there forever. And a ledger can go only by its own clock, because the time on another world gets here years late.

*What speaks against it?* A wallet that renews by itself keeps its coins awake for as long as it runs, even if nobody is left who owns them. And long deposits and channels need a renewal. Both sides can sign it on the first day. Between stars, coins that stay locked until an answer is back reach only 13 light-years. A copy without the decay would reach farther.

**4.3** What belongs to nobody ages like a coin that nobody can move. That goes for base fees (6.2), for lost deposits (3.3), for what stale blocks would have paid (5.3), and for whatever cannot be divided evenly. (The prizes have a way back of their own, 10.1.)

*Why?* One rule does for everything that way. And because such money comes back slowly, decades later, nobody gains by bringing it about: no miner earns anything by filling blocks with payments to himself, or by making somebody else's block go stale.

*Where is it, if nobody owns it?* On the ledger, as a number without a key, one for each day. Every full node works out for itself how much of it has decayed, and rejects a block that says anything else (8.1). So nobody can spend it, and nobody can keep it from decaying.

*What speaks against it?* The miners wait 26 to 51 years for it. In the first 26 years, that is 4% less for them if one block in 25 goes stale, and 17% if one in six does. It comes back later.

**4.4** A payment names a day that is over, and its signature, or for a box its proof, covers the last block before that day was over. (On the chain's first day no day is over yet, so the very first block stands in.) From there it counts for one period, so at most 8,192 whole days may lie between that day and the day of the block that takes it in. It can also name the number of a block in the chain, stale ones not counted, before which it does not count yet. (The very first block has the number 0.)

*Why?* Without this limit, one evening of signing could keep the coins of the dead awake forever, and 4.1 would be empty. One period is also the most that any rule can allow if nothing is to be left three periods after an owner's last evening of signing (proven, see Part 6). And no signature should stay dangerous forever, like a check from a hundred years ago that somebody finds and cashes. But 26 years are long enough for an owner to leave a signed renewal with a friend and stay away for 51 years. And because the signature covers a block, it counts only on the chain that has this block, so after a split nobody can copy a payment from one side to the other.

*What speaks against it?* Satoshi turned down payments that expire in 2010, because a payment on its last day could vanish if the newest blocks are undone. With 26 years of notice, that hardly ever comes up.

**4.5** What lies in a box is no money, but a note of how much may still come back from another ledger. The coins themselves are over there. The note has the same two limits as a coin, and from one day to the next, it loses the same share as a coin of its age. But what runs out this way pays nobody. Any payment into the box, any gift from another box (9.4), and any message from its ledger (3.5, 9.3), starts its time anew. But if the newest block of ours that these messages, or the payment that opened the box, have named is more than a period old by then, the box's time starts where that period ended. (So without news, nothing keeps it awake for longer than two periods.)

*Why?* Otherwise the notes of dead worlds and dead layers would lie here forever, and whoever wanted his savings never to decay would call them a world. One rule does for worlds and layers, because nobody can tell from here which of the two a box is. It goes by the block that a message names, because somebody could write a stack of messages in one evening and have a small program hand them in forever. And no chain can tell a message that was held back from one that has come from far away. (Of all rules that keep both limits, ours leaves the most in the box, on every day. That is proven, see Part 6.) *Why does it pay nobody?* Any rule that pays somebody here when a box runs out, or takes coins away over there, leaves people here with a larger share of all coins, and so with a reason not to listen (proven). Besides, the coins still exist over there, so whoever paid them out here would make them a second time. And nobody may gain by keeping a world's messages out.

*What speaks against it?* What dies with a world is gone for good, and no miner gets it. So between worlds, even our units get scarce in the end (after some 70 times as long as a world lasts on average, if each takes all of its coins along), and a new version has to split them. A world that has been silent for too long keeps its coins, but they are another money from then on. And this rule limits one step to 26 light-years. Farther out, coins go from neighbor to neighbor (Part 7).

**4.6** What decays on a day pays the miners of that day, less a sixteenth for the prizes (10.1) and what stale blocks would have paid (5.3). (What runs out in a box pays nobody, see 4.5.) *(Follows from 5.3.)*

*Why?* The miners protect the ledger on which the lost coins lay, and nobody has to decide who else should get them. Once the new coins run out, this is nearly all that pays them. (Fees alone would bring a thirteenth of our low mark.) It goes out the same day, so there is no pot that somebody would have to guard.

*What speaks against it?* The miners decide what gets into a block, so they gain by every renewal that they keep out. It takes more than half of them together, in front of everybody, and for 13 years it brings nothing (Appendix B of the whitepaper, on section 6). But in the long run an eighth of all coins, held up in that way, would be worth as much to them as all their pay to come.


### 5. Pay goes by work, and by nothing else

New coins and decayed ones are shared out among the miners by the work that they can show. *Near misses,* hashes that almost met the target, count as well. No deposit, office or name earns anything.

**5.1** Miners look for a hash below a target, as on Bitcoin, but with another hash function: cSHAKE256, with a label of our own. (The function is our working choice. We will compare it with the alternatives once more before the rules are final.)

*Why?* SHA-3 is a public standard that came out of an open contest, and nobody has found a weakness in it that matters here. And because of the label, the machines of other currencies probably will not fit ours on the first day. (Graphics cards will.) Had we taken Bitcoin's hash function, its machines could overrun us within minutes.

*What speaks against it?* At first, graphics cards do the work, and anybody can rent those by the hour. So in the first years, hardly anything protects the chain but what its miners earn (Appendix B of the whitepaper, on section 11).

**5.2** A near miss is a hash that is not good enough for a block, but meets a target 64 times as easy as the one that the block on which it builds has met, whatever its own time says. A block names the near misses and the stale blocks that have come in, each of them once, at most 16 blocks after its own place in the chain, and no more than 1,024 in all. A near miss may also build on blocks that went stale, up to three of them in a row, if these have been named as well. A stale block that has been named counts as a near miss in everything: it is paid, it votes, and it answers (7.4, 7.5). (Like a block, both have to keep the rules, as far as a node can see that. The blocks of the chain itself do not count as near misses. No node can tell whether a block has left some out, but that gains nobody anything, because another block soon names them.)

*Why?* Somebody with a millionth of all the mining would find a block only once in ten weeks. Near misses pay him about once a day, so he does not need a pool, and with large pools a few people decide what gets into the blocks. Near misses count even if they come in late, so a slow line costs hardly any pay: at most 1%, and not twenty times as much. (Stale blocks count so that somebody hands them in, because the clock needs them, 7.1.) *Why 64 times easier:* his pay then swings by a fifth from month to month, for 9,600 bytes a block. *Why 16 blocks:* a minute and a half is enough for every line.

*What speaks against it?* The more people mine, the rarer each one's near misses. One machine among five million, as on Bitcoin today, would find one in five or six days, and its pay would swing by nearly half from month to month. So it does better in a pool, and a pool also saves it the work of running a node. On Monero, a pool without an owner pays evenly and takes no fee. Still, three ordinary ones had 60% of the mining in October 2026.

**5.3** A day's pay has three parts: its new coins, less what goes to other worlds (5.7); what decays on it, less a sixteenth for the prizes; and what comes back from the prizes (10.1). All of that is divided evenly among the day's blocks, the stale ones included. A twentieth of a block's part goes to whoever finds it, and so do its tips. The rest of what all blocks of the chain stand for on that day goes in equal shares to the near misses and the stale blocks that they have named. When the day is over, each lock gets one coin for everything that it has earned, with the date of that day. Whoever has found a stale block is paid as for a near miss. But what the block itself would have handed out belongs to nobody (4.3), and so does the twentieth of the very first block, which nobody else could have found.

*Why?* Whoever leaves out the near misses of others gains nothing, because another block soon names them. And a miner who keeps to one lock gets one coin a day in place of hundreds of crumbs. The finder's twentieth is there so that somebody has a reason to put a block together and send it off at once. If the pay of stale blocks were shared out as well, large miners would gain by hiding blocks.

*What speaks against it?* Pay comes once a day, so on the first day nobody can pay with anything. And nothing keeps a miner from using a new lock for each near miss. If all did, their coins would make the list longer by another 33 gigabytes a year, as much again as all payments may (6.4). So our mining program keeps to one lock for a month, then gathers its coins with a single signature (3.2), and takes a new one.

**5.4** For the first ten years (3,200 of the chain's days), only work on Earth's ledger earns new coins. (A report of work from elsewhere counts only if the block of Earth's that it names is from a later day, see 5.6.) This is the training wheel.

*Why?* The young chain needs all of its miners, and the check of faraway work is the one part that nobody can try out for real yet. Ten years is about as long as Bitcoin needed until the last critical flaw that we know of was found (9.7 years). It is the only training wheel, and it takes itself off.

*What speaks against it?* It makes Earth a special case for ten years. But nobody lives anywhere else yet.

**5.5** After that, work on other ledgers earns them, too. A world's heartbeat (9.3) then also names all the work that the blocks of its ledger have ever held, with a proof. (Only work with our own hash function counts. Stale blocks that the ledger there has named count as well, and near misses add nothing.) The proof comes from one program that is the same for all worlds, and not from one that the box names (3.5). (*Open:* that program.) The first such message only sets the mark, each later one moves it, and one that names no more than an earlier one changes nothing. (A world whose box lies with a neighbor, and not here, earns none here.)

*Why?* Otherwise Earth would keep a monopoly on new money until the last coin is out, and that should dissolve slowly. It has to stand in the first block, because Earth's miners would hardly agree to share later on. And one program checks all worlds, because otherwise somebody could write one that reports work that nobody did.

*What speaks against it?* Nobody lives out there yet, so these three rules (5.5 to 5.7) make the coin more complicated today for a need that may turn out differently.

**5.6** For work that is new, Earth's ledger books a sixteenth less than the same work earns here in new coins. It goes by the average of the last 8 of the chain's days (9 of ours). If the average was lower over any 64 days in a row (73 of ours) that have ended since that world last reported new work, it goes by the lowest of these. (The average counts only the new coins that reached a miner here, but the work of all blocks, the stale ones that have been named included. A report dates from the block of Earth's that it names.)

*Why?* A sixteenth less, so that nobody on Earth gains by pretending that his machines stand on Mars. (No ledger can find out where a machine really is.) *Why not less than a sixteenth?* The average lags behind, so whoever may choose anew each day could pretend only on days when the average pays more. If mining goes up and down as much as Bitcoin's has since 2019, by some 1.5% a day, a sixteenth leaves him some 0.02%, and a 32nd more than ten times as much. *Why not more?* An eighth would cost honest miners twice as much, for almost nothing. *Stale blocks count,* because their work was done, though nobody gets what they stand for. If the average ignored them, in the work and in the coins, and one block in twenty went stale, pretending would pay 4% more than honest mining. *The lower of two averages,* so that hardly anybody gains by holding a message back until work pays more.

*What speaks against it?* The farther away a world is, the less its work earns, because it is paid by what the same work brings here when the news arrives, or at its lowest since that world's last report. If mining swings as much as Bitcoin's has since 2019, that is 92% on Mars and 53% at the nearest star. If it swings less than half as much, it is 93% and 67% (Part 7). And which discount is the smallest that does the job hangs on how much mining will go up and down. The ten years in which only Earth earns (5.4) will show it.

**5.7** Once a day, what is booked for a world goes into its box, and Earth's miners get that much less of the new coins. But no world gets a larger share of a day's new coins than it had of all the coins that were out at the end of the day before, and the least that lay in its box during that day is what counts. What is left over waits, but never more than that world could have been paid on each of the last 64 days, added up.

*Why?* No coin lies in two boxes at once. So with this limit, all worlds together can never get more than the day's new coins, and nobody has to compare them. And whoever only pretends to be a world gains nothing, because he would have to own the coins first. The least that lay in the box during the day before counts, so that nobody gains by putting coins in for a moment.

*What speaks against it?* A young world has few coins, so it earns few new ones, just when it needs them most. And if Earth's miners keep out a world's messages, they keep the new coins that it would have earned. (That motive fades as the new coins run out.)


### 6. Room is limited, and its price finds itself

As long as there is room to spare, the rules ask for next to nothing, whatever a coin is worth. When more comes in than blocks aim at, a formula raises the fee until it fits again, and afterward lets it fall. Whoever is in a hurry adds a tip.

**6.1** Whatever somebody hands in for a block pays a base fee of 2^*s*/11 electrons for each byte that it counts for (6.4), with the *s* that the block before it left behind. (All its bytes together are rounded down once. Only the near misses and the stale blocks that a block names cost nothing, and they do not count for its size.) The number *s* begins at 0, stays there with the very first block, and never falls below it. (So the least is one electron for each byte. We do not call that a lowest fee, because nothing smaller than an electron exists.) Every other block adds to it what its contents count for, as a multiple of the size that blocks aim at, and takes off the time that it took, as a multiple of the time that a block is meant to take. So the fee doubles for every eleven blocks' worth that come in too fast. (*s* is kept in parts of 2^−47, so the time always goes in exactly, and what the contents add is rounded up. The same rule runs a second time for new entries on the list of coins, see 6.4. *Open:* how the power is worked out to the last bit.)

*Why?* Blocks can be eight times as full as they aim at, so that a rush gets through. This fee is what brings them back. Without it, junk could fill them to the brim all the time, for free. How high it has to be for that, nobody can know beforehand, so a formula looks for it. Everybody can see the price before he pays, and whoever wants to crowd others out has to pay more and more. *Why 11:* then it climbs about as fast as Ethereum's, twofold in some 70 seconds if blocks are twice as full as planned. *And it chooses well.* As long as only the size is scarce, and payers can wait, what gets in is worth at least 94% of the best choice that somebody could make who knew every payment beforehand [6]. *It is also a hard limit:* however much money somebody has, blocks never take in more than they aim at, but for 2,615 blocks' worth in all, almost four and a half hours (proven, see Part 6).

*What speaks against it?* After a quiet time it starts from nothing, and takes up to half an hour of overfull blocks until it is felt. Until then the tips decide, as on Bitcoin, which does without such a rule.

**6.2** The base fee belongs to nobody (4.3). A tip goes to whoever finds the block. *(Follows from 4.3 and 5.3.)*

*Why?* Nothing else would do. If payers are to do best by saying what a place is worth to them, and nobody is to gain by a deal with the maker of the block, then the maker must get nothing of the price of room, however large blocks are (proven by Chung and Shi [7]). If he got it, he could hand it back in secret to whomever he likes, and fill his blocks with payments to himself for free [8]. Then the price would hold nobody back. It is not burned as on Ethereum, because burned coins would be gone for good. It comes back like a lost coin.

*What speaks against it?* It works only as long as there is room. Once blocks are full, the highest tips win, and everybody has to guess what the others offer. No better rule would mend that: as long as one miner fills a block, and there is not room for all, none can keep both promises, apart from one that lets nothing in (proven in the same paper). And the miners miss out on the base fee for decades, though it is only about 0.003% of the money in use a year.

**6.3** A payment names its tip, and the most that it pays in base fee and tip together, and never pays more. (If the base fee alone is more than that, the payment is void. If what is left of it is less than the tip, the finder gets that much.) What it does not need stays with the payer, and so does whatever its old coins turn out to be worth beyond that: it goes into the one new coin that the payment marks for the rest.

*Why?* The price can move between the signature and the block, and whoever signs a payment for a friend to hand in twenty years later cannot know it at all.

*What speaks against it?* If the most that it names turns out to be too little, the payment has to wait, and nobody but its signer can raise it. So whoever signs one for a friend names far more than it is likely to need.

**6.4** Every node has to keep the list of unspent coins, so new entries on it have a limit and a price of their own. (An *entry* is a coin, a box, a list of gifts that has come in from another ledger, or another world that a box's messages name as a receiver for the first time. Our own ledger does not count as one. What a message names counts even if its sums have to wait.) Blocks aim at making the list longer by at most one entry for every 4,096 bytes of the size that they aim at, which is 64 at first, and none makes it longer by more than eight times as many, one for every full 512 bytes. Everything that is handed in for a block counts together, so what one payment takes off the list makes room for another. The price is that of rule 6.1 once more, for an entry in place of a byte, with an *s* of its own. (If a block makes the list shorter, this *s* falls by that much more.) Whoever hands something in pays it for each entry by which he makes the list longer, rounded down once for all of them. (The coin that a payment marks for the rest is paid for even if nothing is left for it, see 6.3.) For room, whatever is handed in counts for the larger of two: its size, and 2 bytes for each run of the hash's core (one call of its permutation, *Keccak-f* with 1,600 bits) that checking it takes at most. (*Open:* how many runs each kind of signature counts for. Each proof system that the chain accepts brings a number of its own.) There is no other lowest fee, and no smallest coin.

*Why?* The rules limit how fast the list can grow, and not what a coin on it costs, because nobody can say today what a coin will be worth. *Why a price of its own?* Room in a block and a place on every node's disk are two different things, and nobody can know what the one will be worth next to the other. A fixed number of bytes for each coin would be a price in the rules. It could do no better than to count whichever takes more of its limit, and that may waste up to half of the room [9]. With two prices, each finds itself, and whoever pays fifty people at once pays for one signature and for fifty places. (A proposal for Ethereum goes the same way [10]. Full blocks also hold 13% to 33% more payments like Bitcoin's, by our simulation.) *Why 64 at first?* It is the smallest power of two that shut nobody out in our simulations, as long as people merged their coins now and then, as our wallet does. Twice as many only let in twice the junk. If full blocks held payments like Bitcoin's, with the short signature, they would have needed 10 new entries each on average since 2009, and more than 64 on one day in 15 since 2012 [11]. And 64 are enough for a first coin for everybody on Earth within one dormancy period, before blocks have grown at all. *Why 2 bytes for each run:* the shortest form of LMS can need 8,400 of them to be checked. Without this, a full block of such payments could keep one core busy for four to six seconds, until the next block is there. With it, that takes about half of one. (Bitcoin has counted the checks of its scripts by their size since 2021, BIP 342.) For the two kinds that our wallet uses, it changes nothing.

*What speaks against it?* While blocks have room to spare, junk costs next to nothing. So somebody can lengthen the list at its full pace for free, by 33 gigabytes a year as long as blocks keep their first size, 1.7 terabytes in 51 years, and longer if he goes on renewing what he has made. The miners' own coins come on top: as many again, if every near miss names a lock of its own. Whoever joins later has to download all of that, and as long as there is no short proof, the blocks as well, at first up to 1.4 terabytes for each year. Wallets have to know two prices now, though a payment names only one sum (6.3). And less is proven about two prices than about one: if each payment counted by itself, they would reach at least 28% of the best choice, as long as payers can wait and the finder of each block picks well [12]. The 64 is a judgment. If it is too many, the miners alone can agree on fewer, because that only forbids more (though the price would still aim at 64). If it is too few, everybody has to change over. So in doubt, too many is the better mistake.


### 7. Blocks follow a timetable, and their size follows the network

One is due every six seconds. When they fall behind, the difficulty falls, and when they run ahead, it rises. The size that blocks aim at grows in small steps for as long as three quarters of the miners can handle more, so that no number becomes a wall.

**7.1** The chain's clock counts blocks, stale ones included, and on Earth each stands for 2^33 ticks at first (7.4), or 6.05 seconds. A day has 2^14 of them, which is 27.5 hours, and a period has 2^27. Whoever starts a ledger by these same rules for another world names in its first block how many ticks its blocks stand for: a power of two, at least 1,024 and not more than a quarter of a day. The day and the period are as long there as here.

*Why?* Every rule about age needs a clock that says the same on every machine, and that nobody can set. Counted blocks do that. The tick is the beat of hydrogen, because strangers at other stars could find it, too: Pioneer and Voyager carry it. Powers of two, because then all divisions come out even. Six seconds, because SIs want to pay fast, but a block has to get around the Earth, where even light needs time. In our simulations, it is the shortest time with which a large payment gets safe in every case, on a slow network, too (Part 7). Another world can be larger or smaller, and nothing here assumes its size. (A quarter of a day at most, because with longer blocks its clock would run slow, by the limit of two days in 7.2.)

*What speaks against it?* Short blocks favor good lines. Near misses make up for nearly all of that (5.2).

**7.2** The timetable counts from the first block. (The times that miners write into their blocks matter only here and for the base fee.) For every 512 blocks that the chain is behind (on Earth 52 minutes), the difficulty falls by half, also while the next block is being looked for. For every 512 that it is ahead, the difficulty doubles. The chain keeps a running count of how many blocks it is behind. Each wait adds to it, in units of the block time that held when the wait began (6.1 counts waits in the same units, but without the limit that follows here), and each block takes one off, stale ones included. The time between two blocks counts for at most two of the chain's days, which is 55 hours. The difficulty at the start stands in the first block. (*Open:* how hard, and how the powers of two between whole steps are worked out to the last bit. Another world's first block can also name a smaller number than 512.)

*Why?* Miners come and go. A fixed timetable pulls the chain back by itself, so mistakes do not add up, and nobody gains by mining only while it is easy, as with rules that go by an average. And because the difficulty falls while everybody waits, the chain cannot get stuck when most miners leave: on Earth, a single small computer would find the next block within two days. The limit of 55 hours is there so that it does not race to catch up after a long standstill. *In blocks and not in minutes,* because a world with longer blocks may find only one or two of them in 52 minutes. Its difficulty would swing up and down, and it would pay to mine only just before the next block is due. And when a vote changes the block time (7.4), the count stays as it is, so the difficulty does not jump. *A smaller number than 512 for other worlds,* because if a block takes hours there, such a chain would need years to get used to it when most of its miners leave. (By our calculation, about as many blocks as fit into two days are a good measure.)

*What speaks against it?* It has to rely on the time that miners write into their blocks. A node holds back whatever runs more than twelve seconds ahead.

**7.3** A block's time has to be later than that of the block before it.

*Why?* If this time could run backward, one block could raise the difficulty of the next ones for everybody, and push up the base fee.

**7.4** When a period ends, the near misses of its last 64 days (73 of ours) decide about the next one. If three quarters of them ask for it, a block then stands for half or for twice the time, though never for less than 1,024 ticks (because each block has to be at least a tick later than the one before, 7.3) or for more than a quarter of a day. The day and the period stay as long as they were. The size that blocks aim at is halved (rounded down) or doubled along with the time, but never to less than 256 kilobytes (7.5). (On that day, 7.5 comes first.)

*Why?* A world can grow or shrink. The farther its space stations spread out, the longer a block takes to get around, so a number that is fixed for good would not do. The miners decide because they are the ones who see how many blocks go stale. Three quarters have to agree, so that Earth can say no to the Moon. Once in 26 years and never more than twofold, so nobody is taken by surprise.

*What speaks against it?* A new version could do the same, and then no vote would be needed at all. But then everybody has to switch. And growing or shrinking a world is a fine reason for people to vote.

**7.5** Every near miss names the largest block that its miner could have fetched, checked and passed on within a twentieth of a block's time, without having seen any of its payments before. (It goes by his line, and not by how far away he is.) Whenever a day is over, the size that blocks aim at grows by a 512th, rounded down, if at least three quarters of the answers name more than it, and shrinks by as much if more than half of them name less. Otherwise it stays. (The answers are those of all near misses and stale blocks that the day's blocks have named. The blocks of the chain themselves do not answer, and without answers, nothing changes.) On Earth it begins at 256 kilobytes, and on another world at what its first block names. It never gets smaller than 256 kilobytes. No block may count for more than eight times the size that blocks aim at (6.4).

*Why?* Nobody knows how fast lines will be in fifty years. On Bitcoin, a fixed limit led to years of dispute and a split in 2017. So the miners report what they can handle. *Three quarters to grow,* because with a simple majority, miners with better lines could vote the size up on purpose, so that the slowest have to leave, and then the next slowest. With three quarters, at least that much of the mining is still there in the end, if everybody looks ahead (by our calculation). *More than half to shrink,* so that no quarter can push blocks down to their first size. On any one day, nobody gets closer to the size that he wants by naming another one, but for less than a 512th of it (Moulin 1980). *Slowly,* by 86% a year at most, so that whoever runs a node sees it coming. *His line, and not his distance,* because otherwise a miner on a far-off station could name nothing at all. (For distances, there is the vote on the block time, 7.4.) *256 kilobytes at first,* because slow lines can keep up with that. *Never less,* so that a message from another world always has room. *Eight times as much for a rush,* so the fee does not jump at every little crowd. *And not twice, as on Ethereum:* with room for eight, it takes seven eighths of all miners to hold the fee down together, and not half.

*What speaks against it?* Whoever has more than a quarter of the mining can keep blocks from growing, and while the chain is young, that is not much. We accept that, because a standstill can be undone, and a takeover by a few giants cannot: if need be, more than half of the miners can refuse to count such answers, which only makes a rule stricter. And what runs on the layers above does not wait for larger blocks. If lines differ as much as in our simulations, blocks also stay smaller, about 60% as large as if a simple majority decided. If nobody looks ahead, three quarters only slow that game down: in our calculation, two of twenty groups of miners are left in the end, in place of one. *What it cannot do* is count operators, because names cost nothing. We do not mind if a full node needs a data center. But if a few large operators ever do more than half of the mining and act together, nothing here protects the others. They could refuse to count everybody else's answers, and decide which payments get through. (With three quarters, their own answers are enough.) (*Open:* what keeps enough of them independent.)


### 8. Everybody can check everything

Every payment is public, and every block carries a fingerprint of all coins and of the whole chain before it. So nobody has to be trusted. It also makes the short proof possible with which even a small computer, or another world, can verify what it is told (section 7).

**8.1** Every block carries three fingerprints: one of its own contents, one of all blocks before it, and one of everything that it is checked against, as that stood before it. That is the list of all unspent coins, and the running numbers of the other rules. (Part 7 lists them.) A fingerprint has 64 bytes. For the locks of coins, and for the secrets that they ask for, it is made with SHA3-512, and for everything else with cSHAKE256 and a label for each use.

*Why?* The first makes sure that nobody can change a block afterward. With the second, anybody can check a single old block without all the others. With the third, a newcomer or a short proof can begin with a copy of the list and does not have to work through all of history, and only with it can another world see what our ledger holds. *Before the block,* because then everybody has a whole block's time to work it out. *64 bytes,* twice as many as on Bitcoin, leave a wide margin against quantum computers and in deep time. *SHA3-512 for locks,* because a lock that asks for a secret may have to hold for 77 years, or longer on a gift from afar (11.2), and against a search for another way into it, the standard rates SHA3-512 at twice the bits of cSHAKE256 (512 against 256, FIPS 202). (A signature is weaker: FIPS 205 claims ours for the first of its five categories.)

*What speaks against it?* Every node has to bring the third one up to date with every payment.

**8.2** A new block counts for a node only once the node has all that is in it. (For the past, a proof can stand in, see section 7.)

*Why?* Otherwise a miner could send around the heading and keep the contents to himself, and nobody else could check it or build on it.

*What speaks against it?* A small machine that goes only by the short proof cannot tell by itself. It has to rely on the full nodes for that.

**8.3** Of all chains that keep the rules, the one with the most work in its blocks counts. Near misses and stale blocks add nothing to that.

*Why?* It is the only yardstick that a newcomer can check without having to trust anybody. Names and votes cost nothing, but work does. Near misses add nothing, so the sum stays simple.

*What speaks against it?* Whoever has more than half of all the hash power can undo the newest blocks. That is the price of doing without anybody in charge.

**8.4** Our ledger begins with a block that holds the text of the whitepaper's final draft, and something that nobody could have known a day earlier (section 12).

*Why?* The whitepaper is there so that whoever finds this chain in deep time also finds out what it is. And the news of the day proves that nobody mined in secret before everybody could.

*What speaks against it?* It takes some 120 kilobytes, once. (With its pictures, the paper would be larger than any block may be at first, 7.5.)


### 9. Every world can keep a ledger of its own, and coins cross between them as gifts

What leaves a ledger is crossed off there, and comes out on the other. The box is the first ledger's note of it, and no more can ever come home than the note says. So no world has to wait for another's answer, and each goes on with its coins if the others are lost, or no longer listen to it.

**9.1** Anybody can start a ledger for another world. That alone earns it no vote, no share and no minimum. The first gift to it opens its box on Earth's ledger. This gift names the fingerprint of the other ledger's first block, and how Earth is to check its messages: by a program (3.5), and, if the giver wants that, also by the signatures of a few known keepers, until a day that is fixed right then, or until no message has come for a while (counted as in 3.2), or both (3.5). Earth's ledger numbers its boxes, and never uses a number twice. The number and the fingerprint together are that ledger's name.

*Why?* Light takes too long for one ledger to serve two worlds: a shop on Mars cannot wait 40 minutes for each payment (Part 7). Nobody decides what counts as a world, because whoever did would have power over all of them. And because anybody can pose as a thousand worlds, being one earns nothing. *Why the first payment is a gift:* nobody on a new ledger has a coin yet, so nothing could come back for it. And until that gift has named the other ledger's first block, ours does not know whose word to take. It also fixes that block and the program, so nobody can swap them later. The number is never used twice, because otherwise old messages could be handed in again.

*What speaks against it?* A young ledger has few miners, so it is weakest just when it begins. (That is why the first gift can ask for a few known keepers.) Some of these ledgers will be frauds. Only whoever sends coins there has something to lose (2.3). And trade thins out with the distance, so perhaps hardly anybody will ever need this ([2], section 9). But the box is the same one that every layer on Earth uses that runs a program.

**9.2** A gift from Earth goes into this box, and a gift to Earth comes out of the box of the world that sends it. Between ledgers, all gifts since the last message that was taken in move together, as a sum and a fingerprint for each list of them (2.4). On the ledger where they arrive, they age like a coin from the day on which the message comes in. Each gift on the list can be spent from the next block on like any other coin, by whoever shows that it is there and opens the lock that its giver has named. (If the box has run out in part by then, all of them share what it still allows.) That lock can also be another box, if it is open already, so a gift can go on by itself to a world farther away. (If that box is gone by then, the coins stay here, and decay like any that nobody moves.) No gift can be taken back.

*Why?* A payment that goes one way needs no agreement [2]. Nothing at home has to wait for an answer, so no world can hold up what others do at home. And a gift has to cross the distance just once. If it could be taken back, the receiver would have to wait for years before the money was his. *Why gifts are counted first and fetched afterward:* the long proof is needed only once a day and does for all gifts, the message stays short however many there are, and nobody can make others pay by sending thousands of crumbs. (Cosmos does it that way, ICS-02, and Ethereum's programmers call it the withdrawal pattern.)

*What speaks against it?* A gift to a world that has died is lost. And each receiver has to pick up his gift himself, with about a kilobyte of proof, before it begins to decay after 26 years. A gift by itself makes nobody give something in return. But its lock can (3.2). The money then waits on the other ledger, and whoever is there gets it only with a secret, such as the key to the goods, or the one that the next star reveals once it has been paid. So a merchant in between has to pass the money on before he gets any. If the deal fails, the money is the giver's again from a day on that the lock names. (Farther away than 13 light-years, he needs somebody there to fetch it, because a signature counts for no longer than 26 years, see 4.4.) Coins that wait at home until an answer is back reach only 13 light-years.

**9.3** A world keeps its box awake by a heartbeat, a message that anybody can hand in at any time. It names its own box, a block over there, the newest of Earth's that is known there, the newest of each other world from which it has taken gifts directly, and how much that ledger has ever given to Earth and to each other world with a box here. (Without these sums it moves no coins, but it is still a sign of life.) It counts only with a valid proof by the program that the box names (9.1), and with any other key that the box asks for (3.5). What that proof shows is up to the program. (A good one shows that this block belongs to the chain that began with that ledger's first block, that the whole chain kept the ledger's own rules, that the ledger has given away only what is sure to lie in its box here when word of it arrives, and that all of this stands in that block.) (While a few known keepers look after a young ledger, it takes their signatures as well. Without the proof, these can take nothing.)

*Why?* From here, nobody can tell a dead world from one that is only far away. So the world has to say that it is still there, and a small message a day is enough. A good proof makes sure that nobody has to trust the people over there. *Who looks after the connection?* Whoever wants to earn by it. As a box runs out, fewer of the coins over there can still come home, so they are worth less here. A trader can then buy some, get a single message through, and share what he gains with the miners. *What has been given away* leaves the box with the message, because otherwise a gift that nobody ever fetches would lie there forever, awake as long as its world is.

*What speaks against it?* If a world forgets to write for 26 years, or Earth's miners keep its messages out for that long, its box here begins to run out, and in the end its coins cannot come home anymore. A refusal shows on the next day.

**9.4** Two other worlds that both have a box here can deal with each other directly. When the giver's heartbeat comes in, the coins move from the one box to the other. (If the receiver's box has run out by then, nobody here gets them, because the coins are over there already. If the receiver has passed them on by then, and his box cannot pay for that yet, the gifts in his heartbeat wait until the giver's is here, or count together with it. His own box stays awake all the same.)

*Why?* Without this, two neighboring worlds would have to send every payment by way of Earth, a detour of years. Two neighbors can also keep boxes of their own for each other. But then their way home hangs on both ledgers for good, and unless that world puts all of its coins into one pot (Part 7), those that came by way of a shaky one are worth less than the others. This way they come to lie in the receiver's own box here as soon as Earth hears of it, and all coins are worth the same, whichever way they came (the Suffolk Bank in Boston did that for the banknotes of New England). *Why a gift sometimes waits:* so that none is cut short that would be paid in full once a missing message is here. No rule that goes by what the ledger can see makes gifts wait less (proven, see Part 6).

*What speaks against it?* Until Earth hears of it, not only the receiver but everybody on his world has to trust the giver's ledger, because coins there are all alike. (A deposit helps, or the word of neighbors that vouch for the giver's world, see Part 5.) And if Earth ever stops accepting what one world writes, whatever that world has given to others directly never gets into their boxes here.


### 10. An alarm guards the hash function

A small part of what decays fills prizes for whoever breaks a weakened copy of it. Nearly everything above rests on this one function. So if it begins to give way, that is meant to show early, while there is still time to replace it.

**10.1** A sixteenth of all that decays goes into the prizes, and anybody can add to them. Every day, a 65,536th of what they hold comes back to the miners, which makes about an eighth in a period.

*Why?* As long as nobody takes a prize, breaking a weakened copy probably costs more than the prize brings, and everybody can read that off the ledger, without believing an expert (Schechter 2002). And whoever does break a copy cannot steal anything with it, so the prize is worth more to him than silence. It comes out of what nobody owns, so no payment gets dearer. And some of it flows back, so that the prizes cannot grow forever. *Not by 4.3,* because this takes a single number in place of one for each day, and the prizes hold more than four times as much.

*What speaks against it?* People look for such things for credit anyway, and whoever thinks he is close to breaking the whole function keeps quiet. Until the 2050s the prizes hold only what people give, and then they grow by more than a tenth a year until about 2080, so a finder without rivals does better to wait. Nobody knows how large a prize has to be. The two numbers, a sixteenth and an eighth, are judgments. And the miners get up to 3% less.

**10.2** Whoever breaks a weakened copy of the function can claim a prize. (*Open:* which copies there are, how much each of them brings, and how a claim is made. Part 7 has our best guess.)

*Why?* A weakened copy is meant to fall first, while the real one still holds. That makes it a smoke detector.

*What speaks against it?* It says nothing about an attack that skips the easy copies. And the first copies may fall long before there is any danger, so what counts is how many rounds have fallen, and not that a prize was claimed.


### 11. When a rule changes

Everything goes by the rules of its own day.

**11.1** Some places in a block are kept free for later versions, and any value may stand there.

*Why?* So a later version can put something there without old programs turning the block down. Otherwise every small improvement would split the chain.

*What speaks against it?* It takes a few bytes in each block.

**11.2** Which locks open a coin, and how long it stays whole, goes by the day on which it last moved, unless the new rules are kinder, or that kind of lock has been broken (Part 7, on changes). A payment goes by the rules of the day that it names wherever that can hurt nobody but the payer, and each version says where that is. A gift is read by the rules of the newest of our blocks that its writer knew. Whether it is true is judged by the newest ones.

*Why?* Somebody who sleeps, or who lives light-years away, cannot know about a change yet. So no change may take anything from him.

*What speaks against it?* Every program has to carry the old rules for 77 years, and those for gifts from other worlds for 129.

**11.3** A kind of lock or signature that a node does not know yet lets the coin pass unchecked, until a version brings that kind into force.

*Why?* So a new kind can join when the old ones weaken, with most of the miners, as a soft fork, and no owner has to update on that day.

*What speaks against it?* Coins that are put under a kind before it is in force can be taken by anybody. Our wallet locks only under kinds that are in force. And until then such a lock can hold any data (*Open:* how long its signature may be).


### What is not a rule

The following is only a *default*, which is what our own software does, and anybody can change it (on Bitcoin, that is called *policy*): that our software undoes no block that lies very deep, holds back a block that runs ahead of its clock, and carries a list of past blocks that are known to be good; the short proof of the whole chain; how long a gift waits before it is passed on; how a new version begins (Part 7); and whatever our wallet does by itself. Nor do our rules bind another world, except where its box and new coins are concerned (2.3 to 2.6, 3.5, 4.5, 5.5 to 5.7, and everything under 9). Everything else is its own business: its blocks, locks, signatures and fees, whether coins decay there, who pays its miners, and whether it keeps boxes of its own. And no rule can bind whoever changes the rules. That a change takes nothing from a coin that lies untouched, and that the 26 years may get longer but never shorter, are promises, and every new version can be measured by them.

### What may change in the next draft

The formula for new coins (1.2), and three numbers that a test network has to try out: how many new entries the list of coins may take in (6.4), how long a block takes on Earth (7.1), and how fast the size of blocks may move (7.5).

## Part 3. How to calculate the money, step by step

This part is for whoever writes a program. It says the same as the rules on money, in steps that any two programs will carry out alike. Steps 1 to 10 are for Earth's ledger alone (rules 1, 2, 4, 5 and 10.1), and steps 11 to 22 add boxes and other worlds.

### Step 1. The numbers that the money needs

Every amount is a whole number of **electrons**, the smallest unit. A **coin** (also called a star) is 10^60 of them. Nothing is ever rounded, except where this text says so. `a // b` is the quotient of two whole numbers, rounded down, and `a mod b` is what is left over.

*Use whole numbers without a fixed width, and never floating point.* Many products in this part need more than 256 bits. The largest in steps 1 to 10 is the one above the fraction line in step 3: on the first day it is 2^940, and from then on it shrinks. Steps 14 to 17 multiply two amounts, which can take up to 472 bits, and more if a message names sums above `CAP`. (It may, because they count all that was ever given.) (Even the clock by itself outgrows 64 bits, in the year 411.)

| Name | Value | What it is | How firm |
|---|---|---|---|
| `CAP` | 2^236 | all the electrons that there will ever be, 110.4 billion coins | settled |
| `COIN` | 10^60 | electrons in a coin | settled |
| *tick* | one beat of the hydrogen line; 1,420,405,751.768 of them make a second | the unit of the chain's clock | settled |
| `BLOCK` | 2^33 ticks (6.05 seconds) on Earth, and on another world what its first block names | the time that one block stands for | best guess, and a test network has the last word. The miners can double or halve it, at most once in a `PERIOD` (rule 7.4), and always from the beginning of a day. It is always a power of two, never less than 1,024 ticks and never more than a quarter of `DAY` |
| `DAY` | 2^47 ticks (27.5 hours) | everything slow is counted in these days, not in days of 24 hours. (A shorter one makes the sums longer. A longer one makes a coin's date coarser, and miners wait longer for their pay) | provisional |
| `STEPS` | `DAY` // `BLOCK`, so 2^14 at first | steps in a day (step 2) | with `BLOCK` |
| `PERIOD` | 2^60 ticks (25.72 years) | how long a coin stays whole | settled. A later version may make it longer, never shorter than this |
| `P` | `PERIOD` // `DAY`, so 8,192 | the same, in days | with `PERIOD` |
| `PACE` | 11 | each day brings so many times as much as if the coins still to come were spread evenly over the days that are left | provisional, see rule 1.2 |
| `END` | 2^64 ticks (412 years) | when the last new coin is out. As long as 16 times `PERIOD`, but a number of its own, so that the end stays the same if the period ever changes | best guess |
| `FINDER` | 20 | a twentieth of what a block stands for goes to whoever finds it | best guess |
| `PRIZE` | 16 | a sixteenth of what decays goes to the prizes | provisional |
| `BACK` | 8 | about an eighth of what the prizes hold goes back to the miners in a period (11.75%, because it is taken day by day) | provisional |

### Step 2. How the clock counts time

The chain keeps its own time and never asks what date it is.

- `clock` counts ticks. Before the first block it is 0.
- A block can name *stale blocks*, which were found but lost their race (rule 5.2 says which ones it may name). A block that names *s* of them takes *s* + 1 **steps**: one for each stale block, in the order in which it names them, and then its own. Every step moves `clock` on by `BLOCK`.
- Day *t* begins when `clock` = *t* · `DAY`. The first day is day 0. A step belongs to the day in which it begins. *A block belongs to the day of its own step,* which is its last one.
- If the block time changes (rule 7.4), it changes at the beginning of a day, and only to the double or the half. So a day always has a whole number of steps, and nothing else in this part changes. (Step 6 uses the `STEPS` of the day that is over.)

### Step 3. How many coins are out

    still(c) = CAP · (END − c)^PACE // END^PACE     if c < END
             = 0                                    if c ≥ END
    out(c) = CAP − still(c)
    new(t) = out((t + 1) · DAY) − out(t · DAY)

When *c* ticks have passed, `still(c)` is what is still to come, and `out(c)` what is out. `new(t)` are the new coins of day *t*, and they are known when the day begins. Nothing gets rounded here: at the beginning of day *t*, exactly 2^49 · (131,072 − *t*)^11 electrons are still to come. (The first of these formulas is the formula that we calculate with for now. If another one takes its place, the numbers in this part change with it, and the steps stay the same.)

### Step 4. What a coin is worth

The ledger remembers two things about each coin on its list: its amount *v* when it last moved, and its **date** *d*, the day on which that was. (It also remembers its lock.)

    age(t, d) = max(0, t − d − 1)     whole days in between

    left(v, a) = v                                    if a ≤ P
               = v · (P² − (a − P)²) // P²            if P < a < 2P
               = 0                                    if a ≥ 2P

(For the age, neither the day of the move nor today counts.) On day *t*, a coin is worth `left(v, age(t, d))`. A coin whose age has reached 2P leaves the list (step 5). Until then it can be spent, even if rounding down has left nothing of it, which happens only to coins of 4,096 electrons or fewer.

Moving a coin ends it. The coins that a payment makes are new ones, with today's date, however old the coins were that it spends.

### Step 5. What the ledger does when a day begins

Besides the list of coins, the ledger keeps these numbers. All of them are 0 or empty before the first block. They stand under every block's fingerprint, together with the other things that rule 8.1 names, so whoever has a copy of all that can go on from there.

| | |
|---|---|
| `idle[d]` | everything that has lain still since day *d*, added up: the amounts *v* of all coins with date *d*, and whatever came to belong to nobody on that day |
| `prizes` | what the prizes on weakened copies of the hash function hold |
| `wages` | what today pays, all of it together |
| `book` | what has been earned today: the number *c* of today's blocks (stale ones do not count), the number *n* of near misses and stale blocks that they have named, and for each lock its blocks, its near misses and its tips |
| `dust` | parts of an electron that are left over from the decay, counted in 1/P² of an electron |
| `places` | how many places on the list of coins have been given out so far |

**What belongs to nobody** is treated like a coin that nobody can move. That goes for base fees, lost deposits, what stale blocks would have paid, and whatever cannot be divided evenly. None of it stands on the list of coins, because nobody can ever spend it. But it is counted in `idle`, so it stays whole for one period and decays over the next, like any coin that lies still.

**Before the first step of day *t*,** day 0 included, do this, in this order:

1. *Yesterday is over.* Do step 6 for day *t* − 1. (Not on day 0.)
2. *What decays today:*
   `x = dust + Σ idle[d] · (2k − 1)`, over all dates *d* for which `k = age(t, d) − P` is a number from 1 to P, both included.
   Then `decayed = x // P²`, and the new `dust = x mod P²`.
3. *Forget what is over.* Take every coin with `age(t, d) ≥ 2P` off the list, and drop every `idle[d]` with `age(t, d) ≥ 2P`.
4. *The prizes.* `to_prizes = decayed // PRIZE`, and `prizes` grows by it. Then `back = prizes // (BACK · P)`, and `prizes` shrinks by it.
5. *What today pays.* `wages = new(t) + (decayed − to_prizes) + back`. (After the first ten years, what goes to other worlds comes off `new(t)`, rule 5.7.)

(Why 2k − 1? After *k* days of decay, k²/P² of a coin is gone. So on the *k*-th day it is k² − (k − 1)² = 2k − 1 parts of P². Over all P days these add up to P², which is all of it.)

### Step 6. What the ledger does when a day is over

Who gets how much of day *t* is known only when its last step is done. Take that day's `wages`, `STEPS`, and *c* and *n* from its `book`:

    p = wages // STEPS       what each step stands for
    e = p // FINDER          for whoever found a block
    q = c · (p − e) // n     for each near miss (0 if n = 0)

**Each lock gets one coin,** with the date *t*, for *b* blocks and *m* near misses:

    b · e + m · q + its tips     (none if that is 0)

A stale block that has been named counts as a near miss of whoever found it. The very first block of the chain has no finder, so its *e* goes to nobody.

**The rest of `wages` belongs to nobody,** with the same date: what the day's stale steps stand for, and what dividing has left over. *So for the sums it does not matter who gets how much:* add all of `wages` to `idle[t]`, and empty `wages` and `book`. (The tips are in `idle[t]` already, see step 7.)

**The coins come onto the list all at once,** in the order of their locks (read as strings of bytes). All of this step waits until the next block comes, and is done before its first step. So after a day's last block, the day's pay still lies in `wages`. The new day's first block cannot spend these coins yet (step 7), and the second one can.

(There may be a hundred thousand of them, or a million. That is a second or two of work, and everybody can do it as soon as the day's last block is there. The next block names the list of coins as it was *before* that block, by rule 8.1, and so without yesterday's pay. That leaves a whole block's time for it.)

### Step 7. What a block does to the ledger

For each of its steps, in order:

1. If `clock` stands at the beginning of a day, do step 5 first.
2. If the step is a stale block's, go on with point 4. (What it stands for stays in `wages`, and ends up with nobody.)
3. If the step is the block's own, write it into the `book`: *c* grows by 1, and the finder's lock gets a block. For each near miss and each stale block that it names, *n* grows by 1, and the lock of whoever found that gets a near miss. *Then everything else that is in the block happens, all at once, on day t*:
   - **A coin is spent.** It brings `w = left(v, a)`, with `a = age(t, d)`. Take it off the list, and take *v* out of `idle[d]`. What rounding down has cut off goes back to what decays: `dust` grows by `(v − w) · P² − v · max(0, a − P)²`. (That is always between 0 and P² − 1.)
   - **A coin is made** by a payment. Its amount is a whole number from 1 to `CAP`. Its date is *t*. It gets the next place on the list, and no place is ever used twice. (The first place is 0, and coins get theirs in the order in which the block and its payments name them.) Add the amount to `idle[t]`.
   - **A tip is paid.** Add it to `idle[t]`, and write it into the `book` for the finder's lock.
   - **Something comes to belong to nobody.** Add it to `idle[t]`, and put nothing on the list.
   - **Money goes into the prizes or comes out of them.** Whatever somebody pays in is added to `prizes`. Whatever a claim brings is taken out of `prizes`, and becomes a coin like any other. (What proves a claim, and how much it brings, is still open, see rule 10.2. All claims of a block together bring no more than `prizes` held before its payments.)
   - *All of it has to add up, for every single payment.* The *w* of all the coins that it spends, together with what a claim brings, come to exactly what it makes as coins, its base fee, its tip, what it pays into the prizes, and whatever else of it comes to belong to nobody. (It can mark one coin for the rest, rule 6.3. That one gets whatever is left over once everything else is paid for, its own entry included, and if nothing is, it is not made.)
   - *Its day has to fit.* A payment names a day *D* (rule 4.4). It counts only if *D* is less than *t* and `age(t, D)` is at most P. (On day 0, it names −1, which stands for the very first block.) And if it names a block before which it does not count yet, that one's number must have come.
   - *A payment that breaks one of these rules is void,* and so is one whose base fee is more than the most that it pays (6.3), and one that breaks a rule of steps 15 to 17. A block that holds a void payment breaks the rules as a whole, and no node accepts it. (The story of step 21 only passes over such payments, so that it can show many of them. There, if two payments want the same thing, the first one in the block gets it.)
4. Move `clock` on by `BLOCK`.

*All at once* means that nothing in a block can build on anything else in it. A coin that comes onto the list with a block, by a payment or as pay, cannot be spent before the next one (rule 2.2), and no coin can be spent twice in one block.

*A trap:* the stale blocks that a block names move the clock before its own step. So a coin can leave the list, or lose some of its worth, between the last block and the payments of this one. Whether a payment is valid can hang on that.

### Step 8. What always holds on one ledger

**Nothing gets lost, and nothing is made.** Let *t* be the day of the newest block. Then after every block

    Σ idle[d] · (P² − max(0, age(t, d) − P)²)
      + dust
      + P² · (prizes + wages)
      = P² · out((t + 1) · DAY)

(An `idle[d]` that has gone back to 0 is the same as none.) A program should check this after every block for as long as it is being tested. It should also check that all the coins with date *d* never add up to more than `idle[d]`. It follows that all the coins together are never worth more than `out((t + 1) · DAY)`.

### Step 9. How to check your program for one ledger

The file `numbers.json` on [eukosmia.org/checks](https://eukosmia.org/checks) holds everything that is needed to find out. Whoever writes a program from this text should compare it only when it is done.

- *With the real numbers:*

| | |
|---|---|
| `new(0)`, which is also `wages` on day 0 | 9267128148554748440988505468602337701802857347866477626223109341184 |
| `p` on day 0 | 565620614535812282775177335730123150744803304923491066053656576 (565.62 coins) |
| `e` on day 0 | 28281030726790614138758866786506157537240165246174553302682828 (28.28 coins) |
| `q` on day 0, with *c* = 16,384 and *n* = 1,048,576 | 8395930997015963572444038577244015518868174057458070511733964 (8.40 coins) |
| `q` on day 0, with *c* = 15,000 and *n* = 961,384 | 8383844288167189208002501637383454372148326886197136306891529 |
| `out` after 8,192 days | 56132544033095097880634873632713243049115987699234469948225987580788736 (50.83% of `CAP`) |
| `new(131071)`, the last new coins of all | 562949953421312 (2^49 electrons) |
| `left(10^60, 8193)` | 999999985098838806152343750000000000000000000000000000000000 |
| `left(10^60, 12288)` | 750000000000000000000000000000000000000000000000000000000000 |
| `left(10^60, 16383)` | 244125723838806152343750000000000000000000000000000000000 |
| `left(1, 8192)` and `left(1, 8193)` | 1 and 0 |
| `left(2, 13984)` and `left(2, 13985)` | 1 and 0 |

- *With small numbers,* a story of 60 blocks in which miners are paid and coins are spent, tipped, given to nobody and decayed away, with the whole state after each block. (`CAP` = 1,000,000, `BLOCK` = 1, `DAY` = 4, `P` = 3, `PACE` = 3, `END` = 48, `FINDER` = 20, `PRIZE` = 16 and `BACK` = 8. The locks are small numbers there, each one byte long. The last new coins come out on day 11.) Its first day by hand: `wages` = 229,746, so `p` = 57,436 and `e` = 2,871. Three blocks have named 5 near misses and a stale block, which makes *n* = 6, so `q` = 3 · 54,565 // 6 = 27,282. Lock 9 has a block and 4 near misses and gets 111,999, lock 2 has 2 near misses and gets 54,564, and lock 13 has a block and gets 2,871. The first block had no finder. The other 60,312 belong to nobody.
- `test_money.py`, on the same page, runs our small program beside a second one that works quite differently (every coin decays by itself there, in exact fractions, and the miners' heap fills block by block). In 3,000 made-up lives with 251,387 blocks, both agreed to the last electron, and none was missing.

### Step 10. Why the steps for one ledger are like this

*For whoever wants to change something. (Part 2 has the reasons for the rules.)*

- **Why do the coins of a day come all at once, and not spread over the next one?** Because whoever makes a lock can choose its first bits. So any rule that goes by the lock would let everybody pick the same moment.
- **Why do new coins and decayed ones come in one daily sum?** Because the rule for other worlds (5.7) takes its share out of a day's new coins before the day begins, and because one number is easier to check than thousands.
- **Why sums by date?** A node then keeps at most 2P + 1 numbers, about half a megabyte, instead of going through every coin once a day.
- **Why is rounding always down?** So that nobody can gain an electron by splitting a coin.

### Steps 11 to 22: how to calculate boxes and other worlds

These steps say the same as rules 2.3 to 2.5, 4.5, 5.4 to 5.7 and 9.1 to 9.4, for the ledger on Earth, which is *our* ledger here. To them, a layer on top of the chain is the same as another world. Four things are left to others: how a message proves that it is genuine, how somebody shows that a gift stands on a list, how much work a block stands for, and what happens on the other ledger. (Step 20 says what a good ledger does over there.)

### Step 11. The numbers that boxes and other worlds need

These are new:

| Name | Value | What it is | How firm |
|---|---|---|---|
| `START` | 3,200 days (ten years) | from this day on, work on other ledgers earns new coins | settled |
| `SHARE` | 16 | the same work earns a sixteenth less there than here | best guess |
| `WEEK`, `LONG` | 8 and 64 days | the averages by which that work is paid | provisional |

### Step 12. What the ledger remembers about other ledgers

**For each other ledger, a box.** Boxes are numbered 1, 2, 3 and so on, in the order in which they are opened, and no number is ever used twice. In these steps, 0 stands for our own ledger.

| | |
|---|---|
| `check` | what was named when the box was opened: the fingerprint of the other ledger's first block, and what its messages have to satisfy (rule 9.1). It never changes, and these steps do not look at it |
| `date` | a day, like a coin's date |
| `named` | the newest day of ours that a message from there, or the payment that opened the box, has named |
| `coins` | what lies in the box, as one amount |
| `into` | all that our own ledger has ever put into it, with one fingerprint of the list of these gifts. The other ledger reads it here |
| `given` | for each receiver (0 or another box): how much of all that this world has ever given to it has been booked here |
| `height` | the newest block over there up to which that has been done (−1 before the first) |
| `work`, `work_day` | the most work that a message from there has named (of those that count by step 18), and the newest day named by one that brought new work. Both are empty before the first |
| `booked` | electrons that its miners have earned, and that have not gone into the box yet |
| `least` | the least that has lain in the box since the day began, and 0 on the day on which it was opened |
| `room` | the most that it could have been paid on each of the last `LONG` days, today among them |

**For each list of gifts that has come home, a lot:** which box it came from, the total *from* which and *to* which it goes in that world's count, *y*, which is what left the box for it, the day *d* on which that was, the fingerprint of the list, and one bit for each gift on it that has been spent. (Lots stand in the order of their boxes, and then of *from*.)

**Two sums for the end of each day:** `pay`, all the new coins so far, less what went to other worlds and what stale blocks stood for, and `done`, all the work so far in the blocks of our own chain, and in the stale ones that they have named. (Keep both for all days. By the time the last new coin is out, that is some 10 megabytes, and `WEEK` days later they can go.)

**One sum that only counts:** `expired`, all that has ever run out in boxes. Nobody gets it.

**Three running numbers:** how many boxes have ever been opened, how much work today's steps stand for so far, and the sum of today's *x* (step 14).

All of this stands under every block's fingerprint, together with what step 5 names.

### Step 13. How old is what lies in a box?

A box is a note of how much may still come back. It runs out like a coin, but it can be topped up, and it is `age(t, date)` days old.

    f(a) = P² − max(0, a − P)²        if a < 2P
         = 0                          if a ≥ 2P

*When its age goes up from a to b,* `x · f(b) // f(a)` is left of its *x* coins, or 0 if `f(a)` is 0. *When its age goes down, x stays as it is.* What has run out goes to nobody: add it to `expired`. (The coins themselves are over there, so nobody may get them here as well.)

*Its time begins anew* on day *t* like this, and in no other way:

    date = min(t, named + P)

So nothing can keep it whole for longer than 2P + 1 days after the day `named`.

### Step 14. What happens to the boxes when a day begins

Do this for day *t* right after step 5, and before the day's first step:

1. *Yesterday's sums.* (Not on day 0.) `done` grows by the work of all of yesterday's steps, those of stale blocks included. `pay` grows by `(new(t − 1) − all the x of that day) · c // STEPS` (for *x*, see point 3), with the *c* and the `STEPS` of that day, which step 6 has just used. (What stale blocks stand for reaches nobody.)
2. *What runs out.* Every box goes from its age on day *t* − 1 to its age on day *t* (step 13). If it is 2P days old or older then, it leaves the list for good. A lot with `age(t, d)` ≥ 2P leaves the list as well, like a coin.
3. *New coins for the miners there.* For every box, in the order of the numbers:

       most = new(t) · least // out(t · DAY)            (0 on day 0)
       x = min(booked, most)
       add most to room, and drop whatever is older than LONG days
       booked = min(booked − x, the sum of room)
       coins and into grow by x, and then least = coins

   Here, `least` is still yesterday's: what has just run out in point 2 does not lower it. After the drop, `room` holds the last `LONG` numbers, with today's among them. All of this goes on before day `START`, too. And it does not make the box's time begin anew. (On the list of gifts, *x* stands under a lock that says: for the miners there.)
4. All of these *x* together come out of `wages`. (They are never more than `new(t)`.)

### Step 15. How a gift leaves our own ledger

A payment can put an amount from 1 to `CAP` into a box, under a lock for the other side, just as it can make a coin. In the payment's sum it counts like a coin that is made, but it goes into the box and not into `idle`: `coins` and `into` grow by it, and the box's time begins anew. The gift itself is not kept. It stands on the list whose fingerprint is in the box, and that is all that the other ledger needs.

*Opening a box:* a payment can open one with its first gift. Then `named` is the day that the payment names (rule 4.4), `date` = min(*t*, `named` + P), `height` is −1, and everything else is 0 or empty. (One payment can open several boxes, and put several gifts into each.) A payment into a box that was not on the list before this block is void, unless it opens that box itself. (New boxes get their numbers in the order of the payments that open them.)

*Any payment* into a box renews it, even one of a single electron. So whoever sends the first gift to a faraway world can look after its box from here until the first message comes.

### Step 16. How our ledger takes in messages from other worlds

Anybody can hand them in at any time, inside a payment that pays for their room. A payment can bring one of them, or those of several worlds together. (In steps 15 to 17, *before this block* means: before its payments, but after steps 5 and 14, if a day begins with it. For coins, yesterday's pay does not count as there before the block, see step 7.) Each message says:

- *n*, the box, and *h*, a block over there. The message speaks of everything up to that block;
- the newest *day* of ours that was known there in block *h*. (The program that proves it sees to it that a block of ours from that day is named, and that it is on our chain.) Everything that had gone into the box up to that block has arrived there with it, so nobody has to name it;
- `given`: for our own ledger and for each other box, the sum of all that this ledger has ever given to it up to *h*. For our own ledger there is one line for each list of gifts that is new, with the sum at its end and its fingerprint. The last of these sums is the one that counts;
- `knows`: for each other world from which it has taken gifts directly, the newest block of it on which this message builds;
- if it likes, all the work that the blocks of its ledger have ever held.

**The payment is void** if one of the proofs is not right, if one of the boxes was not on the list before this block, if a message names a day later than today, or its own box as a receiver, if its lines do not grow from one to the next, or if there is a second message for the same box in this block.

**Each message is a sign of life,** whatever becomes of its sums: `named` = max(`named`, *day*), and the box's time begins anew. Its work counts as well (step 18). *A message that names no sums at all is no more than that,* and what follows is only about the others. (A ledger that has never given anything away names a 0. One whose sums are not ready yet can leave them out, and still say that it is alive. Then its block does not count as one up to which everything is known here, because others may build on a gift that stands in it.)

**Then the sums.**

1. *What is new.* For each world *n* in the payment, and each receiver *m* that its message names, *g* is the sum, and *g₀* what `given` holds for *m* (0 if nothing). New is *x*(*n*, *m*) = *g* − *g₀*, if that is more than 0. *X*(*n*) is all that is new from *n* together.
2. *What can be paid.* Take what lay in *n*'s box before this block, and add everything that is new from the others in this payment to *n*. If for each of them that is at least *X*(*n*), everybody pays all of it: *Y*(*n*) = *X*(*n*). Otherwise somebody falls short, and *Y*(*n*) is worked out as shown below.
3. *Do they have to wait?* Only if somebody falls short (*Y*(*n*) < *X*(*n*)) and something is missing on which *his* message builds: his `knows` names a block of a world *k* whose box was on the list before this block, and that block is newer than *k*'s `height` before this block, and, if a message from *k* comes in this same payment and names sums, newer than its *h*, too. Then nothing more happens. The sums of all the messages in this payment wait until somebody hands in newer ones, or the same ones once more together with what was missing.
4. *What moves.* Otherwise all of it moves at once. From *n* to each *m* with an *x*(*n*, *m*) of more than 0 goes *y* = *x*(*n*, *m*) · *Y*(*n*) // *X*(*n*). It comes out of *n*'s `coins`, and what *n*'s `given` holds for *m* grows by *x*(*n*, *m*).
   - If *m* is our own ledger, do that for each new list by itself: it goes *from* the end of the one before (from *g₀* for the first) *to* its own end, and brings *y* = (*to* − *from*) · *Y*(*n*) // *X*(*n*). Write that down as a lot, with today's date and the list's fingerprint, even if *y* is 0, and add each *y* to `idle[t]`. (A line that ends at *g₀* or before is not new.)
   - If it is another box that was on the list before this block: its `coins` grow by *y*, and its time begins anew, even if *y* is 0. (But not if the message names only an old sum for it. Its `into` stays, because its world reads in *n*'s own messages what *n* has given it.)
   - If that box was not on the list, nobody here gets *y*. Add it to `expired`.
5. `height` = max(`height`, *h*) for each of them.

**If somebody falls short,** he passes on what he has, and all his receivers share it alike, like creditors of one rank. Whoever counts on him may then fall short as well. So keep a list of those who fall short, empty at first, and do this:

- *First,* for all who are on it, work out *Y*(*n*) = min(*X*(*n*), *S*(*n*)), as many times in a row as there are messages with sums in the payment, always for all of them at once, from the values of the time before (0 at first). *S*(*n*) is what lay in *n*'s box before this block, with *x*(*k*, *n*) from each *k* in the payment that is not on the list, and *x*(*k*, *n*) · *Y*(*k*) // *X*(*k*) from each one that is.
- *Then,* whoever is not on the list, and has an *S*(*n*) (with the last values of the first step) that is less than his *X*(*n*), goes onto it. If there was somebody, begin again with the first step, from 0. If there was nobody, you are done, and *Y*(*n*) = *X*(*n*) for all who are not on the list.

With a single message, that is simply *Y*(*n*) = min(*X*(*n*), what lay in the box). If all worlds do what step 20 says, nobody ever falls short.

*When a block is over,* `least` of each box is what lies in it now, if that is less.

### Step 17. How coins that have come home are spent

Each gift on a list has its place in the giver's count: it goes from *s* to *s* + *v*. From the block after the one that brought the message, it can be spent like a coin, once, by whoever opens its lock and shows that it stands on the list of a lot that holds all of it (*from* ≤ *s* and *s* + *v* ≤ *to*). It is treated like a coin of the amount

    z = v · y // (to − from)

with the lot's day as its date. So it brings `left(z, age(t, d))`, *z* comes out of `idle[d]`, `dust` grows as in step 7, and its bit is set. (*y* is less than *to* − *from* only if somebody fell short. Then each gift gets that much less.) What nobody fetches decays with its lot.

*If its lock is another box,* anybody can hand it in, and all that it brings goes into that box, under the lock that the gift names for the other side (step 15). (If it would bring nothing, there is nothing to hand in.) So the fee has to come from another coin. If that box has left the list, nobody can hand it in anymore, and it decays with its lot.

### Step 18. What work on another world earns

Do this if the message names work, with *w* for what it names, and only if the *day* that it names is `START` or later. (Work is dated by that day, as in rule 5.6. So work of the first ten years is never paid, not even if its message comes in later, rule 5.4.)

- If `work` is empty, `work` = *w* and `work_day` = *day*, and that is all. The first message only sets the mark.
- If *w* is not more than `work`, nothing happens.
- Otherwise, in the end, `work_day` = max(`work_day`, *day*) and `work` = *w*. But first:

      booked grows by (w − work) · N · (SHARE − 1) // (D · SHARE)

  *N* and *D* are the growth of `pay` and of `done` over the last `WEEK` whole days. But if *N*/*D* was lower over any `LONG` days in a row that ended on day `work_day` or later (as it stood before this message), take the *N* and *D* of the lowest. (Compare fractions by multiplying crosswise, and not by dividing. If the *D* that is left in the end is 0, nothing is booked.)

Whether that much work was really done is checked by one program that is the same for all worlds, and not by the box's own (rule 5.5).

### Step 19. What always holds between ledgers

The sum of step 8 holds after every block, with `expired` and what lies in the boxes added to `prizes` and `wages`:

    Σ idle[d] · f(age(t, d)) + dust + P² · (prizes + wages + expired + the coins of all boxes) = P² · out((t + 1) · DAY)

No box ever pays out more than has gone into it. As long as every world does what step 20 says, none ever holds less than its world gives away. Within a block, the order of the payments changes no amount. (It only settles which places and numbers new coins and boxes get.) And no box is whole for longer than 2P + 1 days after the day `named`.

### Step 20. What a good ledger on another world does

*None of this is a rule of ours.* A box can name any program (rule 9.1). But whoever is about to take coins from another world looks at its program first. A good one shows, with every message, that its ledger does the following. Then nobody who deals with it is let down.

1. **It lets out what has gone in.** It reads in our blocks how much has ever gone into its box from here (`into`), and lets out what is new, as one lot from which each receiver takes his gift. What another world has given it, it reads in that world's own messages.
2. **It gives away only what is sure to lie in its box here when word of it arrives.** That is what lay there by our newest block that it knows, with what the others have given it since, less what it has given away since. And it is nothing at all, unless that box is sure to be whole until then. *A world that writes every day never notices this,* up to 25.7 light-years away, because it comes to just what its own books say. *One that has slept for 40 years does.* Its books still say 100, but by then almost a third of that has run out here. So it writes home first, and gives nothing away until it has read how much is left. *It lowers nobody's coins.* Over there, they stay as good as before. But no more than what is left can go to us, or to a world that settles here. (If its people would rather have the same money as ours again, it can lower all coins alike, so that nobody gains by being the first to leave. The catch: that makes everybody's coins here scarcer, and gives people here a reason not to listen.)
   *How does it find out whether the box will be whole?* It starts with the box's `date` in that block of ours, and goes through the messages that it has sent home itself since then, as in step 13, with a margin for any that get lost. It reckons by *our* calendar and not by its own clock: word of it gets here as many days after that block as light needs for the way out and back. So if there is no ledger here anymore one day, time stands still for all boxes, and the other worlds can go on paying each other for good. By their own clocks, every box would look dead two periods later, and nobody could give anything away.
   *What no program can rule out:* a world that has lost touch with us while we are still here may give away what we later pay only in part. From over there, nobody can tell that from the other case, in which there is no ledger here anymore.
3. **It writes home once a day, about its last block before it heard of the end of our day, and there it closes its list of gifts to us.** So whoever gives something gets the proof that it is on the list at the end of that day, and sends it to the receiver. That proof stays good for as long as the gift can be fetched, however many others come after it. *And why that very block?* Because then the messages of all worlds for the same day of ours fit together, near or far, and nobody has to arrange anything. (Whoever reads another world's block hears of our day from it at the latest. So whatever such a message builds on had not heard of it, either.) This matters only to neighbors who have hardly anything in their boxes and pass it back and forth all day long. All others can pay for each message as it comes. If one gets lost, the next one makes up for it.
4. **It takes in what another world gives it only together with a message that we would accept as well, and only if that world's box can pay for all of it.** To find out, it goes through step 16 for itself, from the newest block of ours that it knows, with the message and everything on which that builds. And it takes in nothing while a block of ours shows that box as running out. (If it did not look, one neighbor's broken ledger could cost people over there who never dealt with it.) It keeps the newest message of each world, and if one falls silent, it sends that along with its own. So nothing ever waits for somebody who has given something away and was then never heard from again.
5. *It chooses the worlds to which its people can give directly.* A message names a sum for each of them, some 100 bytes. Otherwise a stranger could give one electron to every box on our list, until the message fits into no block anymore.
6. *It is no farther away than light goes in one period.* Beyond that, a neighbor keeps its box, or many worlds share one (Part 7).
7. *Coins that came out of a neighbor's own box are another money there,* even if they are ours in the end. They lie in that box, and not in the one here, so they can go home only the way they came, and no sum in a message to us may name them. (*An example:* a world has got 100 coins from its box here and 50 from a neighbor's, and gives 120 straight to another world. Its box here holds only 100, so 20 are missing, and nobody has cheated.) Whoever wants to change the one into the other sends them to the neighbor, who gives them back straight. (A world can also put all of them into one pot. Then all coins there are alike, but if the neighbor's ledger has cheated, everybody there bears the loss. See *A network of neighbors* in Part 7.)
8. *Its blocks name the program that speaks for it,* the first block already, and a later one perhaps a newer program. The oldest box on our list that names this ledger and that program is its own. So wallets here can tell it from one that somebody else has opened in its name. All sums in its messages count from the opening of that box.
9. *It can move into a new box.* The program of a box never changes (rule 3.5), but proof systems and hash functions grow old. So its own rules say from the first day how all of its coins, and whatever still comes into the old box, can go over into a new one with a newer program (rule 9.4). Who decides that over there is its own business.
10. *Neighbors can vouch for it* (Part 5). Then a message about its newest block names no sums, and a second one brings those of the newest block that three of them have confirmed. And if it vouches for others, it names their newest blocks in its own, and never two that do not build on each other. Its messages show that with the same proof, but not in their `knows`, so nobody's sums wait for it.
11. *It checks its own sum.* If its books ever show more coins than have really come to it, because its program had a flaw or a neighbor has lied, it lowers all of them alike. Then everybody there bears the same part of the loss, and nobody gains by being the first to leave.

### Step 21. How to check your program for boxes and other worlds

- The file `numbers_worlds.json`, on the same page as the one of step 9, holds a story of 112 blocks with small numbers (`START` and `LONG` are 3, `WEEK` is 2), and the whole state after each of them. The last new coins come out on its day 11. 74 payments in it do not count, each for a reason that stands beside it. (Locks, proofs and a change of the block time are left out. The very first block names two near misses, which rule 5.2 does not allow. These sums do not ask for that.) Compare only when your program is done. (`mistakes.py` builds 147 mistakes into a program, one at a time, each a way to misread steps 3 to 18. The story shows every one of them. That does not mean that it shows every mistake.)
- *With the real numbers:* 10^60 electrons in a box that goes from day 8,192 of its age to day 8,193 are 999999985098838806152343750000000000000000000000000000000000. One day later, they are 999999940395355224609375000000000000000000000000000000000000.
- `test_worlds.py` runs the small program beside a second one that works quite differently (it looks at an amount only when something happens to it, in exact fractions). In 40 made-up histories, the two never differed by more than 10 electrons in a box, out of 10^30. 4,277 blocks were done once more in another order, and it made no difference. A third program (`second_reader_worlds.py`), written from this text alone, gets the same state after every block of the story, even though it forgets everything after each block and goes on from what the story says. So the clock, the list of coins, and what steps 5 and 12 name are all that these sums have to remember.
- *Can a stranger follow this text?* On 30 December 2026, another copy of Claude, which had seen nothing but this text, wrote programs for all 22 steps (`money_stranger.py` and `worlds_stranger.py`). They agreed with every block of both stories of that day on their first run. So did those of two more copies, which did the same later that day, but for the order of one list, which the text had left open to the first of them. (Where they had to guess, the text has been made clearer since. And when stale blocks came to count in rule 5.6, later that day, and when the curve of new coins changed on the next, the first one's program got the same changes as ours.)
- *`test_worlds.py` also plays worlds that do what step 20 says:* three of them, near and far, that hear from each other all the time and give each other coins. No box ever fell short, none ever began to run out, and every gift that was fetched in time brought its whole amount. The longest that sums ever had to wait was one day, and 12 if 40% of all messages got lost. (If hardly anything lies in the boxes, and goes back and forth all day, it is 34.)

| What if (40 histories for each) | What goes wrong |
|---|---|
| sums never waited (with 40% of all messages lost)? | 211 times, a box held less than its world had given away, and 272 gifts brought less than their amount |
| half of all messages name no sums because these are not ready yet, and each counted as if everything had been booked up to its block? | 41 times, a box held less than its world had given away, and 43 gifts brought less than their amount. By step 16, that never happened, and the longest wait was 16 days |
| three neighbors have hardly anything in their boxes and pass it back and forth all day, and messages cannot come in together? | Their sums wait forever. Of 1,717 gifts, one comes home |
| they can, but each world writes at an hour of its own, about its newest block? | 1,042 of 1,724 do not come home. (If each sends along the others' messages on which its own builds, all of them do) |
| a neighbor falls silent for good, and nobody sends its last message along? | What it gave away last never counts here, and 18 gifts that hang on it never come home |
| a world sleeps for one to two periods, wakes up, and goes by its own books, and not by point 2 of step 20? | If they are far apart, 70 of the 80 others count on more than ever moves. At worst, 83% of it never comes. With point 2, nobody ever does |
| what runs out in a box went to the miners here? (`ignored_world.py`) | If they keep out all messages of a world that has 2%, 11% or 20% of all coins, people hold just that much more than are out in the end |
| there is no ledger here anymore from some day on, and each world reckons by its own clock? | Two periods later, nobody can give anything away anymore. By the calendar of our last block, the three still pay each other at the end of the test, and not an electron is lost between them |

- *The pay:* worlds that do a fifth of all the work, with a fifth of all coins, between the years 100 and 160. The same work earned 93% next door of what it would have earned here on the day when it was done, some 66% at the nearest star, and some 41% at 12 light-years.
- *Does it pay to pretend?* `a_sixteenth_less.py` plays somebody on Earth who calls a ledger of his own a world (rule 5.6). On days that are all alike, his work earns a sixteenth less than that of honest miners, however many blocks go stale here.

### Step 22. Why the steps for other worlds are like this

*For whoever wants to change something. (Part 2 has the reasons for the rules.)*

- **Why do sums wait only if the box cannot pay, and not whenever something is missing?** Two neighbors who hear from each other all day long always build on something that we have not heard yet, so they would wait for each other forever. And whoever has dealt with a world whose proof system is given up one day could bring nothing home anymore, even if his own box could pay for it. *Why is it enough?* As long as every world does what step 20 says, a box can pay for everything once those messages are here on which its own builds, or come in together with it. So if it cannot, one of them is missing. (A computer has checked the proofs: `sums.lean`, and `sure.lean` for point 2.)
- **Why can messages come in together?** Because some need each other. (In computer science, a set of messages that fit together is a *consistent cut* (Mattern 1989), and a picture of a whole system in which news takes time is a *snapshot* ([Chandy and Lamport 1985](https://doi.org/10.1145/214451.214456)).) The catch: such a set has to fit into one block. A later version that gives up a proof system has to say as well that nobody waits any longer for the worlds that relied on it alone.
- **Why does point 2 of step 20 stand there, and not among the rules?** Because our ledger loses nothing if a world goes against it. Only those can lose something who take its coins over there, and they can look at its program first.
- **Why is a box never opened again once it has left the list?** Because every old message could be handed in once more. A world that is heard from again after that gets a new box, with a new number.
- **Why does each list get a lot of its own, and not one sum for all of them?** A list that goes on growing has a new fingerprint each time, so every receiver would need a new proof from somebody who has all of it, and that somebody could ask money for it. A list that is closed once a day never changes again. If a message gets lost, the next one brings its line along, some 100 bytes for each day. (If a world has not written for so long that all of its lines do not fit into one payment, a message about an older block of its goes first.)
- **Why does the daily pay not make a box's time begin anew?** Because it is no sign of life. Only a payment is, or a message.
- **Why does a message that is too old still count?** It is a sign of life of its own day, and `named` sees to it that it keeps the box awake for no longer than that allows. Its sums change nothing, because larger ones have been booked already.

## Part 4. All the numbers in the rules, and which of them are still open

What is *settled* stays unless somebody shows us that it is wrong. A *best guess* has beaten the alternatives that we examined. What is *provisional* may still change.

**Table S1. Every number in the rules**

| What | Number | Rule | How firm |
|---|---|---|---|
| The smallest unit, and a coin | One electron. A coin, or star, is 10^60 of them | 1.1 | Settled |
| The cap | 2^236 electrons, which is 110.4 billion coins | 1.2 | Settled |
| How fast new coins come out | Each day brings eleven times as much as if the coins still to come were spread evenly over the days that are left | 1.2 | Provisional |
| When the last new coin comes out | After 2^64 ticks, 412 years | 1.2 | Best guess |
| A tick | One beat of the hydrogen line, 1,420,405,751.768 a second | 7.1 | Settled |
| The dormancy period | 2^60 ticks, which is 8,192 days or 25.72 years | 4.1 | Settled. It may get longer one day, and never shorter than this |
| How long the decay then takes | One more such period | 4.1 | Settled |
| How long a signature counts | One such period | 4.4 | Settled. It is the most that a promise of ours allows (Part 6) |
| A day | 2^47 ticks, which is 16,384 blocks or 27.5 hours | 7.1 | Provisional |
| A block | 2^33 ticks, 6.05 seconds, on Earth at first. Another world names its own in its first block | 7.1, 7.4 | Best guess. A test network has the last word |
| The shortest and the longest time that a block can stand for | 1,024 ticks, and a quarter of a day | 7.1, 7.4 | Best guess |
| The hash function | cSHAKE256 with a label of our own, and SHA3-512 for the locks of coins and their secrets | 5.1, 8.1 | Best guess. We will compare it with the alternatives once more |
| Signatures | SLH-DSA-SHAKE-128s, 7,856 bytes (some 8,200 for a whole payment). LMS with SHAKE256, some 2,700 for a whole payment | 3.1 | Best guess |
| Fingerprints, secrets, and the room for one in a payment | 64 bytes each | 3.2, 3.6, 8.1 | Settled |
| A near miss | 64 times easier than a block | 5.2 | Best guess |
| How late one may come, how many a block may name, and how many stale blocks deep one may lie | 16 blocks, 1,024, and three | 5.2 | Best guess |
| What the finder of a block gets | A twentieth of what the block stands for, and the tips | 5.3 | Best guess |
| How long only Earth earns new coins | 3,200 days, ten years | 5.4 | Settled |
| How much less work on another world earns | A sixteenth | 5.6 | Best guess. The ten years in which only Earth earns will show whether it fits |
| By which average it is paid | The last 8 days, or the lowest of any 64 days that have ended since that world last reported new work, if that is less | 5.6 | Provisional |
| How much of what is left over can wait | What that world could have been paid in the last 64 days | 5.7 | Provisional |
| The base fee | Doubles for every 11 blocks' worth that come in too fast. In quiet times, one electron for each byte, and one for each new entry on the list. Its *s* is kept in parts of 2^−47 | 6.1, 6.4 | Best guess |
| By how many entries blocks aim to make the list longer | One for every 4,096 bytes of the size that they aim at, 64 at first | 6.4 | That they have a limit and a price of their own: best guess. The number: provisional |
| What a run of the hash's core counts for, in checking | 2 bytes, if that comes to more than the size of what is checked | 6.4 | Best guess |
| How fast the difficulty adjusts | By half, or twofold, for every 512 blocks that the chain is behind or ahead (on Earth 52 minutes). Another world can name a smaller number | 7.2 | Best guess |
| The longest time between two blocks that counts | Two days, 55 hours | 7.2 | Best guess |
| The difficulty at the start | – | 7.2 | *Open* |
| The vote on the block time | Three quarters of the near misses of a period's last 64 days | 7.4 | Provisional |
| The size that blocks aim at | 256 kilobytes (of 1,024 bytes each) at first, some 30 payments, and never less. (Another world names its own first size.) An answer names what gets through within a twentieth of a block's time. The size grows if three quarters of the answers name more, and shrinks if more than half name less, by a 512th a day | 7.5 | Best guess, and the 512th provisional |
| How much fuller a block may be, in bytes and in new entries | Eight times | 6.4, 7.5 | Best guess |
| What goes into the prizes, and what comes back | A sixteenth of what decays. Each day, a 65,536th of what they hold | 10.1 | Provisional |
| How long every program has to carry an old rule | Three periods, 77 years. For gifts from other worlds five, 129 years | 11.2 | Follows from 4.1, 4.4 and 4.5 |

Nearly everything slow in the rules goes by the one period of 26 years, to keep the numbers few. If one of these lengths changes, the others need not.

**What is still open:**

- which proof systems the chain accepts for boxes (3.5), and the one program that checks the work done on other worlds (5.5);
- how a world for which neighbors vouch goes on if two of them fall silent at once (Part 5), how neighbors and keepers can guard the same box (Part 6), and how far a world should believe each of its neighbors (*A network of neighbors* in Part 7);
- how word that has been under way for thousands of years is confirmed anew on its way, because the proof that it brings grows old as well;
- the difficulty at the start (7.2);
- what keeps enough large operators independent of each other, because more than half of the mining together can overrule all others (7.5);
- which weakened copies of the hash function carry a prize, how much each of them brings, how a claim is made, and how somebody pays into the prizes (10.1, 10.2);
- how long a signature of an unknown kind may be, and whether a mark in the number by which a lock names its kind can make old programs refuse it (11.3);
- three numbers that nobody has compared with others yet: the length of a day (7.1), and the two of the prizes (10.1);
- how the powers of two between whole steps are worked out to the last bit, for the base fee (6.1) and the difficulty (7.2). (Bitcoin Cash has a way that needs whole numbers only);
- how many runs of the hash's core each kind of signature counts for (6.4), and how much work a block stands for, to the last digit (5.6, 8.3);
- how a payment, a block and a message are written down, byte by byte;
- what happens to coins that have already begun to decay, if a later version makes the period longer. (Our test for that: a change takes nothing from a coin that lies untouched.)
- and one question outside of the rules: how a layer makes sure that its accounts are in enough hands (Part 6).

## Part 5. What our own software does

None of this is a rule. Anybody can do it differently.

**What our node does.**

- It undoes nothing that lies 1,024 blocks deep or deeper, as long as it has seen two thirds of the usual hash power over the last 1,024. (Over what time it measures the *usual* hash power is still open.)
- It holds back a block whose time runs ahead of its own clock by more than two blocks (12 seconds), until its clock has got there.
- It carries *checkpoints*, a list of past blocks that are known to be good, for at most ten years. They protect newcomers from a false history. Using them means trusting us, who make the software.
- It passes on payments without a tip until they fill an eighth of the size that blocks aim at, and among them those first whose coins come to the most, by amount times age. For more, it asks for a tip, because a fuller block goes stale a little more often. (By our simulation, a payment costs the miner some 4 millionths of what a block pays. So the tip that it asks for grows with the worth of a coin, and gets smaller as lines get faster.)
- It passes on a gift to another world after the work of about 140 ordinary blocks if the gift is small (14 minutes), and of 1,024 if it is large (an hour and three quarters). Whoever wants to wait for less, or for more, can say so. Then comes the light: 14 minutes to Mars on average (3 to 22), and 5.1 hours to Pluto today (4.0 to 7.0 over its whole orbit).
- Far from Earth, it lets four neighbors vouch for a new world. The program that the world's box here names (9.1) then asks for the word of three of them with every message that names gifts. (One without gifts keeps the box awake without them, see step 16 in Part 3.) So no gift from there counts, here or on any other world, before three of the four have confirmed its block, and one of them may be broken or silent (proven, see Part 6). (A neighbor confirms a block by writing its name into its own ledger. Our software does so every day for each world for which it vouches, whether or not it has taken gifts from there.) If one falls silent, the other three confirm a new one. (*Open:* what if two fall silent at once? With seven neighbors, of whom five confirm, it would take three.) Our software takes such a gift only if it knows the four, because anybody can found five worlds and let four of them vouch for the fifth. Whoever does not want to wait can ask for a deposit. (Near Earth, Earth's word alone is mostly quicker.)
- It fills the places that are kept free for later changes (11.1) with random values from the first block on, because what is never used stops working [13]. (Not the bits for signaling a new version. Otherwise it would seem to be ready for versions that it does not know.) And every kind of change that we call possible is to be rehearsed at least once in a generation. (That can keep a skill alive for very long. The Ise Shrine in Japan has been built anew every twenty years since 690, apart from one long gap [14].)
- It can make and check the short proof of the whole chain, up to the last few minutes. Our best guess for that is [leanVM](https://github.com/leanEthereum/leanVM), an open system that is being written for Ethereum. Its makers say that it is not ready for use yet.

**What our wallet does without being asked,** beyond what section 5 says. It sends every coin to itself after about 13 years, on a day picked at random, and sooner if another wait would run out before: the heir's, or the one after which the first key is enough without the second. (So if a wallet has failed, 13 years are left to notice it. Such payments do not count toward a daily limit.) It counts *confirmations*, which are the blocks on top of a payment, and not minutes, because blocks come more slowly once a large miner drops out to mine a second chain in secret. (A block with less work in it than usual counts for less, so the easy blocks after a standstill hardly count.) Whatever part of the usual hash power is missing, it takes for an attacker's. Up to 40% nothing changes, because it always reckons with that much. If 45% is missing, it waits for three times as many blocks, and if half is, it says that no payment is safe yet, and why. (Nobody signs such warnings. Bitcoin had a key for that from 2010 on, and [gave it up](https://bitcoin.org/en/alert/2016-11-01-alert-retirement) in 2016, because it put too much power into a few hands.) And it counts many small payments from one stranger as a large one. It signs again whatever payments it has promised ahead, because they are void once their coins have moved. It backs up a description of every lock together with the seed. It reads the chain at every start, before it signs anything. It keeps only small sums in channels, and reminds the owner to have them watched before a long sleep that is planned. It takes new keys for every channel that runs both ways, because a balance that names no coin would fit any other coin of the same amount under the same keys (3.4). It ends a hash chain after some 130,000 calls (3.4), because closing a longer one would count for more than a block aims at, and a link beyond the millionth might never fit into one. If the owner means to sleep for longer than the heir waits, or for longer than 26 years, it asks for a friend with a payment that is signed ahead (section 6), who has to submit it before the heir may collect, and better for two or three such friends. (The fee comes out of the coin, up to a limit that the owner has signed. A renewal of money that is locked between two sides of a deal can be signed ahead in the same way, if both sign on the first day.) And it keeps the keys for deposits, and those for LMS signatures, in one sealed place, and never rebuilds such a key from a backup, because the count would be lost. If a copy used it a second time, the deposit could be lost, and the key would no longer be safe. It leaves savings on the ledger itself. Before it puts any into a box, it says who gets what is lost there, and it warns if a proof alone opens that box. When it opens a box itself, it asks for a second key of another kind besides the proof (3.5), such as three signatures out of five, which the chain checks itself, as long as no proof system is a finished, published standard. And if no message has come from there for 30 days, a layer closes, and everybody goes home by its last accounts (Part 6). (For another world, the proof alone is enough then, and the 30 days come on top of the light's way there and back. If its first word is still years away, the lock also names a day before which the proof alone opens nothing.)

**More that can go wrong** with an SI that owns money, beyond what section 5 says.

- *An intruder gets into the control panel of the SI,* and gives it orders. In 2025, one agent was made to send off ether worth $106,000 that way [15].
- *The rented disk with its key gets wiped,* soon after nobody pays for it anymore.
- *Its host* cannot easily be kept out. *Trusted execution environments*, sealed areas inside a chip, make it harder to read the key, but then the chip's maker has to be trusted.
- *A second copy that reads the same text* is no help against prompt injection.
- *It gets cheated.* In a test of November 2026, twelve newer models went shopping with real digital dollars, from made-up sellers. They resisted every hidden instruction, but nine of them fell for a dishonest seller at least once. Mostly they paid twice for the same thing, or more than the listed price [16].
- *It slips.* In 2026, an agent wanted to give a stranger a small tip, and sent tokens worth $450,000 [17]. (A daily limit would have made that much smaller, and the theft above, too.)
- *It gets replaced* by a newer model.

**More on the wallet.** It derives all keys from one master key, the *seed*, by one published rule, so that one backup finds every coin (a *deterministic wallet*, as is usual on Bitcoin). (The rule is KMAC256, as NIST has it for deriving keys, SP 800-108r1, with each key's number as its context. FIPS 205 wants a key's three seeds straight from an approved random generator, so this departs from its letter, and needs a review from outside.) Only the keys for LMS are made inside the sealed device, and never leave it. So a lock under such a key also has a way under a key from the seed, or in a second device, as does a deposit's way back after its wait, and no coin is lost with the device. It saves every payment before it sends it, and after a crash it sends the same one again instead of signing a new one, which programmers call *idempotent*. That is not enough if two copies of the owner are awake, or if one starts again from an old backup and has forgotten what it paid, so there is also the one *purse*, a single coin out of which it pays every bill (section 5). Two payments out of the same coin exclude each other, and whoever comes second has to look again. The price: whoever has been paid out of a purse can follow it from payment to payment. An owner that minds can keep a purse for each payee, and fill each of them from income of its own. The wallet also waits longer whenever much of the miners' computing power has suddenly gone.

**What the owner has to decide,** on the first day:

- *Where the seed lies.* It belongs outside whatever gets copied, and not only with the company that hosts the SI, which could shut it down if the bill goes unpaid.
- *How much the SI may spend in a day, with whom, and who may raise that limit.* The limit is a number of coins, so it has to be adjusted when the price swings. If the SI can raise it by itself, a raise should count only after some days.
- *Who holds a second key* and refuses to sign anything above that limit: a simple program that cannot be talked to, or a person. (That is the *co-signer*.) It is best kept with a different hosting company, so that no single host can take the money. And after how long a silence is the first key enough by itself, in case the second gets lost? A short wait helps the owner, but also a thief who has the first key.
- *Who the heir is,* and after how many years of silence the heir may collect.
- *Whether only one copy may pay at a time.* If so, the copy that is awake holds the purse with a key of its own, and another one can take it over only after a day in which nothing was paid out of it. The price is that after a crash, the next copy may have to wait that long. And if there is nothing else to pay, the holder has to send the purse to itself about twice a day.

## Part 6. What is proven, and what is only calculated

**Which of our rules allow the most** (section 4). A computer has checked these proofs, and they hold for any numbers in the place of ours. *On one ledger,* a rule that refuses a step only because that very step would break a promise allows the most of all rules that keep this promise: whatever any of the others lets happen, it lets happen, too. The same is true of any number of such rules together. (Control engineers have long known that, and the term *maximally permissive* is theirs.) The locks are of this kind, and so are the rule that a coin goes only once, and the one that nothing pays out more than it has taken in. *The decay:* suppose that nothing may be left after *s* + *m* days, and that each day may cost at most 2/*m*^2^ of the coin more than the day before. Then no rule leaves the owner more, on any day, than the one that leaves everything for *s* days, and 1 − (*k*/*m*)^2 of it another *k* days later. (Subtract its loss from that of any other rule that keeps both promises. What remains bends only downward, and is not below zero at either end, so it is nowhere below zero.) That is our rule, with one dormancy period for each of the two numbers. The hard cutoff breaks the second promise. *How long a signature counts:* if nothing is to be left three periods after an owner's last evening of signing, however many payments he has signed ahead, then no rule can let them count for longer than one period. *A silent box* (4.5): suppose that a rule pays people here when a box runs out, or lowers the coins over there, or both. Then people here end up with a larger share of all coins. So whoever wants to avoid that has to pay nobody and take nothing. *A box:* of all rules that keep its two limits (4.5), ours leaves the most in it, on every day. *Gifts that wait* (9.4): if none may be cut short that would be paid in full once a missing message is here, no rule that goes by what the ledger can see makes them wait less. *New coins for other worlds* (5.7): suppose that a world's limit goes only by what lies in its own box, that all worlds together never get more than the day's new coins, and that two worlds gain nothing by posing as one. Then no limit allows any world more than its share of all coins. *Gifts between ledgers:* for single gifts, the proof is in our first paper [2]. For sums, it is the one for boxes, with a ledger's whole account in the place of the box.

**What else is proven.** *The base fee holds blocks to their size* (6.1): over any stretch of the chain, blocks never take in more than they aim at, but for 2,615 blocks' worth in all, however rich somebody is. (A second proof of the same kind holds the list of coins to its pace, although a block can also make it shorter, 6.4.) *Never more coins than were made* (4.5, 9): on all ledgers that keep their own rules, taken together, however many there are, however old their news is, and whoever ignores whom. *And with liars among them:* if a ledger takes in more from another than it has given to it, up to some limit, then all honest ledgers together never hold more than was made, plus the limits that they have given to liars. Whoever has believed a liar can make up for it alone, by destroying as many of its own coins, and then there are no more than were made. A ledger like ours, whose limits are all zero, never holds too many, even if all others lie. *A tree or a network* (Part 7): if all coins on a world are worth the same, and a liar who gets through hurts only the coins that came by way of him, then all of them came the same way. (In our first paper no liar ever gets through, because a far payment waits for the word of all worlds where it might be spent [2]. Then a world can have all of it, but it has to wait, and to agree with the others whenever one of them falls silent.) *Holding up a payment* brings a coin only to whoever can open its lock as well, as in a deal that runs out on some day, and to the miners whatever decays in the meantime (4.6). (And whoever pays the miners for it has to outbid its tip in every single block, some 16,000 times a day: Fox, Pai and Resnick [18].) *One capped money needs one beginning,* but no ledger has to stand above the others afterward, if each of them keeps its books rightly. What the tree of boxes is for is that a ledger that does not can be found out by asking a single other one. (A few neighbors that vouch for it will do as well, if its box here waits for them, too. If three of four have to confirm, one of them may be broken or silent.) *No bill is paid twice,* however many copies of its owner are awake (section 5).

**What is forced, and what is chosen?** Part of the design follows from our goals together with physics, mathematics or incentives, and whoever starts from the same goals is likely to end up nearby. If the number of units is fixed and some keep getting lost, something has to come back, or the money ends (section 6). A ledger that several worlds keep together as equals makes all of them wait for word from the others. Between stars, a payment that waits for an answer waits for years. And signatures cannot last if a quantum computer could forge them. The rest is our choice, and could have come out differently: that there is a cap at all, and how high it is, how fast the coins come out, and on which ledger, the 26 years, proof of work instead of proof of stake, and the six seconds. None of the smaller numbers here is forced, either. We fixed each number in the rules because we think that it comes close to the best one. For none of them do we claim that it is.

**Counterexamples to our heuristics** (section 2, and Part 7). *Forbid only what we are forced to:* by that alone, tail emission would win over decay (section 6). *Where two rules do the same job, one of them goes:* we allow two kinds of signatures all the same, because one is safe to copy and the other is small (section 8). *Nobody has to be trusted:* whoever uses the faster layer trusts its proofs and its program (section 8), and somebody at another star who is in a hurry has to trust the sender (section 9).

**More on open questions.**

- *On the miners' pay:* By our low mark, the question of who pays the miners if hardly any coin gets lost comes up after about 146 years, and by a stricter one sooner. The boxes that keep what gets lost can lie on a second layer, or be a saver's own, which a small machine can keep awake without being able to open it. A single saver would gain next to nothing by that. But whoever makes a wallet for many could gain, if the box's program leaves him whatever his customers lose. By our calculation, it would be enough for our low mark if a quarter of all coins lay outside such boxes, and got lost as often as German banknotes did. The largest owners have the most to lose. But nobody has tried contracts to pay the miners together on this scale.
- *On changes:* The proof that would open a sleeper's coin after its lock was broken has yet to be built.
- *On the other numbers:* Above all, how long should a wallet wait for which sum in the first years?
- *On measurements:* With more than a quarter of the hash power, cheats could keep blocks from growing, and with more than half push them down to their first size. With three quarters, or with more than half if they refuse to count the others' answers, they could set any size, though only slowly.
- *On guarding a box:* No guard can do without trust altogether. A box sees only what is handed in. So it cannot tell a false proof, to which honest keepers object, from a true one, to which bad keepers object, and either it pays in both cases or in neither. *Our best guess is two guards and a clock.* The proof and the signatures of a few keepers, such as three out of five, open the box at once. And if no message has come for a while, such as 30 days, a layer closes: a second, small program shows that the list of gifts home is nothing other than the newest accounts, and everybody fetches his coins with his own line in them. (If the layer's own proof could go on alone, anybody could write the next true message, show nobody the new accounts, and so lock in all the others. Another world has no such accounts, because every node there keeps the whole list of coins, and from here nobody can tell silence from death. So for its box, the proof goes on alone.) Then no single failure costs anybody a coin: a false proof gets nothing as long as the keepers are awake, and keepers who refuse can only make everybody wait. (For that, the program has to ask every message for its sums, with everything in them that is due by the day of ours that it names. Otherwise the keepers could sign mere signs of life forever (9.3), and the wait would never run out. So this guard does not go together yet with neighbors who vouch for a world, because then its first message brings no sums, see point 10 of step 20.) A thief needs both, a flaw in the program and keepers who are in league with him (or, at another world's box, silent for all that time). (For another world, the time has to be longer than the way there and back, and to run out while the box is still whole: no later than one period after that, and after two periods at most. And if the box is opened long before that world's first word can be here, the lock needs a day as well, before which the proof alone opens nothing. How long the wait is, and who the keepers are, is up to whoever opens the box.) *What is still open:* bad keepers can write a true message and show nobody the new accounts. Then nobody can fetch his coins, because nobody has his line in the last accounts. No proof can show that accounts were handed out: if an owner says that he got nothing, and a keeper says that he sent it, the box sees the same thing in both cases. But an owner can ask that the layer's program takes in no message unless he has signed for his line in the new accounts, or is sent home by it. Then not even all keepers together can lock him in, and if he misses a message, he has to pay to come back. (That is Levy's *Adamantium* ([2021](https://ethresear.ch/t/adamantium-power-users/9600)). As far as we know, nobody runs it.) Whoever does not want to sign that often still relies on others. And coins that belong to no single owner, such as those in a common pot, need a rule from the start that says who gets them if the layer closes. *Four other ways, each with a catch:* (1) Two proofs by different systems help only as far as the two do not share a flaw. (2) A limit on what goes home in a day would leave time to notice a thief, but he could take that much every day until a new version, and honest owners would have to queue. (3) A wait with a right to object needs somebody who watches, lets him hold up money, and makes everybody wait every time. (4) A box could shut as soon as two valid messages contradict each other. That is a good alarm, because anybody can show the two, as with a deposit (3.3). But by then a thief is gone, unless every gift home waits until the next true message is here, and from a star that takes years. (Paying everybody the same share of what is left would not help at all. A thief whose proof is believed can name any total.)

**The smallest unit** (section 6). The Sun gives off 3.83 × 10^26 watts, which comes to 1.2 × 10^37 joules in a thousand years. If one coin were worth that, an electron would be worth 1.2 × 10^−23 joules. To erase a bit takes at least the temperature times *k* ln 2, by Landauer's limit (*k* is Boltzmann's constant). That is 2.6 × 10^−23 joules at the 2.7 kelvins of empty space, and about a hundred times as much at room temperature. (Most stars are much dimmer than the Sun, so with a coin for each real star, the electron would be worth less still.)

**The numbers in section 6.** With one coin in a thousand lost each year, *e*^−*t*/1000^ of them are left after *t* years. So half are gone after 693 years, and the last of 2^236 electrons after some 160,000. Bitcoin will have 2.1 quadrillion of its smallest units, and at the same rate, the last of those goes after some 35,000 years. (Somebody who signs as jib did that sum on Bitcoin's forum in [2010](https://bitcointalk.org/index.php?topic=362.0).) An entry on the list of unspent coins stays there until nothing is left of the coin, which takes two periods (three, if a payment was signed ahead). So the number of dead entries for every live one is the share that is given up in a year, times twice the period, if as many are in use all the time. Without decay it is that share times the age of the chain. Two stars can deal with each other at half the period in light-years, because an order has to get there and an answer back. (The last row but one of Table 4 in the whitepaper links any two of the 268 systems with a star or a white dwarf within 32.6 light-years that are close enough. Data and method are those of our first paper [2].)

**How long bitcoins stay silent** (section 6). *Open Bitcoin Metrics* says for every day since 2009 how many coins were spent at which age, and how old they were on average [11]. From that we rebuilt the stock of bitcoins by the day on which each last moved. At the end it agrees with the supply, 20.13 million. Between 2017 and 2026, a coin that had lain untouched for one full year moved within the next with a chance of 45%. After three years it was 30%, after six 14%, after eight 4%, and from the twelfth year on between 1 and 2%. (The data lumps some ages together, so beyond the seventh year the single years are estimates.) Section 6 strings these chances together, as life tables do. Of the coins that reached a silent year between 2012 and 2020, 75 to 88 in a hundred had moved five years later. Three programs, written separately, agree to within a percentage point. (A payment to oneself counts as a move, as it does with us.)

**How we got from banknotes to 0.13%.** At the end of November 2026, notes worth 5.57 billion German marks had never come back [19]. Over the 53 years of the mark, notes for some 80 billion were in use on average, which adds up to about 4,200 billion marks times years [20]. Dividing the one by the other gives 0.1326% a year, which our calculations use. Gavin Andresen expected in 2010 that people would take better care of their coins, the more these are worth [21], and then losses might die away. We doubt it, because people look after wallets, not after single coins. If he is right, the miners' pay sinks toward the lowest line in Figure 3 of the whitepaper.

**Where the figures come from.** Tables B2 and 4 of the whitepaper, its charts, the electricity, and what becomes of the miners' pay when losses change are calculations that follow from these formulas, with losses as the text gives them, fees of 0.0028% of the money in use a year (as low as Litecoin's, by [DefiLlama's](https://defillama.com/chain/Litecoin) count for the 30 days to 21 December 2026; a month earlier it was 0.0042%), and power at five cents a kilowatt-hour. Bitcoin's 0.8% is its own schedule: 3.125 new coins a block, against the 20 million that are out. The calculations leave out the prizes, and that the pay of stale blocks comes only a generation later. (If one block in twenty-five goes stale, the miners get 4% fewer coins in the first 26 years than our tables say, and if one in six does, 17% fewer. A sixteenth for the prizes would lower the miners' pay by about 3% at most, around year 170, and by no more than that if many blocks go stale. Later it comes back to them, apart from what has been won.) Many statements come from simulations, above all these eleven: that between one block in twenty-five and one in six goes stale, that slow lines cost hardly any pay, that the chain could carry between 5 and 11 payments a second with the lines that homes have today (14 to 71 megabits a second for sending), how long a block should take, that after some 140 blocks it hardly pays to reverse a payment of a millionth of the money in use, and how many more a larger one takes, that a payment between Earth and Mars would take about two days if half of the miners of a shared chain sat on Pluto (about ten times as long as light takes from here to there), how much cheats could change the size of blocks, how many new coins a block may add to the list, what a pot does for a small world (on a ledger that begins in year 100, whose wallets hold 1, 1/2, 1/3 and so on of the largest one, and get lost as a whole, by chance), how many worlds lie between us and one that is 100 light-years away, and that not an electron goes missing when all the rules run together. (The 1% in Table S2 is for somebody who picks the best moment, and tries again and again, and for miners who earn 0.13% of the money in use a year.) The numbers on young ledgers in Appendix B of the whitepaper come from a simple model: a ledger that starts with an empty fund for its miners, whose coins grow at a steady pace, that loses 0.13% of them every year, and whose fund pays its miners whatever is missing to our low mark. (The $16 for every $1,000, in Appendix B of the whitepaper, holds as long as at least one coin in 3,000 or so gets lost every year, and never a large part of them at once. What has to be added to a coin is at most five thirds of what 26 years of its protection cost. A computer has checked the proof of that, for a fund that also saves what decays beyond the low mark. Without such savings, a world that loses a fifth of its coins at once can fall short again, two periods later.) *By our estimate* means that we worked it out on paper, and that nobody has tested it. The programs and the proofs are on a page of their own, [eukosmia.org/checks](https://eukosmia.org/checks).

There is also a standard way to decide how long to wait for something that may never come: until waiting has cost as much as a mistake would [22]. (Computer scientists call that *ski rental*: rent until the rent has added up to the price of the skis.) At 3% interest, it gives the 51 years after which our coins are gone, if a coin counts 4.7 times as much with an owner who comes back as it does with the miners (ln 4.68 ÷ 0.03 is 51.4), whatever the odds of a return may be.

How often owners come back between year 13 and year 26 will stand on the chain from 2041 on, long before anybody has lost anything. If the dormancy period gets longer one day, and that proves to be a mistake, it can go back to 26 years, for coins that move after the change (section 10).

## Part 7. More on the rules, topic by topic

### On mining and blocks (rules 5 and 7)

**The hash function for mining.** The variant of SHA-3 that we use takes a label (*cSHAKE* [23]), and to give it one of our own is called *domain separation*. (Table A2 of the whitepaper compares the other known ways with our goals, from stake to storage.)

**The curve of new coins** (rule 1.2). Appendix B of the whitepaper compares the one that we calculate with for now with others: with halvings, with curves that never end, and with a logarithm. Two things matter for a program. The program works out what is still to come, and takes the new coins of a day from the difference. So no electron is ever missing or made twice, and on the last day exactly `CAP` electrons are out. And that day should not be the first time that the program ever ends the new coins: in our tests with small numbers, the end comes after a few days, thousands of times. (Bitcoin's first program had a flaw at that spot. After 64 halvings, some 250 years, all its new coins would have begun to come out once more. It was mended in 2014, see [BIP 42](https://github.com/bitcoin/bips/blob/master/bip-0042.mediawiki).)

**Near misses** are called *shares* in mining pools, and *weak blocks* in proposals for Bitcoin. A twentieth of what a block pays goes to whoever finds it, and the rest is shared out by the day. Pay for them has a low *variance*. And there is a theorem on their side: only one way of paying miners treats all of them alike, pays out everything, and never rewards anybody for splitting up or for joining forces, even if he dislikes swings, and that is to pay each by the work that he has done (Chen, Papadimitriou and Roughgarden [24]). No chain can see the work, but it can count hashes that meet an easier target. (One machine among many millions would still do better in a pool.)

**Can the four numbers of the near misses be calculated?** There is a formula for each, and each of them leaves one thing that somebody has to decide.

- *64 times easier than a block.* The more near misses somebody finds, the more even his pay: it swings by one over the square root of their number, and a swing hurts by its square. But each of them also costs room. Together, the two costs are lowest where they are equal, by the same law that says how often a long calculation had better save its work ([Young 1974](https://doi.org/10.1145/361147.361115)). By a rough sum of ours, the best number is about 50 if all miners together earn $100 million a year, and about 160 at a billion. (Even half or twice the best number costs only a quarter more.) *To decide:* how much people mind uneven pay.
- *At most 16 blocks late.* The Internet's timers wait for the usual time and four times its usual swing ([RFC 6298](https://datatracker.ietf.org/doc/html/rfc6298)). By that rule, 16 blocks do for a near miss that takes 37 seconds to get around. *To decide:* how slow a line may be.
- *A twentieth for the finder.* With less than a 64th, a block would count for less than a near miss, and with more than a ninth, the finder's luck would swing the pay more than all the near misses do. *To decide:* what it takes so that somebody puts a block together at once.
- *Three stale blocks deep.* If one block in six goes stale, at most one near miss in 1,300 lies deeper. *To decide:* how many may get lost.

**Why stale blocks count for the clock.** If they did not, a large miner could gain by hiding his own blocks for a while, as on Bitcoin, where that pays from a third of the hash power on at the latest ([Eyal and Sirer 2014](https://arxiv.org/abs/1311.0243)). Here, by our estimate, the best-known way of doing it pays nobody who has less than about 45%.

**How long should a block take?** Quick blocks bring a payment onto the chain sooner, but more of them lose their race against another one. We compared seven block times, from 0.76 to 48 seconds, each twice as long as the one before. In the first of three networks, the typical miner hears of a new block after a quarter of a second. Our simulation then loses as many blocks as [Nervos](https://explorer.nervos.org/) does today. In the second, it takes half a second, about as long as a block needs to reach half of [Bitcoin's public nodes](https://www.dsn.kastel.kit.edu/bitcoin/). In the third, it takes a whole second, and as many blocks are lost as on Ethereum while it was mined, [one in thirteen](https://etherscan.io/uncles) at 13 seconds a block. The question was how soon a payment of a millionth of all the money in use is safe from somebody with 30%, 40% or 45% of the hash power. The best block time is about three, six or ten times that delay, depending on which of these it is to withstand. *Six seconds is the shortest of the seven with which the payment gets safe in all nine cases.* With three seconds, it would be safe a third sooner on the first network (after 9.5 minutes and not 14.5, against 40%), but on the third, with 45% against it, never. With twelve seconds, it would take up to 70% longer than with six. So six seconds is where we start. A test network will show how fast the news really travels. If the typical miner hears of a new block within half a second, three seconds would do better.

**How the chain tells the time.** The 26 years of section 6 do not go by the calendar. A computer cannot know the date by itself. Somebody has to tell it, and can lie. So the chain goes by its *block height*, much as Bitcoin does for its halvings: it counts its blocks (here the stale ones, too), and each one stands for the time that it is meant to take. In the rules, the miners' timestamps only serve to adjust the base fee and the *difficulty*, which is how much work a block takes.

**If the chain ever stands still,** the difficulty falls while everybody waits, which engineers call *real-time targeting* [25]. So on Earth, a millionth of the usual hash power would find the next block within half a day, and a single small computer within two days, however many miners have gone. Because the time between two blocks counts for at most two of the chain's days, the chain then makes up for at most some 33,000 blocks, within hours, and its clock loses the rest of the pause.

**Table S2. What waiting protects against**

| Against | How long | What it does |
|----------------------|---------------------------------------|----------------------------------------|
| Somebody with less than half of the hash power | About 140 blocks (fourteen minutes) for a millionth of all the money in use. Some 60 more for ten times as much, 60 fewer for a tenth of it, and only 14 in all for a thousandth | In our simulations, it then hardly pays to reverse the payment. With 40% of the hash power, an attacker earns less than 1% more by trying than by mining honestly |
| Somebody with more than half | There is no safe wait | Each further block adds only what it pays the miners to the cost of undoing the payment |
| Somebody who shows up with a long chain that he mined in secret | 1,024 blocks, about an hour and three quarters, if your own node was online the whole time | By default, our software undoes nothing that lies so deep, as long as it still sees at least two thirds of the usual hash power |

If a node sees less than two thirds of the usual hash power, the network may have been cut in two, a *partition*, and then the parts have to be able to come back together. The default about deep blocks is not a rule, and like every other of its kind it can leave nodes that saw different things on different chains. It protects whoever was watching. A newcomer goes by the most work, which shows the true chain unless somebody has out-mined all the others. If somebody has, the newcomer must ask others which chain is the true one.

**How large a full node would get.** If the currency ever carried all of Earth's cashless payments, and 99 in 100 of them were made on the second layer, the list of unspent coins would take 8 to 16 terabytes, by our estimate, and a year's payments up to 160 terabytes more (some 31 megabytes in every block), though nobody has to keep old payments once they are verified. Nodes could keep only a short fingerprint of the list, as Andrew Miller proposed for Bitcoin in 2012, after an idea of *ByteCoin*'s [26]. But then somebody has to keep the proofs for it up to date.

### On the fingerprints and the short proof (rule 8)

**What the third fingerprint covers** (8.1). All coins that were unspent before the block, and everything else that it is checked against: the clock, the block time, and how far the chain is behind its timetable (7.2); how much has lain untouched since which day, what the prizes hold, what today pays and who has earned what of it, and how many places on the list have been given out (Part 3); the *s* of both base fees (6.1, 6.4); the size that blocks aim at (7.5), and the answers and votes so far (7.4, 7.5); what lies in each box, with what has ever gone into it and out of it, how much work its ledger has named, and what still waits for it (5.5 to 5.7); how many boxes have been opened; what work has earned here on each day so far, today included (5.6); and whatever else steps 5 and 12 in Part 3 name. Which near misses have been named already can be read from the last 20 blocks. (SHA3-512 takes no label, so what goes into it begins with one of a fixed length.)

**How can a proof so short vouch for years of payments?** To make the proof, the whole calculation has to be written out in an *error-correcting code*, a form in which a mistake anywhere shows up in a large part of it. Then it is enough to check a few hundred places. They are selected by the hash of what was written, so its maker cannot choose them (the *Fiat–Shamir transform*). The proof is also *recursive*: proofs verify earlier proofs, two at a time, so a small machine needs only the newest, about a third of a megabyte by our estimate.

**Who makes the proof?** Because the rules do not need the proof, nobody is paid for making it either. By our estimate, which has not been tested yet, one good laptop could keep up with 100 payments a second, for some $22 of electricity a year at five cents a kilowatt-hour. So a miner or a shop can afford it, if it wants customers with small computers. For the past, a new node can choose: it can take it from the proof, or verify it from the first block on, as long as somebody still has the old blocks.

Three things the proof does not show. *Is this the real chain?* Somebody could secretly mine a second one that keeps every rule as well, so the machine also compares the work behind the two. *What do I own?* The machine has to ask a full node for that. Any of them will do, because every block *commits* to the list of unspent coins with a fingerprint, against which the answer can be checked. (That proves which coins are there, but not that none has been left out.) *What happened in the last few minutes?* The proof lags behind by that much, and every payment that has just come in lies there. Until it catches up, a small machine checks those blocks itself, or trusts that most miners keep the rules, as on Bitcoin.

If the currency ever carried all of Earth's cashless payments, only firms and enthusiasts could still run a full node (see above). Everybody else could verify the proof, and walk away from a chain that breaks the rules.

**If the short proof is late,** nothing else has to wait for it but what is built on it: the boxes, the faster layer for trading, and the program that checks gifts. Full nodes verify every block themselves, and while the chain is young, so can every newcomer, from the first block on. (If somebody fills every block with junk, that is 1.4 terabytes for the first year, some 30 hours of downloading at 100 megabits a second.)

### On payments and locks (rules 3 and 4)

**Signatures.** Engineers call the first kind *stateless*, and the second *stateful*. A sealed device for the second is a *hardware security module*. That suits a firm with one such machine better than an SI that may be copied. (With SLH-DSA, the label of rule 3.1 goes where the standard has a place for it, FIPS 205's *context string*. LMS has none, so there it stands in front of what is signed. Of LMS, all forms count that SP 800-208 has with SHAKE256 and 32-byte outputs, in its Tables 5 and 6, and HSS made of them. A key names its form by the type numbers in IANA's registry for LMS, to which the standard points.) With the first kind, signing takes about a second on one core of a small rented server, and a few seconds on an old laptop. Checking takes milliseconds.

**Locks.** The technical names are *timelock*, *multisignature*, and *hash lock*, which opens for whoever shows the data that belongs to a given hash. A lock that counts how long coins have lain untouched, a *relative timelock*, can run for some 15 months at most on Bitcoin [27].

**What a deposit cannot do.** Cryptographers call it *equivocation* to sign two statements that contradict each other. A deposit has its limits. It punishes only signing twice, and not goods that never come. (For those, two strangers can lock the money to any two of three keys, and give the third to a referee whom both accept, which is called an *escrow*.) What is lost goes to the miners in time, and not to the victim, because otherwise a cheat could pose as its own victim.

**Programs on the chain.** On Ethereum, users can put whole programs on the chain, called *smart contracts*. Here those belong on a layer above the chain, and not in the rules.

**Channels.** A channel needs more care than a coin. An owner who is away for long needs a *watchtower*, somebody who keeps an eye on it. And one who comes back from an old backup can lose what has come in since. (On Lightning today, such an owner can lose the whole channel. Here the newest balance simply replaces the older ones, as was proposed for Lightning in 2018 under the name *eltoo* [28].) An SI that pays by the call can use a channel that runs only one way. Then each call pays with 64 bytes, the next link of a *hash chain*, and needs no signature until the payee closes it. It takes a new chain for every channel, because the links that one close shows would open any other lock under the same chain. (Ronald Rivest and Adi Shamir proposed that in 1996, and name two others who had the same idea [29].)

**The faster layer.** Whoever opens a layer names its program, and from then on its box opens only for a proof that this program has been followed. One operator with a fast computer and a deposit at stake, the *sequencer*, takes the orders. As long as a layer is in use, nothing in its box runs out, and what becomes of the coins of a dead owner there is up to its program. Our website will name programs that have been reviewed, by whom and when. That list is a starting point and no more: anybody can publish such a list, and every owner decides whose to go by. The proof cannot show which order came in first, so a sequencer could put its own ahead of the others. On Ethereum, what can be gained in this way is called *MEV*. A layer of this kind is called a *validium* there, the way out when the sequencer stops answering an *escape hatch*, and the question of who keeps a copy of the data *data availability*. What every node has to know is how to verify such a proof. That is why the chain accepts only a few proof systems, though any program written for them. Whoever puts money on such a layer therefore has to trust the proofs and its program. Ordinary payments need neither.

### On what nobody moves (rule 4)

We have weighed three other ways of dealing with lost coins that keep the cap.

- *A pot* collects what decays, and pays out an eighth of what it holds in a period. It would hold the miners' pay almost steady when losses suddenly change. (Without one, if nobody lost a coin for ten years, the pay would sink to two fifths of the usual for a while. And if a tenth of all the coins got lost on one day, and all of them had last moved on one day, it would climb for a generation, and then fall to about a seventh overnight. But our wallet renews coins on random days, which spreads that fall over 13 years.) But it is one rule more, and the miners would earn less in the first thousand years. A small world, where a single lost wallet can hold a good part of all the money, may want a pot of its own. One that begins with a 64th of all the coins there, helped by new coins from Earth, kept the pay at our low mark through nearly every year of our simulations, even with only a hundred wallets.
- *A line of idle coins:* the miners take those that have lain untouched the longest, never before one period is over, and faster the longer the line gets. It balances itself, but a coin would go all at once, on a day that nobody could know.
- *A period that sets itself:* each block takes only as many idle coins as the miners need, the longest idle first, as in a variant of the plan for Rincoin [30]. But then somebody has to say what the miners need, nobody could promise an owner any period, and almost three coins in four would be dead in the long run.

### On other worlds (rule 9)

**Ledgers and worlds.** A chain can serve any place whose latency is far below the block time: a planet with everything in close orbit around it, a large station, or a ship. But from Mars, every payment on Earth's ledger would take about 40 minutes, for the light there and back and for the wait until it is secure. A ship starts its chain before it leaves, and takes its coins along. If they decay there, they do it by the time that passes on board, however fast it flies. A world gets nothing for being one, because otherwise one person could pose as a thousand worlds, which is called a *Sybil attack*.

**How long a gift takes.** A gift takes as long as any payment on the sender's own world, plus the time that light needs for the distance. (On its way to Earth it also waits for the end of our day, at most 27.5 hours, because a good ledger writes home once a day.) Nothing decays on the way, however long it is, because every ledger reckons from the day on which the gift has reached it. What can run out in the meantime is the box at home, and with it the way back (4.5). (A gift that is to go on by itself, from neighbor to neighbor, needs an open box at each step, see 9.2.) (One thing we take for granted: that a ledger can tell which chain another world really uses.)

**More on the box.** The Bitcoin developers' name for the chain at the other end is *sidechain*, and they called it a *firewall* that no more can come back than went out. Strictly speaking, what lies in the box is the right to come back, and the coins are where people use them. If the ledger on Mars ever made coins out of nothing, its honest owners might be left without any, because nobody could tell the false coins from theirs. And the box is no extra, because every layer on Earth that runs a program uses the same one. Only the distance is new, and that can be rehearsed at home, by holding messages back. But a box is only as safe as the ledger behind it. So a young ledger, with few miners, had better begin with a few known keepers.

**Can there ever be too many coins?** On a single ledger, never. And on all of them together, not either, as long as each keeps its own rules. A gift is crossed off on one ledger before it comes out on another, and what runs out in a box pays nobody. So it does not matter how old anybody's news is, or who no longer listens to whom. (Proven, and a computer has checked the proof.) *And if a ledger lies?* Then it may make as many coins as it likes, but that can hurt only worlds that believe somebody, and never by more than the limits that they have set (see *A network of neighbors* below). Earth's ledger believes nobody, and never takes back more than it has given.

**How far does one step reach?** The newest block of ours that a world *D* light-years away can name is 2*D* years old when its word gets here. So by the two limits of a box (4.5), a world that sends word every *g* years loses nothing as long as 2*D* + *g* is no more than two periods. If word comes every day, that reaches 25.7 light-years. Up to there, we counted 135 star systems (brown dwarfs left out) in the table of Reylé and others ([2023](https://arxiv.org/abs/2302.02810)). (Both sides of this are proven, and a computer has checked the proof.) For such steps to lead on from star to star through a whole galaxy, at least one star system in 50 or so would have to be inhabited, if they lie as close together as around us (by our simulation). (Between one galaxy and the next, there are hardly any stars to step on. A ship on its way there can take a ledger and its coins along, but their way home closes behind it.)

The box of a world that has never sent word stays whole only if the first word gets here within 26 years of the first gift, so only up to 13 light-years away, unless somebody here renews it in the meantime. (A single electron is enough for that, and then it is 25.7.) The gift itself loses nothing, but from farther away, less of it could come home. So a ship had better open its box before it leaves.

**Farther out.** If a world in between dies out, the worlds behind it keep their coins, and can go on paying each other. But their way home is closed, unless a neighbor carries that ledger on from a copy. And coins that came by different ways may not be worth quite the same, just as notes from different banks once were not [2]. A world avoids that if it takes all its coins by way of one neighbor.

**No gift can get lost on the way.** A heartbeat does not speak of single gifts. It says how much its ledger has ever given to Earth, in all, with a fingerprint for each day's list. So if a message gets lost, the next one makes up for it, and if somebody hands in an old one again, no sum changes. Whatever is new on a list arrives as one amount, and each receiver takes his gift out of it by showing that it is on the list. What nobody fetches decays on the ledger where it has arrived, and after that nobody has to remember it anymore. (Vitalik Buterin remarked in 2018 that remembering old transfers and remembering idle accounts are really the same problem, and that one mechanism had best solve both [31]. Here decay does.)

**Gifts between two other worlds.** As long as gifts between two other worlds go by way of Earth, everything is recorded in one ledger, and nobody can give the same coins to two places. But Earth's word reaches the receiver later than the gift itself, by up to twice the distance from Earth to the nearer of the two worlds. Between planets, that is minutes or hours. Between two neighbors in the middle of our galaxy, it is more than 50,000 years. The word of three of the giver's four neighbors comes later by no more than light takes from the giver to the third-nearest of them and back, however far away the receiver is, and however many worlds there are (a computer has checked the proof). So all that counts is how close together worlds lie. By our simulation, the delay is typically about as many years as two neighboring worlds are light-years apart (the cube root of the space that each has to itself). Around us, that is some eight years if every star system is inhabited, and some 16 if one in eight is. So far from Earth, a world does well to let neighbors vouch for it (section 9, and Part 5). Its box here waits for them, too. Otherwise the same coins could go to a neighbor by one of its blocks, and home by another that he never sees. The price is that its gifts home take longer as well, by the same delay. (Our first paper waits for every star where the coins might be spent [2]. That holds however many ledgers are broken, but the wait grows with the reach of the money.) (Payments that a few named computers confirm, and not all of them, have been tried on Earth [32].)

**What the proof on gifts leaves out** is that boxes can run out. Whatever has run out can no longer be passed on by way of that box (2.5). And it speaks of single gifts, while a ledger that hears straight from another world counts by sums, and takes in such a message whole or not at all. For that, the simpler proof for boxes does (Part 6). As long as a ledger's sums are covered by what it has got, nothing is refused. If they are not, it has given away more than it got, and no rule that keeps out counterfeit coins could take in the whole message.

**How miners on other worlds get paid** (rules 5.5 to 5.7). *Why a sixteenth less than here?* Because otherwise it would cost nothing to call a ledger on Earth a world. *Why the lower of two averages?* So hardly anybody gains by holding a heartbeat back, and a short burst of mining here cannot spoil the pay of a distant world. (The 64 days are a 128th of a period.) *Why once a day?* At one block, the ledger settles with all other worlds for the coming day, so every block of that day pays the same. *Why never a larger share than the world has of all coins?* No coin lies in two boxes at once, so all worlds together can never get more than the day's new coins. And whoever calls a ledger of his own a world gains nothing by it. (No rule could pay small worlds more for the same work, because whoever is large would then pose as many small ones [33]. And one ledger has to keep the count, because nobody knows beforehand how much work will be done where, see 1.2.) Nobody has to prove where he is, Earth waits for nobody, and even after a long silence, the pay never exceeds the timetable.

The farther away a world is, the less its work earns, because it is paid by what the same work brings here when the news arrives, or at its lowest since that world's last report (5.6), and that falls as mining grows. If mining grows by 3% a year, and goes up and down by two thirds of a percent a day, then between the years 100 and 160 the same work earns 93% on Mars of what it would have earned here on the day when it was done, about 67% at the nearest star and about 41% at 12 light-years. (If it goes up and down by 1.5% a day, as Bitcoin's has since 2019, that is 92%, 53% and 32%.) From beyond 26 light-years, no work counts here, because nobody that far away can keep a box here awake (4.5). That costs little, and nothing at all once the last new coin is out. (The two fifths and the quarter in Appendix B of the whitepaper hold in both cases, if a piece of work costs a tenth more there than here.)

The rules cannot make a world's part of all the coins grow, but they keep new coins from making it much smaller. A world with a tenth of them in year 100, whose miners do a tenth of all the work, would still have a tenth in the long run if it is as near as Mars, and 9.9% at the nearest star. Without these rules, it would be 9.5%. After 412 years all coins are out, and rules 5.5 to 5.7 have nothing left to do. None of this can be tried out for real in the first ten years. Until then, it has to prove itself on a test network, with made-up worlds.

If a ship retires, its people send their coins on to the place where they stay. If it is lost, its box here runs out, and its coins are lost with it.

**The heartbeat** (section 9). The message that keeps the box of a distant world awake names a block of the ledger there, with a proof, and the newest of Earth's that is known there. (On a young ledger, the signatures of a few known keepers can be asked for besides the proof. They say which block comes next, and the proof still shows that every coin was given away by its owner.) It is best sent every day, because Earth's miners decide what gets into a block, and then a refusal shows the next day. It also names the sum of all gifts. One long proof does for all the gifts of a day, each receiver only has to show that his gift is on that day's list, which takes about a kilobyte, and nobody pays for fetching what belongs to others. (Our first paper would rather count each gift by itself, because in a sum a single gift that is not covered drags down the others. A good program for a box never lets such a gift into a message.) It is best to speak of the last block over there that had not heard of the end of our day yet. Then the heartbeats of all worlds for the same day fit together (a *snapshot*, see Appendix A of the whitepaper), and even two worlds that pass the same coins back and forth all day long never wait for each other forever. And a good ledger takes in a neighbor's gifts only with a heartbeat that Earth would accept as well, and only if the neighbor's box here can pay for all of them. It keeps the newest one, in case the neighbor falls silent. (Step 20 of Part 3 has all that a good ledger does.) *Who pays for a heartbeat?* Whoever hands it in, as with any payment. That is worth it to everybody who waits for a gift in it, because nobody can fetch his before it is here. And its world sees in our blocks who handed in the last one, and can thank him with a gift in a later one.

**Farther than 26 light-years** (section 9). Whoever speaks for a box has to live within 26 light-years of the ledger on which it lies (4.5). So farther out, we see three ways, and none of them needs a new rule: boxes from neighbor to neighbor, one box for many worlds, and a network of neighbors.

*From neighbor to neighbor.* Each world keeps its box with the next one. The coins themselves hang only on the ledger where they lie. But their way home leads through every ledger in between, and the farther out, the more of them there are: one for every 19 light-years, if one star system in eight is inhabited (by our simulation). If there are *n* of them, and a world lasts *L* years on average, that way is closed after *L*/*n* years on average, because one of them has died out. At 100 light-years, four or five worlds lie in between, and if each lasts 1,000 years, that is after some 220 years. At 10,000 light-years, there are more than 500 worlds in between, and it is after two. From then on, the worlds behind the gap have a money of their own. Neighbors can prevent most of that. Whoever has a copy of a dead world's ledger can carry it on, just long enough to move everybody's coins one step up, to the world before it. (That helps whoever still has his keys. If a world is destroyed suddenly, most of its owners are gone as well, and what they had there is lost for good.)

*One box for many worlds.* A box may name any program (3.5). So a whole network can share one, and the worlds nearest to us speak for all of them. Then a coin hangs on none of the ledgers in between, however far away it is. But the box no longer keeps these worlds apart. If one of them fails, it can cost all the others, so they had better vouch for each other (Part 5).

*Why boxes from neighbor to neighbor are not enough for a whole galaxy.* They make a tree, and in every tree, some neighbors are far apart. Take worlds all along a circle, and any tree that joins them. There is always one world without which the tree falls into pieces that each hold no more than half of the circle. So on the side of the circle that lies away from that world, two worlds next to each other are in different pieces. The way from one to the other leads through it, and is about as long as the circle is wide, or longer. In our simulation, where each world keeps its box with the neighbor nearest to Earth, two worlds ten light-years apart were typically some 400 light-years apart by way of the boxes. And for about one pair in seven, even 30,000 light-years away, the nearest ledger on which both hung was Earth's.

*A network of neighbors.* Our ledger takes back from a world only what lies in its box here. Far from here, a world can also take in more than that from each of its neighbors, up to a *limit* for each. If it does so only with the world that founded it, the books are a tree. If it does so with several, they are a network. (Computer scientists call it a *credit network*, and found that it gets payments through almost as well as a system with a center, if it is well connected [34].) No rule of ours has to change for that. *What it is good for:* it holds together. The way home from *Planet Omega*, 100,000 light-years away, leads through at least 3,888 ledgers, and if one in a thousand has failed, it is closed in 98 cases out of 100. In our simulation with 100,000 worlds, when one ledger in ten failed, a typical world could still reach fewer than 100 of the others, in both kinds of trees that we tried. When each world dealt with its six nearest neighbors, nearly all of them (96%) stayed connected even after half of the ledgers had failed. *The trade-off:* if a neighbor lies, everybody on that world bears the loss, up to the limit, and not only those whose coins came by way of the liar. For once a lie has got through, no world can have all three: coins that are all worth the same, lies that hurt only the coins that came by way of the liar, and another way out if one ledger fails. (Proven, see Part 6.) And until that world has destroyed as many coins as the liar made up, others that trust it can be hit as well, up to their own limits. Nobody can make it do that, but it gives them a reason to send its coins back, and to trust it less. How large such limits should be is open. (All of a world's limits together come to at least all the coins that it holds, because each of them came from some neighbor. So what protects it is how little room is left in a limit, or how fast it may be used.)

### On changes and repairs (rules 10 and 11)

**Which copies carry a prize?** That is open. Our best guess is copies of SHAKE256 that have only *n* of the 24 rounds of its core, as the SHA-3 standard itself defines them, with nothing else changed (*reduced-round* versions). For each *n*, from the first that the Keccak team's own contest still lists as unsolved on the day of the first block up to 12, there are two prizes: one for two different inputs with the same 64-byte output, and one for an input whose output is the fingerprint of the first block's news, which nobody can know beforehand. The more rounds, the larger the share, *n* shares for *n* rounds, as in that contest. Whoever claims one first hands in only the fingerprint of his answer and of the lock to be paid, in the room that every payment has for one (3.6), and the answer at least a day later. The first answer wins whose fingerprint is that old. (Of two in one block, the younger fingerprint wins, and of two from the same block the smaller. The answer also has to show in which older block that fingerprint stands, because no node has to keep them all.) So nobody who sees an answer can make it his, and nobody can reserve a prize and then wait in safety until it has grown.

**How much is in the prizes?** Until the 2050s, when the first idle coins can decay, only whatever people pay into them. After 100 years they hold about half a percent of all the coins in use, and about 2% in the long run, if one block in twenty-five goes stale. Whoever claims one of them takes only its own share, and leaves the others as large as they were.

**If the alarm goes off,** a new version chooses the next hash function. None is named in the rules, because a function that waits unused for decades is code that nobody has tried. It comes from a family that shares nothing with SHA-3's core, as SHA-512 does today. The new version hashes the whole past again with that while SHA-3 still holds, and moves mining over in steps: for one period both count, and the new one's share of the blocks rises from none to all (within a day, if SHA-3 should break overnight).

**If a kind of lock is ever broken,** it closes for sleepers as well. But then the same change has to open their coins to something that no thief has, such as a proof that the owner knows the seed behind the key. That helps against a flaw in one kind of lock, but not against a weaker hash function, because the seed and the proof rest on it, too. (There is more below on what a new version may not do.)

The rules need no keeper, but the programs that follow them do, because computers change. Anybody can write one. But if two of them ever disagree about a block, the chain splits, so nobody should rely on a new one before it has been compared with the old one for a long time.

**What a new version may not do** (section 10). *Take nothing from a coin that lies untouched* means more than its number of electrons. Its share of all the coins counts as well, so new coins can never come sooner than planned or in greater number, though they may come later. And moving a coin after a long sleep has to stay as cheap as moving any other. What the test does not protect are coins that only a mistake in the program has made. (In August 2010, one payment on Bitcoin made 184 billion of them, and a mended program undid it [35].) Each version names the day from which it counts. If nearly all the miners signal that they are ready, it can count sooner. We do not make it a vote, because holding a signal back costs nothing, so a few miners could stop everybody. A payment goes by the rules of the day that it names, but only in what can hurt nobody but the payer. Which locks open a coin goes by the day on which it last moved. So a wallet that has slept through a change can name the last day before it, for as long as that lies less than a period back, and goes over to the new rules only when its owner says so. A gift from another world is read by the rules of our newest block that was known there, because its writer could not know any others, but whether it is true is always checked by the newest program. An old message can keep a box whole for two periods at most, and one period later the box is empty. What has come home by then decays within two more. So the old rules for gifts have to be kept for five periods after a change, 129 years. If a proof system has a mistake that can be mended, a new version mends it. If it cannot be mended, a new version stops accepting it, and no gift waits any longer for a heartbeat that rests on it alone (9.4). A box that opens only with such a proof then has to stay shut, because nobody can tell a thief's proof from a true one, and it runs out. A box that can be opened without it goes on.

### On our nine heuristics

Some of the nine heuristics in section 2 of the whitepaper need a word more.

- *Game theory* is the study of what is best for each when that depends on what the others do. We mean above all *robust mechanism design*, which looks for rules that assume as little as possible about whoever lives by them.
- *On incentives:* Where people already have a reason to do something, we make no rule for it. Where the rules deal with a price, such as the fee, they may say how fast it moves, but never what it is.
- *On the miners' pay:* How much is enough depends on prices, machines and attackers that nobody can foresee. Our calculations only test how far the pay can fall.
- *On forbidding only what we are forced to:* Others have aimed for something similar in other words (Appendix A of the whitepaper says who). Of two rules that do the job, we take the one that forbids less. Where two rules do the same job, one of them goes. The rules contain only what cannot be added later, or what works only if everybody does it. What later generations can decide for themselves, here or elsewhere, we leave to them. For ten of our rules there is a proof that no other rule could keep the same promise and allow more (section 4).
- *On what a node has to store:* What is wrong with a growing heap of lost coins is what engineers call *state bloat*.
- *On using the money:* The rules contain no bonus for using it, and no penalty for using another. A bonus could be collected by paying oneself.

## References

*Claude has read each of these in full, unless the list says otherwise. No person has checked that yet. (Works that are named without a number are credited by name only, and not all of them have been read in full.)*

1. SVVAYED (2027). [Eukosmia: An interstellar currency for self-sovereign superintelligence](https://eukosmia.org/papers/eukosmia-whitepaper-0.1.pdf). Draft 0.1.
2. SVVAYED (2026). [Astromonetary theory: Money constrained by physical law](https://doi.org/10.83249/fege-t692). *alphaXiv*, 2612.astromonetary-theory.
3. Shapiro, M., Preguiça, N., Baquero, C., & Zawirski, M. (2011). [Conflict-free replicated data types](https://doi.org/10.1007/978-3-642-24550-3_29). *Stabilization, Safety, and Security of Distributed Systems (SSS 2011)*, LNCS 6976, 386–400. Read as their longer [report](https://inria.hal.science/inria-00609399v1/document).
4. National Institute of Standards and Technology (2024). [*Stateless hash-based digital signature standard*](https://doi.org/10.6028/NIST.FIPS.205). FIPS 205, 13 August.
5. Dienst, D., et al. (2025). [Proof-of-activity reclamation](https://mailing-list.bitcoindevs.xyz/bitcoindev/aHgQaJOEe0x0b0HY@petertodd.org/). Bitcoin Development Mailing List, 10 to 20 July.
6. Babaioff, M., & Nisan, N. (2025). [On the welfare of EIP-1559 with patient bidders](https://doi.org/10.1145/3736252.3742616). *Proceedings of the 26th ACM Conference on Economics and Computation*, 740. Read as [arXiv:2502.20031](https://arxiv.org/abs/2502.20031), version 2.
7. Chung, H., & Shi, E. (2023). [Foundations of transaction fee mechanism design](https://doi.org/10.1137/1.9781611977554.ch150). *Proceedings of the 2023 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA)*, 3856–3899. Read as [arXiv:2111.03151](https://arxiv.org/abs/2111.03151), version 3.
8. Roughgarden, T. (2024). [Transaction fee mechanism design](https://doi.org/10.1145/3674143). *Journal of the ACM*, 71(4). Read as [arXiv:2106.01340](https://arxiv.org/abs/2106.01340), version 3.
9. Lavee, N., Nisan, N., Pai, M., & Resnick, M. (2025). *Does your blockchain need multidimensional transaction fees?* [arXiv:2504.15438](https://arxiv.org/abs/2504.15438).
10. Elowsson, A., D'Amato, F., & Silva, M. (2025). [EIP-8075: Adaptive state cost to cap growth & scale L1](https://eips.ethereum.org/EIPS/eip-8075). *Ethereum Improvement Proposals*, 2 October. Draft.
11. Llanos, D. R. (2026). *Open Bitcoin Metrics: Verifiable full-node-derived Bitcoin time series for economic research*. [arXiv:2607.03124](https://arxiv.org/abs/2607.03124). We used the data of version 0.1.0 ([Zenodo](https://doi.org/10.5281/zenodo.21156871)), with its daily updates to 20 December 2026.
12. Ben Eliezer, A., & Nisan, N. (2026). *Online block packing and multidimensional EIP-1559*. [arXiv:2507.12357](https://arxiv.org/abs/2507.12357), version 2.
13. Thomson, M., & Pauly, T. (2021). [Long-term viability of protocol extension mechanisms](https://doi.org/10.17487/RFC9170). RFC 9170, Internet Architecture Board.
14. Encyclopedia of Shinto. [Shikinensengū](https://d-museum.kokugakuin.ac.jp/eos/detail/?id=9063). Kokugakuin University. Read in December 2026.
15. Lindrea, B. (2025). [Hacker breaks into AI crypto bot aixbt's dashboard to snatch 55 ETH](https://cointelegraph.com/news/hacker-breaches-ai-crypto-bot-aixbt-steals-55-eth). *Cointelegraph*, 19 March.
16. Chen, Z., Hsieh, E., & Fu, V. (2026). *Agent Money Benchmark: Can AI agents be trusted to spend money?* [arXiv:2611.28610](https://arxiv.org/abs/2611.28610).
17. Marino, B., & Juels, A. (2025, revised August 2026). *Giving AI agents access to cryptocurrency and smart contracts creates new vectors of AI harm*. [arXiv:2507.08249](https://arxiv.org/abs/2507.08249v3), version 3.
18. Fox, E., Pai, M., & Resnick, M. (2023). [Censorship resistance in on-chain auctions](https://doi.org/10.4230/LIPIcs.AFT.2023.19). *5th Conference on Advances in Financial Technologies (AFT 2023)*, LIPIcs 282, 19:1–19:20. Read as [arXiv:2301.13321](https://arxiv.org/abs/2301.13321).
19. Deutsche Bundesbank (2026). [Information from the Bundesbank on D-mark currency still in circulation](https://www.bundesbank.de/resource/blob/618390/ac6769f448d079e05eb786555c4a5dc9/472B63F073F071307366337C94F8C870/ausstehendes-dm-bargeld-data.pdf). Data to 30 November.
20. Deutsche Bundesbank (2002). [Circulation of the Deutsche Mark: From currency reform to European monetary union](https://bundesbank.de/resource/blob/706190/ddf80f46a063f36065177cb012577e6e/472B63F073F071307366337C94F8C870/2002-03-circulation-mark-data.pdf). *Monthly Report*, March.
21. Nakamoto, S. (2010). [Re: Dying bitcoins](https://bitcointalk.org/index.php?topic=198.msg1647#msg1647). Bitcoin Forum, 21 June. Gavin Andresen's post is in the same thread, from the same day.
22. Karlin, A. R., Manasse, M. S., McGeoch, L. A., & Owicki, S. (1990). [Competitive randomized algorithms for non-uniform problems](https://courses.csail.mit.edu/6.896/spring04/class/www/handouts/papers/karlin.pdf). In *Proceedings of the First Annual ACM-SIAM Symposium on Discrete Algorithms*, 301–309.
23. Kelsey, J., Chang, S., & Perlner, R. (2016). [*SHA-3 derived functions: cSHAKE, KMAC, TupleHash and ParallelHash*](https://doi.org/10.6028/NIST.SP.800-185). NIST Special Publication 800-185, December.
24. Chen, X., Papadimitriou, C., & Roughgarden, T. (2019). [An axiomatic approach to block rewards](https://doi.org/10.1145/3318041.3355470). *Proceedings of the 1st ACM Conference on Advances in Financial Technologies*, 124–131. Read as [arXiv:1909.10645](https://arxiv.org/abs/1909.10645).
25. Ilie, D. I., Werner, S. M., Stewart, I. D., & Knottenbelt, W. J. (2021). [Unstable throughput: When the difficulty algorithm breaks](https://doi.org/10.1109/ICBC51069.2021.9461086). *2021 IEEE International Conference on Blockchain and Cryptocurrency*, 1–5. Read as [arXiv:2006.03044](https://arxiv.org/abs/2006.03044).
26. Miller, A. (2012). [Storing UTXOs in a balanced Merkle tree](https://bitcointalk.org/index.php?topic=101734.0). Bitcoin Forum, 19 August (the thread's first post).
27. Friedenbach, M., BtcDrak, Dorier, N., & kinoshitajona (2015). [BIP 68: Relative lock-time using consensus-enforced sequence numbers](https://github.com/bitcoin/bips/blob/master/bip-0068.mediawiki).
28. Decker, C., Russell, R., & Osuntokun, O. (2018). [*eltoo: A simple layer2 protocol for Bitcoin*](https://blockstream.com/eltoo.pdf). Blockstream, May.
29. Rivest, R. L., & Shamir, A. (1996). [PayWord and MicroMint: Two simple micropayment schemes](https://doi.org/10.1007/3-540-62494-5_6). *Security Protocols Workshop 1996*, 69–87. Read in the [author's copy](https://people.csail.mit.edu/rivest/pubs/RS96a.pdf).
30. Tokino, M. (2026). [*On the convergence of regenerative thermodynamic security and economic incentives*](https://doi.org/10.5281/zenodo.23909038). White paper of Rincoin, version 2.0.0, December.
31. Buterin, V. (2018). [Cross-shard contract yanking](https://ethresear.ch/t/cross-shard-contract-yanking/1450). *Ethereum Research* forum, 21 March, and his answer of 18 July.
32. Collins, D., Guerraoui, R., Komatovic, J., Kuznetsov, P., Monti, M., Pavlovic, M., Pignolet, Y.-A., Seredinschi, D.-A., Tonkikh, A., & Xygkis, A. (2020). [Online payments by merely broadcasting messages](https://doi.org/10.1109/DSN48063.2020.00023). *50th Annual IEEE/IFIP International Conference on Dependable Systems and Networks (DSN)*, 26–38. Read as [arXiv:2004.13184](https://arxiv.org/abs/2004.13184), the longer version.
33. Leshno, J. D., & Strack, P. (2020). [Bitcoin: An axiomatic approach and an impossibility theorem](https://doi.org/10.1257/aeri.20190494). *American Economic Review: Insights*, 2(3), 269–286. Read in the [free version of 2019](https://cowles.yale.edu/sites/default/files/2022-08/d2204-r.pdf).
34. Dandekar, P., Goel, A., Govindan, R., & Post, I. (2010, revised 2012). *Liquidity in credit networks: A little trust goes a long way*. [arXiv:1007.0515](https://arxiv.org/abs/1007.0515).
35. Bitcoin Wiki. [Value overflow incident](https://en.bitcoin.it/wiki/Value_overflow_incident). Read in December 2026.
