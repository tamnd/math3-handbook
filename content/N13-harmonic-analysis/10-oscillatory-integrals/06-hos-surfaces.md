---
title: Surfaces with curvature
---

## The measure on a surface

Let $n \ge 2$. A smooth *hypersurface* in $\mathbb{R}^n$ is a set $S$ such that each point of $S$ has an open neighborhood $W$ for which $S \cap W$ is, after a rotation of $\mathbb{R}^n$, a graph
$$ \{ (y, h(y)) : y \in V \} , \qquad V \subseteq \mathbb{R}^{n-1} \text{ an open ball}, \quad h \colon V \to \mathbb{R} \text{ smooth} . $$ {#eq:hos-graph}

::: definition def:hos-surface-measure (Surface measure) {lean="none: Mathlib has the sphere measure, but no surface measure on a graph"}
The *surface measure* $\sigma$ on the graph @eq:hos-graph is
$$ \sigma(E) = \int_{\{y \in V : (y, h(y)) \in E\}} \big( 1 + |\nabla h(y)|^2 \big)^{1/2} \, dy \qquad (E \text{ a Borel set}) . $$ {#eq:hos-surface-measure}
The surface measure on a hypersurface $S$ is the Borel measure on $S$ that is given by this formula on each piece of $S$ that is a graph after a rotation.
:::

The definition needs an argument, because a piece of $S$ can be a graph over two hyperplanes. Let $X(y) = (y, h(y))$ and let $\tilde X(z) = O^{\mathsf T} (z, \tilde h(z))$ with an orthogonal matrix $O$ describe the same piece. Then $X = \tilde X \circ \tau$, where $\tau(y)$ consists of the first $n - 1$ coordinates of $O X(y)$. The map $\tau$ is smooth, and so is its inverse for the same reason. The chain rule gives $DX = (D\tilde X \circ \tau) \, D\tau$. As $DX^{\mathsf T} DX = 1 + \nabla h \, \nabla h^{\mathsf T}$ has the determinant $1 + |\nabla h|^2$, we get
$$ \big( 1 + |\nabla h(y)|^2 \big)^{1/2} = \big( 1 + |\nabla\tilde h(\tau(y))|^2 \big)^{1/2} \, |{\det D\tau(y)}| . $$
So @thm:cvar-change-of-variables shows that both graphs give the same measure. For the unit sphere $\sigma$ is the measure of @def:cvar-surface-measure. To see this, let $E$ be a piece of the sphere over $A \subseteq V$. The cone over $E$ is the image of $A \times (0, 1]$ under $(y, t) \mapsto t X(y)$. The Jacobian of this map is $t^{n-1} |{\det(DX, X)}|$, and this is $t^{n-1} (1 + |\nabla h|^2)^{1/2}$, because $X$ is a unit vector that is orthogonal to the columns of $DX$. So $n$ times the volume of the cone is $\sigma(E)$.

For a smooth function $\psi$ on $S$ with compact support we study the Fourier transform of the measure $\mu = \psi\sigma$:
$$ \hat\mu(\xi) = \int_S e^{-2\pi i x \cdot \xi} \, \psi(x) \, d\sigma(x) . $$ {#eq:hos-mu-hat}
Here $\psi$ is smooth if $\psi(y, h(y))$ is smooth on each graph. On a flat piece there is no decay. If $S$ is the hyperplane $x_n = 0$, then $\hat\mu(0, \dots, 0, \xi_n) = \int \psi \, d\sigma$ for each $\xi_n$.

## Curvature

::: definition def:hos-curvature (Surfaces with curvature) {lean="none: Mathlib has no curvature of surfaces"}
A hypersurface $S$ has *nonzero Gauss curvature* at the point $(y, h(y))$ of the graph @eq:hos-graph if $\det D^2 h(y) \ne 0$.
:::

This condition does not depend on the graph. Let $\nu$ be a unit normal of $S$ at $x_0 = X(y_0)$, so $\nu = \pm (1 + |\nabla h(y_0)|^2)^{-1/2} \, (-\nabla h(y_0), 1)$. The function $f(y) = \nu \cdot X(y)$ has a critical point at $y_0$, and
$$ D^2 f(y_0) = \pm \big( 1 + |\nabla h(y_0)|^2 \big)^{-1/2} \, D^2 h(y_0) . $$ {#eq:hos-normal-hessian}
For a second graph with $X = \tilde X \circ \tau$ let $\tilde f = \nu \cdot \tilde X$. Then $f = \tilde f \circ \tau$. At a critical point the Hessian changes by $D^2 f = D\tau^{\mathsf T} \, D^2 \tilde f \, D\tau$, because the terms with first derivatives of $\tilde f$ are $0$. So $D^2 f$ is invertible exactly when $D^2 \tilde f$ is.

The unit sphere is near its lowest point the graph of $h(y) = -\sqrt{1 - |y|^2}$ with $D^2 h(0) = 1$. By symmetry the sphere has nonzero curvature everywhere. The paraboloid $x_n = |y|^2$ has $D^2 h = 2$. For a cylinder $h$ does not depend on one variable, so $\det D^2 h = 0$.

## The decay

::: theorem thm:hos-surface-decay (Decay for surfaces with curvature) {lean="none: new; Mathlib has no surface measures on graphs"}
Let $S$ be a smooth hypersurface in $\mathbb{R}^n$ with $n \ge 2$, let $\psi$ be a smooth function on $S$ with compact support, and let $\mu = \psi\sigma$.

1. Suppose that $S$ has nonzero Gauss curvature at each point of $\operatorname{supp} \psi$. Then for each multi-index $\beta$ there is a constant $C$ with
$$ |\partial^\beta \hat\mu(\xi)| \le C \, (1 + |\xi|)^{-(n-1)/2} \qquad (\xi \in \mathbb{R}^n) . $$ {#eq:hos-surface-decay}
2. Let $K$ be a compact set of unit vectors, none of which is normal to $S$ at a point of $\operatorname{supp} \psi$. Then for each $N$ there is a constant $C_N$ with $|\hat\mu(\xi)| \le C_N (1 + |\xi|)^{-N}$ for all $\xi \ne 0$ with $\frac{\xi}{|\xi|} \in K$. For this the curvature may be $0$.
:::

On a graph $\hat\mu(\xi)$ is an oscillatory integral in $n - 1$ variables with the parameter $2\pi |\xi|$. The direction of $\xi$ is a parameter of the phase. The critical points are the points where $\xi$ is normal to $S$, and the curvature makes them nondegenerate. So for one direction the bound follows from @thm:hos-stationary-phase. For all directions at once we use the uniform versions of our theorems and compactness.

::: proof
*Preparations.* The function $\partial^\beta \hat\mu$ is the transform of $(-2\pi i x)^\beta \psi\sigma$, and this density is smooth with the same support. So we may take $\beta = 0$. As $|\hat\mu| \le \int |\psi| \, d\sigma$, we may assume that $|\xi| \ge 1$. We cover $\operatorname{supp} \psi$ by finitely many open sets on which $S$ is a graph after a rotation, and we cut $\psi$ by @eq:hos-partition. A rotation of $S$ rotates $\hat\mu$. So we may assume that $S$ is the graph @eq:hos-graph.

Let $\xi = |\xi| \, \omega$ with $\omega = (\omega', \omega_n)$, and let $\lambda = 2\pi |\xi|$. Then
$$ \hat\mu(\xi) = \int_V e^{i\lambda\varphi(y, \omega)} \, a(y) \, dy , \quad \varphi(y, \omega) = -\omega' \cdot y - \omega_n h(y) , \quad a(y) = \psi(y, h(y)) \, (1 + |\nabla h(y)|^2)^{1/2} . $$ {#eq:hos-graph-phase}
Here $a \in C_c^\infty(V)$, and $\nabla_y \varphi = -\omega' - \omega_n \nabla h(y)$. As the normals at $(y, h(y))$ are the multiples of $(-\nabla h(y), 1)$, this gradient is $0$ exactly when $\omega$ is normal to $S$ at this point.

*Part 2.* On the compact set $\operatorname{supp} a \times K$ the continuous function $|\nabla_y \varphi|$ has no zero, so it is at least some $c > 0$. The derivatives of $\varphi(\cdot, \omega)$ have common bounds on $\operatorname{supp} a$. So @thm:hos-nonstationary gives one constant for all $\omega \in K$.

*Part 1 near one point and one direction.* Let $y_0 \in \operatorname{supp} a$ and $|\omega_0| = 1$. We claim that there are open balls $V_0 \ni y_0$ and $\Omega_0 \ni \omega_0$ such that for each $b \in C_c^\infty(V_0)$ there is a constant $C$ with
$$ \Big| \int e^{i\lambda\varphi(y, \omega)} \, b(y) \, dy \Big| \le C \lambda^{-(n-1)/2} \qquad \text{for all } \omega \in \Omega_0 \text{ and } \lambda \ge 1 . $$ {#eq:hos-one-direction}
If $\nabla_y \varphi(y_0, \omega_0) \ne 0$, then $|\nabla_y \varphi| \ge c > 0$ for all $(y, \omega)$ near $(y_0, \omega_0)$, and @thm:hos-nonstationary gives a better bound. Now let $\nabla_y \varphi(y_0, \omega_0) = 0$, so $\omega_0' = -\omega_{0,n} \nabla h(y_0)$. Then $\omega_{0,n} \ne 0$, because otherwise $\omega_0 = 0$. The Hessian $D_y^2 \varphi = -\omega_{0,n} \, D^2 h(y_0)$ is invertible because of the curvature. So part 2 of @thm:hos-stationary-phase with the parameter $\omega$ gives the claim.

*Part 1 for all points and directions.* Fix $\omega_0$. The balls $V_0$ of the points $y_0 \in \operatorname{supp} a$ cover this compact set, so finitely many of them do. We cut $a$ by @eq:hos-partition into pieces $b$ that belong to these balls. The intersection $\Omega$ of the finitely many balls $\Omega_0$ is a neighborhood of $\omega_0$. The sum of the bounds @eq:hos-one-direction gives $|\hat\mu(\xi)| \le C\lambda^{-(n-1)/2}$ for all directions in $\Omega$. The unit sphere is compact, so finitely many sets $\Omega$ cover it. The largest of their constants holds for all directions.
:::

## The sphere

For the unit sphere with $\psi = 1$ there is a formula for the main term. By symmetry let $\xi = |\xi| \, e_n$. The normals in this direction are at the points $\pm e_n$. Near $e_n$ the phase is $-\sqrt{1 - |y|^2}$ with the value $-1$, the Hessian $1$ and the signature $n - 1$. By part 1 of @thm:hos-stationary-phase the main term is $e^{-i\lambda} \, e^{i\pi(n-1)/4} \, (\frac{2\pi}{\lambda})^{(n-1)/2}$ with $\lambda = 2\pi|\xi|$. The point $-e_n$ gives the complex conjugate, and the rest of the sphere gives $O(\lambda^{-N})$ by part 2 of the last theorem. So
$$ \hat\sigma(\xi) = 2 \, |\xi|^{-(n-1)/2} \cos\big( 2\pi|\xi| - \tfrac{\pi(n-1)}{4} \big) + O\big( |\xi|^{-(n+1)/2} \big) \qquad (|\xi| \ge 1) . $$ {#eq:hos-sphere}

::: figure fig:hos-sphere {fig=n13-hos-sphere width=0.95}
Left: the unit circle and a vector $\xi$. Near the two points where $\xi$ is normal to the circle the waves $e^{-2\pi i x \cdot \xi}$ are almost constant along the circle. These two caps (thick) give the main term. Right: $\hat\sigma(\xi) = 2\pi J_0(2\pi|\xi|)$ against $|\xi|$, between the curves $\pm 2 |\xi|^{-1/2}$ (dashed).
:::

::: example ex:hos-sphere-three (The sphere in $\mathbb{R}^3$)
The part of the unit sphere in $\mathbb{R}^3$ between two planes $x_3 = s$ and $x_3 = t$ with $-1 \le s < t \le 1$ has the area $2\pi (t - s)$. So
$$ \hat\sigma(\xi) = 2\pi \int_{-1}^1 e^{-2\pi i t |\xi|} \, dt = \frac{2 \sin(2\pi|\xi|)}{|\xi|} . $$ {#eq:hos-sphere-three}
For $n = 3$ the main term in @eq:hos-sphere is $\frac{2}{|\xi|} \cos(2\pi|\xi| - \frac\pi2)$. It is equal to the exact value, with error $0$.
:::

The exponent $\frac{n-1}{2}$ is the best one for the sphere, because $|\cos|$ in @eq:hos-sphere has the value $1$ for a sequence $|\xi| \to \infty$. If the curvature vanishes at a point, the decay can be slower. For a curve in the plane like $x_2 = x_1^3$ near $0$ it is $|\xi|^{-1/3}$ (@exr:hos-cubic).

::: check chk:hos-surfaces
1. For which directions does the paraboloid $x_n = |y|^2$ have a normal? What does part 2 of @thm:hos-surface-decay say about the other directions?
2. Find the decay of $\hat\sigma$ for the sphere of radius $r$, with the dependence on $r$.
3. Where does the proof use that $\operatorname{supp} \psi$ is compact?
:::
