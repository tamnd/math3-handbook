---
title: Exercises
---

::: exercise exr:shfc-double-points {level=1}
Let $Z$ be the closed subscheme $x^2y^2 = 0$ of $\mathbb{P}^1_k$. Find $\dim_k \Gamma(Z, \mathcal{O}_Z)$. Identify $\mathcal{O}(d)|_Z$ with $\mathcal{O}_Z$ by the basis $x^d$ on $x \neq 0$ and the basis $y^d$ on $y \neq 0$. For $d = 0, 1, 2, 3$ find how many dimensions the forms of degree $d$ miss. For $d = 0$ and $d = 1$ write the conditions on a section of $\mathcal{O}_Z$ to come from a form.
:::

::: exercise exr:shfc-stalks {level=1}
Let $X = \mathbb{A}^1_k = \operatorname{Spec} k[t]$, let $U$ be $X$ without the origin and $j : U \to X$ the inclusion. Compare the sheaves $j_!\mathcal{O}_U \subseteq \mathcal{O}_X \subseteq j_\ast\mathcal{O}_U$: give the stalks at the origin and the global sections of each. Which of the three are quasi-coherent?
:::

::: exercise exr:shfc-flasque {level=1}
Let $X = \mathbb{A}^1_k$ with the function field $K$, and let $U$ be $X$ without the origin. Which of the sheaves $\mathcal{O}_X$, $\underline{\mathbb{Z}}$, $\underline{K}$ and $j_!\underline{\mathbb{Z}}_U$ are flasque? Show that $j_!\underline{\mathbb{Z}}_U$ has $H^i = 0$ for all $i \geq 0$.
:::

::: exercise exr:shfc-skyscraper {level=1}
Let $x$ be a point of a space $X$, closed or not, and $A$ an abelian group. Compute $H^i(X, x_\ast A)$ for all $i$. For $X = \mathbb{P}^1_k$ and the generic point $x$, which sheaf is $x_\ast A$?
:::

::: exercise exr:shfc-restriction {level=1}
Let $\mathcal{I}$ be an injective $\mathcal{O}_X$-module and $U \subseteq X$ open. Show that $\mathcal{I}|_U$ is an injective $\mathcal{O}_U$-module. Use part 2 of @exr:shfc-adjoint.
:::

::: exercise exr:shfc-connecting {level=2}
Let $X$ be the affine line over a field, $Y = \{0, 1\}$ and $U = X \setminus Y$. Find two sheaves of vector spaces over $\mathbb{F}_2$ on $X$ that have a filtration with the layers $j_!(\mathbb{F}_2)_U$ and $i_\ast(\mathbb{F}_2)_Y$. The connecting map between the layers must be $0$ for one sheaf and not $0$ for the other. Compare the dimensions of $H^0$ and $H^1$ with the bound of @lem:shfc-filtration.
:::

::: exercise exr:shfc-adjoint {level=2}
Let $j : U \to X$ be the inclusion of an open set of a ringed space.

1. Show that $j_!$ is an exact functor from $\mathcal{O}_U$-modules to $\mathcal{O}_X$-modules.
2. Show that $\operatorname{Hom}_{\mathcal{O}_X}(j_!\mathcal{F}, \mathcal{G}) \cong \operatorname{Hom}_{\mathcal{O}_U}(\mathcal{F}, \mathcal{G}|_U)$, naturally in $\mathcal{F}$ and $\mathcal{G}$.
3. Deduce $\operatorname{Ext}^i_{\mathcal{O}_X}(j_!\mathcal{O}_U, \mathcal{G}) \cong H^i(U, \mathcal{G})$.
:::

::: exercise exr:shfc-disjoint {level=2}
Let $X$ be the union of open sets $X_a$ that are pairwise disjoint, for $a$ in any set $S$. Show that $H^i(X, \mathcal{F}) \cong \prod_{a \in S} H^i(X_a, \mathcal{F})$.
:::

::: exercise exr:shfc-direct-sum {level=2}
Find a space $X$ and sheaves $\mathcal{F}_n$ for $n \in \mathbb{N}$ such that $\bigoplus_n H^1(X, \mathcal{F}_n) \to H^1(X, \bigoplus_n \mathcal{F}_n)$ is not onto. Use copies of the space with four points of @ex:drvf-finite-circle.
:::

::: exercise exr:shfc-constant {level=2}
Let $X$ be a Noetherian space.

1. Show that $\underline{\mathbb{Z}}$ is flasque on $X$ exactly when the irreducible components of $X$ are pairwise disjoint.
2. Let $X$ be the union of two irreducible closed subsets that meet in one closed point. Show that $\underline{\mathbb{Z}}$ is acyclic on $X$.
:::

::: exercise exr:shfc-baer {level=2}
Let $\mathcal{T}$ and $\mathcal{T}'$ be torsors under a sheaf $\mathcal{F}$ of abelian groups. Let $\mathcal{T} + \mathcal{T}'$ be the quotient sheaf of $\mathcal{T} \times \mathcal{T}'$ by the action $(t, t')\cdot f = (t + f, t' - f)$ of $\mathcal{F}$.

1. Show that $\mathcal{T} + \mathcal{T}'$ is an $\mathcal{F}$-torsor with the class $c(\mathcal{T}) + c(\mathcal{T}')$.
2. Let $\mathcal{F}$ be an $\mathcal{O}_X$-module, and let $\xi$ and $\xi'$ be extensions of $\mathcal{O}_X$ by $\mathcal{F}$. The Baer sum $\xi + \xi'$ is formed as in @def:exto-baer-sum, with the quotient sheaf in the place of the quotient module. Show that its torsor is the sum of the torsors of $\xi$ and $\xi'$. Deduce $\delta_{\xi + \xi'}(1) = \delta_\xi(1) + \delta_{\xi'}(1)$.
:::

::: exercise exr:shfc-two-components {level=2}
Let $C_1$ and $C_2$ be irreducible closed curves that meet in the two closed points $P$ and $Q$, let $X = C_1 \cup C_2$, and let $C$ be the disjoint union of $C_1$ and $C_2$.

1. Write all groups of the low corner of Leray for the map of $C$ to one point and the sheaf $\underline{\mathbb{Z}}$.
2. Do the same for the natural map $f : C \to X$. Then compute $H^1(X, \mathbb{Z})$ from the sequence $0 \to \underline{\mathbb{Z}} \to f_\ast\underline{\mathbb{Z}} \to \mathcal{Q} \to 0$.
:::

::: exercise exr:shfc-affine-picard {level=2}
Let $A$ be a ring, $I$ an ideal with $I^2 = 0$, $X = \operatorname{Spec} A$ and $X_0 = \operatorname{Spec} A/I$. Do not use results of later chapters.

1. Show that $\operatorname{Pic} X \to \operatorname{Pic} X_0$ is an isomorphism. For "onto" write the module as the image of an idempotent matrix.
2. Deduce that $H^1(\operatorname{Spec} R, \widetilde{M}) = 0$ for every ring $R$ and every $R$-module $M$. Use the ring $R \oplus M$ with $M^2 = 0$.
:::

::: exercise exr:shfc-four-points {level=2 compute=true}
Let $X = \{a, b, c, d\}$ be the space of @ex:drvf-finite-circle.

1. Show that a sheaf of vector spaces over $\mathbb{F}_2$ on $X$ is given by four spaces and four matrices $F_c \to F_a$, $F_c \to F_b$, $F_d \to F_a$ and $F_d \to F_b$. Show that $\dim H^0 - \dim H^1 = \dim F_c + \dim F_d - \dim F_a - \dim F_b$.
2. How many such sheaves have all four spaces equal to $0$ or $\mathbb{F}_2$? For each pair $(\dim H^0, \dim H^1)$ count them by a program, and check the largest $\dim H^1$ by hand.
:::

::: exercise exr:shfc-products {level=3}
Let $\mathcal{F}_a$ for $a \in S$ be sheaves of abelian groups on a space $X$, and $\mathcal{F} = \prod_a \mathcal{F}_a$.

1. Show that a product of flasque sheaves is flasque.
2. Show with torsors that $H^1(X, \mathcal{F}) \to \prod_a H^1(X, \mathcal{F}_a)$ is injective, and that its image consists of the families of classes that are zero on one common open cover.
3. Find an example in which this map is not onto. Which sequence of products is then not exact?
:::

::: exercise exr:shfc-chain {level=3}
Let $S_n$ be the space with the $2n + 2$ points $a_0, b_0, \dots, a_n, b_n$. The smallest open set around $a_m$ or $b_m$ consists of this point and of all $a_l$, $b_l$ with $l < m$. Show that $S_n$ has the dimension $n$, and that for $n \geq 1$ the groups $H^i(S_n, \mathbb{Z})$ are $\mathbb{Z}$ for $i = 0$ and $i = n$ and $0$ for all other $i$. Which space is $S_1$?
:::

::: exercise exr:shfc-injective-dimension {level=4}
Let $X$ be an integral Noetherian scheme of dimension $1$ whose local rings $\mathcal{O}_x$ at the closed points $x$ are discrete valuation rings with the uniformizers $t_x$. Let $\eta$ be the generic point and $K$ the function field. In parts 1 to 3 "module" means any $\mathcal{O}_X$-module, quasi-coherent or not.

1. Let $\mathcal{M}$ be a module such that for each closed point $x$ the map $\mathcal{M}_x \to \mathcal{M}_\eta$ is onto and its kernel is a divisible $\mathcal{O}_x$-module. Show that $\mathcal{M}$ is injective. For a submodule $\mathcal{J} \subseteq j_!\mathcal{O}_V$ extend a morphism $\mathcal{J} \to \mathcal{M}$ to $j_!\mathcal{O}_V$, and use Zorn's lemma.
2. Show conversely that every injective module has these two properties.
3. Deduce that each quotient of an injective module is injective. So every $\mathcal{O}_X$-module has an injective resolution of length at most $1$.
4. Let $R = k[x, y]/(xy)$ and $X = \operatorname{Spec} R$ with the origin $o$. Show that $o_\ast k$ has no finite injective resolution in $\mathsf{Mod}(\mathcal{O}_X)$. Use the resolution $\cdots \xrightarrow{y} R \xrightarrow{x} R$ of $R/xR$.
:::

::: exercise exr:shfc-lean {level=2 lean=true}
A sheaf of abelian groups on the space $\{\eta, s\}$ of @ex:shfc-two-point is a homomorphism `res : S →+ E`, where `S` is the group of the global sections. The code below defines the morphisms and the extension by zero of a group `A` at $\eta$. Show that the global sections of this extension are $0$, and that a morphism from it to a sheaf $\mathcal{G}$ is the same as a homomorphism from `A` to the sections of $\mathcal{G}$ over $\{\eta\}$. Replace each `sorry`.

```lean
import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Algebra.Group.PUnit
import Mathlib.Logic.Equiv.Defs

/-- A sheaf of abelian groups on the space with the points `η` and `s`. -/
structure TwoSheaf where
  S : Type
  E : Type
  [groupS : AddCommGroup S]
  [groupE : AddCommGroup E]
  res : S →+ E

attribute [instance] TwoSheaf.groupS TwoSheaf.groupE

/-- A morphism: two homomorphisms that commute with the restriction. -/
structure TwoSheaf.Hom (F G : TwoSheaf) where
  onS : F.S →+ G.S
  onE : F.E →+ G.E
  comm : ∀ x, onE (F.res x) = G.res (onS x)

/-- The extension by zero of a group `A` at the open point. -/
def extendByZero (A : Type) [AddCommGroup A] : TwoSheaf where
  S := PUnit
  E := A
  res := 0

theorem extendByZero_sections (A : Type) [AddCommGroup A] (x : (extendByZero A).S) :
    x = 0 := by sorry

/-- Morphisms from the extension by zero are homomorphisms at the open point. -/
def extendByZeroEquiv (A : Type) [AddCommGroup A] (G : TwoSheaf) :
    TwoSheaf.Hom (extendByZero A) G ≃ (A →+ G.E) := by sorry
```
:::

::: lean exr:shfc-lean
:::

## Talk about it

1. "The group $H^1(X, \mathcal{F})$ is the set of problems that have solutions near every point." What is right in this sentence, and when are two problems the same?
2. Which facts of this chapter hold for every sheaf of abelian groups on every space, and which need modules, a Noetherian space, or a scheme?
3. A flasque sheaf has no cohomology, and a quasi-coherent sheaf is almost never flasque. Why do we use flasque sheaves in proofs and not in examples?

Project: extend the program of @exr:shfc-four-points to the spaces $S_n$ of @exr:shfc-chain. Compute $H^i(S_n, \mathbb{F}_p)$ for $n \leq 3$, and then put matrices of your choice on some of the arrows of $S_2$. How large can $\dim H^2$ become if all stalks have the dimension at most $1$?
