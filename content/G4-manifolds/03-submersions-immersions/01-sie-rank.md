---
title: The rank of a smooth map
---

The differential $dF_p$ of a smooth map is a linear map between tangent spaces. Its rank, the dimension of its image, is the first number to know about $F$ near $p$. This section defines it, computes it in examples, and names the maps whose rank is as large as it can be.

## Rank, immersions and submersions

::: definition def:sie-rank (Rank of a smooth map)
Let $F \colon M \to N$ be a smooth map between manifolds, and let $p \in M$. The **rank of a smooth map** $F$ at $p$ is the [[rank-of-map|rank]] of the linear map $dF_p \colon T_pM \to T_{F(p)}N$, written $\operatorname{rank}_p F$. The map $F$ has **constant rank** $r$ when $\operatorname{rank}_p F = r$ at each point $p$ of $M$.
:::

::: lean def:sie-rank
:::

By @prop:tgt-jacobian, the matrix of $dF_p$ in coordinate tangent vectors is the Jacobian matrix of a local representative $\hat{F} = \psi \circ F \circ \varphi^{-1}$ at $\varphi(p)$. So $\operatorname{rank}_p F$ is the rank of this matrix, and we compute it in any pair of charts. Another pair of charts multiplies the matrix by invertible Jacobian matrices of transition maps on both sides, which does not change its rank.

Let $M$ have dimension $m$ and $N$ dimension $n$. Since $dF_p$ goes from a space of dimension $m$ to a space of dimension $n$, its rank is at most $\min(m, n)$. The two cases of the largest rank have names.

::: definition def:sie-immersion (Immersion)
A smooth map $F \colon M \to N$ is an **immersion** when $dF_p$ is injective at each point $p \in M$, that is, $\operatorname{rank}_p F = \dim M$ for all $p$.
:::

::: lean def:sie-immersion
:::

::: definition def:sie-submersion (Submersion)
A smooth map $F \colon M \to N$ is a **submersion** when $dF_p$ is surjective at each point $p \in M$, that is, $\operatorname{rank}_p F = \dim N$ for all $p$.
:::

::: lean def:sie-submersion
:::

We also say that $F$ is an immersion at $p$, or a submersion at $p$, when the condition holds at the one point $p$. An immersion needs $m \le n$ and a submersion needs $m \ge n$. A map that is both is a local diffeomorphism, by the inverse function theorem (@thm:tgt-inverse-function).

Here are the standard examples.

- The inclusion $\mathbb{R}^m \to \mathbb{R}^n$, $\mathbf{x} \mapsto (\mathbf{x}, \mathbf{0})$, for $m \le n$, is an immersion. Its Jacobian matrix is $I_m$ over a zero block.
- The projection $\mathbb{R}^m \to \mathbb{R}^n$, $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^n)$, for $m \ge n$, is a submersion. Its Jacobian matrix is $I_n$ beside a zero block.
- The inclusion $\iota \colon S^n \to \mathbb{R}^{n+1}$ is an immersion: by @prop:tgt-level-set, $d\iota_p$ is an isomorphism of $T_pS^n$ onto the plane $p^\perp$.
- The projection $M \times N \to M$ of a product is a submersion. In product charts it is the projection of $\mathbb{R}^{m+n}$ onto $\mathbb{R}^m$.
- The quotient map $S^2 \to \mathbb{R}P^2$ is a local diffeomorphism (@prop:tgt-double-cover), so it is an immersion and a submersion.
- The curve $c(t) = (t^2, t^3)$ in $\mathbb{R}^2$ is smooth, but $c'(0) = (0, 0)$. So it is not an immersion at $0$, and its image has a cusp there.

A smooth curve $\gamma \colon J \to M$ on an open interval is an immersion exactly when its velocity $\gamma'(t)$ never vanishes, since $d\gamma_t$ sends $d/dt$ to $\gamma'(t)$ (@def:tgt-velocity). A smooth function $f \colon M \to \mathbb{R}$ is a submersion at $p$ exactly when $df_p \ne 0$.

## The height of a torus

::: example ex:sie-torus-height (The height function of an upright torus)
Stand the torus @eq:smf-torus with the radii $a = 2$ and $b = 1$ on its rim. We swap the coordinates $y$ and $z$, a linear isomorphism of $\mathbb{R}^3$, so the torus $T$ is the image of
$$ X(u, v) = \big( (2 + \cos v)\cos u, \ \sin v, \ (2 + \cos v)\sin u \big) , $$ {#eq:sie-upright-torus}
and its axis is the $y$-axis. By @ex:smf-torus, the restrictions of $X$ to open squares of side $2\pi$ are inverses of charts, the angle charts. The height $h(x, y, z) = z$ restricted to $T$ has, in an angle chart, the local representative
$$ \hat{h}(u, v) = (2 + \cos v) \sin u , \qquad \nabla \hat{h} = \big( (2 + \cos v)\cos u, \ -\sin v \sin u \big) . $$
Since $2 + \cos v \ge 1$, the first component vanishes only where $\cos u = 0$, so $\sin u = \pm 1$. The second component then vanishes only where $\sin v = 0$. So $dh_p = 0$ at the four points $(u, v) = (\pi/2, 0)$, $(\pi/2, \pi)$, $(-\pi/2, \pi)$ and $(-\pi/2, 0)$, with the heights $3$, $1$, $-1$ and $-3$. At all other points $\operatorname{rank}_p h = 1$, and $h$ is a submersion there.
:::

The four points are the top and the bottom of the torus, and the top and the bottom of its hole, as in @fig:sie-torus-height. A level curve $h = c$ between two of these heights is one circle or two circles, and it changes its shape when $c$ passes $\pm 1$ or $\pm 3$. At the heights $\pm 1$ it is a figure eight, which crosses itself at the point where the rank drops. By @thm:sie-regular-level-set, a level curve can cross itself only at a point where the rank drops.

::: figure fig:sie-torus-height {fig=g4-sie-torus-height width=1.0}
The height on the upright torus @eq:sie-upright-torus. (a) The torus with level curves of the height and its four critical points, at the heights $3$, $1$, $-1$ and $-3$ from the top. (b) The same level curves in the square of the angles $(u, v)$, with the values at the critical points. The level curves at the heights $\pm 1$ cross themselves at the critical points; the top and the bottom edge of the square are glued.
:::

## The figure eight

::: example ex:sie-figure-eight (The figure eight is an immersion)
Let $\beta(t) = (\sin 2t, \sin t)$ for $-\pi < t < \pi$, the curve of @fig:sie-opening (a). Its velocity is $\beta'(t) = (2\cos 2t, \cos t)$. If $\cos t = 0$ then $\cos 2t = 2\cos^2 t - 1 = -1$, so the velocity never vanishes, and $\beta$ is an immersion. With $s = \cos^2 t$, the squared speed is $4(2s - 1)^2 + s$, which is smallest at $s = 15/32$, with the value $31/64$. So the speed is at least $\sqrt{31}/8 \approx 0.696$.

The map is also one to one. If $\sin t_1 = \sin t_2$ and $\sin 2t_1 = \sin 2t_2$, then $\sin t_1 \cos t_1 = \sin t_2 \cos t_2$. When $\sin t_1 \ne 0$ this gives $\cos t_1 = \cos t_2$, so $t_1 = t_2$. When $\sin t_1 = 0$, both $t_i$ lie in $\{ 0 \}$, the only zero of $\sin$ in $(-\pi, \pi)$.
:::

The ends of the interval run into the point $\beta(0) = (0, 0)$, since $\beta(t) \to (0, 0)$ as $t \to \pm\pi$. So the image is a closed curve that crosses itself, although $\beta$ is one to one. @sec:sie-embeddings shows that this makes $\beta$ a poor model of its image.

## Rank near a point

The rank can drop at a point, as at the four points of the torus, but it cannot drop near a point.

::: proposition prop:sie-rank-semicontinuous (The rank can only go up nearby) {lean="none: this library has not stated it yet"}
Let $F \colon M \to N$ be smooth and $\operatorname{rank}_p F = r$. Then $p$ has a neighbourhood $U$ with $\operatorname{rank}_q F \ge r$ for all $q \in U$. In particular, if $F$ is an immersion or a submersion at $p$, then it is one on a neighbourhood of $p$.
:::

::: proof
In charts at $p$ and $F(p)$, the rank of $dF_q$ is the rank of the Jacobian matrix $D\hat{F}$ at $\varphi(q)$. The rank of a matrix is at least $r$ exactly when some $r \times r$ minor is not zero. At $p$ one such minor is not zero. It is a polynomial in the entries of $D\hat{F}$, so it is a continuous function of $q$, and it stays nonzero on a neighbourhood of $p$. If $r = \dim M$ or $r = \dim N$, the rank cannot go above $r$, so it equals $r$ on this neighbourhood.
:::

So the points where $F$ is a submersion form an open set, and so do the points where $F$ is an immersion. The set where the rank is smaller than its largest value is closed. The rank theorem of the next section needs constant rank, and this proposition supplies it for immersions and submersions.

::: check chk:sie-rank
1. Find the rank of $F(x, y) = (x^2, y)$ at each point of $\mathbb{R}^2$. Where is $F$ a submersion?
2. Is the curve $t \mapsto (\cos t, \sin t, t)$ in $\mathbb{R}^3$ an immersion? Is the map $(x, y, z) \mapsto x^2 + y^2$ from $\mathbb{R}^3$ to $\mathbb{R}$ a submersion?
3. Why is there no immersion of $S^3$ into $\mathbb{R}^2$?
:::
