---
title: Hilbert polynomials
---

Take a twisted cubic in space and press it flat (@fig:hpol-cubics). For each $a \neq 0$ the curve $(s^3 : s^2t : ast^2 : t^3)$ is a twisted cubic. At $a = 0$ its points form a plane cubic with a cusp. Now count. On the twisted cubic the forms of degree $m$ restrict to a space of dimension $3m + 1$, and on the plane cubic to a space of dimension $3m$. The count drops by one at $a = 0$. Yet cohomology says that numbers of this kind do not change in a good family. So where has the $1$ gone?

::: figure fig:hpol-cubics {fig=g14-hpol-cubics width=0.95}
The curves $(s^3 : s^2t : ast^2 : t^3)$ in the chart $t = 1$, where they are $(s^3, s^2, as)$, for $a = 1$, $1/2$ and $1/5$, and the plane limit for $a = 0$. The arrow at the cusp shows the direction out of the plane that the limit keeps.
:::

The function $m \mapsto \chi(\mathcal{F}(m))$ is a polynomial for each coherent sheaf $\mathcal{F}$ on a projective scheme. This Hilbert polynomial knows the dimension of the support, the degree and the arithmetic genus. It is the same for all members of a flat family. Over an integral base the converse holds too: if the polynomial is constant, the family is flat. So one polynomial decides if a limit is the right one, and it finds the missing $1$.

The chapter also asks how far such polynomials reach. With several line bundles on a proper scheme we get a polynomial in several variables. Its top coefficients are intersection numbers, in every dimension and without any smoothness. An ideal and its initial ideal have the same polynomial, so each Hilbert polynomial comes from a finite set of monomials.

At the end the polynomial gives bounds. An integral curve of degree $d$ in projective space has arithmetic genus at most $(d - 1)(d - 2)/2$. All closed subschemes with one given polynomial have a common bound for the degrees of their equations. This is the first step towards a space whose points are these subschemes.

## Goals

After this chapter you can:

- compute the Hilbert polynomial of a curve or of a finite scheme, and read off its degree and arithmetic genus;
- say from which degree on the Hilbert function equals the polynomial, and what the difference measures;
- compute intersection numbers of line bundles on a proper scheme from Euler characteristics;
- decide with the Hilbert polynomial if a family over an integral base is flat, and prove that a list of equations defines a flat limit;
- degenerate a projective scheme to a monomial one;
- bound the genus of a curve by its degree, and the regularity of an ideal sheaf by its Hilbert polynomial.

## Prerequisites

From A7 you need associated primes (@prop:pdec-ass-finite), the Hilbert polynomial of a graded module (@thm:hsam-hilbert), dimension after division by one element (@prop:hsam-hypersurface), flat modules over a local ring (@thm:flt-local-free) and Gröbner bases (@prop:grob-exists, @prop:grob-macaulay). Section 9.4 proves the statement @thm:flt-hilbert-polynomial. The definition for projective varieties in G7 is @def:bzt-hilbert-polynomial.

From G13 you need the dimension of schemes over a field (@prop:mph-dimension), extension of sections (@lem:qcoh-extend), ample line bundles (@thm:lbd-ample, @prop:prj-quasi-proper), smooth points (@prop:smo-fields, @thm:smo-regular) and flat limits (@thm:flm-limit). Two examples there are close to ours (@ex:flm-cubic, @ex:flm-lines).

From Chapters 1 to 3 you need direct images (@cor:shfc-leray, @prop:cech-projection), base change and products (@thm:cech-flat-base-change, @thm:cech-kunneth) and the numbers of $\mathcal{O}(m)$ (@eq:cpsp-euler, @cor:cpsp-numbers, @thm:cpsp-projective-bundle).

From Chapter 4 you need Serre's theorems (@thm:sfin-serre, @thm:sfin-gamma-star), finiteness (@thm:sfin-proper), the Euler characteristic (@lem:sfin-devissage, @prop:sfin-euler), regularity (@thm:sfin-mumford, @cor:sfin-equations) and three calculations (@ex:sfin-plane-curves, @ex:sfin-double-line, @ex:sfin-regularities).

From Chapter 6 you need degrees on curves (@def:rrcv-degree, @thm:rrcv-degree, @prop:rrcv-pullback) and, in one solution, @lem:rrcv-finite. Chapter 8 gives the constant polynomial of a flat family (@cor:cohb-hilbert). We compare with the numbers on a surface in Chapter 7 (@def:rrsf-intersection, @prop:rrsf-ruled, @thm:rrsf-nakai-moishezon). Only the comparison in Section 9.3 uses them.
