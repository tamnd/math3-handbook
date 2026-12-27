---
title: "Two questions about a martingale"
---

Let $B$ be a Brownian motion from $0$, and put $\operatorname{sgn}(x) = 1$ for $x > 0$ and $\operatorname{sgn}(x) = -1$ for $x \le 0$, as in @ex:itoi-sign. The process
$$ Y_t = \int_0^t \operatorname{sgn}(B_s) \, dB_s $$ {#eq:bdg-sgn}
is a continuous local martingale with the bracket $\langle Y \rangle_t = \int_0^t \operatorname{sgn}(B_s)^2 \, ds = t$ (@prop:itoi-stopping). So $Y$ is a martingale bounded in $L^2$ on each interval $[0, T]$, and $\mathbb{E} Y_t^2 = t$ (@prop:qvs-h2-bracket). These are the first two moments of a Brownian motion, but they do not yet say that $Y_t$ is normal, or that the increments of $Y$ are independent. The integrand changes its sign each time $B$ crosses $0$, and @fig:bdg-sgn-integral shows that $Y_t$ is not a function of $B_t$.

::: example ex:bdg-sgn-sample (The law of the sign integral)
Take $10000$ paths of $B$ on $[0, 1]$ with $1000$ steps each, and compute the left sums of @eq:bdg-sgn. The values $Y_1$ have the sample mean $-0.0072$ with the standard error $0.0100$, the mean square $0.9995$ and the mean fourth power $3.0394$. A standard normal variable has the moments $0$, $1$ and $3$. The fraction of values with $Y_1 \le 1$ is $0.8437$, and $\Phi(1) = 0.8413$ is $0.7$ standard errors away. @fig:bdg-histogram compares the histogram with the normal density.
:::

::: figure fig:bdg-histogram {fig=p6-bdg-histogram width=0.75}
The histogram of the $10000$ values $Y_1$ of @ex:bdg-sgn-sample, scaled to area $1$, and the standard normal density (dashed).
:::

::: algorithm alg:bdg-sgn (The sign integral along a path)
The function `SgnIntegral` reads a path on a grid and returns the running left sums of $\operatorname{sgn}(B) \, dB$.

```go file=examples/P6/maxima/maxima.go region=sgn
for k := 0; k+1 < len(b); k++ {
    y[k+1] = y[k] + Sgn(b[k])*(b[k+1]-b[k])
}
```
:::

The first question is whether $Y$ is a Brownian motion. Section 4.2 answers it for every continuous local martingale: the answer is yes as soon as the bracket is $t$. The proof uses Itô's formula on the exponential $e^{i u Y_t + u^2 t/2}$.

The second question is about size. For a continuous local martingale $M$ from $0$ and a stopping time $\tau$, how large is the maximum $M^*_\tau = \sup_{t \le \tau} \lvert M_t \rvert$, given the bracket $\langle M \rangle_\tau$? For $p = 2$ the answer follows from Chapter 1. If $\mathbb{E} \langle M \rangle_\tau < \infty$, the stopped process $M^\tau$ is in $\mathbb{H}^2$ with $\mathbb{E} M_\tau^2 = \mathbb{E} \langle M \rangle_\tau$, and Doob's inequality @eq:qvs-doob-infinity gives
$$ \mathbb{E} \langle M \rangle_\tau \le \mathbb{E} (M^*_\tau)^2 \le 4 \, \mathbb{E} \langle M \rangle_\tau . $$ {#eq:bdg-two}
For $p = 1$ Doob's inequality fails, and for $p < 1$ there is no maximal inequality of Doob's type at all. Section 4.5 proves that $(M^*_\tau)^p$ and $\langle M \rangle_\tau^{p/2}$ still have comparable means for each $p > 0$.

::: check chk:bdg-opening
1. Let $H_s = \operatorname{sgn}(B_s)$ for $s \le 1$ and $H_s = 2$ for $s > 1$. What is the bracket of $\int_0^t H \, dB$?
2. For $M = B$ and $\tau = 1$, what do the two sides of @eq:bdg-two give, and where does $\mathbb{E} (B^*_1)^2 = 1.8319$ of Section 4.6 fall?
:::
