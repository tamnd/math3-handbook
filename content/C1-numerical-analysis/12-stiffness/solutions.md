---
title: Solutions
---

## Check yourself

::: answer chk:stf-stiffness
1. Explicit Euler multiplies the error by $1 - 1000 h$, so it is stable for $h \le 2 \cdot 10^{-3}$. Implicit Euler multiplies it by $1/(1 + 1000 h)$ and is stable for every $h > 0$.
2. $(-0.04 y_1 + 10^{4} y_2 y_3) + (0.04 y_1 - 10^{4} y_2 y_3 - 3 \cdot 10^{7} y_2^{2}) + 3 \cdot 10^{7} y_2^{2} = 0$. So $y_1 + y_2 + y_3$ is constant.
3. $h \le 2.8 \cdot 10^{-6}$, so about $100/(2.8 \cdot 10^{-6}) \approx 3.6 \cdot 10^{7}$ steps, although the slow component asks for few steps.
:::

::: answer chk:stf-regions
1. $A = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$ and $b = (\frac{1}{2}, \frac{1}{2})$, so $(I - z A)^{-1} \mathbb{1} = (1, 1 + z)$ and $R(z) = 1 + z (1 + \frac{1}{2} z) = 1 + z + \frac{1}{2} z^{2}$.
2. $\lvert 1 + (-1 + i) \rvert = \lvert i \rvert = 1$, so $z = -1 + i$ lies on the boundary of the region, and in it. For RK4, $R(-2.5) = 0.648$, so $-2.5$ lies in the region.
3. With $\Delta x = 1/41$ the largest eigenvalue in size is $-4 \cdot 41^{2} \sin^{2} (40 \pi/82) \approx -6714$, so $h \le 2.79/6714 \approx 4.15 \cdot 10^{-4}$. Halving $\Delta x$ divides the step by about 4.
:::

::: answer chk:stf-multistep-regions
1. $\rho(\zeta) = \zeta - 1$ and $\sigma(\zeta) = \frac{1}{2} (\zeta + 1)$, so $\rho - z \sigma = (1 - \frac{1}{2} z) \zeta - (1 + \frac{1}{2} z)$. Its root is $\zeta = (1 + \frac{1}{2} z)/(1 - \frac{1}{2} z)$, the $R(z)$ of the method.
2. With $\zeta = i$: $\rho(i) = -1 - i$ and $\sigma(i) = \frac{1}{2} (3 i - 1)$, so $z = 2 (-1 - i)/(-1 + 3 i) = -0.4 + 0.8 i$.
3. For $z = 3$ the roots of $\rho - z \sigma$ solve $\zeta^{2} + \frac{4}{3} \zeta - \frac{1}{3} = 0$, and they are $0.215$ and $-1.549$. For $z = 5$ they solve $7 \zeta^{2} + 4 \zeta - 1 = 0$, and they are $0.188$ and $-0.760$. The unstable set of BDF2 reaches 4 on the real axis, so 3 lies in it and 5 does not.
:::

::: answer chk:stf-a-stability
1. $\lvert R(i y) \rvert = 1/\sqrt{1 + y^{2}} \le 1$. Since $\lvert 1 - z \rvert \ge 1$ for $\operatorname{Re} z \le 0$, the method is A-stable, and $R(z) \to 0$ as $z \to \infty$, so it is L-stable.
2. On $y' = \lambda y$ the method reads $y_1 = y_0 + (1 - \theta) z y_0 + \theta z y_1$, so $y_1 = R(z) y_0$ with the given $R$. Then $R(\infty) = -(1 - \theta)/\theta$, which is 0 for $\theta = 1$ and $-1$ for $\theta = \frac{1}{2}$.
3. No. The angle of BDF5 is $51.84°$, and $\lvert \arg (1 - 100 i) \rvert = 89.4°$, so $h \lambda$ leaves the sector. A computation of the roots shows that BDF5 is unstable on this pair for $h$ in about $[0.0078, 0.093]$. The eigenvalue $-10^{4}$ causes no trouble for any $h$.
:::

::: answer chk:stf-second-barrier
1. By @eq:lmm-constants with $\alpha = (\frac{1}{3}, -\frac{4}{3}, 1)$ and $\beta = (0, 0, \frac{2}{3})$: $C_3 = \frac{1}{6} (-\frac{4}{3} + 8) - \frac{1}{2} \cdot \frac{8}{3} = \frac{10}{9} - \frac{4}{3} = -\frac{2}{9}$. With $\sigma(1) = \frac{2}{3}$ the error constant is $C = -\frac{1}{3} \le -\frac{1}{12}$, four times that of the trapezoidal method.
2. $\zeta = 3$ goes to $w = 4/2 = 2$. For $\zeta = e^{i \phi}$, $w = -i \cot (\phi/2)$, so $\zeta = e^{i \pi/3}$ goes to $w = -i \sqrt{3}$, on the imaginary axis.
3. Implicit Euler has order 1, so $2 (p + 1) = 4$ arms meet at 0. $R(z) = 1/(1 - z)$ has its pole at $z = 1$, in the bounded part of $A_{+}$.
:::

::: answer chk:stf-implicit-rk
1. $\ell_1 = 1$, so $a_{11} = \theta$, $b_1 = 1$ and $c_1 = \theta$: $k = f(t_0 + \theta h, y_0 + \theta h k)$ and $y_1 = y_0 + h k$.
2. $M(\tau) = \tau^{2} - \frac{4}{3} \tau + \frac{1}{3}$, $M' = 2 \tau - \frac{4}{3}$ and $M'' = 2$. So $D(z) = \frac{1}{3} z^{2} - \frac{4}{3} z + 2$ and $N(z) = 0 \cdot z^{2} + \frac{2}{3} z + 2$, and $N/D = (1 + \frac{1}{3} z)/(1 - \frac{2}{3} z + \frac{1}{6} z^{2})$.
3. Three stages of three components each: 9 unknowns. The matrix $I - h A \otimes J$ has the size $9 \times 9$.
:::

::: answer chk:stf-milestone
1. The A-stable 3-step method of order 3 is ruled out. The A($80°$)-stable one is not, since BDF3 is A($86.03°$)-stable. The Runge-Kutta method is not ruled out: the barrier is about multistep methods, and the Gauss method with three stages has order 6 and is A-stable.
2. BDF2 solves one system of size $n$ per step, and it uses the past values in place of stages, so it needs about 2.5 evaluations per step. Its order is 2, so for the tolerance $10^{-6}$ its steps must be much shorter than those of Radau IIA of order 5.
3. The controller increases $h$ when the estimate is small, until $h \lambda$ leaves the region for the fastest eigenvalue. Then the fast component grows and the estimate rejects the step. Also, the fastest eigenvalue changes along the solution, so the largest stable step changes too, and the controller finds it again by trial.
:::

## Exercises

::: solution exr:stf-three-r
Explicit Euler: $y_1 = (1 + z) y_0$, and with $A = 0$, $b = 1$, @eq:stf-stability-function gives $1 + z$. Implicit Euler: $y_1 = y_0 + z y_1$, so $R = 1/(1 - z)$; with $A = 1$, $b = 1$, $1 + z/(1 - z) = 1/(1 - z)$. Trapezoidal method: $y_1 = y_0 + \frac{1}{2} z (y_0 + y_1)$, so $R = (1 + \frac{1}{2} z)/(1 - \frac{1}{2} z)$. Its tableau has $c = (0, 1)$, the rows $(0, 0)$ and $(\frac{1}{2}, \frac{1}{2})$ in $A$, and $b = (\frac{1}{2}, \frac{1}{2})$. Then $\det (I - z A) = 1 - \frac{1}{2} z$, and $\det (I - z A + z \mathbb{1} b^{T}) = 1 + \frac{1}{2} z$.
:::

::: solution exr:stf-euler-step
The factor is $R = 1 - 100 h$. It satisfies $\lvert R \rvert \le 1$ for $0 < h \le 0.02$, and $R \ge 0$ for $h \le 0.01$. For $0.01 < h \le 0.02$ the computed solution decays but changes sign at each step, which the exact solution never does.
:::

::: solution exr:stf-ab2-poly
AB2 has $\rho(\zeta) = \zeta^{2} - \zeta$ and $\sigma(\zeta) = \frac{1}{2} (3 \zeta - 1)$, so the stability polynomial is $\zeta^{2} - (1 + \frac{3}{2} z) \zeta + \frac{1}{2} z$. For $z = -1$ it is $\zeta^{2} + \frac{1}{2} \zeta - \frac{1}{2} = (\zeta + 1)(\zeta - \frac{1}{2})$, with the roots $-1$ and $\frac{1}{2}$. The root $-1$ is simple and on the circle, so the solutions stay bounded and $z = -1$ lies in the region. It is the left end of the stability interval $[-1, 0]$ of AB2.
:::

::: solution exr:stf-midpoint
The explicit midpoint method has $R(z) = 1 + z + \frac{1}{2} z^{2}$, a polynomial. By @thm:stf-explicit-not-a-stable it is not A-stable; for example $R(-3) = 2.5$. The implicit midpoint rule gives $y_1 = y_0 + \frac{1}{2} z (y_0 + y_1)$ on the test equation, the same $R$ as the trapezoidal method. So it is A-stable by @prop:stf-trapezoid-a-stable.
:::

::: solution exr:stf-rk4-r
With the stages of RK4, $(I - z A)^{-1} \mathbb{1} = (1, \; 1 + \frac{1}{2} z, \; 1 + \frac{1}{2} z + \frac{1}{4} z^{2}, \; 1 + z + \frac{1}{2} z^{2} + \frac{1}{4} z^{3})$. With $b = \frac{1}{6} (1, 2, 2, 1)$, $b^{T} (I - z A)^{-1} \mathbb{1} = 1 + \frac{1}{2} z + \frac{1}{6} z^{2} + \frac{1}{24} z^{3}$, so
$$ R(z) = 1 + z + \frac{z^{2}}{2} + \frac{z^{3}}{6} + \frac{z^{4}}{24} . $$
$R(x) + 1$ has no real root, so on the real axis the condition is $R(x) \le 1$. The equation $R(x) = 1$ is $x (1 + \frac{1}{2} x + \frac{1}{6} x^{2} + \frac{1}{24} x^{3}) = 0$, whose cubic factor has the real root $x = -2.785$. So the interval is $[-2.785, 0]$.
:::

::: solution exr:stf-trapezoid-l
A-stability is @prop:stf-trapezoid-a-stable. As $z \to -\infty$, $R(z) = (1 + \frac{1}{2} z)/(1 - \frac{1}{2} z) \to -1 \ne 0$, so the method is not L-stable. With $h \lambda = -1000$, $R = -499/501 = -0.996$. The errors $y_n - \cos t_n$ in the first five steps are $-0.996$, $0.992$, $-0.988$, $0.984$ and $-0.980$. The exact error decays by the factor $e^{-1000}$ per step, but the computed one changes sign at each step and shrinks by only $0.4 \%$.
:::

::: solution exr:stf-am1-locus
$\rho(\zeta) = \zeta - 1$ and $\sigma(\zeta) = \zeta$, so $z(\theta) = (e^{i \theta} - 1)/e^{i \theta} = 1 - e^{-i \theta}$. This is the circle $\lvert z - 1 \rvert = 1$. The root of $\rho - z \sigma$ is $\zeta = 1/(1 - z)$, and $\lvert \zeta \rvert \le 1$ if and only if $\lvert 1 - z \rvert \ge 1$. So the region is the outside of the circle, with the circle itself.
:::

::: solution exr:stf-bdf2-a-stable
$\rho(\zeta)/\sigma(\zeta) = \frac{3}{2} (1 - \frac{4}{3} \zeta^{-1} + \frac{1}{3} \zeta^{-2})$. With $\zeta = e^{i \theta}$,
$$ \operatorname{Re} z(\theta) = \tfrac{3}{2} \big( 1 - \tfrac{4}{3} \cos \theta + \tfrac{1}{3} \cos 2 \theta \big) = \tfrac{3}{2} \cdot \tfrac{2}{3} \big( 1 - 2 \cos \theta + \cos^{2} \theta \big) = (1 - \cos \theta)^{2} . $$
So the locus lies in $\operatorname{Re} z \ge 0$ and meets the imaginary axis only at $z = 0$. The set $\{ \operatorname{Re} z \le 0 \} \setminus \{ 0 \}$ is connected and does not meet the locus, so it lies in one component $G$, and $z_\infty = \frac{3}{2}$ is not in it. For $z = -1$ the polynomial $5 \zeta^{2} - 4 \zeta + 1$ has the roots $0.4 \pm 0.2 i$, inside the disc. By @prop:stf-boundary-locus all of $G$ lies in the region. Also $z = 0$ does, by zero-stability, so BDF2 is A-stable.
:::

::: solution exr:stf-gauss-one
With $s = 1$, $M(\tau) = \tau - c_1$ must satisfy $\int_0^{1} M \, d\tau = \frac{1}{2} - c_1 = 0$, so $c_1 = \frac{1}{2}$. Then $a_{11} = \int_0^{1/2} 1 \, d\tau = \frac{1}{2}$ and $b_1 = 1$. The step is $k = f(t_0 + \frac{1}{2} h, y_0 + \frac{1}{2} h k)$, $y_1 = y_0 + h k$. Since $y_0 + \frac{1}{2} h k = \frac{1}{2} (y_0 + y_1)$, this is the implicit midpoint rule. Its order is $2 s = 2$.
:::

::: solution exr:stf-rk4-robertson
With $f_1 = -0.04 y_1 + 10^{4} y_2 y_3$, $f_2 = 0.04 y_1 - 10^{4} y_2 y_3 - 3 \cdot 10^{7} y_2^{2}$ and $f_3 = 3 \cdot 10^{7} y_2^{2}$,
$$ J = \begin{bmatrix} -0.04 & 10^{4} y_3 & 10^{4} y_2 \\ 0.04 & -10^{4} y_3 - 6 \cdot 10^{7} y_2 & -10^{4} y_2 \\ 0 & 6 \cdot 10^{7} y_2 & 0 \end{bmatrix} \approx \begin{bmatrix} -0.04 & 2842 & 0.092 \\ 0.04 & -3393 & -0.092 \\ 0 & 551 & 0 \end{bmatrix} . $$
The columns add up to 0, so 0 is an eigenvalue. The other two are $-0.0214$ and $-3393$. RK4 needs $3393 h \le 2.785$, so $h \le 8.2 \cdot 10^{-4}$, and about $4.9 \cdot 10^{4}$ steps on $[0, 40]$. This agrees in size with the 36140 steps of Dormand-Prince, whose interval reaches $-3.31$.
:::

::: solution exr:stf-robertson-compute
On server3 with the absolute tolerance $10^{-4}$ times the relative one:

| Solver | rtol | Steps | Evals | Rejected |
| --- | --- | --- | --- | --- |
| Radau IIA | $10^{-6}$ | 23 | 1026 | 0 |
| Radau IIA | $10^{-8}$ | 35 | 1407 | 0 |
| BDF2 | $10^{-6}$ | 393 | 987 | 3 |
| BDF2 | $10^{-8}$ | 1747 | 3498 | 3 |
| Dormand-Prince | $10^{-6}$ | 36140 | 296305 | 13244 |

A method of order $p$ controls a local error of size $h^{p + 1}$, so $h$ scales like $\mathrm{tol}^{1/(p + 1)}$. For BDF2 the factor 100 in the tolerance predicts $100^{1/3} = 4.6$ times more steps, and the count rises by $4.4$. For Radau IIA it predicts $100^{1/6} = 2.2$, and the count rises by $1.5$. With so few steps, the start and the limits of the controller on the growth of $h$ decide a large part of them.
:::

::: hint exr:stf-explicit-bound
$R$ is a polynomial of degree at most $s$ with $R(0) = 1$ and $R'(0) = 1$. Put $P(t) = R(\frac{1}{2} \beta (t - 1))$, so that $\lvert P \rvert \le 1$ on $[-1, 1]$ and $P'(1) = \frac{1}{2} \beta$. The inequality of A. A. Markov says $\lvert P'(t) \rvert \le s^{2} \max_{[-1, 1]} \lvert P \rvert$ on $[-1, 1]$. For the polynomial $T_s(1 + z/s^{2})$ use $T_s(1) = 1$ and $T_s'(1) = s^{2}$.
:::

::: hint exr:stf-pade
$N$ and $D$ in @eq:stf-mnd have degree at most $s$, and @thm:stf-collocation-order gives $R(z) - e^{z} = O(z^{s + r + 1})$. A Padé approximation with the degrees $k$ and $j$ is the unique rational function with these degrees that agrees with $e^{z}$ up to $z^{k + j}$. For Gauss $r = s$. For Radau IIA $M(1) = 0$, so $N$ has degree at most $s - 1$, and $r = s - 1$.
:::

::: hint exr:stf-barrier-two
The family follows from $C_0 = \dots = C_3 = 0$ with $\alpha_2 = 1$. It is zero-stable for $-1 \le a < 1$. Put $\zeta = (w + 1)/(w - 1)$ as in Step 3 and $b = (1 + a)/(1 - a) \ge 0$. A short computation gives
$$ Q(w) = \frac{\sigma}{\rho} = \frac{w}{2} - \frac{1}{6 (w + b)} . $$
For small real $w > 0$, $Q(w) < 0$. That contradicts Step 1.
:::

::: hint exr:stf-bdf3-angle
For BDF$k$, $\rho(\zeta)/\sigma(\zeta) = \sum_{j = 1}^{k} \frac{1}{j} (1 - \zeta^{-1})^{j}$. Evaluate $z(\theta)$ on a fine grid of $\theta \in (0, \pi]$, keep the points with $\operatorname{Re} z < 0$, which occur for $\theta < 1.318$, and take the smallest $\lvert \arg(-z) \rvert$. You should find $\alpha = 86.03°$ at $\theta \approx 53.8°$, where $z \approx -0.076 + 1.097 i$.
:::

::: hint exr:stf-dahlquist
Both proofs start from the sign of $\operatorname{Re} (\sigma/\rho)$ outside the unit circle. Look for the step that plays the role of the maximum principle in Step 5, and for the way the poles on the circle are treated.
:::

::: hint exr:stf-order-stars
For $R(z) = 1/(1 - z + \frac{1}{2} z^{2} - \frac{1}{6} z^{3})$ the order is 3, so 8 arms meet at 0. On the imaginary axis $\lvert 1/R(i y) \rvert^{2} = 1 - \frac{1}{12} y^{4} + \frac{1}{36} y^{6}$, which is less than 1 near $y^{2} = 2$. So $A_{+}$ meets the imaginary axis there. Compare this with the count of arms against the three poles.
:::
