---
title: "Riemann-Roch for surfaces"
---

For each prime $p$ from $5$ to $47$ we take all smooth curves $y^2 = x^3 + ax + b$ over $\mathbb{F}_p$ and count their points, with the one point at infinity. The numbers fill a band around $p + 1$ of the width $4\sqrt{p}$, and none of them leaves it (@fig:rrsf-weil). Why does the square root of $p$ appear?

::: figure fig:rrsf-weil {fig=g14-rrsf-weil width=0.98}
The numbers of points of all smooth curves $y^2 = x^3 + ax + b$ over $\mathbb{F}_p$, for the primes $5 \leq p \leq 47$. They lie between the two dashed curves $p + 1 \pm 2\sqrt{p}$, and each whole number between them occurs.
:::

The answer comes from a surface. The points of $C$ over $\mathbb{F}_p$ are the common points of two curves on $C \times C$, the diagonal and the graph of the Frobenius morphism. On a surface any two curves have an intersection number, also a curve with itself. These numbers form a quadratic form with one positive square. An inequality for such a form gives the square root.

We define the intersection number by Euler characteristics, so no curve must be moved. Then the theorem of Riemann and Roch for surfaces takes a few lines, and the work goes into its uses. It gives the genus of a curve on a surface, the sign of the form and a test for ample divisors with numbers only.

The blow-up of a point is the example that goes with us through the chapter. It adds a curve with self-intersection number $-1$. Six blow-ups of the plane explain the $27$ lines on a cubic surface.

## Goals

After this chapter you can:

- compute intersection numbers on a surface, also for a curve with itself;
- use the theorem of Riemann and Roch to find curves in a given class;
- find the arithmetic genus of a curve from its class;
- follow curves, the Picard group and the canonical divisor through a blow-up;
- state and prove the Hodge index theorem;
- decide with intersection numbers if a divisor is ample;
- prove the Weil bound for the number of points of a curve over a finite field;
- find the irregularity, the geometric genus and $K^2$ of the standard surfaces.

## Prerequisites

From Chapter 1 you need the spectral sequence of a direct image (@cor:shfc-leray).

From Chapter 2 you need products (@thm:cech-kunneth), the projection formula (@prop:cech-projection) and flat base change (@thm:cech-flat-base-change).

From Chapter 3 you need the cohomology of $\mathbb{P}^n$ and of projective bundles (@thm:cpsp-cohomology, @cor:cpsp-numbers, @thm:cpsp-projective-bundle), hypersurfaces (@prop:cpsp-hypersurface) and @eq:cpsp-euler-sequence.

From Chapter 4 you need Euler characteristics (@prop:sfin-euler) and the arithmetic genus (@def:sfin-arithmetic-genus, @eq:sfin-plane-genus). You also need @thm:sfin-serre, @thm:sfin-proper, @cor:sfin-functions and ample sheaves (@thm:sfin-ample, @prop:sfin-ample-finite).

From Chapter 5 you need duality on a smooth projective scheme (@cor:sdua-smooth, @prop:sdua-cm-rules).

From Chapter 6 you need the degree on a curve (@def:rrcv-degree, @thm:rrcv-degree, @prop:rrcv-pullback, @prop:rrcv-ample, @cor:rrcv-sections), @lem:rrcv-finite and the genus of a singular curve (@prop:rrcv-singular-genus). The examples and solutions also use @thm:rrcv-riemann-roch, @thm:rrcv-hurwitz, @prop:rrcv-genus-zero, @ex:rrcv-genus-two and @ex:rrcv-artin-schreier.

From G13 you need divisors and line bundles (@thm:lbd-cartier-pic, @def:lbd-effective, @thm:lbd-factorial, @prop:lbd-zeros, @prop:lbd-open, @cor:lbd-pic-pn, @prop:lbd-cone, @ex:lbd-projective-cone), maps to projective space (@thm:lbd-maps) and ample sheaves (@def:lbd-ample, @thm:lbd-ample, @lem:lbd-ample-rules). For blow-ups and bundles you need @def:prj-blow-up, @prop:prj-blow-up-pieces, @prop:prj-strict, @prop:prj-segre and @def:fop-projective-bundle. For smooth schemes you need @thm:smo-regular, @def:smo-canonical, @cor:smo-hypersurface, @thm:smo-adjunction, @prop:smo-permanence, @prop:smo-locally-free and @lem:smo-det. One solution uses @prop:vlc-graph.

From A6 you need @thm:jrad-nakayama. From A7 you need regular local rings (@thm:rlr-domain, @prop:rlr-dimension-one, @prop:rlr-quotient, @thm:rlr-graded), @thm:pdec-zero-divisors, @prop:kpit-ufd and @prop:hsam-hypersurface. From A10 you need the Koszul resolution (@thm:exto-koszul-regular).

The chapter starts from cubic surfaces in G7 (@thm:cubs-27, @thm:cubs-five-planes), and two solutions use @thm:cubs-27 and @thm:cubs-six-points. It compares its results with G7: Bézout's theorem (@def:bzt-number, @thm:bzt-bezout) and blow-ups of the plane (@cor:blw-negative, @thm:blw-classes, @thm:blw-resolution, @thm:blw-noether). No proof in the text depends on them.
