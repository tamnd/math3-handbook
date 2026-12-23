---
title: Linearization
---

Near a minimum a potential looks like a parabola. If we keep only this parabola, the equations become linear. This section makes the step precise, and it says what is lost.

## The quadratic parts

Let $p$ be an equilibrium of the natural system $L = T - U$. Take a chart with $q(p) = 0$. The first derivatives of $U$ are zero at $0$, so its Taylor polynomial starts with a constant and a quadratic form.

::: definition def:sosc-quadratic-parts (Quadratic parts)
Let $T_0$ and $U_0$ be the symmetric matrices with the entries
$$ (T_0)_{ij} = g_{ij}(0) , \qquad (U_0)_{ij} = \frac{\partial^2 U}{\partial q^i\partial q^j}(0) . $$
The quadratic parts of the kinetic and the potential energy at $p$ are
$$ T_2(v) = \tfrac12\, v \cdot T_0v , \qquad U_2(q) = \tfrac12\, q \cdot U_0q . $$ {#eq:sosc-quadratic}
The function $L_2(q, v) = T_2(v) - U_2(q)$ is the linearized Lagrangian at $p$.
:::

::: lean def:sosc-quadratic-parts
:::

Here $q$ and $v$ are columns of $n$ numbers. The matrix $T_0$ is always positive definite. The matrix $U_0$ is only symmetric.

Let $\tilde{q} = \chi(q)$ be another chart with $\chi(0) = 0$, and let $J = D\chi(0)$. Then
$$ T_0 = J^{\mathsf T}\tilde{T}_0J , \qquad U_0 = J^{\mathsf T}\tilde{U}_0J . $$ {#eq:sosc-congruence}
The first rule holds since $\tilde{v} = Jv$ at $p$. For the second, differentiate $U(q) = \tilde{U}(\chi(q))$ twice. The terms with second derivatives of $\chi$ carry a factor $\partial\tilde{U}/\partial\tilde{q}^i$, which is $0$ at $p$.

## The linear equations

::: proposition prop:sosc-linearized (The linearized system)
The linearization of the field $Z$ at $(p, 0)$ is the linear system
$$ q' = v , \qquad T_0v' = -U_0q . $$ {#eq:sosc-first-order}
Its solutions are the motions of the Lagrangian $L_2$, that is the solutions of
$$ T_0q'' + U_0q = 0 . $$ {#eq:sosc-linear}
:::

::: proof
By @eq:lagm-natural-equations the field is $Z(q, v) = (v, a(q, v))$ with $G(q)a = -\nabla U(q) - b(q, v)$. Here $G = (g_{ij})$, $\nabla U$ is the column of the partial derivatives, and each entry of $b$ is a sum of terms $b_{jk}(q)v^jv^k$. The derivative of $b$ at $(0, 0)$ is $0$, since $b$ is quadratic in $v$. Differentiate $G(q)a = -\nabla U(q) - b$ at $(0, 0)$, where $a = 0$. The derivative of $a$ in the direction $(\delta q, \delta v)$ is then the solution $\delta a$ of $G(0)\,\delta a = -U_0\,\delta q$. Since $G(0) = T_0$, this is @eq:sosc-first-order. The Lagrange equations of $L_2$ are $\frac{d}{dt}(T_0q') = -U_0q$, which is @eq:sosc-linear.
:::

::: lean prop:sosc-linearized
:::

So we can linearize the equations of motion, or keep the quadratic part of $L$. The second way is shorter, since it needs no equations of motion.

::: example ex:sosc-hoop-frequency (The bead on the turning hoop)
By @prop:lagm-hoop the bead on a hoop of radius $R$ has the equilibrium $q_*$ with $\cos q_* = g/(R\Omega^2)$ when $\Omega^2 > g/R$. Its equation is the one of $L = \frac12mR^2v^2 - V(q)$ with $V(q) = -mgR\cos q - \frac12mR^2\Omega^2\sin^2 q$. So $T_0 = mR^2$, and $U_0 = V''(q_*) = mgR\cos q_* - mR^2\Omega^2\cos 2q_*$. Put $g/R = \Omega^2\cos q_*$ and $\cos 2q_* = 2\cos^2 q_* - 1$ into this. The result is $U_0 = mR^2\Omega^2\sin^2 q_*$. The linear equation is $x'' = -\Omega^2\sin^2 q_*\,x$ for $x = q - q_*$, with the frequency $\Omega\sin q_*$ of @prop:lagm-hoop.
:::

## What the linear equations decide

Let $U_0$ be positive definite. We will see in Section 4.3 that all solutions of @eq:sosc-linear are then sums of oscillations. For $n = 1$ the linearized system is a [[center-equilibrium|center]], and for larger $n$ all eigenvalues of @eq:sosc-first-order are of the form $\pm i\nu$ with $\nu > 0$. The small nonlinear terms could still push the motion away over a long time.

For general systems this happens. @prop:lzn-center-fails gives systems with the same center as linearization and with solutions that spiral away. So the linearization does not prove stability. In mechanics the proof comes from the energy: if $U_0$ is positive definite, then $U$ has a strict minimum, and @thm:sosc-lagrange-dirichlet applies to the nonlinear system itself.

How good is the approximation? Put $q = \varepsilon x$. The equations for $(x, x')$ are smooth in $x$, $x'$ and $\varepsilon$, and at $\varepsilon = 0$ they are the linear equations. So on a fixed bounded interval of time, $x$ is close to the solution of @eq:sosc-linear with the same start when $\varepsilon$ is small (@thm:dep-continuous). On long intervals this can fail: the period of the pendulum grows with the amplitude, so after many swings the two motions are out of step.

::: pitfall pit:sosc-flat (A singular matrix $U_0$)
If $U_0$ is not positive definite, the quadratic part does not decide the stability in general. On $\mathbb{R}$ with $T = \frac12v^2$ the potentials $q^4$ and $-q^4$ both have $U_0 = 0$ at $0$, and the same linear equation $q'' = 0$. The first has a strict minimum, so $0$ is stable. For the second, $q'' = 4q^3$, and a start at rest at any $q > 0$ moves away.
:::

::: check chk:sosc-linearization
1. Find $T_0$ and $U_0$ for a point of mass $m$ on the wire $y = kx^2$ of @exr:lagm-parabola, at $x = 0$, with the coordinate $x$. Then find the frequency.
2. Use the arc length of the same wire as coordinate. Why do you get the same frequency without a computation?
3. The linearized Lagrangian of a system is $L_2 = \frac12v^2$. What do you know about the stability of the equilibrium?
:::
