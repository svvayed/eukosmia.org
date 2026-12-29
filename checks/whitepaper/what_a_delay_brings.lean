/-!
# What can somebody gain by holding up a payment?

(Eukosmia Specification, draft 0.1: Part 6.)

**The answer,** for one ledger and in coins. However somebody (or any group, called `G`) times his own payments, and however long he manages to hold up those of others, he never ends up with more than what would have been his for sure if he had done nothing at all, plus

1. what lay, when it began, behind a lock that he can open alone one day, and somebody else as well (a deal with a deadline, for example),
2. what others have put under a lock of his in the meantime,
3. what he has earned as a miner,
4. and what he'd have let decay if he had done nothing.

That's `what_a_delay_brings`. The last lines show that the first of the four is needed, and that the limit can be reached.

**What it takes for granted** are two of our rules, for any amounts and any times: a coin moves only if its lock opens (3.1), and nothing pays out more than it has taken in (2.1). A lock may be anything that says who can open it together, and at which block. The only thing asked of it is that more hands never close it.

**What it doesn't cover:** whatever somebody wins outside the ledger, by a bet on the price for example, and what it costs him to hold a payment up.

To run it: `lean what_a_delay_brings.lean` (Lean 4, no library). It ends with a list of the axioms used.
Written by Claude, a model made by Anthropic (December 2026). A computer has checked it, and no person yet.
-/

open Classical

namespace Delay

variable {Person : Type}

/-- A lock: which people can open it together, and at which block. -/
structure Lock (Person : Type) where
  opens : (Person → Prop) → Nat → Prop
  more_hands : ∀ {S T : Person → Prop} {t : Nat}, (∀ p, S p → T p) → opens S t → opens T t

structure Coin (Person : Type) where
  amount : Nat
  lock : Lock Person

/-- The group can open it by itself, at some block from `start` on. -/
def Can (G : Person → Prop) (start : Nat) (c : Coin Person) : Prop := ∃ t, start ≤ t ∧ c.lock.opens G t

/-- Everybody who isn't in the group. -/
def Others (G : Person → Prop) : Person → Prop := fun p => ¬ G p

def sumOf (f : Coin Person → Nat) : List (Coin Person) → Nat
  | [] => 0
  | c :: l => f c + sumOf f l

/-- All the coins together. -/
def total (l : List (Coin Person)) : Nat := sumOf Coin.amount l

/-- The most that the group could ever have: whatever it can open by itself one day. -/
noncomputable def most (G : Person → Prop) (start : Nat) (l : List (Coin Person)) : Nat :=
  sumOf (fun c => if Can G start c then c.amount else 0) l

/-- What is the group's for sure: it can open it, and nobody else ever can without it. -/
noncomputable def sure (G : Person → Prop) (start : Nat) (l : List (Coin Person)) : Nat :=
  sumOf (fun c => if Can G start c ∧ ¬ Can (Others G) start c then c.amount else 0) l

/-- What lies behind a lock that both can open, each side by itself, sooner or later. -/
noncomputable def between (G : Person → Prop) (start : Nat) (l : List (Coin Person)) : Nat :=
  sumOf (fun c => if Can G start c ∧ Can (Others G) start c then c.amount else 0) l

theorem sumOf_append (f : Coin Person → Nat) (l k : List (Coin Person)) : sumOf f (l ++ k) = sumOf f l + sumOf f k := by
  induction l with
  | nil => simp [sumOf]
  | cons c l ih => simp only [List.cons_append, sumOf, ih]; omega

theorem sumOf_perm (f : Coin Person → Nat) {l k : List (Coin Person)} (h : l.Perm k) : sumOf f l = sumOf f k := by
  induction h with
  | nil => rfl
  | cons c _ ih => simp only [sumOf, ih]
  | swap c d l => simp only [sumOf]; omega
  | trans _ _ h1 h2 => exact h1.trans h2

theorem most_le_total (G : Person → Prop) (start : Nat) (l : List (Coin Person)) : most G start l ≤ total l := by
  induction l with
  | nil => simp [most, total, sumOf]
  | cons c l ih =>
    simp only [most, total, sumOf] at ih ⊢
    split <;> omega

theorem most_of_all (G : Person → Prop) (start : Nat) (l : List (Coin Person)) (h : ∀ c ∈ l, Can G start c) : most G start l = total l := by
  induction l with
  | nil => rfl
  | cons c l ih =>
    have h1 := h c (by simp)
    have h2 := ih (fun d hd => h d (by simp [hd]))
    simp only [most, total, sumOf] at h2 ⊢
    simp only [h1, h2, ite_true]

theorem most_splits (G : Person → Prop) (start : Nat) (l : List (Coin Person)) : most G start l = sure G start l + between G start l := by
  induction l with
  | nil => rfl
  | cons c l ih =>
    simp only [most, sure, between, sumOf] at ih ⊢
    by_cases h1 : Can G start c <;> by_cases h2 : Can (Others G) start c <;> simp [h1, h2] <;> omega

/-- What can happen from the block `start` on, in any order, at any time, any number of times. `given` adds up what others have put under locks that the group can open, and `mined` what it has earned as a miner. -/
inductive Run (G : Person → Prop) (start : Nat) : List (Coin Person) → List (Coin Person) → Nat → Nat → Prop
  | done (l) : Run G start l l 0 0
  /-- A payment that only the group has signed. -/
  | own {l spent rest made l' given mined} {S : Person → Prop} {t : Nat} :
      l.Perm (spent ++ rest) → start ≤ t → (∀ c ∈ spent, c.lock.opens S t) → (∀ p, S p → G p) → total made ≤ total spent →
      Run G start (made ++ rest) l' given mined → Run G start l l' given mined
  /-- A payment that somebody else has signed, alone or together with the group. -/
  | others {l spent rest made l' given mined} {S : Person → Prop} {t : Nat} :
      l.Perm (spent ++ rest) → start ≤ t → (∀ c ∈ spent, c.lock.opens S t) → (∃ p, S p ∧ ¬ G p) → total made ≤ total spent →
      Run G start (made ++ rest) l' given mined → Run G start l l' (given + most G start made) mined
  /-- A day's pay for the miners: new coins, and what has decayed. -/
  | pay {l made l' given mined} :
      Run G start (made ++ l) l' given mined → Run G start l l' given (mined + most G start made)
  /-- A coin decays, a little or altogether. -/
  | decay {l c rest a l' given mined} :
      l.Perm (c :: rest) → a ≤ c.amount → Run G start ({ c with amount := a } :: rest) l' given mined → Run G start l l' given mined

/-- The same, if the group does nothing at all. `lost` adds up what decays of the coins that are its own for sure. -/
inductive Quiet (G : Person → Prop) (start : Nat) : List (Coin Person) → List (Coin Person) → Nat → Prop
  | done (l) : Quiet G start l l 0
  | others {l spent rest made l' lost} {S : Person → Prop} {t : Nat} :
      l.Perm (spent ++ rest) → start ≤ t → (∀ c ∈ spent, c.lock.opens S t) → (∀ p, S p → ¬ G p) → total made ≤ total spent →
      Quiet G start (made ++ rest) l' lost → Quiet G start l l' lost
  | pay {l made l' lost} : Quiet G start (made ++ l) l' lost → Quiet G start l l' lost
  | decay {l c rest a l' lost} :
      l.Perm (c :: rest) → a ≤ c.amount → Quiet G start ({ c with amount := a } :: rest) l' lost → Quiet G start l l' (lost + (sure G start [c] - sure G start [{ c with amount := a }]))

/-- However it times things: never more than what it could open anyway, what others gave, and what it mined. -/
theorem never_more {G : Person → Prop} {start : Nat} {l l' : List (Coin Person)} {given mined : Nat}
    (h : Run G start l l' given mined) : most G start l' ≤ most G start l + given + mined := by
  induction h with
  | done l => omega
  | @own l spent rest made l' given mined S t perm late opens inside covered _ ih =>
    have h1 : most G start spent = total spent := most_of_all G start spent (fun c hc => ⟨t, late, c.lock.more_hands inside (opens c hc)⟩)
    have h2 := most_le_total G start made
    have h3 : most G start l = most G start spent + most G start rest := by unfold most; rw [sumOf_perm _ perm, sumOf_append]
    have h4 : most G start (made ++ rest) = most G start made + most G start rest := by unfold most; rw [sumOf_append]
    omega
  | @others l spent rest made l' given mined S t perm late opens outside covered _ ih =>
    have h3 : most G start l = most G start spent + most G start rest := by unfold most; rw [sumOf_perm _ perm, sumOf_append]
    have h4 : most G start (made ++ rest) = most G start made + most G start rest := by unfold most; rw [sumOf_append]
    omega
  | @pay l made l' given mined _ ih =>
    have h4 : most G start (made ++ l) = most G start made + most G start l := by unfold most; rw [sumOf_append]
    omega
  | @decay l c rest a l' given mined perm less _ ih =>
    have h3 : most G start l = most G start (c :: rest) := by unfold most; rw [sumOf_perm _ perm]
    have h5 : most G start ({ c with amount := a } :: rest) ≤ most G start (c :: rest) := by
      have same : Can G start { c with amount := a } ↔ Can G start c := Iff.rfl
      by_cases hc : Can G start c <;> simp [most, sumOf, same, hc] <;> omega
    omega

/-- What is its own for sure stays its own, whatever others do. -/
theorem sure_stays {G : Person → Prop} {start : Nat} {l l' : List (Coin Person)} {lost : Nat}
    (h : Quiet G start l l' lost) : sure G start l ≤ sure G start l' + lost := by
  induction h with
  | done l => omega
  | @others l spent rest made l' lost S t perm late opens outside covered _ ih =>
    have h1 : sure G start spent = 0 := by
      have : ∀ k : List (Coin Person), (∀ c ∈ k, Can (Others G) start c) → sure G start k = 0 := by
        intro k hk
        induction k with
        | nil => rfl
        | cons c k ihk =>
          have a1 := hk c (by simp)
          have a2 := ihk (fun d hd => hk d (by simp [hd]))
          simp only [sure, sumOf] at a2 ⊢
          simp [a1, a2]
      exact this spent (fun c hc => ⟨t, late, c.lock.more_hands outside (opens c hc)⟩)
    have h3 : sure G start l = sure G start spent + sure G start rest := by unfold sure; rw [sumOf_perm _ perm, sumOf_append]
    have h4 : sure G start (made ++ rest) = sure G start made + sure G start rest := by unfold sure; rw [sumOf_append]
    omega
  | @pay l made l' lost _ ih =>
    have h4 : sure G start (made ++ l) = sure G start made + sure G start l := by unfold sure; rw [sumOf_append]
    omega
  | @decay l c rest a l' lost perm less _ ih =>
    have h3 : sure G start l = sure G start [c] + sure G start rest := by
      unfold sure; rw [sumOf_perm _ perm]; simp only [sumOf]; omega
    have h4 : sure G start ({ c with amount := a } :: rest) = sure G start [{ c with amount := a }] + sure G start rest := by
      unfold sure; simp only [sumOf]; omega
    omega

/-- **The answer.** Take one and the same ledger at the start. On the one side, the group does what it likes, whenever it likes, and holds up whatever it can. On the other, it does nothing at all. -/
theorem what_a_delay_brings {G : Person → Prop} {start : Nat} {l with_delay without : List (Coin Person)} {given mined lost : Nat}
    (h : Run G start l with_delay given mined) (q : Quiet G start l without lost) :
    most G start with_delay ≤ sure G start without + between G start l + given + mined + lost := by
  have h1 := never_more h
  have h2 := sure_stays q
  have h3 := most_splits G start l
  omega

/-! ## An example: a deal with a deadline

Ann (`true`) can take the coin until block 100, and Bob (`false`) from block 100 on. If Bob holds up Ann's payment until then, he has all of it, and otherwise nothing. So the limit is reached, and it wouldn't hold without the part that lay behind a lock for both. -/

def deadline : Lock Bool where
  opens S t := (S true ∧ t < 100) ∨ (S false ∧ 100 ≤ t)
  more_hands := by
    intro S T t h o
    rcases o with ⟨a, b⟩ | ⟨a, b⟩
    · exact Or.inl ⟨h _ a, b⟩
    · exact Or.inr ⟨h _ a, b⟩

def onlyFor (who : Bool) : Lock Bool where
  opens S _ := S who
  more_hands := fun h o => h _ o

def bob : Bool → Prop := fun p => p = false

theorem the_limit_is_reached : ∃ (with_delay without : List (Coin Bool)),
    Run bob 0 [⟨50, deadline⟩] with_delay 0 0 ∧ Quiet bob 0 [⟨50, deadline⟩] without 0 ∧
    most bob 0 with_delay = 50 ∧ sure bob 0 without = 0 ∧ between bob 0 [⟨50, deadline⟩] = 50 := by
  have both : Can bob 0 (⟨50, deadline⟩ : Coin Bool) := ⟨100, by omega, Or.inr ⟨rfl, by omega⟩⟩
  have ann : Can (Others bob) 0 (⟨50, deadline⟩ : Coin Bool) := ⟨0, by omega, Or.inl ⟨by simp [Others, bob], by omega⟩⟩
  refine ⟨[⟨50, onlyFor false⟩], [⟨50, onlyFor true⟩], ?_, ?_, ?_, ?_, ?_⟩
  · exact Run.own (S := bob) (t := 100) (spent := [⟨50, deadline⟩]) (rest := []) (made := [⟨50, onlyFor false⟩]) (List.Perm.refl _) (by omega)
      (by intro c hc; simp at hc; subst hc; exact Or.inr ⟨rfl, by omega⟩) (fun p hp => hp) (by simp [total, sumOf]) (Run.done _)
  · exact Quiet.others (S := Others bob) (t := 5) (spent := [⟨50, deadline⟩]) (rest := []) (made := [⟨50, onlyFor true⟩]) (List.Perm.refl _) (by omega)
      (by intro c hc; simp at hc; subst hc; exact Or.inl ⟨by simp [Others, bob], by omega⟩) (fun p hp => hp) (by simp [total, sumOf]) (Quiet.done _)
  · have : Can bob 0 (⟨50, onlyFor false⟩ : Coin Bool) := ⟨0, by omega, rfl⟩
    simp [most, sumOf, this]
  · have : ¬ Can bob 0 (⟨50, onlyFor true⟩ : Coin Bool) := by rintro ⟨t, _, h⟩; simp [onlyFor, bob] at h
    simp [sure, sumOf, this]
  · simp [between, sumOf, both, ann]

end Delay

#print axioms Delay.never_more
#print axioms Delay.sure_stays
#print axioms Delay.what_a_delay_brings
#print axioms Delay.the_limit_is_reached
