---
title: Analytic sets
---

The equations $w^2 = z^3$, $zw = 0$ and $x^2 = y^2z$ describe three sets of complex points. @fig:aset-three shows their real points. Each set is smooth at most of its points, and each has bad points: a corner, a crossing, and a whole line where two sheets meet.

::: figure fig:aset-three {fig=n15-aset-three width=1.0 panels=3}
Real points of three sets. Left: the cusp $w^2 = z^3$. Middle: the cross $zw = 0$. Right: the umbrella $x^2 = y^2z$ for $-0.6 \le z \le 1$, with the vertical $z$-axis. For $z < 0$ only the axis has real points.
:::

The implicit function theorem describes a zero set near a point where the derivatives of the equations are linearly independent. What can we say at the other points? Which points are smooth? How many equations does the set need, and what is its dimension?

The answer in this chapter has two sides. On the side of geometry, a zero set is near each point a finite union of pieces, and each piece lies over an open set of some $\mathbb{C}^d$ with finitely many sheets. On the side of algebra, the set determines an ideal of germs. The last chapter showed that these ideals behave well, and here a theorem of Rückert says that the ideal and the set contain the same information, up to powers. With both sides together we study whole sets. The last goal is the theorem of Chow: in projective space each analytic set is given by polynomials.

## Goals

After this chapter you can:

- find the regular points and the irreducible components of a zero set;
- prove that an injective holomorphic map between open sets of $\mathbb{C}^n$ has a holomorphic inverse;
- describe an irreducible germ by coordinates in which it is a covering with finitely many sheets;
- decide which functions vanish on a zero set, and compute its dimension in four ways;
- extend holomorphic functions over sets of small dimension;
- find polynomial equations for a set in projective space from its projections.

## Prerequisites

Chapter 1: @def:hsev-submanifold, @prop:hsev-equations, @thm:hsev-equivalent, @thm:hsev-identity, @thm:hsev-inverse, @thm:hsev-maximum. Chapter 2: @thm:hart-riemann, @cor:hart-connected.

Chapter 7, almost all of it: @cor:wprp-families, @lem:wprp-regular, @lem:wprp-good, @thm:wprp-preparation, @thm:wprp-division, @thm:wprp-noetherian, @cor:wprp-dimension, @lem:wprp-factors, @prop:wprp-coprime, @prop:wprp-discriminant, @lem:wprp-hensel, @thm:wprp-noether, @ex:wprp-umbrella, @ex:wprp-split.

N5: @prop:argp-univalent-derivative, @prop:cif-integral-holomorphic, @thm:laur-riemann-removable. A4: @thm:noeth-hilbert-basis, @prop:pring-irreducible-over-fraction-field. A5: @thm:sepn-primitive-element, @thm:sepn-multiple-root, @thm:splf-symmetric-fundamental.

A7: @def:prsp-krull-dimension, @thm:intx-integral-criteria, @cor:intx-dimension, @prop:pdec-minimal-exists, @prop:hsam-hypersurface, @thm:hsam-dimension.

In this chapter $n \ge 1$, and $\Omega$ is an open set in $\mathbb{C}^n$. A domain is open, connected and not empty. Polydiscs have the center $0$ if no other center is named. For a number $d$ with $0 \le d \le n$ we write $z' = (z_1, \dots, z_d)$ and $z'' = (z_{d + 1}, \dots, z_n)$. In Chapter 7 $z'$ had $n - 1$ coordinates. The space $\mathbb{C}^0$ is one point.

The programs are in `examples/N15/analytic-sets/`.
