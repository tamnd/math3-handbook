---
title: Sections and frames
---

A vector field on $M$ chooses a tangent vector at each point (@def:vff-vector-field). The same idea works in every bundle.

::: definition def:vbd-section (Section)
Let $\pi \colon E \to M$ be a vector bundle. A **section of a bundle** $E$ is a map $s \colon M \to E$ with $\pi \circ s = \mathrm{id}_M$, so that $s(p) \in E_p$ for each $p$. It is a smooth section when $s$ is smooth. A section over an open set $U$ is a section of the bundle $\pi^{-1}(U) \to U$, a local section. The smooth sections of $E$ form a vector space $\Gamma(E)$, with the operations in each fibre, and we may multiply them by smooth functions: $(fs)(p) = f(p) s(p)$.
:::

Each bundle has the zero section $p \mapsto 0_p$, the zero of $E_p$. It is smooth, since in a local trivialization it reads $p \mapsto (p, \mathbf{0})$. In general, a local trivialization $\Phi$ over $U$ turns a section $s$ over $U$ into a map $\sigma \colon U \to \mathbb{R}^k$ with $\Phi(s(p)) = (p, \sigma(p))$, and $s$ is smooth exactly when $\sigma$ is smooth. The sections of $TM$ are the vector fields of Chapter 5, and the sections of $T^*M$ are the covector fields, which Chapter 8 calls $1$-forms.

::: definition def:vbd-frame (Local frame)
Let $E$ be a bundle of rank $k$. A **local frame** of $E$ over an open set $U$ is a family of smooth sections $s_1, \dots, s_k$ over $U$ such that $s_1(p), \dots, s_k(p)$ is a basis of $E_p$ for each $p \in U$. It is a global frame when $U = M$.
:::

::: example ex:vbd-coordinate-frame (Coordinate frames)
A chart $(U, (x^i))$ gives the local frame $\partial/\partial x^1, \dots, \partial/\partial x^n$ of $TM$ over $U$ and the local frame $dx^1, \dots, dx^n$ of $T^*M$. A local trivialization $\Phi$ over $U$ gives the local frame $s_i(p) = \Phi^{-1}(p, \mathbf{e}_i)$. For the trivializations @eq:vbd-tangent-trivialization this is the coordinate frame again.
:::

::: definition def:vbd-trivial (Trivial bundle)
A vector bundle $E$ of rank $k$ over $M$ is a **trivial bundle** if it is isomorphic to the product $M \times \mathbb{R}^k$, that is, if it has a global trivialization. We write $\varepsilon^k$ for the product bundle $M \times \mathbb{R}^k$.
:::

The next theorem turns the question of triviality into a question about sections.

::: theorem thm:vbd-frame-trivial (Frames and trivializations)
Let $E$ be a vector bundle of rank $k$ over $M$, and $U \subseteq M$ open. For each local frame $s_1, \dots, s_k$ over $U$ there is exactly one local trivialization $\Phi$ over $U$ with $\Phi(s_i(p)) = (p, \mathbf{e}_i)$. In particular, $E$ is trivial if and only if it has a global frame.
:::

::: proof
Let $F \colon U \times \mathbb{R}^k \to \pi^{-1}(U)$ be $F(p, c) = \sum_i c^i s_i(p)$. It is linear on each fibre and a bijection, since the $s_i(p)$ are a basis of $E_p$. It is smooth: in a local trivialization $\Psi$ over a set $V \subseteq U$, with $\Psi(s_i(p)) = (p, \sigma_i(p))$, it reads $(p, c) \mapsto (p, S(p) c)$, where $S(p)$ is the matrix with the columns $\sigma_i(p)$. So $F$ is a bundle homomorphism over $U$, an isomorphism on each fibre, and a bundle isomorphism by @lem:vbd-fibrewise-iso. Its inverse $\Phi = F^{-1}$ is a local trivialization with $\Phi(s_i(p)) = (p, \mathbf{e}_i)$, and this condition fixes $\Phi$ on each fibre by linearity. Conversely, a global trivialization $\Phi$ gives the global frame $\Phi^{-1}(p, \mathbf{e}_i)$ of @ex:vbd-coordinate-frame.
:::

So a line bundle is trivial exactly when it has a smooth section with no zero. The Möbius band has no such section, by @ex:vbd-mobius-section, and it is not trivial, as we know.

## Parallelizable manifolds

::: definition def:vbd-parallelizable (Parallelizable manifold)
A smooth manifold $M$ is **parallelizable** if its tangent bundle $TM$ is trivial, that is, if $TM$ has a global frame.
:::

Every open set of $\mathbb{R}^n$ is parallelizable, with the frame $\partial/\partial x^1, \dots, \partial/\partial x^n$. The circle is parallelizable with the frame $\partial_\theta$ of @sec:vbd-pictures. On the torus of revolution @eq:smf-torus, the angle fields $\partial/\partial u$ and $\partial/\partial v$ are smooth on all of $T^2$, since two angle charts differ by a translation, and they are a basis of each tangent plane. So the torus is parallelizable (@exr:vbd-tt2). The sphere $S^3$ is the next example. Write a point of $\mathbb{R}^4$ as a quaternion $q = x_1 + x_2 i + x_3 j + x_4 k$, with $i^2 = j^2 = k^2 = ijk = -1$.

::: proposition prop:vbd-ts3-trivial (The sphere S^3 is parallelizable)
For $q \in S^3$ let $X_1(q) = iq$, $X_2(q) = jq$ and $X_3(q) = kq$, the products of quaternions. In coordinates,
$$ X_1 = (-x_2, x_1, -x_4, x_3) , \quad X_2 = (-x_3, x_4, x_1, -x_2) , \quad X_3 = (-x_4, -x_3, x_2, x_1) . $$ {#eq:vbd-s3-frame}
These are smooth vector fields on $S^3$, and at each point $q$ they are an orthonormal basis of $T_qS^3$. So $TS^3$ is trivial.
:::

::: proof
Multiply out: $iq = x_1 i - x_2 + x_3 ij + x_4 ik = -x_2 + x_1 i - x_4 j + x_3 k$, since $ij = k$ and $ik = -j$. This is $X_1$, and $X_2$ and $X_3$ come out in the same way. The maps are linear, so they are smooth on $\mathbb{R}^4$. The inner product of $\mathbb{R}^4$ is $\langle a, b \rangle = \operatorname{Re}(a\bar{b})$, and $\lvert ab \rvert = \lvert a \rvert \lvert b \rvert$. So $\lvert X_m(q) \rvert = 1$ for $q \in S^3$. Also $\langle iq, q \rangle = \operatorname{Re}(i q \bar{q}) = \operatorname{Re}(i) = 0$, and $\langle iq, jq \rangle = \operatorname{Re}(i q \bar{q} \bar{j}) = \operatorname{Re}(-ij) = \operatorname{Re}(-k) = 0$. The other pairs are alike. So $q, X_1(q), X_2(q), X_3(q)$ are orthonormal. Since $T_qS^3 = q^\perp$ by @thm:sie-regular-level-set, the three fields are tangent to $S^3$, and they are smooth vector fields on $S^3$ by @prop:vff-restriction. They are a basis of the $3$-dimensional space $T_qS^3$, and @thm:vbd-frame-trivial applies.
:::

These are the fields of @exr:vff-s3-frame. The field $X_1$ is the Hopf field of @prop:vff-odd-spheres, tangent to the circles of the Hopf map. @fig:vbd-ts3-frame draws the frame along one such circle, after a stereographic projection of $S^3$ to $\mathbb{R}^3$.

::: figure fig:vbd-ts3-frame {fig=g4-vbd-ts3-frame width=0.8}
The frame $X_1, X_2, X_3$ of @prop:vbd-ts3-trivial at eight points of one Hopf circle of $S^3$, drawn in $\mathbb{R}^3$ by the stereographic projection from $(0, 0, 0, 1)$. The arrows of $X_1$ are tangent to the circle. Along the circle the frame turns, but it stays a basis at each point.
:::

The same construction with the octonions shows that $S^7$ is parallelizable. A theorem of 1958, due to Bott and Milnor and to Kervaire, says that $S^0$, $S^1$, $S^3$ and $S^7$ are the only parallelizable spheres. Chapter 12 shows that every Lie group is parallelizable, by the left-invariant fields. The sphere $S^2$ is not parallelizable.

::: theorem thm:vbd-ts2-nontrivial (The tangent bundle of S^2)
The tangent bundle $TS^2$ is not trivial: there are no two smooth vector fields on $S^2$ that are a basis of $T_pS^2$ at each point $p$.
:::

::: proof
The proof uses the transition function @eq:vbd-ts2-transition on the equator and the winding number of a loop of matrices. It is given at the end of @sec:vbd-clutching, after @prop:vbd-clutching-degree. In outline: a global frame would let us deform the transition function along the equator, through invertible matrices, to a constant matrix. But its first column turns twice round the origin, and no deformation can change this.
:::

A smooth vector field $X$ on $S^2$ with no zero would give the frame $X(p)$, $p \times X(p)$, since $p \times X(p)$ is tangent and orthogonal to $X(p)$. So @thm:vbd-ts2-nontrivial also says that each smooth vector field on $S^2$ has a zero. The odd spheres behave differently: @prop:vff-odd-spheres gives a nowhere zero field on each of them.

::: check chk:vbd-sections
1. Let $s = (-y, x)$ on $S^1$, as a section of $TS^1$, and $f(x, y) = 2 + x$. Write $fs$ as $c(p) \, \partial_\theta|_p$. Is it a frame?
2. Show that $\partial/\partial x$ and $x \, \partial/\partial y$ are not a frame of $T\mathbb{R}^2$, and that $\partial/\partial x$ and $\partial/\partial y + x \, \partial/\partial x$ are.
3. Compute $X_1$, $X_2$ and $X_3$ of @eq:vbd-s3-frame at $q = (1, 0, 0, 0)$.
:::

## A first proof from G3 {#sec:vbd-sections-g3 link=G3}

G3 proved the [[hairy-ball-theorem|hairy ball theorem]] (@thm:ggb-hairy-ball): each vector field on a compact oriented surface $S$ with $\chi(S) \ne 0$ has a zero, and $S^2$ is such a surface. It follows from the [[poincare-hopf-theorem|Poincaré-Hopf theorem]] (@thm:ggb-poincare-hopf), since the indices of the zeros add up to the [[euler-characteristic|Euler characteristic]] $\chi(S^2) = 2 \ne 0$. With the remark after @thm:vbd-ts2-nontrivial, this gives a first proof that $TS^2$ is not trivial: the first field of a global frame would have no zero. The same argument shows that the tangent bundle of a compact oriented surface with $\chi \ne 0$ is not trivial. The torus, with $\chi = 0$, is parallelizable. Chapter 10 proves that every field on an even sphere $S^{2k}$ has a zero, by the degree of a map.
