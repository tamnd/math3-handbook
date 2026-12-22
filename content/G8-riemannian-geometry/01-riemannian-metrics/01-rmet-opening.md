---
title: A torus that is flat
---

Let $F(u, v) = (\cos u, \sin u, \cos v, \sin v)$. The image of $F \colon \mathbb{R}^2 \to \mathbb{R}^4$ is the product of two unit circles, so it is a torus $T \subset \mathbb{R}^4$. The partial derivatives are
$$ \partial_u F = (-\sin u, \cos u, 0, 0) , \qquad \partial_v F = (0, 0, -\sin v, \cos v) . $$
They are unit vectors, and they are orthogonal. So the metric that $\mathbb{R}^4$ induces on $T$ is
$$ du^2 + dv^2 , $$ {#eq:rmet-flat}
and $F$ is a local isometry from the plane onto $T$ (@eq:tlie-flat-torus). A small piece of $T$ is a small piece of the plane, bent but not stretched. This is a torus without curvature, and it is the metric on the glued square of @fig:rmet-opening.

The torus of revolution in $\mathbb{R}^3$ with the radii $a > b$ has the metric $(a + b\cos v)^2 du^2 + b^2 dv^2$ (@eq:tlie-torus-metric). Its curvature $K = \frac{\cos v}{b(a + b\cos v)}$ is positive on the outer half and negative on the inner half. Can another surface in $\mathbb{R}^3$ do better?

No compact surface in $\mathbb{R}^3$ is locally isometric to the plane. The point of the surface that is farthest from the origin has $K > 0$ (@thm:gcv-compact-elliptic). The plane has $K = 0$, and a local isometry keeps $K$ (@thm:egr-theorema-egregium). So the flat metric @eq:rmet-flat exists on a torus, but no smooth surface in $\mathbb{R}^3$ shows it. We say that a metric is flat if each point has a neighbourhood that is isometric to an open set of $\mathbb{R}^n$.

Therefore this volume does not start from surfaces in space. The object is a manifold $M$ with an inner product on each tangent space, and a picture in $\mathbb{R}^3$ is a special case. There is always some picture: a theorem of Nash says that each Riemannian manifold is isometric to a submanifold of some $\mathbb{R}^N$, as the notes say. It rarely helps, since the metric itself is easier to compute with than the embedding.

::: example ex:rmet-flat-lengths (The same curve on two tori)
Let $\gamma(t) = (t, 2t + 1)$ for $0 \le t \le 2\pi$, in the coordinates $(u, v)$. It is a closed curve on both tori, the slanted line of @fig:rmet-opening. On the flat torus its velocity is $(1, 2)$ at each time, so its length is $2\pi\sqrt5 = 14.0496$. On the torus of revolution with $a = 2$ and $b = 0.8$ its speed is $\sqrt{(2 + 0.8\cos v)^2 + 2.56}$ with $v = 2t + 1$. The length is then an integral with no short formula, and a numerical sum gives $16.2517$.
:::

## Three questions

The example shows three questions that return in each chapter.

1. Which metrics does a given manifold carry? The torus has a flat metric. We shall prove in Chapter 4 that the sphere $S^2$ has none.
2. When are two metrics the same, up to an isometry? The square torus and a torus glued from a slanted parallelogram are both flat. @prop:rmet-flat-tori decides when they are isometric.
3. What does a condition on the metric say about the manifold? The theorem of Bonnet and Myers is of this kind: if the Ricci curvature is bounded below by a positive constant and $M$ is complete, then $M$ is compact.

This chapter gives the examples on which the answers are tested.

::: check chk:rmet-opening
1. Which length has the curve $t \mapsto F(t, 0)$, $0 \le t \le 2\pi$, on the flat torus?
2. Is the cylinder $x^2 + y^2 = 1$ in $\mathbb{R}^3$ flat? Why does this not contradict the argument with the farthest point?
:::
