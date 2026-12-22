---
title: Exercises
---

::: exercise exr:aff-eighty-four {level=1}
1. Find the zeros of $84$ on $\operatorname{Spec}\mathbb{Z}$ with their orders, and its values at $5$, $11$, $13$ and at the point $(0)$.
2. Find the smallest number $n > 0$ that has the same zeros as $84$, without regard to the orders, and the value $1$ at $5$.
:::

::: exercise exr:aff-real-points {level=1}
1. Find the zeros of $f = x^4 - 1$ on $\operatorname{Spec}\mathbb{R}[x]$ and on $\operatorname{Spec}\mathbb{C}[x]$, with their residue fields.
2. Find the value of $x^3$ at the point $(x^2 + x + 1)$ of $\operatorname{Spec}\mathbb{R}[x]$.
3. Let $f \in \mathbb{R}[x]$ with $f \ne 0$. Show that the sum of $\operatorname{ord}_x(f) \, [\kappa(x) : \mathbb{R}]$ over the closed points $x$ is $\deg f$. Here $\operatorname{ord}_x(f)$ is the exponent in $f$ of the monic polynomial that generates $\mathfrak{p}_x$.
:::

::: exercise exr:aff-z12-open-sets {level=1}
For each open set $U$ of $\operatorname{Spec}\mathbb{Z}/12$ find all $f \in \mathbb{Z}/12$ with $D(f) = U$. Then find the ring of functions on each $U$. Which $f$ are idempotent?
:::

::: exercise exr:aff-value-fraction {level=1}
Let $s = (x^2 + 1)/x$ on the open set $D(x)$ of $\operatorname{Spec}\mathbb{Q}[x]$.

1. Find the values of $s$ at $(x - 2)$ and at $(x^2 - 2)$.
2. At which points has $s$ the value $0$? At which points has it the value $2$?
:::

::: exercise exr:aff-empty-basic {level=2}
Let $A$ be a ring and $s, f \in A$.

1. Show that $D(f)$ is empty exactly when $f$ is nilpotent. Show more: $s$ has the value $0$ at all points of $D(f)$ exactly when $fs$ is nilpotent.
2. Show that $s$ is $0$ as a function on $D(f)$ exactly when $f^ns = 0$ for some $n \ge 0$.
3. Find $n$ for $s = x$ and $f = y$ in $k[x, y]/(x^2, xy^3)$. Describe the open set on which $x$ is $0$.
:::

::: exercise exr:aff-product {level=2}
Let $A$ and $B$ be rings.

1. Show that $\operatorname{Spec}(A \times B)$ is the disjoint union of two open subspaces that are isomorphic to $\operatorname{Spec} A$ and $\operatorname{Spec} B$. Extend this to finite products of rings.
2. Show that the spectrum of an infinite product of nonzero rings $A_i$ has points outside the union of the open sets $\operatorname{Spec} A_i$.
:::

::: exercise exr:aff-injective {level=2}
Let $f : \operatorname{Spec} B \to \operatorname{Spec} A$ be the morphism of $\varphi : A \to B$.

1. Show that $\varphi$ is injective exactly when $f^\flat : \mathcal{O}_{\operatorname{Spec} A} \to f_\ast\mathcal{O}_{\operatorname{Spec} B}$ is injective.
2. Show that then the image of $f$ is dense. Is $\varphi$ injective whenever the image of $f$ is dense?
:::

::: exercise exr:aff-contact {level=2}
Let $k$ be a field.

1. Find the ring of the scheme-theoretic intersection of $y = x^2$ and $y = x^3$. Show that its local ring at the origin has length $2$.
2. Let $F, G \in k[x]$ be different, with $F(0) = G(0)$. Find the length of the local ring at $(0, F(0))$ of the intersection of $y = F(x)$ and $y = G(x)$.
:::

::: exercise exr:aff-reducible-curve {level=2}
Let $B = \mathbb{Z}[x]/(4x - 2)$. Find all points of $\operatorname{Spec} B$. Show that $B \cong \mathbb{F}_2[x] \times \mathbb{Z}[1/2]$, and find the idempotent of $B$ that belongs to this product.
:::

::: exercise exr:aff-infinite-cover {level=3}
1. Let $(f_i)_{i \in I}$ be any family in $A$ that generates the unit ideal, and let $M$ be an $A$-module. Deduce from @thm:aff-exact that $0 \to M \to \prod_i M_{f_i} \to \prod_{i, j} M_{f_if_j}$ is exact.
2. Let $A = k[x]$, and take the family with the one element $f_1 = x$. Find a module for which the first map is not injective, and a module for which the sequence is not exact in the middle.
:::

::: exercise exr:aff-punctured-ring {level=3}
Let $A$ be any ring, $X = \operatorname{Spec} A[x, y]$ and $U = D(x) \cup D(y)$.

1. Show that the restriction $A[x, y] \to \Gamma(U, \mathcal{O}_X)$ is an isomorphism.
2. For which rings $A$ is $U$ an affine scheme?
:::

::: exercise exr:aff-quasi-compact {level=3}
Let $U$ be an open subset of $\operatorname{Spec} A$.

1. Show that $U$ is quasi-compact exactly when it is a union of finitely many basic open sets, and exactly when its complement is $V(J)$ for a finitely generated ideal $J$.
2. Let $A$ be the ring of all sequences $(a_1, a_2, \dots)$ in $\mathbb{F}_2$, and let $I$ be the ideal of the sequences with finitely many entries $1$. Show that $U = \operatorname{Spec} A \setminus V(I)$ is an infinite discrete space, and that it is not quasi-compact.
3. Show that the restriction $A \to \Gamma(U, \mathcal{O})$ is still an isomorphism.
:::

::: exercise exr:aff-ultrafilters {level=3}
An *ultrafilter* on a set $S$ is a set $F$ of subsets of $S$ with these properties: if $P, Q \in F$, then $P \cap Q \in F$; if $P \in F$ and $P \subseteq Q \subseteq S$, then $Q \in F$; and for each $P \subseteq S$ exactly one of $P$ and $S \setminus P$ is in $F$. Let $A$ be the ring of all functions $\mathbb{N} \to \mathbb{F}_2$, and let $1_P \in A$ be the function that is $1$ on $P$ and $0$ outside $P$.

1. Show that $\mathfrak{p} \mapsto \{ P : 1_P \notin \mathfrak{p} \}$ is a bijection from $\operatorname{Spec} A$ to the set of ultrafilters on $\mathbb{N}$.
2. Which ultrafilters lie in $D(1_P)$? Which ones belong to the numbers $n \in \mathbb{N}$? Show that there are others.
:::

::: exercise exr:aff-unit-counit {level=3}
By @thm:aff-adjunction the functor $\Gamma$ from locally ringed spaces to the opposite of the category of rings has the right adjoint $\operatorname{Spec}$ (@def:adj-adjunction).

1. Describe the unit $u_X : X \to \operatorname{Spec}\Gamma(X, \mathcal{O}_X)$ on points, and the counit. Check the two triangle identities.
2. Find $u_X$ when $X$ is the disjoint union of infinitely many copies of $\operatorname{Spec}\mathbb{F}_2$, one for each $n \in \mathbb{N}$. Is $u_X$ an open map?
:::

::: exercise exr:aff-hausdorff {level=3}
1. Show that $\operatorname{Spec} A$ is a Hausdorff space exactly when every prime ideal of $A$ is maximal. You may use @exr:prsp-reduced-dim-zero.
2. Let $A$ be reduced with a Hausdorff spectrum. Show that every stalk of the structure sheaf is a field. Is it true that $A$ is a product of fields?
:::

::: exercise exr:aff-finite-space {level=4 source=hochster1969}
Let $X$ be a finite $T_0$ space. Show that $X$ is homeomorphic to $\operatorname{Spec} A$ for some ring $A$. Hint: use induction on the number of points, with $\mathbb{Q}$-algebras. Take a point $w$ such that $\{ w \}$ is open, and a ring $C$ for $X \setminus \{ w \}$. Then join $C$ with a subring of a semilocal domain in which $w$ is the prime $(0)$.
:::

::: exercise exr:aff-five-fractions {level=2 compute=true}
Use @alg:aff-glue.

1. On $\operatorname{Spec}\mathbb{Z}$ glue the five fractions $\frac{19635}{1155}$, $\frac{13090}{770}$, $\frac{7854}{462}$, $\frac{5610}{330}$, $\frac{3570}{210}$. Can you leave one of them out?
2. In $\mathbb{F}_7[x]$ let $f_i = \prod_{j \ne i}(x - j)$ for $i, j = 0, \dots, 4$, let $g = 5x^3 + x^2 + 3$, and glue the $gf_i/f_i$ on $\operatorname{Spec}\mathbb{F}_7[x]$. Then glue $v_if_i/f_i$ with $v = (3, 2, 5, 0, 3)$ on the closed subscheme $x(x - 1)(x - 2)(x - 3)(x - 4) = 0$. Why is the result the same?
3. Let $m = 27720 = 8 \cdot 9 \cdot 5 \cdot 7 \cdot 11$. On $\operatorname{Spec}\mathbb{Z}/m$ take $f_i = m/q_i$ with $q = (8, 9, 5, 7, 11)$, and glue the fractions $i f_i/f_i$, $i = 1, \dots, 5$. Which five congruences does the result solve?
:::

::: exercise exr:aff-lean {level=2 lean=true}
Prove $D(fg) = D(f) \cap D(g)$, first on paper and then in Lean. In Mathlib the points of `PrimeSpectrum R` are the primes `x.asIdeal`, and `⊓` is the intersection of open sets. Do not use `PrimeSpectrum.basicOpen_mul`.

```lean
import Mathlib.RingTheory.Spectrum.Prime.Topology

open PrimeSpectrum in
example (R : Type*) [CommRing R] (f g : R) :
    basicOpen (f * g) = basicOpen f ⊓ basicOpen g := by
  sorry
```
:::

## Talk about it

- Explain to a friend how a number can be a function, and what the pole of $7/12$ at $3$ is.
- Discuss with your group: the points $(0)$ of $\operatorname{Spec}\mathbb{Z}$ and $(x^2 + 1)$ of $\operatorname{Spec}\mathbb{R}[x]$ are not points of the drawn line. What do you gain when you count them as points?
- Teach the gluing of $42/6$, $70/10$ and $105/15$ to someone who knows partitions of unity from analysis. What takes the place of the bump functions?
- Project: draw $\operatorname{Spec}\mathbb{Z}[x]$ over the primes up to $13$ with the curve $x^3 - x - 1 = 0$. Find its points by a program, and explain what you see over $23$.
