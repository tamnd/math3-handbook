---
title: Hamiltonian flows and their sections
---

A Hamiltonian system with $m$ degrees of freedom is $\mathbf{x}' = J \nabla H(\mathbf{x})$ on an open set of $\mathbb{R}^{2m}$ (@eq:lyap-hamiltonian). Here $\mathbf{x} = (\mathbf{q}, \mathbf{p})$ holds the positions and the momenta, and
$$ J = \begin{pmatrix} 0 & I_m \\ -I_m & 0 \end{pmatrix} , \qquad \omega(\mathbf{u}, \mathbf{w}) = \mathbf{u}^{\mathsf T} J \mathbf{w} = \sum_{k=1}^{m} (u_{q_k} w_{p_k} - u_{p_k} w_{q_k}) $$ {#eq:apm-omega}
is the matrix of the standard alternating form $\omega$ of A2. For $m = 1$ the field $(H_p, -H_q)$ has divergence $H_{pq} - H_{qp} = 0$, so by Liouville's theorem the flow $\varphi_t$ keeps area (@prop:dep-volume). The same holds when $H$ also depends on $t$ with period $\tau$. The proof of @thm:dep-liouville uses only the variational equation, whose matrix has trace $0$ at every time, so the period map $\mathbf{x}(0) \mapsto \mathbf{x}(\tau)$ has determinant $1$.

The kicked rotor of @fig:apm-opening is a limit of such systems, with the force $K \sin\theta$ acting in short bursts at the whole times. Its period map is
$$ T_K(\theta, r) = (\theta + r + K\sin\theta, \ r + K\sin\theta) . $$ {#eq:apm-standard}
It is the composition of the kick $(\theta, r) \mapsto (\theta, r + K\sin\theta)$ with the free motion $(\theta, r) \mapsto (\theta + r, r)$. Each is a shear with a Jacobian determinant of $1$, so $T_K$ has determinant $1$ everywhere. @fig:apm-area follows two discs under $T_{0.97}$.

::: figure fig:apm-area {fig=n10-apm-area panels=2 width=1.0}
Discs and their images under $T_K$ for $K = 0.97$, on the plane. (a)~The disc of radius $0.4$ about $(\pi - 1, 0)$ and its images under $T_K, \dots, T_K^5$. They turn clockwise about $(\pi, 0)$ and shear. (b)~The disc of radius $0.3$ about $(0.5, 0.2)$ and its images under $T_K, T_K^2, T_K^3$. They stretch along a curve through $(0, 0)$ into a needle more than three times as long as the disc is wide. Every image has the area of its disc to three digits.
:::

::: definition def:apm-area-preserving (Area-preserving map)
Let $W \subseteq \mathbb{R}^2$ be open. A map $f \colon W \to \mathbb{R}^2$ of class $C^1$ is an **area-preserving map** if it is injective and $\det Df(\mathbf{x}) = 1$ for every $\mathbf{x} \in W$. A map of the cylinder $\mathbb{S} \times I$, with $\mathbb{S} = \mathbb{R}/2\pi\mathbb{Z}$ in this chapter (not the $\mathbb{R}/\mathbb{Z}$ of @sec:orb-circle) and an interval $I$, keeps area if a lift $F$ to $\mathbb{R} \times I$ does, where $F(\theta + 2\pi, r) = F(\theta, r) + (2\pi, 0)$.
:::

By the inverse function theorem $f$ is a diffeomorphism of $W$ onto the open set $f(W)$. So the change of variables (@thm:change-of-variables) gives $v(f(D)) = v(D)$ for every compact Jordan measurable $D \subseteq W$. The map $T_K$ keeps area on the plane, and since $T_K(\theta + 2\pi, r) = T_K(\theta, r) + (2\pi, 0)$ and $T_K(\theta, r + 2\pi) = T_K(\theta, r) + (2\pi, 2\pi)$, it also keeps area on the cylinder and on the torus.

## Sections of systems with two degrees of freedom

For $m = 2$ the flow keeps volume in $\mathbb{R}^4$, and it keeps the energy $H$. The orbits on one level set $H = E$ fill a three-dimensional set, and a Poincaré section cuts it in a surface. The derivative of the flow keeps more than volume.

::: lemma lem:apm-flow-omega (The flow keeps $\omega$)
Let $H$ be of class $C^2$ and let $X(t) = D\varphi_t(\mathbf{x})$. Then $X(t)^{\mathsf T} J X(t) = J$, that is, $\omega(X\mathbf{u}, X\mathbf{w}) = \omega(\mathbf{u}, \mathbf{w})$ for all vectors $\mathbf{u}$ and $\mathbf{w}$.
:::

::: proof
By @thm:dep-differentiable, $X' = JSX$ with $X(0) = I$, where $S$ is the Hessian matrix of $H$ at $\varphi_t(\mathbf{x})$, which is symmetric. Since $J^{\mathsf T} J = I$ and $J^2 = -I$,
$$ (X^{\mathsf T} J X)' = X^{\mathsf T} \big( S J^{\mathsf T} J + J J S \big) X = X^{\mathsf T} (S - S) X = 0 . $$
So $X^{\mathsf T} J X$ stays equal to its value $J$ at $t = 0$.
:::

::: theorem thm:apm-poincare-section (Poincaré sections keep area)
Let $H$ be of class $C^2$ on an open set $W \subseteq \mathbb{R}^4$, let $E$ be a value of $H$, and let
$$ \Sigma = \{ \mathbf{x} \in W : q_1 = 0, \ H(\mathbf{x}) = E, \ \partial H / \partial p_1 (\mathbf{x}) > 0 \} . $$
Near each of its points $\Sigma$ is a surface with the coordinates $(q_2, p_2)$. Let $U \subseteq \Sigma$ be open and $\tau \colon U \to \mathbb{R}$ of class $C^1$ with $P(\mathbf{x}) = \varphi_{\tau(\mathbf{x})}(\mathbf{x}) \in \Sigma$. Then $P$, written in the coordinates $(q_2, p_2)$, has Jacobian determinant $1$.
:::

::: proof
The implicit function theorem solves $H(0, q_2, p_1, p_2) = E$ for $p_1$ near each point of $\Sigma$, so $(q_2, p_2)$ are coordinates. A vector $\mathbf{u}$ is tangent to $\Sigma$ when $u_{q_1} = 0$ and $\nabla H \cdot \mathbf{u} = 0$. For two such vectors the terms of $k = 1$ in @eq:apm-omega vanish, so $\omega(\mathbf{u}, \mathbf{w}) = u_{q_2} w_{p_2} - u_{p_2} w_{q_2}$. This is the determinant of the coordinate vectors $\bar{\mathbf{u}} = (u_{q_2}, u_{p_2})$ and $\bar{\mathbf{w}}$.

Let $\mathbf{F} = J \nabla H$ be the field. The chain rule gives $DP(\mathbf{x})\mathbf{u} = X\mathbf{u} + (D\tau(\mathbf{x})\mathbf{u}) \, \mathbf{F}$, with $X = D\varphi_{\tau(\mathbf{x})}(\mathbf{x})$ and $\mathbf{F}$ taken at $P(\mathbf{x})$. For every vector $\mathbf{v}$, $\omega(\mathbf{F}, \mathbf{v}) = \nabla H^{\mathsf T} J^{\mathsf T} J \mathbf{v} = \nabla H \cdot \mathbf{v}$. The flow keeps $H$, so $\nabla H \cdot X\mathbf{u} = \nabla H \cdot \mathbf{u} = 0$ for $\mathbf{u}$ tangent to $\Sigma$. Expanding,
$$ \omega(DP\mathbf{u}, DP\mathbf{w}) = \omega(X\mathbf{u}, X\mathbf{w}) + (D\tau \, \mathbf{w}) \, \omega(X\mathbf{u}, \mathbf{F}) + (D\tau \, \mathbf{u}) \, \omega(\mathbf{F}, X\mathbf{w}) = \omega(\mathbf{u}, \mathbf{w}) , $$
by @lem:apm-flow-omega and $\omega(\mathbf{F}, \mathbf{F}) = 0$. If $N$ is the matrix of $DP$ in the coordinates, the left side is $\det(N\bar{\mathbf{u}}, N\bar{\mathbf{w}}) = \det N \det(\bar{\mathbf{u}}, \bar{\mathbf{w}})$. So $\det N = 1$.
:::

::: example ex:apm-oscillators (Two oscillators)
Let $H = \frac12 (p_1^2 + \nu_1^2 q_1^2) + \frac12 (p_2^2 + \nu_2^2 q_2^2)$ with $\nu_1, \nu_2 > 0$. Each pair $(q_k, p_k)$ turns on an ellipse with the angular speed $\nu_k$, and an orbit returns to $q_1 = 0$ with $p_1 > 0$ after the time $2\pi/\nu_1$. Let $\beta = 2\pi\nu_2/\nu_1$. Then
$$ P(q_2, p_2) = \Big( q_2 \cos\beta + \frac{p_2}{\nu_2} \sin\beta , \ -\nu_2 q_2 \sin\beta + p_2 \cos\beta \Big) , $$
with determinant $\cos^2\beta + \sin^2\beta = 1$. The section is the disc $\frac12 (p_2^2 + \nu_2^2 q_2^2) < E$, and $P$ turns each ellipse $p_2^2 + \nu_2^2 q_2^2 = c$ by the angle $\beta$. If $\nu_2/\nu_1$ is rational, every orbit of $P$ is periodic. Otherwise every orbit is dense in its ellipse, as for the rotations of @thm:orb-irrational-rotation.
:::

The oscillators are an integrable system: a second first integral, $\frac12 (p_2^2 + \nu_2^2 q_2^2)$, cuts the section into invariant curves. A small coupling of the two oscillators breaks the integral. @sec:apm-chaos shows the section of such a coupled system, where invariant curves survive in some places and give way to a chaotic sea in others.

::: check chk:apm-liouville
1. Write $T_K$ as the composition of two shears, in the right order, and find the inverse of each shear.
2. Does $(x, y) \mapsto (2x, y/2)$ keep area? Does it keep the circles about $0$?
3. What is the Poincaré map of @ex:apm-oscillators when $\nu_2 = 2\nu_1$?
:::
