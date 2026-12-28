---
title: Čech cohomology
---

Is there a polynomial $f$ in $x$ and $y$, divided by a power of $x$, and a polynomial $g$, divided by a power of $y$, with
$$ \frac{1}{xy} = \frac{f(x, y)}{x^a} - \frac{g(x, y)}{y^b} \ ? $$
No. In the first fraction all monomials have a nonnegative exponent of $y$, and in the second one all have a nonnegative exponent of $x$. The monomial $x^{-1}y^{-1}$ has neither. @fig:cech-punctured shows the exponents: the two fractions reach three quarters of the lattice, and the fourth quarter is missing.

::: figure fig:cech-punctured {fig=g14-cech-punctured width=0.85}
The monomials $x^ay^b$, each at its place $(a, b)$. Functions on the part $x \neq 0$ of the plane use the places with $b \geq 0$. Functions on the part $y \neq 0$ use the places with $a \geq 0$. On the overlap all places are allowed. No sum of the first two kinds has a monomial with $a \leq -1$ and $b \leq -1$. On the line $a + b = -d$ there are $d - 1$ such places.
:::

The parts $x \neq 0$ and $y \neq 0$ of the plane cover the plane without the origin. A fraction on the overlap that is no difference of functions on the parts is an obstacle, as in Chapter 1. So the missing monomials should be the group $H^1$ of the plane without the origin. This is true, and it is a computation with polynomials only. No injective or flasque sheaf appears in it.

The reason is one theorem: on an affine scheme a quasi-coherent sheaf has no higher cohomology. So a cover by affine open sets carries no hidden information, and the sections on the pieces and on their intersections determine all groups $H^i$. In this chapter we prove the theorem for every ring. Then we compute.

## Goals

After this chapter you can:

- write the Čech complex of a cover and compute its cohomology with monomials;
- prove that quasi-coherent sheaves on an affine scheme have no higher cohomology, and use it for every affine cover of a separated scheme;
- decide with one cohomology group whether a scheme is affine;
- compute higher direct images on affine open sets, and move them through a flat base change;
- multiply classes with the cup product, and find the cohomology of a product of two schemes over a field.

## Prerequisites

From Chapter 1 you need the cohomology of modules (@thm:shfc-compare), the functorial flasque resolution of Godement (@prop:shfc-godement), nilpotent functions (@prop:shfc-thickening) and higher direct images (@prop:shfc-direct-image, @cor:shfc-leray).

From A10 you need complexes, homotopies and double complexes (Chapter 1, @cor:chcx-rows-qis), long exact sequences (Chapter 2) and the pullback of classes and the Mayer-Vietoris sequence (@prop:drvf-pullback, @thm:drvf-mayer-vietoris). You also need the Künneth theorem for complexes (@thm:exto-kunneth) and the [[cech-complex-cover|Čech complex]] with its [[cech-to-derived-spectral-sequence|spectral sequence]] (@thm:grss-cech).

From G13 you need quasi-coherent sheaves (@thm:qcoh-affine, @cor:qcoh-sections-exact, @prop:qcoh-operations, @thm:qcoh-closed, @thm:qcoh-direct-image), quasi-compact and quasi-separated schemes (@def:schm-qcqs), the criterion @thm:schm-affine-criterion, the punctured plane (@prop:aff-punctured), separated schemes (@prop:vlc-affine-intersection, @prop:vlc-separated-rules), fibre products (@lem:fpr-affine, @lem:fpr-open) and flat morphisms (@prop:flm-affine). From A7 you need localization, flat modules and faithful flatness (@def:flt-faithfully-flat). One exercise uses the primes of height one of a normal domain (@eq:lbd-intersection).
