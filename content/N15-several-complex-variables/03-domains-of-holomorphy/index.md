---
title: Domains of holomorphy and holomorphic convexity
---

In the plane a power series can stop at every point of a circle. For
$$ h(z) = \sum_{k \ge 0} z^{2^k} , \qquad \lvert z \rvert < 1 , $$ {#eq:dhol-gap}
@prop:gz-lacunary shows that no point of the unit circle has a neighborhood into which $h$ extends. For the angles $\pi \cdot \frac{j}{2^m}$ all terms with $k > m$ are positive on the radius, so the modulus grows without bound there (@fig:dhol-gap). These angles are dense in the circle.

::: figure fig:dhol-gap {fig=n15-dhol-gap width=0.95 panels=2}
The sum of the first 13 terms of $\sum z^{2^k}$. Left: the modulus on the circles of radius 0.9 and 0.99, over the angle. The curve for 0.99 has the higher peaks, the highest at 0 and a large one at $\pi$. Right: the modulus on the radii at the angles 0, $\frac{\pi}2$ and $\frac{3\pi}4$, against the number $m$ in $\lvert z \rvert = 1 - 2^{-m}$. From $m = 6$ to 10 it grows by about 1 in each step.
:::

So the disc is the exact place where $h$ lives. The same is true for each open set of the plane: some function on it cannot go further. For two variables it is false. By @thm:hart-figure each holomorphic function on a Hartogs figure extends to the bidisc, so the Hartogs figure is the exact place of no function at all.

This chapter asks which open sets of $\mathbb{C}^n$ carry a function that cannot go further. The answer of Cartan and Thullen does not speak about the boundary. It speaks about compact sets inside. Take a compact set $K \subset \Omega$, and add all points at which no function in $\mathcal{O}(\Omega)$ is larger than on $K$. If the result is always compact, then some function stops at the whole boundary. If it is not compact for some $K$, then all functions extend together.

This condition can be checked. It holds for convex sets, for products, for intersections and for sets given by inequalities $\lvert f_j \rvert < 1$. For a complete Reinhardt domain it is convexity in the logarithms, the condition of Chapter 2.

## Goals

After this chapter you can:

- say exactly what it means that a function cannot go further, and why two open sets $V$ and $W$ are needed for it;
- compute the holomorphically convex hull of simple compact sets, and see from it that a domain is not a domain of holomorphy;
- extend all functions at a point of a hull to one polydisc, by Cauchy's estimates;
- prove the theorem of Cartan and Thullen, and build a function that stops at the whole boundary;
- show that a given set is a domain of holomorphy: by convexity, by functions, or by logarithms;
- decide for some curves in $\mathbb{C}^2$ whether they are polynomially convex.

## Prerequisites

From Chapter 1 we use:

- the polydisc and the torus, @def:hsev-polydisc, and the geometric series @eq:hsev-geometric;
- @thm:hsev-taylor and Cauchy's estimates, @prop:hsev-estimates;
- @thm:hsev-identity, @thm:hsev-maximum, @thm:hsev-weierstrass and the sets $K_m$ of @eq:hsev-exhaustion;
- @thm:hsev-inverse, @def:hsev-biholomorphic and, in one section and one exercise, @def:hsev-submanifold.

From Chapter 2 we use:

- @def:hart-figure, @thm:hart-figure and @cor:hart-isolated;
- Reinhardt domains, @def:hart-reinhardt, with @lem:hart-tori, @thm:hart-laurent, @def:hart-log-convex, @prop:hart-log-convex and @thm:hart-reinhardt;
- @ex:hart-bidiscs and, for the exercises, @lem:hart-abel and the triangle in @exr:hart-triangle.

N5 gives the theory for one variable: @prop:gz-lacunary, @thm:cif-maximum-modulus with @cor:cif-maximum-boundary, @thm:argp-open-mapping, @thm:laur-riemann-removable and, for infinite products, @thm:ent-product-convergence and the estimate @eq:ent-product-bound. From N7 we use closed convex sets, @cor:hahn-closed-convex, and the closed convex hull, @def:wtop-closed-convex-hull.

As before, $P(a, r)$ is an open polydisc, and $\overline{P}(a, r)$ is its closure. For two variables we write $(z, w)$, and $\Delta^2$ is the unit bidisc. A *component* of an open set is a connected component. It is open again, because balls are connected. The programs are in `examples/N15/hulls/`.
