---
title: The second variation and the Bonnet-Myers theorem
---

In this chapter $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, so the unit sphere has curvature $+1$. An arc of a great circle is a geodesic, however long it is. But an arc that is longer than half the circle is not a shortest curve: push its middle to one side, and it gets shorter (@fig:svar-opening).

::: figure fig:svar-opening {fig=g8-svar-opening width=1.0}
(a) An arc of length $L = 4$ on the unit sphere, and three curves with the same ends. The height of a curve over the arc is $\varepsilon \sin\frac{\pi t}{L}$, for $\varepsilon = 0.2$, $0.4$ and $0.6$. (b) Their lengths $3.985$, $3.941$ and $3.872$, on the curve of the length as a function of $\varepsilon$. The dashed parabola is the second order term $4 - 0.383 \, \varepsilon^2$.
:::

The first variation of the length cannot see this, since it is $0$ for each geodesic. The second variation sees it, and curvature is the term that makes it negative. So positive curvature limits the length of shortest curves, and with it the size of the space. This chapter proves the theorem of Bonnet and Myers: a complete manifold with $\operatorname{Ric} \ge (n-1)k > 0$ is compact, its diameter is at most $\pi/\sqrt{k}$, and its fundamental group is finite.

## Goals

After this chapter you can:

- compute the second variation of the energy and of the length, also for ends on submanifolds;
- decide with conjugate points up to where a geodesic is shortest among near curves;
- find the index of a geodesic from its conjugate points;
- find the cut locus of a point in simple spaces, and describe the manifold with it;
- prove the theorem of Bonnet and Myers and use it to exclude metrics;
- prove the theorems of Synge and Frankel for positive sectional curvature;
- compute the index and cut points with a program.

## Prerequisites

Chapter 2: [[parallel-transport]]. Chapter 3: the first variation (@thm:rgeo-first-variation) and the lemma of Gauss (@thm:rgeo-gauss-lemma). Chapter 4: [[sectional-curvature|sectional curvature]], [[ricci-curvature|Ricci curvature]] and the second fundamental form (@def:rcur-second-form). Chapter 5: [[jacobi-field|Jacobi fields]] and [[conjugate-point-geodesic|conjugate points]]. Chapter 6: the [[hopf-rinow-theorem|theorem of Hopf and Rinow]] (@thm:hori-hopf-rinow), coverings, and the shortest loop of a class (@thm:hori-closed-geodesic). From G5: the fundamental group and the universal cover.
