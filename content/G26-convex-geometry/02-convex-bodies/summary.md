---
title: Summary
---

- A convex function on an open convex set is locally Lipschitz, has directional derivatives and subgradients, and has a derivative outside a null set (@thm:cbod-lipschitz, @thm:cbod-subgradient, @thm:cbod-differentiable-ae).
- The support function $h_K(x) = \max_{y \in K} \langle y, x \rangle$ is sublinear, and each sublinear function is the support function of exactly one convex body (@thm:cbod-support).
- Support functions turn sums, dilates and linear images of bodies into operations on functions, and inclusion into $h_K \le h_L$ (@prop:cbod-support-rules).
- The Hausdorff distance of two bodies is the largest difference of their support functions on the sphere (@prop:cbod-metric), and $\mathcal{K}^n$ is complete.
- Each bounded sequence of convex bodies has a convergent subsequence (@thm:cbod-blaschke), and the volume is continuous (@prop:cbod-volume).
- Polytopes and bodies of class $C^\infty_+$ are dense in $\mathcal{K}^n$ (@thm:cbod-polytopes, @thm:cbod-smooth-approximation).
- The face $F(K, u)$ has the support function $h_K'(u; \cdot)$, and a body is the closed convex hull of its exposed points (@prop:cbod-face-support, @thm:cbod-straszewicz).
- A plane body has the perimeter $\int_0^{2\pi} h_K \, d\theta$, so a body of constant width $w$ has the perimeter $\pi w$ (@prop:cbod-perimeter, @cor:cbod-barbier).
- A set of diameter $w$ is complete exactly when it is a body of constant width $w$, and each set of diameter $w$ lies in such a body (@thm:cbod-complete-width).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{K}^n$ | the space of convex bodies in $\mathbb{R}^n$ | @sec:cbod-opening |
| $h_K$ | the support function of a convex body $K$ | @sec:cbod-support |
| $K + L$ | the Minkowski sum of $K$ and $L$, and $\lambda K$ the dilate by $\lambda \ge 0$ | @sec:cbod-support |
| $w_K(u)$ | the width of a convex body $K$ in the direction $u$ | @sec:cbod-support |
| $w(K)$ | the mean width of a convex body $K$ | @sec:cbod-support |
| $d_H(K, L)$ | the Hausdorff distance of two convex bodies $K$ and $L$ | @sec:cbod-metric |
| $F(K, u)$ | the face of a convex body $K$ in the direction $u$ | @sec:cbod-faces |
| $N(K, x)$ | the normal cone of a convex body $K$ at a point $x$ | @sec:cbod-faces |
| $\operatorname{exp} K$ | the set of exposed points of a convex body $K$ | @sec:cbod-faces |
| $\operatorname{per}(K)$ | the perimeter of a plane convex body $K$ | @sec:cbod-width |
