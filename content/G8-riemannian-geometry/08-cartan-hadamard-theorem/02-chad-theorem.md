---
title: The theorem
---

::: theorem thm:chad-cartan-hadamard (Cartan and Hadamard)
Let $M$ be a complete connected Riemannian manifold with $K \le 0$, and let $p \in M$.

1. The exponential map $\exp_p \colon T_pM \to M$ is a covering map.
2. If $M$ is also simply connected, then $\exp_p$ is a diffeomorphism. Each two points $q, r \in M$ are joined by exactly one geodesic $c \colon [0, 1] \to M$. It is the shortest curve from $q$ to $r$, up to the parameter.
:::

This is the **Cartan-Hadamard theorem**. *Plan:* pull the metric back to $T_pM$. The lines through $0$ are then geodesics, so the new metric is complete. A local isometry from a complete manifold is a covering.

::: proof
For 1, $\exp_p$ is defined on $T_pM$, since $M$ is complete. By @eq:chad-expand its derivative is injective at each $v$, so $\exp_p$ is a local diffeomorphism. Hence $\hat{g} = \exp_p^* g$ is a Riemannian metric on $T_pM$, and $\exp_p \colon (T_pM, \hat{g}) \to (M, g)$ is a local isometry. The curves $t \mapsto tv$ map to geodesics of $M$, so they are geodesics of $\hat{g}$. They are defined for all $t$, and they are all geodesics of $\hat{g}$ that start in $0$. By @thm:hori-hopf-rinow, (a) implies (d), $\hat{g}$ is complete. By @thm:hori-covering $\exp_p$ is a covering map.

For 2, a covering of a simply connected space by a connected space is a homeomorphism (@cor:covr-simply-connected-lift). A bijective local diffeomorphism is a diffeomorphism. The point $p$ was arbitrary, so take $p = q$. The geodesics $c \colon [0, 1] \to M$ from $q$ to $r$ are the curves $c(t) = \exp_q(tv)$ with $\exp_q v = r$, and there is exactly one such $v$. By @thm:hori-hopf-rinow a shortest curve from $q$ to $r$ exists, and it is a geodesic. So it is $c$.
:::

Both hypotheses are needed. The plane without a point has $K = 0$, but $\exp_p$ is not defined everywhere, and the universal cover does not make the metric complete. A sphere is complete, but there $\exp_p$ maps the whole sphere $|v| = \pi$ to one point.

## Which manifolds have such a metric?

::: corollary cor:chad-group (The topology)
Let $M$ be a complete connected manifold of dimension $n \ge 1$ with $K \le 0$. Its universal cover is diffeomorphic to $\mathbb{R}^n$. If $M$ is compact, then $\pi_1(M)$ is infinite.
:::

::: proof
The metric lifts to the universal cover $\tilde{M}$, and the lift is complete (@cor:hori-covering-complete) with $K \le 0$. So $\tilde{M}$ is diffeomorphic to $\mathbb{R}^n$. If $\pi_1(M)$ is finite, the covering $\tilde{M} \to M$ has finitely many sheets. For compact $M$ the space $\tilde{M}$ would then be compact, but $\mathbb{R}^n$ is not.
:::

::: example ex:chad-no-metric (Manifolds without such a metric)
A metric on a compact manifold is complete. So these manifolds have no metric with $K \le 0$ at all.

- $S^n$ for $n \ge 2$ (@prop:fgrp-sphere) and $\mathbb{C}P^n$ for $n \ge 1$ (@ex:cw-presentations) are simply connected and compact. The group of $\mathbb{R}P^n$, $n \ge 2$, has two elements.
- $S^1 \times S^2$ has the infinite group $\mathbb{Z}$, but its universal cover is $\mathbb{R} \times S^2$. This space has the homotopy type of $S^2$, so $H_2(\mathbb{R} \times S^2) \cong \mathbb{Z}$ (@thm:exc-spheres). But $H_2(\mathbb{R}^3) = 0$, so the cover is not homeomorphic to $\mathbb{R}^3$.
:::

::: example ex:chad-flat-manifolds (Manifolds with such a metric)
The flat torus $\mathbb{R}^n/\mathbb{Z}^n$ has $K = 0$, and $\exp_0$ is the projection $\mathbb{R}^n \to \mathbb{R}^n/\mathbb{Z}^n$. The maps $\alpha(x, y) = (x + \frac{1}{2}, -y)$ and $\beta(x, y) = (x, y + 1)$ of $\mathbb{R}^2$ generate a group of isometries that acts without fixed points, and the quotient is a Klein bottle with a flat metric. Each closed oriented surface of genus $g \ge 2$ has a metric with $K = -1$, which Chapter 10 builds from polygons. @fig:chad-cover shows the covering for $g = 2$.
:::

::: figure fig:chad-cover {fig=g8-chad-cover width=1.0}
(a) $\mathbb{H}^2$ in the disc model, cut into octagons with angles $\frac{\pi}{4}$. (b) One octagon with opposite sides glued is a surface of genus $2$. The loops $a$ and $b$ in (b) are closed geodesics of length $3.057$ through $p$. Their lifts from $p$ in (a) end in different points $ap$ and $bp$, and the loop $a$ run twice ends in $a^2p$.
:::

The theorem does not say that the group determines $M$. It says that nothing else of the topology is left: $M$ is $\mathbb{R}^n$ modulo a group that acts freely. G10 defines the higher homotopy groups. A covering does not change them, so for $M$ with $K \le 0$ they are all trivial.

::: check chk:chad-theorem
1. Where does the proof use that $M$ is complete, and where that $K \le 0$?
2. Does $S^2 \times \mathbb{R}$ have a complete metric with $K \le 0$?
3. What does the theorem say for a connected manifold of dimension $1$?
:::
