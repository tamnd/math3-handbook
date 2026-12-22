---
title: Exercises
---

::: exercise exr:fnt-forget-faithful {level=1}
Show that the forgetful functor $U \colon \mathsf{Grp} \to \mathsf{Set}$ is faithful and not full. Is it injective on objects, that is, can two different groups have the same underlying set?
:::

::: exercise exr:fnt-monotone {level=1}
Let $P$ and $Q$ be posets, seen as categories. Show that a functor $P \to Q$ is the same as a monotone map $P \to Q$. Which monotone maps are full functors?
:::

::: exercise exr:fnt-mod-two {level=1}
For an abelian group $A$, let $2A = \{2a : a \in A\}$. Show that $A \mapsto A/2A$ is a functor $\mathsf{Ab} \to \mathsf{Ab}$: say what it does to a homomorphism, and check the laws. What does it do to $\mathbb{Z}$, $\mathbb{Z}/6$ and $\mathbb{Z}/2 \times \mathbb{Z}/4$?
:::

::: exercise exr:fnt-identity-constant {level=1}
Let $\mathcal{C}$ and $\mathcal{D}$ be categories and $D$ an object of $\mathcal{D}$. Check the laws of a functor for the identity functor $1_{\mathcal{C}}$ and for the constant functor with value $D$. When is the constant functor faithful?
:::

::: exercise exr:fnt-split-mono {level=2}
Let $F \colon \mathcal{C} \to \mathcal{D}$ be a functor and $m$ a split monomorphism of $\mathcal{C}$ (@def:cat-split). Show that $F(m)$ is a split monomorphism. Then show that a full and faithful functor reflects isomorphisms: if $F(f)$ is an isomorphism, then $f$ is one.
:::

::: exercise exr:fnt-pi0 {level=2}
Show in detail that $\pi_0 \colon \mathsf{Top} \to \mathsf{Set}$ is a functor: check that $\pi_0(f)$ is well defined, and check the two laws. Then use $\pi_0$ to show that $\mathbb{R}^2$ and $\mathbb{R}^2 \setminus L$, for a line $L$, are not homeomorphic.
:::

::: exercise exr:fnt-discrete {level=2}
Let $\mathcal{I}$ be a discrete category and $F, G \colon \mathcal{I} \to \mathcal{D}$ two functors. Show that every family of morphisms $\alpha_i \colon F(i) \to G(i)$ is a natural transformation. Then let $\mathcal{I}$ have two objects and $\mathcal{D} = \mathsf{Set}$, and count the natural transformations from $F$ to $G$ when $F$ takes the values $\{0, 1\}$, $\{0\}$ and $G$ the values $\{0, 1, 2\}$, $\{0, 1\}$.
:::

::: exercise exr:fnt-singleton {level=2}
Show that the singleton maps $\eta_X \colon X \to \mathcal{P}(X)$ are natural from $1_{\mathsf{Set}}$ to the covariant power set functor. Then show that there is no natural transformation in the other direction, from $\mathcal{P}$ to $1_{\mathsf{Set}}$. (Look at the empty set.)
:::

::: exercise exr:fnt-ab-full {level=2}
Show that the inclusion $\mathsf{Ab} \to \mathsf{Grp}$ is full and faithful. Is the forgetful functor $\mathsf{CRing} \to \mathsf{Ring}$ full? Is the forgetful functor $\mathsf{Ring} \to \mathsf{Ab}$ full?
:::

::: exercise exr:fnt-count-nats {level=2 compute=true}
Let $F \colon \mathsf{2} \to \mathsf{FinSet}$ send $0$ to $\{0, 1, 2\}$, $1$ to $\{0, 1\}$, and the arrow $0 \to 1$ to the map $u$ with $u(0) = u(1) = 0$ and $u(2) = 1$. Let $G$ send $0$ and $1$ to $\{0, 1\}$ and the arrow to the identity map.

1. List the natural transformations from $F$ to $G$. A natural transformation is a pair of maps $a_0$, $a_1$ with $G(u) \circ a_0 = a_1 \circ u$.
2. Count the natural transformations from $F$ to $F$ by hand, by sorting them by $a_1$.
3. Check both answers with the function `SetNats` of the package `functors`.
:::

::: exercise exr:fnt-lean-iso {level=2 lean=true}
In Mathlib a functor `F : C ⥤ D` acts on a morphism `f` as `F.map f`, and the laws are `F.map_id` and `F.map_comp`. Prove one half of @prop:fnt-preserves-iso:

```lean
import Mathlib.CategoryTheory.Iso
open CategoryTheory

example {C D : Type*} [Category C] [Category D] (F : C ⥤ D) {X Y : C} (f : X ⟶ Y) [IsIso f] :
    F.map f ≫ F.map (inv f) = 𝟙 (F.obj X) := by
  sorry
```

Then state and prove the other half, with `F.map (inv f) ≫ F.map f`. Mathlib has the whole proposition as `Functor.map_isIso`.
:::

::: lean exr:fnt-lean-iso
:::

::: exercise exr:fnt-no-dual-fields {level=3}
Let $K$ be a field with more than $3$ elements. Prove @thm:fnt-no-natural-dual over $K$ in place of $\mathbb{Q}$: show that there is $c \in K$ with $c \neq 0$ and $c^2 \neq 1$, and use the map $x \mapsto cx$ of $K$. Where does the proof use the size of $K$?
:::

::: exercise exr:fnt-mono-components {level=3}
Let $\alpha \colon F \Rightarrow G$ be a morphism of $[\mathcal{C}, \mathcal{D}]$ such that each component $\alpha_X$ is a monomorphism of $\mathcal{D}$. Show that $\alpha$ is a monomorphism of $[\mathcal{C}, \mathcal{D}]$. Then state and prove the dual statement for epimorphisms.
:::

::: exercise exr:fnt-whiskering {level=3}
Let $\alpha \colon F \Rightarrow G$ with $F, G \colon \mathcal{C} \to \mathcal{D}$, and $\beta \colon H \Rightarrow K$ with $H, K \colon \mathcal{D} \to \mathcal{E}$.

1. Show that $\beta \ast \alpha = K\alpha \circ \beta F = \beta G \circ H\alpha$.
2. Show that $\beta \ast \alpha$ is natural.
3. Deduce @thm:fnt-interchange from part 1 and the naturality of $\delta$, by writing both sides with whiskerings.
:::

::: exercise exr:fnt-transpose-inverse {level=3}
Let $n \ge 1$, and consider the functor $\mathrm{GL}_n \colon \mathsf{CRing} \to \mathsf{Grp}$.

1. Prove @prop:fnt-determinant for $n = 2$ by computing with the entries.
2. Show that the maps $A \mapsto (A^{\mathsf T})^{-1}$ form a natural isomorphism from $\mathrm{GL}_n$ to itself.
3. Show that the maps $A \mapsto A^{\mathsf T}$ are not homomorphisms of groups when $n \ge 2$ and $R \neq 0$, so they are not the components of a natural transformation from $\mathrm{GL}_n$ to itself.
:::

::: exercise exr:fnt-identity-nats {level=3}
1. Let $n \in \mathbb{Z}$. Show that the maps $a \mapsto na$ form a natural transformation from the identity functor of $\mathsf{Ab}$ to itself.
2. Show that every natural transformation $\alpha$ from the identity functor of $\mathsf{Ab}$ to itself is of this form, with $n = \alpha_{\mathbb{Z}}(1)$. (Use the homomorphism $\mathbb{Z} \to A$ that sends $1$ to $a$.)
3. Show that in $\mathsf{Grp}$ the same argument leaves only the maps $g \mapsto g^n$. Show that $g \mapsto g^n$ is a homomorphism of every group only for $n = 0$ and $n = 1$. (Compare $(ab)^n$ and $a^n b^n$ in the free group on $a$ and $b$.) For which $n$ is it a homomorphism of $S_3$?
:::

::: exercise exr:fnt-character-dual {level=4 source=eilenbergmaclane1945}
Among the first examples of natural isomorphisms of Eilenberg and Mac Lane are examples for groups, with the character group in place of the dual space [@eilenbergmaclane1945]. For a finite abelian group $A$, let $\widehat{A} = \operatorname{Hom}(A, \mathbb{Q}/\mathbb{Z})$, an abelian group under the pointwise sum.

1. Show that $A \mapsto \widehat{A}$ is a contravariant functor from the finite abelian groups to themselves.
2. Show that the maps $A \to \widehat{\widehat{A}}$, $a \mapsto (\chi \mapsto \chi(a))$, form a natural transformation from the identity functor. Show that each is an isomorphism, by computing $\widehat{A}$ for a cyclic group and using A3, Chapter 8.
3. Show, as in @thm:fnt-no-natural-dual, that no family of isomorphisms $A \to \widehat{A}$ is natural for the isomorphisms of finite abelian groups. (Use $\mathbb{Z}/5$ and $x \mapsto 2x$.)
:::

::: exercise exr:fnt-center-category {level=4 source=maclane1998}
The center of a category $\mathcal{C}$ is the class of the natural transformations from $1_{\mathcal{C}}$ to $1_{\mathcal{C}}$ [@maclane1998].

1. Show that the center is a monoid under vertical composition, and that it is commutative. (Use @thm:fnt-interchange with all four functors equal to $1_{\mathcal{C}}$.)
2. Show that the center of $\mathsf{B}G$ is the center of the group $G$.
3. Let $R$ be a commutative ring. Show that the center of $\mathsf{Mod}_R$ is in bijection with $R$, by multiplication by an element of $R$, as in @exr:fnt-identity-nats.
:::

## Talk about it

- Eilenberg and Mac Lane said that they defined categories to define functors, and functors to define natural transformations. Discuss with a friend whether the double dual example of @thm:fnt-double-dual would be enough reason to build the whole theory.
- A2 said that the isomorphism $V \to V^{*}$ "depends on the basis". @thm:fnt-no-natural-dual says that it is not natural. Are these the same statement? Find a case where a map depends on a choice and is still natural.
- Teach the functor $\pi_0$ to someone who knows path components but not categories. Ask them first to prove that the circle and the line are not homeomorphic. Then show how @prop:fnt-preserves-iso, applied to $\pi_0$ of the two spaces with one point removed, does the same job.
- A group action is a functor $\mathsf{B}G \to \mathsf{Set}$. Discuss which notions of A3, Chapter 4, such as orbits, stabilizers and fixed points, can be stated with functors and natural transformations only.
- A small project: build the groups of order at most $8$ with the package `functors`. For each group $G$, count the natural transformations from the identity functor of $\mathsf{B}G$ to itself, and compare with the order of the center.
