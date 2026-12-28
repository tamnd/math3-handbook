---
title: The cohomology of projective space
---

There are $\binom{m+2}{2} = \frac{(m+2)(m+1)}{2}$ monomials of degree $m$ in three variables. The formula is a polynomial in $m$, so we can also put in negative numbers:

| $m$ | $-6$ | $-5$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\binom{m+2}{2}$ | $10$ | $6$ | $3$ | $1$ | $0$ | $0$ | $1$ | $3$ | $6$ | $10$ | $15$ |

There are no monomials of degree $-5$. But the value $6$ is a positive whole number, so it looks like the answer to some counting question. What does it count?

It counts the dimension of $H^2(\mathbb{P}^2, \mathcal{O}(-5))$, and a basis is the set of the six monomials $x^{-a}y^{-b}z^{-c}$ with $a, b, c \geq 1$ and $a + b + c = 5$ (@fig:cpsp-plane). The right half of the table is $H^0$, the left half is $H^2$, and the polynomial is the Euler characteristic.

::: figure fig:cpsp-plane {fig=g14-cpsp-plane width=0.9}
The numbers $h^0(\mathbb{P}^2, \mathcal{O}(m))$ to the right and $h^2(\mathbb{P}^2, \mathcal{O}(m))$ to the left. The curve is $\frac{(m+2)(m+1)}{2}$. The picture is symmetric about $m = -\frac{3}{2}$. At $m = -1$ and $m = -2$ all groups are $0$.
:::

On $\mathbb{P}^n$ it is the same: only $H^0$ and $H^n$ of $\mathcal{O}(m)$ can be nonzero, both have bases of monomials, and the two bases are dual to each other. This is one computation with a complex of monomials, and it holds over every ring. In this chapter we use it for complete intersections, for differential forms, for vector bundles on the line, and for projective bundles over any base.

## Goals

After this chapter you can:

- write bases of all groups $H^i(\mathbb{P}^n_A, \mathcal{O}(m))$ over any ring $A$, and pair $H^0$ with $H^n$;
- compute the cohomology of $\mathcal{O}_X(m)$ for a complete intersection $X$, and decide with it that some curves are no complete intersections;
- find all numbers $h^q(\mathbb{P}^n, \Omega^p(m))$ from the Koszul complex;
- split a vector bundle on $\mathbb{P}^1$ into line bundles, by a proof and by a matrix algorithm, and test on $\mathbb{P}^n$ if a bundle splits;
- find the higher direct images of $\mathcal{O}(m)$ for a projective bundle.

## Prerequisites

From Chapter 1 you need the vanishing above the dimension (@thm:shfc-vanishing), the cohomology of a sheaf on a closed subset (@eq:shfc-closed) and higher direct images (@cor:shfc-leray). You also need extensions as classes in $H^1$ (@prop:shfc-ext-one) and line bundles on thickenings (@prop:shfc-thickening-picard). From Chapter 2 you need the alternating Čech complex of an affine cover (@prop:cech-alternating, @thm:cech-compare, @cor:cech-bound) and its pullback (@eq:cech-pullback). You also need direct images (@thm:cech-direct-image, @prop:cech-projection), flat base change (@thm:cech-flat-base-change) and cup products (@eq:cech-cup).

From G13 you need the sheaf of a graded module and twisting sheaves (@def:qcoh-graded, @lem:qcoh-graded-pieces, @thm:qcoh-serre), Nakayama's lemma for sheaves (@prop:qcoh-nakayama) and the dimension of schemes over a field (@prop:mph-dimension, @prop:mph-dimension-local). You also need line bundles on $\mathbb{P}^n$ (@cor:lbd-pic-pn) and projective bundles (@def:fop-projective-bundle, @pit:fop-bundle). For differentials you need the Euler sequence and the canonical sheaf (@thm:smo-euler, @lem:smo-det, @def:smo-canonical, @thm:smo-adjunction) and the conormal sequence (@eq:smo-conormal-exact).

From A6 you need bases of exterior powers and determinants (@thm:talg-exterior-basis, @prop:talg-det-top), and surjective endomorphisms of finite modules (@prop:talg-surjective-injective). From A10 you need the Koszul complex of a regular sequence (@eq:exto-koszul-d, @thm:exto-koszul-regular). From A4 you need modules over a principal ideal domain (@cor:snf-torsion-free) and unique factorization in polynomial rings (@cor:pring-z-ufd). From A7 you need the dimension of $A/(f)$ (@prop:hsam-hypersurface).

Some places compare with examples of Chapter 2 (@ex:cech-line, @ex:cech-three-pieces, @ex:cech-pairing, @ex:cech-not-flat, @ex:cech-plane-curve), the twisted cubic (@ex:lbd-twisted-cubic) and the genus in G7 (@thm:cdiv-plane-genus).
