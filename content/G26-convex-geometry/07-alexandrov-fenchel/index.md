---
title: The Alexandrov-Fenchel inequality
---

Take two convex bodies $K$ and $L$ in the plane. By Chapter 6 the area of $K + tL$ is the quadratic polynomial $\operatorname{vol}(K) + 2V(K, L)t + \operatorname{vol}(L)t^2$, and Minkowski's first inequality says that $V(K, L)^2 \ge \operatorname{vol}(K) \operatorname{vol}(L)$. So this polynomial has real roots when $K$ and $L$ have interior points. In higher dimensions the same statement holds for each pair of slots of a mixed volume. For convex bodies $K, L, C_3, \dots, C_n$ in $\mathbb{R}^n$,
$$ V(K, L, C_3, \dots, C_n)^2 \ge V(K, K, C_3, \dots, C_n) \, V(L, L, C_3, \dots, C_n) . $$
This is the Alexandrov-Fenchel inequality. It looks like the inequality of Cauchy and Schwarz, but the sign is the wrong way round. The reason is that the quadratic form $x \mapsto V(x, x, C_3, \dots, C_n)$ has exactly one positive direction, like the form $x_1^2 - x_2^2 - \dots - x_m^2$ of relativity.

For the rectangles $K = [0, 1] \times [0, 2]$ and $L = [0, 2] \times [0, 1]$ the area of $K + tL$ is $(1 + 2t)(2 + t) = 2 + 5t + 2t^2$, with the real roots $-2$ and $-1/2$. Here $V(K, L) = 5/2$ and $(5/2)^2 \ge 2 \cdot 2$. Panel (a) of @fig:alfe-rectangles shows $K$, $L$ and $K + L$. Panel (b) shows the hyperbola of the rectangles of area $2$, which goes through $K$ and $L$.

::: figure fig:alfe-rectangles {fig=g26-alfe-rectangles width=0.9}
(a) The rectangles $K = [0, 1] \times [0, 2]$ and $L = [0, 2] \times [0, 1]$ and their sum $K + L = [0, 3]^2$. (b) The plane of the side vectors $(a, b)$, with the hyperbola $ab = 2$ of the rectangles of area $2$, the points $K = (1, 2)$ and $L = (2, 1)$, and the segment between them, which lies above the hyperbola.
:::

The chapter proves the inequality in full. We follow the method of Shenfeld and van Handel [@shenfeldvanhandel2019]. For polytopes with one normal fan, mixed volumes become a symmetric multilinear form on a space $\mathbb{R}^m$ of facet numbers. The facets of such polytopes form classes of the same kind one dimension lower. An induction on the dimension, a matrix with a positive eigenvector and a small lemma on symmetric matrices whose entries off the diagonal are not negative then give the inequality. A limit with the common perturbation of Chapter 3 extends it to all convex bodies.

The inequality has many consequences. Mixed volumes such as $V(K[n - j], L[j])$ form log-concave sequences, the general inequality of Brunn and Minkowski holds for each mixed volume, and the quermassintegrals satisfy a family of inequalities that contains the isoperimetric inequality. The same method proves Alexandrov's inequality for mixed discriminants of positive definite matrices, and from it a quadratic inequality for permanents. Stanley used the inequality to prove that the numbers of linear extensions of a poset with a fixed element in place $i$ form a log-concave sequence. The last section shows that equality can hold for bodies of different shapes, and it states the recent results on the cases of equality with their sources.

In the whole chapter $n \ge 2$, unless a statement says otherwise.

## Goals

After this chapter you can:

- decide whether a symmetric bilinear form has exactly one positive direction, and use the reversed inequality of Cauchy and Schwarz;
- prove that an irreducible symmetric matrix with nonnegative entries off the diagonal has a simple largest eigenvalue with a positive eigenvector;
- describe the mixed volume of a class of strongly isomorphic simple polytopes as a multilinear form, and compute its matrix for polygons and boxes;
- prove the Alexandrov-Fenchel inequality, first for such polytopes and then for all convex bodies;
- derive log-concave sequences of mixed volumes, the general inequality of Brunn and Minkowski and the inequalities between quermassintegrals;
- prove Alexandrov's inequality for mixed discriminants and the quadratic inequality for permanents;
- prove Stanley's inequality for linear extensions of a poset;
- give examples of equality for bodies that are not homothetic, and state what is known about the cases of equality.

## Prerequisites

From Chapter 2 of this book you need support functions and the distance of convex bodies (@def:cbod-support-function, @prop:cbod-support-rules, @prop:cbod-metric) and approximation by polytopes (@thm:cbod-polytopes). From Chapter 3 you need faces and facets of polytopes (@prop:pltp-faces, @thm:pltp-facets, @def:pltp-simple, @prop:pltp-ridge), and normal fans and strong isomorphism (@prop:pltp-fan, @lem:pltp-simple-fan, @def:pltp-strongly-isomorphic, @prop:pltp-strong-fan, @prop:pltp-sum). You also need the moved polytopes of Section 3.7 (@prop:pltp-simple-stable, @thm:pltp-common-perturbation) and the theorem of Minkowski and Weyl (@thm:pltp-main). From Chapter 4 you need the connected facet graph (@cor:fltc-facet-graph), and one exercise uses the g-theorem (@thm:fltc-g-theorem). Two remarks compare results with Chapter 5 (@thm:brmk-compact, @thm:brmk-sections), but no proof uses that chapter. From Chapter 6 you need mixed volumes, their rules and the facet formula (@thm:mixv-rules, @prop:mixv-facet-formula, @prop:mixv-positive, @thm:mixv-first, @eq:mixv-binomial) and mixed volumes of boxes (@prop:mixv-boxes). You also need quermassintegrals and Steiner's formula (@def:mixv-quermassintegral, @thm:mixv-steiner) and mixed discriminants (@def:mixv-mixed-discriminant). One exercise uses mixed area measures (@thm:mixv-area-measure).

From A1 you need the inequality of Cauchy and Schwarz (@thm:cauchy-schwarz), determinants (@thm:det-formula, @prop:cofactor-expansion), symmetric matrices and their eigenvalues (@thm:symmetric-real-eigenvalues, @thm:spectral-real, @cor:principal-axes, @thm:rayleigh) and positive definite matrices (@def:positive-definite, @def:positive-semidefinite).
