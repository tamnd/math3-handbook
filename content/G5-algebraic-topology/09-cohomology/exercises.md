---
title: Exercises
---

::: exercise exr:coh-tensor-zero {level=1}
Prove from @def:coh-tensor that $\mathbb{Z}/2 \otimes \mathbb{Z}/3 = 0$: write $a \otimes b = 3 (a \otimes b) - 2 (a \otimes b)$. Then show that $\mathbb{Z}/m \otimes \mathbb{Z}/n = 0$ whenever $\gcd(m, n) = 1$.
:::

::: exercise exr:coh-h0 {level=1}
Let $X$ be a space and $G$ an abelian group. Show that $H^0(X; G)$ is the group of functions from the set of path components of $X$ to $G$. For the subspace $X = \{ 0 \} \cup \{ 1/k : k \ge 1 \}$ of $\mathbb{R}$, show that $H^0(X; \mathbb{Z})$ is uncountable, while $H_0(X)$ is countable.
:::

::: exercise exr:coh-delta-squared {level=1}
Let $f$ be a function on the vertices of a triangle $[0, 1, 2]$. Compute $\delta f$ on the three edges and $\delta \delta f$ on the triangle, and check that $\delta \delta f = 0$. Then prove $\delta \delta = 0$ for the cochains of any chain complex.
:::

::: exercise exr:coh-lean-hom {level=1 lean=true}
Prove in Lean that each homomorphism from $\mathbb{Z}/2$ to $\mathbb{Z}$ is $0$. In Mathlib an additive homomorphism is a term of type `ZMod 2 →+ ℤ`.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

example (f : ZMod 2 →+ ℤ) : f = 0 := by
  sorry
```
:::

::: lean exr:coh-lean-hom
:::

::: exercise exr:coh-sphere-wedge {level=1}
Compute $H^n(S^2 \vee S^4)$ and $H^n(S^1 \times S^1)$ for all $n$ with @prop:coh-free-case. Do these groups tell $S^2 \vee S^4$ from $\mathbb{C}P^2$?
:::

::: exercise exr:coh-ext-tor-cyclic {level=2}
Let $d = \gcd(m, n)$. Show that $\operatorname{Ext}(\mathbb{Z}/m, \mathbb{Z}/n)$ and $\operatorname{Tor}(\mathbb{Z}/m, \mathbb{Z}/n)$ are cyclic of order $d$, and give a generator of each. Then show that $\operatorname{Tor}(A, \mathbb{Q}/\mathbb{Z})$ is the torsion subgroup of $A$ for each finitely generated abelian group $A$.
:::

::: exercise exr:coh-klein {level=2}
Compute $H^n(K; \mathbb{Z}/2)$ for the Klein bottle $K$ in two ways: from the Delta complex @eq:coh-klein-boundary with coefficients in $\mathbb{Z}/2$, and from $H_n(K)$ with @thm:coh-uct. Give cocycles that represent the classes of $H^1(K; \mathbb{Z}/2)$.
:::

::: exercise exr:coh-lens {level=2}
Let $k \ge 2$ and $d = \gcd(m, k)$. Show that $H^n(L(m, r); \mathbb{Z}/k)$ is $\mathbb{Z}/k$ for $n = 0, 3$, and $\mathbb{Z}/d$ for $n = 1, 2$. Do it once from the cellular cochains and once with @thm:coh-uct.
:::

::: exercise exr:coh-hom-z2-z {level=2}
Show that $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) = 0$ and $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/2$. Use the first group and the map $\operatorname{ev}$ of @thm:coh-uct to show that $H^1(\mathbb{R}P^2) = 0$. Show that $H^2(\mathbb{R}P^2) \cong \operatorname{Ext}(\mathbb{Z}/2, \mathbb{Z}) \cong \mathbb{Z}/2$. Use the second group to compute $H^n(\mathbb{R}P^2; \mathbb{Q}/\mathbb{Z})$ for all $n$.
:::

::: exercise exr:coh-mv-torus {level=2}
Cover the torus $T$ by two open annuli $A$ and $B$ whose intersection is two disjoint annuli. Use the Mayer-Vietoris sequence of @thm:coh-cohomology-axioms to compute $H^n(T)$, and compare with @prop:coh-free-case.
:::

::: exercise exr:coh-ext-compute {level=2 compute=true}
Write a program that takes an integer matrix $P$ and returns $A = \mathbb{Z}^m / P \mathbb{Z}^k$ and $\operatorname{Ext}(A, \mathbb{Z})$ by the Smith normal form of $P$ and of $P^T$, and $\operatorname{Ext}(A, \mathbb{Z}/q)$ and $\operatorname{Tor}(A, \mathbb{Z}/q)$ by the gcd rules. Test it with $q = 4$ on the matrix with rows $(2, 4)$ and $(6, 8)$, and on the matrix with rows $(2, 0)$, $(0, 3)$ and $(0, 0)$.
:::

::: exercise exr:coh-cohomology-compute {level=2 compute=true}
Write a program that computes $H^n(X; \mathbb{Z})$ and $H^n(X; \mathbb{Z}/p)$ for a finite Delta complex from the transposes of its boundary matrices (@alg:coh-coboundary), and computes the same groups from $H_n(X)$ by @alg:coh-uct. Check that the two methods agree on the torus, $\mathbb{R}P^2$, the Klein bottle, $S^1 \vee S^1$ and the projective spaces $\mathbb{R}P^n$ with $n \le 6$.
:::

::: exercise exr:coh-uct-proof {level=3}
Prove @thm:coh-uct in a second way, for a chain complex $C$ of free abelian groups of finite rank that is $0$ in all but finitely many degrees. Use the Smith normal form to write $C$ as a direct sum of complexes of two kinds: $\mathbb{Z}$ in one degree, and $\mathbb{Z} \xrightarrow{d} \mathbb{Z}$ in two adjacent degrees with $d \ge 1$. Check the theorem for each kind, and show that both sides of @eq:coh-uct take direct sums to direct sums.
:::

::: exercise exr:coh-hom-ext-sequence {level=3}
Let $0 \to G' \to G \to G'' \to 0$ be a short exact sequence of abelian groups, and let $A$ be an abelian group. Prove that there is an exact sequence
$$ 0 \to \operatorname{Hom}(A, G') \to \operatorname{Hom}(A, G) \to \operatorname{Hom}(A, G'') \to \operatorname{Ext}(A, G') \to \operatorname{Ext}(A, G) \to \operatorname{Ext}(A, G'') \to 0 , $$
and that its maps do not depend on the free resolution of $A$ that defines $\operatorname{Ext}$. Use @thm:coh-ext-well-defined. Apply it to $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$.
:::

::: exercise exr:coh-h1-direct {level=3}
Prove @prop:coh-h1-hom for $G = \mathbb{Z}$ without the universal coefficient theorem. For a $1$-cocycle $\varphi$ of a path-connected space $X$, show that $[\gamma] \mapsto \varphi(\gamma)$ is a well defined homomorphism $\pi_1(X, x_0) \to \mathbb{Z}$. Then show that each homomorphism arises in this way from exactly one class of $H^1(X)$.
:::

::: exercise exr:coh-circle-graphs {level=3}
Let $X$ be a connected finite graph with $V$ vertices and $E$ edges. Choose a maximal tree $T$ and the loops $\gamma_e$ of @thm:svk-graph-free, one for each of the $E - V + 1$ edges $e$ outside $T$. Prove directly that $f \mapsto (\deg (f \circ \gamma_e))_e$ is an isomorphism $[X, S^1] \to \mathbb{Z}^{E - V + 1}$. Compare with @thm:coh-circle-maps and with $H^1(X)$ computed from the cochains of the graph.
:::

::: exercise exr:coh-alexander {level=4 source=alexander1936}
Alexander and Kolmogorov defined cohomology with functions on tuples of points. For a space $X$ and an abelian group $G$, let $\bar{C}^n(X; G)$ be the group of all functions $\varphi \colon X^{n+1} \to G$, with
$$ (\delta \varphi)(x_0, \dots, x_{n+1}) = \sum_{i=0}^{n+1} (-1)^i \varphi(x_0, \dots, \hat{x}_i, \dots, x_{n+1}) . $$
Call $\varphi$ locally zero if there is an open cover $\mathcal{U}$ of $X$ such that $\varphi$ vanishes on each tuple that lies in one set of $\mathcal{U}$. Show that the locally zero functions form a subcomplex, and let $H^n_{AS}(X; G)$ be the cohomology of the quotient. Show that $H^0_{AS}(X; G)$ is the group of locally constant functions $X \to G$. For the subspace $X = \{ 0 \} \cup \{ 1/k : k \ge 1 \}$ of $\mathbb{R}$, compare $H^0_{AS}(X; \mathbb{Z})$ with $H^0(X; \mathbb{Z})$.
:::

::: exercise exr:coh-group-extensions {level=4 source=eilenbergmaclane1942}
An extension of $A$ by $G$ is a short exact sequence $0 \to G \to E \to A \to 0$ of abelian groups. Two extensions are equivalent if there is an isomorphism of the middle groups that is the identity on $G$ and on $A$. Let $0 \to F_1 \xrightarrow{r} F_0 \to A \to 0$ be a free resolution. Given an extension, lift the map $F_0 \to A$ to $F_0 \to E$, and restrict it to $F_1$, where it takes values in $G$. Show that this gives a bijection from the equivalence classes of extensions onto $\operatorname{Ext}(A, G)$, and that the split extension goes to $0$. List the extensions of $\mathbb{Z}/p$ by $\mathbb{Z}/p$ for a prime $p$.
:::
