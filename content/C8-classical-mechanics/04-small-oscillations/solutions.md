---
title: Solutions
---

## Check yourself

::: answer chk:sosc-opening
1. Here $U = \frac14(q^2 - 1)^2$ and $U' = q(q^2 - 1)$, so the equilibria are $0$, $1$ and $-1$. We have $U'' = 3q^2 - 1$. At $\pm1$ it is $2$, so these are strict minima and stable. At $0$ it is $-1$, so $0$ is unstable by @prop:sosc-maximum-unstable.
2. No. The potential energy is constant on the table, so the minimum is not strict. A small push gives $q = a + bt$, and the ball leaves every bounded neighborhood. Friction would stop it, but a natural system has no friction.
3. Here $p = v$, so $V = qv$. The equation is $q'' = \sin q$, so $\dot{V} = v^2 + q\sin q$. This is positive for $\lvert q\rvert < \pi$ and $(q, v) \ne (0, 0)$.
:::

::: answer chk:sosc-linearization
1. $T = \frac12m(1 + 4k^2x^2)x'^2$ and $U = mgkx^2$. So $T_0 = m$ and $U_0 = 2mgk$, and the frequency is $\sqrt{U_0/T_0} = \sqrt{2gk}$.
2. By @eq:sosc-congruence both numbers get the same factor $J^2$ when the coordinate changes, so the quotient $U_0/T_0$ stays the same.
3. Nothing. Here $U_0 = 0$, and @pit:sosc-flat gives a stable and an unstable system with this $L_2$.
:::

::: answer chk:sosc-normal-modes
1. $(2 - \lambda)^2 - 1 = 0$ gives $\lambda_1 = 1$ with the shape $(1, -1)$ and $\lambda_2 = 3$ with the shape $(1, 1)$.
2. $q(t) = (a + bt)s_1 + A\cos(2t - \delta)\,s_2$ with numbers $a$, $b$, $A$, $\delta$. The motion is periodic exactly when $b = 0$.
3. The matrices are symmetric, so $s_j \cdot U_0s_k = s_k \cdot U_0s_j$. The left side is $\lambda_k\,s_j \cdot T_0s_k$, and the right side is $\lambda_j\,s_k \cdot T_0s_j = \lambda_j\,s_j \cdot T_0s_k$. So $(\lambda_k - \lambda_j)\,s_j \cdot T_0s_k = 0$, and the first factor is not $0$.
:::

::: answer chk:sosc-examples
1. In seconds the frequency is $0.765367\sqrt{g/\ell}$. So the period is $2\pi/(0.765367\sqrt{9.81}) \approx 2.62$ s.
2. No. The start $(A, A)$ is a multiple of the first shape, so only the first mode moves. Both pendulums swing with the constant amplitude $A$, and the spring is never stretched.
3. $U_2 = \frac12k\sum(q_{j+1} - q_j)^2$ is $0$ only if all differences are $0$. Then all $q_j$ are equal to $q_0 = 0$. So $U_0$ is positive definite, and all roots are positive.
:::

::: answer chk:sosc-rayleigh
1. $R(1, 1) = (2 + 1)/(2 + 1 + 1 + 1) = \frac35$, so $\nu_1 \le \sqrt{3/5} = 0.774597$. The true value is $0.765367$.
2. The new spring between the masses $i$ and $j$ adds $k'(q_i - q_j)^2$ to $q \cdot U_0q$. This form is positive semidefinite, so by @prop:sosc-stiffer no frequency falls. A mode with $q_i = q_j$ keeps its frequency.
3. None. With $q_1 = 0$ the equation is $(2 - r\lambda)(1 - \lambda) - 1 = r\lambda^2 - (2 + r)\lambda + 1 = 0$. The left side is $1$ at $\lambda = 0$, it is $-1$ at $\lambda = 1$, and it is $1$ at $\lambda = 1 + \frac2r = \frac{11}{3}$.
:::

::: answer chk:sosc-forced
1. $f_1 = \sqrt2$ and $f_2 = 0$. So the only resonance is at $\Omega = 1$. The second mode does not feel the force.
2. The first shape is $s_1 = (1, 1, 1)/\sqrt{2 + r}$, so $f_1 = 1/\sqrt{2 + r}$. The equation $y_1'' = f_1\cos\Omega t$ gives $y_1 = -f_1\cos(\Omega t)/\Omega^2 + a + bt$. The answer to the force is a bounded motion of the whole molecule for each $\Omega > 0$. The part $a + bt$ comes from the start.
3. By @eq:sosc-amplitude the amplitude is $1/\sqrt{(1 - \Omega^2)^2 + 0.01\,\Omega^2}$. At $\Omega = 1$ it is $10$. Close to $\Omega = 0$ it is close to $1$.
:::

::: answer chk:sosc-parametric
1. The solutions with the starts $(1, 0)$ and $(0, 1)$ are $\cos\nu t$ and $\sin(\nu t)/\nu$. So
$$ M = \begin{pmatrix} \cos\nu\tau & \sin(\nu\tau)/\nu \\ -\nu\sin\nu\tau & \cos\nu\tau \end{pmatrix} , \qquad \det M = \cos^2\nu\tau + \sin^2\nu\tau = 1 . $$
2. At half the period, $1.5$ s. The coefficient must change at twice the frequency of the swing.
3. The estimate is $\Omega = \sqrt{2g\ell}/d = \sqrt{2 \cdot 9.81 \cdot 0.2}/0.003 \approx 660$ radians per second. This is $660 \cdot 60/(2\pi) \approx 6300$ turns per minute. Here $d/\ell = 0.015$ is small, so the limit condition is a good estimate for the linear equation.
:::

## Exercises

::: solution exr:sosc-two-masses
The potential energy is $\frac12k\bigl( q_1^2 + (q_2 - q_1)^2 + q_2^2 \bigr)$. So $T_0 = mI$ and $U_0 = k\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$. With $\mu = m\lambda/k$ the equation is $(2 - \mu)^2 - 1 = 0$, so $\mu = 1$ or $\mu = 3$.

The normal frequencies are $\sqrt{k/m}$ with the shape $(1, 1)$ and $\sqrt{3k/m}$ with the shape $(1, -1)$. In the first mode the middle spring keeps its length. In the second the masses move against each other.
:::

::: solution exr:sosc-free-chain
This is @ex:sosc-co2 with $r = 1$. In units of $k/m$ the roots are $0$, $1$ and $1 + 2 = 3$. The shapes are $(1, 1, 1)$, $(1, 0, -1)$ and $(1, -2, 1)$.

Check the last one: $U_0(1, -2, 1) = (3, -6, 3) = 3\,(1, -2, 1)$. The zero mode is $(1, 1, 1)$, a motion of the whole chain along the line.
:::

::: solution exr:sosc-peak
By @eq:sosc-amplitude the amplitude is $1/\sqrt{(1 - \Omega^2)^2 + 0.01\,\Omega^2}$. It gives

| $\Omega$ | $0.9$ | $1$ | $1.1$ | $2$ |
| --- | --- | --- | --- | --- |
| amplitude | $4.76$ | $10$ | $4.22$ | $0.333$ |

The largest amplitude is at $\Omega = \sqrt{1 - 0.005} = 0.997497$. There $(1 - \Omega^2)^2 = 0.000025$ and $0.01\,\Omega^2 = 0.00995$, so the amplitude is $1/\sqrt{0.009975} = 10.0125$. The peak is a little to the left of $1$ and a little higher than $10$.
:::

::: solution exr:sosc-well
$U = \frac12q^2 + \frac1q$ and $U' = q - \frac{1}{q^2}$, which is $0$ on $q > 0$ only at $q = 1$. There $U'' = 1 + \frac{2}{q^3} = 3 > 0$. So $1$ is a strict minimum, and it is stable by @thm:sosc-lagrange-dirichlet. With $T_0 = 1$ and $U_0 = 3$ the frequency is $\sqrt3$.
:::

::: solution exr:sosc-equilibria
A constant curve $q(t) = p$ has $q' = 0$ and $q'' = 0$. Then the left side of @eq:lagm-natural-equations is $0$. So the curve is a motion exactly when $\partial U/\partial q^i(p) = 0$ for all $i$, that is when $dU(p) = 0$.

In a chart the field is $Z(q, v) = (v, a(q, v))$, where $a(q, v)$ is the solution of @eq:lagm-natural-equations for the accelerations. If $Z(q, v) = 0$, then $v = 0$, and $a(q, 0) = 0$. For $v = 0$ the equations say $\sum_jg_{ij}(q)\,a^j(q, 0) = -\partial U/\partial q^i(q)$. The matrix $(g_{ij})$ is invertible, so $a(q, 0) = 0$ exactly when $dU(q) = 0$.
:::

::: solution exr:sosc-double
Near $(0, 0)$ we put $\cos\Delta = 1$ and $\sin\theta_i = \theta_i$, and drop the terms with $\sin\Delta\,\theta_i'^2$, which are of the third order. The equations become $2\theta_1'' + \theta_2'' = -2\theta_1$ and $\theta_1'' + \theta_2'' = -\theta_2$. These are the matrices @eq:sosc-double-matrices, and $\lambda^2 - 4\lambda + 2 = 0$ gives $\nu^2 = 2 \mp \sqrt2$.

At $(0, \pi)$ put $\theta_2 = \pi + \phi$. Now $\cos\Delta = -1$ and $\sin\theta_2 = -\phi$ to first order. The equations become $2\theta_1'' - \phi'' = -2\theta_1$ and $-\theta_1'' + \phi'' = \phi$, so
$$ T_0 = \begin{pmatrix} 2 & -1 \\ -1 & 1 \end{pmatrix} , \qquad U_0 = \begin{pmatrix} 2 & 0 \\ 0 & -1 \end{pmatrix} , \qquad \det(U_0 - \lambda T_0) = (2 - 2\lambda)(-1 - \lambda) - \lambda^2 = \lambda^2 - 2 . $$
The roots are $\lambda = \pm\sqrt2$. For $s = (u, w)$ the second row says $-w = \lambda(w - u)$, so $w/u = \lambda/(1 + \lambda)$. This is $2 - \sqrt2$ for $\sqrt2$ and $2 + \sqrt2$ for $-\sqrt2$.

Let $\kappa = 2^{1/4}$. Every motion of the linearized system is $A\cos(\kappa t - \delta)\,(1, 2 - \sqrt2) + (ae^{\kappa t} + be^{-\kappa t})\,(1, 2 + \sqrt2)$. One mode is an oscillation. The other part grows for each start with $a \ne 0$.
:::

::: solution exr:sosc-beat-period
The amplitude of the first pendulum at the time $t$ is $A\lvert\cos\frac12(\nu_2 - \nu_1)t\rvert$. A change of the sign of the slow factor does not change how far the pendulum swings. The function $\lvert\cos x\rvert$ has the period $\pi$, so the amplitude has the period $T$ with $\frac12(\nu_2 - \nu_1)T = \pi$, that is $T = 2\pi/(\nu_2 - \nu_1)$. The same holds for $\lvert\sin x\rvert$ and the second pendulum.

Since $\nu_2^2 - \nu_1^2 = 2\eta$, we have $\nu_2 - \nu_1 = 2\eta/(\nu_1 + \nu_2)$. So $T = \pi(\nu_1 + \nu_2)/\eta$. As $\eta \to 0$, $\nu_2$ tends to $\nu_1 = \sqrt{g/\ell}$, and the quotient of $T$ and $2\pi\sqrt{g/\ell}/\eta$ tends to $1$. For $g/\ell = 1$ and $\eta = 0.1$ the two values are $65.83$ and $62.83$.
:::

::: solution exr:sosc-co2-modes
For $s = (u_1, u_2, u_3)$ the equations $U_0s = \lambda T_0s$ are
$$ (1 - \lambda)u_1 = u_2 , \qquad (2 - r\lambda)u_2 = u_1 + u_3 , \qquad (1 - \lambda)u_3 = u_2 . $$
The first and the third give $(1 - \lambda)(u_1 - u_3) = 0$.

If $\lambda = 1$, then $u_2 = 0$ and $u_3 = -u_1$. This is the shape $(1, 0, -1)$.

If $\lambda \ne 1$, then $u_1 = u_3$, and it is not $0$, since otherwise $s = 0$. Take $u_1 = 1$. Then $u_2 = 1 - \lambda$ and $(2 - r\lambda)(1 - \lambda) = 2$, that is $\lambda(r\lambda - r - 2) = 0$. The root $\lambda = 0$ has the shape $(1, 1, 1)$, and $\lambda = 1 + \frac2r$ has the shape $(1, -\frac2r, 1)$.

As $r \to \infty$, the first two modes stay as they are. The third root tends to $1$ and its shape to $(1, 0, 1)$. So the heavy middle atom comes to rest, and each outer atom swings on its spring as on a wall, with the frequency $1$.
:::

::: solution exr:sosc-stiffer
1. Let $R'$ be the quotient for $(T_0, U_0')$. For each $x \ne 0$ we have $x \cdot U_0'x \ge x \cdot U_0x$, so $R'(x) \ge R(x)$. Then for each subspace $S$ the maximum of $R'$ on $S$ is at least the maximum of $R$ on $S$. Take the minimum over all $S$ of dimension $k$. By @eq:sosc-minmax, $\lambda_k' \ge \lambda_k$.

2. The matrix $T_0'$ is positive definite, as the sum of a positive definite and a positive semidefinite matrix. For $x \ne 0$ we have $x \cdot T_0'x \ge x \cdot T_0x > 0$ and $x \cdot U_0x \ge 0$, so $R'(x) \le R(x)$. Again @eq:sosc-minmax gives $\lambda_k' \le \lambda_k$.

For the example take $U_0 = -1$, $T_0 = 1$ and $T_0' = 2$. Then $\lambda_1 = -1$ and $\lambda_1' = -\frac12 > \lambda_1$.
:::

::: solution exr:sosc-two-forms
Let $e = (e_1, e_2)$ and $f = (f_1, f_2)$ be a basis in which both forms are diagonal. The matrices of the forms are $\frac12\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ and $\frac12\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Diagonal means that the products of $e$ and $f$ in both forms are $0$:
$$ e_1f_1 - e_2f_2 = 0 , \qquad e_2f_1 + e_1f_2 = 0 . $$
These are two linear equations for $(f_1, f_2)$ with the determinant $e_1^2 + e_2^2 > 0$. So $f = 0$, which is not possible for a basis vector. Neither form is positive definite, so @thm:sosc-normal-modes does not apply.
:::

::: solution exr:sosc-normal-modes
The matrix $T_0$ is positive definite, so $T_0 = CC^{\mathsf T}$ with an invertible matrix $C$. The matrix $A = C^{-1}U_0C^{-\mathsf T}$ is symmetric, since $U_0$ is. By @thm:spectral-real there are real eigenvalues $\lambda_1 \le \dots \le \lambda_n$ and an orthonormal basis $x_1, \dots, x_n$ with $Ax_k = \lambda_kx_k$. Put $s_k = C^{-\mathsf T}x_k$. These columns are a basis, since $C^{-\mathsf T}$ is invertible.

We check @eq:sosc-orthogonal. First $s_j \cdot T_0s_k = (C^{\mathsf T}s_j) \cdot (C^{\mathsf T}s_k) = x_j \cdot x_k$, which is $1$ for $j = k$ and $0$ otherwise. Also $U_0 = CAC^{\mathsf T}$, so $U_0s_k = CAx_k = \lambda_kCx_k = \lambda_kCC^{\mathsf T}s_k = \lambda_kT_0s_k$.

The roots: $U_0 - \lambda T_0 = C(A - \lambda I)C^{\mathsf T}$, so $\det(U_0 - \lambda T_0) = (\det C)^2\det(A - \lambda I)$. The roots of the left side are the eigenvalues of $A$ with their multiplicities.

Let $q = \sum_ky_ks_k$. Then $q' \cdot T_0q' = \sum_{j,k}y_j'y_k'\,s_j \cdot T_0s_k = \sum_k(y_k')^2$, and $q \cdot U_0q = \sum_{j,k}y_jy_k\lambda_k\,s_j \cdot T_0s_k = \sum_k\lambda_ky_k^2$. This is @eq:sosc-diagonal. The equation $T_0q'' + U_0q = 0$ becomes $\sum_k(y_k'' + \lambda_ky_k)\,T_0s_k = 0$. The columns $T_0s_k$ are linearly independent, so each bracket is $0$.

If $U_0$ is positive definite, then $\lambda_k = s_k \cdot U_0s_k > 0$.
:::

::: solution exr:sosc-lagrange-dirichlet
Take a chart about $p$ and an open neighborhood $W$ of $p$ in it with $U(q) > U(p)$ for all $q \in W$, $q \ne p$. It exists since $p$ is a strict local minimum. By @prop:sosc-equilibria the point $(p, 0)$ is an equilibrium of $Z$, since a local minimum is a critical point. On the open set $W \times \mathbb{R}^n$ let $V = E - U(p)$, as in @eq:sosc-lyapunov. We check the two conditions of @def:lyap-function.

1. $V(p, 0) = 0$. Let $(q, v) \ne (p, 0)$. If $q \ne p$, then $U(q) - U(p) > 0$ and $T \ge 0$. If $q = p$, then $v \ne 0$ and $T(p, v) > 0$, since the kinetic energy is positive definite. So $V(q, v) > 0$.
2. The energy is constant along each motion (@thm:lagm-energy), so $\dot{V} = 0 \le 0$.

So $V$ is a Lyapunov function at $(p, 0)$, and by @thm:lyap-stability the equilibrium is stable.

The strict minimum is used in condition 1. If $U(q) = U(p)$ for points $q \ne p$ as near to $p$ as you like, then $V(q, 0) = 0$ there, and the condition fails. A neighborhood is enough, since the definition of a Lyapunov function asks for an open set about the equilibrium and not for the whole space. The theorem then keeps a motion with a start near $(p, 0)$ inside a small ball for all $t \ge 0$.
:::

::: solution exr:sosc-chain
Let $\theta = j\pi/(n + 1)$ and $u_i = \sin i\theta$ for $i = 0, \dots, n + 1$. Then $u_0 = 0$ and $u_{n+1} = \sin j\pi = 0$, as the fixed ends ask. For $1 \le i \le n$ the formula $\sin(i - 1)\theta + \sin(i + 1)\theta = 2\cos\theta\sin i\theta$ gives
$$ k(-u_{i-1} + 2u_i - u_{i+1}) = 2k(1 - \cos\theta)\,u_i = 4k\sin^2\tfrac{\theta}{2}\;u_i . $$
So the column $s = (u_1, \dots, u_n)$ satisfies $U_0s = \lambda\,ms$ with $\lambda = 4\frac km\sin^2\frac{\theta}{2}$. It is not $0$, since $u_1 = \sin\theta > 0$ for $0 < \theta < \pi$. The square root of $\lambda$ is @eq:sosc-chain-frequencies.

For $j = 1, \dots, n$ the angles $\theta/2$ are different and lie in $(0, \frac{\pi}{2})$, where the sine increases. So we have $n$ different roots. The polynomial @eq:sosc-secular has the degree $n$, so these are all.

Two shapes belong to different roots, so $s_j \cdot T_0s_k = 0$ for $j \ne k$, by the third question of @chk:sosc-normal-modes. Here $T_0 = mI$, so $s_j \cdot s_k = 0$.
:::

::: solution exr:sosc-interlace
Choose a basis of $H$. In it the restrictions of $T_2$ and $U_2$ have symmetric matrices of size $n - 1$, and the first is positive definite. So @thm:sosc-normal-modes and @prop:sosc-minmax hold on $H$, and the quotient there is the restriction of $R$. Let $s_1', \dots, s_{n-1}' \in H$ be the shapes on $H$.

The first formula on $H$ says that $\lambda_k'$ is the minimum of $\max_SR$ over the $S \subseteq H$ of dimension $k$. These are some of the subspaces of $\mathbb{R}^n$ of dimension $k$, so $\lambda_k' \ge \lambda_k$. The second formula on $H$ has subspaces of dimension $(n - 1) - k + 1 = n - k$. So $\lambda_k'$ is the maximum of $\min_SR$ over the $S \subseteq H$ of dimension $n - k$. Over all $S \subseteq \mathbb{R}^n$ of dimension $n - k = n - (k + 1) + 1$ the maximum is $\lambda_{k+1}$. So $\lambda_k' \le \lambda_{k+1}$.

Let $s_k \in H$. From $U_0s_k = \lambda_kT_0s_k$ we get $h \cdot U_0s_k = \lambda_k\,h \cdot T_0s_k$ for all $h \in H$. This is the equation of a mode for the restricted forms, with the shape $s_k$ and the same $\lambda_k$.

Now let the $\lambda_i$ be all different, and suppose $\lambda_k' = \lambda_k$. The span of $s_1', \dots, s_k'$ has the dimension $k$, and the span of $s_k, \dots, s_n$ has the dimension $n - k + 1$. The sum is $n + 1$, so they have a common vector $x \ne 0$. Then $R(x) \le \lambda_k' = \lambda_k$. Write $x = \sum_{i \ge k}y_is_i$. Then $R(x)$ is a mean of the numbers $\lambda_i$, $i \ge k$, with the weights $y_i^2$. It is at most the least of them only if $y_i = 0$ for $i > k$. So $x$ is a multiple of $s_k$, and $s_k \in H$.

Suppose $\lambda_k' = \lambda_{k+1}$. The span of $s_k', \dots, s_{n-1}'$ has the dimension $n - k$, and the span of $s_1, \dots, s_{k+1}$ has the dimension $k + 1$. A common vector $x \ne 0$ has $R(x) \ge \lambda_{k+1}$, and it is a mean of $\lambda_1, \dots, \lambda_{k+1}$. So $x$ is a multiple of $s_{k+1}$, and $s_{k+1} \in H$. If no shape lies in $H$, both equalities are impossible.
:::

::: solution exr:sosc-rayleigh1877
1. With $u = 2\lvert x\rvert/l$ the two integrals are
$$ \int y^2\,dx = l\int_0^1(1 - u^n)^2\,du = l\Bigl( 1 - \frac{2}{n + 1} + \frac{1}{2n + 1} \Bigr) = \frac{2n^2\,l}{(n + 1)(2n + 1)} , $$
$$ \int y_x^2\,dx = l \cdot \frac{4n^2}{l^2}\int_0^1u^{2n-2}\,du = \frac{4n^2}{(2n - 1)\,l} . $$
The square of the frequency is $F\int y_x^2\,dx$ divided by $\rho\int y^2\,dx$, which is the formula.

2. Let $h(n) = 2(2n^2 + 3n + 1)/(2n - 1)$. The numerator of $h'$ is $2$ times $(4n + 3)(2n - 1) - 2(2n^2 + 3n + 1) = 4n^2 - 4n - 5$. For $n \ge 1$ it changes its sign from minus to plus at $n = \frac12(1 + \sqrt6) = 1.72474$, so the minimum is there. At this $n$ the quotient of the derivatives gives $h = 2(4n + 3)/2 = 4n + 3 = 5 + 2\sqrt6 = 9.8990$. The factors for $n = 1$ and $n = 2$ are $12$ and $10$, and $\pi^2 = 9.8696$. All guesses are too high, and the best one by $0.3$ percent.

3. Let $y$ be continuous with a piecewise continuous derivative, and $y(\pm l/2) = 0$. Put $c(x) = \cos(\pi x/l)$ and $y = cw$ on $(-l/2, l/2)$. Then $y' = cw' + c'w$, and since $c'' = -(\pi/l)^2c$,
$$ (y')^2 = c^2(w')^2 + \bigl( cc'w^2 \bigr)' - cc''w^2 = c^2(w')^2 + \bigl( cc'w^2 \bigr)' + \Bigl( \frac{\pi}{l} \Bigr)^2y^2 . $$
We have $cc'w^2 = -\frac{\pi}{l}\tan\frac{\pi x}{l}\;y^2$. Near an end, $\lvert y\rvert$ is at most a constant times the distance to the end, and the tangent is at most a constant divided by this distance. So $cc'w^2 \to 0$ at both ends. Integrate over $[-l/2 + \delta, l/2 - \delta]$ and let $\delta \to 0$. The result is $\int(y')^2\,dx \ge (\pi/l)^2\int y^2\,dx$. So the factor is at least $\pi^2$, and it is $\pi^2$ for $y = \cos(\pi x/l)$.
:::

::: solution exr:sosc-kapitza1951
1. Integrate $\xi'' = \frac{d\,\Omega^2}{\ell}\cos\Omega t\,\sin\bar{q}$ twice with $\bar{q}$ fixed. The periodic solution with the mean $0$ is $\xi = -\frac d\ell\cos\Omega t\,\sin\bar{q}$. It is small when $d/\ell$ is small.

2. Put $\sin q \approx \sin\bar{q} + \xi\cos\bar{q}$ into the equation. The means of $\cos\Omega t$ and of $\xi$ are $0$, and the mean of $\cos^2\Omega t$ is $\frac12$. So the mean of $-\frac g\ell(\sin\bar{q} + \xi\cos\bar{q})$ is $-\frac g\ell\sin\bar{q}$, and the mean of $\frac{d\,\Omega^2}{\ell}\cos\Omega t\,(\sin\bar{q} + \xi\cos\bar{q})$ is $-\frac{d^2\Omega^2}{2\ell^2}\sin\bar{q}\cos\bar{q}$. The sum is the equation for $\bar{q}$.

3. The potential is
$$ V(\bar{q}) = -\frac g\ell\cos\bar{q} + \frac{d^2\Omega^2}{4\ell^2}\sin^2\bar{q} , \qquad V'(\bar{q}) = \sin\bar{q}\,\Bigl( \frac g\ell + \frac{d^2\Omega^2}{2\ell^2}\cos\bar{q} \Bigr) . $$
The equilibria are $0$, $\pi$ and, if $d^2\Omega^2 > 2g\ell$, the angles with $\cos\bar{q} = -2g\ell/(d^2\Omega^2)$. The second derivative is $V'' = \frac g\ell\cos\bar{q} + \frac{d^2\Omega^2}{2\ell^2}\cos2\bar{q}$. At $0$ it is positive, so the lowest position is stable.

At $\pi$ it is $\frac{d^2\Omega^2}{2\ell^2} - \frac g\ell$. So the upright position is stable for $d^2\Omega^2 > 2g\ell$, and unstable for $d^2\Omega^2 < 2g\ell$. For $d^2\Omega^2 = 2g\ell$ we have $V' = \frac g\ell\sin\bar{q}\,(1 + \cos\bar{q})$. It is positive before $\pi$ and negative after it, so $\pi$ is a strict maximum and unstable. This is the condition of @prop:sosc-kapitza. At the angles between, put $B = \frac{d^2\Omega^2}{2\ell^2}$. Then $\frac g\ell = -B\cos\bar{q}$ and $V'' = B(-\cos^2\bar{q} + 2\cos^2\bar{q} - 1) = -B\sin^2\bar{q} < 0$, so these equilibria are unstable.

They are the tops of the walls of the well about $\pi$. Let $\psi$ be the angle with $\cos\psi = 2g\ell/(d^2\Omega^2)$ and $0 < \psi < \frac\pi2$. A rod that starts at rest in the slow motion, with a lean of less than $\psi$ from the upright position, swings about this position. With a larger lean it falls.

4. Two steps are not proved. We dropped the smaller terms in the equation for $\xi$, and we replaced the fast terms by their means over one period. To make this exact one must bound the difference between $q$ and $\bar{q}$ over long times. Chapter 11 treats this question.
:::

::: solution exr:sosc-compute
Call `Inverted(0.1, w, 2000)` for the $21$ rates. The table shows every second rate up to $14$, and then the rates about the threshold and the last one.

| $\Omega$ | $10$ | $11$ | $12$ | $13$ | $14$ | $14.5$ | $15$ | $20$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\operatorname{tr}M$ | $2.206$ | $2.134$ | $2.080$ | $2.038$ | $2.005$ | $1.991$ | $1.979$ | $1.901$ |

The first rate with $\lvert\operatorname{tr}M\rvert < 2$ is $14.5$. The formula comes from @eq:sosc-kapitza-trace, since $\kappa\alpha^2 = g/(\ell\Omega^2) = 1/\Omega^2$. It gives $2.197$ at $\Omega = 10$, $2.004$ at $14$, $1.990$ at $14.5$ and $1.901$ at $20$. So it is too low by about $0.008$ at $\Omega = 10$, and much closer near the threshold.
:::

::: solution exr:sosc-lean
The first statement is a lemma of Mathlib. For the second, take the dot product of $U_0x = \lambda T_0x$ with $x$. Then $\lambda\,(x \cdot T_0x) = x \cdot U_0x > 0$ and $x \cdot T_0x > 0$, so $\lambda > 0$.

```lean
import Mathlib.Analysis.Matrix.PosDef

open Matrix

example {n : Type*} [Fintype n] [DecidableEq n] (A : Matrix n n ℝ) (hA : A.PosDef) (i : n) :
    0 < hA.isHermitian.eigenvalues i :=
  hA.eigenvalues_pos i

example {n : Type*} [Fintype n] (T U : Matrix n n ℝ) (hT : T.PosDef) (hU : U.PosDef)
    (x : n → ℝ) (hx : x ≠ 0) (c : ℝ) (h : U *ᵥ x = c • (T *ᵥ x)) : 0 < c := by
  have h1 := hU.dotProduct_mulVec_pos hx
  have h2 := hT.dotProduct_mulVec_pos hx
  rw [h, dotProduct_smul, smul_eq_mul] at h1
  exact pos_of_mul_pos_left h1 h2.le
```
:::
