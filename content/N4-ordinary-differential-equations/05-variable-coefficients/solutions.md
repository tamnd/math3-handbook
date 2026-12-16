---
title: Solutions
---

## Check yourself

::: answer chk:lvar-global
1. In the form $y'' + \frac1t y' + y = 0$ the coefficient $\frac1t$ is continuous on $(-\infty, 0)$ and on $(0, \infty)$. The theorem applies on each of these intervals, and on every interval inside one of them.
2. The function $x^2$ is not of the form $a(t) x + b(t)$. The proof needs the bound $\lVert A(t)\mathbf{x} + \mathbf{b}(t) \rVert \le \lVert A(t) \rVert \lVert \mathbf{x} \rVert + \lVert \mathbf{b}(t) \rVert$, which grows at most linearly in $\mathbf{x}$, and $x^2$ grows faster. In fact $x = 1/(1 - t)$ blows up at $t = 1$.
3. Here $\lVert A(t) \rVert = |\sin t| \le 1$ and $\mathbf{b} = 0$, so $|x(t)| \le \exp \big| \int_0^t |\sin s| \, ds \big| \le e^{|t|}$. The exact solution is $x = e^{1 - \cos t} \le e^2$, which is bounded.
:::

::: answer chk:lvar-solution-space
1. $A\mathbf{x}_1 = (e^t, 0) = \mathbf{x}_1'$ and $A\mathbf{x}_2 = (t e^t + e^t, e^t) = \mathbf{x}_2'$. The determinant of $X(t) = \begin{bmatrix} e^t & t e^t \\ 0 & e^t \end{bmatrix}$ is $e^{2t} \ne 0$. Since $X(0) = I$, $\Phi(t, 0) = X(t)$.
2. Yes for the first pair: $X(t) = \begin{bmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{bmatrix}$ is invertible, and it solves $X' = AX$ with $A = X' X^{-1} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. No for the second pair: the values are dependent at every $t$, but the functions are independent, and by @thm:lvar-dimension this is impossible for solutions of one system.
3. $\Phi(t, s) = \Phi(t, 0) \Phi(s, 0)^{-1}$, by part 1 of @prop:lvar-principal with $X = \Phi(\cdot, 0)$.
:::

::: answer chk:lvar-wronskian
1. The matrix $\begin{bmatrix} 1 & t & t^2 \\ 0 & 1 & 2t \\ 0 & 0 & 2 \end{bmatrix}$ is triangular, so $W = 2$.
2. By @eq:lvar-abel-two with $p = \frac1t$, $W(t) = 2 \exp\big( -\int_1^t \frac{dr}{r} \big) = \frac2t$.
3. No. $W(\sin t, t \sin t) = \sin t (\sin t + t \cos t) - \cos t \cdot t \sin t = \sin^2 t$. It is $0$ at $t = 0$ but not everywhere, which @prop:lvar-wronskian-zero excludes for two solutions.
:::

::: answer chk:lvar-variation
1. With $y_1 = 1$, $y_2 = t$ and $W = 1$ we get $G(t, s) = t - s$ and $y = \int_0^t (t - s) g(s) \, ds$. Integrating twice gives $\int_0^t \int_0^r g(s) \, ds \, dr$, and exchanging the order of integration turns this into the same formula.
2. $W(y_1 + y_2, y_2) = W(y_1, y_2) + W(y_2, y_2) = W(y_1, y_2)$, and the numerator is $(y_1 + y_2)(s) y_2(t) - (y_1 + y_2)(t) y_2(s) = y_1(s) y_2(t) - y_1(t) y_2(s)$.
3. With $y_1 = \cosh t$, $y_2 = \sinh t$ and $W = 1$, $G(t, s) = \cosh s \sinh t - \cosh t \sinh s = \sinh(t - s)$, so $y(t) = \int_0^t \sinh(t - s) \, g(s) \, ds$.
:::

::: answer chk:lvar-second-order
1. @eq:lvar-indicial is $r^2 + 2r + 1 = 0$, with the double root $-1$. A fundamental system is $\frac1t$, $\frac{\ln t}{t}$.
2. Here $p = -2$, $w = e^{2t}$ and $y_1^2 = e^{2t}$, so $y_2 = e^t \int_0^t 1 \, ds = t e^t$.
3. The indicial polynomial must be $(r - 2)(r - 3) = r^2 - 5r + 6 = r(r - 1) + ar + b$. So $a = -4$ and $b = 6$: only $t^2 y'' - 4t y' + 6y = 0$.
:::

::: answer chk:lvar-floquet
1. For $n = 1$, $M = \Phi(2\pi) = \exp \int_0^{2\pi} (1 + \cos t) \, dt = e^{2\pi} \approx 535.5$. This is the only multiplier, and the exponent is $1$, up to multiples of $i$.
2. No: the multiplier $3$ gives a solution with $\lVert \mathbf{x}(kT) \rVert = 3^k \lVert \mathbf{x}(0) \rVert$. Yes: the Floquet solution of @prop:lvar-floquet-solution for the multiplier $\frac12$ is $e^{\mu t}\mathbf{p}(t)$ with $\operatorname{Re} \mu = -\frac{\ln 2}{T} < 0$, so it tends to $\mathbf{0}$.
3. With the start time $s$ the monodromy matrix is $\Phi(s, 0) M \Phi(s, 0)^{-1}$, and similar matrices have the same trace.
:::

::: answer chk:lvar-hill
1. With $\omega = 2$ and $T = \pi$, $\Delta = 2\cos 2\pi = 2$. Here $M = I$, and all solutions $c_1 \cos 2t + c_2 \sin 2t$ have the period $\pi$.
2. $\rho^2 - 3\rho + 1 = 0$ gives $\rho = \frac{3 \pm \sqrt5}{2}$, that is $2.618$ and $0.382$. The real parts of the exponents are $\pm \frac1T \ln 2.618 = \pm \frac{0.962}{T}$.
3. Their product is $\det M = 1$, by @eq:lvar-det-m with $\operatorname{tr} A = 0$.
:::

## Exercises

::: solution exr:lvar-check-fundamental
$X' = \begin{bmatrix} 1 & 2t \\ 0 & 2 \end{bmatrix}$, and $AX = \begin{bmatrix} 1 & 2t \\ -\frac2t + \frac2t & -2 + 4 \end{bmatrix}$, the same. Since $\det X = 2t^2 - t^2 = t^2 \ne 0$, $X$ is a fundamental matrix. With $X(1)^{-1} = \begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix}$,
$$ \Phi(t, 1) = X(t) X(1)^{-1} = \begin{bmatrix} 2t - t^2 & t^2 - t \\ 2 - 2t & 2t - 1 \end{bmatrix} . $$
Abel's formula gives $\det X(t) = \det X(1) \exp \int_1^t \frac2r \, dr = t^2$, which agrees.
:::

::: solution exr:lvar-wronskian-exp
$W = e^t \cdot 2e^{2t} - e^t \cdot e^{2t} = e^{3t}$. The characteristic roots must be $1$ and $2$, so the equation is $y'' - 3y' + 2y = 0$, with $p = -3$. Then @eq:lvar-abel-two gives $W(t) = W(0) e^{3t} = e^{3t}$.
:::

::: solution exr:lvar-euler-cauchy-solve
@eq:lvar-indicial is $r^2 - 4r + 13 = 0$, with the roots $2 \pm 3i$. By @prop:lvar-euler-cauchy a fundamental system is $t^2 \cos(3 \ln t)$, $t^2 \sin(3 \ln t)$. The condition $y(1) = 0$ removes the first function, and the derivative of $t^2 \sin(3 \ln t)$ at $t = 1$ is $3$. So $y = t^2 \sin(3 \ln t)$. Its zeros are the points $t = e^{-k\pi/3}$, $k = 0, 1, 2, \dots$, infinitely many in $(0, 1]$, with the limit $0$.
:::

::: solution exr:lvar-intervals
1. The standard form has $p = -\frac{2t}{1 - t^2}$ and $q = \frac{6}{1 - t^2}$, continuous on $(-\infty, -1)$, $(-1, 1)$ and $(1, \infty)$. For $y = 3t^2 - 1$ we get $(1 - t^2) \cdot 6 - 2t \cdot 6t + 6(3t^2 - 1) = 0$. So this solution extends over $\pm 1$, although the theorem does not say so.
2. $\tan t$ is continuous on the intervals $(-\frac\pi2 + k\pi, \frac\pi2 + k\pi)$. Since $\int \tan t \, dt = -\ln |\cos t|$, the solutions are $x = c / \cos t$. For $c \ne 0$, $|x(t)| \to \infty$ as $t \to \frac\pi2$.
:::

::: solution exr:lvar-reduction
In the form $y'' - \frac{2}{t^2} y = 0$ we have $p = 0$ and $w = 1$, so with $t_0 = 1$
$$ y_2 = t^2 \int_1^t s^{-4} \, ds = \frac13 \Big( t^2 - \frac1t \Big) . $$
So $\frac1t$ is a second solution. @eq:lvar-indicial is $r^2 - r - 2 = 0$, with the roots $2$ and $-1$, which agrees. For the forced equation, $g = t$ in the standard form, $W(t^2, \frac1t) = -3$ and $G(t, s) = \frac13 \big( \frac{t^2}{s} - \frac{s^2}{t} \big)$. Then
$$ y = \frac13 \int_1^t \Big( t^2 - \frac{s^3}{t} \Big) ds = \frac{t^3}{4} - \frac{t^2}{3} + \frac{1}{12 t} . $$
It has $y(1) = 0$ and $y'(1) = \frac34 - \frac23 - \frac1{12} = 0$.
:::

::: solution exr:lvar-sec
With $y_1 = \cos t$, $y_2 = \sin t$ and $W = 1$, @eq:lvar-c-prime gives $c_1' = -\tan t$ and $c_2' = 1$, so $c_1 = \ln \cos t$ and $c_2 = t$ with $c_1(0) = c_2(0) = 0$. Then
$$ y = \cos t \ln \cos t + t \sin t . $$
As $t \to \frac\pi2$, $\cos t \ln \cos t \to 0$, so $y \to \frac\pi2$. But $y' = -\sin t \ln \cos t + t \cos t \to +\infty$. The solution does not extend past $\frac\pi2$, where $g$ is not continuous.
:::

::: solution exr:lvar-constant-multipliers
1. $\Phi(t) = e^{tA}$, so $M = e^{TA}$. By @prop:jor-power applied to the Jordan form, its eigenvalues are $e^{T\lambda}$ for the eigenvalues $\lambda$ of $A$, with the same multiplicities.
2. $\Phi(t) = \exp \int_0^t a$, so the multiplier is $M = e^{T\bar a}$. We may take $B = \bar a$ and $P(t) = \exp\big( \int_0^t a - t \bar a \big)$. It has the period $T$, since $\int_0^{t + T} a = \int_0^t a + T\bar a$.
:::

::: solution exr:lvar-step-hill
On a piece where $Q = \omega^2$, the solution with the value $(y, y')$ at the start of the piece has the value $R(y, y')$ at its end, where
$$ R = \begin{bmatrix} \cos\theta & \frac1\omega \sin\theta \\ -\omega \sin\theta & \cos\theta \end{bmatrix} $$
and $\theta$ is $\omega$ times the length of the piece. So $M = R_2 R_1$, and
$$ \operatorname{tr} M = \cos\theta_2 \cos\theta_1 - \frac{\omega_1}{\omega_2} \sin\theta_2 \sin\theta_1 - \frac{\omega_2}{\omega_1} \sin\theta_2 \sin\theta_1 + \cos\theta_2 \cos\theta_1 , $$
which is the formula. Each $R_j$ has the determinant $1$, so $\det M = 1$, and the proof of @thm:lvar-hill applies. For $\omega_1 = 1$, $\omega_2 = 3$ and $T = \pi$ we have $\theta_1 = \frac\pi2$ and $\theta_2 = \frac{3\pi}2$, so $\Delta = -\frac{10}{3} \cdot 1 \cdot (-1) = \frac{10}3 > 2$. The multipliers are $3$ and $\frac13$, so there is a solution with $|y(k\pi)| + |y'(k\pi)|$ growing like $3^k$.
:::

::: solution exr:lvar-scalar-multiple
1. $B(t) A(t) = \int_s^t A(r) A(t) \, dr = \int_s^t A(t) A(r) \, dr = A(t) B(t)$. By the product rule, $\frac{d}{dt} B^k = \sum_{j=0}^{k-1} B^j A B^{k-1-j} = k A B^{k-1}$. The series $\sum_k B^k/k!$ and the series of the derivatives $\sum_k A B^{k-1}/(k-1)!$ converge uniformly on compact intervals, so $\frac{d}{dt} e^{B} = A e^{B}$. Since $e^{B(s)} = I$, $e^{B(t)}$ is the principal matrix solution.
2. The values $a(t) C$ commute, so $\Phi(t, s) = \exp\big( (\int_s^t a) \, C \big)$.
:::

::: solution exr:lvar-adjoint
From $X X^{-1} = I$ we get $X' X^{-1} + X (X^{-1})' = 0$, so $(X^{-1})' = -X^{-1} X' X^{-1} = -X^{-1} A$. Then $\partial_s \Phi(t, s) = X(t) (X^{-1})'(s) = -\Phi(t, s) A(s)$. With $Z = X^{-1}$, $Z' = -ZA$, and the transpose gives $(Z^{\mathsf T})' = -A^{\mathsf T} Z^{\mathsf T}$. The matrix $Z^{\mathsf T}$ is invertible, so it is a fundamental matrix. Finally $(\mathbf{y}^{\mathsf T}\mathbf{x})' = -\mathbf{y}^{\mathsf T} A \mathbf{x} + \mathbf{y}^{\mathsf T} A \mathbf{x} = 0$.
:::

::: solution exr:lvar-mathieu-compute
With $2000$ steps of the Runge-Kutta method over one period, the larger multiplier is $|\rho| = \frac12 \big( |\Delta| + \sqrt{\Delta^2 - 4} \big)$:

| $q$ | $\Delta$ | $\frac1\pi \ln \lvert\rho\rvert$ | $q/2$ |
|---|---|---|---|
| $0.05$ | $-2.00617$ | $0.02499$ | $0.025$ |
| $0.1$ | $-2.02467$ | $0.04994$ | $0.05$ |
| $0.2$ | $-2.09858$ | $0.09954$ | $0.1$ |
| $0.3$ | $-2.22149$ | $0.14846$ | $0.15$ |
| $0.5$ | $-2.61242$ | $0.24315$ | $0.25$ |

The rate of growth is close to $q/2$ for small $q$. The multipliers are negative, so the growing solution changes sign in each period. For $q = 0.1$, bisection on $\Delta(a) + 2$ gives $a = 0.89877$ and $a = 1.09873$. The tongue at $a = 1$ has the width $0.19997$, close to $2q$.
:::

::: solution exr:lvar-lean
The lemma `Matrix.det_fin_two_of` expands the determinant to $e^t \cdot 2e^{2t} - e^{2t} e^t$, and `Real.exp_add` writes $e^{3t}$ as $e^t e^{2t}$. The file was checked against Mathlib.

```lean
open Real

theorem lvar_wronskian_exp (t : ℝ) :
    !![exp t, exp (2 * t); exp t, 2 * exp (2 * t)].det = exp (3 * t) := by
  rw [Matrix.det_fin_two_of]
  have h : exp (3 * t) = exp t * exp (2 * t) := by
    rw [← Real.exp_add]
    ring_nf
  rw [h]
  ring
```
:::

::: solution exr:lvar-normal-form
Let $w = \exp\big( -\frac12 \int p \big)$, so $w' = -\frac12 p w$ and $w'' = \big( \frac{p^2}{4} - \frac{p'}{2} \big) w$. For $y = uw$,
$$ y'' + p y' + q y = w \Big( u'' - p u' + \Big( \frac{p^2}{4} - \frac{p'}{2} \Big) u + p u' - \frac{p^2}{2} u + q u \Big) = w \Big( u'' + \Big( q - \frac{p'}{2} - \frac{p^2}{4} \Big) u \Big) . $$
Since $w \ne 0$, $y$ solves the first equation exactly when $u$ solves the second. For Bessel's equation, $p = \frac1t$ and $q = 1 - \frac{\nu^2}{t^2}$, and $w = t^{-1/2}$. The new equation is
$$ u'' + \Big( 1 + \frac{\frac14 - \nu^2}{t^2} \Big) u = 0 . $$
For $\nu = \frac12$ it is $u'' + u = 0$, so the solutions are $y = t^{-1/2} (c_1 \cos t + c_2 \sin t)$.
:::

::: solution exr:lvar-abel-direct
1. $W' = y_1 y_2'' - y_1'' y_2 = y_1(-p y_2' - q y_2) - (-p y_1' - q y_1) y_2 = -p W$. So $\big( W e^{\int_{t_0}^t p} \big)' = 0$, and $W = C \exp\big( -\int_{t_0}^t p \big)$.
2. Let the rows of the Wronskian matrix be $\mathbf{r}_i = (y_1^{(i)}, \dots, y_n^{(i)})$ for $i = 0, \dots, n-1$. The determinant is linear in each row, so $W'$ is the sum of the $n$ determinants in which one row $\mathbf{r}_i$ is replaced by $\mathbf{r}_i' = \mathbf{r}_{i+1}$. For $i < n - 1$ this determinant has two equal rows and is $0$. For $i = n - 1$ the equation gives $\mathbf{r}_n = -\sum_{k=0}^{n-1} p_k \mathbf{r}_k$. By linearity in the last row, each term with $k < n - 1$ again has two equal rows, and the term with $k = n - 1$ is $-p_{n-1} W$.
:::

::: solution exr:lvar-lyapunov-change
1. A solution is $\mathbf{x} = \Phi(t)\mathbf{c} = P(t) e^{tB} \mathbf{c}$, so $\mathbf{y} = P^{-1}\mathbf{x} = e^{tB}\mathbf{c}$, and $\mathbf{y}' = B\mathbf{y}$. From $P = \Phi e^{-tB}$ we get $P' = A\Phi e^{-tB} - \Phi e^{-tB} B = AP - PB$.
2. The solutions are $\mathbf{x} = Q(t) e^{tC} \mathbf{c}$, so $Q(t) e^{tC}$ is a fundamental matrix, and $\Phi(t) = Q(t) e^{tC} Q(0)^{-1}$ by @prop:lvar-principal. With $Q(T) = Q(0)$ this gives $M = \Phi(T) = Q(0) e^{TC} Q(0)^{-1}$.
:::

::: solution exr:lvar-multiplier-product
1. The system for $(y, y')$ has the matrix $\begin{bmatrix} 0 & 1 \\ -q & -p \end{bmatrix}$ with the trace $-p$, so @eq:lvar-det-m gives $\det M = \exp\big( -\int_0^T p \big)$. If $\int_0^T p < 0$, the product of the two multipliers is greater than $1$, so one has $|\rho| > 1$, and part 3 of @prop:lvar-multiplier-stability gives an unbounded solution.
2. With $y = e^{-\gamma t} u$ we have $y' = e^{-\gamma t}(u' - \gamma u)$ and $y'' = e^{-\gamma t}(u'' - 2\gamma u' + \gamma^2 u)$, so $y'' + 2\gamma y' = e^{-\gamma t}(u'' - \gamma^2 u)$. Thus $y$ solves the damped equation exactly when $u$ solves the Mathieu equation with $a - \gamma^2$. A Floquet solution $u$ with $u(t + \pi) = \rho u(t)$ gives $y(t + \pi) = e^{-\gamma\pi} \rho \, y(t)$, so the multipliers are $e^{-\gamma\pi}\rho$. All solutions tend to $0$ when both $|\rho| < e^{\gamma\pi}$. For $\gamma > 0$, since $\rho_1 \rho_2 = 1$ and $|\Delta| = |\rho| + 1/|\rho|$ for real $\rho$, this holds exactly when $|\Delta(a - \gamma^2, q)| < 2\cosh \gamma\pi$. Damping makes the unstable tongues narrower and lifts them off the axis $q = 0$.
:::

::: solution exr:lvar-floquet-paper
1. Let $y_1, \dots, y_n$ be a fundamental system and $Y(t)$ the matrix of the companion system with these columns. Then $Y(t + T) = Y(t) M$ for an invertible matrix $M$, as in @eq:lvar-shift. If $M\mathbf{v} = \rho\mathbf{v}$, the solution $y = \sum_k v_k y_k$ has $y(t + T) = \rho\, y(t)$. If the roots are distinct, the eigenvectors form a basis of $\mathbb{C}^n$, and the $n$ solutions they give form a fundamental system.
2. Take a Jordan chain $M\mathbf{v}_1 = \rho \mathbf{v}_1$, $M\mathbf{v}_2 = \rho\mathbf{v}_2 + \mathbf{v}_1$, and let $y_1$, $y_2$ be the solutions that they give. Then $y_1(t + T) = \rho y_1(t)$ and $y_2(t + T) = \rho y_2(t) + y_1(t)$. By @prop:lvar-floquet-solution, $y_1 = e^{\mu t} p_1$ with $p_1$ of period $T$. Let $p_2 = e^{-\mu t} y_2 - \frac{t}{\rho T} p_1$. Then
$$ p_2(t + T) = \frac{1}{\rho} e^{-\mu t} \big( \rho y_2(t) + y_1(t) \big) - \frac{t + T}{\rho T} p_1(t) = e^{-\mu t} y_2(t) - \frac{t}{\rho T} p_1(t) = p_2(t) . $$
So $y_2 = e^{\mu t}\big( p_2 + \frac{t}{\rho T} p_1 \big)$, a periodic function plus $t$ times a periodic function, times $e^{\mu t}$.
:::

::: solution exr:lvar-hill-paper
1. Termwise, $y'' = -\sum_j (c + 2j)^2 b_j e^{i(c + 2j)t}$, and in $Qy = \sum_{m, k} \theta_m b_k e^{i(c + 2m + 2k)t}$ the terms with $m + k = j$ give the coefficient $\sum_k \theta_{j-k} b_k$ of $e^{i(c + 2j)t}$. Comparing coefficients in $y'' + Qy = 0$ gives the system.
2. Since $-2q\cos 2t = -q e^{2it} - q e^{-2it}$, the coefficients are as stated. For $c = 1$ the equations for $j = 0$ and $j = -1$, with only $b_{-1}$ and $b_0$ kept, are
$$ b_0 = a b_0 - q b_{-1} , \qquad b_{-1} = -q b_0 + a b_{-1} . $$
They have a nonzero solution exactly when $(a - 1)^2 - q^2 = 0$, that is $a = 1 \pm q$. For $q = 0.1$ this gives $0.9$ and $1.1$, against the computed $0.89877$ and $1.09873$; the error is close to $q^2/8$. For $c = 1$ every term $e^{i(1 + 2j)t}$ changes sign under $t \mapsto t + \pi$, so $y(t + \pi) = -y(t)$. Then $-1$ is a multiplier and $\Delta = -2$, which by @thm:lvar-hill is where the stability changes.
:::
