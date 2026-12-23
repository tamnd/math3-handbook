---
title: The same at each point
---

By @thm:jac-local-isometry a manifold of constant curvature $1$, $0$ or $-1$ looks near each point like $S^n$, $\mathbb{R}^n$ or $\mathbb{H}^n$. A small creature with a ruler cannot find out where it is. In the large the manifolds differ. $S^2$ and $\mathbb{R}P^2$ have $K = 1$. The plane, the cylinder, the flat torus and the Klein bottle have $K = 0$.

The dodecahedron gives examples in dimension $3$. If you look at a face from the front, the opposite face behind it is turned by $36°$. So a gluing of opposite faces needs a turn by an odd multiple of $36°$, that is, by $\frac{1}{10}$, $\frac{3}{10}$ or $\frac{5}{10}$ of a full turn, to the left or to the right. The $30$ edges then fall into classes: two edges are in one class if a chain of gluings takes one to the other. For a manifold the angles of a class must have the sum $360°$. The function `Dodecahedron` in `examples/G8/spaceforms` counts the classes.

| Turn | Classes of edges | Classes of vertices | Angle that is needed | Geometry |
| --- | --- | --- | --- | --- |
| $\frac{1}{10}$ | $10$ classes of $3$ | $5$ | $120°$ | $S^3$ |
| $\frac{3}{10}$ | $6$ classes of $5$ | $1$ | $72°$ | $\mathbb{H}^3$ |
| $\frac{5}{10}$ | $15$ classes of $2$ | $10$ | $180°$ | $S^3$ |

A dodecahedron in $\mathbb{R}^3$ has the angle $116.565°$ in each size. On the sphere the angle grows with the size, and in hyperbolic space it shrinks. So all three rows can be built. In the last row the faces lie in one great sphere, the dodecahedron is a half of $S^3$, and the manifold is $\mathbb{R}P^3$. The first row is the sphere of Poincaré (Section 10.5), and the second is the space of Seifert and Weber (Section 10.8).

No row belongs to $\mathbb{R}^3$. But a cube with its opposite faces glued by translations is a flat torus, since the angles are $90°$ and each class has four edges.

::: check chk:scc-opening
1. The angles at the vertices of a square are $90°$. Glue its opposite sides by translations. How many classes of vertices are there, and what is the sum of the angles?
2. Why can a turn by $\frac{2}{10}$ not be used for the dodecahedron?
3. Can a sphere of radius $2$ and a sphere of radius $1$ have isometric open sets?
:::
