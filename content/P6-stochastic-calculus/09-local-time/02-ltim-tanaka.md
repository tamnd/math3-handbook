---
title: "Tanaka's formula"
---

Let $X = X_0 + M + A$ be a continuous semimartingale (@def:qvs-semimartingale). Its bracket is $\langle X \rangle = \langle M \rangle$ (@thm:qvs-semimartingale-bracket), and $\int H \, dX$ is the integral of @def:itoi-semimartingale-integral.

::: theorem thm:ltim-tanaka (Tanaka's formula)
Let $X$ be a continuous semimartingale and $a \in \mathbb{R}$. There is a continuous, increasing, adapted process $L^a$ with $L^a_0 = 0$ such that, almost surely, for all $t \ge 0$,
$$ \lvert X_t - a \rvert = \lvert X_0 - a \rvert + \int_0^t \operatorname{sgn}(X_s - a) \, dX_s + L^a_t , $$ {#eq:ltim-tanaka}
and $\int_0^\infty \mathbf{1}\{X_s \ne a\} \, dL^a_s = 0$ almost surely. Moreover
$$ (X_t - a)^+ = (X_0 - a)^+ + \int_0^t \mathbf{1}\{X_s > a\} \, dX_s + \tfrac12 L^a_t , \qquad (X_t - a)^- = (X_0 - a)^- - \int_0^t \mathbf{1}\{X_s \le a\} \, dX_s + \tfrac12 L^a_t . $$ {#eq:ltim-plus}
:::

::: definition def:ltim-local-time (Local time)
The process $L^a$ of @thm:ltim-tanaka is the **local time** of $X$ at the level $a$.
:::

The local time is unique up to indistinguishability, since @eq:ltim-tanaka determines it. **Tanaka's formula** is the identity @eq:ltim-tanaka, and it holds for every continuous semimartingale. The local time grows only on the set $\{t : X_t = a\}$, a set of times that is closed and, for Brownian motion, of Lebesgue measure $0$.

::: proof
Replacing $X$ by $X - a$ changes neither the integrals nor the bracket, so let $a = 0$. Fix a function $\rho \in C^\infty(\mathbb{R})$ with $\rho \ge 0$, $\int \rho = 1$, support in $[\frac18, \frac78]$, and $\rho \ge c > 0$ on $[\frac14, \frac34]$. Let $\rho_n(y) = n \rho(ny)$, a density with support in $(0, 1/n)$, and
$$ f_n(x) = \int \lvert x - y \rvert \, \rho_n(y) \, dy = \int_{-\infty}^{x} (x - y) \, \rho_n(y) \, dy + \int_{x}^{\infty} (y - x) \, \rho_n(y) \, dy . $$
Then $f_n \in C^\infty$, since $f_n(x) = \int \lvert u \rvert \rho_n(x - u) \, du$ and the derivatives fall on $\rho_n$. Differentiating the second form,
$$ f_n'(x) = \int_{-\infty}^x \rho_n(y) \, dy - \int_x^\infty \rho_n(y) \, dy , \qquad f_n''(x) = 2 \rho_n(x) . $$
So $\lvert f_n' \rvert \le 1$, $f_n'(x) = -1$ for $x \le 0$ and $f_n'(x) = 1$ for $x \ge 1/n$. Hence $f_n'(x) \to \operatorname{sgn}(x)$ for every $x$, including $x = 0$, where both sides are $-1$. Also $\lvert f_n(x) - \lvert x \rvert \rvert \le \int \lvert y \rvert \rho_n(y) \, dy \le 1/n$.

Itô's formula for $f_n$ gives, almost surely for all $t$,
$$ f_n(X_t) = f_n(X_0) + \int_0^t f_n'(X_s) \, dX_s + L^n_t , \qquad L^n_t = \int_0^t \rho_n(X_s) \, d\langle X \rangle_s . $$ {#eq:ltim-smooth}
Let $n \to \infty$. Then $f_n(X) \to \lvert X \rvert$ uniformly. The integrands $f_n'(X_s)$ tend to $\operatorname{sgn}(X_s)$ at every point and are bounded by $1$, so by @thm:itoi-dominated $\int_0^s f_n'(X) \, dX \to \int_0^s \operatorname{sgn}(X) \, dX$ uniformly on $[0, t]$, in probability. Hence $L^n$ converges uniformly on $[0, t]$, in probability, to the continuous adapted process
$$ L_t = \lvert X_t \rvert - \lvert X_0 \rvert - \int_0^t \operatorname{sgn}(X_s) \, dX_s . $$
Convergence in probability gives a subsequence that converges almost surely, and a diagonal argument over $t = 1, 2, \ldots$ gives one subsequence $n_k$ with $L^{n_k} \to L$ uniformly on compact sets, almost surely. Each $L^n$ is increasing with $L^n_0 = 0$, so $L$ is increasing with $L_0 = 0$ almost surely; on the exceptional null set put $L = 0$. This proves @eq:ltim-tanaka with $L^0 = L$.

Next, the support. Fix $\varepsilon > 0$ and the continuous function $\phi_\varepsilon(x) = \min(1, (\lvert x \rvert - \varepsilon)^+/\varepsilon)$, which vanishes on $[-\varepsilon, \varepsilon]$. For $n > 1/\varepsilon$, $\phi_\varepsilon \rho_n = 0$, so $\int_0^t \phi_\varepsilon(X_s) \, dL^n_s = 0$. Along $n_k$ the increasing functions $L^{n_k}$ converge uniformly on $[0, t]$ to $L$, and then $\int_0^t g \, dL^{n_k} \to \int_0^t g \, dL$ for every continuous $g$. This holds for step functions. A continuous $g$ is a uniform limit of step functions $h$ on $[0, t]$, with an error at most $\sup \lvert g - h \rvert \, (L^{n_k}_t + L_t)$. With $g(s) = \phi_\varepsilon(X_s)$ this gives $\int_0^t \phi_\varepsilon(X_s) \, dL_s = 0$. As $\varepsilon \downarrow 0$, $\phi_\varepsilon$ increases to $\mathbf{1}\{x \ne 0\}$, and monotone convergence (@thm:mct-monotone) gives $\int_0^t \mathbf{1}\{X_s \ne 0\} \, dL_s = 0$ for every $t$.

Finally, $x^+ = (\lvert x \rvert + x)/2$ and $x^- = (\lvert x \rvert - x)/2$. Add or subtract $X_t = X_0 + \int_0^t 1 \, dX_s$ in @eq:ltim-tanaka and divide by $2$. Since $(\operatorname{sgn}(x) + 1)/2 = \mathbf{1}\{x > 0\}$ and $(\operatorname{sgn}(x) - 1)/2 = -\mathbf{1}\{x \le 0\}$, this is @eq:ltim-plus.
:::

The proof shows more: $L^a_t$ is the limit in probability of $\int_0^t \rho_n(X_s - a) \, d\langle X \rangle_s$, the time spent in a thin band above $a$, weighted by $\rho_n$ and measured in the clock $\langle X \rangle$. For Brownian motion, Section 9.5 proves that the band estimate @eq:ltim-band converges almost surely to $L^0_t$, at every level and every time at once. @fig:ltim-tanaka shows the three terms of @eq:ltim-tanaka on the path of @ex:ltim-one-path.

::: figure fig:ltim-tanaka {fig=p6-ltim-tanaka width=0.75}
The three terms of @eq:ltim-tanaka at $a = 0$ on the path of @ex:ltim-one-path: $\lvert B_t \rvert$ (solid), the sums $W_t$ of $\operatorname{sgn}(B) \, dB$ (dashed) and $L^0_t = \lvert B_t \rvert - W_t$ (dotted). The local time grows only when $B$ is at $0$. At $t = 1$, $W_1 = -0.6841$ and $L^0_1 = 0.7582$.
:::

For a process of finite variation, $\langle X \rangle = 0$, so $L^n = 0$ in the proof and the local time is $0$; ordinary calculus already gives $\lvert X_t \rvert = \lvert X_0 \rvert + \int_0^t \operatorname{sgn}(X_s) \, dX_s$ in that case. The local time is a feature of the martingale part.

::: example ex:ltim-mean (The mean local time of Brownian motion)
Let $B$ start at $0$ and fix $a$ and $t > 0$. The integrand of $\int \operatorname{sgn}(B_s - a) \, dB_s$ is bounded, so the integral has mean $0$ (@cor:itoi-isometry), and @eq:ltim-tanaka gives
$$ \mathbb{E} L^a_t = \mathbb{E} \lvert B_t - a \rvert - \lvert a \rvert = 2 \sqrt t \, \varphi(a/\sqrt t) + a \big( 2 \Phi(a/\sqrt t) - 1 \big) - \lvert a \rvert , $$ {#eq:ltim-mean}
where the second form integrates $\lvert x - a \rvert$ against the density of $B_t$. At $t = 1$ the mean is $0.7979$ for $a = 0$, as in @eq:ltim-mean-one, and $0.3956$, $0.1666$ and $0.0170$ for $a = 0.5$, $1$ and $2$. The local time far from the start is small, since the path rarely gets there by the time $1$.
:::

::: example ex:ltim-plus (Tanaka's formula for a call)
Let $a = 0.5$. Since $(B_0 - a)^+ = 0$, @eq:ltim-plus reads
$$ (B_1 - 0.5)^+ = \int_0^1 \mathbf{1}\{B_s > 0.5\} \, dB_s + \tfrac12 L^{0.5}_1 . $$
Taking means, $\mathbb{E}(B_1 - 0.5)^+ = \frac12 \cdot 0.3956 = 0.1978$. In the language of finance, $(B_1 - a)^+$ is a call on an asset with the price $B$. The strategy that holds one unit while $B > a$ and nothing otherwise starts with nothing and does not reach the payoff: it misses by $\frac12 L^a_1$. Each time the path crosses $a$, the strategy buys or sells at a price slightly worse than $a$, and these small losses add up to the local time.
:::

On a grid $x_0, x_1, \ldots, x_n$ the left sums of $\int \operatorname{sgn}(x - a) \, dx$ give a discrete local time. The term of step $k$ is $\lvert x_{k+1} - a \rvert - \lvert x_k - a \rvert - \operatorname{sgn}(x_k - a)(x_{k+1} - x_k)$. It equals $2(x_{k+1} - a)^+$ if $x_k \le a$ and $2(a - x_{k+1})^+$ if $x_k > a$, so it is never negative, and it is not $0$ only on a step that crosses $a$. The package uses these sums as the local time of a grid path. On the path of @ex:ltim-one-path they give $0.7582$, within $0.001$ of the band estimate for $\varepsilon = 0.01$.

::: algorithm alg:ltim-tanaka (The local time of a grid path)
The function `TanakaLocalTime` returns the sums of Tanaka's formula at every grid point.

```go file=examples/P6/localtime/localtime.go region=tanaka
for k := 0; k+1 < len(x); k++ {
    d := math.Abs(x[k+1]-a) - math.Abs(x[k]-a) - Sgn(x[k]-a)*(x[k+1]-x[k])
    l[k+1] = l[k] + d
}
```
:::

::: check chk:ltim-tanaka
1. Write @eq:ltim-tanaka for the process $X_t = t$ of finite variation and $a = \frac12$, and check that the local time is $0$.
2. Let $B$ start at $0$ and $a > 0$. Why is $L^a_t = 0$ on the event $\{\max_{s \le t} B_s < a\}$?
:::
