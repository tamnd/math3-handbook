---
title: Exercises
---

::: exercise exr:drvf-exact {level=1}
Let $F(M) = M \otimes_{\mathbb{Z}} \mathbb{Q}$ on abelian groups. Compute all $R^iF(\mathbb{Z})$ from the resolution $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$, and compare with the general rule for exact functors.
:::

::: exercise exr:drvf-injective {level=1}
Let $F$ be left exact.

1. Compute $R^iF(I)$ for an injective object $I$ from the definition.
2. Let $A \oplus A'$ be $F$-acyclic. Show that $A$ is $F$-acyclic.
:::

::: exercise exr:drvf-constant-tower {level=1}
Let $M$ be a module. Find $\lim$ and $R^1\lim$ of the tower with all $M_n = M$, first with all transition maps $1$ and then with all transition maps $0$.
:::

::: exercise exr:drvf-flasque-sections {level=1}
Let $\mathcal{F}$ be a flasque sheaf on $X$.

1. Let $U \subseteq V$ be open. Show that $\mathcal{F}(V) \to \mathcal{F}(U)$ is onto.
2. Let $s \in \mathcal{F}(U)$ and $t \in \mathcal{F}(V)$ agree on $U \cap V$. Show that one section on $X$ extends both.
:::

::: exercise exr:drvf-hom {level=2}
Let $n \geq 1$ and $F(M) = \operatorname{Hom}(\mathbb{Z}/n \oplus \mathbb{Z}, M)$ on abelian groups. Find all $R^iF(M)$.
:::

::: exercise exr:drvf-shifting {level=2}
Prove @prop:drvf-shifting.
:::

::: exercise exr:drvf-mittag-leffler {level=2}
Prove @prop:drvf-mittag-leffler. (Hint: let $M'_n \subseteq M_n$ be the image of $M_k$ for large $k$. Treat the towers $M'$ and $M/M'$ one after the other.)
:::

::: exercise exr:drvf-skyscraper {level=2}
Show that a skyscraper sheaf $x_\ast E$ is flasque. Deduce $H^i(X, x_\ast E)$ for all $i$, also when the point $x$ is not closed.
:::

::: exercise exr:drvf-irreducible {level=2}
A nonempty space is irreducible when any two nonempty open subsets meet. Show that a constant sheaf on an irreducible space is flasque. What is $H^i(X, A)$?
:::

::: exercise exr:drvf-discrete {level=2}
Let $X$ be a discrete space. Find $H^i(X, \mathcal{F})$ for every sheaf $\mathcal{F}$ of abelian groups.
:::

::: exercise exr:drvf-figure-eight {level=3}
Let $X \subseteq \mathbb{R}^2$ be the union of two circles that meet in one point. Compute $H^i(X, \mathbb{Z})$ for all $i$. What is the answer for $n$ circles through one point that meet nowhere else?
:::

::: exercise exr:drvf-finite-dimensional {level=3}
1. Show that a tower of finite dimensional vector spaces has $R^1\lim = 0$, with any linear maps.
2. Let $C$ be a tower of complexes of vector spaces with transition maps that are onto, and let all $H^i(C_n)$ be finite dimensional. Show that $H^i(\lim C_n) \cong \lim H^i(C_n)$.
3. Find a tower of vector spaces of countable dimension with injective maps and $R^1\lim \neq 0$.
:::

::: exercise exr:drvf-extension-by-zero {level=3}
Let $U \subseteq X$ be open with the closed complement $i\colon Z \to X$, and let $\mathcal{F}$ be a sheaf of abelian groups on $X$. Let $j_!(\mathcal{F}|_U)$ be the kernel of $\mathcal{F} \to i_\ast(\mathcal{F}|_Z)$.

1. Show that $0 \to j_!(\mathcal{F}|_U) \to \mathcal{F} \to i_\ast(\mathcal{F}|_Z) \to 0$ is exact, and find the stalks of the first sheaf.
2. Write its long exact sequence with the groups $H^n(X, \mathcal{F})$ and $H^n(Z, \mathcal{F})$.
3. Let $X = [0, 1]$, $U = (0, 1)$ and $\mathcal{F} = \underline{\mathbb{Z}}$. Show that $H^1(X, j_!(\mathcal{F}|_U)) \cong \mathbb{Z}$, and compare with $H^1(U, \mathbb{Z})$.
:::

::: exercise exr:drvf-products {level=3}
Let $\mathcal{A}$ and $\mathcal{B}$ have products, let the products be exact in both, and let $\mathcal{A}$ have enough injectives. Let $F\colon \mathcal{A} \to \mathcal{B}$ be left exact, and suppose that $F$ commutes with products. Show that $R^iF(\prod_j A_j) \cong \prod_j R^iF(A_j)$. Which step fails if products are not exact in $\mathcal{A}$?
:::

::: exercise exr:drvf-countable {level=4 source=gray1966}
Let $M$ be a tower of countable abelian groups that does not satisfy the Mittag-Leffler condition.

1. Show that there are a countable group $G$ and a descending chain $G \supseteq A_1 \supseteq A_2 \supseteq \cdots$ of subgroups that is never constant, such that $R^1\lim M_n$ maps onto $R^1\lim A_k$.
2. Show that $R^1\lim A_k$ is the cokernel of $G \to \lim G/A_k$, and that it is uncountable. So $R^1\lim$ of a tower of countable abelian groups is $0$ or uncountable.
3. Project. Define $R^1\lim$ as a set for towers of groups that need not be commutative, as orbits of an action of $\prod G_n$ on itself. How much of the proof remains?
:::

::: exercise exr:drvf-directed {level=4 source=mitchell1973}
Let $I$ be a directed set. An inverse system over $I$ is a functor $M\colon I^{\mathrm{op}} \to \mathsf{Ab}$. Such systems have enough injectives.

1. Let $I$ have a largest element. Show that $R^i\lim = 0$ for $i > 0$.
2. Let $i_0 \leq i_1 \leq \cdots$ be a sequence in $I$ such that each element of $I$ is below some $i_n$. Show that restriction to the sequence is exact and has an exact left adjoint. Deduce that $R^i\lim = 0$ for $i \geq 2$.
3. Project. Mitchell shows how the last degree in which $R^i\lim$ can be nonzero depends on the smallest size $\aleph_n$ of a subset like the sequence in part 2. Read his proof. What does it say about index sets with the size of the continuum?
:::

::: exercise exr:drvf-compute-finite {level=2 compute=true}
Compute $H^i(X, \mathbb{F}_2)$ for every topological space $X$ with at most four points. First show that two points with the same open neighborhoods can be replaced by one. Then list the partial orders and use @alg:drvf-finite-space. For which spaces is some group of positive degree not $0$?
:::

::: exercise exr:drvf-lean-zero {level=2 lean=true}
Mathlib writes $R^iF$ as `F.rightDerived i`. Show that $R^0F$ is $F$ for a left exact functor.

```lean
import Mathlib

open CategoryTheory

example {C D : Type*} [Category C] [Category D] [Abelian C] [Abelian D]
    [EnoughInjectives C] (F : C ⥤ D) [F.Additive]
    [Limits.PreservesFiniteLimits F] :
    Nonempty (F.rightDerived 0 ≅ F) := by
  sorry
```
:::

::: lean exr:drvf-lean-zero
:::
