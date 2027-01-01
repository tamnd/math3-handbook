---
title: Nonlinear systems near a point, and constant errors
---

The broom of Section 4.1 obeys a linear model only for small angles. Take the pendulum on a cart of Section 5.1, in units with $g / \ell = 1$. The angle $\theta$ from the upright position satisfies $\theta'' = \sin \theta - u \cos \theta$, where $u$ is the acceleration of the cart. Near $\theta = 0$ the linear part is $\theta'' = \theta - u$. With the state $x = (\theta, \theta')$ this is $x' = Ax + Bu$ with
$$ A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ -1 \end{bmatrix} . $$
For $K = (k_1, k_2)$ we get $\det(sI - A - BK) = s^2 + k_2 s + k_1 - 1$. The gains $k_1 = 2$ and $k_2 = 2$ give $(s + 1)^2$. Does the law $u = 2 \theta + 2 \theta'$ also hold the true pendulum upright? This section says yes, near $\theta = 0$. Then it removes a constant error with a second trick, the integral of the error.

## The linear part decides, mostly

Let $U \subseteq \mathbb{R}^n \times \mathbb{R}^m$ be an open set that contains $(0, 0)$. Let $f \colon U \to \mathbb{R}^n$ be $C^1$ with $f(0, 0) = 0$, and let $A = D_x f(0, 0)$ and $B = D_u f(0, 0)$ be its partial derivatives, as in @def:fbck-linearization. A law $u = k(x)$ with a function $k$ that is $C^1$ near $0$ and has $k(0) = 0$ gives the closed loop
$$ x' = F(x) , \qquad F(x) = f(x, k(x)) . $$ {#eq:stbz-nonlinear-loop}
The function $F$ is $C^1$ near $0$, $F(0) = 0$, and by the chain rule
$$ DF(0) = A + B \, Dk(0) . $$ {#eq:stbz-nonlinear-jacobian}
Stability of the origin is meant as in @def:lyap-stable and @def:lyap-asymptotic. We need one fact on instability first.

::: lemma lem:stbz-unstable (One eigenvalue with positive real part) {lean="none: no Lean tie is planned"}
Let $F$ be $C^1$ on an open set $W \ni 0$ with $F(0) = 0$, and let $M = DF(0)$ have an eigenvalue $\lambda_1$ with $\operatorname{Re} \lambda_1 > 0$. The other eigenvalues may lie anywhere. Then the origin is unstable for $x' = F(x)$.
:::

The statement on a source in N4 (@exr:lyap-source) needs all eigenvalues in $\operatorname{Re} s > 0$. Here only one of them is there, so we build the function for Chetaev's theorem ourselves.

::: proof
*A quadratic form.* Let $\lambda_1, \dots, \lambda_n$ be the eigenvalues of $M$. Only finitely many numbers $(\lambda_i + \lambda_j)/2$ exist, so there is a $\gamma$ with $0 < \gamma < \operatorname{Re} \lambda_1$ and $\lambda_i + \lambda_j \ne 2 \gamma$ for all $i$ and $j$. Put $N = M - \gamma I$, with the eigenvalues $\lambda_i - \gamma$. The matrices $N^{\mathsf T}$ and $N$ have the same eigenvalues, and no two of them add up to $0$. By @cor:tp-sylvester the equation
$$ N^{\mathsf T} P + P N = I $$ {#eq:stbz-unstable-p}
has exactly one solution $P$. Its transpose and its complex conjugate also solve @eq:stbz-unstable-p, so $P$ is real and symmetric.

*A positive value.* Let $v \ne 0$ be a complex eigenvector, $N v = \mu v$ with $\mu = \lambda_1 - \gamma$, so $\operatorname{Re} \mu > 0$. Since $N$ is real, $v^* N^{\mathsf T} = \bar \mu v^*$. Multiply @eq:stbz-unstable-p by $v^*$ on the left and by $v$ on the right:
$$ (\bar \mu + \mu) \, v^* P v = v^* v > 0 , $$
so $v^* P v > 0$. Write $v = a + ib$ with real $a$ and $b$. Since $P$ is real and symmetric, $v^* P v = a^{\mathsf T} P a + b^{\mathsf T} P b$. So $w^{\mathsf T} P w > 0$ for $w = a$ or $w = b$, and then also for each $tw$ with $t \ne 0$.

*The derivative.* Put $V(x) = x^{\mathsf T} P x$ and write $F(x) = Mx + \rho(x)$. By the definition of the derivative, for $\varepsilon = 1/(4 \lVert P \rVert)$ there is an $r > 0$ with $\overline{B}_r \subseteq W$ and $|\rho(x)| \le \varepsilon |x|$ on $B_r$. Since $M = N + \gamma I$ and $P$ solves @eq:stbz-unstable-p,
$$ \begin{aligned} \dot V(x) &= 2 x^{\mathsf T} P (Mx + \rho(x)) = |x|^2 + 2 \gamma V(x) + 2 x^{\mathsf T} P \rho(x) \\ &\ge |x|^2 + 2 \gamma V(x) - 2 \lVert P \rVert \varepsilon |x|^2 = \tfrac12 |x|^2 + 2 \gamma V(x) \end{aligned} $$
on $B_r$.

*Chetaev's theorem.* Let $G = \{ x \in B_r : V(x) > 0 \}$, an open set. We check the three conditions of @thm:lyap-chetaev. First, each ball about $0$ contains a point $tw$ of $G$. Second, on $G$ we have $V > 0$ and $x \ne 0$, so $\dot V \ge \frac12 |x|^2 > 0$. Third, let $y \in B_r$ be a boundary point of $G$. It is a limit of points with $V > 0$, so $V(y) \ge 0$. It is not in the open set $G$, so $V(y) \le 0$. Hence $V(y) = 0$. Chetaev's theorem gives that $0$ is unstable.
:::

::: theorem thm:stbz-linearization (Stabilization by the linear part) {lean="none: no Lean tie is planned"}
Let $f$, $A$ and $B$ be as above.

1. If $A + BK$ is a Hurwitz matrix, then the law $u = Kx$ makes the origin asymptotically stable for $x' = f(x, Kx)$.
2. If $\operatorname{rank}_{\mathbb{C}} [\lambda I - A, B] < n$ for some $\lambda$ with $\operatorname{Re} \lambda > 0$, then for each function $k$ that is $C^1$ near $0$ with $k(0) = 0$, the origin is unstable for $x' = f(x, k(x))$.
:::

::: proof
Part 1. The set of $x$ with $(x, Kx) \in U$ is open and contains $0$. On it $F(x) = f(x, Kx)$ is $C^1$, $F(0) = 0$, and $DF(0) = A + BK$ by @eq:stbz-nonlinear-jacobian. This is a Hurwitz matrix, so @cor:lyap-linearization gives asymptotic stability.

Part 2. By the last sentence of @thm:ctrb-hautus there is a complex row $q \ne 0$ with $qA = \lambda q$ and $qB = 0$. Let $k$ be $C^1$ near $0$ with $k(0) = 0$. By @eq:stbz-nonlinear-jacobian
$$ q \, DF(0) = qA + qB \, Dk(0) = \lambda q . $$
So $\lambda$ is an eigenvalue of $DF(0) = A + B \, Dk(0)$, for each such $k$. Its real part is positive, and @lem:stbz-unstable shows that the origin is unstable.
:::

For the pendulum, $A + BK$ with $K = (2, 2)$ is Hurwitz, so part 1 applies: the law $u = 2 \theta + 2 \theta'$ makes the upright position asymptotically stable. Section 5.6 brings the pendulum near this position, and then this law takes over.

## When the linear part is silent

The two parts leave a gap: $(A, B)$ can fail to be stabilizable only at eigenvalues with $\operatorname{Re} \lambda = 0$. Then the linear part does not decide. Take $n = m = 1$ and two systems with the same linear part $A = 0$, $B = 0$. Here $[\lambda - A, B] = [\lambda, 0]$ has rank $0$ only at $\lambda = 0$.

- For $x' = x^3 + u^2$ no law helps. Whatever the control, $x' \ge x^3$. Let a solution start at $x_0 > 0$. While $x(t) \ge x_0$ we have $x' \ge x_0^3 > 0$, so $x$ increases and $x(t) \ge x_0 + x_0^3 t$. So every solution from every $x_0 > 0$ leaves each bounded interval, or it stops existing. The origin is unstable for each law.
- For $x' = -x^3 + u^2$ the law $u = 0$ works. Then $x' = -x^3$, and $V = x^2$ has $\dot V = -2 x^4 < 0$ for $x \ne 0$. By @thm:lyap-asymptotic the origin is asymptotically stable.

So @thm:stbz-linearization cannot be extended to $\operatorname{Re} \lambda = 0$ in either direction.

## A constant error

Now let a constant disturbance act on a linear system. Take the temperature $x$ of a room, measured from the outside temperature, with the heating power $u$ and a constant loss or gain $d$:
$$ x' = -x + u + d . $$
We want $x(t) \to r$ for a constant set point $r$, and we do not know $d$. The proportional law $u = -k(x - r)$ with $k > 0$ gives the equilibrium $x^* = (kr + d)/(1 + k)$. This differs from $r$ unless $d = r$, and a larger $k$ only makes the error smaller. The remedy is the [[integral-control|integral control]] of Section 1.5: we add the integral $z$ of the error $y - r$ to the state.

Let $x' = Ax + Bu + d$ and $y = Cx$ with $C \in \mathbb{R}^{p \times n}$, with constant $d \in \mathbb{R}^n$ and $r \in \mathbb{R}^p$, and put
$$ z' = y - r . $$ {#eq:stbz-integrator}
The state $(x, z)$ of dimension $n + p$ then satisfies $(x, z)' = \bar A (x, z) + \bar B u + (d, -r)$, where
$$ \bar A = \begin{bmatrix} A & 0 \\ C & 0 \end{bmatrix} , \qquad \bar B = \begin{bmatrix} B \\ 0 \end{bmatrix} . $$ {#eq:stbz-augmented}
A feedback $u = K_1 x + K_2 z$ of this state is **integral action**.

::: theorem thm:stbz-integral-action (Integral action) {lean="none: no Lean tie is planned"}
1. The pair $(\bar A, \bar B)$ is stabilizable if and only if $(A, B)$ is stabilizable and
$$ \operatorname{rank} \begin{bmatrix} A & B \\ C & 0 \end{bmatrix} = n + p . $$ {#eq:stbz-integral-rank}
2. Let $\bar A + \bar B K$ be a Hurwitz matrix, with $K = [K_1, K_2]$. Then for all constant $d$ and $r$ and each start, the closed loop with $u = K_1 x + K_2 z$ has $x(t) \to x^*$ and $z(t) \to z^*$ for some $x^*$ and $z^*$, and $y(t) \to r$.
:::

The matrix in @eq:stbz-integral-rank has $n + p$ rows and $n + m$ columns. So the condition needs $p \le m$: we cannot hold more outputs at set points than we have inputs.

::: proof
Part 1. We use test (b) of @thm:stbz-stabilizable. For $\lambda \in \mathbb{C}$,
$$ [\lambda I - \bar A, \bar B] = \begin{bmatrix} \lambda I - A & 0 & B \\ -C & \lambda I & 0 \end{bmatrix} . $$
Let $\lambda \ne 0$. Add $\lambda^{-1}$ times the middle block column, multiplied on the right by $C$, to the first block column. This changes $-C$ into $0$ and does not change the rank. The rank is then $p + \operatorname{rank} [\lambda I - A, B]$. So for $\lambda \ne 0$ the test for $(\bar A, \bar B)$ holds if and only if the test for $(A, B)$ holds.

Let $\lambda = 0$. The middle block column is $0$, and the rank is that of the matrix with the block columns $(-A, -C)$ and $(B, 0)$. A change of sign of the first block column does not change the rank, so the test at $0$ is @eq:stbz-integral-rank. This condition makes the first $n$ rows independent, so $[-A, B]$ has rank $n$: it contains the test for $(A, B)$ at $\lambda = 0$. Both directions of part 1 follow.

Part 2. Put $\bar F = \bar A + \bar B K$ and $w = (d, -r)$. The closed loop is $X' = \bar F X + w$ with $X = (x, z)$. The matrix $\bar F$ is Hurwitz, so $0$ is not an eigenvalue and $X^* = -\bar F^{-1} w$ exists. The difference $Y = X - X^*$ solves $Y' = \bar F Y$, so $Y(t) = e^{t \bar F} Y(0) \to 0$ by @cor:jor-stability. Hence $X(t) \to X^* = (x^*, z^*)$, and
$$ z'(t) = \text{(last } p \text{ rows of } \bar F Y(t)) \to 0 . $$
But $z' = Cx - r$ by @eq:stbz-integrator, so $y(t) - r = z'(t) \to 0$.
:::

::: example ex:stbz-room
For the room, $n = m = p = 1$, $A = -1$, $B = 1$ and $C = 1$. The matrix of @eq:stbz-integral-rank has the rows $(-1, 1)$ and $(1, 0)$ and the determinant $-1$, so its rank is $2$. The law $u = -x - z$ gives
$$ x' = -2x - z + d , \qquad z' = x - r . $$
Its matrix has the rows $(-2, -1)$ and $(1, 0)$ and the characteristic polynomial $s^2 + 2s + 1$. The equilibrium is $x^* = r$ and $z^* = d - 2r$, with the heating power $u^* = r - d$. The law finds the power that balances the unknown loss.
:::

The Go package checks this law for $d = 0$, $1$ and $-2$, with $r = 0.5$.

```go file=examples/C24/stabilize/stabilize.go region=room
// Room runs the room example of Section 4.7: x' = -x + u + d with the law
// u = -x - z and z' = x - r, from x = z = 0, with steps of length dt up to
// the time T. It returns x(T) and z(T).
func Room(d, r, T, dt float64) (x, z float64) {
    f := func(s, _ []float64) []float64 {
        u := -s[0] - s[1]
        return []float64{-s[0] + u + d, s[0] - r}
    }
    s := []float64{0, 0}
    for t := 0.0; t < T; t += dt {
        s = simulate.RK4Step(f, s, nil, dt)
    }
    return s[0], s[1]
}
```

## When a hypothesis is missing

Let $A$ have the rows $(0, 1)$ and $(-1, -1)$, let $B = (0, 1)$ and $C = (0, 1)$, so that the output is the speed $x_2$. The pair $(A, B)$ is controllable. The matrix of @eq:stbz-integral-rank has the rows $(0, 1, 0)$, $(-1, -1, 1)$ and $(0, 1, 0)$. Its first and last rows are equal, so its rank is $2 < 3$. The reason is visible in the equations: at an equilibrium, the first row of $0 = Ax + Bu + d$ says $x_2 = -d_1$. So the output $y = x_2$ can settle only at $-d_1$, whatever $u$ does, and no law brings $y$ to another $r$. In the state $(x, z)$ the difference $z - x_1$ has the derivative $-r - d_1$, which no control changes.

::: check chk:stbz-nonlinear
1. For $\theta'' = \sin \theta - u \cos \theta$, find the law $u = k_1 \theta + k_2 \theta'$ for which the linear part of the closed loop has the double root $-2$.
2. Show with @thm:stbz-linearization that no law $u = k(x)$, with $k$ in $C^1$ and $k(0) = 0$, makes the origin stable for $x' = x + u^2$.
3. For the room, take $u = -2x - z$. Find $x^*$ and $z^*$, and check that the closed loop is Hurwitz.
:::
