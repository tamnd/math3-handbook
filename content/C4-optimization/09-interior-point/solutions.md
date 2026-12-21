---
title: Solutions
---

## Check yourself

::: answer chk:ipm-penalty
The condition $2x + \nu = 0$ at $x = 1$ gives $\nu^* = -2$. For $x < 1$ the function $x^2 + \rho (1 - x)$ has the derivative $2x - \rho$. For $\rho = 1$ it vanishes at $x = \frac12$, which is the minimizer, and it is not feasible. For $\rho = 3$ the subdifferential at $x = 1$ is $2 + [-3, 3] = [-1, 5]$, which contains $0$, so $x = 1$ is the minimizer. The threshold of @prop:ipm-exact-penalty is $\lvert \nu^* \rvert = 2$, and $1 < 2 < 3$.
:::

::: answer chk:ipm-augmented
The condition $2x + \nu + \rho (x - 1) = 0$ gives $x = (\rho - \nu)/(2 + \rho)$, so $h = x - 1 = -(\nu + 2)/(2 + \rho)$. Then $\nu_{k+1} + 2 = (\nu_k + 2)\big(1 - \rho/(2 + \rho)\big) = (\nu_k + 2)/(1 + \rho/2)$. For $\rho = 2$ the error $2 \cdot 2^{-k}$ is below $10^{-6}$ when $2^{k-1} > 10^6$, that is after $21$ rounds.
:::

::: answer chk:ipm-barrier
The problem separates. In each coordinate, $t x - \log(1 - x) - \log(1 + x)$ has the derivative $t + 1/(1 - x) - 1/(1 + x)$, which vanishes when $t(1 - x^2) + 2x = 0$. The root in $(-1, 1)$ is $x = (1 - \sqrt{1 + t^2})/t$, and $x^*(t)$ has this value in both coordinates. At $t = 1$ it is $1 - \sqrt 2 \approx -0.414$, so $f(x^*(1)) = 2 - 2\sqrt 2 \approx -0.828$. With $p^* = -2$ the gap is $1.172 \le 4$. For large $t$, $\sqrt{1 + t^2} = t + 1/(2t) + O(t^{-3})$, so $x = -1 + 1/t + O(t^{-2})$.
:::

::: answer chk:ipm-self-concordance
Here $f'' = 1/x^2 + 1/(1 - x)^2$ and $f''' = -2/x^3 + 2/(1 - x)^3$. At $x = \frac14$, $f'' = 16 + \frac{16}{9} = \frac{160}{9} \approx 17.78$ and $\lvert f''' \rvert = 128 - \frac{128}{27} \approx 123.3$, while $2 f''^{3/2} \approx 149.9$. The interval is $\lvert y - \frac14 \rvert < 3/\sqrt{160} \approx 0.237$, that is $(0.013, 0.487)$, which lies in $(0, 1)$.
:::

::: answer chk:ipm-path-following
The start is feasible: $x_1 + x_2 = 1$ and $A^{\mathsf T} y + s = (-1 + 2, -1 + 3) = c$. The products are $(1, \frac32)$, so $\mu = \frac54$ and $\lVert XSe - \mu e \rVert / \mu = \frac{\sqrt 2}{4} / \frac54 \approx 0.283 \le 0.4$. Here $\sigma = 1 - 0.4/\sqrt 2 \approx 0.717$ and $\mu_{10} = \frac54 \sigma^{10} \approx 0.045$. The equations are $x_1 + x_2 = 1$, $s_1 = 1 - y$, $s_2 = 2 - y$ and $x_1 (1 - y) = x_2 (2 - y) = \mu$. So $y < 1$ solves $\mu/(1 - y) + \mu/(2 - y) = 1$, and as $\mu \to 0$ the point goes to $x = (1, 0)$, $y = 1$.
:::

::: answer chk:ipm-primal-dual
Here $r_p = 1 - 2 = -1$, $r_d = (1, 2) - (1, 1) = (0, 1)$ and $\mu = 1$. With $x = s = e$ the third row reads $\Delta x_j + \Delta s_j = -1$, and the second row gives $\Delta s = (-\Delta y, 1 - \Delta y)$. So $\Delta x = (-1 + \Delta y, -2 + \Delta y)$, and $\Delta x_1 + \Delta x_2 = -1$ gives $\Delta y = 1$, $\Delta x = (0, -1)$ and $\Delta s = (-1, 0)$. The full step gives $x = (1, 0)$, $y = 1$, $s = (0, 1)$, which is feasible for both problems with $\langle x, s \rangle = 0$, so it is optimal. Thus $\mu_a = 0$ and $\sigma = 0$. The term $\Delta X^a \Delta S^a e$ is $0$, so the corrector step equals the affine step. Step 7 stops at $0.99$ of the way, at $x = (1, 0.01)$, $s = (0.01, 1)$ and $y = 0.99$, with $\mu = 0.01$ and $r_p = -0.01$.
:::

::: answer chk:ipm-conic
The matrix has the eigenvalues $t + 1$ and $t - 1$, so it is positive semidefinite exactly when $t \ge 1$, and the least $t$ is $1 = \lambda_{\max}(A)$. The matrix $X = \frac12 \left[\begin{smallmatrix} 1 & 1 \\ 1 & 1 \end{smallmatrix}\right] = v v^{\mathsf T}$ with $v = (1, 1)/\sqrt 2$ has $\operatorname{tr} X = 1$ and $\operatorname{tr}(AX) = 1$. For each feasible $t$, $t - \operatorname{tr}(AX) = \operatorname{tr}\big((tI - A) X\big) \ge 0$, so $t \ge 1$, and $X$ certifies the value.
:::

::: answer chk:ipm-link-c3
Here $D = \operatorname{diag}(\frac14, \frac16)$, $A D A^{\mathsf T} = \frac{5}{12}$, $r_c = \mu e - XSe = (\frac14, -\frac14)$, and the right side is $-A S^{-1} r_c = -(\frac18 - \frac1{12}) = -\frac1{24}$. So $\Delta y = -\frac1{10}$, $\Delta s = -A^{\mathsf T} \Delta y = (0.1, 0.1)$ and $\Delta x = S^{-1}(r_c - X \Delta s) = (0.1, -0.1)$. The new point $x = (0.6, 0.4)$, $s = (2.1, 3.1)$ has the products $(1.26, 1.24)$, so $\mu$ stays $1.25$ and the proximity falls from $0.283$ to $0.011$.
:::

## Exercises

::: solution exr:ipm-penalty-numbers
$P_\rho(x) = x^2 + \frac\rho2 (x - 1)^2$ has the derivative $2x + \rho(x - 1)$, so $x_\rho = \rho/(2 + \rho)$: $\frac13$ for $\rho = 1$ and $\frac{50}{51} \approx 0.980$ for $\rho = 100$. The estimate $\rho (x_\rho - 1) = -2\rho/(2 + \rho)$ tends to $\nu^* = -2$. Since $1 - x_\rho = 2/(2 + \rho)$, the error is below $10^{-6}$ for $\rho > 2 \cdot 10^6 - 2$.
:::

::: solution exr:ipm-central-path-interval
Multiply $t - 1/x + 1/(1 - x) = 0$ by $x(1 - x)$ to get $t x^2 - (t + 2) x + 1 = 0$. The product of the roots is $1/t$ and their sum $1 + 2/t$, so one root lies in $(0, 1)$ and the other above $1$, and $x^*(t)$ is the smaller one. At $t = 2$, $x^*(2) = (4 - \sqrt 8)/4 = 1 - \frac{\sqrt 2}{2} \approx 0.293$. With $g_1 = -x$ and $g_2 = x - 1$, $\lambda_1 = 1/(2 x^*) = 1 + \frac{\sqrt 2}{2}$ and $\lambda_2 = 1/(2(1 - x^*)) = \frac{\sqrt 2}{2}$. The dual function is $q(\lambda) = \inf_x \big( (1 - \lambda_1 + \lambda_2) x - \lambda_2 \big)$, which is $-\lambda_2$ since $1 - \lambda_1 + \lambda_2 = 0$. So $q = -\frac{\sqrt 2}{2} = x^*(2) - 1 = f(x^*(2)) - 2/t$.
:::

::: solution exr:ipm-triangle-barrier
The gradient of $-\log x - \log y - \log(1 - x - y)$ vanishes when $1/x = 1/y = 1/(1 - x - y)$, so the centre is $(\frac13, \frac13)$. All slacks are $\frac13$, and @prop:ipm-barrier-convex gives $\nabla^2 \varphi = 9 \big( e_1 e_1^{\mathsf T} + e_2 e_2^{\mathsf T} + (1, 1)(1, 1)^{\mathsf T} \big) = \left[\begin{smallmatrix} 18 & 9 \\ 9 & 18 \end{smallmatrix}\right]$. Its eigenvalues are $27$ along $(1, 1)$ and $9$ along $(1, -1)$, so the ellipse has the half axes $1/\sqrt{27} \approx 0.19$ and $\frac13$ in these directions.
:::

::: solution exr:ipm-penalty-multiplier-limit
The solution is $(-1, -1)$, and $(1, 1) + \nu (2x_1, 2x_2) = 0$ there gives $\nu^* = \frac12$. With $h = x_1^2 + x_2^2 - 2$, the gradient of $P_\rho$ is $(1, 1) + 2\rho h \, (x_1, x_2)$. So $h \ne 0$ at a stationary point, and $x_1 = x_2 = u = -1/(2\rho h)$. Then $h = 2u^2 - 2$, which gives $1 + 4\rho u (u^2 - 1) = 0$, and $\rho h = -1/(2u)$. As $\rho \to \infty$, $u(u^2 - 1) = -1/(4\rho) \to 0$, so the root near $-1$ tends to $-1$, and $\rho h \to \frac12 = \nu^*$.
:::

::: solution exr:ipm-multipliers-error
From $Q x^* + \nu^* a = 0$ and $\langle a, x^* \rangle = 1$ we get $x^* = -\nu^* Q^{-1} a$ and $\nu^* = -1/\beta$. The minimizer of $L_\rho(\cdot, \nu)$ has $Qx + (\nu + \rho h) a = 0$, so $h = \langle a, x \rangle - 1 = -(\nu + \rho h)\beta - 1$, and $h = -(1 + \nu \beta)/(1 + \rho \beta)$. Then
$$ \nu_+ - \nu^* = \nu + \frac1\beta - \frac{\rho (1 + \nu \beta)}{1 + \rho \beta} = \frac{1 + \nu \beta}{\beta (1 + \rho \beta)} = \frac{\nu - \nu^*}{1 + \rho \beta} . $$
In the example of @sec:ipm-augmented, $Q = 2I$ and $a = (1, 1)$, so $\beta = 1$, $\nu^* = -1$ and the factor is $1/(1 + \rho)$.
:::

::: solution exr:ipm-log-self-concordant
For $-\log x$, $\phi'' = 1/x^2$ and $\lvert \phi''' \rvert = 2/x^3 = 2 \phi''^{3/2}$. For $e^x$, $\phi''' / \phi''^{3/2} = e^{-x/2}$, which exceeds $2$ for $x < -2 \log 2$. For $f(x) = x \log x - \log x$, $f'' = 1/x + 1/x^2$ and $f''' = -1/x^2 - 2/x^3$. With $u = 1/x > 0$ the condition reads $u^2 (1 + 2u) \le 2 \big( u (1 + u) \big)^{3/2}$. Square it and divide by $u^3$: $u (1 + 2u)^2 \le 4 (1 + u)^3$, that is $0 \le 4 + 11u + 8u^2$, which holds.
:::

::: solution exr:ipm-logdet-self-concordant
$X + sV = X^{1/2} (I + s M) X^{1/2}$ with $M = X^{-1/2} V X^{-1/2}$, so $\det(X + sV) = \det X \prod_i (1 + s \mu_i)$, and $X + sV$ is positive definite exactly when all $1 + s \mu_i > 0$. On this interval $-\log \det(X + sV)$ is a constant plus a sum of the functions $-\log(1 + s \mu_i)$. Each of them is $-\log$ after an affine substitution, so it is convex and self-concordant, and so is the sum by @prop:ipm-self-concordant-calculus. Since this holds on every line, $-\log \det$ is convex and self-concordant.
:::

::: solution exr:ipm-lp-path-gap
Here $\nabla \varphi(x) = \sum_i a_i / s_i$, so the condition $t c + \nabla \varphi(x^*(t)) = 0$ is $c + A^{\mathsf T} \lambda = 0$ with $\lambda_i = 1/(t s_i) > 0$. The dual function is $q(\lambda) = \inf_x \big( \langle c + A^{\mathsf T} \lambda, x \rangle - \langle b, \lambda \rangle \big)$, which is $-\langle b, \lambda \rangle$ when $c + A^{\mathsf T} \lambda = 0$ and $-\infty$ otherwise. So $\lambda$ is dual feasible, and the gap is $\langle c, x \rangle + \langle b, \lambda \rangle = \langle \lambda, b - Ax \rangle = \sum_i \lambda_i s_i = m/t$.
:::

::: solution exr:ipm-lambda-max-dual
Take $m = 1$, $y = t$, $b = -1$, $C = -A$ and $A_1 = -I$. Then @eq:ipm-sdp-dual is "maximize $-t$ subject to $tI - A \succeq 0$", and @eq:ipm-sdp is "minimize $-\operatorname{tr}(AX)$ subject to $\operatorname{tr} X = 1$, $X \succeq 0$". The condition $tI - A \succeq 0$ means $t \ge \lambda_{\max}$, so the first value is $-\lambda_{\max}$. Write $X = \sum_k \mu_k v_k v_k^{\mathsf T}$ with $\mu_k \ge 0$ and $\sum_k \mu_k = 1$. Then $\operatorname{tr}(AX) = \sum_k \mu_k v_k^{\mathsf T} A v_k \le \lambda_{\max}$, with equality for $X = v v^{\mathsf T}$ and a unit eigenvector $v$ of $\lambda_{\max}$. So both values are $\lambda_{\max}$, up to the sign of the formulation.
:::

::: solution exr:ipm-penalty-convergence-proof
The minimality of $x_k$ and of $x_{k+1}$ gives $a_k + \rho_k b_k \le a_{k+1} + \rho_k b_{k+1}$ and $a_{k+1} + \rho_{k+1} b_{k+1} \le a_k + \rho_{k+1} b_k$. The sum is $(\rho_{k+1} - \rho_k)(b_{k+1} - b_k) \le 0$, so $b_{k+1} \le b_k$. The first inequality then gives $a_{k+1} - a_k \ge \rho_k (b_k - b_{k+1}) \ge 0$. Also $P_{\rho_{k+1}}(x_{k+1}) \ge P_{\rho_k}(x_{k+1}) \ge P_{\rho_k}(x_k)$, and $f(x_k) \le P_{\rho_k}(x_k) \le P_{\rho_k}(x^*) = f(x^*)$. This is part 1. For part 2 let $x_k \to \bar x$ along a subsequence. Then $\rho_k b_k \le f(x^*) - a_k \le f(x^*) - a_0$, so $b_k \to 0$ and $h(\bar x) = 0$ by continuity. Also $f(\bar x) = \lim a_k \le f(x^*)$, so the feasible point $\bar x$ is a global minimizer.
:::

::: solution exr:ipm-central-path-gap-proof
As in the proof of @prop:ipm-relaxed-kkt, $x = x^*(t)$ minimizes the convex $t f + \varphi$ on $\{ Ax = b \}$ exactly when $t \nabla f(x) + \nabla \varphi(x) = -A^{\mathsf T} w$ for some $w$. Divide by $t$ and use the gradient of @prop:ipm-barrier-convex: $\nabla f + \sum_i \lambda_i^*(t) \nabla g_i + A^{\mathsf T} \nu = 0$ with $\nu = w/t$. The Lagrange function $f + \sum_i \lambda_i^*(t) g_i + \langle \nu, Ax - b \rangle$ is convex in $x$, since $\lambda^*(t) > 0$, and its gradient vanishes at $x^*(t)$. So $x^*(t)$ minimizes it, and $q(\lambda^*(t), \nu) = f(x^*(t)) + \sum_i \lambda_i^*(t) g_i(x^*(t)) = f(x^*(t)) - m/t$, since $Ax^*(t) = b$ and each term $\lambda_i^* g_i$ is $-1/t$. Weak duality gives $q \le p^*$.
:::

::: solution exr:ipm-newton-stays-near-proof
The lemma: let $P = \{ j : u_j v_j \ge 0 \}$ and let $M$ be the other indices. Since $\langle u, v \rangle \ge 0$, $\sum_M \lvert u_j v_j \rvert \le \sum_P u_j v_j$. So
$$ \lVert UVe \rVert^2 \le \Big( \sum_P u_j v_j \Big)^2 + \Big( \sum_M \lvert u_j v_j \rvert \Big)^2 \le 2 \Big( \sum_P u_j v_j \Big)^2 \le 2 \Big( \frac14 \sum_P (u_j + v_j)^2 \Big)^2 \le \frac18 \lVert u + v \rVert^4 . $$
The proposition: $A \Delta x = 0$ and $\Delta s = -A^{\mathsf T} \Delta y$ give $\langle \Delta x, \Delta s \rangle = -\langle A \Delta x, \Delta y \rangle = 0$. Multiply the third row $S \Delta x + X \Delta s = r_c$ by $(XS)^{-1/2}$: $u + v = (XS)^{-1/2} r_c$ with $u = D^{-1/2} \Delta x$ and $v = D^{1/2} \Delta s$. Here $\langle u, v \rangle = 0$ and $u_j v_j = \Delta x_j \Delta s_j$. So $\lVert \Delta X \Delta S e \rVert \le 2^{-3/2} \lVert (XS)^{-1/2} r_c \rVert^2 \le 2^{-3/2} \lVert r_c \rVert^2 / \min_j x_j s_j$. Now $r_c = -(XSe - \mu e) - (1 - \sigma) \mu e$, the two parts are orthogonal since $\langle e, XSe \rangle = n \mu$, and $\lVert r_c \rVert^2 \le (\theta^2 + n (1 - \sigma)^2) \mu^2$. Finally $x_j s_j \ge \mu - \lVert XSe - \mu e \rVert \ge (1 - \theta) \mu$.
:::

::: solution exr:ipm-short-step-proof
Let the point lie in $\mathcal{N}_2(0.4)$. The rows with $r_p = 0$ and $r_d = 0$ keep $Ax = b$ and $A^{\mathsf T} y + s = c$ for every step length. For the step $\alpha \Delta$,
$$ x_j(\alpha) s_j(\alpha) = (1 - \alpha) x_j s_j + \alpha \sigma \mu + \alpha^2 \Delta x_j \Delta s_j . $$
At $\alpha = 1$ the sum over $j$ is $n \sigma \mu$, since $\langle \Delta x, \Delta s \rangle = 0$, so $\mu_+ = \sigma \mu$ and $X_+ S_+ e - \mu_+ e = \Delta X \Delta S e$. With $\theta = 0.4$ and $n(1 - \sigma)^2 = 0.16$, @prop:ipm-newton-stays-near gives $\lVert \Delta X \Delta S e \rVert \le 0.32 \mu / (2^{3/2} \cdot 0.6) \le 0.1886 \mu$. Since $\sigma \ge 0.6$, this is at most $0.24 \mu \le \theta \mu_+$. For $\alpha \in [0, 1]$ the formula gives $x_j(\alpha) s_j(\alpha) \ge (1 - \alpha) 0.6 \mu + 0.6 \alpha \mu - 0.1886 \mu > 0$. So no component of $x(\alpha)$ or $s(\alpha)$ reaches $0$, and by continuity $x_+ > 0$ and $s_+ > 0$. By induction every iterate lies in $\mathcal{N}_2(0.4)$ and $\mu_k = \sigma^k \mu_0$. Finally $\log \sigma < -0.4/\sqrt n$, so $\mu_k < \mu_0 e^{-0.4 k/\sqrt n} \le \varepsilon$ for $k \ge 2.5 \sqrt n \log(\mu_0/\varepsilon)$.
:::

::: solution exr:ipm-frisch
1. Dividing by $\mu$ does not change the maximizer, and maximizing $\frac1\mu \langle c, x \rangle - \varphi(x)$ is minimizing $t \langle -c, x \rangle + \varphi(x)$ with $t = 1/\mu$. 2. At $x^*(t) \approx 1/t$ the second derivative $1/x^2 + 1/(1 - x)^2$ is about $t^2$. A gradient step needs a length of order $1/t^2$, or it overshoots the minimizer, and the right length changes along the path. Newton's method divides by the second derivative, and it is affine invariant (@prop:qnwt-affine-invariance), so the step length $1$ works near each point of the path. 3. One plausible answer: in 1955 each step cost the solution of a linear system by hand or on an early computer. Also, there was no rule for the step lengths and for the speed at which $\mu$ may fall. The theory of @sec:ipm-self-concordance and @sec:ipm-path-following gives such rules with bounds, and the sparse Cholesky factorization of the Link section makes each step cheap.
:::

::: solution exr:ipm-fiacco-mccormick
1. On $(-\infty, 0)$ the function $u \mapsto -1/u$ has the derivatives $1/u^2 > 0$ and $-2/u^3 > 0$, so it is convex and increasing, and each $-1/g_i$ is convex by @prop:cvxf-composition. 2. Here $B(x) = 1/x + 1/(1 - x)$, and $x_r$ solves $1 - r/x^2 + r/(1 - x)^2 = 0$. So $x_r^2 = r / \big( 1 + r/(1 - x_r)^2 \big)$. For small $r$ the root is small, so $x_r^2 = r (1 + O(r))$ and $x_r \approx \sqrt r$. The minimizer of $x + r \varphi$ is $x^*(1/r) \approx r$. 3. The gradient of $-1/g_i$ is $\nabla g_i / g_i^2$, so the stationarity of $f + rB$ is $\nabla f + \sum_i \lambda_i \nabla g_i = 0$ with $\lambda_i = r / g_i^2 > 0$. As in @thm:ipm-central-path-gap, $\lambda$ is dual feasible and the gap is $-\sum_i \lambda_i g_i = r B(x_r)$. In the example this is about $r/\sqrt r = \sqrt r$, and in general it is not known in advance. The logarithm gives the gap $m r$ exactly, linear in $r$ and independent of the problem.
:::

::: solution exr:ipm-diet-compute
From $x = s = e$ the method takes $6$ steps. The values of $\mu$ are those of @sec:ipm-primal-dual. The residuals $\lVert r_p \rVert$ and $\lVert r_d \rVert$ are $4.12$ and $2.83$ at the start, about $0.29$ and $0.51$ after one step, and then fall with $\mu$. The parameter $\sigma$ is $7.8 \cdot 10^{-3}$ at the first step and below $10^{-6}$ later. The step lengths are $\alpha_p = 0.929$ and $\alpha_d = 0.821$ at the first step, $0.982$ and $0.987$ at the second, and $0.99$ from then on. From $x = s = 10e$ the method takes $8$ steps. With the factor $0.9$ it takes $10$ steps from $e$ and $12$ from $10e$, since $\mu$ falls by only about $10$ per step at the end. The short-step method from the central point with $\mu = 1$ takes $94$ steps (`TestShortStep`).
:::

::: solution exr:ipm-barrier-counts-compute
For the problem of `TestBarrierCounts`, with the centering stopped at $\frac12 \lambda^2 \le 10^{-5}$, the counts of centerings and Newton steps are:

| $\kappa$ | centerings | Newton steps |
| --- | --- | --- |
| $2$ | $28$ | $70$ |
| $10$ | $10$ | $61$ |
| $50$ | $6$ | $40$ |
| $100$ | $6$ | $48$ |

For $\kappa = 10$ the centerings take $4$, $10$, $8$, $7$, $7$ and then $5$ steps each, and for $\kappa = 100$ they take $4$, $11$, $12$, $7$, $7$ and $7$. The total is flat over a wide range of $\kappa$, and $\kappa = 50$ is best here. A large $\kappa$ saves centerings, and each centering costs a few more steps. The bound of @thm:ipm-self-concordant-newton allows $375$ steps for each unit of the initial gap of a centering, far more than any count in the table.
:::

::: solution exr:ipm-lean-neg-log
The negation of a strictly concave function is strictly convex, so `strictConcaveOn_log_Ioi.neg` proves it.
```lean
import Mathlib
theorem ipm_neg_log_strictConvex :
    StrictConvexOn ℝ (Set.Ioi 0) (fun x : ℝ => -Real.log x) := by
  exact strictConcaveOn_log_Ioi.neg
```
:::
