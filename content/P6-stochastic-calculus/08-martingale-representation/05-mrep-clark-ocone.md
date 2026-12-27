---
title: "The formula of Clark and Ocone"
---

@thm:mrep-ito proves that an integrand exists but does not name it. In Section 8.1 the integrand of $B_1^3$ was $3 (B_s^2 + 1 - s)$, the conditional mean at the time $s$ of $3 B_1^2$, which is the derivative of $B_1^3$ in its end point. This section makes that observation a theorem, for functionals of finitely many values of the path.

::: definition def:mrep-malliavin (Malliavin derivative)
A cylindrical variable is $F = f(B_{t_1}, \dots, B_{t_n})$ with times $0 < t_1 < \dots < t_n \le T$ and $f \in C^1(\mathbb{R}^n)$ with $\lvert f(x) \rvert + \lvert \nabla f(x) \rvert \le C e^{C \lvert x \rvert}$ for a constant $C$. Its **Malliavin derivative** is the process
$$ D_t F = \sum_{i=1}^n \partial_i f(B_{t_1}, \dots, B_{t_n}) \, \mathbf{1}_{[0, t_i]}(t) \qquad (0 \le t \le T) . $$ {#eq:mrep-malliavin}
:::

The derivative does not depend on the way $F$ is written. If $F = g(B_{s_1}, \dots, B_{s_p})$ too, write both as functions of the values at the union $u_1 < \dots < u_q$ of the two sets of times. The vector $(B_{u_1}, \dots, B_{u_q})$ is an invertible linear image of independent normal increments of positive variance, so it has a positive density on $\mathbb{R}^q$. Two continuous functions that agree almost surely at it agree everywhere, since they would otherwise differ on an open set of positive probability. So the two functions of $(B_{u_1}, \dots, B_{u_q})$ are equal, they have the same gradient, and each form of @eq:mrep-malliavin is the sum of $\partial_l \hat f \, \mathbf{1}_{[0, u_l]}(t)$ for this common function $\hat f$. The times are positive because $B_0 = 0$ has no density.

The derivative is the response of $F$ to a kick of the path. Raise the path by $\varepsilon$ from the time $t$ on, that is, replace $B_s$ by $B_s + \varepsilon \mathbf{1}_{\{s \ge t\}}$. Then $B_{t_i}$ moves by $\varepsilon$ exactly when $t \le t_i$, so $F$ changes by $\varepsilon D_t F + o(\varepsilon)$. For $F = B_1^3$ the derivative is $D_t F = 3 B_1^2$ for every $t \le 1$. It is not adapted: at the time $t$ nobody knows $B_1$. The integrand has to be adapted, and the best adapted guess is the conditional mean.

::: theorem thm:mrep-clark-ocone (The formula of Clark and Ocone)
Let $F$ be a cylindrical variable. The process $\mathbb{E}[D_t F \mid \mathcal{F}_t]$ has a version in $L^2(B^T)$, and
$$ F = \mathbb{E} F + \int_0^T \mathbb{E}[D_t F \mid \mathcal{F}_t] \, dB_t . $$ {#eq:mrep-clark-ocone}
:::

This is the **Clark-Ocone formula**. With @thm:mrep-ito it says that the integrand of @eq:mrep-ito is $H_t = \mathbb{E}[D_t F \mid \mathcal{F}_t]$.

::: proof
The growth bound gives $\mathbb{E} e^{p C \lvert Y \rvert} < \infty$ for every $p$ and every Gaussian vector $Y$, so $F$ and $D_t F$ lie in every $L^p$, with a bound that does not depend on $t$.

Step 1: $f \in C^2$, with $\lvert f \rvert + \lvert \nabla f \rvert + \lvert \nabla^2 f \rvert \le C e^{C \lvert x \rvert}$. We use induction on $n$, and let $t_0 = 0$.

Write $x = (x', x_n)$ with $x' \in \mathbb{R}^{n-1}$, let $\sigma = \sqrt{t_n - t}$, and let
$$ v(t, x', x_n) = \int_{\mathbb{R}} f(x', x_n + \sigma y) \, \varphi(y) \, dy = \int_{\mathbb{R}} f(x', z) \, \frac{1}{\sigma} \varphi \Big( \frac{z - x_n}{\sigma} \Big) \, dz \qquad (t < t_n) . $$
The growth of $f$ makes the derivatives under the integral dominated by $C' e^{C' \lvert x \rvert + C' \lvert y \rvert} \varphi(y)$ on compact sets of $(t, x)$, so by @thm:mct-parameter-derivative $v$ is $C^{1, 2}$ on $(-\infty, t_n) \times \mathbb{R}^n$. The second form puts the derivatives in $t$ and $x_n$ on the Gaussian kernel, which solves the backward heat equation, so $\partial_t v + \frac12 \partial_{x_n x_n} v = 0$. The first form gives $\partial_i v(t, x) = \int \partial_i f(x', x_n + \sigma y) \varphi(y) \, dy$, the same for the second derivatives, and so $v$ and its first and second derivatives in $x$ grow at most like $e^{C' \lvert x \rvert}$. For $t \in [t_{n-1}, t_n)$, $B_{t_n} = B_t + (B_{t_n} - B_t)$ with an increment independent of $\mathcal{F}_t$ of the law $N(0, \sigma^2)$, so
$$ \mathbb{E}[F \mid \mathcal{F}_t] = v(t, X_t) , \qquad \mathbb{E}[\partial_n f(B_{t_1}, \dots, B_{t_n}) \mid \mathcal{F}_t] = \partial_n v(t, X_t) , $$
where $X_r = (B_{r \wedge t_1}, \dots, B_{r \wedge t_{n-1}}, B_r)$.

On $[t_{n-1}, t]$ the first $n - 1$ coordinates of $X$ are constant and the last is $B$. Itô's formula with time (@cor:itof-time) and the heat equation leave
$$ v(t, X_t) = v(t_{n-1}, X_{t_{n-1}}) + \int_{t_{n-1}}^t \partial_n v(r, X_r) \, dB_r \qquad (t_{n-1} \le t < t_n) . $$
For $r \in (t_{n-1}, t_n]$ only the last term of @eq:mrep-malliavin is present, so $\partial_n v(r, X_r) = \mathbb{E}[D_r F \mid \mathcal{F}_r]$, a continuous adapted process with $\mathbb{E} (\partial_n v(r, X_r))^2 \le \mathbb{E} (\partial_n f)^2$. Let $t \uparrow t_n$. The integrals converge in $L^2$ by the isometry. Since $v(t, \cdot) \to f$ locally uniformly and $\lvert v(t, X_t) \rvert \le C' e^{C' \sup_{r \le T} \lvert B_r \rvert}$, which lies in $L^2$ by @prop:ctm-doob, the left side converges to $F$ in $L^2$ by dominated convergence. So
$$ F = G + \int_{t_{n-1}}^{t_n} \mathbb{E}[D_r F \mid \mathcal{F}_r] \, dB_r , \qquad G = \mathbb{E}[F \mid \mathcal{F}_{t_{n-1}}] = g(B_{t_1}, \dots, B_{t_{n-1}}) , $$
with $g(x_1, \dots, x_{n-1}) = v(t_{n-1}, x_1, \dots, x_{n-1}, x_{n-1})$. If $n = 1$, $G = v(0, 0) = \mathbb{E} F$, and @eq:mrep-clark-ocone holds, since $D_r F = 0$ for $r > t_1$.

Let $n \ge 2$. The function $g$ is $C^2$ with the growth bound of Step 1, so $G$ is a cylindrical variable of $n - 1$ times, and the chain rule gives $\partial_i g = \partial_i v$ for $i < n - 1$ and $\partial_{n-1} g = \partial_{n-1} v + \partial_n v$, at the point $(t_{n-1}, x', x_{n-1})$. For $r \le t_{n-1}$ the indicators $\mathbf{1}_{[0, t_{n-1}]}(r)$ and $\mathbf{1}_{[0, t_n]}(r)$ are both $1$, so
$$ D_r G = \sum_{i < n} \partial_i g \, \mathbf{1}_{[0, t_i]}(r) = \mathbb{E} \Big[ \sum_{i \le n} \partial_i f \, \mathbf{1}_{[0, t_i]}(r) \, \Big| \, \mathcal{F}_{t_{n-1}} \Big] = \mathbb{E}[D_r F \mid \mathcal{F}_{t_{n-1}}] . $$
By the hypothesis for $n - 1$ times, $G = \mathbb{E} G + \int_0^{t_{n-1}} \mathbb{E}[D_r G \mid \mathcal{F}_r] \, dB_r$, and the tower property turns $\mathbb{E}[D_r G \mid \mathcal{F}_r]$ into $\mathbb{E}[D_r F \mid \mathcal{F}_r]$. With $\mathbb{E} G = \mathbb{E} F$ and $D_r F = 0$ for $r > t_n$, this is @eq:mrep-clark-ocone. The version built on each $[t_{k-1}, t_k)$ is continuous and adapted there, so it is progressive, and its mean square is bounded, so it lies in $L^2(B^T)$.

Step 2: $f \in C^1$. Let $\rho$ be a smooth probability density on the unit ball of $\mathbb{R}^n$, $\rho_k(x) = k^n \rho(k x)$, and $f_k = f * \rho_k$. Each $f_k$ is smooth, its derivatives of order $2$ are $\nabla f * \nabla \rho_k$, and $f_k$ satisfies the bound of Step 1 with a constant that depends on $k$. The first derivatives are $\nabla f_k = \nabla f * \rho_k$, so $\lvert f_k \rvert + \lvert \nabla f_k \rvert \le C e^C e^{C \lvert x \rvert}$ for all $k$, and $f_k \to f$ and $\nabla f_k \to \nabla f$ locally uniformly. Let $F_k = f_k(B_{t_1}, \dots, B_{t_n})$. By dominated convergence, $F_k \to F$ in $L^2$, and $\mathbb{E} (D_t F_k - D_t F)^2 \to 0$ uniformly in $t$. Conditional expectation does not increase the norm of $L^2$, so the integrands of Step 1 for $F_k$ form a Cauchy sequence in $L^2(B^T)$. Its limit $K$ has $K_t = \mathbb{E}[D_t F \mid \mathcal{F}_t]$ almost surely for almost every $t$, and the isometry carries @eq:mrep-clark-ocone from $F_k$ to $F$.
:::

::: example ex:mrep-cube-clark-ocone (The cube once more)
For $F = B_1^3$, $D_t F = 3 B_1^2$, and as in Section 8.1, $\mathbb{E}[3 B_1^2 \mid \mathcal{F}_t] = 3 (B_t^2 + 1 - t)$. So @eq:mrep-clark-ocone is @eq:mrep-cube, now found without guessing a martingale. For $F = e^{B_1}$, $D_t F = e^{B_1}$ and $\mathbb{E}[e^{B_1} \mid \mathcal{F}_t] = e^{B_t + (1 - t)/2}$, the integrand of @ex:mrep-exp. The conditional mean can also be simulated: given $B_t = b$, $B_1 = b + \sqrt{1 - t} \, Z$ with $Z$ standard normal. With $20000$ samples from the seed $82$, the package gives

| $(t, b)$ | simulated | standard error | $3 (b^2 + 1 - t)$ |
| --- | --- | --- | --- |
| $(0, 0)$ | $3.0240$ | $0.0304$ | $3$ |
| $(0.5, 0.3)$ | $1.7587$ | $0.0173$ | $1.77$ |
| $(0.9, -1.1)$ | $3.9213$ | $0.0150$ | $3.93$ |

On the path of @ex:mrep-cube the derivative is the constant $3 B_1^2 = 3.9314$, while its conditional mean moves with the path and reaches it at $t = 1$ (@fig:mrep-malliavin).
:::

::: figure fig:mrep-malliavin {fig=p6-mrep-malliavin width=0.95 panels=2}
(a) On the path of @ex:mrep-cube, the derivative $D_t F = 3 B_1^2 = 3.9314$ of $F = B_1^3$, dashed, and its conditional mean $3 (B_t^2 + 1 - t)$, the integrand. The dots are simulated conditional means at $t = 0.1, \dots, 0.9$, with $2000$ inner samples each from the seed $82$. (b) The martingale $B_t^3 + 3 (1 - t) B_t$ and the left sums of the integrand, dashed, which end at $1.5335$ against $F = 1.5002$.
:::

::: algorithm alg:mrep-conditional (A conditional mean by simulation)
The function `Conditional` estimates $\mathbb{E}[g(B_1) \mid B_t = b]$ as the mean of $g(b + \sqrt{1 - t} \, Z)$ over $n$ standard normal $Z$, drawn in pairs, and returns the mean with its standard error. With $g = f'$ it is the integrand $\mathbb{E}[D_t F \mid \mathcal{F}_t]$ of $F = f(B_1)$.

```go file=examples/P6/representation/representation.go region=conditional
for k := 0; k < n; k += 2 {
    z, y := src.Normals()
    for _, x := range [2]float64{z, y} {
        v := g(b + r*x)
        s1 += v
        s2 += v * v
    }
}
```
:::

The cylindrical variables are dense in $L^2(\mathcal{F}_T)$, by @lem:mrep-dense and Step 3 of the proof of @thm:mrep-ito, since the exponentials are among them, but the derivative is not continuous in $L^2$, so the formula does not extend to all of $L^2(\mathcal{F}_T)$ by a limit alone. The operator $D$ is closable for the norm $(\mathbb{E} F^2 + \mathbb{E} \int_0^T (D_t F)^2 \, dt)^{1/2}$, and @eq:mrep-clark-ocone holds on the closure $\mathbb{D}^{1,2}$ of the cylindrical variables. On the chaoses, $D_t I_n(f) = n I_{n-1}(f(\cdot, t))$ for symmetric $f$, and $F = \sum_n I_n(f_n)$ lies in $\mathbb{D}^{1,2}$ exactly when $\sum_n n \cdot n! \lVert f_n \rVert^2 < \infty$ [@nualart2006, Sections 1.2 and 1.3; @ocone1984]. We state these facts and do not prove them.

The indicator $F = \mathbf{1}_{\{B_1 > 0\}}$ of @ex:mrep-digital is not in $\mathbb{D}^{1,2}$; no indicator of an event of probability strictly between $0$ and $1$ is [@nualart2006, Section 1.2]. Formally, $D_t F = \delta_0(B_1)$, the point mass at $0$ evaluated at $B_1$, and $\mathbb{E}[\delta_0(B_1) \mid \mathcal{F}_t]$ is the density of $N(B_t, 1 - t)$ at $0$, which is $\varphi(B_t/\sqrt{1 - t})/\sqrt{1 - t}$. This is the integrand of @eq:mrep-digital. The integrand of the representation exists for every $F$, and the formula of Clark and Ocone survives as a recipe even where the derivative does not exist as a function. Clark first proved a formula of this kind for functionals that are differentiable along the paths [@clark1970].

::: check chk:mrep-clark-ocone
1. Find $D_t F$ and the integrand of @eq:mrep-clark-ocone for $F = \sin(B_{1/2}) + B_1^2$.
2. The derivative $D_t B_1^3 = 3 B_1^2$ is not adapted. What goes wrong if one writes $\int_0^1 3 B_1^2 \, dB_t$ in place of the integral in @eq:mrep-clark-ocone?
:::
