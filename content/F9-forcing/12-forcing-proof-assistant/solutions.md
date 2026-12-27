---
title: Solutions
---

## Check yourself

::: answer chk:fpax-opening
1. No. The file is correct. It proves that CH cannot be derived without axioms, so that CH is not a truth of pure logic. This is true and says nothing about ZFC. A person must read the definition of `ZFC`.
2. There are infinitely many axioms of separation and of replacement. The file must define the set of axioms by a rule that takes a formula and gives an axiom.
3. No. The theorem says that ZFC does not prove it, if ZFC is consistent. The type theory of Lean is stronger than ZFC.
:::

::: answer chk:fpax-sets
1. There are $2 \cdot 2 = 4$ trees, since each of the two branches is one of two trees. They give three sets: $\{0\}$, $\{\{0\}\}$ and, twice, $\{0, \{0\}\}$.
2. No. The tree with two empty branches and the tree with one empty branch are the same set $\{0\}$, and they have different numbers of branches.
3. The tree of the power set of $(x_i)_{i : \alpha}$ has the index type `Set α`. The definition of a tree over $\mathcal{U}$ wants an index type in $\mathcal{U}$.
:::

::: answer chk:fpax-syntax
1. From the outside: $\exists\, \forall\, \neg\, 1 \in 0$. From the inside: $\exists\, \forall\, \neg\, 0 \in 1$.
2. Formulas of ZFC are finite texts. With infinite lists one formula could say "all axioms of ZFC", and there would be uncountably many formulas. The compactness theorem would fail.
3. We could derive $\forall x\, x \in x$ from $\{x \in x\}$. The hypothesis speaks about one element, and the conclusion about all of them. A structure in which one element is in itself and another one is not shows that this is wrong.
4. The line `ax`, with $\Gamma = \{\varphi\}$. Here is the full text. It also has the soundness theorem of Section 12.5, for each structure `BModel` whose equality and membership have values in a complete Boolean algebra. The last theorem says: if all of $T$ has the value $1$ and $\varphi$ has not, then $\varphi$ cannot be derived from $T$.

```lean
import Mathlib.Data.Fin.VecNotation
import Mathlib.Order.CompleteBooleanAlgebra

inductive Fml : ℕ → Type
  | fls {n} : Fml n
  | mem {n} (i j : Fin n) : Fml n
  | eq {n} (i j : Fin n) : Fml n
  | imp {n} (φ ψ : Fml n) : Fml n
  | all {n} (φ : Fml (n + 1)) : Fml n

namespace Fml

def neg {n} (φ : Fml n) : Fml n := imp φ fls

def map : {n m : ℕ} → (Fin n → Fin m) → Fml n → Fml m
  | _, _, _, fls => fls
  | _, _, f, mem i j => mem (f i) (f j)
  | _, _, f, eq i j => eq (f i) (f j)
  | _, _, f, imp φ ψ => imp (φ.map f) (ψ.map f)
  | _, _, f, all φ => all (φ.map (Fin.cons 0 fun i => (f i).succ))

/-- The variable 0 becomes `i`, and each variable `k + 1` becomes `k`. -/
def inst {n} (φ : Fml (n + 1)) (i : Fin n) : Fml n := φ.map (Fin.cons i id)

end Fml

open Fml

inductive Prf : {n : ℕ} → Set (Fml n) → Fml n → Prop
  | ax {n} {Γ : Set (Fml n)} {φ} : φ ∈ Γ → Prf Γ φ
  | impI {n} {Γ : Set (Fml n)} {φ ψ} : Prf (insert φ Γ) ψ → Prf Γ (imp φ ψ)
  | impE {n} {Γ : Set (Fml n)} {φ ψ} : Prf Γ (imp φ ψ) → Prf Γ φ → Prf Γ ψ
  | raa {n} {Γ : Set (Fml n)} {φ} : Prf (insert (neg φ) Γ) fls → Prf Γ φ
  | allI {n} {Γ : Set (Fml n)} {φ} : Prf (map Fin.succ '' Γ) φ → Prf Γ (all φ)
  | allE {n} {Γ : Set (Fml n)} {φ} (i) : Prf Γ (all φ) → Prf Γ (inst φ i)
  | eqI {n} {Γ : Set (Fml n)} (i) : Prf Γ (eq i i)
  | eqE {n} {Γ : Set (Fml n)} {i j} (φ) :
      Prf Γ (eq i j) → Prf Γ (inst φ i) → Prf Γ (inst φ j)

def Independent (T : Set (Fml 0)) (φ : Fml 0) : Prop :=
  ¬ Prf T φ ∧ ¬ Prf T (neg φ)

/-- If no set is a member of itself, then no set contains all sets. -/
theorem no_universal_set :
    Prf (n := 0) {all (neg (mem 0 0))} (all (neg (all (mem 0 1)))) :=
  .allI (.impI (.impE
    (.allE (φ := neg (mem 0 0)) 0 (.ax (.inr ⟨_, rfl, rfl⟩)))
    (.allE (φ := mem 0 1) 0 (.ax (.inl rfl)))))

/-- A structure whose equality and membership have values in `B`. -/
structure BModel (B : Type*) [CompleteBooleanAlgebra B] where
  M : Type*
  E : M → M → B
  R : M → M → B
  refl : ∀ x, E x x = ⊤
  symm : ∀ x y, E x y ≤ E y x
  trans : ∀ x y z, E x y ⊓ E y z ≤ E x z
  left : ∀ x y z, E x y ⊓ R x z ≤ R y z
  right : ∀ x y z, E x y ⊓ R z x ≤ R z y

namespace BModel

variable {B : Type*} [CompleteBooleanAlgebra B] (V : BModel B)

def val : {n : ℕ} → Fml n → (Fin n → V.M) → B
  | _, fls, _ => ⊥
  | _, mem i j, v => V.R (v i) (v j)
  | _, eq i j, v => V.E (v i) (v j)
  | _, imp φ ψ, v => val φ v ⇨ val ψ v
  | _, all φ, v => ⨅ x, val φ (Fin.cons x v)

theorem val_map {n} (φ : Fml n) : ∀ {m} (f : Fin n → Fin m) (v : Fin m → V.M),
    V.val (φ.map f) v = V.val φ (v ∘ f) := by
  induction φ with
  | fls | mem | eq => intros; rfl
  | imp φ ψ h₁ h₂ => intro m f v; simp only [Fml.map, val, h₁, h₂]
  | all φ h =>
    intro m f v
    simp only [Fml.map, val, h]
    refine iInf_congr fun x => congrArg _ (funext fun i => ?_)
    refine Fin.cases rfl (fun i => rfl) i

theorem val_inst {n} (φ : Fml (n + 1)) (i : Fin n) (v : Fin n → V.M) :
    V.val (inst φ i) v = V.val φ (Fin.cons (v i) v) := by
  rw [inst, val_map]
  exact congrArg _ (funext fun k => Fin.cases rfl (fun _ => rfl) k)

theorem val_congr {n} (φ : Fml n) : ∀ (b : B) (v w : Fin n → V.M),
    (∀ i, b ≤ V.E (v i) (w i)) → b ≤ V.val φ v → b ≤ V.val φ w := by
  induction φ with
  | fls => exact fun _ _ _ _ h => h
  | mem i j =>
    intro b v w h hv
    exact (le_inf (h j) ((le_inf (h i) hv).trans (V.left _ _ _))).trans (V.right _ _ _)
  | eq i j =>
    intro b v w h hv
    exact (le_inf ((le_inf ((h i).trans (V.symm _ _)) hv).trans (V.trans _ _ _)) (h j)).trans
      (V.trans _ _ _)
  | imp φ ψ h₁ h₂ =>
    intro b v w h hv
    refine le_himp_iff.2 (h₂ _ v w (fun i => inf_le_left.trans (h i)) ?_)
    have := h₁ (b ⊓ V.val φ w) w v
      (fun i => inf_le_left.trans ((h i).trans (V.symm _ _))) inf_le_right
    exact (le_inf (inf_le_left.trans hv) this).trans himp_inf_le
  | all φ ih =>
    intro b v w h hv
    refine le_iInf fun x => ih b (Fin.cons x v) (Fin.cons x w) (fun i => ?_)
      (hv.trans (iInf_le _ x))
    exact Fin.cases (le_top.trans (V.refl x).ge) h i

theorem soundness {n} {Γ : Set (Fml n)} {φ} (h : Prf Γ φ) : ∀ (b : B) (v : Fin n → V.M),
    (∀ ψ ∈ Γ, b ≤ V.val ψ v) → b ≤ V.val φ v := by
  induction h with
  | ax h => exact fun b v H => H _ h
  | impI _ ih =>
    intro b v H
    refine le_himp_iff.2 (ih _ v fun ψ hψ => ?_)
    rcases hψ with rfl | hψ
    · exact inf_le_right
    · exact inf_le_left.trans (H ψ hψ)
  | impE _ _ h₁ h₂ =>
    exact fun b v H => (le_inf (h₁ b v H) (h₂ b v H)).trans himp_inf_le
  | @raa n Γ φ _ ih =>
    intro b v H
    have := ih (b ⊓ (V.val φ v)ᶜ) v fun ψ hψ => ?_
    · exact (disjoint_compl_right_iff.1 (disjoint_iff_inf_le.2 this))
    · rcases hψ with rfl | hψ
      · exact inf_le_right.trans (himp_bot _).ge
      · exact inf_le_left.trans (H ψ hψ)
  | allI _ ih =>
    intro b v H
    refine le_iInf fun x => ih b (Fin.cons x v) ?_
    rintro _ ⟨ψ, hψ, rfl⟩
    rw [val_map]
    exact H ψ hψ
  | allE i _ ih =>
    intro b v H
    rw [val_inst]
    exact (ih b v H).trans (iInf_le _ (v i))
  | eqI i => exact fun b v _ => le_top.trans (V.refl _).ge
  | @eqE n Γ i j φ _ _ h₁ h₂ =>
    intro b v H
    have := h₂ b v H
    rw [val_inst] at this ⊢
    refine V.val_congr φ b _ _ (fun k => ?_) this
    exact Fin.cases (h₁ b v H) (fun k => le_top.trans (V.refl _).ge) k

theorem independent {T : Set (Fml 0)} {φ : Fml 0} (hT : ∀ ψ ∈ T, V.val ψ ![] = ⊤)
    (h : V.val φ ![] ≠ ⊤) : ¬ Prf T φ := fun p =>
  h (top_le_iff.1 (V.soundness p ⊤ _ fun ψ hψ => (hT ψ hψ).ge))

end BModel
```
:::

::: answer chk:fpax-boolean
1. $\lVert \emptyset \in \sigma \rVert = a \wedge \lVert \emptyset = \emptyset \rVert = a$. For the second value, $\lVert \check{1} \subseteq \tau \rVert = \lVert \emptyset \in \tau \rVert = 1$. Further, $\lVert \tau \subseteq \check{1} \rVert = (1 \Rightarrow 1) \wedge (b \Rightarrow \lVert \check{1} \in \check{1} \rVert) = (b \Rightarrow 0) = a$. So $\lVert \tau = \check{1} \rVert = a$.
2. $\rho = \{(\emptyset, 0)\}$. The entry has the value $0$, so it says nothing.
3. An entry with the value $0$ does not count. So a name stands for the set of all sets of its entries with the value $1$, by recursion. The names are the trees of Section 12.2 with some useless branches.
4. In the second half we exchange $\sigma$ and $\rho$. Then the first name of the smaller triple comes from $\rho$, and its level need not be smaller than the level of $\sigma$. The largest of the three levels becomes smaller in both halves.
:::

::: answer chk:fpax-bvm-zfc
1. The rule raa: from $z \wedge \neg v = 0$ we concluded $z \le v$, and this needs $\neg \neg v = v$. For an algebra without this law, for example the open sets of a space, the other rules stay sound. We lose the proofs by contradiction, and get a model of intuitionistic logic.
2. They are $\{(\emptyset, v)\}$ for $v = 0, a, b, 1$. The value of $\chi \subseteq \sigma$ is $v \Rightarrow a$. It is $1$ for $v = 0$ and $v = a$.
3. There is a definite least ordinal, but there can be many names of this level with the value $v$, even infinitely many. We need no choice between them, since we take all names up to a level.
4. The corollary begins with "if ZFC is consistent". ZFC proves $\lVert \bot \rVert = 0 \ne 1$, also if ZFC is inconsistent, because then it proves everything. For $\varphi = \bot$ the corollary says only: if ZFC is consistent, then ZFC does not prove $\bot$.
:::

::: answer chk:fpax-cohen
1. The step "there is an $n$ such that $(\alpha, n)$ and $(\beta, n)$ are not in $\operatorname{dom}(p)$" fails. The set of tables whose rows $\alpha$ and $\beta$ agree is open, closed and nonempty, so $\lVert c_\alpha = c_\beta \rVert \ne 0$. This must be so, since the set $5$ has only $32$ subsets.
2. The value is $U_{\alpha, 0} \cup U_{\beta, 0}$. This set is open and closed, so it is the join. A table with $x(\alpha, 0) = 0$ and $x(\beta, 0) = 1$ is in it.
3. $2^{\aleph_0} \ge \aleph_5$ has the value $1$. Take a one-to-one function $h: \omega_5 \to \mathcal{P}(\omega)$ in $\mathbf{V}$. By @lem:fpax-check, $\check{h}$ is one-to-one with the value $1$, and its values are subsets of $\check{\omega}$. All cardinals of $\mathbf{V}$ keep the value $1$.
4. @lem:fpax-ccc fails: the $\omega_1$ conditions $\{(0, \alpha)\}$ are pairwise incompatible. The generic function maps $\omega$ onto $\omega_1$, because for each $\alpha < \omega_1$ the conditions with $\alpha$ in the range are dense. So the value of "$\check{\omega}_1$ is countable" is $1$.
:::

::: answer chk:fpax-ctm
1. $\neg$CH speaks about $\omega_2$. The proof needs that $\aleph_1$ and $\aleph_2$ exist in $M$ and in $M[G]$, and that in $M$ a countable union of countable sets is countable. All this uses order types.
2. The Boolean values are computed over the full type of sets. It satisfies replacement for all functions, so the program never asks for a single instance.
3. In the lower road. In the upper road there is $\omega_2$, which is that of $\mathbf{V}$, and its name $\check{\omega}_2$. The sentence "$\check{\omega}_2$ is the second uncountable cardinal" has the value $1$.
:::

::: answer chk:fpax-library
1. From $p$ go to $d \in D$ with $d \le p$, and then from $d$ to $e \in E$ with $e \le d$. Since $D$ is open, $e \in D$.

```lean
theorem IsDense.inter {P : Type*} [Preorder P] {D E : Set P} (hD : IsDense D) (hE : IsDense E)
    (open' : ∀ p ∈ D, ∀ q ≤ p, q ∈ D) : IsDense (D ∩ E) := fun p =>
  let ⟨d, hd, hdp⟩ := hD p
  let ⟨e, he, hed⟩ := hE d
  ⟨e, ⟨open' d hd e hed, he⟩, hed.trans hdp⟩
```

2. The domain of $p$ is finite and $I$ is infinite. So there is an $i$ outside of the domain. Add the pair $(i, j)$ with $j \ne g(i)$. The second theorem below puts this together with `exists_generic`: for a countable $I$ there is a function $g$ from $I$ to $J$ whose finite pieces are the conditions of a filter.

```lean
namespace Fn

variable {I J : Type*}

open Classical in
theorem dense_differs [Infinite I] [Nontrivial J] (g : I → J) :
    IsDense {p : Fn I J | ∃ i j, (i, j) ∈ p.graph ∧ j ≠ g i} := by
  intro p
  obtain ⟨i, hi⟩ := Infinite.exists_notMem_finset (p.graph.image Prod.fst)
  obtain ⟨j, hj⟩ := exists_ne (g i)
  exact ⟨p.add i j fun k hk => hi (Finset.mem_image_of_mem Prod.fst hk),
    ⟨i, j, mem_add .., hj⟩, add_le ..⟩

theorem exists_generic_function [Countable I] [Nonempty J] (p : Fn I J) :
    ∃ g : I → J, ∃ G : Set (Fn I J), IsFilter G ∧ p ∈ G ∧
      ∀ i j, g i = j ↔ ∃ q ∈ G, (i, j) ∈ q.graph := by
  obtain ⟨G, hG, hp, h⟩ := exists_generic p _ (dense_dom (J := J))
  choose d hd hdG using h
  choose g hg using hd
  refine ⟨g, G, hG, hp, fun i j => ⟨?_, ?_⟩⟩
  · rintro rfl
    exact ⟨d i, hdG i, hg i⟩
  · rintro ⟨q, hq, hj⟩
    obtain ⟨s, -, hs, hs'⟩ := hG.common _ (hdG i) q hq
    exact s.func i _ _ (hs (hg i)) (hs' hj)

end Fn
```

3. First the proof of the Δ-system lemma.

```lean
theorem delta_system_card {α : Type*} [DecidableEq α] (n : ℕ) :
    ∀ F : Set (Finset α), ¬ F.Countable → (∀ A ∈ F, A.card = n) →
      ∃ R, ∃ D ⊆ F, ¬ D.Countable ∧ ∀ A ∈ D, ∀ B ∈ D, A ≠ B → A ∩ B = R := by
  induction n with
  | zero =>
    intro F hF hn
    exact absurd ((Set.countable_singleton ∅).mono fun A hA =>
      Finset.card_eq_zero.1 (hn A hA)) hF
  | succ n ih =>
    intro F hF hn
    by_cases h : ∃ x, ¬ {A ∈ F | x ∈ A}.Countable
    · -- Case 1: one point `x` is in uncountably many members.
      obtain ⟨x, hx⟩ := h
      have inj : Set.InjOn (fun A => A.erase x) {A ∈ F | x ∈ A} := fun A hA B hB e => by
        rw [← Finset.insert_erase hA.2, ← Finset.insert_erase hB.2]
        exact congrArg (insert x) e
      obtain ⟨R, D, hD, hDu, hR⟩ := ih ((fun A => A.erase x) '' {A ∈ F | x ∈ A})
        (fun hc => hx (Set.countable_of_injective_of_countable_image inj hc))
        (by rintro _ ⟨A, hA, rfl⟩; simp [Finset.card_erase_of_mem hA.2, hn A hA.1])
      have back : ∀ B ∈ D, x ∉ B ∧ insert x B ∈ F := fun B hB => by
        obtain ⟨A, hA, rfl⟩ := hD hB
        exact ⟨Finset.notMem_erase x A, by simpa [Finset.insert_erase hA.2] using hA.1⟩
      refine ⟨insert x R, insert x '' D, ?_, fun hc => hDu ?_, ?_⟩
      · rintro _ ⟨B, hB, rfl⟩
        exact (back B hB).2
      · refine Set.countable_of_injective_of_countable_image (fun A hA B hB e => ?_) hc
        rw [← Finset.erase_insert (back A hA).1, ← Finset.erase_insert (back B hB).1]
        exact congrArg (fun C => C.erase x) e
      · rintro _ ⟨A, hA, rfl⟩ _ ⟨B, hB, rfl⟩ hAB
        rw [← Finset.insert_inter_distrib, hR A hA B hB fun e => hAB (e ▸ rfl)]
    · -- Case 2: each point is in countably many members. Take a maximal disjoint family.
      have h : ∀ x, {A ∈ F | x ∈ A}.Countable := fun x => not_not.1 fun hx => h ⟨x, hx⟩
      obtain ⟨D, hD⟩ := zorn_subset {D | D ⊆ F ∧ D.PairwiseDisjoint id} fun c hc hch =>
        ⟨⋃₀ c, ⟨Set.sUnion_subset fun s hs => (hc hs).1,
          (Set.pairwiseDisjoint_sUnion hch.directedOn).2 fun s hs => (hc hs).2⟩,
          fun s => Set.subset_sUnion_of_mem⟩
      refine ⟨∅, D, hD.prop.1, fun hDc => ?_, fun A hA B hB hAB =>
        Finset.disjoint_iff_inter_eq_empty.1 (hD.prop.2 hA hB hAB)⟩
      have hU : (⋃ A ∈ D, ⋃ x ∈ A, {B ∈ F | x ∈ B}).Countable :=
        hDc.biUnion fun A _ => A.countable_toSet.biUnion fun x _ => h x
      obtain ⟨A, hA, hAU⟩ := Set.not_subset.1 fun hs => hF (hU.mono hs)
      have disj : ∀ B ∈ D, ∀ x ∈ B, x ∉ A := fun B hB x hxB hxA =>
        hAU (Set.mem_biUnion hB (Set.mem_biUnion hxB ⟨hA, hxA⟩))
      have hAD : A ∈ D := hD.le_of_ge ⟨Set.insert_subset hA hD.prop.1,
        hD.prop.2.insert fun B hB _ => Finset.disjoint_right.2 (disj B hB)⟩
        (Set.subset_insert A D) (Set.mem_insert A D)
      obtain ⟨x, hx⟩ := Finset.card_pos.1 (by rw [hn A hA]; exact n.succ_pos)
      exact disj A hAD x hx hx

theorem delta_system {α : Type*} [DecidableEq α] (F : Set (Finset α)) (hF : ¬ F.Countable) :
    ∃ R, ∃ D ⊆ F, ¬ D.Countable ∧ ∀ A ∈ D, ∀ B ∈ D, A ≠ B → A ∩ B = R := by
  obtain ⟨n, hn⟩ : ∃ n : ℕ, ¬ {A ∈ F | A.card = n}.Countable := by
    by_contra! h
    exact hF ((Set.countable_iUnion h).mono fun A hA =>
      (Set.mem_iUnion (s := fun n => {A ∈ F | A.card = n})).2 ⟨A.card, hA, rfl⟩)
  obtain ⟨R, D, hD, h⟩ := delta_system_card n {A ∈ F | A.card = n} hn fun A hA => hA.2
  exact ⟨R, D, fun A hA => (hD hA).1, h⟩
```

An uncountable set $D$ is infinite, so it has three different members. All intersections are the root.

```lean
example {α : Type*} [DecidableEq α] (F : Set (Finset α)) (hF : ¬ F.Countable) :
    ∃ A ∈ F, ∃ B ∈ F, ∃ C ∈ F, A ≠ B ∧ A ≠ C ∧ B ≠ C ∧ A ∩ B = A ∩ C := by
  obtain ⟨R, D, hD, hc, h⟩ := delta_system F hF
  have hinf : D.Infinite := fun hf => hc hf.countable
  obtain ⟨t, ht, h3⟩ := hinf.exists_subset_card_eq 3
  obtain ⟨A, B, C, hAB, hAC, hBC, rfl⟩ := Finset.card_eq_three.1 h3
  have hA := ht (show A ∈ _ by simp)
  have hB := ht (show B ∈ _ by simp)
  have hC := ht (show C ∈ _ by simp)
  exact ⟨A, hD hA, B, hD hB, C, hD hC, hAB, hAC, hBC, by rw [h A hA B hB hAB, h A hA C hC hAC]⟩
```

4. First the proof that `same` is right. Two names have the same value if each entry that counts on one side has a partner on the other side.

```lean
theorem Name.same_iff {P : Type} (G : P → Bool) :
    ∀ σ τ : Name P, σ.same G τ ↔ σ.value G = τ.value G
  | mk _ s p, mk _ t q => by
    simp only [same, value, decide_eq_true_eq, same_iff G (s _) (t _)]
    constructor
    · rintro ⟨h₁, h₂⟩
      ext z
      simp only [ZFSet.mem_range, Subtype.exists]
      constructor
      · rintro ⟨i, hi, rfl⟩
        obtain ⟨j, hj, e⟩ := h₁ i hi
        exact ⟨j, hj, e.symm⟩
      · rintro ⟨j, hj, rfl⟩
        obtain ⟨i, hi, e⟩ := h₂ j hj
        exact ⟨i, hi, e⟩
    · intro h
      simp only [ZFSet.ext_iff, ZFSet.mem_range, Subtype.exists] at h
      refine ⟨fun i hi => ?_, fun j hj => ?_⟩
      · obtain ⟨j, hj, e⟩ := (h _).1 ⟨i, hi, fun _ => .rfl⟩
        exact ⟨j, hj, ZFSet.ext fun z => (e z).symm⟩
      · obtain ⟨i, hi, e⟩ := (h _).2 ⟨j, hj, fun _ => .rfl⟩
        exact ⟨i, hi, ZFSet.ext e⟩
```

The name $\sigma$ is in $\tau$ if some entry of $\tau$ with its condition in `G` has the same value as $\sigma$.

```lean
def Name.isIn {P : Type} (G : P → Bool) (σ : Name P) : Name P → Bool
  | mk _ t q => decide (∃ j, G (q j) ∧ σ.same G (t j))

theorem Name.isIn_iff {P : Type} (G : P → Bool) (σ : Name P) :
    ∀ τ : Name P, σ.isIn G τ ↔ σ.value G ∈ τ.value G
  | mk _ t q => by
    simp only [isIn, value, same_iff, decide_eq_true_eq, ZFSet.mem_range, Subtype.exists]
    exact ⟨fun ⟨j, hj, e⟩ => ⟨j, hj, e.symm⟩, fun ⟨j, hj, e⟩ => ⟨j, hj, e.symm⟩⟩

end Forcing
```
:::

::: answer chk:fpax-open
1. Nothing. The hypothesis `h` is the conclusion. The kernel accepts it, since "if A, then A" is true.
2. This is open to your choice. For GCH in $\mathbf{L}$ one needs the condensation lemma, and before it the satisfaction relation for the levels $L_\alpha$ as a set function. For Scott's theorem one needs the ultrapower of a class, with Łoś's theorem as a schema.
:::

## Exercises

::: solution exr:fpax-tree-three
The branches of the tree of $n$ are the trees of $0, 1, \dots, n - 1$. For $n = 3$ the numbers of points are $1$, $2$, $4$ for the three branches, and with the root there are $8$. In general there are $2^n$ points. By induction, the number is $1 + 2^0 + 2^1 + \cdots + 2^{n-1} = 2^n$.
:::

::: solution exr:fpax-tree-one
Let $e$ be the tree with no branch. Take the index type `Unit`, with one element and the branch $e$, and the index type $\mathbb{N}$ with all branches $e$. Each branch of the first tree is equal as a set to the branch $0$ of the second one. Each branch of the second tree is equal as a set to the only branch of the first one. In both cases we compare $e$ with $e$, and there both conditions are empty.
:::

::: solution exr:fpax-reflexive
$\lVert \emptyset \in \rho \rVert = (a \wedge 1) \vee (b \wedge \lVert \emptyset = \check{1} \rVert) = a \vee (b \wedge 0) = a$, and $\lVert \check{1} \in \rho \rVert = (a \wedge 0) \vee (b \wedge 1) = b$. So $\lVert \rho \subseteq \rho \rVert = (a \Rightarrow a) \wedge (b \Rightarrow b) = 1$.

For all names this is part 1 of @prop:fpax-bvm-equality. Here is the proof in Lean, for the type `BSet` of Section 12.4.

```lean
namespace BSet

variable {B : Type u} [CompleteBooleanAlgebra B]

theorem eq_refl : ∀ x : BSet B, x.eq x = ⊤
  | mk _ s p => by
    have h i : p i ≤ p i ⊓ (s i).eq (s i) := by rw [eq_refl (s i), inf_top_eq]
    refine top_le_iff.1 (le_inf (le_iInf fun i => ?_) (le_iInf fun i => ?_)) <;>
      exact le_himp_iff.2 (inf_le_right.trans ((h i).trans (le_iSup_of_le i le_rfl)))

end BSet
```
:::

::: solution exr:fpax-pairing-data
From the inside the variables $w, z, y, x$ are $0, 1, 2, 3$. So the axiom is $\forall\, \forall\, \exists\, \forall\, (0 \in 1 \leftrightarrow 0 = 3 \vee 0 = 2)$. Without $\exists$ it is $\forall\, \forall\, \neg \forall\, \neg \forall\, (0 \in 1 \leftrightarrow 0 = 3 \vee 0 = 2)$. There are four quantifiers. The sign $\neg$ binds no variable, so the numbers stay the same.
:::

::: solution exr:fpax-tree-ext
First, each tree is equal to itself as a set, by induction on the tree: for the branch $x_i$ choose the branch $x_i$. So each branch $x_i$ is an element of $x$.

Let $x = (x_i)_{i : \alpha}$ and $y = (y_j)_{j : \beta}$ have the same elements. For $i : \alpha$ the tree $x_i$ is an element of $x$, so it is an element of $y$. This says that there is a $j$ such that $x_i$ and $y_j$ are equal as sets. In the same way we find an $i$ for each $j$. These are the two conditions of @def:fpax-pset.
:::

::: solution exr:fpax-three-atoms
We have $\lVert \sigma = \emptyset \rVert = (\{1\} \Rightarrow 0) = \{2, 3\}$ and $\lVert \sigma = \sigma \rVert = \{1, 2, 3\}$. So
$$ \lVert \sigma \in \tau \rVert = (\{1, 2\} \cap \{2, 3\}) \cup \{2, 3\} = \{2, 3\}, \qquad \lVert \emptyset \in \tau \rVert = \{1, 2\} \cup (\{2, 3\} \cap \{2, 3\}) = \{1, 2, 3\} . $$
In the world $1$ we have $\sigma = \{\emptyset\}$ and $\tau = \{\emptyset\}$, so $\sigma \notin \tau$. In the world $2$ we have $\sigma = \emptyset$, and $\emptyset$ is in $\tau$ by both entries. In the world $3$ we have $\sigma = \emptyset$ and $\tau = \{\sigma\} = \{\emptyset\}$. So $\emptyset \in \tau$ in all worlds, and $\sigma \in \tau$ in the worlds $2$ and $3$.
:::

::: solution exr:fpax-eight-names
The law for joins gives $\lVert \emptyset \in \sigma_T \rVert = \bar{T}$. So $\lVert \sigma_S \subseteq \sigma_T \rVert = \bigwedge_{s \in S} (s \Rightarrow \bar{T}) = (\bar{S} \Rightarrow \bar{T})$, and the formula follows.

Part 1: $x \Rightarrow x$ is $1$. Part 2: the formula is symmetric. Part 3: let $z$ be the meet of the values for $S, T$ and for $T, R$. By @eq:fpax-implies, $z \wedge \bar{S} \le \bar{T}$ and $z \wedge \bar{T} \le \bar{R}$. So $z \wedge \bar{S} \le \bar{R}$, and in the same way $z \wedge \bar{R} \le \bar{S}$.

The value is $1$ exactly for $\bar{S} = \bar{T}$. The join is $0$ for $\emptyset$, $a$ for $\{a\}$, $b$ for $\{b\}$, and $1$ for the other five sets. So there are $1 + 1 + 1 + 25 = 28$ pairs.
:::

::: solution exr:fpax-bounded
The formula $\forall x \in \sigma\ \varphi(x)$ is $\neg \exists x \in \sigma\ \neg \varphi(x)$. So its value is
$$ \neg \bigvee_{(\pi, a) \in \sigma} a \wedge \neg \lVert \varphi(\pi) \rVert = \bigwedge_{(\pi, a) \in \sigma} \neg a \vee \lVert \varphi(\pi) \rVert . $$
For the example, $\lVert \emptyset \in \sigma \rVert = a$ and $\lVert \check{1} \in \sigma \rVert = a \wedge \lVert \check{1} = \emptyset \rVert = 0$. So the value is $(1 \Rightarrow a) \wedge (b \Rightarrow 0) = a$. In the world $a$ both names are $\{\emptyset\}$, and in the world $b$ the set $\tau$ is not a subset of $\sigma = \emptyset$.
:::

::: solution exr:fpax-supremum
From the proof of @thm:fpos-completion we know three facts. If $q \le p$, then $e(q) \le e(p)$. We have $p \perp q$ if and only if $e(p) \wedge e(q) = 0$. Each $c \in \mathbb{B}$ is the join of all $e(p) \le c$. So for $c \ne 0$ there is a $p$ with $e(p) \le c$. If moreover $c \le e(p')$, then $p$ and $p'$ are compatible, and there is an $r \le p, p'$ with $e(r) \le c$. We call this (∗).

*Claim 1.* Suppose $e(p) \le \bigvee S$, and let $q \le p$. Then $0 \ne e(q) = \bigvee_{s \in S} e(q) \wedge s$. So some $e(q) \wedge s \ne 0$, and (∗) gives an $r \le q$ with $e(r) \le s$. Conversely, let the set be dense below $p$, and suppose $c = e(p) \wedge \neg \bigvee S \ne 0$. By (∗) there is an $r \le p$ with $e(r) \le c$. Some $q \le r$ has $e(q) \le s \le \bigvee S$. But $e(q) \le e(r) \le \neg \bigvee S$, a contradiction.

*Claim 2.* If $e(p) \le (v \Rightarrow w)$, $q \le p$ and $e(q) \le v$, then $e(q) \le e(p) \wedge v \le w$. Conversely, suppose $c = e(p) \wedge v \wedge \neg w \ne 0$. By (∗) there is a $q \le p$ with $e(q) \le c$. So $e(q) \le v$, and the hypothesis gives $e(q) \le w$. But $e(q) \le \neg w$, a contradiction.

*Part 1 for $\in$ and $=$.* We use the induction of @def:fnam-star. The value of $\pi^e \in \tau^e$ is the join of the $e(r) \wedge \lVert \pi^e = \rho^e \rVert$ with $(\rho, r) \in \tau$. By claim 1 and the hypothesis, $e(p)$ is below it if and only if the set of all $q$ with $e(q) \le e(r)$ and $q \Vdash^* \pi = \rho$, for some $(\rho, r) \in \tau$, is dense below $p$. In the clause of $\Vdash^*$ there is $q \le r$ in the place of $e(q) \le e(r)$. This makes no difference for density: if $e(q) \le e(r)$, then $q$ and $r$ are compatible, and we go to a condition below both.

For $\sigma = \tau$ we first show
$$ \lVert \sigma^e = \tau^e \rVert = \bigwedge_{\pi} \bigl( \lVert \pi^e \in \sigma^e \rVert \Leftrightarrow \lVert \pi^e \in \tau^e \rVert \bigr) , $$
where $\pi$ runs over $\operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$ and $v \Leftrightarrow w$ is $(v \Rightarrow w) \wedge (w \Rightarrow v)$. Here "$\le$" is part 5 of @prop:fpax-bvm-equality, and "$\ge$" holds since $e(r) \le \lVert \pi^e \in \sigma^e \rVert$ for $(\pi, r) \in \sigma$. By claim 2 and the hypothesis, $e(p)$ is below the right side if and only if for all $\pi$ and all $q \le p$: $q \Vdash^* \pi \in \sigma$ if and only if $q \Vdash^* \pi \in \tau$. This is the clause.

*Part 1 for formulas.* For $\wedge$ the claim is direct. For $\neg$ use claim 2 with $w = 0$: no $q$ has $e(q) \le 0$. For $\forall x\, \varphi(x)$ the clause asks for all $\mathbb{P}$-names $\rho$, and the value is a meet over all $\mathbb{B}$-names. So we must show that each $\mathbb{B}$-name $\rho$ satisfies $\lVert \rho = (\rho_-)^e \rVert = 1$. We use induction. Let $(\pi, a) \in \rho$. For each $p$ with $e(p) \le a$ the pair $((\pi_-)^e, e(p))$ is in $(\rho_-)^e$. The join of these $e(p)$ is $a$, so $a \le \lVert (\pi_-)^e \in (\rho_-)^e \rVert = \lVert \pi \in (\rho_-)^e \rVert$, by the hypothesis for $\pi$. Conversely, $e(p) \le a \le \lVert \pi \in \rho \rVert = \lVert (\pi_-)^e \in \rho \rVert$. So both inclusions have the value $1$, and by part 6 of the proposition the meet over the names $\rho^e$ of $\mathbb{P}$-names $\rho$ is the same.

*Part 2.* The value is the join of all $e(p)$ below it, and by part 1 these are the $e(p)$ with $p \Vdash^* \varphi(\sigma)$.
:::

::: solution exr:fpax-union
Let $\upsilon = \{(\rho, a \wedge b) : (\pi, a) \in \sigma,\ (\rho, b) \in \pi\}$. By @lem:fpax-bounded and the law $a \wedge \bigvee S = \bigvee \{a \wedge s : s \in S\}$,
$$ \lVert \exists y \in \sigma\ \xi \in y \rVert = \bigvee_{(\pi, a) \in \sigma} a \wedge \bigvee_{(\rho, b) \in \pi} b \wedge \lVert \xi = \rho \rVert = \bigvee_{(\pi, a) \in \sigma} \bigvee_{(\rho, b) \in \pi} a \wedge b \wedge \lVert \xi = \rho \rVert = \lVert \xi \in \upsilon \rVert . $$
This holds for each name $\xi$, so "$\upsilon$ is the union of $\sigma$" has the value $1$.
:::

::: solution exr:fpax-maximum
The values $\lVert \varphi(\tau) \rVert$ form a subset of $\mathbb{B}$. By the axiom of choice we write it as $(v_\xi)_{\xi < \lambda}$. For each $\xi$ choose a name $\tau_\xi$ of least level with the value $v_\xi$. Let $v = \bigvee_\xi v_\xi = \lVert \exists x\, \varphi(x) \rVert$, and let $a_\xi$ be as in the hint.

For $\eta < \xi$ we have $a_\eta \wedge a_\xi \le v_\eta \wedge \neg v_\eta = 0$. The join of the $a_\xi$ is $v$. If not, let $c = v \wedge \neg \bigvee_\xi a_\xi \ne 0$, and let $\xi$ be least with $c \wedge v_\xi \ne 0$. Then $c \wedge v_\xi \le a_\xi$, and $c \wedge a_\xi = 0$, a contradiction.

Let $\tau = \{(\pi, a_\xi \wedge b) : \xi < \lambda,\ (\pi, b) \in \tau_\xi\}$. We claim $a_\xi \le \lVert \tau = \tau_\xi \rVert$. For $(\pi, b) \in \tau_\xi$ we have $a_\xi \wedge b \le \lVert \pi \in \tau \rVert$, so $a_\xi \le \lVert \tau_\xi \subseteq \tau \rVert$. Now take an entry $(\pi, a_\eta \wedge b)$ of $\tau$. If $\eta \ne \xi$, then $a_\xi \wedge a_\eta \wedge b = 0$. If $\eta = \xi$, then $a_\xi \wedge b \le \lVert \pi \in \tau_\xi \rVert$. So $a_\xi \le \lVert \tau \subseteq \tau_\xi \rVert$.

By part 6 of @prop:fpax-bvm-equality, $a_\xi = a_\xi \wedge v_\xi \le \lVert \varphi(\tau) \rVert$ for each $\xi$. So $v \le \lVert \varphi(\tau) \rVert \le v$.
:::

::: solution exr:fpax-con
The type `ZFSet.{0}` is in `Type 1`. The proof uses this universe. @thm:inc-second says that ZFC does not prove the consistency of ZFC, if ZFC is consistent. It says nothing about stronger theories, and Lean with its universes is stronger. In the same way ZFC with an inaccessible cardinal $\kappa$ proves that ZFC is consistent, by the model $V_\kappa$.

The theorem also holds for Lean itself: if Lean is consistent, then it does not prove its own consistency. Each proof in Lean uses finitely many universes, and a theory with one more universe can show that this part is consistent. So for each $n$ the first $n$ universes can be handled, but not all of them at once.
:::

::: solution exr:fpax-atomic
For subsets of $I$ we have: $i \in \bigvee S$ if and only if $i$ is in some member of $S$, and $i \in (v \Rightarrow w)$ if and only if $i \in v$ implies $i \in w$. The same holds for meets.

*Atomic formulas.* By induction on the levels, $i \in \lVert \pi \in \tau \rVert$ if and only if there is $(\rho, B) \in \tau$ with $i \in B$ and $\pi_i = \rho_i$, so if and only if $\pi_i \in \tau_i$. Next, $i \in \lVert \sigma \subseteq \tau \rVert$ if and only if for each $(\pi, A) \in \sigma$ with $i \in A$ we have $\pi_i \in \tau_i$, so if and only if $\sigma_i \subseteq \tau_i$.

*Formulas.* For $\to$ use the rule above. For $\forall x\, \varphi(x)$ we have $i$ in the value if and only if $\varphi(\rho_i)$ is true for each name $\rho$. Each set $x$ is of the form $\rho_i$, with $\rho = \check{x}$. So this says that $\varphi(x)$ is true for all sets $x$. This is a schema, one theorem for each $\varphi$.

So a sentence without names has the value $I = 1$ if it is true in $\mathbf{V}$, and $\emptyset = 0$ otherwise. In particular this holds for CH. Such an algebra gives $\lvert I \rvert$ copies of $\mathbf{V}$ side by side, and nothing new is true in any of them.
:::

::: solution exr:fpax-foundation
The axiom says that each nonempty set $x$ has an element $y$ with no element in $x$. Let $\sigma$ be a name, and let $c$ be the value of the statement "$\sigma$ has an element, and for each $y \in \sigma$ there is a $z \in y$ with $z \in \sigma$". We show $c = 0$.

Suppose $c \ne 0$. Then $c \le \bigvee_\pi \lVert \pi \in \sigma \rVert$, so there is a name $\pi$ with $c \wedge \lVert \pi \in \sigma \rVert \ne 0$. Take $\pi$ of least level, and let $d = c \wedge \lVert \pi \in \sigma \rVert$. By the second part of the statement and by @lem:fpax-bounded,
$$ d \le \lVert \exists z \in \pi\ z \in \sigma \rVert = \bigvee_{(\rho, b) \in \pi} b \wedge \lVert \rho \in \sigma \rVert . $$
So there is a $\rho \in \operatorname{dom}(\pi)$ with $d \wedge \lVert \rho \in \sigma \rVert \ne 0$. Then $c \wedge \lVert \rho \in \sigma \rVert \ne 0$, and the level of $\rho$ is smaller than that of $\pi$. This is a contradiction. The proof uses foundation in $\mathbf{V}$, in the form that each nonempty class of ordinals has a least element and each name has a level.
:::

::: solution exr:fpax-ultrafilter
By @prop:fpax-bvm-equality, $\sim$ is an equivalence relation, and $E$ does not change if we replace names by equivalent names. So $\sim$ can play the role of equality.

We show for each formula: $\varphi(\sigma)$ is true in the structure if and only if $\lVert \varphi(\sigma) \rVert \in U$. For atomic formulas this is the definition. An ultrafilter contains exactly one of $v$ and $\neg v$, and it contains $v \wedge w$ if and only if it contains both. This gives the steps for $\neg$ and $\wedge$. For $\exists x\, \varphi(x)$, suppose that the value $v$ is in $U$. By the maximum principle there is a name $\tau$ with $\lVert \varphi(\tau) \rVert = v \in U$, so the statement is true in the structure. Here we need the principle, because $U$ need not contain a member of a join that it contains. Conversely, $\lVert \varphi(\tau) \rVert \in U$ is below the value of $\exists x\, \varphi(x)$.

So all axioms of ZFC are true in the structure, and CH is false in it for the algebra of Section 12.6. This is again a schema.

The relation $E$ need not be well-founded. Let $(a_n)_{n \in \omega}$ be nonzero, pairwise disjoint elements with join $1$, and let $U$ contain no $a_n$. Such a $U$ exists, since finite meets of the $\neg a_n$ are not $0$. For $j \in \omega$ let $\nu_j = \{(\check{k}, \bigvee_{n > k + j} a_n) : k \in \omega\}$. For $n \ge j$ we have $a_n \le \lVert \nu_j = \check{m} \rVert$ with $m = n - j$. So for $n > j$ we have $a_n \le \lVert \nu_{j+1} \in \nu_j \rVert$. The join of these $a_n$ is $\neg (a_0 \vee \cdots \vee a_j) \in U$. Hence $\nu_{j+1} \mathrel{E} \nu_j$ for all $j$, an infinite descending chain.
:::

::: solution exr:fpax-replacement
1. Take the tree $(F(x_i))_{i : \alpha}$. It has the index type $\alpha$, so it is a tree over $\mathcal{U}$. Let $u$ be an element of $x$. Then $u$ is the set of some $x_i$, and $f(u)$ is the set of $F(x_i)$. If $u$ is also the set of another tree $t$, then $t$ and $x_i$ are equal as sets, and so are $F(t)$ and $F(x_i)$. So the set of the new tree has exactly the elements $f(u)$ with $u \in x$. Nothing was chosen.
2. For $i : \alpha$ let $T_i$ be the type of all trees whose set is $f(u)$, where $u$ is the set of $x_i$. Each $T_i$ is nonempty. By the axiom of choice there is a function that gives a tree $y_i$ in $T_i$ for each $i$. The tree $(y_i)_{i : \alpha}$ has the image of $x$ as its set.
3. We still know that for each $i$ there is a tree in $T_i$. But a tree with the index type $\alpha$ is a *function* on $\alpha$. In Lean the statement "for each $i$ there is a $y$" does not contain such a function, since all proofs of one statement count as equal. In the type theory of Aczel's work [@aczel1978] a proof of "for each $i$ there is a $y$" is a function with the $y$ as its values. There, choice for index types is a theorem. Werner [@werner1997] adds axioms of choice to the type theory of Coq for his model.
4. One answer is the following axiom. Let $\alpha$ be a type in $\mathcal{U}$, and let the types $T_i$ be nonempty. Then there are a type $\beta$ in $\mathcal{U}$, a function $g$ from $\beta$ onto $\alpha$, and a function that gives a $y_j$ in $T_{g(j)}$ for each $j : \beta$. The tree $(y_j)_{j : \beta}$ then has the image of $x$ as its set, because each $i$ is some $g(j)$. This axiom may take more than one element from the same $T_i$. So it does not have to decide, and it asks only that the collection stays inside $\mathcal{U}$. It is close to the axiom of collection in set theory.
:::

::: solution exr:fpax-table
There are $256^2 = 65{,}536$ pairs. The values $0$, $a$, $b$ and $1$ occur $24{,}336$, $15{,}600$, $15{,}600$ and $10{,}000$ times. The tests in `examples/F9/boolean` compute the table. There are $16$ classes.

*Why.* A name is determined, up to the value $1$, by its sets in the worlds $a$ and $b$. In each world the set is one of the four subsets of $\{\emptyset, 1\}$. So there are $4 \cdot 4 = 16$ classes. In the world $a$ the name $\{(\emptyset, v)\}$ is $1$ for $v = a, 1$ and $\emptyset$ for $v = 0, b$. So a function $N_1 \to \mathbb{B}$ gives, in this world, the four subsets in $1$, $3$, $3$ and $9$ of $16$ cases. Two names are equal in this world for $1 + 9 + 9 + 81 = 100$ of $256$ pairs of cases. The two worlds are independent. So the value $1$ occurs $100 \cdot 100$ times, $a$ and $b$ each $100 \cdot 156$ times, and $0$ occurs $156 \cdot 156$ times.
:::

::: solution exr:fpax-delta-pairs
*Case 1.* Some point $x$ is in uncountably many members. Let $D$ be the family of these members. Two different sets with two elements that both contain $x$ have the intersection $\{x\}$. So $D$ is a Δ-system with the root $\{x\}$.

*Case 2.* Each point is in countably many members only. Take a maximal family $D$ of pairwise disjoint members, by Zorn's lemma. If $D$ were countable, then the union of $D$ would be countable, and only countably many members would meet it. So some member $A$ would be disjoint from all members of $D$, and $D \cup \{A\}$ would be a larger family. So $D$ is uncountable, and its root is $\emptyset$.

```lean
import Mathlib.Order.Zorn
import Mathlib.Data.Set.Countable
import Mathlib.Data.Set.Pairwise.Lattice

theorem delta_pairs {α : Type*} [DecidableEq α] (F : Set (Finset α)) (hF : ¬ F.Countable)
    (h2 : ∀ A ∈ F, A.card = 2) :
    ∃ R, ∃ D ⊆ F, ¬ D.Countable ∧ ∀ A ∈ D, ∀ B ∈ D, A ≠ B → A ∩ B = R := by
  by_cases h : ∃ x, ¬ {A ∈ F | x ∈ A}.Countable
  · obtain ⟨x, hx⟩ := h
    refine ⟨{x}, {A ∈ F | x ∈ A}, fun A hA => hA.1, hx, fun A hA B hB hAB => ?_⟩
    have hsub : {x} ⊆ A ∩ B := by simp [hA.2, hB.2]
    refine (Finset.eq_of_subset_of_card_le hsub ?_).symm
    by_contra! hc
    have hA2 := h2 A hA.1
    have hB2 := h2 B hB.1
    have e₁ := Finset.eq_of_subset_of_card_le (Finset.inter_subset_left (s₁ := A) (s₂ := B))
      (by simp at hc; omega)
    have e₂ := Finset.eq_of_subset_of_card_le (Finset.inter_subset_right (s₁ := A) (s₂ := B))
      (by simp at hc; omega)
    exact hAB (e₁.symm.trans e₂)
  · have h : ∀ x, {A ∈ F | x ∈ A}.Countable := fun x => not_not.1 fun hx => h ⟨x, hx⟩
    obtain ⟨D, hD⟩ := zorn_subset {D | D ⊆ F ∧ D.PairwiseDisjoint id} fun c hc hch =>
      ⟨⋃₀ c, ⟨Set.sUnion_subset fun s hs => (hc hs).1,
        (Set.pairwiseDisjoint_sUnion hch.directedOn).2 fun s hs => (hc hs).2⟩,
        fun s => Set.subset_sUnion_of_mem⟩
    refine ⟨∅, D, hD.prop.1, fun hDc => ?_, fun A hA B hB hAB =>
      Finset.disjoint_iff_inter_eq_empty.1 (hD.prop.2 hA hB hAB)⟩
    have hU : (⋃ A ∈ D, ⋃ x ∈ A, {B ∈ F | x ∈ B}).Countable :=
      hDc.biUnion fun A _ => A.countable_toSet.biUnion fun x _ => h x
    obtain ⟨A, hA, hAU⟩ := Set.not_subset.1 fun hs => hF (hU.mono hs)
    have disj : ∀ B ∈ D, ∀ x ∈ B, x ∉ A := fun B hB x hxB hxA =>
      hAU (Set.mem_biUnion hB (Set.mem_biUnion hxB ⟨hA, hxA⟩))
    have hAD : A ∈ D := hD.le_of_ge ⟨Set.insert_subset hA hD.prop.1,
      hD.prop.2.insert fun B hB _ => Finset.disjoint_right.2 (disj B hB)⟩
      (Set.subset_insert A D) (Set.mem_insert A D)
    obtain ⟨x, hx⟩ := Finset.card_pos.1 (by rw [h2 A hA]; exact Nat.two_pos)
    exact disj A hAD x hx hx
```
:::
