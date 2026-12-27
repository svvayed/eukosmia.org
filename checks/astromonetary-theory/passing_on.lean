import Mathlib

/-!
# Passing money on between far ledgers

Two rules, and what they bring about together.

**The rule for passing on.** Stars write gifts down on ledgers of their own. Every page names the page
before it and, of each of the other ledgers, the newest page that its writer has read together with
all that stands behind it. So every gift has a *past*: all the gifts on the pages behind its own page
(those that it names, those that they name in turn, and so on), and those above it on its own page.
Nobody can name a page that does not exist yet, so a gift is never in its own past. *A gift counts if
its past covers it:* whatever its giver had got and had made by then, less whatever its giver had given
before, as far as that counts. Otherwise it is void, for everybody and for good.

**The rule for waiting.** A ledger may show different pages to different stars. So each star confirms,
for each ledger, only one page with any number, and only if it has confirmed the page before that one,
too. A star *counts on* a page once every star that it asks, itself included, has told it that it has
confirmed that page.

What is proven, for any number of stars, ledgers, pages and gifts, honest or not:

* `left_sum`      by any set of pages, what all the stars have left adds up to what was made
* `left_nonneg`   no star ever has less than nothing left
* `count_full`    the gifts of a star that gives no more than it has all count
* `safe_count`    if no ledger tells two stories, then whatever each honest star has seen, together
                  they never have more left than was made
* `largest`       if any safe rule counts every gift of a history as soon as it is read, so does ours
* `best_on_sight` no safe rule that settles a gift as soon as it is read makes anything possible that
                  ours does not: whatever comes about under any of them can come about under ours
* `no_two_stories` if one of two stars waits for the other, and that other keeps to the rule and tells
                  the truth, they never count on stories that contradict each other
* `wait_at_most`  the word of a star that is no farther from the ledger is there after two crossings
* `safe_if_they_wait` if of any two honest stars one waits for the other, no counterfeit money ever gets in,
                  whatever any ledger does, and however many of the other stars lie
* `no_false_money` the same from the pages up: named pages do give every gift a past of that kind
-/

open Finset

namespace Named

/-- All the gifts that anybody might ever write down, each with its past. `made g` is what the
giver's own ledger had made, by its own word, by the page on which `g` stands (nothing, for most
ledgers). That it keeps to a public timetable is not proven here. It is taken for granted. -/
structure Gifts (Star Gift : Type*) where
  giver : Gift → Star
  taker : Gift → Star
  other : ∀ g, giver g ≠ taker g
  amount : Gift → ℕ
  past : Gift → Finset Gift
  trans : ∀ {g h}, h ∈ past g → past h ⊆ past g
  irrefl : ∀ g, g ∉ past g
  made : Gift → ℕ
  made_mono : ∀ {g h}, h ∈ past g → giver h = giver g → made h ≤ made g

namespace Gifts

variable {Star Gift : Type*} (S : Gifts Star Gift)

lemma past_lt {g h : Gift} (hh : h ∈ S.past g) : (S.past h).card < (S.past g).card :=
  card_lt_card ⟨S.trans hh, fun hsub => S.irrefl h (hsub hh)⟩

variable [DecidableEq Star]

/-- What star `s` has got by the gifts in `A`, if a rule counts each gift `h` for `r h`. -/
def got (r : Gift → ℕ) (A : Finset Gift) (s : Star) : ℕ := ∑ h ∈ A with S.taker h = s, r h

/-- What star `s` has given away by the gifts in `A`. -/
def gave (r : Gift → ℕ) (A : Finset Gift) (s : Star) : ℕ := ∑ h ∈ A with S.giver h = s, r h

/-- **The rule:** a gift counts if its past covers it, and otherwise it is void. -/
noncomputable def count (g : Gift) : ℕ :=
  if S.amount g + (∑ h ∈ (S.past g).attach, if S.giver h.1 = S.giver g then count h.1 else 0)
      ≤ S.made g + (∑ h ∈ (S.past g).attach, if S.taker h.1 = S.giver g then count h.1 else 0)
    then S.amount g else 0
termination_by (S.past g).card
decreasing_by all_goals exact S.past_lt h.2

lemma count_eq (g : Gift) : S.count g =
    if S.amount g + S.gave S.count (S.past g) (S.giver g)
        ≤ S.made g + S.got S.count (S.past g) (S.giver g) then S.amount g else 0 := by
  rw [count]
  have h1 := sum_attach (S.past g) (fun h => if S.taker h = S.giver g then S.count h else 0)
  have h2 := sum_attach (S.past g) (fun h => if S.giver h = S.giver g then S.count h else 0)
  rw [h1, h2]
  simp only [got, gave, sum_filter]

/-- The gifts of a star that gives no more than it has all count. -/
theorem count_full {g : Gift}
    (h : S.amount g + S.gave S.count (S.past g) (S.giver g)
      ≤ S.made g + S.got S.count (S.past g) (S.giver g)) : S.count g = S.amount g := by
  rw [S.count_eq g, ite_eq_left h]

lemma got_mono (r : Gift → ℕ) {A B : Finset Gift} (h : A ⊆ B) (s : Star) :
    S.got r A s ≤ S.got r B s := by
  unfold got
  exact sum_le_sum_of_subset (filter_subset_filter _ h)

/-- A set of gifts that holds the past of each of its gifts, in which every ledger tells one story:
of two gifts by one star, one stands before the other. `total s` is what `s` had made by then. -/
structure World where
  gifts : Finset Gift
  closed : ∀ {g}, g ∈ gifts → S.past g ⊆ gifts
  oneStory : ∀ {g h}, g ∈ gifts → h ∈ gifts → S.giver g = S.giver h →
    g = h ∨ g ∈ S.past h ∨ h ∈ S.past g
  total : Star → ℕ
  total_ge : ∀ {g}, g ∈ gifts → S.made g ≤ total (S.giver g)

/-- What star `s` can still pass on, by the pages in `W`. -/
def left (r : Gift → ℕ) (W : S.World) (s : Star) : ℤ :=
  (W.total s : ℤ) + S.got r W.gifts s - S.gave r W.gifts s

section
variable [DecidableEq Gift]

/-- The last gift that a star has written, among the gifts of a closed set. -/
lemma exists_last (W : S.World) {B : Finset Gift} (hB : B ⊆ W.gifts)
    (hc : ∀ g ∈ B, S.past g ⊆ B) {s : Star}
    (hne : (B.filter (fun h => S.giver h = s)).Nonempty) :
    ∃ g ∈ B, S.giver g = s ∧ ∀ r : Gift → ℕ, S.gave r B s = r g + S.gave r (S.past g) s := by
  obtain ⟨g, hg, hmax⟩ := exists_max_image _ (fun h => (S.past h).card) hne
  rw [mem_filter] at hg
  refine ⟨g, hg.1, hg.2, fun r => ?_⟩
  have key : B.filter (fun h => S.giver h = s)
      = insert g ((S.past g).filter (fun h => S.giver h = s)) := by
    ext h
    simp only [mem_filter, mem_insert]
    constructor
    · rintro ⟨hhB, hhs⟩
      rcases W.oneStory (hB hhB) (hB hg.1) (hhs.trans hg.2.symm) with e | e | e
      · exact Or.inl e
      · exact Or.inr ⟨e, hhs⟩
      · exfalso
        have h1 := S.past_lt e
        have h2 := hmax h (mem_filter.2 ⟨hhB, hhs⟩)
        omega
    · rintro (e | ⟨hh, hhs⟩)
      · subst e; exact hg
      · exact ⟨hc g hg.1 hh, hhs⟩
  unfold gave
  rw [key, sum_insert]
  simp [S.irrefl g]

/-- What a star has given, up to and with any gift of its, was covered. -/
lemma covered (W : S.World) (n : ℕ) : ∀ g ∈ W.gifts, (S.past g).card = n →
    S.gave S.count (S.past g) (S.giver g) + S.count g
      ≤ S.made g + S.got S.count (S.past g) (S.giver g) := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro g hg hn
    have hout : S.gave S.count (S.past g) (S.giver g)
        ≤ S.made g + S.got S.count (S.past g) (S.giver g) := by
      by_cases hne : ((S.past g).filter (fun h => S.giver h = S.giver g)).Nonempty
      · obtain ⟨g', hg', hs, hsum⟩ :=
          S.exists_last W (W.closed hg) (fun h hh => S.trans hh) hne
        have h1 := ih _ (hn ▸ S.past_lt hg') g' (W.closed hg hg') rfl
        have h2 := S.made_mono hg' hs
        have h3 := S.got_mono S.count (S.trans hg') (S.giver g)
        rw [hs] at h1
        rw [hsum S.count]
        omega
      · rw [not_nonempty_iff_eq_empty] at hne
        unfold gave
        rw [hne]
        simp
    rw [S.count_eq g]
    split_ifs <;> omega

/-- **No star ever has less than nothing left.** -/
theorem left_nonneg (W : S.World) (s : Star) : 0 ≤ S.left S.count W s := by
  unfold left
  by_cases hne : (W.gifts.filter (fun h => S.giver h = s)).Nonempty
  · obtain ⟨g, hg, hs, hsum⟩ :=
      S.exists_last W (Subset.refl _) (fun h hh => W.closed hh) hne
    have h1 := S.covered W _ g hg rfl
    have h2 := W.total_ge hg
    have h3 := S.got_mono S.count (W.closed hg) s
    rw [hs] at h1 h2
    rw [hsum S.count]
    push_cast
    omega
  · rw [not_nonempty_iff_eq_empty] at hne
    unfold gave
    rw [hne]
    simp only [sum_empty]
    omega

end

variable [Fintype Star]

/-- **None goes missing.** By any set of pages, whatever a rule counts, what all the stars have left
adds up to exactly what was made. -/
theorem left_sum (r : Gift → ℕ) (W : S.World) :
    ∑ s, S.left r W s = ∑ s, (W.total s : ℤ) := by
  have h1 : ∑ s, S.got r W.gifts s = ∑ h ∈ W.gifts, r h := sum_fiberwise _ _ _
  have h2 : ∑ s, S.gave r W.gifts s = ∑ h ∈ W.gifts, r h := sum_fiberwise _ _ _
  unfold left
  rw [sum_sub_distrib, sum_add_distrib]
  have h3 : ∑ s, (S.got r W.gifts s : ℤ) = ∑ s, (S.gave r W.gifts s : ℤ) := by
    exact_mod_cast h1.trans h2.symm
  omega

/-- `V` is what an honest star `s` goes by, out of all that has been written, `W`. It may have
missed any pages but its own. -/
structure Sees (W V : S.World) (s : Star) : Prop where
  sub : V.gifts ⊆ W.gifts
  own : ∀ {g}, g ∈ W.gifts → S.giver g = s → g ∈ V.gifts
  total : ∀ x, V.total x ≤ W.total x

omit [Fintype Star] in
lemma left_le {W V : S.World} {s : Star} (h : S.Sees W V s) (r : Gift → ℕ) :
    S.left r V s ≤ S.left r W s := by
  have h1 := S.got_mono r h.sub s
  have h2 : S.gave r V.gifts s = S.gave r W.gifts s := by
    unfold gave
    congr 1
    ext g
    simp only [mem_filter]
    exact ⟨fun ⟨a, b⟩ => ⟨h.sub a, b⟩, fun ⟨a, b⟩ => ⟨h.own a b, b⟩⟩
  have h3 := h.total s
  unfold left
  rw [h2]
  omega

/-- A rule says how much of each gift counts for somebody who has seen the pages in `V`. (Ours
does not look at anything but the gift's own past.) It is **safe** if, whatever has been written, and
whatever each honest star has seen of it, the honest stars together never have more left by that rule
than was made. (To say that they can never *pass on* more would not be enough. A rule could count a
false gift and then void whatever its receiver pays out of it.) -/
def Safe (r : S.World → Gift → ℕ) : Prop :=
  ∀ (W : S.World) (H : Finset Star) (view : Star → S.World),
    (∀ s ∈ H, S.Sees W (view s) s) →
      ∑ s ∈ H, S.left (r (view s)) (view s) s ≤ ∑ s, (W.total s : ℤ)

/-- A rule **allows** a history if every gift in it counts in full as soon as it is read: by any part
of the history that holds the past of each of its gifts. -/
def Allows (r : S.World → Gift → ℕ) (W : S.World) : Prop :=
  ∀ V : S.World, V.gifts ⊆ W.gifts → (∀ x, V.total x ≤ W.total x) →
    ∀ g ∈ V.gifts, r V g = S.amount g

variable [DecidableEq Gift]

/-- **No money comes from nothing.** The rule is safe. -/
theorem safe_count : S.Safe fun _ => S.count := by
  intro W H view hv
  calc ∑ s ∈ H, S.left S.count (view s) s
      ≤ ∑ s ∈ H, S.left S.count W s := sum_le_sum fun s hs => S.left_le (hv s hs) _
    _ ≤ ∑ s, S.left S.count W s :=
        sum_le_sum_of_subset_of_nonneg (subset_univ _) fun s _ _ => S.left_nonneg W s
    _ = ∑ s, (W.total s : ℤ) := S.left_sum _ W

/-- **If any safe rule counts every gift of a history as soon as it is read, so does ours.** (A rule
may also let a gift wait until its giver has the money. This says nothing about such gifts.) -/
theorem largest {r : S.World → Gift → ℕ} (safe : S.Safe r) {W : S.World} (hW : S.Allows r W) :
    S.Allows (fun _ => S.count) W := by
  -- one gift after the other, in an order in which each comes after its past
  have key : ∀ n : ℕ, ∀ g ∈ W.gifts, (S.past g).card = n → S.count g = S.amount g := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      intro g hg hn
      have past_full : ∀ h ∈ S.past g, S.count h = S.amount h := fun h hh =>
        ih _ (hn ▸ S.past_lt hh) h (W.closed hg hh) rfl
      have sub : insert g (S.past g) ⊆ W.gifts := insert_subset hg (W.closed hg)
      -- the stage at which nothing has been written but this gift and its past
      let P : S.World :=
        { gifts := insert g (S.past g)
          closed := by
            intro h hh
            rcases mem_insert.1 hh with e | e
            · subst e; exact subset_insert _ _
            · exact (S.trans e).trans (subset_insert _ _)
          oneStory := fun ha hb hab => W.oneStory (sub ha) (sub hb) hab
          total := fun x => if x = S.giver g then S.made g else W.total x
          total_ge := by
            intro h hh
            by_cases e : S.giver h = S.giver g
            · simp only [e, ite_true]
              rcases mem_insert.1 hh with e' | e'
              · subst e'; exact le_rfl
              · exact S.made_mono e' e
            · simp only [e, ite_false]
              exact W.total_ge (sub hh) }
      have small : ∀ x, P.total x ≤ W.total x := by
        intro x
        change (if x = S.giver g then S.made g else W.total x) ≤ W.total x
        split_ifs with e
        · subst e; exact W.total_ge hg
        · exact le_rfl
      have full : ∀ h ∈ insert g (S.past g), r P h = S.amount h := hW P sub small
      have hgot : S.got (r P) P.gifts (S.giver g) = S.got S.count (S.past g) (S.giver g) := by
        change S.got (r P) (insert g (S.past g)) _ = _
        unfold got
        rw [filter_insert, ite_eq_right (fun e => S.other g e.symm)]
        exact sum_congr rfl fun h hh =>
          (full h (mem_insert_of_mem (mem_filter.1 hh).1)).trans
            (past_full h (mem_filter.1 hh).1).symm
      have hgave : S.gave (r P) P.gifts (S.giver g)
          = S.amount g + S.gave S.count (S.past g) (S.giver g) := by
        change S.gave (r P) (insert g (S.past g)) _ = _
        unfold gave
        rw [filter_insert, ite_eq_left rfl, sum_insert (by simp [S.irrefl g]),
          full g (mem_insert_self _ _)]
        congr 1
        exact sum_congr rfl fun h hh =>
          (full h (mem_insert_of_mem (mem_filter.1 hh).1)).trans
            (past_full h (mem_filter.1 hh).1).symm
      apply S.count_full
      by_contra hcon
      -- otherwise the giver would have given more than it had, and all the others together would
      -- have more than was made
      have hneg : S.left (r P) P (S.giver g) < 0 := by
        have ht : P.total (S.giver g) = S.made g := ite_eq_left rfl
        unfold left
        rw [hgot, hgave, ht]
        push_cast
        omega
      have hsafe := safe P (univ.erase (S.giver g)) (fun _ => P)
        (fun s _ => ⟨Subset.refl _, fun h _ => h, fun _ => le_rfl⟩)
      have hsum := S.left_sum (r P) P
      rw [← add_sum_erase _ _ (mem_univ (S.giver g))] at hsum
      omega
  exact fun V hV _ g hg => key _ g (hV hg) rfl

/-- The same history, if everybody had written down only `c g` in place of each gift `g`. -/
def only (c : Gift → ℕ) : Gifts Star Gift := { S with amount := c }

/-- **No rule that settles a gift as soon as it is read makes more possible than ours.** Take any safe
rule that gives each gift its answer once and for good: `c g` of it counts, all of it or a part or
nothing, by whatever stands in its past. Now strike from the history whatever that rule does not
count. What is left counts by ours, every bit of it. So whatever comes about under any such rule can
come about under ours. -/
theorem best_on_sight {c : Gift → ℕ} (safe : S.Safe fun _ => c) (W : S.World) :
    ∀ g ∈ W.gifts, (S.only c).count g = c g := by
  have h1 : (S.only c).Safe fun _ => c := by
    intro W' H view hv
    exact safe ⟨W'.gifts, W'.closed, W'.oneStory, W'.total, W'.total_ge⟩ H
      (fun s => ⟨(view s).gifts, (view s).closed, (view s).oneStory, (view s).total,
        (view s).total_ge⟩)
      (fun s hs => ⟨(hv s hs).sub, (hv s hs).own, (hv s hs).total⟩)
  let W' : (S.only c).World := ⟨W.gifts, W.closed, W.oneStory, W.total, W.total_ge⟩
  have h2 : (S.only c).Allows (fun _ => c) W' := fun _ _ _ _ _ => rfl
  exact fun g hg => (S.only c).largest h1 h2 W' (Subset.refl _) (fun _ => le_rfl) g hg

/-- **It is enough that the honest stars go by one story.** Ledgers may lie as they like, as long as
the pages that the honest stars go by, taken together, tell one story about every ledger. (That is
what waiting for each other brings about, see below.) Then the honest stars together cannot
pass on more than was made, by those very pages. -/
theorem safe_together (H : Finset Star) (view : Star → S.World)
    (agree : ∀ s ∈ H, ∀ t ∈ H, ∀ g ∈ (view s).gifts, ∀ h ∈ (view t).gifts,
      S.giver g = S.giver h → g = h ∨ g ∈ S.past h ∨ h ∈ S.past g)
    (own : ∀ s ∈ H, ∀ t ∈ H, ∀ g ∈ (view t).gifts, S.giver g = s → g ∈ (view s).gifts) :
    ∑ s ∈ H, S.left S.count (view s) s ≤ ∑ x, ((H.sup fun s => (view s).total x : ℕ) : ℤ) := by
  let W : S.World :=
    { gifts := H.biUnion fun s => (view s).gifts
      closed := by
        intro g hg
        obtain ⟨s, hs, hgs⟩ := mem_biUnion.1 hg
        exact ((view s).closed hgs).trans (subset_biUnion_of_mem (fun s => (view s).gifts) hs)
      oneStory := by
        intro g h hg hh e
        obtain ⟨s, hs, hgs⟩ := mem_biUnion.1 hg
        obtain ⟨t, ht, hht⟩ := mem_biUnion.1 hh
        exact agree s hs t ht g hgs h hht e
      total := fun x => H.sup fun s => (view s).total x
      total_ge := by
        intro g hg
        obtain ⟨s, hs, hgs⟩ := mem_biUnion.1 hg
        exact ((view s).total_ge hgs).trans
          (le_sup (f := fun s => (view s).total (S.giver g)) hs) }
  exact S.safe_count W H view fun s hs =>
    { sub := subset_biUnion_of_mem (fun s => (view s).gifts) hs
      own := by
        intro g hg e
        obtain ⟨t, ht, hgt⟩ := mem_biUnion.1 hg
        exact own s hs t ht g hgt e
      total := fun x => le_sup (f := fun t => (view t).total x) hs }

end Gifts

end Named

namespace Wait

/-- Pages, however many are ever written, honest or not. Each belongs to a ledger, has a number, and
names the page before it. The first page of a ledger has the number 0 and names none. -/
structure Pages (Star P : Type*) where
  ledger : P → Star
  num : P → ℕ
  prev : P → Option P
  link : ∀ {p q}, prev p = some q → num p = num q + 1
  same : ∀ {p q}, prev p = some q → ledger q = ledger p
  first : ∀ {p}, prev p = none → num p = 0

variable {Star P : Type*}

/-- `q` is `p` itself, or one of the pages that lead up to `p`. -/
inductive LeadsTo (L : Pages Star P) : P → P → Prop
  | same (p : P) : LeadsTo L p p
  | step {q p r : P} (h : L.prev r = some p) (l : LeadsTo L q p) : LeadsTo L q r

/-- Two pages belong to one story if one of them leads up to the other. -/
def OneStory (L : Pages Star P) (p q : P) : Prop := LeadsTo L p q ∨ LeadsTo L q p

/-- What a star has confirmed, if it keeps to the rule: never two pages of one ledger with the same
number, and no page without the one before it. -/
structure Keeps (L : Pages Star P) (C : Set P) : Prop where
  one : ∀ {p q}, p ∈ C → q ∈ C → L.ledger p = L.ledger q → L.num p = L.num q → p = q
  chain : ∀ {p q}, p ∈ C → L.prev p = some q → q ∈ C

/-- Among the pages that lead up to a confirmed one there is one with every smaller number, and it
has been confirmed as well. -/
lemma Keeps.down {L : Pages Star P} {C : Set P} (k : Keeps L C) :
    ∀ (d : ℕ) {q : P}, q ∈ C → ∀ n, L.num q = n + d →
      ∃ p ∈ C, L.ledger p = L.ledger q ∧ L.num p = n ∧ LeadsTo L p q := by
  intro d
  induction d with
  | zero => intro q hq n h; exact ⟨q, hq, rfl, by omega, .same q⟩
  | succ d ih =>
    intro q hq n h
    cases hp : L.prev q with
    | none => have := L.first hp; omega
    | some r =>
      have h1 := L.link hp
      obtain ⟨p, hpC, hpl, hpn, hl⟩ := ih (k.chain hq hp) n (by omega)
      exact ⟨p, hpC, hpl.trans (L.same hp), hpn, .step hp hl⟩

/-- Whatever one star has confirmed of one ledger belongs to one story. -/
theorem Keeps.one_story {L : Pages Star P} {C : Set P} (k : Keeps L C) {p q : P}
    (hp : p ∈ C) (hq : q ∈ C) (e : L.ledger p = L.ledger q) : OneStory L p q := by
  rcases Nat.le_total (L.num p) (L.num q) with h | h
  · obtain ⟨r, hr, hrl, hn, hl⟩ := k.down (L.num q - L.num p) hq (L.num p) (by omega)
    exact Or.inl (k.one hr hp (hrl.trans e.symm) hn ▸ hl)
  · obtain ⟨r, hr, hrl, hn, hl⟩ := k.down (L.num p - L.num q) hp (L.num q) (by omega)
    exact Or.inr (k.one hr hq (hrl.trans e) hn ▸ hl)

/-- `asks s` are the stars for whose word star `s` waits, itself included. `told t s p`: star `t` has
told star `s` that it has confirmed page `p`. A star counts on a page once every star that it asks
has told it so. -/
def CountsOn (asks : Star → Set Star) (told : Star → Star → P → Prop) (s : Star) (p : P) : Prop :=
  ∀ t ∈ asks s, told t s p

/-- **If one of two stars waits for the other, they never count on stories that contradict each
other.** Let `s` wait for `t`, and let `t` keep to the rule (`C` is what it has confirmed) and tell
everybody the truth, itself included. Then whatever `s` counts on, and whatever `t` counts on, belongs
to one story about each ledger. Nothing is assumed about the ledgers, about what the other stars do or
say, or about whether `s` is honest, and `t` need not wait for `s`. -/
theorem no_two_stories {L : Pages Star P} {asks : Star → Set Star} {told : Star → Star → P → Prop}
    {s t : Star} (hst : t ∈ asks s) (htt : t ∈ asks t) {C : Set P} (keeps : Keeps L C)
    (truth : ∀ x p, told t x p → p ∈ C)
    {p q : P} (hs : CountsOn asks told s p) (hq : CountsOn asks told t q)
    (e : L.ledger p = L.ledger q) : OneStory L p q :=
  keeps.one_story (truth s p (hs t hst)) (truth t q (hq t htt)) e

lemma OneStory.symm {L : Pages Star P} {p q : P} (h : OneStory L p q) : OneStory L q p := Or.symm h

/-- **How long one has to wait.** Star `s` waits for the word of star `t` about a page of ledger `l`.
It has got the page itself `dist l s` after it was sent, and `t`'s word is there after
`dist l t + dist t s`. That is at most twice `t`'s own distance from the ledger later. -/
theorem wait_at_most {X : Type*} [PseudoMetricSpace X] (l s t : X) :
    dist l t + dist t s ≤ dist l s + 2 * dist l t := by
  have := dist_triangle t l s
  rw [dist_comm t l] at this
  linarith

end Wait

namespace Both

open Named Wait

variable {Star Gift P : Type*} [DecidableEq Star] [DecidableEq Gift] [Fintype Star]

/-- **Among honest stars that wait, no counterfeit money ever gets in,** whatever any ledger does and however
many of the other stars lie. It is enough if of any two honest stars one waits for the other.

`H` are the honest stars. Each of them
* keeps to the rule for waiting, asks itself as well, and tells the truth (`self`, `keeps`, `truth`);
* writes one story on its own ledger, where nobody else can write (`mine`), and knows what it has
  given (`own`);
* goes by the gifts on its own ledger, and otherwise only by gifts on pages that it counts on, which
  every star that it asks has confirmed (`waits`). It goes by a set of pages that holds the past of
  each of its gifts (that is what a `World` is).

Then the honest stars together cannot pass on more than was made, by the pages that they go by. -/
theorem safe_if_they_wait (S : Gifts Star Gift) (L : Pages Star P)
    -- every gift stands on a page of its giver's ledger, and pages and gifts come one after another
    (page : Gift → P) (on : ∀ g, L.ledger (page g) = S.giver g)
    (before : ∀ g h, LeadsTo L (page g) (page h) → page g ≠ page h → g ∈ S.past h)
    (onePage : ∀ g h, page g = page h → g = h ∨ g ∈ S.past h ∨ h ∈ S.past g)
    (asks : Star → Set Star) (told : Star → Star → P → Prop) (H : Finset Star)
    (self : ∀ s ∈ H, s ∈ asks s) (pair : ∀ s ∈ H, ∀ t ∈ H, t ∈ asks s ∨ s ∈ asks t)
    (C : Star → Set P) (keeps : ∀ s ∈ H, Keeps L (C s))
    (truth : ∀ s ∈ H, ∀ t p, told s t p → p ∈ C s)
    (mine : ∀ s ∈ H, ∀ p q, L.ledger p = s → L.ledger q = s → OneStory L p q)
    (view : Star → S.World)
    (own : ∀ s ∈ H, ∀ t ∈ H, ∀ g ∈ (view t).gifts, S.giver g = s → g ∈ (view s).gifts)
    (waits : ∀ s ∈ H, ∀ g ∈ (view s).gifts, S.giver g ≠ s → CountsOn asks told s (page g)) :
    ∑ s ∈ H, S.left S.count (view s) s ≤ ∑ x, ((H.sup fun s => (view s).total x : ℕ) : ℤ) := by
  refine S.safe_together H view ?_ own
  intro s hs t ht g hg h hh e
  have ledgers : L.ledger (page g) = L.ledger (page h) := by rw [on, on, e]
  have story : OneStory L (page g) (page h) := by
    by_cases hgs : S.giver g = s
    · exact mine s hs _ _ ((on g).trans hgs) (ledgers ▸ (on g).trans hgs)
    · by_cases hht : S.giver h = t
      · exact mine t ht _ _ (ledgers.trans ((on h).trans hht)) ((on h).trans hht)
      · rcases pair s hs t ht with a | a
        · exact no_two_stories a (self t ht) (keeps t ht) (truth t ht)
            (waits s hs g hg hgs) (waits t ht h hh hht) ledgers
        · exact (no_two_stories a (self s hs) (keeps s hs) (truth s hs)
            (waits t ht h hh hht) (waits s hs g hg hgs) ledgers.symm).symm
  by_cases same : page g = page h
  · exact onePage g h same
  · rcases story with l | l
    · exact Or.inr (Or.inl (before g h l same))
    · exact Or.inr (Or.inr (before h g l (Ne.symm same)))

end Both

namespace Shelf

set_option linter.unusedSectionVars false

open Named Wait

/-- **How named pages give every gift its past.** Every page names some pages, the one before it among
them. Nobody can name a page that does not exist yet, so pages can be put into an order in which each
comes after all that it names (`stage`). Every gift stands on some line of a page of its giver's
ledger. `made p` is what the ledger says by page `p` that it has made. -/
structure Books (Star Gift P : Type*) extends Pages Star P where
  names : P → Finset P
  stage : P → ℕ
  earlier : ∀ {p q}, q ∈ names p → stage q < stage p
  prev_named : ∀ {p q}, prev p = some q → q ∈ names p
  page : Gift → P
  line : Gift → ℕ
  lines : ∀ {g h}, page g = page h → line g = line h → g = h
  on : P → Finset Gift
  mem_on : ∀ {g p}, g ∈ on p ↔ page g = p
  taker : Gift → Star
  other : ∀ g, ledger (page g) ≠ taker g
  amount : Gift → ℕ
  made : P → ℕ

namespace Books

variable {Star Gift P : Type*} [DecidableEq Star] [DecidableEq Gift] [DecidableEq P]
variable (B : Books Star Gift P)

/-- All the pages behind a page: those that it names, those that they name in turn, and so on. -/
def behind (p : P) : Finset P :=
  B.names p ∪ (B.names p).attach.biUnion fun q => behind q.1
termination_by B.stage p
decreasing_by exact B.earlier q.2

lemma mem_behind {p q : P} :
    q ∈ B.behind p ↔ q ∈ B.names p ∨ ∃ r ∈ B.names p, q ∈ B.behind r := by
  rw [behind]
  simp only [mem_union, mem_biUnion, mem_attach, true_and, Subtype.exists, exists_prop]

lemma behind_trans {p q : P} (h : q ∈ B.behind p) : B.behind q ⊆ B.behind p := by
  induction hn : B.stage p using Nat.strong_induction_on generalizing p with
  | _ n ih =>
    intro x hx
    rcases B.mem_behind.1 h with e | ⟨r, hr, hq⟩
    · exact B.mem_behind.2 (Or.inr ⟨q, e, hx⟩)
    · exact B.mem_behind.2 (Or.inr ⟨r, hr, ih _ (hn ▸ B.earlier hr) hq rfl hx⟩)

lemma behind_lt {p q : P} (h : q ∈ B.behind p) : B.stage q < B.stage p := by
  induction hn : B.stage p using Nat.strong_induction_on generalizing p with
  | _ n ih =>
    rcases B.mem_behind.1 h with e | ⟨r, hr, hq⟩
    · exact hn ▸ B.earlier e
    · have h1 := B.earlier hr
      have h2 := ih _ (hn ▸ h1) hq rfl
      omega

/-- The past of a gift: all the gifts on the pages behind its own, and those above it on its page. -/
def past (g : Gift) : Finset Gift :=
  (B.behind (B.page g)).biUnion B.on ∪ (B.on (B.page g)).filter fun h => B.line h < B.line g

lemma mem_past {g h : Gift} : h ∈ B.past g ↔
    B.page h ∈ B.behind (B.page g) ∨ (B.page h = B.page g ∧ B.line h < B.line g) := by
  simp only [past, mem_union, mem_biUnion, mem_filter, B.mem_on]
  constructor
  · rintro (⟨p, hp, e⟩ | h)
    · exact Or.inl (e ▸ hp)
    · exact Or.inr h
  · rintro (h | h)
    · exact Or.inl ⟨_, h, rfl⟩
    · exact Or.inr h

/-- What a page's own ledger has made, by the pages of that ledger that stand behind it. -/
def madeBy (p : P) : ℕ :=
  ((insert p (B.behind p)).filter fun q => B.ledger q = B.ledger p).sup B.made

/-- So named pages make up a history of the kind that everything above is about. -/
def gifts : Gifts Star Gift where
  giver g := B.ledger (B.page g)
  taker := B.taker
  other := B.other
  amount := B.amount
  past := B.past
  trans := by
    intro g h hh k hk
    rw [mem_past] at *
    rcases hh with a | ⟨a, a'⟩
    · rcases hk with b | ⟨b, _⟩
      · exact Or.inl (B.behind_trans a b)
      · exact Or.inl (b ▸ a)
    · rcases hk with b | ⟨b, b'⟩
      · exact Or.inl (a ▸ b)
      · exact Or.inr ⟨b.trans a, b'.trans a'⟩
  irrefl := by
    intro g hg
    rcases B.mem_past.1 hg with a | ⟨_, a⟩
    · exact lt_irrefl _ (B.behind_lt a)
    · exact lt_irrefl _ a
  made g := B.madeBy (B.page g)
  made_mono := by
    intro g h hh e
    apply sup_mono
    intro q hq
    simp only [mem_filter, mem_insert] at hq ⊢
    refine ⟨?_, hq.2.trans e⟩
    rcases B.mem_past.1 hh with a | ⟨a, _⟩
    · rcases hq.1 with b | b
      · exact Or.inr (b ▸ a)
      · exact Or.inr (B.behind_trans a b)
    · rcases hq.1 with b | b
      · exact Or.inl (b.trans a)
      · exact Or.inr (a ▸ b)

/-- The pages that lead up to a page all stand behind it. -/
lemma behind_of_leadsTo {p q : P} (l : LeadsTo B.toPages p q) (hne : p ≠ q) : p ∈ B.behind q := by
  induction l with
  | same => exact absurd rfl hne
  | @step q r h l ih =>
    have h1 := B.prev_named h
    by_cases e : p = q
    · subst e; exact B.mem_behind.2 (Or.inl h1)
    · exact B.mem_behind.2 (Or.inr ⟨q, h1, ih e⟩)

lemma before (g h : Gift) (l : LeadsTo B.toPages (B.page g) (B.page h)) (hne : B.page g ≠ B.page h) :
    g ∈ B.gifts.past h := B.mem_past.2 (Or.inl (B.behind_of_leadsTo l hne))

lemma onePage (g h : Gift) (e : B.page g = B.page h) :
    g = h ∨ g ∈ B.gifts.past h ∨ h ∈ B.gifts.past g := by
  rcases Nat.lt_trichotomy (B.line g) (B.line h) with a | a | a
  · exact Or.inr (Or.inl (B.mem_past.2 (Or.inr ⟨e, a⟩)))
  · exact Or.inl (B.lines e a)
  · exact Or.inr (Or.inr (B.mem_past.2 (Or.inr ⟨e.symm, a⟩)))

/-- **All of it together,** from the pages up: ledgers whose pages name each other, gifts written on
them, honest stars that wait, and any number of others that do as they please. The honest stars
together can never pass on more than was made, by the pages that they go by. -/
theorem no_false_money [Fintype Star]
    (asks : Star → Set Star) (told : Star → Star → P → Prop) (H : Finset Star)
    (self : ∀ s ∈ H, s ∈ asks s) (pair : ∀ s ∈ H, ∀ t ∈ H, t ∈ asks s ∨ s ∈ asks t)
    (C : Star → Set P) (keeps : ∀ s ∈ H, Keeps B.toPages (C s))
    (truth : ∀ s ∈ H, ∀ t p, told s t p → p ∈ C s)
    (mine : ∀ s ∈ H, ∀ p q, B.ledger p = s → B.ledger q = s → OneStory B.toPages p q)
    (view : Star → B.gifts.World)
    (own : ∀ s ∈ H, ∀ t ∈ H, ∀ g ∈ (view t).gifts, B.ledger (B.page g) = s → g ∈ (view s).gifts)
    (waits : ∀ s ∈ H, ∀ g ∈ (view s).gifts, B.ledger (B.page g) ≠ s →
      CountsOn asks told s (B.page g)) :
    ∑ s ∈ H, B.gifts.left B.gifts.count (view s) s
      ≤ ∑ x, ((H.sup fun s => (view s).total x : ℕ) : ℤ) :=
  Both.safe_if_they_wait B.gifts B.toPages B.page (fun _ => rfl) B.before B.onePage
    asks told H self pair C keeps truth mine view own waits

end Books

end Shelf

/-! An example, so that nobody has to take it on trust that the words above describe something.
Earth (0) issues ten units and gives them to Tau Ceti (1), which gives three times five to Vega (2).
The first two of these count, and the third is void. -/

namespace Example

/-- Gift `0` is Earth's, and the others are Tau Ceti's, each with all the smaller ones in its past. -/
def ten : Named.Gifts (Fin 3) (Fin 4) where
  giver g := if g = 0 then 0 else 1
  taker g := if g = 0 then 1 else 2
  other := by decide
  amount g := if g = 0 then 10 else 5
  past g := Finset.univ.filter (· < g)
  trans := by decide
  irrefl := by decide
  made g := if g = 0 then 10 else 0
  made_mono := by decide

example : ten.count 0 = 10 ∧ ten.count 1 = 5 ∧ ten.count 2 = 5 ∧ ten.count 3 = 0 := by
  have h0 : ten.count 0 = 10 := by
    rw [ten.count_eq]; simp [ten, Named.Gifts.got, Named.Gifts.gave]
  have f1 : (Finset.univ.filter fun x : Fin 4 => x < 1) = {0} := by decide
  have f2 : (Finset.univ.filter fun x : Fin 4 => x < 2) = {0, 1} := by decide
  have f3 : (Finset.univ.filter fun x : Fin 4 => x < 3) = {0, 1, 2} := by decide
  have h1 : ten.count 1 = 5 := by
    rw [ten.count_eq]
    simp [Named.Gifts.got, Named.Gifts.gave, show ten.past 1 = {0} from f1, Finset.sum_filter, h0]
    simp [ten]
  have h2 : ten.count 2 = 5 := by
    rw [ten.count_eq]
    simp [Named.Gifts.got, Named.Gifts.gave, show ten.past 2 = {0, 1} from f2, Finset.sum_filter,
      h0, h1]
    simp [ten]
  have h3 : ten.count 3 = 0 := by
    rw [ten.count_eq]
    simp [Named.Gifts.got, Named.Gifts.gave, show ten.past 3 = {0, 1, 2} from f3,
      Finset.sum_filter, h0, h1, h2]
    simp [ten]
  exact ⟨h0, h1, h2, h3⟩

end Example

#print axioms Named.Gifts.left_sum
#print axioms Named.Gifts.left_nonneg
#print axioms Named.Gifts.count_full
#print axioms Named.Gifts.safe_count
#print axioms Named.Gifts.largest
#print axioms Named.Gifts.best_on_sight
#print axioms Wait.no_two_stories
#print axioms Both.safe_if_they_wait
#print axioms Shelf.Books.no_false_money
