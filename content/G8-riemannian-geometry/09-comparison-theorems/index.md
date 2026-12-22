---
title: The comparison theorems of Rauch and Toponogov
---

In this chapter $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, so the unit sphere has curvature $+1$. Two points leave $q$ with unit speed, in two directions with the angle $\alpha$. How far apart are they at the time $1$? On a surface of constant curvature $k$ a formula gives the answer. The larger $k$ is, the nearer are the two points (@fig:rtop-opening).

::: figure fig:rtop-opening {fig=g8-rtop-opening width=1.0}
(a) Two sides of length $1$ with the angle $60°$, in polar coordinates around the common point. The third side is drawn for the curvatures $1$ (outer curve), $0$ (line) and $-1$ (inner curve). (b) The distance of the ends as a function of the angle, for $k = 1$ (lowest), $0$ and $-1$ (highest). At $60°$ it is $0.86851$, $1$ and $1.11633$.
:::

This chapter treats manifolds whose curvature is not constant, but has a bound. The theorem of Rauch compares near geodesics. The theorem of Toponogov compares whole triangles for $K \ge k$, also behind cut points, where no Jacobi field helps. From them we get theorems about the whole manifold: a lower bound for the injectivity radius, sphere theorems, and a bound for the number of generators of $\pi_1(M)$.

## Goals

After this chapter you can:

- compare the solutions of $f'' + Kf = 0$ for two functions $K$;
- bound the Hessian of a distance function and the length of Jacobi fields by the model spaces;
- state Toponogov's theorem with its exact hypotheses, and prove it;
- bound the injectivity radius of a compact manifold of even dimension with $0 < K \le 1$;
- use critical points of a distance function to prove that a manifold is a sphere;
- bound the number of generators of $\pi_1(M)$ for $K \ge 0$;
- compute hinges on a surface and compare them with the models.

## Prerequisites

Chapter 2: the [[riemannian-hessian|Hessian]] (@def:lcc-hessian). Chapter 3: the lemma of Gauss (@thm:rgeo-gauss-lemma). Chapter 5: [[jacobi-field|Jacobi fields]], [[conjugate-point-geodesic|conjugate points]] and the radial curvature equation (@prop:jac-radial). Chapter 6: the [[hopf-rinow-theorem|theorem of Hopf and Rinow]] (@thm:hori-hopf-rinow). Chapter 7: the [[cut-locus|cut locus]] (@thm:svar-cut-domain), the lemma of Klingenberg (@lem:svar-klingenberg), and the theorems of Synge, and of Bonnet and Myers. G4: partitions of unity (@thm:pou-partition-exists).
