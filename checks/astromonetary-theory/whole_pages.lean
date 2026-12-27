import Mathlib

/-!
# A page counts only as a whole

This goes with *Astromonetary Theory: Money Constrained by Physical Law*, Appendix A, the third of
the *three other ways* to decide which gifts between ledgers count.

Every page of a ledger (here called a block, on a chain) says how much its star has given to each
other star by then, all told, and how much it has received from each, with the page that shows it.
One star, Sol, makes the money, and all the others have only what they were given. A page passes once
the income of its star, as far as it stands on pages that have passed themselves, covers everything
that the star has ever given away. So it needs only the totals.

* `no_coin_from_nothing`
                  however many of the others cheat, the honest stars together never hold more than Sol
                  may have made
* `nothing_is_stuck`
                  whatever has passed at one honest star can pass at every other one at once, and so
                  can the newest page of every honest star

What is taken for granted: every ledger has one history, totals only grow, and each line in which a
star says what it has received is true by the page that it names. Nothing is assumed about how long
news takes, how often it gets lost, or how many of the others cheat.

The paper prefers another rule all the same, because with this one a single gift that is not covered
holds up everything on its page and after it.

To run it: put it into a project with Mathlib (for Lean 4.34.0), and type
`lake env lean whole_pages.lean`. It ends with a list of the axioms used.
Written by an AI (Claude, December 2026). A computer has checked it, and no person yet.
-/

set_option linter.unusedSectionVars false
set_option linter.unreachableTactic false
set_option linter.unusedTactic false

open Finset

namespace Stars

/-- A line of an account: "I've had `amt` from this chain, as its block number `ref` shows." -/
structure Line where
  amt : ℕ
  ref : ℕ

/-- A block: all that its chain has sent to each other chain by then, and the chain's account. -/
structure Block (V : Type*) where
  sent : V → ℕ
  acc : V → Line

/-- The world at one moment. Blocks are numbered from 1. Number 0 stands for "nothing yet". -/
structure World (V : Type*) where
  /-- how many blocks a chain has written -/
  len : V → ℕ
  /-- its blocks -/
  blk : V → ℕ → Block V
  /-- `top h c`: the newest block of chain `c` that has passed at star `h` -/
  top : V → V → ℕ
  /-- `got h c`: all that star `h` has ever taken in from chain `c` -/
  got : V → V → ℕ

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- What chain `c` had sent to `y` by its block `k`. -/
def World.sentTo (w : World V) (c : V) (k : ℕ) (y : V) : ℕ :=
  if k = 0 then 0 else (w.blk c k).sent y

/-- All that chain `c` had sent by its block `k`. -/
def World.sentAll (w : World V) (c : V) (k : ℕ) : ℕ := ∑ y, w.sentTo c k y

/-- What a chain may have made by its block `k`. Only Sol makes coins, along its curve. -/
def made (sol : V) (curve : ℕ → ℕ) (c : V) (k : ℕ) : ℕ := if c = sol then curve k else 0

/-- What a line adds, for somebody at whom the blocks up to `T` have passed:
its amount if the block that it names has passed, and otherwise nothing. -/
def Line.counted (l : Line) (t : ℕ) : ℕ := if 0 < l.ref ∧ l.ref ≤ t then l.amt else 0

/-- The income of chain `c` by its block `k`, as somebody sees it who goes by `T`. -/
def World.income (w : World V) (sol : V) (curve : ℕ → ℕ) (T : V → ℕ) (c : V) (k : ℕ) : ℕ :=
  made sol curve c k + ∑ x, ((w.blk c k).acc x).counted (T x)

/-- **The test.** The sender's income covers all that it has ever sent. -/
def World.covered (w : World V) (sol : V) (curve : ℕ → ℕ) (T : V → ℕ) (c : V) (k : ℕ) : Prop :=
  w.sentAll c k ≤ w.income sol curve T c k

/-- What star `h` goes by: the blocks that have passed, and its own newest one. -/
def World.seen (w : World V) (h : V) : V → ℕ := fun c => if c = h then w.len h else w.top h c

/-- What a star holds: what it made and took in, less what it gave away. -/
def World.holds (w : World V) (sol : V) (curve : ℕ → ℕ) (h : V) : ℤ :=
  (made sol curve h (w.len h) : ℤ) + ∑ c, (w.got h c : ℤ) - (w.sentAll h (w.len h) : ℤ)

/-- The world after chain `c` has added block `b`. -/
def World.write (w : World V) (c : V) (b : Block V) : World V :=
  { w with
    len := Function.update w.len c (w.len c + 1)
    blk := Function.update w.blk c (Function.update (w.blk c) (w.len c + 1) b) }

/-- Everything that can happen. -/
inductive Step (H : Finset V) (sol : V) (curve : ℕ → ℕ) : World V → World V → Prop
  /-- An honest star writes a block. It never gives away more than it has,
  and its account says what it took in, and from which block. -/
  | honest (w : World V) (h : V) (b : Block V) (hh : h ∈ H)
      (grows : ∀ y, w.sentTo h (w.len h) y ≤ b.sent y)
      (has : ∑ y, b.sent y ≤ made sol curve h (w.len h + 1) + ∑ c, w.got h c)
      (account : ∀ x, b.acc x = ⟨w.got h x, w.top h x⟩) :
      Step H sol curve w (w.write h b)
  /-- Anybody else writes any block at all, as long as each line of its account is true. -/
  | cheat (w : World V) (c : V) (b : Block V) (hc : c ∉ H)
      (grows : ∀ y, w.sentTo c (w.len c) y ≤ b.sent y)
      (lines : ∀ x, (b.acc x).ref ≤ w.len x ∧ (b.acc x).amt ≤ w.sentTo x (b.acc x).ref c) :
      Step H sol curve w (w.write c b)
  /-- An honest star lets new blocks pass, several at once if they rest on each other. -/
  | pass (w : World V) (h : V) (T : V → ℕ) (hh : h ∈ H) (own : T h = w.len h)
      (known : ∀ c, T c ≤ w.len c) (forward : ∀ c, c ≠ h → w.top h c ≤ T c)
      (test : ∀ c, c ≠ h → w.top h c < T c → w.covered sol curve T c (T c)) :
      Step H sol curve w { w with top := Function.update w.top h T }
  /-- An honest star takes in gifts from a block that has passed. -/
  | take (w : World V) (h c : V) (v : ℕ) (hh : h ∈ H) (hc : c ≠ h) (more : w.got h c ≤ v)
      (passed : v ≤ w.sentTo c (w.top h c) h) :
      Step H sol curve w
        { w with got := Function.update w.got h (Function.update (w.got h) c v) }

/-- At the start nobody has written, let pass or taken in anything. -/
def Start (w : World V) : Prop :=
  (∀ c, w.len c = 0) ∧ (∀ h c, w.top h c = 0) ∧ (∀ h c, w.got h c = 0)

/-- Every world that can come about. -/
inductive Reach (H : Finset V) (sol : V) (curve : ℕ → ℕ) : World V → Prop
  | start (w : World V) (s : Start w) : Reach H sol curve w
  | step {w w' : World V} (r : Reach H sol curve w) (s : Step H sol curve w w') :
      Reach H sol curve w'

/-! ## What stays true at every step -/

structure Inv (H : Finset V) (sol : V) (curve : ℕ → ℕ) (w : World V) : Prop where
  grows : ∀ c j k y, j ≤ k → k ≤ w.len c → w.sentTo c j y ≤ w.sentTo c k y
  lines : ∀ c k x, 0 < k → k ≤ w.len c →
    ((w.blk c k).acc x).ref ≤ w.len x ∧
    ((w.blk c k).acc x).amt ≤ w.sentTo x ((w.blk c k).acc x).ref c
  known : ∀ h ∈ H, ∀ c, w.top h c ≤ w.len c
  taken : ∀ h ∈ H, ∀ c, c ≠ h → w.got h c ≤ w.sentTo c (w.top h c) h
  self : ∀ h ∈ H, w.got h h = 0
  passed : ∀ h ∈ H, ∀ c, c ≠ h → 0 < w.top h c → w.covered sol curve (w.seen h) c (w.top h c)
  own : ∀ h ∈ H, 0 < w.len h → w.covered sol curve (w.seen h) h (w.len h)

lemma Line.counted_mono (l : Line) {s t : ℕ} (h : s ≤ t) : l.counted s ≤ l.counted t := by
  unfold Line.counted
  split_ifs with h1 h2 <;> first | omega | exact absurd ⟨h1.1, h1.2.trans h⟩ h2 | exact le_refl _

lemma World.covered_mono {w : World V} {sol : V} {curve : ℕ → ℕ} {S T : V → ℕ} {c : V} {k : ℕ}
    (h : ∀ x, S x ≤ T x) (hc : w.covered sol curve S c k) : w.covered sol curve T c k := by
  unfold World.covered World.income at *
  refine hc.trans (Nat.add_le_add_left (Finset.sum_le_sum fun x _ => ?_) _)
  exact Line.counted_mono _ (h x)

section write
variable (w : World V) (c : V) (b : Block V)

lemma write_len_self : (w.write c b).len c = w.len c + 1 := by simp [World.write]

lemma write_len_ne {x : V} (h : x ≠ c) : (w.write c b).len x = w.len x := by
  simp [World.write, Function.update_of_ne h]

lemma write_len_le (x : V) : w.len x ≤ (w.write c b).len x := by
  by_cases h : x = c
  · subst h; rw [write_len_self]; omega
  · rw [write_len_ne w c b h]

lemma write_blk_new : (w.write c b).blk c (w.len c + 1) = b := by simp [World.write]

lemma write_blk_old {x : V} {k : ℕ} (h : k ≤ w.len x) : (w.write c b).blk x k = w.blk x k := by
  by_cases hx : x = c
  · subst hx
    have : k ≠ w.len x + 1 := by omega
    simp [World.write, Function.update_of_ne this]
  · simp [World.write, Function.update_of_ne hx]

lemma write_sentTo_new (y : V) : (w.write c b).sentTo c (w.len c + 1) y = b.sent y := by
  simp [World.sentTo, write_blk_new]

lemma write_sentTo_old {x : V} {k : ℕ} (h : k ≤ w.len x) (y : V) :
    (w.write c b).sentTo x k y = w.sentTo x k y := by
  simp [World.sentTo, write_blk_old w c b h]

lemma write_covered_old {sol : V} {curve : ℕ → ℕ} {T : V → ℕ} {x : V} {k : ℕ}
    (h : k ≤ w.len x) (hc : w.covered sol curve T x k) :
    (w.write c b).covered sol curve T x k := by
  unfold World.covered World.income World.sentAll at *
  simpa [write_sentTo_old w c b h, write_blk_old w c b h] using hc

end write

/-- Writing a block keeps everything true that isn't about the new block itself. -/
lemma Inv.write {H : Finset V} {sol : V} {curve : ℕ → ℕ} {w : World V}
    (i : Inv H sol curve w) (c : V) (b : Block V)
    (grows : ∀ y, w.sentTo c (w.len c) y ≤ b.sent y)
    (lines : ∀ x, (b.acc x).ref ≤ w.len x ∧ (b.acc x).amt ≤ w.sentTo x (b.acc x).ref c)
    (own : c ∈ H → (w.write c b).covered sol curve ((w.write c b).seen c) c (w.len c + 1)) :
    Inv H sol curve (w.write c b) := by
  have seen_le : ∀ h x, w.seen h x ≤ (w.write c b).seen h x := by
    intro h x
    unfold World.seen
    split_ifs
    · exact write_len_le w c b h
    · exact le_refl _
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- totals grow
    intro x j k y hjk hk
    by_cases hx : x = c
    · subst hx
      rw [write_len_self] at hk
      rcases Nat.lt_or_ge (w.len x) k with h1 | h1
      · have hk' : k = w.len x + 1 := by omega
        subst hk'
        rw [write_sentTo_new]
        rcases Nat.lt_or_ge (w.len x) j with h2 | h2
        · have : j = w.len x + 1 := by omega
          subst this; rw [write_sentTo_new]
        · rw [write_sentTo_old w x b h2]
          exact (i.grows x j (w.len x) y h2 le_rfl).trans (grows y)
      · rw [write_sentTo_old w x b h1, write_sentTo_old w x b (hjk.trans h1)]
        exact i.grows x j k y hjk h1
    · rw [write_len_ne w c b hx] at hk
      rw [write_sentTo_old w c b hk, write_sentTo_old w c b (hjk.trans hk)]
      exact i.grows x j k y hjk hk
  · -- lines are true
    intro x k y hk0 hk
    have old : ∀ (l : Line) (z : V), l.ref ≤ w.len y → l.amt ≤ w.sentTo y l.ref z →
        l.ref ≤ (w.write c b).len y ∧ l.amt ≤ (w.write c b).sentTo y l.ref z := by
      intro l z h1 h2
      exact ⟨h1.trans (write_len_le w c b y), by rwa [write_sentTo_old w c b h1]⟩
    by_cases hx : k ≤ w.len x
    · rw [write_blk_old w c b hx]
      exact old _ x (i.lines x k y hk0 hx).1 (i.lines x k y hk0 hx).2
    · have hxc : x = c := by
        by_contra hne
        rw [write_len_ne w c b hne] at hk
        exact hx hk
      subst hxc
      rw [write_len_self] at hk
      have hk' : k = w.len x + 1 := by omega
      subst hk'
      rw [write_blk_new]
      exact old _ x (lines y).1 (lines y).2
  · intro h hh x
    exact (i.known h hh x).trans (write_len_le w c b x)
  · intro h hh x hx
    have := i.taken h hh x hx
    show w.got h x ≤ (w.write c b).sentTo x (w.top h x) h
    rwa [write_sentTo_old w c b (i.known h hh x)]
  · exact i.self
  · intro h hh x hx h0
    exact World.covered_mono (seen_le h)
      (write_covered_old w c b (i.known h hh x) (i.passed h hh x hx h0))
  · intro h hh h0
    by_cases hc : h = c
    · subst hc
      rw [write_len_self]
      exact own hh
    · rw [write_len_ne w c b hc] at h0 ⊢
      exact World.covered_mono (seen_le h) (write_covered_old w c b le_rfl (i.own h hh h0))

lemma Inv.of_start {H : Finset V} {sol : V} {curve : ℕ → ℕ} {w : World V} (s : Start w) :
    Inv H sol curve w := by
  obtain ⟨hl, ht, hg⟩ := s
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro c j k y hjk hk
    have hk0 : k = 0 := by have := hl c; omega
    have hj0 : j = 0 := by omega
    subst hk0; subst hj0; exact le_rfl
  · intro c k x h0 hk; have := hl c; omega
  · intro h _ c; rw [ht]; exact Nat.zero_le _
  · intro h _ c _; rw [hg]; exact Nat.zero_le _
  · intro h _; exact hg h h
  · intro h _ c _ h0; rw [ht] at h0; exact absurd h0 (lt_irrefl _)
  · intro h _ h0; rw [hl] at h0; exact absurd h0 (lt_irrefl _)

lemma Inv.step {H : Finset V} {sol : V} {curve : ℕ → ℕ} {w w' : World V}
    (i : Inv H sol curve w) (s : Step H sol curve w w') : Inv H sol curve w' := by
  cases s with
  | honest h b hh grows has account =>
    refine i.write h b grows ?_ ?_
    · intro x
      rw [account x]
      refine ⟨i.known h hh x, ?_⟩
      by_cases hx : x = h
      · subst hx; simp [i.self x hh]
      · exact i.taken h hh x hx
    · intro _
      unfold World.covered World.sentAll World.income
      simp only [write_sentTo_new, write_blk_new]
      refine has.trans (Nat.add_le_add_left (Finset.sum_le_sum fun x _ => ?_) _)
      rw [account x]
      unfold Line.counted World.seen
      by_cases hx : x = h
      · subst hx; rw [i.self x hh]; exact Nat.zero_le _
      · have ht := i.taken h hh x hx
        simp only [ite_eq_right hx]
        show w.got h x ≤ if 0 < w.top h x ∧ w.top h x ≤ w.top h x then w.got h x else 0
        by_cases h0 : w.top h x = 0
        · rw [h0] at ht
          simp [World.sentTo] at ht
          simp [ht]
        · simp [Nat.pos_of_ne_zero h0]
  | cheat c b hc grows lines =>
    exact i.write c b grows lines (fun h => absurd h hc)
  | pass h T hh own known forward test =>
    have top_ne : ∀ g, g ≠ h → (Function.update w.top h T) g = w.top g :=
      fun g hg => Function.update_of_ne hg _ _
    have top_eq : (Function.update w.top h T) h = T := Function.update_self _ _ _
    -- what star `h` goes by afterwards is exactly `T`
    have seen_h : ({ w with top := Function.update w.top h T } : World V).seen h = T := by
      funext x
      unfold World.seen
      by_cases hx : x = h
      · subst hx; simp [own]
      · simp [hx]
    have seen_ne : ∀ g, g ≠ h →
        ({ w with top := Function.update w.top h T } : World V).seen g = w.seen g := by
      intro g hg
      funext x
      unfold World.seen
      simp [top_ne g hg]
    have seen_le : ∀ x, w.seen h x ≤ T x := by
      intro x
      unfold World.seen
      by_cases hx : x = h
      · subst hx; simp [own]
      · simpa [hx] using forward x hx
    refine ⟨i.grows, i.lines, ?_, ?_, i.self, ?_, ?_⟩
    · intro g hg c
      by_cases h1 : g = h
      · subst h1; show (Function.update w.top g T) g c ≤ w.len c; rw [top_eq]; exact known c
      · show (Function.update w.top h T) g c ≤ w.len c; rw [top_ne g h1]; exact i.known g hg c
    · intro g hg c hc
      by_cases h1 : g = h
      · subst h1
        show w.got g c ≤ w.sentTo c ((Function.update w.top g T) g c) g
        rw [top_eq]
        exact (i.taken g hg c hc).trans (i.grows c _ _ g (forward c hc) (known c))
      · show w.got g c ≤ w.sentTo c ((Function.update w.top h T) g c) g
        rw [top_ne g h1]; exact i.taken g hg c hc
    · intro g hg c hc h0
      by_cases h1 : g = h
      · subst h1
        rw [seen_h]
        change 0 < (Function.update w.top g T) g c at h0
        show w.covered sol curve T c ((Function.update w.top g T) g c)
        rw [top_eq] at h0 ⊢
        rcases Nat.lt_or_ge (w.top g c) (T c) with h2 | h2
        · exact test c hc h2
        · have h3 : T c = w.top g c := le_antisymm h2 (forward c hc)
          rw [h3] at h0 ⊢
          exact World.covered_mono seen_le (i.passed g hg c hc h0)
      · rw [seen_ne g h1]
        change 0 < (Function.update w.top h T) g c at h0
        show w.covered sol curve (w.seen g) c ((Function.update w.top h T) g c)
        rw [top_ne g h1] at h0 ⊢
        exact i.passed g hg c hc h0
    · intro g hg h0
      by_cases h1 : g = h
      · subst h1
        rw [seen_h]
        exact World.covered_mono seen_le (i.own g hg h0)
      · rw [seen_ne g h1]
        exact i.own g hg h0
  | take h c v hh hc more passed =>
    refine ⟨i.grows, i.lines, i.known, ?_, ?_, i.passed, i.own⟩
    · intro g hg x hx
      show (Function.update w.got h (Function.update (w.got h) c v)) g x ≤ w.sentTo x (w.top g x) g
      by_cases h1 : g = h
      · subst h1
        rw [Function.update_self]
        by_cases h2 : x = c
        · subst h2; rw [Function.update_self]; exact passed
        · rw [Function.update_of_ne h2]; exact i.taken g hg x hx
      · rw [Function.update_of_ne h1]; exact i.taken g hg x hx
    · intro g hg
      show (Function.update w.got h (Function.update (w.got h) c v)) g g = 0
      by_cases h1 : g = h
      · subst h1
        rw [Function.update_self, Function.update_of_ne (Ne.symm hc)]; exact i.self g hg
      · rw [Function.update_of_ne h1]; exact i.self g hg

lemma Reach.inv {H : Finset V} {sol : V} {curve : ℕ → ℕ} {w : World V}
    (r : Reach H sol curve w) : Inv H sol curve w := by
  induction r with
  | start w s => exact Inv.of_start s
  | step _ s ih => exact ih.step s

/-! ## Putting together what the honest stars know -/

/-- For an honest chain its own newest block, and for any other the newest one
that has passed at some honest star. -/
def World.all (w : World V) (H : Finset V) : V → ℕ :=
  fun c => if c ∈ H then w.len c else H.sup fun h => w.top h c

section all
variable {H : Finset V} {sol : V} {curve : ℕ → ℕ} {w : World V}

lemma Inv.top_le_all (i : Inv H sol curve w) {h : V} (hh : h ∈ H) (c : V) :
    w.top h c ≤ w.all H c := by
  unfold World.all
  split_ifs with hc
  · exact i.known h hh c
  · exact Finset.le_sup (f := fun h => w.top h c) hh

lemma Inv.seen_le_all (i : Inv H sol curve w) {h : V} (hh : h ∈ H) (c : V) :
    w.seen h c ≤ w.all H c := by
  unfold World.seen
  split_ifs with hc
  · subst hc; simp [World.all, hh]
  · exact i.top_le_all hh c

lemma Inv.all_le_len (i : Inv H sol curve w) (c : V) : w.all H c ≤ w.len c := by
  unfold World.all
  split_ifs with hc
  · exact le_rfl
  · exact Finset.sup_le fun h hh => i.known h hh c

/-- Taken together, all that has passed anywhere passes the test by itself. -/
lemma Inv.all_covered (i : Inv H sol curve w) (c : V) (h0 : 0 < w.all H c) :
    w.covered sol curve (w.all H) c (w.all H c) := by
  by_cases hc : c ∈ H
  · have e : w.all H c = w.len c := by simp [World.all, hc]
    rw [e] at h0
    have := i.own c hc h0
    rw [e]
    exact World.covered_mono (fun x => i.seen_le_all hc x) this
  · have e : w.all H c = H.sup fun h => w.top h c := by simp [World.all, hc]
    have hne : H.Nonempty := by
      rcases H.eq_empty_or_nonempty with h | h
      · rw [e, h] at h0; simp at h0
      · exact h
    obtain ⟨h, hh, hs⟩ := Finset.exists_mem_eq_sup H hne fun h => w.top h c
    have e' : w.all H c = w.top h c := by rw [e, hs]
    have hch : c ≠ h := fun hx => hc (hx ▸ hh)
    rw [e'] at h0
    have := i.passed h hh c hch h0
    rw [e']
    exact World.covered_mono (fun x => i.seen_le_all hh x) this

/-- What a chain has sent is no more than it made and was sent. -/
lemma Inv.flow (i : Inv H sol curve w) (c : V) :
    w.sentAll c (w.all H c) ≤
      made sol curve c (w.all H c) + ∑ x, w.sentTo x (w.all H x) c := by
  rcases Nat.eq_zero_or_pos (w.all H c) with h0 | h0
  · rw [h0]; simp [World.sentAll, World.sentTo]
  · refine (i.all_covered c h0).trans (Nat.add_le_add_left (Finset.sum_le_sum fun x _ => ?_) _)
    have hl := i.lines c (w.all H c) x h0 (i.all_le_len c)
    unfold Line.counted
    split_ifs with h1
    · exact hl.2.trans (i.grows x _ _ c h1.2 (i.all_le_len x))
    · exact Nat.zero_le _

end all

/-! ## The two claims -/

/-- **Claim 1.** However the others cheat, the honest stars together never hold more coins
than Sol may have made by its newest block. -/
theorem no_coin_from_nothing {H : Finset V} {sol : V} {curve : ℕ → ℕ} (mono : Monotone curve)
    {w : World V} (r : Reach H sol curve w) :
    ∑ h ∈ H, w.holds sol curve h ≤ (curve (w.len sol) : ℤ) := by
  have i := r.inv
  -- `s x y`: what `x` has sent to `y`, as far as any honest star goes by it
  set s : V → V → ℤ := fun x y => (w.sentTo x (w.all H x) y : ℤ) with hs
  -- the balance of a chain: made, plus received, less sent
  set bal : V → ℤ := fun c =>
    (made sol curve c (w.all H c) : ℤ) + ∑ x, s x c - ∑ y, s c y with hbal
  have others : ∀ c, 0 ≤ bal c := by
    intro c
    have := i.flow c
    have h2 : (w.sentAll c (w.all H c) : ℤ) ≤
        (made sol curve c (w.all H c) : ℤ) + ∑ x, (w.sentTo x (w.all H x) c : ℤ) := by
      exact_mod_cast this
    simp only [World.sentAll, Nat.cast_sum] at h2
    simp only [hbal, hs]
    linarith
  have honest : ∀ h ∈ H, w.holds sol curve h ≤ bal h := by
    intro h hh
    have e : w.all H h = w.len h := by simp [World.all, hh]
    have hgot : ∑ c, (w.got h c : ℤ) ≤ ∑ x, s x h := by
      refine Finset.sum_le_sum fun c _ => ?_
      simp only [hs]
      by_cases hc : c = h
      · subst hc; rw [i.self c hh]; positivity
      · exact_mod_cast (i.taken h hh c hc).trans
          (i.grows c _ _ h (i.top_le_all hh c) (i.all_le_len c))
    simp only [World.holds, hbal, hs, World.sentAll, Nat.cast_sum, e] at *
    linarith
  -- what the chains sent each other cancels out
  have total : ∑ c, bal c = (curve (w.all H sol) : ℤ) := by
    simp only [hbal, Finset.sum_sub_distrib, Finset.sum_add_distrib]
    rw [Finset.sum_comm (f := fun c x => s x c)]
    simp [made]
  calc ∑ h ∈ H, w.holds sol curve h
      ≤ ∑ h ∈ H, bal h := Finset.sum_le_sum honest
    _ ≤ ∑ c, bal c :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ H) fun c _ _ => others c
    _ = (curve (w.all H sol) : ℤ) := total
    _ ≤ (curve (w.len sol) : ℤ) := by exact_mod_cast mono (i.all_le_len sol)

/-- **Claim 2.** Nothing is ever stuck. At any time, any honest star may let everything pass
that has passed at any other, and every honest star's own newest block with it. -/
theorem nothing_is_stuck {H : Finset V} {sol : V} {curve : ℕ → ℕ}
    {w : World V} (r : Reach H sol curve w) {h : V} (hh : h ∈ H) :
    ∃ w', Step H sol curve w w' ∧ w'.len = w.len ∧ w'.blk = w.blk ∧ w'.got = w.got ∧
      (∀ g ∈ H, ∀ c, w.top g c ≤ w'.top h c) ∧ (∀ g ∈ H, w'.top h g = w.len g) := by
  have i := r.inv
  have own : w.all H h = w.len h := by simp [World.all, hh]
  refine ⟨_, Step.pass w h (w.all H) hh own i.all_le_len
    (fun c _ => i.top_le_all hh c) (fun c _ hlt => ?_), rfl, rfl, rfl, ?_, ?_⟩
  · exact i.all_covered c (lt_of_le_of_lt (Nat.zero_le _) hlt)
  · intro g hg c
    show w.top g c ≤ (Function.update w.top h (w.all H)) h c
    rw [Function.update_self]
    exact i.top_le_all hg c
  · intro g hg
    show (Function.update w.top h (w.all H)) h g = w.len g
    rw [Function.update_self]
    simp [World.all, hg]

end Stars

#print axioms Stars.no_coin_from_nothing
#print axioms Stars.nothing_is_stuck
