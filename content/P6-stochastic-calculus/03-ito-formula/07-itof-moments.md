---
title: "Means by Itô's formula"
---

Itô's formula turns a question about the mean of $f(B_t)$ into an equation in $t$. Write $f(B_t)$ by @eq:itof-brownian as $f(B_0)$ plus a stochastic integral plus a time integral. When the stochastic integral has mean $0$, taking means leaves
$$ \mathbb{E} f(B_t) = \mathbb{E} f(B_0) + \frac12 \int_0^t \mathbb{E} f''(B_s) \, ds , $$
an equation that links the mean of $f$ to the mean of $f''$. For powers it is a recursion, and for exponentials it is a differential equation. Neither needs the Gaussian density beyond the fact that the means are finite, and the same method works for processes whose laws are not known in closed form, such as the solutions of the stochastic differential equations of Chapter 5.

The stochastic integral has mean $0$ when its integrand lies in $L^2$: by @cor:itoi-isometry, if $\mathbb{E} \int_0^t H_s^2 \, ds < \infty$ then $\int_0^t H \, dB$ is the value at time $t$ of a martingale in $\mathbb{H}^2$ that starts at $0$. Here $B$ is a Brownian motion in $\mathbb{R}$ from $0$ (@def:brown-brownian), and every power $\lvert B_s \rvert^p$ and every exponential $e^{c B_s}$ has finite mean, bounded for $s$ in $[0, t]$, because $B_s$ has the law of $\sqrt{s} \, Z$ for a standard normal $Z$.

::: proposition prop:itof-moments (Means of Brownian motion by Itô's formula)
Let $B$ be a Brownian motion in $\mathbb{R}$ from $0$ and $t \ge 0$.

1. For $k \ge 0$, $\mathbb{E} B_t^{2k} = (2k - 1)!! \, t^k$, where $(2k - 1)!! = 1 \cdot 3 \cdots (2k - 1)$ and $(-1)!! = 1$, and $\mathbb{E} B_t^{2k + 1} = 0$. In particular $\mathbb{E} B_t^4 = 3t^2$ and $\mathbb{E} B_t^6 = 15 t^3$.
2. For real $\theta$, $\mathbb{E} e^{\theta B_t} = e^{\theta^2 t / 2}$.
3. $\mathbb{E} \bigl( \int_0^t B_s \, dB_s \bigr)^2 = t^2 / 2$; for $t = 1$ the value is $1/2$.
:::

::: proof
1. Let $m_n(t) = \mathbb{E} B_t^n$. For $n \ge 2$, @eq:itof-powers with $B_0 = 0$ gives
$$ B_t^n = n \int_0^t B_s^{n - 1} \, dB_s + \frac{n(n - 1)}{2} \int_0^t B_s^{n - 2} \, ds . $$
The integrand of the first integral satisfies $\mathbb{E} \int_0^t B_s^{2n - 2} \, ds = \int_0^t m_{2n - 2}(s) \, ds < \infty$ by Fubini's theorem (@thm:fub-fubini), so the first integral has mean $0$. Fubini's theorem again moves the mean inside the second integral, and
$$ m_n(t) = \frac{n(n - 1)}{2} \int_0^t m_{n - 2}(s) \, ds \qquad (n \ge 2), $$ {#eq:itof-moment-recursion}
with $m_0 = 1$ and $m_1 = 0$. The odd means are $0$ by induction from $m_1 = 0$. For the even ones, if $m_{2k - 2}(s) = (2k - 3)!! \, s^{k - 1}$ then
$$ m_{2k}(t) = \frac{2k (2k - 1)}{2} (2k - 3)!! \int_0^t s^{k - 1} \, ds = k (2k - 1) (2k - 3)!! \, \frac{t^k}{k} = (2k - 1)!! \, t^k . $$
2. Let $u(t) = \mathbb{E} e^{\theta B_t}$. Itô's formula for $f(x) = e^{\theta x}$ gives
$$ e^{\theta B_t} = 1 + \theta \int_0^t e^{\theta B_s} \, dB_s + \frac{\theta^2}{2} \int_0^t e^{\theta B_s} \, ds . $$
The mean of $e^{2 \theta B_s}$ is finite and bounded on $[0, t]$, so the stochastic integral has mean $0$, and $u(t) = 1 + \frac{\theta^2}{2} \int_0^t u(s) \, ds$. The function $u$ is finite and measurable, so the right side is continuous in $t$; then $u$ is continuous, the right side is $C^1$, and $u' = \theta^2 u / 2$ with $u(0) = 1$. The one solution is $u(t) = e^{\theta^2 t / 2}$.
3. By @eq:itoi-bdb, $\int_0^t B \, dB = (B_t^2 - t)/2$. Part 1 gives
$$ \mathbb{E} \Bigl( \frac{B_t^2 - t}{2} \Bigr)^2 = \frac{\mathbb{E} B_t^4 - 2t \, \mathbb{E} B_t^2 + t^2}{4} = \frac{3t^2 - 2t^2 + t^2}{4} = \frac{t^2}{2} . $$
:::

Part 3 agrees with the Itô isometry, which gives $\int_0^t \mathbb{E} B_s^2 \, ds = t^2/2$ directly (@eq:itoi-bdb-square for $t = 1$). The two routes are independent: one uses the isometry for the integral, the other the closed form $(B_t^2 - t)/2$ and the fourth moment. Part 2 at $\theta = 1$ also says again that $\mathcal{E}(B)_t = e^{B_t - t/2}$ has mean $1$, which is how @prop:itof-exp-bm began.

The recursion @eq:itof-moment-recursion is the content of the method, and it is worth seeing what it does not use. It never mentions the Gaussian density, only that $\mathbb{E} B_s^{2n - 2}$ is finite. Each step down in $n$ costs one integration in time, and $m_0 = 1$ ends the descent. For a process $X$ with $dX = \sigma(X) \, dB + b(X) \, dt$, the same steps give an equation for $\mathbb{E} X_t^n$ that involves the means of $X^{n - 1} b(X)$ and $X^{n - 2} \sigma(X)^2$; when $b$ and $\sigma^2$ are polynomials of degree at most $1$ and $2$, the equations close up degree by degree.

::: example ex:itof-sample-moments (The fourth and sixth moments by simulation)
The function `Moments` draws $200000$ standard normals $Z$, which have the law of $B_1$, from the generator of the chapter with seed $7$, and averages $Z^4$, $Z^6$ and $e^Z$. With the standard error of each mean:

| Quantity | Exact value | Sample mean | Standard error |
|---|---|---|---|
| $\mathbb{E} B_1^4$ | $3$ | $3.0153$ | $0.0221$ |
| $\mathbb{E} B_1^6$ | $15$ | $15.1841$ | $0.2254$ |
| $\mathbb{E} e^{B_1}$ | $e^{1/2} = 1.6487$ | $1.6456$ | $0.0049$ |

All three sample means lie within one standard error of the values of @prop:itof-moments. The standard errors are not equal because the variances are not: the variance of $Z^6$ is $\mathbb{E} Z^{12} - 15^2 = 10395 - 225 = 10170$, by part 1 with $k = 6$, and $\sqrt{10170 / 200000} = 0.2255$. For $Z^4$ the same count gives $\sqrt{(105 - 9)/200000} = 0.0219$, and for $e^Z$ part 2 gives $\sqrt{(e^2 - e)/200000} = 0.0048$. High moments are expensive to estimate, and part 1 tells in advance how expensive.
:::

@fig:itof-moments shows the same comparison along a path in time: the sample mean of $B_t^4$ over many paths follows $3t^2$, and the sample mean of $e^{B_t}$ follows $e^{t/2}$.

::: figure fig:itof-moments {fig=p6-itof-moments width=0.95}
(a) The sample mean of $B_t^4$ over $4000$ paths on $[0, 2]$ (solid) against $3t^2$ (dashed). (b) The sample mean of $e^{B_t}$ over the same paths (solid) against $e^{t/2}$ (dashed).
:::

::: algorithm alg:itof-moments (Sample moments of a standard normal)
The function `Moments` keeps, for each of the three quantities, the sum and the sum of squares of the draws; the mean and its standard error come from them at the end.

```go file=examples/P6/itoformula/itoformula.go region=moments
for i := 0; i < draws; i += 2 {
    z, w := s.Normals()
    for _, x := range []float64{z, w} {
        x2 := x * x
        v := [3]float64{x2 * x2, x2 * x2 * x2, math.Exp(x)}
        for j := range v {
            sum[j] += v[j]
            sum2[j] += v[j] * v[j]
        }
    }
}
```
:::

::: check chk:itof-moments
1. Why does the stochastic integral $\int_0^t B_s^{n - 1} \, dB_s$ have mean $0$?
2. What does @eq:itof-moment-recursion give for $\mathbb{E} B_t^8$?
:::
