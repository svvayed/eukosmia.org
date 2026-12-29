/-
Tree or network?  A tree is a network in which everybody asks the same one.

The hub's file `tree_or_network.lean` shows that enough confirmations name one record of a giver. The ones who confirm need not be all
the ledgers there are. They can be a few that the giver's ledger has named beforehand. So:
(1) if everybody to whom the giver gives waits for them, then together they never count on more than the giver had, however many there are,
    and however old the page that each of them has seen. *Everybody* means the root as well, with the box that it keeps for the giver;
(2) a tree is the case with one name, and that is the root;
(3) the names can change, if enough of the old ones confirm the page on which the new ones stand;
(4) the wait goes by how near those few are to the giver, and not by how many ledgers there are;
(5) and two things about coins that leave the root for good, and about new ones.
What each ledger writes about itself is taken as given: here it is only asked whether everybody goes by the same pages of it.
And that no more than `broken` of the names are broken is an assumption. Whoever relies on them has to know who they are, because anybody can start five ledgers and let four of them vouch for the fifth.
Written by Claude, 28 and 29 December 2026. No person has checked it.
-/
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.List.Infix
import Mathlib.Tactic.Linarith

namespace Witnesses

/-- A giver's record: to whom, and how many, one gift after the other. -/
abbrev Record := List (ℕ × ℕ)

/-- All that a record gives away. -/
def gives (r : Record) : ℕ := (r.map Prod.snd).sum

/-- What it gives to one receiver. -/
def gets (me : ℕ) (r : Record) : ℕ := ((r.filter (fun g => g.1 = me)).map Prod.snd).sum

theorem gets_cons (me : ℕ) (g : ℕ × ℕ) (r : Record) : gets me (g :: r) = (if g.1 = me then g.2 else 0) + gets me r := by
  unfold gets
  by_cases h : g.1 = me <;> simp [h]

/-- Whoever the receivers are: together a record gives them no more than it gives away. -/
theorem together_no_more (receivers : Finset ℕ) (r : Record) : ∑ me ∈ receivers, gets me r ≤ gives r := by
  induction r with
  | nil => simp [gets, gives]
  | cons g r ih =>
    simp only [gets_cons, Finset.sum_add_distrib, Finset.sum_ite_eq]
    have : gives (g :: r) = g.2 + gives r := by simp [gives]
    rw [this]
    split
    · omega
    · omega

/-- A longer record never gives anybody less. -/
theorem older_pages_give_no_more (me : ℕ) (r s : Record) (h : r <+: s) : gets me r ≤ gets me s := by
  obtain ⟨rest, rfl⟩ := h
  simp [gets, List.filter_append]

/-! ### 1. A few names are enough -/

/-- `names` are the few ledgers that the giver has named, and `bad` those that confirm whatever anybody likes. A sound one, `l`, confirms one
record that only grows: whatever it has ever confirmed is the beginning of `grown l`. Two receivers who have each heard from `enough` of the names
go by the same record, or the one has seen a later page of it than the other. -/
theorem one_story (names bad A B : Finset ℕ) (grown : ℕ → Record) (a b : Record) (enough broken : ℕ)
    (hA : A ⊆ names) (hB : B ⊆ names) (few : bad.card ≤ broken) (cA : enough ≤ A.card) (cB : enough ≤ B.card)
    (many : names.card + broken < 2 * enough)
    (sayA : ∀ l ∈ A, l ∉ bad → a <+: grown l) (sayB : ∀ l ∈ B, l ∉ bad → b <+: grown l) : a <+: b ∨ b <+: a := by
  have both : (A ∪ B).card + (A ∩ B).card = A.card + B.card := Finset.card_union_add_card_inter A B
  have inAll : (A ∪ B).card ≤ names.card := Finset.card_le_card (Finset.union_subset hA hB)
  have more : bad.card < (A ∩ B).card := by omega
  obtain ⟨l, hl, sound⟩ := Finset.exists_mem_notMem_of_card_lt_card more
  rw [Finset.mem_inter] at hl
  exact List.prefix_or_prefix_of_prefix (sayA l hl.1 sound) (sayB l hl.2 sound)

/-- So nobody can give the same coins to two of them. However many receivers there are, and whatever page each has seen, all of them together count on
no more than the giver had. (`shown r` is the record that `r` goes by, and `heard r` are those of the names that have confirmed it to him.) -/
theorem nobody_counts_on_too_much (names bad receivers : Finset ℕ) (grown : ℕ → Record) (shown : ℕ → Record) (heard : ℕ → Finset ℕ)
    (had enough broken : ℕ) (few : bad.card ≤ broken) (many : names.card + broken < 2 * enough)
    (from_names : ∀ r ∈ receivers, heard r ⊆ names) (waits : ∀ r ∈ receivers, enough ≤ (heard r).card)
    (say : ∀ r ∈ receivers, ∀ l ∈ heard r, l ∉ bad → shown r <+: grown l)
    (covered : ∀ r ∈ receivers, gives (shown r) ≤ had) : ∑ r ∈ receivers, gets r (shown r) ≤ had := by
  rcases receivers.eq_empty_or_nonempty with none | some
  · subst none; simp
  · obtain ⟨last, hl, longest⟩ := receivers.exists_max_image (fun r => (shown r).length) some
    have older : ∀ r ∈ receivers, shown r <+: shown last := by
      intro r hr
      rcases one_story names bad (heard r) (heard last) grown (shown r) (shown last) enough broken (from_names r hr) (from_names last hl) few
        (waits r hr) (waits last hl) many (say r hr) (say last hl) with h | h
      · exact h
      · have e : shown last = shown r := h.eq_of_length_le (longest r hr)
        rw [e]
    calc ∑ r ∈ receivers, gets r (shown r) ≤ ∑ r ∈ receivers, gets r (shown last) :=
          Finset.sum_le_sum (fun r hr => older_pages_give_no_more r _ _ (older r hr))
      _ ≤ gives (shown last) := together_no_more receivers (shown last)
      _ ≤ had := covered last hl

/-- The root is one of those who have to wait. `0` stands for the root, `booked` is the record by which it opens the giver's box, and `others` are the ledgers to which the giver gives straight.
If the box waits for the names as well, then what has gone home and what the others count on is together no more than the giver had. -/
theorem with_the_box_at_the_root (names bad others : Finset ℕ) (grown : ℕ → Record) (booked : Record) (shown : ℕ → Record) (for_the_box : Finset ℕ) (heard : ℕ → Finset ℕ)
    (had enough broken : ℕ) (few : bad.card ≤ broken) (many : names.card + broken < 2 * enough) (not_the_root : 0 ∉ others)
    (from_names : ∀ r ∈ others, heard r ⊆ names) (waits : ∀ r ∈ others, enough ≤ (heard r).card) (say : ∀ r ∈ others, ∀ l ∈ heard r, l ∉ bad → shown r <+: grown l)
    (covered : ∀ r ∈ others, gives (shown r) ≤ had)
    (box_names : for_the_box ⊆ names) (box_waits : enough ≤ for_the_box.card) (box_say : ∀ l ∈ for_the_box, l ∉ bad → booked <+: grown l) (box_covered : gives booked ≤ had) :
    gets 0 booked + ∑ r ∈ others, gets r (shown r) ≤ had := by
  have h := nobody_counts_on_too_much names bad (insert 0 others) grown (fun r => if r = 0 then booked else shown r) (fun r => if r = 0 then for_the_box else heard r)
    had enough broken few many
    (by intro r hr; by_cases e : r = 0
        · simp [e, box_names]
        · simpa [e] using from_names r ((Finset.mem_insert.mp hr).resolve_left e))
    (by intro r hr; by_cases e : r = 0
        · simp [e, box_waits]
        · simpa [e] using waits r ((Finset.mem_insert.mp hr).resolve_left e))
    (by intro r hr l hl hb; by_cases e : r = 0
        · simp only [e, ite_true] at hl ⊢; exact box_say l hl hb
        · simp only [e, ite_false] at hl ⊢; exact say r ((Finset.mem_insert.mp hr).resolve_left e) l hl hb)
    (by intro r hr; by_cases e : r = 0
        · simp [e, box_covered]
        · simpa [e] using covered r ((Finset.mem_insert.mp hr).resolve_left e))
  rw [Finset.sum_insert not_the_root] at h
  have same : ∑ r ∈ others, gets r (if r = 0 then booked else shown r) = ∑ r ∈ others, gets r (shown r) :=
    Finset.sum_congr rfl (fun r hr => by rw [ite_eq_right (fun e : r = 0 => not_the_root (e ▸ hr))])
  simp only [ite_true] at h
  omega

/-- And if the box goes by the giver's word alone, waiting for the names is no use to anybody. The giver had one coin. All four names (1 to 4) are sound, and all of them have
confirmed the page on which ledger 5 gets it. The box at the root goes by another page, on which the same coin has gone home. Together they count on two. -/
example : let page : Record := [(5, 1)]; let other_page : Record := [(0, 1)]; let had := 1
    gives page ≤ had ∧ gives other_page ≤ had ∧ (∀ l ∈ ({1, 2, 3, 4} : Finset ℕ), page <+: (fun _ => page) l) ∧ had < gets 0 other_page + gets 5 page := by
  refine ⟨by decide, by decide, fun _ _ => List.prefix_refl _, by decide⟩

/-! ### 2. A tree is the case with one name -/

/-- Everybody asks the root, nobody else, and the root tells everybody the same. That is the theorem above with one name, one confirmation, and none that is broken. -/
theorem a_tree_asks_one (root had : ℕ) (receivers : Finset ℕ) (told : Record) (shown : ℕ → Record)
    (ask : ∀ r ∈ receivers, shown r <+: told) (covered : ∀ r ∈ receivers, gives (shown r) ≤ had) : ∑ r ∈ receivers, gets r (shown r) ≤ had :=
  nobody_counts_on_too_much {root} ∅ receivers (fun _ => told) shown (fun _ => {root}) had 1 0 (by simp) (by simp)
    (fun _ _ => Finset.Subset.refl _) (fun _ _ => by simp) (fun r hr _ _ _ => ask r hr) covered

/-- With 3f + 1 names and 2f + 1 confirmations, up to f of the names can be broken (the condition `many` holds) ... -/
theorem four_names_one_broken (f : ℕ) : (3 * f + 1) + f < 2 * (2 * f + 1) := by omega

/-- ... and if up to f of them have fallen silent instead, there are still enough. With a single name there is nobody left. -/
theorem goes_on_without_one (f silent : ℕ) (h : silent ≤ f) : 2 * f + 1 ≤ (3 * f + 1) - silent := by omega

/-! ### 3. The names may change -/

section
variable {Page : Type*} (names : List Page → Finset ℕ) (confirmed : ℕ → List Page → Prop) (enough : ℕ)

/-- Which beginnings of a ledger count. The first page always does. A further one counts if enough of those have confirmed it that were named up to the page before it.
(`names p` are the ones that are named once the ledger has come as far as `p`, so a page can name others for the pages after it.) -/
inductive Counts : List Page → Prop
  | start : Counts []
  | next (p : List Page) (b : Page) (heard : Finset ℕ) (before : Counts p) (named : heard ⊆ names p) (waits : enough ≤ heard.card)
      (say : ∀ l ∈ heard, confirmed l (p ++ [b])) : Counts (p ++ [b])

theorem each_page_was_confirmed (q : List Page) (h : Counts names confirmed enough q) : ∀ p c, p ++ [c] <+: q →
    ∃ heard : Finset ℕ, heard ⊆ names p ∧ enough ≤ heard.card ∧ ∀ l ∈ heard, confirmed l (p ++ [c]) := by
  induction h with
  | start => intro p c hp; simp at hp
  | next p' b heard _ named waits say ih =>
    intro p c hp
    rcases List.prefix_concat_iff.mp hp with e | e
    · have e1 := List.append_inj' e rfl
      obtain ⟨rfl, e2⟩ := e1
      have : c = b := by simpa using e2
      subst this
      exact ⟨heard, named, waits, say⟩
    · exact ih p c e

/-- Everybody still goes by one story, whoever is named when. All it takes is that at each page that counts, no more than `broken` of those that are named there are broken
(and there are few enough names for that). A sound one only ever confirms the beginnings of one story, `grown l`. -/
theorem the_names_may_change (bad : Finset ℕ) (grown : ℕ → List Page) (broken : ℕ) (sound : ∀ l, l ∉ bad → ∀ p, confirmed l p → p <+: grown l)
    (few : ∀ p, Counts names confirmed enough p → (bad ∩ names p).card ≤ broken) (many : ∀ p, Counts names confirmed enough p → (names p).card + broken < 2 * enough)
    (p : List Page) (hp : Counts names confirmed enough p) : ∀ q, Counts names confirmed enough q → p <+: q ∨ q <+: p := by
  induction hp with
  | start => intro q _; exact Or.inl (List.nil_prefix)
  | next p b heard before named waits say ih =>
    intro q hq
    rcases ih q hq with h | h
    · obtain ⟨rest, rfl⟩ := h
      cases rest with
      | nil => right; simp
      | cons c rest =>
        have hc : p ++ [c] <+: p ++ c :: rest := ⟨rest, by simp⟩
        obtain ⟨heard', named', waits', say'⟩ := each_page_was_confirmed names confirmed enough _ hq p c hc
        have both : (heard ∪ heard').card + (heard ∩ heard').card = heard.card + heard'.card := Finset.card_union_add_card_inter heard heard'
        have inAll : (heard ∪ heard').card ≤ (names p).card := Finset.card_le_card (Finset.union_subset named named')
        have m := many p before; have f := few p before
        have more : (bad ∩ names p).card < (heard ∩ heard').card := by omega
        obtain ⟨l, hl, notbad⟩ := Finset.exists_mem_notMem_of_card_lt_card more
        rw [Finset.mem_inter] at hl
        have good : l ∉ bad := fun hb => notbad (Finset.mem_inter.mpr ⟨hb, named hl.1⟩)
        have one := List.prefix_or_prefix_of_prefix (sound l good _ (say l hl.1)) (sound l good _ (say' l hl.2))
        have eq : p ++ [b] = p ++ [c] := by
          rcases one with h | h
          · exact h.eq_of_length (by simp)
          · exact (h.eq_of_length (by simp)).symm
        left; rw [eq]; exact hc
    · right; exact h.trans (List.prefix_append p [b])
end

/-! ### 4. How long is the wait? -/

/-- `way a b` is how long light takes. The word of a name `u` reaches the receiver at most twice the way from the giver to `u` later than the giver's own.
How many ledgers there are doesn't matter, nor how far away the receiver is. -/
theorem the_wait (way : ℕ → ℕ → ℕ) (back : ∀ a b, way a b = way b a) (detour : ∀ a b c, way a c ≤ way a b + way b c) (giver u receiver : ℕ) :
    way giver u + way u receiver ≤ way giver receiver + 2 * way giver u := by
  have h := detour u giver receiver
  have := back u giver
  omega

/-! ### 5. Coins that leave the root for good, and new ones -/

/-- A world takes `x` of the coins in its box home for good: they are crossed off at the root, and from then on they are its own. `outside` is what lies
outside its box, and `own` what it has taken home before. The sum stays. (So a cap that held before holds after it, over all ledgers together.) -/
theorem taking_home_keeps_the_sum (outside box own x : ℕ) (h : x ≤ box) : outside + (box - x) + (own + x) = outside + box + own := by omega

/-- And the coins that are still to come can be shared out in advance, like any others. If the shares come to no more than what is still to come, and each
ledger makes no more than its share, the cap holds without anybody who counts. (So it is not the cap that takes one place for the new coins.) -/
theorem shares_of_what_is_still_to_come (ledgers : Finset ℕ) (out still cap : ℕ) (share made : ℕ → ℕ) (whole : out + still ≤ cap)
    (agreed : ∑ i ∈ ledgers, share i ≤ still) (each : ∀ i ∈ ledgers, made i ≤ share i) : out + ∑ i ∈ ledgers, made i ≤ cap := by
  have := Finset.sum_le_sum each
  omega

end Witnesses

#print axioms Witnesses.one_story
#print axioms Witnesses.nobody_counts_on_too_much
#print axioms Witnesses.with_the_box_at_the_root
#print axioms Witnesses.a_tree_asks_one
#print axioms Witnesses.the_names_may_change
#print axioms Witnesses.the_wait
#print axioms Witnesses.shares_of_what_is_still_to_come
