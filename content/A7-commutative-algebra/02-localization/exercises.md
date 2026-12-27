---
title: Exercises
---

::: exercise exr:lclz-z6 {level=1}
Let $S = \{1, 2, 4\}$ in $\mathbb{Z}/6$. Show that the map $S^{-1}(\mathbb{Z}/6) \to \mathbb{Z}/3$ of @thm:lclz-universal is an isomorphism. Find $1/2$ and $5/4$ as elements of $\mathbb{Z}/3$.
:::

::: exercise exr:lclz-odd {level=1}
Let $S$ be the set of the odd integers. Show that $S^{-1}\mathbb{Z} = \mathbb{Z}_{(2)}$, and find its prime ideals with @thm:lclz-prime-correspondence.
:::

::: exercise exr:lclz-nilpotent {level=1}
Show that $A_f = 0$ exactly when $f$ is nilpotent.
:::

::: exercise exr:lclz-residue {level=1}
Find the residue fields of the primes $(0)$, $(3)$, $(x)$ and $(3, x)$ of $\mathbb{Z}[x]$.
:::

::: exercise exr:lclz-away-quotient {level=2}
Prove @prop:lclz-away-quotient. Build the inverse map from the map $A[x] \to A_f$ that sends $x$ to $1/f$.
:::

::: exercise exr:lclz-z12 {level=2}
Show that $(\mathbb{Z}/n)_{(p)} \cong \mathbb{Z}/p^e$ for a prime $p \mid n$, where $p^e$ is the largest power of $p$ that divides $n$. List the localizations of $\mathbb{Z}/12$ at all its primes.
:::

::: exercise exr:lclz-radical {level=2}
Prove part 4 of @prop:lclz-operations: $S^{-1}\operatorname{rad}(I) = \operatorname{rad}(S^{-1}I)$.
:::

::: exercise exr:lclz-support-qz {level=2}
Show that $\operatorname{Supp}_{\mathbb{Z}}(\mathbb{Q}/\mathbb{Z})$ is the set of the nonzero primes, and that this set is not closed in $\operatorname{Spec}\mathbb{Z}$. Find $\operatorname{Ann}(\mathbb{Q}/\mathbb{Z})$.
:::

::: exercise exr:lclz-ann-local {level=2}
Let $M$ be a finitely generated $A$-module. Show that $S^{-1}\operatorname{Ann}(M) = \operatorname{Ann}(S^{-1}M)$. Show that this fails for $M = \mathbb{Q}/\mathbb{Z}$ and $S = \mathbb{Z} \setminus \{0\}$.
:::

::: exercise exr:lclz-domain-not-local {level=2}
Let $k$ be a field. Show that every localization of $k \times k$ at a prime is a field, and that $k \times k$ is not a domain. So being a domain is not a local property.
:::

::: exercise exr:lclz-prime-correspondence {level=3}
Prove @thm:lclz-prime-correspondence. For a prime $\mathfrak{p}$ that misses $S$, show that $a/s \in S^{-1}\mathfrak{p}$ implies $a \in \mathfrak{p}$, and that $S^{-1}\mathfrak{p}$ is prime.
:::

::: exercise exr:lclz-fitting-generators {level=3}
Prove @prop:lclz-fitting-generators in the two steps given after it.
:::

::: exercise exr:lclz-product-fields {level=3}
Let $A = \prod_{n \ge 1} \mathbb{F}_2$.

1. Show that every element of $A$ is idempotent, and that $A$ is not Noetherian.
2. Show that every prime of $A$ is maximal, and that $A_{\mathfrak{p}} \cong A/\mathfrak{p} \cong \mathbb{F}_2$ for each prime $\mathfrak{p}$.
:::

::: exercise exr:lclz-sqrt-5 {level=3}
Find the fibres of $\mathbb{Z} \to \mathbb{Z}[\sqrt{-5}]$ over $2$, $3$ and $5$, with their fibre rings. Which fibres contain a nonzero nilpotent? Show that the point over $2$ is the ideal $(2, 1 + \sqrt{-5})$.
:::

::: exercise exr:lclz-krull {level=4 source=krull1938}
Krull called a Noetherian ring with one maximal ideal a Stellenring, a ring of a place, and built the theory of dimension on these rings.

1. Show that $\dim A = \sup_{\mathfrak{m}} \dim A_{\mathfrak{m}}$, over the maximal ideals $\mathfrak{m}$ of $A$.
2. For $A = k[x_1, \dots, x_n]$ and the maximal ideal $\mathfrak{m}$ of a point $a \in k^n$, describe the elements of $A_{\mathfrak{m}}$ as functions near $a$. Explain why the name fits.
:::

::: exercise exr:lclz-chevalley {level=4 source=chevalley1943}
Let $V$ be an affine variety over an algebraically closed field $k$, with coordinate ring $A$, and let $P$ be a point with maximal ideal $\mathfrak{m}$. Assume that $A$ is a domain with field of fractions $K$. A rational function $f \in K$ is defined at $P$ when $f = g/h$ with $g, h \in A$ and $h(P) \neq 0$.

1. Show that $A_{\mathfrak{m}}$ is the ring of the rational functions defined at $P$. This is the local ring of $V$ at $P$, and Chevalley named such rings local rings.
2. Show that $\bigcap_{\mathfrak{m}} A_{\mathfrak{m}} = A$ inside $K$: a function defined at every point lies in $A$.
:::

::: exercise exr:lclz-compute-360 {level=2 compute=true}
Use @alg:lclz-zn-local and @alg:lclz-fraction to find the localizations of $\mathbb{Z}/360$ at its primes. Check that the map $\mathbb{Z}/360 \to \prod_p (\mathbb{Z}/360)_{(p)}$ is a bijection, and find the image of $100$.
:::

::: exercise exr:lclz-lean {level=2 lean=true}
In Mathlib the localization of `R` at a prime `P` is `Localization.AtPrime P`. Prove @prop:lclz-local in the form that this ring is local.

```lean
import Mathlib

example (R : Type*) [CommRing R] (P : Ideal R) [P.IsPrime] :
    IsLocalRing (Localization.AtPrime P) := by
  sorry
```
:::

::: lean exr:lclz-lean
:::
