---
title: Surfaces and corners
---

The plane is good for pictures and for programs, but most problems of physics are in space. The four equations stay the same there, with another fundamental solution. We state what changes and prove it. In the second half the curve gets corners. There the equation is still good, but $K$ is no longer compact.

## A surface in space

Let $\Omega \subset \mathbb{R}^3$ be a bounded, open and connected set, let $\Gamma$ be its boundary, and let $\Omega'$ be the complement of $\Omega \cup \Gamma$. We assume that $\Omega'$ is connected and that $\Gamma$ is a [closed surface of class $C^2$]{.idx}. This means that each point of $\Gamma$ has a neighborhood $U$ and a real function $h$ of class $C^2$ on $U$ with $\nabla h \ne 0$, such that in $U$
$$ \Omega = \{ h < 0 \} , \qquad \Gamma = \{ h = 0 \} , \qquad \Omega' = \{ h > 0 \} . $$
The vector $n = \nabla h / |\nabla h|$ is the unit normal of $\Gamma$ that points out of $\Omega$. By @thm:implicit-function $\Gamma$ is near each of its points a graph of a function of class $C^2$ over a piece of the tangent plane. We write $d\sigma$ for the area element. The fundamental solution and the kernel of the double layer are now
$$ \Phi(x) = \frac{1}{4\pi |x|} , \qquad \nabla \Phi(x) = - \frac{x}{4\pi |x|^3} , \qquad k(x, y) = \frac{\partial \Phi(x - y)}{\partial n(y)} = \frac{(x - y) \cdot n(y)}{4\pi |x - y|^3} . $$ {#eq:layr-surface-kernel}
A direct computation shows that $\Phi$ is harmonic for $x \ne 0$. We define $D\varphi$, $S_0\psi$, $K$ and $K'$ by the formulas of @sec:layr-double and @sec:layr-single with this $\Phi$ and with $d\sigma$ in place of $ds$. The normal derivatives from one side are defined as in @def:layr-normal-derivative.

In the plane we used parallel curves and Green's theorem for each of them. In space it is shorter to use a smooth factor that is 0 near $\Gamma$. Then we need only the change of variables $x = y + s \, n(y)$.

::: lemma lem:layr-surface-tube (The neighborhood of a surface) {lean="none: the library has no closed surfaces in space with their area and normal"}
There are numbers $C \ge 1$ and $\varepsilon_0 > 0$ with the following properties.

1. For $x, y \in \Gamma$ we have $|(x - y) \cdot n(y)| \le C |x - y|^2$ and $|n(x) - n(y)| \le C |x - y|$. The points of $\Gamma$ in a ball of radius $\rho$ have an area of at most $C\rho^2$.
2. Let $0 < |s| < \varepsilon_0$, $y \in \Gamma$ and $x = y + s \, n(y)$. Then $y$ is the only point of $\Gamma$ with the least distance from $x$, and this distance is $|s|$. We have $x \in \Omega$ for $s < 0$ and $x \in \Omega'$ for $s > 0$. Each point with a distance from $\Gamma$ of less than $\varepsilon_0$ has this form, with exactly one pair $(y, s)$.
3. Let $G$ be a field of class $C^1$ on $\Omega$ whose divergence is nonnegative or integrable, and let $n(y) \cdot G(y + s \, n(y)) \to g(y)$ uniformly on $\Gamma$ as $s \to 0$, $s < 0$. Then $\int_\Omega \operatorname{div} G \, dx = \int_\Gamma g \, d\sigma$.
4. Let $G$ be a field of class $C^1$ on $\Omega'$ whose divergence is nonnegative or integrable, with $|G(x)| \le A |x|^{-3}$ for large $|x|$, and let $n(y) \cdot G(y + s \, n(y)) \to g(y)$ uniformly on $\Gamma$ as $s \to 0$, $s > 0$. Then $\int_{\Omega'} \operatorname{div} G \, dx = - \int_\Gamma g \, d\sigma$.
:::

::: proof
*Part 1.* Near each of its points $\Gamma$ is, after a rotation, the graph of a function $q$ of class $C^2$ with bounded derivatives over a disc. Finitely many of these pieces cover $\Gamma$, and there is $\eta > 0$ such that two points of $\Gamma$ at a distance less than $\eta$ are in a common piece. In one piece $x = (x', q(x'))$ and $y = (y', q(y'))$, and $n(y)$ is $\pm(-\nabla q(y'), 1)$ divided by its length. So $|(x - y) \cdot n(y)| \le |q(x') - q(y') - \nabla q(y') \cdot (x' - y')|$, and Taylor's formula bounds this by a multiple of $|x' - y'|^2 \le |x - y|^2$. The function $n$ has bounded derivatives in $y'$. This gives the second bound. If $|x - y| \ge \eta$, then both bounds hold with $C = \frac2\eta$. The points $y$ of one piece in a ball of radius $\rho$ have $y'$ in a disc of radius $\rho$, and the area element is a bounded multiple of $dy'$.

*Part 2.* Let $2|s|C < 1$. For $y' \in \Gamma$ part 1 gives
$$ |x - y'|^2 = |y - y'|^2 + 2s \, n(y) \cdot (y - y') + s^2 \ge s^2 + (1 - 2|s|C) \, |y - y'|^2 . $$
So $y$ is the only nearest point. It is determined by $x$, and then $s$ is determined by $x - y = s \, n(y)$. The derivative of $h(y + s \, n(y))$ in $s$ at $s = 0$ is $|\nabla h(y)| > 0$. So $y + s \, n(y)$ is in $\Omega$ for small $s < 0$. The segment of these points for $-\varepsilon_0 < s < 0$ is connected and does not meet $\Gamma$, so all of it is in $\Omega$. For $s > 0$ it is in $\Omega'$ in the same way. Conversely let $y$ be a nearest point for $x$, at a distance less than $\varepsilon_0$. The derivatives of $|x - \cdot|^2$ along $\Gamma$ are 0 at $y$, so $x - y$ is a multiple of $n(y)$.

*The change of variables.* Let $y = p(w)$ be one of the pieces of $\Gamma$ with the parameter $w \in \mathbb{R}^2$. The derivatives of $p(w) + s \, n(p(w))$ in $w_1$, $w_2$ and $s$ have a determinant that is a polynomial in $s$ with continuous coefficients. At $s = 0$ it is $\pm|\partial_1 p \times \partial_2 p|$, because $n$ is a unit vector orthogonal to $\partial_1 p$ and $\partial_2 p$. So after we make $\varepsilon_0$ smaller, the inverse function has continuous derivatives, by @thm:inverse-function. By @thm:cvar-change-of-variables on finitely many disjoint pieces of $\Gamma$
$$ dx = J(y, s) \, ds \, d\sigma(y) \qquad \text{with } J(y, s) \to 1 \text{ uniformly in } y \text{ as } s \to 0 . $$
The function $s(x)$ is of class $C^1$, and $|s(x)|$ is the distance from $\Gamma$. A distance changes by at most $|x - x'|$, so $|\nabla s| \le 1$. The derivative of $s$ in the direction of $n(y)$ is 1. So $\nabla s(x) = n(y)$ at $x = y + s \, n(y)$.

*Part 3.* Let $\chi \colon \mathbb{R} \to [0, 1]$ be nondecreasing and of class $C^1$, with $\chi = 0$ on $(-\infty, \frac12]$ and $\chi = 1$ on $[1, \infty)$. For $0 < \varepsilon < \varepsilon_0$ let $\lambda(x) = \chi(-s(x)/\varepsilon)$ for the points of $\Omega$ at a distance less than $\varepsilon_0$ from $\Gamma$, and $\lambda = 1$ for the other points of $\Omega$. The field $\lambda G$, continued by 0, is of class $C^1$ in $\mathbb{R}^3$ and is 0 outside a ball. The integral of $\partial_i (\lambda G_i)$ over $x_i$ is 0, so $\int \operatorname{div}(\lambda G) \, dx = 0$. Since $\operatorname{div}(\lambda G) = \lambda \operatorname{div} G + \nabla\lambda \cdot G$, we get
$$ \int_\Omega \lambda \operatorname{div} G \, dx = \int_\Gamma \int_{-\varepsilon}^{-\varepsilon/2} \frac1\varepsilon \, \chi' \Big( \! - \frac s\varepsilon \Big) \, n(y) \cdot G(y + s \, n(y)) \, J(y, s) \, ds \, d\sigma(y) . $$
As $\varepsilon \to 0$, the right side tends to $\int_\Gamma g \, d\sigma$, since the integral of $\frac1\varepsilon \chi'(-\frac s\varepsilon)$ over $s$ is 1. On the left side $\lambda$ increases to 1. So the left side tends to $\int_\Omega \operatorname{div} G \, dx$ by @thm:mct-monotone or by @thm:mct-dominated.

*Part 4.* Now $\lambda(x) = \chi(s(x)/\varepsilon) \, \chi(2 - \varepsilon|x|)$, where the first factor is 1 at a distance of at least $\varepsilon_0$ from $\Gamma$. The second factor is 1 for $|x| \le \frac1\varepsilon$ and 0 for $|x| \ge \frac{3}{2\varepsilon}$. Its gradient is at most $\varepsilon \max \chi'$. The term with this gradient is at most a constant times $\varepsilon \cdot \varepsilon^3 \cdot \varepsilon^{-3} = \varepsilon$. The rest is as in part 3, where $\nabla\lambda$ now has the direction of $+n$.
:::

Part 1 says that $\Gamma$ is one of the spaces of @sec:fdet-alternative with $d = 2$. So @eq:fdet-ball-integral holds, and with a constant $C_1$ we have
$$ \int_{|y - x_0| < \rho} \frac{d\sigma(y)}{|y - x_0|} \le C_1 \rho \qquad \text{for } x_0 \in \Gamma , \; \rho > 0 . $$ {#eq:layr-surface-ball}

::: theorem thm:layr-surface (The four problems in space) {lean="none: the library has no layer potentials and no integral equations on a surface"}
Let $\Gamma$ be a closed surface of class $C^2$ as above, and let $\varphi, \psi, f, g \in C(\Gamma)$.

1. The operators $K$, $K'$ and $S_0$ are compact on $C(\Gamma)$. The integral of $k(x, y)$ over $y \in \Gamma$ is $-1$ for $x \in \Omega$, $-\frac12$ for $x \in \Gamma$ and 0 for $x \in \Omega'$.
2. $S_0\psi$ is continuous in $\mathbb{R}^3$, and the jump relations @eq:layr-double-jump and @eq:layr-single-jump hold.
3. For large $|x|$ the functions $|S_0\psi(x)|$ and $|D\varphi(x)|$ are at most $\frac{A}{|x|}$, and their gradients are at most $\frac{A}{|x|^2}$. If $S_0\psi = 0$ on $\Gamma$, then $\psi = 0$.
4. *Inside.* $(K - \frac12)\varphi = f$ has exactly one solution, and $D\varphi$ solves the Dirichlet problem. $(K' + \frac12)\psi = g$ has a solution if and only if $\int_\Gamma g \, d\sigma = 0$, and $S_0\psi$ solves the Neumann problem. The null space of $K + \frac12$ consists of the constants, and the null space of $K' + \frac12$ of the multiples of one function $\psi_0$ with $\int_\Gamma \psi_0 \, d\sigma = 1$.
5. *Outside.* $(K' - \frac12)\psi = g$ has exactly one solution. $S_0\psi$ is the only harmonic function in $\Omega'$ with the outer normal derivative $g$ that tends to 0 at infinity. Let $z \in \Omega$. The equation
$$ \big( K + \tfrac12 \big) \varphi + \Phi(\cdot - z) \int_\Gamma \varphi \, d\sigma = f $$ {#eq:layr-surface-exterior}
has exactly one solution. The function $u = D\varphi + \Phi(\cdot - z) \int_\Gamma \varphi \, d\sigma$ is the only harmonic function in $\Omega'$ with the boundary values $f$ that tends to 0 at infinity.
:::

::: proof
The plan: we go through Sections 5.2 to 5.6 and prove each step that uses the dimension 2.

*Part 1.* By part 1 of @lem:layr-surface-tube the kernels of $K$ and $K'$ are at most $\frac{C}{4\pi|x - y|}$, and $\Phi(x - y) = \frac{1}{4\pi |x - y|}$. All three are continuous for $x \ne y$. So they have a weak singularity with the exponent $1 < 2$, and @thm:fdet-weak-compact applies.

For the integral let $x \in \mathbb{R}^3$, and let $\chi$ be as in the proof of the lemma. The field $G_r(y) = \chi(|y - x|/r) \, \nabla_y \Phi(x - y)$ is of class $C^1$ in $\mathbb{R}^3$, and with $\rho = |y - x|$ its divergence is $- \frac{1}{4\pi \rho^2 r} \, \chi'(\rho/r)$. Let $a(\rho)$ be the area of the set of the unit vectors $\omega$ with $x + \rho\omega \in \Omega$. By part 3 of the lemma and polar coordinates (@thm:cvar-polar)
$$ \int_\Gamma \chi \Big( \frac{|y - x|}{r} \Big) \, k(x, y) \, d\sigma(y) = - \int_{1/2}^1 \frac{a(r\tau)}{4\pi} \, \chi'(\tau) \, d\tau . $$
As $\rho \to 0$, $a(\rho)$ tends to $4\pi$ for $x \in \Omega$ and to 0 for $x \in \Omega'$. For $x \in \Gamma$ it tends to $2\pi$. Indeed the open balls of radius $\varepsilon < \varepsilon_0$ around $x \mp \varepsilon \, n(x)$ are in $\Omega$ and in $\Omega'$, and the directions $\omega$ with $|\omega \cdot n(x)| \le \frac{\rho}{2\varepsilon}$ have an area that tends to 0. Let $r \to 0$. The left side tends to the integral of $k(x, y)$ by dominated convergence, since $k(x, \cdot)$ is integrable.

*Part 2, the double layer.* Let $x \notin \Gamma$, let $x_0$ be a nearest point of $\Gamma$, $\delta = |x - x_0|$ and $r = |x_0 - y|$. Then $|x - y| \ge \delta$, and $|x - y| \ge \frac r2$ by @eq:layr-near, whose proof is also true here. So $3|x - y| \ge \delta + r$, and
$$ |k(x, y)| \le \frac{27}{4\pi} \cdot \frac{\delta + C r^2}{(\delta + r)^3} \le \frac{3\delta}{(\delta + r)^3} + \frac{3C}{r} . $$
We integrate over $\Gamma$. The second term is bounded by @eq:layr-surface-ball. For the first term we cut $\Gamma$ into the part $r < \delta$, whose area is at most $C\delta^2$, and the shells $2^j\delta \le r < 2^{j+1}\delta$, whose areas are at most $C 4^{j+1} \delta^2$. They give at most
$$ 3\delta \Big( \frac{C\delta^2}{\delta^3} + \sum_{j \ge 0} \frac{C 4^{j+1} \delta^2}{8^j \delta^3} \Big) = 3C(1 + 8) = 27C . $$
So the integral of $|k(x, y)|$ over $y$ is at most a number $M$ for all $x$. This was step 1 in the proof of @thm:layr-double-jump. Steps 2 and 3 use only this number, the continuity of the kernel off the diagonal, and Gauss's lemma. They hold without a change.

*Part 2, the single layer.* Let $\Phi_\delta(x) = \frac{1}{4\pi \max(|x|, \delta)}$. The difference $\Phi - \Phi_\delta$ at $x - y$ is not 0 only if $|x - y| < \delta$. Then $r < 2\delta$, and the difference is at most $\frac{1}{4\pi|x - y|} \le \frac{1}{2\pi r}$. By @eq:layr-surface-ball its integral is at most $C_1 \delta$. So $S_0\psi$ is a uniform limit of continuous functions. For the normal derivative we use @eq:layr-single-compare. The kernel on the right side is now at most
$$ \frac{|n(x_0) - n(y)|}{4\pi |x - y|^2} \le \frac{C r}{\pi r^2} = \frac{C}{\pi r} . $$
It is not bounded, but by @eq:layr-surface-ball the points with $r < \eta$ give at most a constant times $\eta$. The rest of the proof is the same.

*Part 3.* The bounds follow from $\Phi(x - y) \le \frac{1}{2\pi|x|}$ and $|\nabla\Phi(x - y)| \le \frac{1}{\pi |x|^2}$ for $|x| \ge 2 \max_\Gamma |y|$. The kernel of $D$ and its gradient are smaller by a factor of the order $\frac{1}{|x|}$.

We need a [maximum principle]{.idx} in space. Let $W$ be bounded and open, and let $v$ be real, continuous on the closure of $W$ and harmonic in $W$. For $\varepsilon > 0$ the function $v + \varepsilon|x|^2$ has the Laplacian $6\varepsilon > 0$. At a maximum in $W$ all second derivatives in the directions of the axes would be at most 0. So its maximum is on the boundary, and $\varepsilon \to 0$ gives the same for $v$. In particular $v = 0$ if $v = 0$ on the boundary. The same is true for a function in $\Omega'$ that is 0 on $\Gamma$ and tends to 0 at infinity: use the part of $\Omega'$ in a large ball.

If $S_0\psi = 0$ on $\Gamma$, then $S_0\psi = 0$ in $\Omega$ and in $\Omega'$ by this principle. So both normal derivatives are 0, and their difference $\psi$ is 0.

*Green's identities.* Let $v$ be harmonic in $\Omega$ with $\partial_n^{\mathrm{in}} v = g$. Parts 3 and 4 of @lem:layr-surface-tube for the field $\bar v \nabla v$ give the first formula in @eq:layr-energy-inside, and for $v$ in $\Omega'$ with the bounds of part 3 the first formula in @eq:layr-energy-outside. The field $\nabla v$ in $\Omega$ gives $\int_\Gamma g \, d\sigma = 0$. For $\nabla v$ in $\Omega'$ this is not true, since the bound $|x|^{-2}$ is too weak.

*Part 4.* Let $K'\psi = \frac12\psi$ and $v = S_0\psi$. By part 3 $v$ satisfies the bounds at infinity for each $\psi$. So the step with the total charge is not needed. As in the proof of @thm:layr-dirichlet, $\partial_n^{\mathrm{ex}} v = 0$, so $v$ is constant in the connected set $\Omega'$ and tends to 0. Hence $v = 0$ on $\Gamma$ and in $\Omega$, and $\psi = 0$. The alternative gives the solution of $(K - \frac12)\varphi = f$. The proof of @thm:layr-neumann holds as it is, with @eq:layr-pairing and $K1 = -\frac12$. It uses that $\Omega$ is connected.

*Part 5.* The first equation has exactly one solution, since $K' - \frac12$ has only the null function 0. Now let $\varphi$ solve @eq:layr-surface-exterior with $f = 0$. We multiply the equation by $\psi_0$ and integrate. The first term gives 0, and the second one gives $S_0\psi_0(z) \int_\Gamma \varphi \, d\sigma$. The function $S_0\psi_0$ is constant in $\Omega$ and on $\Gamma$, since its inner normal derivative is 0. The constant is not 0 by part 3. So $\int_\Gamma \varphi \, d\sigma = 0$ and $(K + \frac12)\varphi = 0$. Then $\varphi$ is constant, and it is 0. The kernel of @eq:layr-surface-exterior has a weak singularity, so the alternative gives exactly one solution for each $f$. The function $u$ is the only one by the maximum principle.

It remains to show that the outer Neumann problem has only one solution that tends to 0. Let $w$ be the difference of two solutions. It is the solution of the Dirichlet problem outside for its own boundary values. So $w$ has the form of $u$, and it satisfies the bounds of part 3. By Green's identity $\int_{\Omega'} |\nabla w|^2 \, dx = 0$, so $w$ is constant in $\Omega'$, and it is 0.
:::

The table compares the two cases. The kernel of $K$ differs because of the dimension. All other differences come from the size of $\Phi$ at infinity.

| | curve in the plane | surface in space |
| --- | --- | --- |
| $\Phi(x)$ | $\frac{1}{2\pi} \log\frac{1}{\lvert x \rvert}$ | $\frac{1}{4\pi \lvert x \rvert}$ |
| kernel of $K$ | continuous | at most $\frac{C}{\lvert x - y \rvert}$ |
| $S_0\psi$ at infinity | bounded only if $\int \psi = 0$ | tends to 0 |
| condition for uniqueness outside | $u$ is bounded | $u$ tends to 0 |
| $S_0\psi = 0$ on $\Gamma$ | only $\psi = 0$ if $c(\Gamma) \ne 1$ | only $\psi = 0$ |
| Neumann outside, $u \to 0$ | only if $\int g = 0$ | for each $g$ |

::: example ex:layr-ball (A conducting ball in an electric field)
Let $\Gamma$ be the sphere of radius $r$ around 0. For $x, y \in \Gamma$ we have $(x - y) \cdot n(y) = - \frac{|x - y|^2}{2r}$, as on a circle. So $k(x, y) = - \frac{1}{8\pi r |x - y|}$, and
$$ K = K' = - \frac{1}{2r} \, S_0 . $$ {#eq:layr-ball}
The potential of the density 1 is $r$ on the sphere, by $K1 = -\frac12$. So $\psi_0 = \frac{1}{4\pi r^2}$, and a unit charge on the ball has the potential $\frac{1}{4\pi r}$.

Now put the ball without charge into the uniform field $E e_3$ with the potential $-E x_3$. The charges in the ball move until the whole potential $-E x_3 + u$ is constant on $\Gamma$. We take the constant 0. This is right for a ball without charge, since the density below has the integral 0. So $u$ solves the outer Dirichlet problem with $f = E x_3$, and $u \to 0$ at infinity. The function $\frac{x_3}{|x|^3} = - \partial_3 \frac{1}{|x|}$ is harmonic, so
$$ u(x) = E \, r^3 \, \frac{x_3}{|x|^3} . $$
Inside, $u = E x_3$ cancels the field. With $x_3 = |x| \cos\theta$ the inner normal derivative is $E \cos\theta$ and the outer one is $-2E \cos\theta$. Let $\psi$ be the difference $3E \cos\theta$. Then $w = u - S_0\psi$ is continuous and tends to 0, and its two normal derivatives are equal. By @eq:layr-energy-inside and @eq:layr-energy-outside the energy of $w$ in $\Omega$ and $\Omega'$ together is 0. So $w = 0$ and $u = S_0\psi$. Hence
$$ \psi = 3E \cos\theta , \qquad K'\psi = - \tfrac12 E \cos\theta = - \tfrac16 \psi . $$
At the poles the field outside is $3E$, three times the field without the ball, and it does not depend on the size of the ball. As in @eq:layr-two-energies the part $\lambda + \frac12 = \frac13$ of the energy of $u$ is inside.
:::

On a circle the eigenvalue of $\cos\theta$ is 0. On a sphere it is $-\frac16$. By @eq:layr-ball and part 3 of the theorem 0 is not an eigenvalue of $K$ on the sphere. A compact operator with this property has no finite rank, and $K$ is self-adjoint here, so it has infinitely many eigenvalues that are not 0. The homogeneous harmonic polynomials of degree $l$ give the eigenvalue $-\frac{1}{2(2l + 1)}$. All these numbers are negative, so the pairs $\pm\lambda$ belong to the plane.

## A corner

We go back to the plane and let $\Gamma$ be a [polygon]{.idx}: a simple closed curve of finitely many segments. At a corner $P$ let $\alpha_P$ be the angle inside $\Omega$, with $0 < \alpha_P < 2\pi$ and $\alpha_P \ne \pi$. Two points of the same side have $(x - y) \cdot n(y) = 0$. So the kernel has nothing to do with the side of $x$, and all the difficulty is near the corner.

Take a right angle with the sides on the positive axes and $\Omega$ between them. Let $x = (u, 0)$ and $y = (0, v)$. The outer normal at $y$ is $(-1, 0)$, so
$$ k(x, y) = - \frac{u}{2\pi (u^2 + v^2)} , \qquad \int_0^\infty k(x, y) \, dv = - \frac14 . $$ {#eq:layr-corner}
As $u \to 0$ the kernel gets higher and narrower, and its integral stays the same (@fig:layr-corner). It is $-\frac{1}{2\pi}$ times the angle under which the other side is seen from $x$. In a corner with the angle $\alpha$ this angle tends to $\pi - \alpha$ as $x \to P$, and it counts as negative for $\alpha > \pi$.

::: figure fig:layr-corner {fig=n24-layr-corner width=0.98}
A corner of the unit square. Left: from $x = (u, 0)$ the side on the vertical axis is seen under an angle that tends to $\frac\pi2$ as $u \to 0$. Right: the function $-k(x, y)$ of $y = (0, v)$ for $u = .4$, $.2$ and $.1$. The areas under the three curves for $0 \le v \le 1$ are .189, .219 and .234, and they tend to $\frac14$.
:::

**The jump relations.** We apply @prop:green-flux-form to the polygon itself, with the field $G_r$ from the proof of @lem:layr-gauss, which is smooth near $x$. The rest of that proof stays the same. For $x = P$ a small circle around $P$ has the angle $\alpha_P$ inside $\Omega$, so $a(\rho) = \alpha_P$ for small $\rho$. Hence the value at a corner is $-\frac{\alpha_P}{2\pi}$ in place of $-\frac12$, and $K1$ is not continuous. We repair the operator at the corners:
$$ (\widetilde K\varphi)(x) = (K\varphi)(x) \; \text{ if } x \text{ is no corner} , \qquad (\widetilde K\varphi)(P) = (K\varphi)(P) + \Big( \frac{\alpha_P}{2\pi} - \frac12 \Big) \varphi(P) . $$ {#eq:layr-corner-operator}
Then $\widetilde K1 = -\frac12$ everywhere. The integral of $|k(x, y)|$ over one side is $\frac{1}{2\pi}$ times the angle under which the side is seen from $x$, and this is at most $\frac12$. So a polygon with $m$ sides has the bound $M = \frac m2$ in @eq:layr-kernel-integral, for all $x \in \mathbb{R}^2$.

We show that $\widetilde K\varphi$ is continuous for $\varphi \in C(\Gamma)$. At a point that is no corner this is true, because the kernel is 0 on the side of the point and continuous on each other side. Let $P$ be a corner, and for $x \in \Gamma$ let
$$ W(x) = \int_\Gamma k(x, y) \, \big( \varphi(y) - \varphi(P) \big) \, ds(y) . $$
From $\widetilde K1 = -\frac12$ we get $W(x) = (\widetilde K\varphi)(x) + \frac12 \varphi(P)$, also for $x = P$, where the extra term for $\varphi - \varphi(P)$ is 0. Let $\varepsilon > 0$, and let $\eta > 0$ be such that $|\varphi(y) - \varphi(P)| \le \varepsilon$ for $|y - P| < \eta$. These $y$ give at most $M\varepsilon$ to $W(x)$ and to $W(P)$. For $|y - P| \ge \eta$ the kernel $k(x, y)$ tends to $k(P, y)$ uniformly in $y$ as $x \to P$ on $\Gamma$. So $|W(x) - W(P)| \le 3M\varepsilon$ if $x$ is close to $P$. Hence $\widetilde K\varphi$ is continuous at $P$.

Now we take steps 2 and 3 in the proof of @thm:layr-double-jump, where $x_0$ is a nearest point of $\Gamma$ and may be a corner. They use only the bound $M$, the continuity of the kernel for $x \ne y$ on each side, Gauss's lemma and the continuity of $\widetilde K\varphi$. They give
$$ (D\varphi)^{\mathrm{in}} = \widetilde K\varphi - \tfrac12\varphi , \qquad (D\varphi)^{\mathrm{ex}} = \widetilde K\varphi + \tfrac12\varphi . $$
In terms of $K$ itself the two limits at a corner are $K\varphi - (1 - \frac{\alpha_P}{2\pi})\varphi$ and $K\varphi + \frac{\alpha_P}{2\pi}\varphi$. The jump is again $\varphi$, but its two parts are no longer equal.

**The operator is not compact.** Let $\alpha_P = \frac\pi2$, and take the coordinates above. For small $\varepsilon > 0$ let $\varphi_\varepsilon$ be a continuous function with values in $[0, 1]$. It is 1 at the points $(0, v)$ with $\varepsilon^{3/2} \le v \le \varepsilon^{1/2}$. It is 0 at $P$, on the first side, at the points $(0, v)$ with $v \ge 2\varepsilon^{1/2}$ and on all other sides. Then $(\widetilde K\varphi_\varepsilon)(P) = 0$. At $x = (\varepsilon, 0)$
$$ (\widetilde K\varphi_\varepsilon)(x) \le - \frac{1}{2\pi} \Big( \arctan \varepsilon^{-1/2} - \arctan \varepsilon^{1/2} \Big) \to - \frac14 . $$
So the functions $\widetilde K\varphi_\varepsilon$ are not equicontinuous, although $\lVert \varphi_\varepsilon \rVert = 1$. By @thm:asc-arzela-ascoli $\widetilde K$ is not compact. The other angles give the same result with $\frac{|\pi - \alpha|}{2\pi}$ in place of $\frac14$.

The number $\frac14$ is smaller than $\frac12$, and this saves the equation.

::: proposition prop:layr-square (The square) {lean="none: the library has no layer potentials"}
Let $\Gamma$ be the boundary of a square. Then $\frac12 - \widetilde K$ is a Fredholm operator of index 0 on $C(\Gamma)$. It is invertible, and $u = D\varphi$ with $(\widetilde K - \frac12)\varphi = f$ solves the Dirichlet problem in the square for each $f \in C(\Gamma)$.
:::

::: proof
The plan: we split $\widetilde K$ into a part near the corners with a norm less than $\frac12$ and a compact part. This gives the index. Then we show that the null space is 0.

*The splitting.* Let the sides have the length 1, let $0 < \rho < \frac18$, and let $\omega \colon \Gamma \to [0, 1]$ be continuous. Let $\omega$ be 1 at the points at a distance of at most $\rho$ from a corner, and 0 at the points at a distance of at least $2\rho$ from all corners. We write
$$ \widetilde K = \omega \widetilde K \omega + L , \qquad L = (1 - \omega) \widetilde K + \omega \widetilde K (1 - \omega) , $$
where $\omega$ stands for the multiplication by this function.

*$L$ is compact.* Let $x$ be on one side and $y$ on another. If $1 - \omega(x) \ne 0$ or $1 - \omega(y) \ne 0$, then $|x - y| \ge \rho$. On this set the function $\frac{(x - y) \cdot n(y)}{2\pi|x - y|^2}$ is bounded and uniformly continuous in $x$, for $y$ on one fixed side. If $x$ and $y$ are on the same side, the kernel is 0. This is also the limit of the function as $x$ comes to the side of $y$ through a corner. At a corner $P$ the extra term in @eq:layr-corner-operator has the factor $1 - \omega(P) = 0$. So for $\lVert\varphi\rVert \le 1$ the functions $L\varphi$ are bounded and equicontinuous, and $L$ is compact by @thm:asc-arzela-ascoli.

*The norm of $\omega\widetilde K\omega$.* Let $x$ be a point at a distance $u$ from the corner $P$ with $0 < u < 2\rho$. The points $y$ on the other side of the angle at $P$ give at most $\frac14 \lVert\varphi\rVert$, by @eq:layr-corner. All other $y$ with $\omega(y) \ne 0$ and $k(x, y) \neq 0$ are near other corners. They have $|x - y| \ge 1 - 4\rho \ge \frac12$ and a total length of at most $12\rho$, so they give at most $\frac{12\rho}{\pi} \lVert\varphi\rVert \le 4\rho \lVert\varphi\rVert$. At $x = P$ the kernel is 0 on both sides of the angle, and the extra term is $-\frac14\varphi(P)$. So $\lVert\omega\widetilde K\omega\rVert \le \frac14 + 4\rho$. For $\rho = \frac{1}{32}$ this is $\frac38 < \frac12$.

*The index.* The operator $B = \frac12 - \omega\widetilde K\omega$ is invertible by Neumann's series. So $\frac12 - \widetilde K = B(I - B^{-1}L)$, where $B^{-1}L$ is compact (@prop:fred-ideal). By @prop:fred-solvability $I - B^{-1}L$ has a range whose codimension is the dimension of its null space. The same is true for $\frac12 - \widetilde K$.

*The null space.* Let $\widetilde K\varphi = \frac12\varphi$. The kernel is real, so we can suppose that $\varphi$ is real. Let $M = \max|\varphi|$, and suppose that $M > 0$ and that $\varphi(x) = M$ at some $x$; otherwise take $-\varphi$. The square is convex, so $-2k(x, y) \ge 0$. Suppose first that $x$ is no corner. Then
$$ -M = -2(\widetilde K\varphi)(x) = \int_\Gamma \big( {-2k(x, y)} \big) \, \varphi(y) \, ds(y) $$
is an average of $\varphi$ with a weight that is positive on the three other sides. So $\varphi = -M$ on these three closed sides. Take now a point $x'$ inside the opposite side. We have $\varphi(x') = -M$, and by the same argument for $-\varphi$ the function $\varphi$ is $M$ on the two sides next to it. This is a contradiction. If $x = P$ is a corner, then
$$ -M = -2(\widetilde K\varphi)(P) = \tfrac12 \varphi(P) + \int_\Gamma \big( {-2k(P, y)} \big) \, \varphi(y) \, ds(y) \ge \tfrac12 M - \tfrac12 M = 0 , $$
since the weight in the integral has the total $\frac12$. This is a contradiction too. So $\varphi = 0$.

Hence $\frac12 - \widetilde K$ is one to one and onto. By the jump relation $D\varphi$ is the solution of the Dirichlet problem.
:::

The proof used convexity only for the null space. The splitting works for each polygon, and it is a special case of a theorem that is much more general. We state it without proof.

**Radon's theorem.** Let $\Gamma$ be a polygon with the angles $\alpha_1, \dots, \alpha_m$, all different from 0 and $2\pi$. For the maximum norm on $C(\Gamma)$ the distance of $\widetilde K$ from the compact operators is
$$ \inf \big\{ \lVert \widetilde K - L \rVert : L \text{ compact on } C(\Gamma) \big\} = \max_j \frac{|\pi - \alpha_j|}{2\pi} < \frac12 . $$ {#eq:layr-radon}
So $\widetilde K - \lambda$ is a Fredholm operator of index 0 for each $\lambda$ whose modulus is greater than this number, in particular for $\lambda = \pm\frac12$. Radon proved this in 1919 for all curves of bounded rotation without cusps [@radon1919]. On these curves the direction of the tangent is a function of bounded variation, and the number is $\frac{1}{2\pi}$ times the largest jump of the direction. The book [@kral1980] continues this theory in all dimensions.

**Verchota's theorem.** Let $\Omega$ be a bounded Lipschitz domain: near each boundary point it is, after a rotation, the set above the graph of a function $q$ with $|q(s) - q(t)| \le A|s - t|$. Let $\Gamma$ be connected. The integrals of $K$ and $K'$ converge for almost all $x \in \Gamma$ as principal values, the limits over $|x - y| > \varepsilon$ for $\varepsilon \to 0$. They define bounded operators on $L^2(\Gamma)$. The operators $K - \frac12$ and $K' - \frac12$ are invertible on $L^2(\Gamma)$, and $K' + \frac12$ is invertible on the functions of $L^2(\Gamma)$ with the integral 0. Verchota proved this in 1984 [@verchota1984]. That $K$ and $K'$ are bounded on $L^2(\Gamma)$ rests on the theorem of Coifman, McIntosh and Meyer on Cauchy integrals along Lipschitz curves. The introduction of [@chandlerwildespence2021] gives a short account of these results.

At a corner the density $\varphi$ is continuous, but in general not smooth. So the rule with equal steps of @alg:layr-dirichlet loses its fast convergence. Section 12.6 takes meshes that are fine near the corner.

::: check chk:layr-surfaces
1. Let $\Gamma$ be the unit sphere and $f = 1$. Solve @eq:layr-surface-exterior with $z = 0$. Which function is $u$?
2. Which step in the proof of @thm:layr-dirichlet can we leave out in space, and why?
3. A polygon has a corner with the inner angle $\frac{3\pi}{2}$. Which value has $K1$ there? Which fraction of $\varphi$ is subtracted in the limit from inside, and which is added from outside?
:::
