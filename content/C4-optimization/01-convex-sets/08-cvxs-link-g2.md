---
title: "Link: affine geometry and the algebra of Farkas's lemma"
---

Two other volumes meet the ideas of this chapter from other sides. G2 studies convex sets in an affine space, with no inner product, and F4 proves Farkas's lemma with no limits at all. This section compares the three points of view. The later chapters do not depend on it.

## Convexity without an inner product, and Farkas without limits {#sec:cvxs-link-affine link=G2,F4}

G2, Chapter 5, works in an affine space $\mathcal{A}$ of dimension $n$ over $\mathbb{R}$, where points can be combined only by [[affine-combination|affine combinations]]. Its [[convex-hull|convex hull]] (@def:afg-convex-hull) and its [[affine-span|affine span]] are the sets $\operatorname{conv} X$ and $\operatorname{aff} X$ of @sec:cvxs-hulls. G2 proves the theorems of Radon and Helly (@thm:afg-radon, @thm:afg-helly) by the affine dependence of the proof of @thm:cvxs-caratheodory. It states the theorem of Carathéodory (@thm:afg-caratheodory) and leaves the proof, the same argument, to @exr:afg-caratheodory. These statements use only affine combinations and the order of $\mathbb{R}$. So an affine map $f$ keeps them: $f(\operatorname{conv} X) = \operatorname{conv} f(X)$, and an invertible affine map takes extreme points to extreme points and polyhedra to polyhedra.

The rest of this chapter is not affine. The projection $P_C$, the dual cone $K^*$ and the normal vector of a separating hyperplane all use the inner product. An affine map does not keep them. The separation theorem and Farkas's lemma have affine forms all the same: the separating hyperplane is a level set of an affine function, and the certificate $y$ is a linear functional, an element of the dual space of @def:dual-space.

F4, Section 7.4, proves the [[farkas-lemma|Farkas lemma]] in the form of @thm:auto-farkas. The proof uses no limits and no nearest points: it removes one variable at a time by the elimination of Fourier and Motzkin (@alg:auto-fourier-motzkin), and so it works over every ordered field, such as $\mathbb{Q}$. @thm:cvxs-farkas follows from it. Write the system $Ax = b$, $x \ge 0$ as the inequalities $Ax \le b$, $-Ax \le -b$ and $-x \le 0$, none of them strict. If the system has no solution, @thm:auto-farkas gives multipliers $u, v \in \mathbb{R}^m$ and $w \in \mathbb{R}^k$, all nonnegative, with
$$ A^{\mathsf T} u - A^{\mathsf T} v - w = 0 , \qquad b^{\mathsf T} u - b^{\mathsf T} v < 0 . $$
With $y = u - v$ this says $A^{\mathsf T} y = w \ge 0$ and $b^{\mathsf T} y < 0$, the second system of @thm:cvxs-farkas. The algebraic proof gives more than the proof of @sec:cvxs-farkas: when $A$ and $b$ have rational entries, the certificate $y$ can be chosen rational, and it can be computed exactly. The price is the work. Each elimination step can square the number of inequalities, while @alg:cvxs-nnls-cone solves a least squares problem in each step.

The tactic `linarith` of F4 searches for exactly these certificates. For the diet of @eq:cvxs-diet it proves $3x + 2y \ge 7$ with the multipliers $(1, 1, 0, 0, 0)$.
