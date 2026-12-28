---
title: "Riemann-Roch for curves"
---

Take a smooth projective curve $C$ and a point $P$ on it. For each $n$ we count the functions that have a pole of order at most $n$ at $P$ and no other pole. On the line the number is $n + 1$. On the curve $y^2 = x^5 + 1$ with its one point at infinity, the count misses a step twice (@fig:rrcv-gaps). After that it grows by one each time, and it stays two below the count on the line. What do the two missing steps measure?

::: figure fig:rrcv-gaps {fig=g14-rrcv-gaps width=0.95}
The dimension of $L(nP)$ for the point at infinity of $y^2 = x^5 + 1$. No function has a pole of order $1$ or $3$ there. The dashed line is $n + 1 - g$ with $g = 2$, and from $n = 3$ on it gives the dimension.
:::

They measure the genus $g = h^1(C, \mathcal{O}_C)$, which belongs to the curve and not to the point. The theorem of Riemann and Roch gives the dimension of the space of sections for every line bundle. It is $d + 1 - g$ for a line bundle of degree $d$, plus the dimension of a space of differential forms with prescribed zeros.

With cohomology the theorem falls into two halves. The first is $\chi(\mathcal{L}) = d + 1 - g$, and we make it a definition of $d$. The work lies in the rules that compute this degree. The second is the duality of Chapter 5, which turns $H^1$ into forms. Neither half needs a smooth curve or an algebraically closed field.

Then we embed curves in projective space and study singular curves, maps between curves, canonical curves and vector bundles.

## Goals

After this chapter you can:

- compute the degree of a vector bundle on any projective curve over a field;
- state and prove the theorem of Riemann and Roch for locally free sheaves;
- decide from the degree if a line bundle is ample, globally generated or very ample;
- describe the curves of genus $0$, and those of genus $1$ with a rational point, over any field;
- find the genus, the Picard group and the dualizing sheaf of a curve with nodes and cusps;
- use Hurwitz's formula in every characteristic;
- find equations of canonical curves of genus $3$, $4$ and $5$.

## Prerequisites

From Chapter 1 you need direct images (@prop:shfc-direct-image, @cor:shfc-leray), the Picard group as an $H^1$ (@cor:shfc-picard) and extensions (@prop:shfc-ext-one).

From Chapter 2 you need @thm:cech-compare, the projection formula (@prop:cech-projection) and flat base change (@thm:cech-flat-base-change). The solutions also use products (@thm:cech-kunneth).

From Chapter 3 you need @cor:cpsp-numbers, complete intersections (@thm:cpsp-intersection) and bundles on the line (@def:cpsp-splitting-type, @thm:cpsp-splitting).

From Chapter 4 you need Euler characteristics (@prop:sfin-euler), dévissage (@lem:sfin-devissage) and the arithmetic genus (@def:sfin-arithmetic-genus, @eq:sfin-plane-genus). You also need @thm:sfin-serre, @thm:sfin-proper, @cor:sfin-functions and ample sheaves (@thm:sfin-ample, @prop:sfin-ample-finite, @cor:sfin-ample-reduced).

From Chapter 5 you need the dualizing sheaf (@def:sdua-dualizing, @cor:sdua-smooth, @eq:sdua-hypersurface, @eq:sdua-complete-intersection, @prop:sdua-finite) and duality (@prop:sdua-cm-rules, @thm:sdua-duality). You also need residues (@prop:sdua-repartitions, @thm:sdua-residues, @ex:sdua-node-cusp).

From G13 you need line bundles and divisors (@thm:lbd-cartier-pic, @thm:lbd-factorial, @prop:lbd-zeros, @thm:lbd-maps, @thm:lbd-ample, @lem:lbd-ample-rules). For morphisms you need @prop:mph-closed-points, @thm:mph-fibre-dimension, @thm:mph-normalization, @thm:mph-affine-local, @prop:vlc-constants, @prop:vlc-proper-rules, @prop:qcoh-nakayama, @thm:qcoh-serre and @ex:flm-conic. For differentials you need @lem:smo-det, @prop:smo-fields and @thm:smo-sequences.

From A6 you need @thm:flen-length-additive and @thm:jrad-nakayama, and from A7 @thm:pdec-zero-divisors and @prop:kpit-avoidance.

The chapter compares its results with G7: divisors (@thm:cdiv-degree, @thm:cdiv-riemann-roch, @thm:cdiv-hurwitz), repartitions (@def:cdiv-repartition, @def:cdiv-index, @prop:cdiv-index, @prop:cdiv-canonical) and plane curves (@def:blw-delta, @thm:blw-genus). No proof here depends on them.
