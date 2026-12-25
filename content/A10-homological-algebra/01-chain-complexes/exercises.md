---
title: Exercises
---

::: exercise exr:chcx-small {level=1}
Let $C$ be $\mathbb{Z} \to \mathbb{Z}^2 \to \mathbb{Z}$ in the degrees $0, 1, 2$, with $d(n) = (2n, 0)$ and $d(u, v) = 3v$. Check that $d^2 = 0$, and find the cohomology.
:::

::: exercise exr:chcx-euler {level=1}
A complex of vector spaces has terms of the dimensions $2, 5, 4, 1$ in the degrees $0, 1, 2, 3$, and $0$ elsewhere. Its cohomology has $\dim H^0 = 1$ and $H^2 = H^3 = 0$. Find $\dim H^1$ and the ranks of the three differentials.
:::

::: exercise exr:chcx-shift-write {level=1}
Let $C$ be $C^0 \xrightarrow{d^0} C^1 \xrightarrow{d^1} C^2$, with $0$ elsewhere. Write $C[1]$, $C[-1]$ and $C[2]$ with the degrees of the terms and the signs of the maps.
:::

::: exercise exr:chcx-vector-square {level=1}
Let $k$ be a field and $\alpha, \beta \in k$. Let $C^{p,q} = k$ for $p, q \in \{0, 1\}$ and $0$ elsewhere, with all $d_I = \alpha$ and all $d_{II} = \beta$ inside the square. Write $\operatorname{Tot}(C)$, and show that it is acyclic exactly when $(\alpha, \beta) \neq (0, 0)$.
:::

::: exercise exr:chcx-homotopy-cohomology {level=2}
Prove @prop:chcx-homotopy-cohomology, in an arbitrary abelian category. (Hint: compose $f - g = ds + sd$ with the inclusion $Z^i(A) \to A^i$.)
:::

::: exercise exr:chcx-homotopy-equivalences {level=2}
Let $f\colon A \to B$ and $g\colon B \to C$ be morphisms of complexes.

1. Show that if two of $f$, $g$ and $gf$ are homotopy equivalences, then so is the third.
2. Find $f$ and $g$ such that $gf = 1_A$ and $f$ is not a homotopy equivalence.
:::

::: exercise exr:chcx-vector-spaces {level=2}
Let $C$ be a complex of vector spaces over a field. Show that $C$ is isomorphic in the homotopy category to the complex with the terms $H^i(C)$ and all differentials $0$. Deduce that a quasi-isomorphism between complexes of vector spaces is a homotopy equivalence. (Hint: choose $C^i = B^i \oplus W^i \oplus L^i$ with $Z^i = B^i \oplus W^i$.)
:::

::: exercise exr:chcx-bounded-projective {level=2}
Let $C$ be an acyclic complex of projective modules (@def:proj-projective) with $C^i = 0$ for all $i > n$. Show by descending induction that every $Z^i(C)$ is projective and that every sequence $0 \to Z^i(C) \to C^i \to Z^{i+1}(C) \to 0$ splits. Deduce from @exr:chcx-split that $C$ is contractible.
:::

::: exercise exr:chcx-signs {level=2}
Check that $d^2 = 0$ in the Hom complex (@eq:chcx-hom-complex) and in the tensor product (@eq:chcx-tensor).
:::

::: exercise exr:chcx-swap {level=2}
Let $R$ be commutative, and let $A$ and $B$ be complexes of $R$-modules. Show that $a \otimes b \mapsto (-1)^{ij}\, b \otimes a$, for $a \in A^i$ and $b \in B^j$, is an isomorphism of complexes $A \otimes_R B \to B \otimes_R A$. Is the map without the sign a morphism of complexes?
:::

::: exercise exr:chcx-split {level=3}
Let $C$ be a complex in an abelian category. Show that $C$ is contractible exactly when it is acyclic and every inclusion $Z^i(C) \to C^i$ has a retraction $C^i \to Z^i(C)$.
:::

::: exercise exr:chcx-dual-snake {level=3}
Read @eq:chcx-snake-diagram in $\mathcal{A}^{\mathrm{op}}$. It is again a diagram as in @thm:chcx-snake, and its connecting morphism $\delta'$ is a morphism $\ker c \to \operatorname{coker} a$ of $\mathcal{A}$. Show that $\delta' = \delta$, with no sign. (Hint: write the dual of @eq:chcx-snake-rule with a mono $m\colon \operatorname{coker} a \to T$, and compute $m \delta p$.)
:::

::: exercise exr:chcx-two-totals {level=3}
Let $k$ be a field. Let $C^{-i,i} = k$ for $i \geq 1$, $C^{-i,i+1} = k$ for $i \geq 0$, and $C^{p,q} = 0$ otherwise. Let $d_I$ and $d_{II}$ be the identity of $k$ wherever both ends are $k$.

1. Draw $C$, and check that all rows are exact.
2. Show that $\operatorname{Tot}^{\Pi}(C)$ is acyclic.
3. Show that $H^1(\operatorname{Tot}^{\oplus}(C)) \cong k$. Where does the proof of @thm:chcx-acyclic-rows fail?
:::

::: exercise exr:chcx-keeps-qis {level=3}
Let $F\colon \mathcal{A} \to \mathcal{B}$ be an additive functor between abelian categories, and suppose that $F$ sends quasi-isomorphisms to quasi-isomorphisms. Show that $F$ is exact.
:::

::: exercise exr:chcx-total-rank {level=4 source=walker2017}
Let $k$ be a field and $R = k[x_1, \dots, x_d]$. Let $C$ be a bounded complex of free $R$-modules of finite rank whose cohomology is nonzero and has finite dimension over $k$. The total rank of $C$ is the sum of the ranks of its terms.

1. Let $K_j$ be $R \xrightarrow{x_j} R$ in the degrees $0$ and $1$. Show that $K_1 \otimes_R \cdots \otimes_R K_d$ has the total rank $2^d$ and the cohomology $k$ in one degree. (Hint: use @cor:chcx-rows-qis.)
2. Show that the total rank of every such $C$ is even when $d \geq 1$. (Hint: tensor with the field of fractions.) So it is at least $2$, and this settles the case $d = 1$.
3. Project. Must the total rank be at least $2^d$? Read what @walker2017 proves for resolutions of modules and what @iyengarwalker2018 constructs for complexes, and state both results with all hypotheses.
:::

::: exercise exr:chcx-complexity {level=4 source=dumasheckenbachsaunderswelker2003}
Project. @alg:chcx-cohomology needs Smith normal forms of matrices that are large and have mostly zero entries in the examples from topology.

1. Take the complex of all nonempty subsets of $\{0, \dots, n\}$ with at most $k + 1$ elements, with the boundary map that has alternating signs. Run the package for growing $n$ and $k$, and record the time and the size of the largest entry in the elimination.
2. Compute the ranks modulo several primes instead. What do they decide, and what is left open?
3. Read @dumasheckenbachsaunderswelker2003 and compare its methods with yours.
:::

::: exercise exr:chcx-compute-derivative {level=2 compute=true}
Let $p$ be a prime and $N \geq 1$. The derivative maps the polynomials of degree at most $N$ over $\mathbb{F}_p$ to the forms $g\,dx$ with $\deg g \leq N - 1$. Write a program that finds $\dim H^0$ and $\dim H^1$ from the rank of the matrix modulo $p$. Tabulate the values for $p = 2, 3, 5$ and $N \leq 20$, guess a formula, and prove it.
:::

::: exercise exr:chcx-lean-homotopy {level=2 lean=true}
Mathlib has the structure `Homotopy f g` for morphisms of complexes. Prove that homotopic morphisms agree on homology.

```lean
import Mathlib

open CategoryTheory

example {V : Type*} [Category V] [Abelian V] {A B : CochainComplex V ℤ}
    (f g : A ⟶ B) (h : Homotopy f g) (i : ℤ) :
    HomologicalComplex.homologyMap f i = HomologicalComplex.homologyMap g i := by
  sorry
```
:::

::: lean exr:chcx-lean-homotopy
:::
