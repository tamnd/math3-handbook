---
title: Exercises
---

::: exercise exr:prsp-primes-zn {level=1}
Find the prime ideals of $\mathbb{Z}/12$ and of $\mathbb{Z}/30$. Which of them are maximal? Find the value of the element $7$ at each point of the two spectra.
:::

::: exercise exr:prsp-nilradical-examples {level=1}
Find the nilradical of $\mathbb{Z}/72$ and list its elements. Then find the prime ideals and the nilradical of $k[x]/(x^3 - x^2)$ for a field $k$.
:::

::: exercise exr:prsp-field-product {level=1}
Let $k$ be a field. Find $\operatorname{Spec} k$ and $\operatorname{Spec}(k \times k)$ with their topologies. Which points are closed?
:::

::: exercise exr:prsp-spec-z-topology {level=1}
1. Show that any two nonempty open sets of $\operatorname{Spec}\mathbb{Z}$ meet.
2. Show that the closure of an infinite set of nonzero primes is $\operatorname{Spec}\mathbb{Z}$.
3. Give the set of the nonzero primes the topology of a subset. Is it quasi-compact? Do any two distinct points have disjoint open sets around them?
:::

::: exercise exr:prsp-closed-sets {level=2}
Prove @prop:prsp-closed-sets.
:::

::: exercise exr:prsp-idempotents {level=2}
Prove @prop:prsp-idempotents in three steps.

1. Let $e$ and $e'$ be idempotents with $D(e) = D(e')$. Show that $e(1 - e')$ is idempotent and vanishes at every point. Deduce that $e = ee' = e'$.
2. Let $\operatorname{Spec} A = V(I) \cup V(J)$ with $V(I) \cap V(J) = \emptyset$. Show that $I + J = A$ and that $IJ \subseteq \operatorname{nil}(A)$.
3. Write $1 = a + b$ with $a \in I$ and $b \in J$, and choose $n$ with $(ab)^n = 0$. Show that $(a^n) + (b^n) = A$. Use the Chinese remainder theorem to find an idempotent $e$ with $V(1 - e) = V(J)$.
:::

::: exercise exr:prsp-dual-numbers {level=2}
Show that $\operatorname{Spec} k[x]/(x^2)$ and $\operatorname{Spec} k$ are homeomorphic, although the rings are not isomorphic. More generally, show that the quotient map $A \to A/\operatorname{nil}(A)$ gives a homeomorphism of spectra for every ring $A$.
:::

::: exercise exr:prsp-real-line {level=2}
Let $\operatorname{ev}_z : \mathbb{R}[x] \to \mathbb{C}$ be the evaluation at $z \in \mathbb{C}$.

1. Show that $\ker\operatorname{ev}_z$ is a maximal ideal of $\mathbb{R}[x]$, and find a generator.
2. Show that every closed point of $\operatorname{Spec}\mathbb{R}[x]$ is $\ker\operatorname{ev}_z$ for some $z$.
3. Show that $\ker\operatorname{ev}_z = \ker\operatorname{ev}_w$ exactly when $w = z$ or $w = \bar{z}$. So the closed points are the real points and the pairs of complex conjugate points.
:::

::: exercise exr:prsp-nil-polynomial {level=2}
Show that the nilradical of $A[x]$ is $\operatorname{nil}(A)[x]$, the set of the polynomials whose coefficients are all nilpotent.
:::

::: exercise exr:prsp-basic-open {level=2}
Let $f, g \in A$.

1. Show that $D(f) \subseteq D(g)$ exactly when $f \in \operatorname{rad}(g)$, that is, when $f^n = ag$ for some $n \ge 1$ and $a \in A$.
2. Show that $D(f)$ is quasi-compact.
:::

::: exercise exr:prsp-correspondence {level=3}
Prove parts 2 and 3 of @thm:prsp-correspondence.
:::

::: exercise exr:prsp-dim-zx {level=3}
This exercise lists the primes of $\mathbb{Z}[x]$ by type and finishes the proof of @prop:prsp-dim-zx.

1. Let $P \neq 0$ be a prime with $P \cap \mathbb{Z} = 0$. Let $f \in P$ be nonzero of the least degree. Show that you may take $f$ primitive, that $f$ is irreducible of positive degree, and that $P = (f)$. Use Gauss's lemma (A4, @thm:pring-gauss-lemma).
2. Show that every prime that strictly contains such an $(f)$ contains a prime number. Hint: a common divisor in $\mathbb{Q}[x]$.
3. Let $P \cap \mathbb{Z} = (p)$. Show that $P = (p)$ or $P = (p, g)$ for a monic $g$ whose reduction modulo $p$ is irreducible.
4. Deduce that every prime of $\mathbb{Z}[x]$ is of one of the four kinds of @sec:prsp-opening, and that $\dim\mathbb{Z}[x] = 2$.
:::

::: exercise exr:prsp-reduced-dim-zero {level=3}
Let $A$ be a reduced ring of dimension $0$, and let $f \in A$.

1. Let $\mathfrak{p}$ be a prime with $f \in \mathfrak{p}$. Show that $sf = 0$ for some $s \notin \mathfrak{p}$. Hint: if $0$ is not of the form $sf^n$ with $s \notin \mathfrak{p}$, find a prime inside $\mathfrak{p}$ that avoids all these elements, as in @thm:prsp-nilradical.
2. Deduce that $D(f)$ is closed.
3. Show that $(f) = (e)$ for an idempotent $e$.
:::

::: exercise exr:prsp-localization-image {level=3}
Let $p$ be a prime number, and let $\mathbb{Z}_{(p)} \subseteq \mathbb{Q}$ be the ring of the fractions $a/b$ with $p \nmid b$.

1. Show that the prime ideals of $\mathbb{Z}_{(p)}$ are $(0)$ and $p\mathbb{Z}_{(p)}$.
2. Show that the inclusion $\mathbb{Z} \to \mathbb{Z}_{(p)}$ maps $\operatorname{Spec}\mathbb{Z}_{(p)}$ onto $\{(0), (p)\}$.
3. Show that $\{(0), (p)\}$ is neither open nor closed in $\operatorname{Spec}\mathbb{Z}$. So the image of a continuous map of spectra need not be open or closed.
:::

::: exercise exr:prsp-hochster {level=4 source=hochster1969}
Prove that $\operatorname{Spec} A$ is a spectral space. That is, show that it is quasi-compact and $T_0$, that its quasi-compact open sets form a basis and are closed under finite intersections, and that every irreducible closed set has a unique generic point.
:::

::: exercise exr:prsp-krull-transfinite {level=4 source=krull1929}
Prove that every proper ideal $I$ of a ring $A$ lies in a maximal ideal, as Krull did in 1929, by transfinite induction along a well-ordering of $A$ instead of Zorn's lemma.
:::

::: exercise exr:prsp-compute-65 {level=2 compute=true}
Use @alg:prsp-fibre-zx to list the primes of $\mathbb{Z}[x]$ that contain both $65$ and $x^2 + 1$. Check that there are four and that all of them are maximal.
:::

::: exercise exr:prsp-lean {level=2 lean=true}
In Mathlib the nilradical of a commutative ring `R` is `nilradical R`, and `sInf` of a set of ideals is their intersection. Prove @thm:prsp-nilradical in this form with `nilradical_eq_sInf`.

```lean
import Mathlib

example (R : Type*) [CommRing R] :
    nilradical R = sInf {J : Ideal R | J.IsPrime} := by
  sorry
```
:::

::: lean exr:prsp-lean
:::
