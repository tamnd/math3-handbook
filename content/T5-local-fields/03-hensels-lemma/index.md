---
title: Hensel's lemma
---

Modulo $2$ the polynomial $P(x) = x^3 + x^2 - 2x + 8$ is equal to $x^2(x + 1)$. So it has the simple root $1$ and the double root $0$ there. In $\mathbb{Z}_2$ it has three different roots. @fig:lhen-opening follows them through the powers of $2$: two of them are equal modulo $2$ and part modulo $4$.

::: figure fig:lhen-opening {fig=t5-lhen-opening width=0.95}
The residue classes modulo $2, 4, 8, \dots, 256$ that contain a root of $P(x) = x^3 + x^2 - 2x + 8$ in $\mathbb{Z}_2$. The odd root has its own class from the start. The two even roots lie in the same class modulo $2$ and in different classes modulo $4$.
:::

A polynomial equation over $\mathbb{Z}_p$ has a finite shadow, the same equation modulo $p$. In many cases the shadow decides. If a polynomial has a simple root modulo $p$, then it has a root in $\mathbb{Z}_p$. The proof corrects one digit after the other, and each correction is a linear equation.

This chapter carries the idea as far as it goes. We lift factorizations and not only roots, over every complete field with a nonarchimedean absolute value. We solve several equations in several unknowns. We measure what is lost when the reduction has a multiple root. At the end we ask which rings, complete or not, have the property that makes all this work.

## Goals

After this chapter you can:

- lift a factorization modulo $\pi$ into coprime factors to the ring $\mathcal{O}_K$, and prove that this works for dense value groups too;
- read from the first and the last coefficient whether an irreducible polynomial is integral;
- decide which elements near $1$ are $m$-th powers, and find all roots of unity of order prime to $p$ in a local field;
- solve a system of equations by Newton's method, and find factors that are not coprime modulo $\pi$;
- count the solutions of an equation modulo $\pi^m$ above the smooth solutions modulo $\pi$;
- say what a henselian ring is, and give one that is not complete;
- factor a polynomial over $\mathbb{Z}$ by a computation modulo one prime.

## Prerequisites

From Chapter 1 you need the [[valuation-ring|valuation ring]] $\mathcal{O}_K$, its maximal ideal $\mathfrak{m}_K$, the residue field $k$ (@sec:labs-valuation) and the Gauss norm (@thm:labs-gauss-norm). From Chapter 2 you need [[local-field|local fields]] and the compactness of $\mathcal{O}_K$ (@thm:lcmp-locally-compact). From T2 you need [[hensel-lemma-p-adic|Hensel's lemma for p-adic integers]] in the form of @thm:padl-hensel. From A5 you need the [[resultant]] (@def:splf-resultant) and symmetric polynomials.

In this chapter $K$ is a field with a nonarchimedean absolute value $\lvert x \rvert$, which can be trivial. We write $\mathcal{O}$ for $\mathcal{O}_K$ and $\mathfrak{m}$ for $\mathfrak{m}_K$. A bar means reduction modulo $\mathfrak{m}$, so $\bar f \in k[x]$ is the reduction of $f \in \mathcal{O}[x]$. The Gauss norm $\lVert f \rVert$ is the largest absolute value of a coefficient of $f$. The letter $f$ is a polynomial here, and residue degrees come only in Chapter 5.
