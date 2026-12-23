---
title: Exercises
---

::: exercise exr:qiso-sine {level=1}
Show that $f(x) = 2x + \sin x$ is a quasi-isometry of $\mathbb{R}$. Give constants with $C = 0$, and constants with $L = 2$.
:::

::: exercise exr:qiso-square {level=1}
Show that $f(x) = x^2$ is not a quasi-isometric embedding of $\mathbb{R}$ in $\mathbb{R}$.
:::

::: exercise exr:qiso-bounded {level=1}
Show that a metric space is quasi-isometric to a point exactly if it is bounded.
:::

::: exercise exr:qiso-translations {level=1}
For which $v \in \mathbb{R}^2$ is the action $n \cdot x = x + nv$ of $\mathbb{Z}$ on the plane geometric?
:::

::: exercise exr:qiso-composite {level=2}
Let $f_1 \colon X \to Y$ and $f_2 \colon Y \to Z$ be quasi-isometric embeddings with the constants $(L_1, C_1)$ and $(L_2, C_2)$. Show that $f_2 \circ f_1$ is one with the constants of @eq:qiso-composite. Show that it is a quasi-isometry with the constants $(L_1L_2, L_2C_1 + 2C_2)$ if $f_1$ and $f_2$ are quasi-isometries.
:::

::: exercise exr:qiso-half-line {level=2}
Show that there is no quasi-isometric embedding of $\mathbb{R}$ in $[0, \infty)$. Do not assume that the map is continuous.
:::

::: exercise exr:qiso-dihedral {level=2}
Let $D_\infty$ be the group of isometries of $\mathbb{R}$ that the maps $x \mapsto -x$ and $x \mapsto 1 - x$ generate. Prove in two ways that it is quasi-isometric to $\mathbb{Z}$.
:::

::: exercise exr:qiso-polygon {level=2}
For $n \geq 5$ construct a regular $n$-gon in $\mathbb{H}^2$ whose angles add up to $2\pi$. Show that its side $s$ and its circumradius $R$ satisfy $\cosh \frac{s}{2} = \cot \frac{\pi}{n}$ and $\cosh R = \cot^2 \frac{\pi}{n}$. Compute both for the surface of genus $3$. What happens to $s$ for large $n$?
:::

::: exercise exr:qiso-heisenberg {level=3}
Show that there is no quasi-isometric embedding of the Heisenberg group $H(\mathbb{Z})$ in $\mathbb{Z}^3$. Compare the numbers of points in balls.
:::

::: exercise exr:qiso-tree-plane {level=3}
Show that there is no quasi-isometric embedding of $\mathbb{H}^2$ in the tree $T_3$. Look at the images of the two arcs of a large circle between two opposite points.
:::

::: exercise exr:qiso-tree-cone {level=3}
Let $k \geq 3$. An arc is the image of an injective path. Show that any two points of $\operatorname{Cone}_\omega(T_k)$ are ends of exactly one arc. Show that $\operatorname{Cone}_\omega(T_k)$ without a point has at least three path components, for each point.
:::

::: exercise exr:qiso-volume {level=4 source=milnor1968}
Let $M$ be a compact connected Riemannian manifold with the universal cover $X$, and let $V(s)$ be the volume of a ball of radius $s$ around $x_0 \in X$. Let $b(s)$ be the number of elements of $\pi_1(M)$ with a word length of at most $s$. Show that there is a constant $A$ with
$$ b(s) \leq A \, V(As + A) \quad \text{and} \quad V(s) \leq A \, b(As + A) \qquad \text{for all } s \geq 0 . $$
You may use that each ball in $X$ has a finite volume.
:::

::: exercise exr:qiso-orbit-constants {level=2 compute=true}
Let $g = 2$. Make the list of @alg:qiso-octagon for $n = 5$ and keep the first $5000$ elements. Compute the best $L$ of @alg:qiso-constants for the pairs $(|\gamma|, d(0, \gamma 0))$ and $C = 0, 1, 2, 3$. Which of the two sides of @eq:qiso-embedding decides? Which $L$ is possible for the whole group?
:::

::: exercise exr:qiso-lean-composite {level=2 lean=true}
Prove in Lean the upper estimate of @exr:qiso-composite: if $d(f_1(x), f_1(x')) \leq L_1 d(x, x') + C_1$ for all $x, x'$, and in the same way for $f_2$, then the composite satisfies it with $L_1L_2$ and $L_2C_1 + C_2$.
:::

## Talk about it

1. Explain to a friend who knows only the Euclidean plane why $\mathbb{Z}^2$ and $\mathbb{R}^2$ have the same shape, and why a tree with three edges at each vertex has a different one. Use no formula.
2. Which properties of a city map stay if you see the city from the moon? Which of them are quasi-isometry invariants?
3. A small project: draw the tiling of $\mathbb{Z}^2$ by copies of a shape with $5$ squares, one copy for each element of a subgroup of index $5$. Which map from $\mathbb{Z}^2$ to the subgroup sends each square to its copy? Find its constants, and compare different shapes.
