---
title: John's theorem
---

Each convex body with interior points contains exactly one ellipsoid of largest volume, and lies in exactly one ellipsoid of least volume. After an affine map the first one is the unit ball $B$. Fritz John found the condition for this: the body must touch the sphere at points $u_i$ that carry weights $c_i > 0$ with
$$ \sum_i c_i u_i = 0 , \qquad \sum_i c_i u_i u_i^T = I . $$
The second identity says that the $u_i$ act like an orthonormal basis: $|x|^2 = \sum_i c_i \langle x, u_i \rangle^2$ for each $x$.

::: figure fig:jhne-triangle {fig=g26-jhne-triangle width=0.85}
Left: the regular triangle with its inscribed circle $B$. Right: an affine map $T$ carries it to the triangle with the corners $(0, 0)$, $(4, 0)$ and $(0, 3)$. The circle goes to the largest ellipse in this triangle, which touches the sides at their middle points.
:::

@fig:jhne-triangle shows the first case. Section 9.1 finds the largest ellipse in a triangle. Section 9.2 proves that the two ellipsoids exist and are unique, and Section 9.3 proves John's theorem with the condition above. From it, Section 9.4 gets $K \subseteq nB$, and $K \subseteq \sqrt{n} B$ when $K = -K$. So each norm on $\mathbb{R}^n$ is at Banach-Mazur distance at most $\sqrt{n}$ from the Euclidean norm.

The weights also give an inequality for integrals, the geometric Brascamp-Lieb inequality of Section 9.5. Its proof moves each function to a Gaussian function by a monotone map. Section 9.6 uses it for the volume ratio $\operatorname{vol}(K)/\operatorname{vol}(\mathcal{E}_K)$: the cube has the largest ratio among symmetric bodies, and the simplex among all bodies. Then each body has an affine image whose surface area is at most that of a cube or a regular simplex of the same volume. Section 9.7 computes the least ellipsoid around finitely many points by Khachiyan's method, with a bound on the number of steps.

## Goals

After this chapter you can:

- find the largest ellipse in a triangle, a rectangle or a half-disc;
- prove that the largest ellipsoid in a convex body exists and is unique, and do the same for the least ellipsoid around it;
- state John's theorem, test the condition for given contact points and weights, and prove both directions;
- prove $K \subseteq nB$ and $K \subseteq \sqrt{n} B$, and compute some Banach-Mazur distances;
- state and prove the geometric Brascamp-Lieb inequality, first for positive continuous functions and then for all integrable functions;
- bound the volume ratio and the surface area of a convex body;
- run Khachiyan's method and bound its number of steps.

## Prerequisites

From Chapter 1 you need Carathéodory's theorem (@thm:cvxh-caratheodory), compact hulls (@cor:cvxh-hull-compact), separation (@thm:cvxh-separation) and supporting hyperplanes (@thm:cvxh-support). From Chapter 2 you need the support function (@def:cbod-support-function, @prop:cbod-support-rules). One exercise uses the Hausdorff metric (@prop:cbod-metric), the Blaschke selection theorem (@thm:cbod-blaschke) and the continuity of volume (@prop:cbod-volume). One corollary uses mixed volumes (@def:mixv-mixed-volume, @thm:mixv-rules) and the surface area (@def:mixv-quermassintegral, @lem:mixv-first-variation, @prop:mixv-cone-formula) from Chapter 6.

From A1 you need the spectral theorem (@thm:spectral-real), positive definite matrices (@thm:positive-definite-tests) and determinants (@thm:det-formula, @thm:det-product, @thm:det-volume). From N1 and N2 you need compact sets (@thm:heine-borel, @thm:bolzano-weierstrass-rn, @thm:extreme-value-rn), the inequality of the means (@prop:lag-am-gm), the inverse function theorem (@thm:inverse-function) and the volume of the ball (@thm:volume-ball). From N6 you need the change of variables (@thm:cvar-change-of-variables, @thm:cvar-linear, @prop:cvar-rotation) and the Gaussian integral (@prop:cvar-gaussian). You also need the monotone convergence theorem (@thm:mct-monotone, @prop:mct-series), Tonelli's theorem (@thm:fub-tonelli), simple functions (@thm:mfn-simple-approx), Borel versions (@prop:mfn-borel-version) and the regularity of Lebesgue measure (@thm:omeas-regularity).
