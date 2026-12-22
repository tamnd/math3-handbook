---
title: Riemannian submersions
---

Rotate $\mathbb{R}^3$ about the $z$-axis, and send each circle to one point. The points off the axis go to the half-plane of the pairs $(r, z)$ with $r > 0$. The flat metric $dr^2 + r^2 d\theta^2 + dz^2$ loses the term in $d\theta$, and $dr^2 + dz^2$ is left. This is the pattern of the section: a map that forgets the directions along its fibres and keeps the lengths across them.

Let $\pi \colon M \to N$ be a submersion between manifolds, and let $M$ have a metric. The fibre $\pi^{-1}(q)$ through $p$ is a submanifold with the tangent space $V_p = \ker d\pi_p$, the vertical space. Its orthogonal complement $H_p = V_p^\perp$ is the horizontal space. So $T_pM = V_p \oplus H_p$, and $d\pi_p$ maps $H_p$ isomorphically onto $T_{\pi(p)}N$.

::: definition def:rmet-submersion (Riemannian submersion)
Let $(M, g)$ and $(N, h)$ be Riemannian manifolds. A submersion $\pi \colon M \to N$ is a **Riemannian submersion** if $d\pi_p \colon H_p \to T_{\pi(p)}N$ is an isometry of inner product spaces for each $p \in M$, that is,
$$ \langle d\pi_p v, d\pi_p w \rangle_h = \langle v, w \rangle_g \qquad \text{for all } v, w \in H_p . $$ {#eq:rmet-submersion}
For $w \in T_qN$ and $p \in \pi^{-1}(q)$, the **horizontal lift of a vector** $w$ to $p$ is the vector $\bar{w} \in H_p$ with $d\pi_p \bar{w} = w$.
:::

::: figure fig:rmet-submersion {fig=g8-rmet-submersion width=0.95}
The Riemannian submersion $(x, y, z) \mapsto (r, z)$. Left: a fibre, a circle about the axis, and the horizontal planes at two of its points. In each plane there is the horizontal lift of the vector $w$. Right: the image of the fibre is one point $q$, with $w$ and its circle of radius $|w|$. Each horizontal circle on the left goes to this circle.
:::

A projection $B \times F \to B$ is a Riemannian submersion for the product metric and for each warped product $B \times_f F$, since the horizontal space is $T_bB$ in both cases. Thus the metric of $N$ does not determine the sizes of the fibres.

## Lifts and distances

A smooth vector field $X$ on $N$ has the horizontal lift $\bar{X}$, with $\bar{X}(p)$ the horizontal lift of $X(\pi(p))$. It is smooth. To see this, use a chart in which $\pi$ is $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^n)$ (@cor:sie-local-forms). The field with the components $X^1, \dots, X^n, 0, \dots, 0$ is smooth and is mapped to $X$. Apply Gram and Schmidt (@prop:rmet-frames) to $\partial_{n+1}, \dots, \partial_m, \partial_1, \dots, \partial_n$. The first $m - n$ fields span $V$, so subtracting the vertical part of the field gives $\bar{X}$, with smooth coefficients.

Let $v = v^V + v^H$ be the parts of $v \in T_pM$ in $V_p$ and $H_p$. Then $|d\pi_p v| = |v^H| \le |v|$. So $\pi$ does not make a curve longer, and
$$ d(\pi(p), \pi(q)) \le d(p, q) \qquad \text{for all } p, q \in M . $$ {#eq:rmet-submersion-distance}
Equality of the lengths $L(\pi \circ \gamma) = L(\gamma)$ holds for a curve $\gamma$ exactly if its velocity is horizontal at each time.

## A metric on the base

Now only $M$ has a metric. Which metric on $N$ makes $\pi$ a Riemannian submersion? By @eq:rmet-submersion we must put $|w| = |\bar{w}|$. But $w$ has a horizontal lift at each point of the fibre, and all of them must have the same length. A group that moves along the fibres guarantees this.

::: theorem thm:rmet-quotient-metric (The metric on the base)
Let $\pi \colon M \to N$ be a surjective submersion between smooth manifolds, connected or not, and let $M$ have a Riemannian metric $g$. Let $G$ be a group of isometries of $(M, g)$ that maps each fibre of $\pi$ to itself and is transitive on each fibre. Then $N$ has exactly one Riemannian metric $h$ for which $\pi$ is a Riemannian submersion.
:::

::: proof
For $q \in N$ and $w_1, w_2 \in T_qN$, equation @eq:rmet-submersion forces
$$ h_q(w_1, w_2) = \langle \bar{w}_1, \bar{w}_2 \rangle_g , $$ {#eq:rmet-quotient-metric}
where the lifts are taken at any point $p$ of the fibre over $q$. There is such a point, since $\pi$ is surjective. So $h$ is unique. We define $h$ by @eq:rmet-quotient-metric and show that the choice of $p$ does not matter.

Let $p, p' \in \pi^{-1}(q)$. There is $\varphi \in G$ with $\varphi(p) = p'$. Since $\varphi$ maps each fibre to itself, $\pi \circ \varphi = \pi$, and so
$$ d\pi_{p'} \circ d\varphi_p = d\pi_p . $$ {#eq:rmet-equivariance}
Hence $d\varphi_p$ maps $V_p$ into $V_{p'}$, and onto it, because the dimensions are equal. It is an isometry of inner product spaces, so it maps $H_p = V_p^\perp$ onto $H_{p'}$. If $\bar{w}$ is the horizontal lift of $w$ to $p$, then $d\varphi_p \bar{w}$ is horizontal, and $d\pi_{p'}(d\varphi_p \bar{w}) = w$ by @eq:rmet-equivariance. So $d\varphi_p \bar{w}$ is the horizontal lift of $w$ to $p'$. The map $d\varphi_p$ keeps inner products. So the lifts to $p$ and to $p'$ give the same number in @eq:rmet-quotient-metric.

The form $h_q$ is bilinear, symmetric and positive definite, since $w \mapsto \bar{w}$ is linear and injective. It remains to show that $h$ is smooth. Let $X, Y$ be smooth fields on an open set of $N$, and let $\sigma \colon V \to M$ be a smooth local section of $\pi$ in this set (@thm:sie-submersion-sections). Then
$$ h(X, Y) = \langle \bar{X}, \bar{Y} \rangle_g \circ \sigma \quad \text{on } V , $$
and the lifts $\bar{X}, \bar{Y}$ are smooth. So $h(X, Y)$ is smooth on $V$. By @thm:sie-submersion-sections these sets $V$ cover $N$.
:::

The proof does not use a topology on $G$, and the action of $G$ need not be free. In Chapter 11 the theorem is applied to $\pi \colon G \to G/K$ with a compact group $K$ that acts by right translations. Its orbits are the fibres $gK$, so it suffices that the metric of $G$ is invariant under the right translations by $K$.

## The Fubini-Study metric

Write $\langle z, w \rangle = \sum_j \bar{z}_j w_j$ for the complex inner product of $\mathbb{C}^{n+1}$. Its real part is the dot product of $\mathbb{R}^{2n+2}$. The map $\pi \colon S^{2n+1} \to \mathbb{C}P^n$, $\pi(z) = [z]$, is a surjective submersion whose fibres are the circles $\{ \lambda z : |\lambda| = 1 \}$ (@exr:sie-hopf-cpn). The maps $z \mapsto \lambda z$ with $|\lambda| = 1$ are isometries of the sphere, and they satisfy the hypothesis of @thm:rmet-quotient-metric.

::: definition def:rmet-fubini-study (Fubini-Study metric)
The **Fubini-Study metric** on $\mathbb{C}P^n$ is the metric that makes $\pi \colon S^{2n+1} \to \mathbb{C}P^n$ a Riemannian submersion, where $S^{2n+1}$ is the unit sphere in $\mathbb{C}^{n+1}$.
:::

At $z \in S^{2n+1}$ the vertical space is $\mathbb{R} \, iz$, and the horizontal space is the complex subspace $\{ v \in \mathbb{C}^{n+1} : \langle z, v \rangle = 0 \}$. For any $z \ne 0$ the map $z \mapsto [z]$ is defined on $\mathbb{C}^{n+1} \setminus \{ 0 \}$. A vector $u$ at $z$ there is scaled by $\frac{1}{|z|}$ on the way to the sphere, and its part along $\mathbb{C}z$ goes to $0$. So its image has the length
$$ |d\pi_z u|^2 = \frac{|u|^2 |z|^2 - |\langle z, u \rangle|^2}{|z|^4} . $$ {#eq:rmet-fubini-study}

::: example ex:rmet-fs-chart (The metric in an affine chart)
In the chart $w \mapsto [1 : w_1 : \dots : w_n]$ take $z = (1, w)$ and $u = (0, v)$ with $v \in \mathbb{C}^n$. Then @eq:rmet-fubini-study gives
$$ |v|_{w}^2 = \frac{(1 + |w|^2) |v|^2 - |\langle w, v \rangle|^2}{(1 + |w|^2)^2} . $$ {#eq:rmet-fs-chart}
For $n = 1$, $|\langle w, v \rangle|^2 = |w|^2 |v|^2$, so the metric is $\frac{|dw|^2}{(1 + |w|^2)^2}$. This is $\frac14$ of the round metric @eq:tlie-round-metric. So $\mathbb{C}P^1$ is isometric to the sphere $S^2(\frac12)$ of radius $\frac12$, and its curvature is $4$.
:::

By @eq:sie-hopf-chart the Hopf map $H \colon S^3 \to S^2$, $H(z_1, z_2) = (2z_1\bar{z}_2, |z_1|^2 - |z_2|^2)$, is $z_1/z_2$ in the stereographic chart. So $\frac12 H$ is a Riemannian submersion from $S^3$ onto $S^2(\frac12)$.

::: figure fig:rmet-hopf {fig=g8-rmet-hopf width=1.0}
The Riemannian submersion $\frac12 H \colon S^3 \to S^2(\frac12)$. Left: the circle of latitude $30$ degrees on the base, with eight points. Right: the fibres over these points, in $\mathbb{R}^3$ by stereographic projection. The thin dark circle is the fibre over the dark point. The thick curve from dot to dot is a horizontal lift of the circle. It crosses each fibre at a right angle, and it does not close.
:::

::: example ex:rmet-hopf-lift (A lift that does not close)
Over the latitude $30$ degrees, $|z_1|^2 - |z_2|^2 = \frac12$, so $|z_1|^2 = \frac34$ and $|z_2|^2 = \frac14$. Put $c = \frac{\sqrt3}{2}$, $s = \frac12$ and
$$ z(t) = \big( c \, e^{i s^2 t}, \; s \, e^{-i c^2 t} \big) , \qquad 0 \le t \le 2\pi . $$
Then $z_1 \bar{z}_2 = cs \, e^{it}$, so $H(z(t))$ runs once around the circle. The derivative is $z' = (i s^2 z_1, -i c^2 z_2)$, and $\langle z, z' \rangle = i(s^2c^2 - c^2s^2) = 0$. So $z$ is a horizontal lift. Its speed is $\sqrt{s^4c^2 + c^4s^2} = cs$, so its length is $2\pi cs = 2.7207$. This is the length $2\pi \cdot \frac12 \cos 30^\circ$ of the circle in $S^2(\frac12)$. At the end, $z(2\pi) = (e^{i\pi/2} c, e^{-3i\pi/2} s) = i \, z(0)$. The lift comes back to the same fibre, a quarter of a turn further.
:::

The failure to close is a sign of curvature. Chapter 2 calls such a turn holonomy.

::: check chk:rmet-submersions
1. Let $\pi \colon \mathbb{R}^2 \to \mathbb{R}$ be $\pi(x, y) = x + y$. Which metric $c \, dt^2$ on $\mathbb{R}$ makes $\pi$ a Riemannian submersion?
2. What is the length of the fibres of $S^{2n+1} \to \mathbb{C}P^n$?
3. The projection $(x, y) \mapsto x$ from the half-plane with $\frac{dx^2 + dy^2}{y^2}$ to $\mathbb{R}$ is a submersion. Is there a metric on $\mathbb{R}$ for which it is a Riemannian submersion?
:::
