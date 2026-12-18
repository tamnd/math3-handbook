---
title: Normal bundles and tubes
---

Take a closed curve in $\mathbb{R}^3$ and a small disc at each of its points, at right angles to the curve. The discs fill a thin tube round the curve, and different discs do not meet. The disc at a point lies in the plane of the normal vectors there. These planes form a bundle over the curve, and the tube is a copy of the vectors of length less than the radius. This section makes the picture exact.

## The normal bundle

::: definition def:vbd-normal-bundle (Normal bundle)
Let $M \subseteq \mathbb{R}^n$ be an embedded submanifold of dimension $m$. The normal space at $p \in M$ is $N_pM = (T_pM)^\perp$, the orthogonal complement of $T_pM$ in $\mathbb{R}^n$. The **normal bundle** of $M$ is
$$ NM = \{ (p, v) \in M \times \mathbb{R}^n : v \perp T_pM \} , \qquad (p, v) \mapsto p . $$ {#eq:vbd-normal-bundle}
:::

::: proposition prop:vbd-normal-subbundle (The normal bundle is a bundle)
The normal bundle $NM$ is a subbundle of $M \times \mathbb{R}^n$ of rank $n - m$, and $TM \oplus NM \cong M \times \mathbb{R}^n$.
:::

::: proof
Let $p_0 \in M$. By @thm:sie-slice-chart there is a slice chart $(W, (x, y))$ of $\mathbb{R}^n$ at $p_0$ with $M \cap W = \{ y = 0 \}$. The map $F = y \colon W \to \mathbb{R}^{n - m}$ is a submersion with $M \cap W = F^{-1}(0)$. By @thm:sie-regular-level-set, $T_pM = \ker dF_p$ for $p \in M \cap W$. The kernel of the Jacobian matrix $DF(p)$ is the orthogonal complement of its rows, the gradients $\nabla F^1(p), \dots, \nabla F^{n - m}(p)$. So these gradients span $N_pM$, and they are linearly independent, since $DF(p)$ has rank $n - m$. They are smooth sections of $M \times \mathbb{R}^n$ over $M \cap W$ and a basis of each $N_pM$, so $NM$ is a subbundle of rank $n - m$. Each fibre $\mathbb{R}^n$ is the orthogonal sum $T_pM \oplus N_pM$, and $(p, w, u) \mapsto (p, w + u)$ is an isomorphism of $TM \oplus NM$ with $M \times \mathbb{R}^n$ by @lem:vbd-fibrewise-iso.
:::

The gradients in the proof give a useful rule. If $M = F^{-1}(c)$ for a regular value $c$ of $F \colon \mathbb{R}^n \to \mathbb{R}^{n - m}$, then the gradients $\nabla F^1, \dots, \nabla F^{n - m}$ are a global frame of $NM$, and $NM$ is trivial (@exr:vbd-normal-level-set). For the sphere $S^2 = F^{-1}(1)$ with $F = x^2 + y^2 + z^2$, the frame is $\nabla F = 2p$, and $NS^2 = \{ (p, tp) \}$ is trivial, as in @ex:vbd-sum-tangent-normal.

The same definition works inside a manifold. If $S \subseteq M \subseteq \mathbb{R}^n$ are embedded submanifolds, the normal space of $S$ in $M$ at $p$ is $T_pM \cap (T_pS)^\perp$. It is a subbundle of $TM|_S$ by the same proof, with slice charts of $M$. The next example is a normal bundle that is not trivial.

::: example ex:vbd-mobius-core (The core circle of a Möbius band)
Let $M$ be the Möbius surface in $\mathbb{R}^3$ given by
$$ \mathbf{x}(t, s) = \big( (2 + s\cos\tfrac{t}{2}) \cos t, \ (2 + s\cos\tfrac{t}{2}) \sin t, \ s\sin\tfrac{t}{2} \big) , \qquad \lvert s \rvert < 1 , $$ {#eq:vbd-mobius-surface}
and let $C = \{ \mathbf{x}(t, 0) \}$ be its core circle of radius $2$. Along $C$ the vectors
$$ \mathbf{x}_t(t, 0) = (-2\sin t, \, 2\cos t, \, 0) , \qquad \mathbf{n}(t) = \mathbf{x}_s(t, 0) = \big( \cos\tfrac{t}{2}\cos t, \, \cos\tfrac{t}{2}\sin t, \, \sin\tfrac{t}{2} \big) $$
are orthogonal and span $T_pM$. So $\mathbf{n}(t)$ spans the normal line of $C$ in $M$. It turns half a revolution as $t$ goes once round: $\mathbf{n}(t + 2\pi) = -\mathbf{n}(t)$. The map $[t, v] \mapsto (\mathbf{x}(t, 0), v\,\mathbf{n}(t))$ from the Möbius bundle $E_1$ of @ex:vbd-mobius-band is well defined, since $[t + 2\pi, -v]$ goes to $-v\,\mathbf{n}(t + 2\pi) = v\,\mathbf{n}(t)$. It is smooth, since in a chart @eq:vbd-mobius-chart it reads $(t, v) \mapsto (\mathbf{x}(t, 0), v\,\mathbf{n}(t))$. It is linear and bijective on each fibre, so by @lem:vbd-fibrewise-iso the normal bundle of $C$ in $M$ is isomorphic to $E_1$, and it is not trivial.
:::

@fig:vbd-normal shows the two cases: the normal planes along a knotted curve in $\mathbb{R}^3$, and the normal lines along the core of the Möbius surface.

::: figure fig:vbd-normal {fig=g4-vbd-normal width=1.0}
(a) A trefoil knot in $\mathbb{R}^3$ with a normal frame at sixteen points, and the tube of radius $0.3$ round it. The frame comes back to itself after one turn. (b) The core circle of the Möbius surface @eq:vbd-mobius-surface with the normal vector $\mathbf{n}(t)$ of @ex:vbd-mobius-core. After one turn, $\mathbf{n}$ comes back as $-\mathbf{n}$.
:::

## The tubular neighbourhood theorem

For $\varepsilon > 0$, let $NM_\varepsilon = \{ (p, v) \in NM : \lvert v \rvert < \varepsilon \}$, and let $U_\varepsilon$ be the set of points of $\mathbb{R}^n$ at distance less than $\varepsilon$ from $M$. The end point map is
$$ E \colon NM \to \mathbb{R}^n , \qquad E(p, v) = p + v . $$ {#eq:vbd-endpoint}

::: theorem thm:vbd-tubular (Tubular neighbourhood theorem)
Let $M \subseteq \mathbb{R}^n$ be a compact embedded submanifold. There is an $\varepsilon > 0$ such that $E$ maps $NM_\varepsilon$ diffeomorphically onto $U_\varepsilon$.
:::

The set $U_\varepsilon$ is called a **tubular neighbourhood** of $M$. Before the proof, look at the sphere. Here $E(p, tp) = (1 + t)p$. For $\lvert t \rvert < 1$ this is a diffeomorphism of $NS^2_1$ onto the shell $0 < \lvert x \rvert < 2$, with the inverse $x \mapsto (x / \lvert x \rvert, \, x - x / \lvert x \rvert)$. So $\varepsilon = 1$ works. Each larger $\varepsilon$ fails. Take $0 < \delta < \min(1, \varepsilon - 1)$. Then $E(p, -(1 + \delta)p) = -\delta p = E(-p, (1 - \delta)p)$, and both normal vectors have length less than $\varepsilon$. For $\delta = 0.2$ this reads $E(p, -1.2p) = -0.2p = E(-p, 0.8p)$. The normals from opposite points cross at the centre. For a curve, the normals from nearby points cross at the distance of the radius of curvature, and $\varepsilon$ can be at most the smallest radius of curvature. @fig:vbd-tubular shows this for an ellipse.

::: figure fig:vbd-tubular {fig=g4-vbd-tubular width=1.0}
The ellipse $x^2/4 + y^2 = 1$ and its normal segments of length $\varepsilon$ on both sides. Its smallest radius of curvature is $b^2/a = 0.5$, at the ends of the long axis. (a) For $\varepsilon = 0.4$ the segments do not meet, and they fill the tube. (b) For $\varepsilon = 0.9$ the inner segments cross near the two ends, and $E$ is not injective.
:::

::: proof
The total space $NM$ is a manifold of dimension $m + (n - m) = n$, and $E$ is smooth. We do it in four steps.

1. The differential is an isomorphism on the zero section. At $(p, 0)$, the tangent space of $NM$ contains the tangent vectors of the zero section, and $dE$ sends them to $T_pM$, since $E(q, 0) = q$. It also contains the tangent vectors of the fibre, and $dE$ sends them to $N_pM$, since $E(p, v) = p + v$. So the image of $dE_{(p, 0)}$ is $T_pM + N_pM = \mathbb{R}^n$. By the dimension count, $dE_{(p, 0)}$ is an isomorphism.
2. The differential is an isomorphism near the zero section. The set where $dE$ is invertible is open, since it is where a determinant in local coordinates is not zero. It contains the zero section, which is compact, a copy of $M$. So it contains $NM_\delta$ for some $\delta > 0$. If not, there are points $(p_k, v_k)$ with $\lvert v_k \rvert \to 0$ where $dE$ is not invertible. A subsequence of $p_k$ converges to a point $p$, so a subsequence of the points $(p_k, v_k)$ converges to $(p, 0)$. The set where $dE$ is not invertible is closed, so it contains $(p, 0)$, a point of the zero section. This is a contradiction. By @thm:tgt-inverse-function, $E$ is a local diffeomorphism on $NM_\delta$.
3. The map $E$ is injective on $NM_\varepsilon$ for a small $\varepsilon \le \delta$. If not, there are pairs $(p_k, v_k) \ne (q_k, w_k)$ with $\lvert v_k \rvert, \lvert w_k \rvert < 1/k$ and $p_k + v_k = q_k + w_k$. Pass to subsequences with $p_k \to p$ and $q_k \to q$. Then $p = \lim (p_k + v_k) = \lim (q_k + w_k) = q$. Both sequences of pairs converge to $(p, 0)$, and by @thm:tgt-inverse-function $E$ is injective on a neighbourhood of $(p, 0)$. For large $k$ both pairs lie in this neighbourhood, which is a contradiction.
4. The image is $U_\varepsilon$. The distance from $E(p, v)$ to $M$ is at most $\lvert v \rvert < \varepsilon$. Conversely, let $x \in U_\varepsilon$. The function $q \mapsto \lvert x - q \rvert^2$ on the compact set $M$ has a minimum at some $p$, with $\lvert x - p \rvert < \varepsilon$. For each curve $c$ in $M$ with $c(0) = p$, the derivative of $\lvert x - c(t) \rvert^2$ at $t = 0$ is $-2 \langle x - p, c'(0) \rangle = 0$. So $x - p \perp T_pM$, and $x = E(p, x - p)$.

So $E$ is a bijective local diffeomorphism of $NM_\varepsilon$ onto $U_\varepsilon$. Its inverse is smooth, since near each point it is the local inverse of the inverse function theorem.
:::

The proof gives more than it states. The point $p$ of step 4 is the only nearest point of $M$ to $x$, by the injectivity, so the nearest point map $U_\varepsilon \to M$, $x \mapsto p$, is smooth. It is a retraction: it fixes the points of $M$. The theorem also holds for noncompact $M$, with a positive function $\varepsilon(p)$ in place of the constant, by a partition of unity.

## The tube of a closed curve

Let $C \subseteq \mathbb{R}^3$ be a closed curve, the image of an embedding $S^1 \to \mathbb{R}^3$. Its normal bundle has rank $2$, and it is trivial: @exr:vbd-tube-curve builds a global frame $V, Z$ of $NC$. A trivialization $NC \cong C \times \mathbb{R}^2$ sends $NC_\varepsilon$ to $C \times \{ \text{disc of radius } \varepsilon \}$ when the frame is orthonormal. So by @thm:vbd-tubular the tube $U_\varepsilon$ is diffeomorphic to $S^1 \times D^2$, a solid torus, for each knot, as in @fig:vbd-normal. The Möbius surface gives the contrast. A thin band round its core circle inside the surface is the set $\{ \lvert s \rvert < \varepsilon \}$, a copy of $(NC)_\varepsilon$ for the bundle $E_1$, and it is a Möbius band, not an annulus.

::: check chk:vbd-normal
1. What is the rank of the normal bundle of a curve in $\mathbb{R}^3$, and of a surface in $\mathbb{R}^4$?
2. For the circle $x^2 + y^2 = 1$ in $\mathbb{R}^2$, give a global frame of $NS^1$ and the largest $\varepsilon$ for which @thm:vbd-tubular holds.
3. Check that $\mathbf{n}(t + 2\pi) = -\mathbf{n}(t)$ for the vector $\mathbf{n}$ of @ex:vbd-mobius-core.
:::
