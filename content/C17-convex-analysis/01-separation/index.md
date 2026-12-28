---
title: "Convex sets and separation in infinite dimension"
---

In $\mathbb{R}^n$ two disjoint convex sets always have a hyperplane between them. In the Hilbert space $\ell^2$ this fails, even for two closed affine subspaces. @fig:csep-two-sets shows three of the coordinate planes of such a pair. In each plane the two lines meet, but the meeting points do not form a vector of $\ell^2$. So the sets are disjoint, and no continuous linear functional separates them. This chapter finds the hypotheses that make separation work in infinite dimension, and the tools that replace compactness.

::: figure fig:csep-two-sets {fig=c17-csep-two-sets width=0.95}
The sets $X - c$ (ink) and $Y$ (accent) of @sec:csep-opening in the coordinate planes $1$ and $2$, $3$ and $4$, and $5$ and $6$. In plane $n$ the line of $Y$ has the slope $2^{-n}$, and it meets the line of $X - c$ at the first coordinate $-1$.
:::

The chapter has four tools: dual pairs, interior points from the Baire theorem or the quasi-relative interior, polars, and recession cones for closed sums and images. It ends with the theorems of Bishop and Phelps and of Krein and Šmulian, which need completeness, and Farkas's lemma with a closure.

## Goals

After this chapter you can:

- separate convex sets in a locally convex space, and decide which locally convex topologies have the same closed convex sets;
- compute the algebraic interior and the quasi-relative interior of a convex set, and say where completeness is necessary;
- compute polars, polar cones and support functions, and prove with recession cones that a difference of closed convex sets, or an image of a closed cone, is closed;
- prove that support points are dense in the boundary of a closed convex subset of a Banach space;
- test whether a convex subset of a dual space is weak-star closed with bounded sets only;
- decide whether a conic linear system has a solution, with a certificate for each answer.

## Prerequisites

From C4 you need convex sets and cones in $\mathbb{R}^n$ (@def:cvxs-convex-cone, @def:cvxs-dual-cone), the separation and supporting hyperplane theorems (@thm:cvxs-separation, @thm:cvxs-supporting) and Farkas's lemma (@thm:cvxs-farkas). From N7, Chapter 4, you need the Hahn-Banach theorem and the Minkowski functional (@thm:hahn-dominated, @prop:hahn-gauge, @thm:hahn-norming). From N7, Chapter 7, you need the weak and weak-star topologies, polar sets and the Banach-Alaoglu theorem (@def:wtop-weak, @def:wtop-weak-star, @def:wtop-polar, @thm:wtop-alaoglu). From N7, Chapter 12, you need locally convex spaces (@def:lcvx-locally-convex). From N3 you need the Baire category theorem (@cor:baire-category), and from G1 nets (@def:fil-net).

The scalars are real. A locally convex space is Hausdorff, as in @def:lcvx-locally-convex. N7 writes $X'$ for the dual of a locally convex space $X$, and we write $X^*$, as for a normed space. We write $\overline{B}_X = \{ x \in X : \lVert x \rVert \le 1 \}$ for the closed unit ball of a normed space $X$, and $\overline{\operatorname{conv}}\, A$ for the closed convex hull of $A$.
