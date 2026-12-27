---
title: "Time spent at a point"
---

Let $B$ be a Brownian motion from $0$. For $\varepsilon > 0$ let
$$ L^{\varepsilon}_t = \frac{1}{2 \varepsilon} \int_0^t \mathbf{1}\{\lvert B_s \rvert < \varepsilon\} \, ds , $$ {#eq:ltim-band}
the time spent in the band $(-\varepsilon, \varepsilon)$ up to $t$, divided by its width. By Fubini's theorem (@thm:fub-fubini), $\mathbb{E} \int_0^1 \mathbf{1}\{B_s = 0\} \, ds = \int_0^1 \mathbb{P}(B_s = 0) \, ds = 0$, so the path spends no time at $0$ itself. The time in the band, divided by the width of the band, can still have a limit. Its mean is
$$ \mathbb{E} L^{\varepsilon}_1 = \int_0^1 \frac{\mathbb{P}(\lvert B_s \rvert < \varepsilon)}{2 \varepsilon} \, ds . $$
The density $p_s$ of $B_s$ is largest at $0$, so the integrand is at most $p_s(0) = (2 \pi s)^{-1/2}$, and it tends to $p_s(0)$ as $\varepsilon \to 0$. By dominated convergence (@thm:mct-dominated),
$$ \mathbb{E} L^{\varepsilon}_1 \to \int_0^1 \frac{ds}{\sqrt{2 \pi s}} = \frac{2}{\sqrt{2 \pi}} = \sqrt{2/\pi} = 0.7979 . $$
For $\varepsilon = 0.1$, $0.03$ and $0.01$ the means are $0.7492$, $0.7830$ and $0.7929$; the package `examples/P6/localtime` computes them by Simpson's rule. The estimate is biased low, by about $\varepsilon/2$ for small $\varepsilon$, because the band also counts the time near the levels $a \ne 0$, where less time is spent.

::: example ex:ltim-one-path (Three bands on one path)
The package draws one path on $[0, 1]$ with $2^{16}$ steps. It ends at $B_1 = -0.0741$ and ranges over $[-1.1316, 0.5862]$. The estimate @eq:ltim-band at $t = 1$ is $1.0691$ for $\varepsilon = 0.1$, $0.7680$ for $\varepsilon = 0.03$ and $0.7591$ for $\varepsilon = 0.01$. Tanaka's formula of Section 9.2 gives $0.7582$ for the limit on the same path. @fig:ltim-occupation shows the band and the three estimates as functions of $t$. They grow only while the path is in the band, and the narrow bands follow the limit closely.
:::

::: figure fig:ltim-occupation {fig=p6-ltim-occupation width=0.95 panels=2}
(a) The path of @ex:ltim-one-path with the band $\lvert x \rvert < 0.1$ shaded. (b) The estimates @eq:ltim-band as functions of $t$ for $\varepsilon = 0.1$ (dashed), $0.03$ (dotted) and $0.01$ (dash dot), and the local time of Tanaka's formula (solid). At $t = 1$ they are $1.0691$, $0.7680$, $0.7591$ and $0.7582$.
:::

::: algorithm alg:ltim-occupation (The occupation estimate)
The function `Occupation` takes a path $x_0, \ldots, x_n$ with step $h$, counts the points among $x_0, \ldots, x_{n-1}$ that lie in the band around $a$, and returns $h/(2\varepsilon)$ times the count.

```go file=examples/P6/localtime/localtime.go region=occupation
for k := 0; k+1 < len(x); k++ {
    if math.Abs(x[k]-a) < eps {
        count++
    }
}
```
:::

Why should the limit exist, and what is it? Itô's formula (@thm:itof-ito) needs a function in $C^2$, and $\lvert x \rvert$ has a corner at $0$. Its second derivative is $0$ away from $0$, and in the sense of distributions it is $2 \delta_0$, twice the unit mass at $0$. If Itô's formula held with this second derivative, it would read
$$ \lvert B_t \rvert = \int_0^t \operatorname{sgn}(B_s) \, dB_s + \frac12 \int_0^t 2 \delta_0(B_s) \, ds , $$
and the last term would be the limit of @eq:ltim-band, since $(2\varepsilon)^{-1} \mathbf{1}\{\lvert x \rvert < \varepsilon\}$ tends to $\delta_0$. Section 9.2 proves this with $\int_0^t \delta_0(B_s) \, ds$ replaced by an increasing process $L^0_t$. The integrand $\operatorname{sgn}(B)$ is bounded, so the integral is a martingale with mean $0$ (@cor:itoi-isometry), and
$$ \mathbb{E} L^0_1 = \mathbb{E} \lvert B_1 \rvert = \sqrt{2/\pi} = 0.7979 , $$ {#eq:ltim-mean-one}
the limit of the means above. Without $L^0$ the formula would make $\lvert B \rvert \ge 0$ a martingale from $0$, hence $0$.

::: check chk:ltim-opening
1. Why is $\mathbb{E} L^{\varepsilon}_1 < \sqrt{2/\pi}$ for every $\varepsilon > 0$?
2. Use the scaling $(B_{ct})_t \overset{d}{=} (\sqrt c \, B_t)_t$ to show that $L^{\varepsilon}_{c}$ has the law of $\sqrt c \, L^{\varepsilon/\sqrt c}_1$. What is the limit of $\mathbb{E} L^{\varepsilon}_4$ as $\varepsilon \to 0$?
:::
