---
title: "The theorems of Carathéodory, Radon and Helly"
---

Draw some convex sets in the plane, and suppose that each three of them have a common point. Must all of them have a common point? This chapter answers such questions with three short theorems. Carathéodory's theorem says how many points you need to write a point of a convex hull. Radon's theorem splits a set of points into two parts whose hulls meet. Helly's theorem says how many sets you must test before you know that a whole family meets.

::: figure fig:cvxh-discs {fig=g26-cvxh-discs width=0.9}
Left: three unit discs about the corners of an equilateral triangle with side $1.8$. Each two discs meet, but no point lies in all three. The small dark triangle with curved sides is the hole between them. Right: four unit discs about the points $(\pm 0.65, \pm 0.65)$. Each three of them meet, and the shaded part about the origin lies in all four.
:::

The three theorems take only a few lines each, but they have many uses. With them we find a centre point of a finite set of points, a small ball around a set of given diameter, and lines that meet a family of segments. Then we separate convex sets by hyperplanes, and we write a compact convex set as the hull of its extreme points. The last section adds colours to Carathéodory's theorem and proves Tverberg's theorem, which splits many points into many parts.

All sets in this chapter lie in $\mathbb{R}^n$ with the inner product $\langle x, y \rangle$ and the norm $|x| = \sqrt{\langle x, x \rangle}$. For a real number $t$ the bars give the absolute value $|t|$. We take $n \ge 1$.

## Goals

After this chapter you can:

- compute the hull, the affine hull, the dimension and the relative interior of a convex set;
- write a point of a hull with at most $n + 1$ points, and find the affine relation that removes a point;
- find a Radon partition of $n + 2$ points, and prove Helly's theorem from it;
- apply Helly's theorem to find centre points, small balls and common lines;
- separate convex sets by hyperplanes, and say exactly which hypothesis gives which kind of separation;
- find the extreme points of a compact convex set, and use them to find the maximum of a linear function;
- prove the colourful theorem of Carathéodory and Tverberg's theorem, and find a Tverberg partition of a small set of points.

## Prerequisites

You need the geometry of $\mathbb{R}^n$ from N2: open balls (@def:open-ball), the interior and the closure (@def:interior, @def:closure, @prop:top-interior-closure), closed sets and limits of sequences (@prop:top-closed-sequences), and hyperplanes (@def:hyperplane). From N2 we also use compact sets (@def:compact-rn), the theorems of Heine and Borel (@thm:heine-borel) and of Bolzano and Weierstrass (@thm:bolzano-weierstrass-rn), and the extreme value theorem (@thm:extreme-value-rn). From N3 we use that a compact metric space is compact for open covers (@def:cpt-compact, @thm:cpt-sequential-equivalence). From A1 you need linear independence (@def:linearly-independent, @prop:add-vector), bases and dimension (@def:basis, @thm:exchange, @def:dimension, @prop:subspace-dimension), and the rank-nullity theorem (@thm:rank-nullity-maps). We also use orthogonal complements and orthonormal bases (@def:orthogonal-complement, @thm:complement, @cor:orth-basis-exists) and the inequality of Cauchy and Schwarz (@thm:cauchy-schwarz). One exercise uses the intermediate value theorem of N1 (@thm:intermediate-value).
