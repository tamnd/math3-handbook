---
title: "The scheme of Euler and Maruyama"
---

Most equations have no formula for their solution, and they are solved on a computer. The simplest scheme freezes both coefficients on each step of a grid, as Euler's method does for ordinary equations. In this section $b$ and $\sigma$ do not depend on $t$ and satisfy @eq:ssde-lipschitz, and $\xi \in L^2$ is $\mathcal{F}_0$-measurable.

::: definition def:ssde-euler-maruyama (The scheme of Euler and Maruyama)
Let $h > 0$ and $t_k = k h$. The **Euler-Maruyama scheme** with the step $h$ is $X^h_0 = \xi$ and
$$ X^h_{t_{k + 1}} = X^h_{t_k} + b(X^h_{t_k}) \, h + \sigma(X^h_{t_k}) (B_{t_{k + 1}} - B_{t_k}) . $$ {#eq:ssde-em}
Between the grid points it is interpolated by the continuous process
$$ X^h_t = \xi + \int_0^t b(X^h_{\eta(s)}) \, ds + \int_0^t \sigma(X^h_{\eta(s)}) \, dB_s , \qquad \eta(s) = h \lfloor s/h \rfloor . $$ {#eq:ssde-em-continuous}
:::

On $[t_k, t_{k + 1}]$ both integrands of @eq:ssde-em-continuous are constant, so the interpolation agrees with @eq:ssde-em at the grid points. Between them it moves like a Brownian motion with frozen coefficients. The scheme needs only the increments of $B$ over the steps, which are independent with the law $N(0, h I_m)$.

::: algorithm alg:ssde-euler (The scheme of Euler and Maruyama in d dimensions)
The slice `dB[k]` holds the $m$ increments of $B$ over the $k$-th step, and `out[k]` the value at $t_k$.

```go file=examples/P6/sde/sde.go region=euler
for k, w := range dB {
    x, y := out[k], make([]float64, d)
    drift, s := b(x), sigma(x)
    for i := range y {
        y[i] = x[i] + drift[i]*h // the drift frozen on the step
        for j := range w {
            y[i] += s[i][j] * w[j] // the noise frozen on the step
        }
    }
    out[k+1] = y
}
```
:::

::: theorem thm:ssde-euler (Strong order one half)
Let $b$ and $\sigma$ satisfy @eq:ssde-lipschitz and not depend on $t$, let $\xi \in L^2$, and let $X$ be the solution from $\xi$. For each $T > 0$ there is a constant $C$ such that for all $h \in (0, 1]$
$$ \mathbb{E} \sup_{t \le T} \lvert X_t - X^h_t \rvert^2 \le C h . $$ {#eq:ssde-strong-order}
:::

::: proof
Let $L = 2K^2 (T + 4)$, as in the proof of @thm:ssde-existence.

*Step 1: a bound for the scheme.* The function $g(t) = \mathbb{E} \sup_{u \le t} \lvert X^h_u \rvert^2$ is finite, by induction over the steps. The estimates of Step 1 of @thm:ssde-existence with the growth bound give $g(t) \le 3 \, \mathbb{E} \lvert \xi \rvert^2 + 3 L T + 3 L \int_0^t g(s) \, ds$, since $\mathbb{E} \lvert X^h_{\eta(s)} \rvert^2 \le g(s)$. By @lem:ssde-gronwall, $g(T) \le C_1$ with $C_1 = (3 \, \mathbb{E} \lvert \xi \rvert^2 + 3 L T) e^{3 L T}$, which does not depend on $h$.

*Step 2: the scheme moves little within a step.* For $s \le T$, $X^h_s - X^h_{\eta(s)} = b(X^h_{\eta(s)}) (s - \eta(s)) + \sigma(X^h_{\eta(s)}) (B_s - B_{\eta(s)})$. The increment $B_s - B_{\eta(s)}$ is independent of $\mathcal{F}_{\eta(s)}$ with the covariance $(s - \eta(s)) I_m$, so
$$ \mathbb{E} \lvert X^h_s - X^h_{\eta(s)} \rvert^2 \le 2 h^2 \, \mathbb{E} \lvert b(X^h_{\eta(s)}) \rvert^2 + 2 h \, \mathbb{E} \lvert \sigma(X^h_{\eta(s)}) \rvert^2 \le 8 K^2 (1 + C_1) h = C_2 h , $$
by $\lvert b(y) \rvert^2, \lvert \sigma(y) \rvert^2 \le 2K^2 (1 + \lvert y \rvert^2)$ and $h^2 \le h$.

*Step 3: Grönwall.* Let $e(t) = \mathbb{E} \sup_{u \le t} \lvert X_u - X^h_u \rvert^2$, which is finite. The difference $X - X^h$ is the sum of the integrals of $b(X_s) - b(X^h_{\eta(s)})$ and of $\sigma(X_s) - \sigma(X^h_{\eta(s)})$. As in @eq:ssde-contraction,
$$ e(t) \le L \int_0^t \mathbb{E} \lvert X_s - X^h_{\eta(s)} \rvert^2 \, ds \le 2L \int_0^t e(s) \, ds + 2 L T C_2 h , $$
by $\lvert X_s - X^h_{\eta(s)} \rvert^2 \le 2 \lvert X_s - X^h_s \rvert^2 + 2 \lvert X^h_s - X^h_{\eta(s)} \rvert^2$ and Step 2. @lem:ssde-gronwall gives @eq:ssde-strong-order with $C = 2 L T C_2 e^{2 L T}$.
:::

The order $\frac12$ comes from Step 2: within a step the path moves by about $\sqrt h$, the size of a Brownian increment. A better scheme must follow the noise inside a step. In dimension one, Itô's formula gives $\sigma(X_s) \approx \sigma(X_{t_k}) + \sigma'(X_{t_k}) \sigma(X_{t_k}) (B_s - B_{t_k})$, and the integral of the second term against $dB$ over a step is $\frac12 \sigma \sigma' ((\Delta B)^2 - h)$, since $\int_{t_k}^{t_{k + 1}} (B_s - B_{t_k}) \, dB_s = \frac12 ((\Delta B)^2 - h)$ by Itô's formula for $x^2$. Adding it gives the scheme of Milstein.

::: algorithm alg:ssde-milstein (The scheme of Milstein)
For one Brownian motion, $\sigma(x)$ is a vector of $\mathbb{R}^d$, and `dsig` is the derivative $(D\sigma)(x) \sigma(x)$ of $\sigma$ in the direction $\sigma$.

```go file=examples/P6/sde/sde.go region=milstein
for k, w := range dB {
    x, y := out[k], make([]float64, d)
    drift, s, c := b(x), sigma(x), dsig(x)
    for i := range y {
        y[i] = x[i] + drift[i]*h + s[i]*w + 0.5*c[i]*(w*w-h)
    }
    out[k+1] = y
}
```
:::

Two further facts are stated without proof. If $b$ and $\sigma$ have two bounded continuous derivatives, the scheme of Milstein has the strong order $1$: with $X^h$ the scheme of Milstein, the left side of @eq:ssde-strong-order is at most $C h^2$ [@milstein1974], [@kloedenplaten1992, Chapter 10]. For smooth $f$ whose derivatives grow at most polynomially and for smooth coefficients, the scheme of Euler and Maruyama has the weak order $1$: $\lvert \mathbb{E} f(X_T) - \mathbb{E} f(X^h_T) \rvert \le C h$ [@kloedenplaten1992, Chapter 14]. A mean is computed with a smaller error than a path.

::: example ex:ssde-em-gbm (The strong error for geometric Brownian motion)
Take @eq:ssde-gbm-equation with $\mu = 0.05$, $\sigma = 0.2$, $S_0 = 100$ and $T = 1$, whose exact solution is known. The function `GBMErrors` of `examples/P6/sde` estimates $(\mathbb{E} \lvert S_1 - S^h_1 \rvert^2)^{1/2}$ over $4000$ paths with the seed $5$. For each path it draws the increments on the grid with the step $2^{-10}$ and sums them over the coarser steps, so all the schemes of one path see the same Brownian motion. `EulerGBMError` computes the exact error of Euler and Maruyama from the product formula of @exr:ssde-em-gbm-formula.

| $h$ | Euler, sample | Euler, exact | ratio | Milstein, sample |
| --- | --- | --- | --- | --- |
| $2^{-4}$ | $0.7643$ | $0.7610$ | | $0.07282$ |
| $2^{-5}$ | $0.5431$ | $0.5372$ | $1.407$ | $0.03645$ |
| $2^{-6}$ | $0.3763$ | $0.3795$ | $1.443$ | $0.01806$ |
| $2^{-7}$ | $0.2678$ | $0.2682$ | $1.405$ | $0.00904$ |
| $2^{-8}$ | $0.1898$ | $0.1896$ | $1.411$ | $0.00449$ |
| $2^{-9}$ | $0.1363$ | $0.1341$ | $1.393$ | $0.00225$ |
| $2^{-10}$ | $0.0954$ | $0.0948$ | $1.429$ | $0.00113$ |

The ratio of consecutive sample errors of Euler and Maruyama stays near $\sqrt 2 = 1.414$, and the least squares slope of $\log e$ against $\log h$ is $0.499$. The errors of Milstein halve with each halving of $h$, with the slope $1.003$. The exact error is close to its leading term $S_0 \sigma^2 e^{(\mu + \sigma^2/2) T} \sqrt{T h/2} = 3.033 \sqrt h$, which gives $0.0948$ at $h = 2^{-10}$. At this step the scheme of Milstein is $84$ times more accurate, for the price of one more term per step (@fig:ssde-euler-error).
:::

::: figure fig:ssde-euler-error {fig=p6-ssde-euler-error width=0.85}
The strong errors of @ex:ssde-em-gbm against the step $h$, both on base-two logarithmic scales: Euler and Maruyama (circles) and Milstein (squares), with lines of the slopes $\frac12$ and $1$ (dashed). The errors at $T = 1$ use $4000$ paths.
:::

::: check chk:ssde-euler
1. In @ex:ssde-em-gbm, about how small must $h$ be for the scheme of Euler and Maruyama to reach the error $0.01$?
2. Why is the error of the scheme $0$ for $dX = b \, dt + \sigma \, dB$ with constant $b$ and $\sigma$?
:::
