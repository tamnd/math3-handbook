---
title: "The portfolio problem of Merton"
---

We return to the investor of Section 10.1 and let her change the fraction at will.

::: definition def:hjb-merton-problem (The problem of Merton)
Let $\mu$, $r$ and $\sigma > 0$ be constants, and let $\gamma > 0$ with $\gamma \ne 1$. Put $\Psi(y) = y^{1 - \gamma}/(1 - \gamma)$ for $y > 0$. A *portfolio* on $[t, T]$ is a bounded progressive process $\pi = (\pi_s)$ with real values. Its wealth from $x > 0$ is the solution of
$$ dX_s = X_s \big( r + \pi_s (\mu - r) \big) \, ds + X_s \pi_s \sigma \, dB_s , \qquad X_t = x . $$ {#eq:hjb-merton-wealth}
The **Merton problem** is to maximize $\mathbb{E} \, \Psi(X_T)$ over all portfolios. Its value is $v(t, x) = \sup_{\pi} \mathbb{E} \, \Psi(X_T)$.
:::

The fraction $\pi_s$ may be negative (a short sale of the stock) or larger than $1$ (borrowing). The coefficients $b(x, \pi) = x(r + \pi(\mu - r))$ and $\sigma(x, \pi) = x \pi \sigma$ satisfy @eq:hjb-lipschitz, so every portfolio is admissible by @prop:hjb-state (1).

*The candidate.* For a maximum, the infimum in @eq:hjb-hjb becomes a supremum, and the equation reads
$$ \partial_t w + \sup_{\pi \in \mathbb{R}} \Big( x \big( r + \pi (\mu - r) \big) \partial_x w + \frac12 x^2 \pi^2 \sigma^2 \partial_{xx} w \Big) = 0 , \qquad w(T, x) = \Psi(x) . $$
The utility is homogeneous: $\Psi(c y) = c^{1 - \gamma} \Psi(y)$. Wealth equations are linear in $x$, so we try $w(t, x) = h(t) \Psi(x)$. Then $x \partial_x w = (1 - \gamma) w$ and $x^2 \partial_{xx} w = -\gamma (1 - \gamma) w$, and the bracket is $(1 - \gamma) w \, G(\pi)$ with
$$ G(\pi) = r + \pi (\mu - r) - \frac{\gamma \sigma^2}{2} \pi^2 = G(\pi^*) - \frac{\gamma \sigma^2}{2} (\pi - \pi^*)^2 , \qquad \pi^* = \frac{\mu - r}{\gamma \sigma^2} . $$ {#eq:hjb-merton-g}
This is the bracket of @eq:hjb-fixed-utility. Since $(1 - \gamma) w = h(t) x^{1 - \gamma}$ has the sign of $h$, for $h > 0$ the supremum is at $\pi^*$, and the equation becomes $h' + \lambda h = 0$ with
$$ \lambda = (1 - \gamma) \, G(\pi^*) = (1 - \gamma) \Big( r + \frac{(\mu - r)^2}{2 \gamma \sigma^2} \Big) . $$ {#eq:hjb-merton-lambda}
With $h(T) = 1$ this gives $h(t) = e^{\lambda (T - t)}$.

::: theorem thm:hjb-merton (Merton's portfolio)
The value of the Merton problem is $v(t, x) = e^{\lambda (T - t)} \, \Psi(x)$, with $\lambda$ from @eq:hjb-merton-lambda, and the constant fraction $\pi^* = (\mu - r)/(\gamma \sigma^2)$ is optimal.
:::

::: proof
We could apply @thm:hjb-verification on $O = (0, \infty)$ in its form for a maximum. The wealth has an explicit form, and it gives a shorter proof with the same idea. Fix a portfolio $\pi$, let $\lvert \pi \rvert \le M$, and put $q = 1 - \gamma$ and $N_s = \int_t^s \pi_r \sigma \, dB_r$.

*The wealth.* By @thm:itof-exponential, applied to the processes after the time $t$, the solution of @eq:hjb-merton-wealth is $X_s = x \exp\big( \int_t^s (r + \pi_r (\mu - r) - \frac12 \pi_r^2 \sigma^2) \, dr + N_s \big)$; it is positive. A short computation gives
$$ \Psi(X_T) = \Psi(x) \, Z_T \exp\Big( q \int_t^T G(\pi_s) \, ds \Big) , \qquad Z_s = \exp\Big( q N_s - \frac{q^2}{2} \int_t^s \pi_r^2 \sigma^2 \, dr \Big) , $$ {#eq:hjb-merton-explicit}
because $q (-\frac12 \pi^2 \sigma^2) + \frac{q^2}{2} \pi^2 \sigma^2 = -\frac{\gamma q}{2} \pi^2 \sigma^2$.

*The mean of $Z$.* By @thm:itof-exponential again, $Z_s = 1 + \int_t^s Z_r \, q \pi_r \sigma \, dB_r$. For every real $c$, the process $Z^{(c)} = \exp(c N - \frac{c^2}{2} \int \pi^2 \sigma^2) = \mathcal{E}(c N)$ is the stochastic exponential of a continuous local martingale, so $\mathbb{E} \, Z^{(c)}_s \le 1$ by @thm:itof-exponential (2). Now $Z_s^2 = Z^{(2q)}_s \exp(q^2 \int_t^s \pi_r^2 \sigma^2 \, dr) \le Z^{(2q)}_s e^{q^2 M^2 \sigma^2 T}$, so $\mathbb{E} Z_s^2$ is bounded on $[t, T]$. Then the integrand $Z q \pi \sigma$ is square integrable, the stochastic integral has the mean $0$, and $\mathbb{E} Z_T = 1$.

*The comparison.* By @eq:hjb-merton-g, $G(\pi_s) \le G(\pi^*) = \lambda / q$. If $\gamma < 1$, then $q > 0$ and $\Psi(x) > 0$, so @eq:hjb-merton-explicit gives $\Psi(X_T) \le \Psi(x) Z_T e^{\lambda (T - t)}$. If $\gamma > 1$, then $q < 0$ and $\Psi(x) < 0$, and the factor $\exp(q \int G(\pi_s) \, ds)$ is at least $e^{\lambda (T - t)}$, so again $\Psi(X_T) \le \Psi(x) Z_T e^{\lambda (T - t)}$. Taking means, $\mathbb{E} \, \Psi(X_T) \le e^{\lambda (T - t)} \Psi(x)$. For the constant portfolio $\pi^*$, $G(\pi^*_s) = \lambda / q$ for all $s$, the inequality is an equality, and $\mathbb{E} \, \Psi(X^*_T) = e^{\lambda (T - t)} \Psi(x)$.
:::

The gap $G(\pi^*) - G(\pi_s) = \frac{\gamma \sigma^2}{2} (\pi_s - \pi^*)^2$ is the drift that @thm:hjb-verification would find in $w(s, X_s)$. The optimal rule ignores the time, the wealth and the past: the investor of Section 10.1 could not do better with any bounded rule. Pham [@pham2009, Chapter 3] solves the problem for a larger class of portfolios.

::: example ex:hjb-merton-value (The value for the opening numbers)
With $r = 0.02$, $\mu = 0.08$, $\sigma = 0.2$ and $\gamma = 2$, @eq:hjb-merton-lambda gives $\lambda = -(0.02 + 0.0036/0.16) = -0.0425$. So $v(t, x) = -e^{-0.0425 (T - t)}/x$, which is @eq:hjb-fixed-utility at $\pi = 0.75$. For a utility $-1/y$, the value equals the utility of the sure wealth $x e^{0.0425 (T - t)}$: the investor would accept a sure growth at the rate $4.25$ percent, more than the bond rate $2$ percent, in exchange for the stock. The function `MertonRate` of `examples/P6/control` returns $-0.0425$.
:::

@fig:hjb-merton-wealth compares three fractions on the same market.

::: figure fig:hjb-merton-wealth {fig=p6-hjb-merton-wealth width=0.75}
The wealth from $X_0 = 1$ over $10$ years under the constant fractions $\pi = 0.25$ (solid), $0.75$ (dashed) and $1.5$ (dotted), with $r = 0.02$, $\mu = 0.08$, $\sigma = 0.2$, driven by the same Brownian path. The thin curves are the medians $\exp((r + \pi(\mu - r) - \pi^2 \sigma^2/2) t)$. The fraction $1.5$ swings the most.
:::

::: check chk:hjb-merton
1. For which value of $\mu$ is the optimal fraction $0$? Explain the answer in words.
2. In the proof, why does the case $\gamma > 1$ need $\mathbb{E} Z_T = 1$, while the case $\gamma < 1$ needs only $\mathbb{E} Z_T \le 1$?
:::
