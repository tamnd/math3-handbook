---
title: A torus that is flat
---

Let $F(u, v) = (\cos u, \sin u, \cos v, \sin v)$. The image of $F \colon \mathbb{R}^2 \to \mathbb{R}^4$ is a product of two unit circles, so it is a torus $T$. The partial derivatives $(-\sin u, \cos u, 0, 0)$ and $(0, 0, -\sin v, \cos v)$ are orthogonal unit vectors. So the metric that $\mathbb{R}^4$ induces on $T$ is $du^2 + dv^2$, and $F$ is a local isometry from the plane onto $T$ (@eq:tlie-flat-torus). A small piece of $T$ is a piece of the plane, bent but not stretched. We say that a metric is flat if each point has a neighbourhood that is isometric to an open set of $\mathbb{R}^n$. So $T$ is a flat torus, the glued square of @fig:rmet-opening.

The torus of revolution in $\mathbb{R}^3$ with the radii $a > b$ has the metric $(a + b\cos v)^2 du^2 + b^2 dv^2$ (@eq:tlie-torus-metric). Its curvature $K = \frac{\cos v}{b(a + b\cos v)}$ is positive on the outer half and negative on the inner half.

No compact surface in $\mathbb{R}^3$ is flat. Its point farthest from the origin has $K > 0$ (@thm:gcv-compact-elliptic). The plane has $K = 0$, and a local isometry keeps $K$ (@thm:egr-theorema-egregium).

Therefore this volume does not start from surfaces in space. The object is a manifold $M$ with an inner product on each tangent space, and a surface in $\mathbb{R}^3$ is a special case. By a theorem of Nash each Riemannian manifold is isometric to a submanifold of some $\mathbb{R}^N$ (see the notes), but it is easier to compute with the metric than with the embedding.

::: example ex:rmet-flat-lengths (The same curve on two tori)
Let $\gamma(t) = (t, 2t + 1)$ for $0 \le t \le 2\pi$, in the coordinates $(u, v)$. It is a closed curve on both tori, the slanted line of @fig:rmet-opening. On the flat torus its speed is $\sqrt5$, so its length is $2\pi\sqrt5 = 14.0496$. On the torus of revolution with $a = 2$ and $b = 0.8$ its speed is $\sqrt{(2 + 0.8\cos v)^2 + 2.56}$ with $v = 2t + 1$. A numerical sum gives the length $16.2517$.
:::

Two questions follow. When are two metrics the same, up to an isometry? @prop:rmet-flat-tori answers this for flat tori. Which metrics does a given manifold carry? Chapter 4 proves that the sphere $S^2$ has no flat metric.

::: check chk:rmet-opening
1. Which length has the curve $t \mapsto F(t, 0)$, $0 \le t \le 2\pi$, on the flat torus?
2. Is the cylinder $x^2 + y^2 = 1$ in $\mathbb{R}^3$ flat? Why does this not contradict the argument with the farthest point?
:::
