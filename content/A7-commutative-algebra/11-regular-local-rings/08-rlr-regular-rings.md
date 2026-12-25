---
title: Regular rings
label: sec:rlr-regular-rings
---

## All points at once

::: definition def:rlr-regular-ring (Regular ring)
A Noetherian ring $A$ is a **regular ring** if $A_{\mathfrak{p}}$ is a regular local ring for every prime ideal $\mathfrak{p}$ of $A$.
:::

::: lean def:rlr-regular-ring
:::

The definition asks about all primes and not only the maximal ones. For a ring of dimension $1$ the difference is small. Let $A$ be a Noetherian domain of dimension $1$. Its localization at $0$ is a field, which is regular. By @prop:rlr-dimension-one the localizations at the maximal ideals are regular exactly when they are DVRs. So $A$ is regular exactly when all these localizations are DVRs. Section 10.4 calls such a ring a Dedekind domain (@prop:dede-local), and no proof in this chapter uses this. The ring $\mathbb{Z}[\sqrt{-5}]$ is regular, though it has no unique factorization. The ring $\mathbb{Z}[\sqrt{-3}]$ is not regular.

::: proposition prop:rlr-polynomial (Polynomial rings over regular rings)
If $A$ is a regular ring, then so is $A[x]$. In particular $k[x_1, \dots, x_n]$ and $\mathbb{Z}[x_1, \dots, x_n]$ are regular rings, for every field $k$.
:::

::: proof
The ring $A[x]$ is Noetherian. Let $\mathfrak{q}$ be a prime of $A[x]$ and $\mathfrak{p} = \mathfrak{q} \cap A$. The elements of $A \setminus \mathfrak{p}$ are not in $\mathfrak{q}$, so $A[x]_{\mathfrak{q}}$ is a localization of $A_{\mathfrak{p}}[x]$, at the prime that $\mathfrak{q}$ generates. The ring $A_{\mathfrak{p}}$ is regular by hypothesis. So we may assume that $A$ is a regular local ring with maximal ideal $\mathfrak{p}$, residue field $\kappa$ and dimension $d$. We compare generators of $\mathfrak{q}$ with a chain of primes below it.

The ring $A[x]/\mathfrak{p}A[x] = \kappa[x]$ is a principal ideal domain, and the image of $\mathfrak{q}$ in it is a prime ideal.

*The image is $0$.* Then $\mathfrak{q} = \mathfrak{p}A[x]$ has $d$ generators. Let $\mathfrak{p}_0 \subset \dots \subset \mathfrak{p}_d = \mathfrak{p}$ be a chain of primes of $A$. The ideals $\mathfrak{p}_iA[x]$ are prime, since $A[x]/\mathfrak{p}_iA[x] = (A/\mathfrak{p}_i)[x]$ is a domain. They are different, since $\mathfrak{p}_iA[x] \cap A = \mathfrak{p}_i$. So $\dim A[x]_{\mathfrak{q}} \ge d$.

*The image is $(\bar h)$ with $\bar h \ne 0$.* Then $\mathfrak{q} = \mathfrak{p}A[x] + (h)$ for a lift $h$ of $\bar h$ in $\mathfrak{q}$, and $\mathfrak{q}$ has $d + 1$ generators. The chain above and the step $\mathfrak{p}A[x] \subset \mathfrak{q}$ give $\dim A[x]_{\mathfrak{q}} \ge d + 1$.

In both cases the maximal ideal of $A[x]_{\mathfrak{q}}$ has no more generators than the dimension. So this local ring is regular. Fields and $\mathbb{Z}$ are regular rings, and induction on $n$ gives the last claim.
:::

::: lean prop:rlr-polynomial
:::

For $k[x_1, \dots, x_n]$ this gives again that the local rings in @prop:rlr-polynomial-local are regular, and it covers the primes that are not maximal. The proof uses that $A_{\mathfrak{p}}$ is regular for each prime $\mathfrak{p}$, and this is the definition.

## Two theorems of homological algebra

Is a regular local ring a regular ring? The question is whether its localizations at smaller primes are regular. A prime $\mathfrak{p}$ of $A$ can need many more generators than its height, and it is not clear that $\mathfrak{p}A_{\mathfrak{p}}$ needs fewer.

- Serre's theorem: if $A$ is a regular local ring and $\mathfrak{p}$ is a prime of $A$, then $A_{\mathfrak{p}}$ is a regular local ring.
- The theorem of Auslander and Buchsbaum: every regular local ring is a unique factorization domain [@auslanderbuchsbaum1959].

We state both without proof. A16 proves them. There Serre characterizes regular local rings by the existence of finite free resolutions for all finitely generated modules, and this property passes to localizations. By Serre's theorem a Noetherian ring is regular as soon as its localizations at the maximal ideals are regular. So a variety that is regular at all its points has a regular coordinate ring. For the twisted cubic we see this directly, since $k[X] \cong k[t]$. No proof in this chapter uses either theorem.

In dimension $1$ the second theorem says that a DVR is a unique factorization domain, which @lem:dede-powers shows. For dimension $2$, @exr:rlr-ufd gives a proof with the methods of this book. By @prop:kpit-ufd the theorem says that every prime of height $1$ in a regular local ring is principal. On a regular variety each hypersurface is given by one equation near each point.

@fig:rlr-map collects the results of the chapter.

::: figure fig:rlr-map {fig=a7-rlr-map width=0.95}
The results of the chapter. A regular local ring is one with $\dim A = \operatorname{edim} A$. An arrow both ways leads to an equivalent condition, and an arrow one way leads to a consequence. The rank condition is for a point of a variety as in @thm:rlr-jacobian. The two theorems in dashed boxes are stated without proof.
:::

::: check chk:rlr-regular-rings
1. Is $\mathbb{Z}/6$ a regular ring? Is $\mathbb{Z}/4$?
2. In the proof of @prop:rlr-polynomial, which case holds for $A = \mathbb{Z}_{(p)}$ and $\mathfrak{q} = (p, x^2 + 1)$, when $x^2 + 1$ is irreducible modulo $p$?
3. Where does @exr:rlr-ufd need dimension $2$?
:::
