---
title: Stabilizers, cuts and blow-ups
---

Freeness was a hypothesis in all theorems. We look at a circle that fails it a little. Then we use reduction to cut a manifold along a level of a moment map.

## When the action is not free

Let $t \in \mathbb{R}/\mathbb{Z}$ act on $\mathbb{C}^2$ by $t \cdot (z_1, z_2) = (e^{-2\pi it}z_1, e^{-4\pi it}z_2)$. The moment map is $\mu = \pi\lvert z_1\rvert^2 + 2\pi\lvert z_2\rvert^2$. Let $c > 0$. The level is a compact manifold, but the action on it is not free: $t = \frac12$ keeps the points with $z_1 = 0$. All other stabilizers are trivial. If $z_2 \ne 0$, we can turn it to a positive number. Then $z_1$ is a point of the disc $\pi\lvert z_1\rvert^2 < c$, and only $t = \frac12$ remains. So this part of the quotient is the disc modulo $z_1 \mapsto -z_1$. That is a cone with the total angle $\pi$. The points with $z_2 = 0$ form one more orbit, where the action is free. The whole quotient is a sphere with one cone point and with the area $\frac c2$ (@fig:redu-cone).

::: figure fig:redu-cone {fig=g16-redu-cone width=0.9}
(a) The disc of the $z_1$. Opposite points are one orbit, and the boundary circle is one orbit. (b) The quotient is a sphere with a cone point of angle $\pi$.
:::

A space that is locally a quotient of $\mathbb{R}^k$ by a finite group is called an *orbifold*. If $0$ is a regular value of $\mu$, all stabilizers on the level are finite, and the reduced space is a symplectic orbifold. If $0$ is a critical value, the level can have singular points. Sjamaar and Lerman proved in 1991 that the quotient is then still a union of symplectic manifolds that fit together [@sjamaarlerman1991]. We state both facts and do not use them.

## Cutting along a level

Let the circle act on $(M, \omega)$ with the moment map $\mu$, and let it act freely on the nonempty level $\mu^{-1}(c)$. We want to keep the part $\mu > c$ and close it in a symplectic way. Let the circle act on $M \times \mathbb{C}$ by
$$ t \cdot (x, w) = (t \cdot x, e^{2\pi it}w) , \qquad \nu(x, w) = \mu(x) - \pi\lvert w\rvert^2 . $$ {#eq:redu-cut-action}
On $\mathbb{C}$ this is the opposite of the action in Chapter 5, so the sign of $\pi\lvert w\rvert^2$ is negative. On the level $\nu = c$ we have $\pi\lvert w\rvert^2 = \mu(x) - c \ge 0$.

::: theorem thm:redu-cut (The symplectic cut) {lean="none: Mathlib has no symplectic manifolds and no moment maps"}
The circle acts freely on $\nu^{-1}(c)$. Let $M_{\ge c} = (M \times \mathbb{C})//_cS^1$. The map
$$ i_+ \colon \{ \mu > c \} \to M_{\ge c} , \quad i_+(x) = \Bigl[ x, \sqrt{(\mu(x) - c)/\pi} \Bigr] , $$ {#eq:redu-cut-map}
is a symplectic embedding onto an open set. The complement of the image is an embedded symplectic submanifold of codimension $2$, and it is symplectomorphic to $M//_cS^1$.
:::

::: proof
*Freeness.* Let $t$ keep $(x, w)$ in the level. If $w \ne 0$, then $e^{2\pi it} = 1$. If $w = 0$, then $\mu(x) = c$, and the action on $\mu^{-1}(c)$ is free. So $t = 0$, and @thm:redu-mwm applies.

*The open part.* The map $x \mapsto (x, w(x))$ with $w(x) = \sqrt{(\mu(x) - c)/\pi}$ is smooth on $\{\mu > c\}$. Since $w$ is real, the form of $\mathbb{C}$ pulls back to $0$, and the form of $M \times \mathbb{C}$ pulls back to $\omega$. So $i_+$ pulls the reduced form back to $\omega$. Hence it is an immersion between manifolds of equal dimension. An orbit with $w \ne 0$ has exactly one point with $w > 0$. So $i_+$ is injective, and its image consists of the orbits with $w \ne 0$. An injective local diffeomorphism is a diffeomorphism onto an open set.

*The complement.* It consists of the orbits in $C = \mu^{-1}(c) \times \{0\}$, a closed invariant submanifold of the level. So $C/S^1 = M//_cS^1$ has a smooth injective map $j$ to $M_{\ge c}$. A closed set of $C/S^1$ comes from a closed invariant set, so $j$ is a closed map. Both forms pull back to the restriction of $\omega$ on $C$, so $j^*$ of the reduced form is $\omega_c$. In particular $j$ is an immersion, and so an embedding. The dimension of $M//_cS^1$ is $\dim M - 2$.
:::

The manifold $M_{\ge c}$ is the **[[symplectic-cut|symplectic cut]]** of $M$ at $c$ [@lerman1995]. As a set it is $\{\mu \ge c\}$ with each circle of $\mu^{-1}(c)$ shrunk to a point. For $\{\mu \le c\}$ use the usual action on $\mathbb{C}$ and $\mu + \pi\lvert w\rvert^2$. For $M = \mathbb{C}$ and $\mu = \pi\lvert z\rvert^2$ the cut replaces a disc by one point (@fig:redu-cut).

::: figure fig:redu-cut {fig=g16-redu-cut width=0.95}
The cut of $\mathbb{C}$ at $c$. (a) The disc $\mu < c$ is taken away, and its boundary is one orbit. (b) The orbit becomes one point. The image of the moment map is now $[c, \infty)$.
:::

## Blowing up a point

Let $B(R)$ be the open ball of radius $R$ in $\mathbb{C}^n$, and let $\psi \colon B(R) \to M$ be a symplectic embedding into a manifold of dimension $2n$. Let $0 < r < R$. Cut the ball at $c = \pi r^2$ with the moment map $\pi\lvert z\rvert^2$. The cut $B(R)_{\ge c}$ contains the shell $r < \lvert z\rvert < R$ and the reduced space $E$ at the level $c$. By @exr:redu-scaled-fs this is $\mathbb{C}P^{n-1}$ with the form $r^2\omega_{\mathrm{FS}}$.

::: definition def:redu-blow-up (Symplectic blow-up) {lean="none: Mathlib has no symplectic manifolds"}
The **[[symplectic-blow-up|symplectic blow-up]]** of $M$ of size $\pi r^2$ along $\psi$ is the manifold that we get from $M \setminus \psi(\{\lvert z\rvert \le r\})$ and $B(R)_{\ge c}$ when we identify $\psi(z)$ with $i_+(z)$ for $r < \lvert z\rvert < R$.
:::

The identification is a symplectomorphism of open sets, so the forms fit together. The result is Hausdorff. Let points $z_k$ of the shell converge in both parts. In the cut, $\lvert z_k\rvert$ has a limit $r' < R$. If $r' = r$, the limits of the $\psi(z_k)$ lie in the ball that we removed. So $r' > r$, and the two limits are identified. The blow-up depends on $r$ and $\psi$. A smaller $R > r$ gives the same manifold.

::: proposition prop:redu-blow-up-volume (Volume and lines) {lean="none: Mathlib has no symplectic manifolds"}
The blow-up is $M$ with a closed ball replaced by $(\mathbb{C}P^{n-1}, r^2\omega_{\mathrm{FS}})$. A line in this submanifold has the area $\pi r^2$. If $M$ is compact, the volume of the blow-up is $\operatorname{vol}(M) - \pi^nr^{2n}/n!$.
:::

::: proof
The first statements are @thm:redu-cut for the ball. The set $E$ has measure $0$, and its complement is $M$ without the ball $\lvert z\rvert \le r$. By @exr:darb-volume-cpn this ball has the volume $\pi^nr^{2n}/n!$.
:::

For $n = 1$ the blow-up replaces a disc by a point. For $n \ge 2$ it replaces a point by all complex directions at the point, and it pays for this with the volume of a ball.

::: example ex:redu-blow-up-plane (The projective plane)
By @prop:darb-ball-in-cpn a ball with $\pi r^2 = a < \pi$ embeds in $\mathbb{C}P^2$ around $[0 : 0 : 1]$. The blow-up has the volume $\frac{\pi^2}{2} - \frac{a^2}{2}$, and $E$ is a sphere of area $a$. A line through the point meets the ball in a disc of area $a$, which becomes a point. So the line becomes a sphere of area $\pi - a$. The torus $T^2$ still acts, and the image of its moment map is a triangle whose corner is cut off (@fig:redu-blow-up). The corner has lost the area $\frac{a^2}{2}$.
:::

::: figure fig:redu-blow-up {fig=g16-redu-blow-up width=0.95}
(a) The image of $\mathbb{C}P^2$ under the moment map of $T^2$. The ball lies over the shaded corner. (b) The image of the blow-up. The new edge is the image of $E$.
:::

::: check chk:redu-cuts
1. Let $\mu = \pi\lvert z_1\rvert^2 + 3\pi\lvert z_2\rvert^2$ on $\mathbb{C}^2$. Which cone angle has the quotient at a level $c > 0$?
2. What are the two cuts of the sphere with $\mu = 2\pi h$ at the level $0$, and what are their areas?
3. Which part of the proof of @thm:redu-cut fails if $t = \frac12$ keeps a point of $\mu^{-1}(c)$?
:::
