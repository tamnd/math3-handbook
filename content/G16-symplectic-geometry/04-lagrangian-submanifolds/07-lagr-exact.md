---
title: Exact Lagrangian submanifolds
---

On a Lagrangian submanifold $L$ of $T^*Q$ the form $\lambda$ is closed, since $d\lambda = -\omega$ is zero there. We ask if it is exact.

::: definition def:lagr-exact (Exact Lagrangian submanifold) {lean="none: Mathlib has no differential forms on cotangent bundles of manifolds"}
Let $L$ be a Lagrangian submanifold of $T^*Q$, or of $\mathbb{R}^{2n} = T^*\mathbb{R}^n$. It is an **exact Lagrangian submanifold** if $\lambda|_L = df$ for a smooth function $f$ on $L$. A Lagrangian immersion $w \colon L \to T^*Q$ is exact if $w^*\lambda$ is exact.
:::

Fibers and conormal bundles are exact, because $\lambda$ is zero on them. The graph $\Gamma_\alpha$ is exact exactly if $\alpha$ is, by @prop:lagr-tautological.

*Hamiltonian maps keep exactness.* Let $\varphi_t = \varphi_H^t$ be a Hamiltonian flow on $T^*Q$ with the field $X_t$. By @lem:darb-time-derivative and Cartan's formula,
$$ \frac{d}{dt}\varphi_t^*\lambda = \varphi_t^*\bigl( i_{X_t}d\lambda + d(\lambda(X_t)) \bigr) = d\bigl( (\lambda(X_t) - H_t) \circ \varphi_t \bigr) . $$ {#eq:lagr-exact-flow}
So $\varphi_t^*\lambda - \lambda$ is exact, and $\varphi_t(L)$ is exact if $L$ is. In $\mathbb{R}^{2n}$ this holds for each symplectomorphism $\varphi$. There $\varphi^*\lambda - \lambda$ is closed, so it is exact by @thm:drc-poincare-lemma.

## Curves in the plane

::: proposition prop:lagr-plane-exact (No exact closed curves in the plane) {lean="none: Mathlib has no Jordan curve theorem and no Stokes theorem for domains with a smooth boundary"}
Let $C \subset \mathbb{R}^2$ be an embedded closed curve. Then $\bigl| \int_C \lambda \bigr|$ is the area inside $C$. So $C$ is not exact.
:::

::: proof
By @thm:stk-jordan-brouwer, $\mathbb{R}^2 \setminus C$ has two components, a bounded one $D$ and an unbounded one, and $C$ is the boundary of each. Near a point of $C$ take a chart in which $C$ is a line. The two half discs lie in one component each, and both components come near the point. So one half disc is in $D$ and the other is not. Hence $D \cup C$ is a compact domain with the smooth boundary $C$. Give $C$ the boundary orientation. By @thm:stk-stokes,
$$ \int_C \lambda = \int_D d\lambda = -\int_D dq \wedge dp = -\operatorname{area}(D) . $$ {#eq:lagr-area-inside}
The set $D$ is open and not empty, so its area is not $0$. The integral of an exact form over a closed curve is $0$.
:::

The curve in the proof runs counterclockwise. So for a counterclockwise curve the area is $\int_C -\lambda$. An immersed curve can be exact. It needs parts that run around some region in the other direction.

::: example ex:lagr-figure-eight (A figure eight)
Let $z(t) = \cos t\,(1 + i\sin t)$ for $0 \le t \le 2\pi$. So $q = \cos t$ and $p = \cos t\sin t$. Then
$$ \lambda = p\,dq = -\cos t\sin^2 t\,dt = -d\bigl( \tfrac13\sin^3 t \bigr) , $$
and the curve is exact. Its right lobe belongs to $-\frac\pi2 \le t \le \frac\pi2$. It runs counterclockwise, and it has the area $\int -\lambda = \frac23$. The left lobe runs clockwise and has the same area. The curve passes through $0$ twice, for $t = \pm\frac\pi2$, in the directions $\mp(1 \pm i)$.
:::

## The sphere of Whitney

The figure eight is the first member of a family.

::: proposition prop:lagr-whitney-sphere (Whitney sphere) {lean="none: Mathlib has no Lagrangian immersions"}
For $n \ge 1$ let $S^n = \{ (x, y) \in \mathbb{R}^n \times \mathbb{R} : |x|^2 + y^2 = 1 \}$ and
$$ w \colon S^n \to \mathbb{C}^n , \qquad w(x, y) = (1 + iy)\,x . $$ {#eq:lagr-whitney}
This is an exact Lagrangian immersion, the **Whitney sphere**. It takes the two poles $(0, \pm1)$ to $0$, and it is one to one on the rest of $S^n$. The tangent spaces at the double point are $(1 + i)\mathbb{R}^n$ and $(1 - i)\mathbb{R}^n$.
:::

::: proof
*The form.* Here $q = x$ and $p = yx$. On the sphere $|x|^2 = 1 - y^2$. So
$$ w^*\lambda = \sum_j yx_j\,dx_j = y\,d\bigl( \tfrac12|x|^2 \bigr) = y\,d\bigl( \tfrac12(1 - y^2) \bigr) = -y^2\,dy = -d\bigl( \tfrac13y^3 \bigr) . $$ {#eq:lagr-whitney-exact}
Hence $w^*\lambda$ is exact, and $w^*\omega_0 = -d(w^*\lambda) = 0$.

*Immersion.* Let $(\xi, \eta)$ be tangent to $S^n$ at $(x, y)$, so $x \cdot \xi + y\eta = 0$. Its image is $\xi + i(y\xi + \eta x)$. If this is zero, then $\xi = 0$ and $\eta x = 0$. If $x \ne 0$, then $\eta = 0$. If $x = 0$, then $y = \pm1$, and the equation of the tangent space gives $\eta = 0$.

*Double points.* Let $w(x, y) = w(x', y')$. The real parts give $x = x'$, and the imaginary parts give $yx = y'x$. If $x \ne 0$, then $y = y'$. If $x = 0$, both points are poles, and $w = 0$ there. The tangent vectors at the poles are $(\xi, 0)$, and their images are $(1 \pm i)\xi$.
:::

For $n = 1$ we put $x = \cos t$ and $y = \sin t$, and we get the figure eight. @fig:lagr-whitney shows it, with the case $n = 2$. For $n \ge 2$ each closed $1$-form on $S^n$ is exact, so there the exactness needs no computation. Whitney used immersions of this kind, with one double point, in his work on embeddings [@whitney1944].

::: figure fig:lagr-whitney {fig=g16-lagr-whitney width=0.95}
The Whitney sphere. (a) For $n = 1$ it is a figure eight in the plane. The two lobes have the area $\frac23$ each, and the curve runs around them in opposite directions. (b) For $n = 2$ the surface lies in $\mathbb{R}^4$. The curves are its sections with $q_2 = 0$, $q_2 = 0.5$ and $q_2 = 0.8$ in the coordinates $(q_1, p_1)$. All of them pass through the middle twice. The two passages are the same point of the surface only for $q_2 = 0$. For $q_2 = c \ne 0$ they have $p_2 = \pm c\sqrt{1 - c^2}$.
:::

## Gromov's theorem and an open question

Can we remove the double point? For $n = 1$ we cannot, by @prop:lagr-plane-exact. The following theorem is stated. *Gromov [@gromov1985] proved that $\mathbb{R}^{2n}$ with $n \ge 1$ contains no closed exact Lagrangian submanifold.* The proof uses holomorphic curves. So a closed Lagrangian submanifold $L$ of $\mathbb{R}^{2n}$ always has $H^1(L) \ne 0$. In particular no sphere $S^n$ with $n \ge 2$ is one. For $n = 2$ we saw this in @cor:lagr-euclidean, but for $n = 3$ the Euler characteristic does not help.

In a cotangent bundle there are closed exact Lagrangian submanifolds, for example the zero section, the graphs of exact forms and the images $\varphi_H(Q)$ of the zero section. The *nearby Lagrangian conjecture* says that there are no others. For a closed connected manifold $Q$, each closed connected exact Lagrangian submanifold of $T^*Q$ should be $\varphi(Q)$ for some $\varphi \in \operatorname{Ham}(T^*Q)$. For $Q = S^1$ this is a statement on areas, and @exr:lagr-cylinder-circle treats the graphs. We state two more results. Hind proved the claim for $Q = S^2$ and all $L$ that are spheres [@hind2012]. Dimitroglou Rizell, Goodman and Ivrii proved it for $Q = T^2$ [@dimitroglourizellgoodmanivrii2016]. In the autumn of 2026 one preprint claims a counterexample in $T^*(S^9 \times S^{N-1})$ for some large even $N$ [@openai2026ca], another claims a proof for the Klein bottle [@gaowuyuan2026], and we do not use them.

::: check chk:lagr-exact
1. Which curves $p = u(q)$ in $T^*S^1$ with $q \in \mathbb{R}/\mathbb{Z}$ are exact?
2. Is the torus $T(a_1, \dots, a_n)$ exact? What is the integral of $\lambda$ over the circle $j$?
3. The Whitney sphere is scaled by a factor $c > 0$. What are the areas of the lobes for $n = 1$?
4. Why does Gromov's theorem not contradict @prop:lagr-whitney-sphere?
:::
