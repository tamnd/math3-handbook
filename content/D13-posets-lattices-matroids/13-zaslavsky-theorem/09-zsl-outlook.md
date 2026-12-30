---
title: Beyond the real numbers
---

Regions need the order of the real numbers: a point lies on one side of a hyperplane or on the other. Over the complex numbers a hyperplane does not cut space into pieces, but the characteristic polynomial still counts something. This section states that result, and then says in words what else a real arrangement gives.

## The complement of a complex arrangement

Let $\mathcal{A}$ be a finite set of hyperplanes of $\mathbb{C}^{\ell}$ that all contain $0$, and let $M_{\mathcal{A}} = \mathbb{C}^{\ell} \setminus \bigcup \mathcal{A}$ be its complement. Topology attaches to $M_{\mathcal{A}}$ its *Betti numbers* $b_0(M_{\mathcal{A}}), b_1(M_{\mathcal{A}}), \dots$, the dimensions of its cohomology groups with complex coefficients, and the *Poincaré polynomial* $\pi(\mathcal{A}, t) = \sum_i b_i(M_{\mathcal{A}}) t^i$. This book does not define cohomology, and it uses none of the facts below in a proof.

::: theorem thm:zsl-orlik-solomon (Orlik and Solomon) {lean="none: stated without proof; the proof needs the cohomology of complex manifolds, which Mathlib does not have in this form"}
Let $\mathcal{A}$ be a central arrangement in $\mathbb{C}^{\ell}$ whose hyperplanes contain $0$, with the intersection lattice $L$, the rank $r(X) = \ell - \dim X$ and $\mu(X) = \mu(\hat{0}, X)$. Then the Poincaré polynomial of $M_{\mathcal{A}}$ is
$$ \pi(\mathcal{A}, t) = \sum_{X \in L} \mu(X) \, (-t)^{r(X)} = (-t)^{\ell} \, \chi(\mathcal{A}, -1/t) . $$ {#eq:zsl-orlik-solomon}
:::

This is (1.4) and Theorem 5.2 of [@orliksolomon1980]. Theorem 5.2 gives more: a presentation of the cohomology ring by generators and relations that depend only on $L$. The second form in @eq:zsl-orlik-solomon follows from @eq:har-characteristic with $\dim X = \ell - r(X)$. By @prop:har-geometric and part 3 of @thm:mfl-sign, $(-1)^{r(X)} \mu(X) > 0$. So
$$ b_i(M_{\mathcal{A}}) = \sum_{r(X) = i} \lvert \mu(X) \rvert , $$
and $b_i(M_{\mathcal{A}})$ is the absolute value of a coefficient of $\chi(\mathcal{A}, t)$. For $\mathcal{B}_{\ell}$ over $\mathbb{C}$, with $\chi = t (t - 1) \cdots (t - \ell + 1)$, this gives Arnold's formula
$$ \pi(\mathcal{B}_{\ell}, t) = (1 + t)(1 + 2t) \cdots (1 + (\ell - 1) t) , $$
which is (1.1) of [@orliksolomon1980].

Let the equations of the hyperplanes have real coefficients, and let $\mathcal{A}_{\mathbb{R}}$ be the real arrangement with the same equations. Then $L$ is the same lattice, and @eq:zsl-mu-sum gives $\pi(\mathcal{A}, 1) = \sum_X \lvert \mu(X) \rvert = R(\mathcal{A}_{\mathbb{R}})$. So the number of real regions is the sum of the complex Betti numbers. Orlik and Solomon call this a coincidence and refer to Zaslavsky for the count [@orliksolomon1980, p. 169]. For $\mathcal{B}_{\ell}$ both sides are $\ell!$. Orlik and Solomon also note that the formula for $\pi(\mathcal{A}, t)$ holds for affine hyperplanes that do not all contain $0$, with the poset of intersections in the place of $L$ [@orliksolomon1980, p. 169].

## Curves in the place of lines

A real arrangement gives more than numbers. Each face has a sign vector in $\{+, 0, -\}^{\mathcal{A}}$ (@sec:zsl-faces), and the set of these sign vectors holds the whole lattice of faces. One can draw curves in the plane, each pair of which cross in exactly one point, in the place of lines. Such curves are *pseudolines*, and they have regions, faces and sign vectors too. *Oriented matroids* take sets of sign vectors with a few axioms as the starting point, in the way that Chapter 8 takes the axioms of independent sets. This book does not treat pseudolines or oriented matroids.
