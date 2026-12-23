---
title: A proportion
---

Let $X$ have the binomial law with $n$ trials and the success probability $p$ (@def:binomial), and let $\hat p = \frac Xn$. The data are discrete, so no interval for $p$ has the exact level $1 - \alpha$ for every $p$. This section gives three intervals and compares their coverage.

## The Wald interval

The estimate $\hat p$ has the variance $\frac{p(1-p)}{n}$. Put $\hat p$ in place of $p$ in the [[standard-error|standard error]], and use the normal approximation of @thm:clt:
$$ \hat p \pm z_{\alpha/2} \sqrt{\frac{\hat p (1 - \hat p)}{n}} . $$
This is the **Wald interval** for $p$. It is the interval of P1 and S22, and @sec:cint-wald gives the same form for any model.

::: example ex:cint-seeds (Minh's seeds)
Minh saw 7 germinations in 20 seeds (@ex:mle-seeds), so $\hat p = 0.35$. The standard error is $\sqrt{0.35 \cdot 0.65 / 20} = 0.107$, and the 95 percent Wald interval is $0.35 \pm 0.209 = [0.141, 0.559]$.
:::

The Wald interval has two faults. If $X = 0$ or $X = n$, the standard error is 0 and the interval is the single point $\hat p$. And its coverage is often far below $1 - \alpha$. @fig:cint-coverage computes it exactly for $n = 30$. At $p = 0.1$ the 95 percent interval covers with the probability 0.809, and at $p = 0.01$ with 0.260. Brown, Cai and DasGupta showed that the poor coverage persists for large $n$, in an erratic pattern [@brown2001].

## The Wilson interval

The fault lies in the estimated standard error. Keep the true one, and collect the values of $p$ that the data do not reject.

::: definition def:cint-wilson (Wilson score interval)
The **Wilson score interval** with the level $1 - \alpha$ is the set
$$ \Bigl\{ p \in [0, 1] : \lvert \hat p - p \rvert \le z_{\alpha/2} \sqrt{\frac{p(1-p)}{n}} \Bigr\} . $$
:::

::: lean def:cint-wilson
:::

The set is approximately a $1 - \alpha$ interval: for every fixed $p$, $\frac{\hat p - p}{\sqrt{p(1-p)/n}}$ tends to $\mathcal N(0, 1)$ in law. Unlike the Wald pivot, this one needs no estimate.

::: proposition prop:cint-wilson-solves (The Wilson limits)
Write $z = z_{\alpha/2}$. The Wilson interval is the interval with the centre and the half width
$$ c = \frac{\hat p + \frac{z^2}{2n}}{1 + \frac{z^2}{n}}, \qquad h = \frac{z}{1 + \frac{z^2}{n}} \sqrt{\frac{\hat p (1 - \hat p)}{n} + \frac{z^2}{4n^2}} . $$
It lies in $[0, 1]$, and it is never a single point.
:::

::: proof
Both sides of the inequality are nonnegative, so it is equivalent to its square, $(\hat p - p)^2 \le \frac{z^2}{n} p (1 - p)$. Expanded, this is
$$ q(p) = \Bigl(1 + \frac{z^2}{n}\Bigr) p^2 - \Bigl(2\hat p + \frac{z^2}{n}\Bigr) p + \hat p^2 \le 0 . $$
The quadratic $q$ opens upward, so the set is the interval between its roots, which are $c \pm h$ by the quadratic formula. A short computation gives the discriminant $\frac{4z^2}{n}\bigl(\hat p(1 - \hat p) + \frac{z^2}{4n}\bigr) > 0$, so the roots differ. Finally $q(0) = \hat p^2 \ge 0$ and $q(1) = (1 - \hat p)^2 \ge 0$, and the vertex lies at $c \in (0, 1)$, so both roots lie in $[0, 1]$.
:::

::: lean prop:cint-wilson-solves
:::

The centre $c$ is $\hat p$ pulled toward $\frac12$. For Minh's seeds, $z^2 = 3.841$, so $c = \frac{0.35 + 0.096}{1.192} = 0.374$, and the interval is $[0.181, 0.567]$ (@fig:cint-wilson). For $X = 0$ in $n = 10$ trials it is $[0, 0.278]$, where the Wald interval is $\{0\}$.

::: figure fig:cint-wilson {fig=p2-cint-wilson width=1}
The quadratic $q(p) = (\hat p - p)^2 - \frac{z^2}{n} p (1 - p)$ for Minh's seeds, $\hat p = 0.35$, $n = 20$, $z = 1.96$. It is negative between its roots 0.181 and 0.567, the Wilson interval. The Wald interval $[0.141, 0.559]$ is marked below for comparison.
:::

Agresti and Coull found that a simple rule behaves much like Wilson's 95 percent interval: add two successes and two failures, then use the Wald formula [@agresti1998]. For Minh's seeds this gives $\tilde p = \frac{9}{24} = 0.375$ and $[0.181, 0.569]$.

## The Clopper-Pearson interval

The third interval is exact in the sense that its coverage is at least $1 - \alpha$ for every $p$. It uses the binomial law itself in place of the normal approximation.

::: definition def:cint-clopper-pearson (Clopper-Pearson interval)
Let $x$ be the observed count. The lower limit $p_L(x)$ is 0 if $x = 0$, and otherwise the solution $p$ of $P_p(X \ge x) = \frac\alpha2$. The upper limit $p_U(x)$ is 1 if $x = n$, and otherwise the solution of $P_p(X \le x) = \frac\alpha2$. The **Clopper-Pearson interval** is $[p_L(x), p_U(x)]$.
:::

::: lean def:cint-clopper-pearson
:::

So $p_L$ is the smallest $p$ under which a count as large as $x$ is still not too rare, and $p_U$ is the same on the other side (@fig:cint-clopper). The solutions exist and are unique, by part 1 of the proof below. For the computation, @prop:desc-order-statistic-cdf with uniform variables gives $P_p(X \ge k) = P(U_{(k)} \le p)$, where $U_{(k)}$ has the beta law with the parameters $k$ and $n - k + 1$. So $p_L(x)$ is the $\frac\alpha2$ quantile of that beta law, and the incomplete beta function of Chapter 2 computes it.

::: theorem thm:cint-clopper-pearson-coverage (Clopper-Pearson coverage)
For every $p \in [0, 1]$, $P_p\bigl(p_L(X) \le p \le p_U(X)\bigr) \ge 1 - \alpha$.
:::

::: proof
1. Let $1 \le k \le n$ and $g_k(p) = P_p(X \ge k)$. Take independent uniform variables $U_1, \ldots, U_n$ on $(0, 1)$. Then $X_p = \#\{i : U_i \le p\}$ has the binomial law with the parameters $n$ and $p$, and $X_p \le X_{p'}$ for $p < p'$. So $g_k(p) \le g_k(p')$; the inequality is strict, because $X_p < k \le X_{p'}$ when $U_1, \ldots, U_k$ fall in $(p, p']$ and the others above $p'$. Also $g_k$ is a polynomial, $g_k(0) = 0$ and $g_k(1) = 1$. So $g_k(p) = \frac\alpha2$ has one solution.
2. The limit $p_L(k)$ does not decrease in $k$. Indeed $g_{k+1} \le g_k$, so $g_{k+1}(p_L(k)) \le \frac\alpha2$, and since $g_{k+1}$ increases, $p_L(k+1) \ge p_L(k)$.
3. Fix $p$. By part 2 the set of $k$ with $p_L(k) > p$ is empty or $\{k^*, \ldots, n\}$ for some $k^* \ge 1$. In the second case, $g_{k^*}(p) < g_{k^*}(p_L(k^*)) = \frac\alpha2$, so
$$ P_p\bigl(p_L(X) > p\bigr) = P_p(X \ge k^*) = g_{k^*}(p) < \frac\alpha2 . $$
In the first case this probability is 0. The same argument with $P_p(X \le k)$, which decreases in $p$, gives $P_p(p_U(X) < p) \le \frac\alpha2$. By the union bound (@thm:union-bound) the interval misses $p$ with the probability at most $\alpha$.
:::

::: lean thm:cint-clopper-pearson-coverage
:::

For Minh's seeds the interval is $[0.154, 0.592]$, wider than the other two. For 0 of 10 it is $[0, 0.3085]$, since $(1 - p)^{10} = 0.025$ at $p = 0.3085$.

::: figure fig:cint-clopper {fig=p2-cint-clopper width=1}
The two binomial laws that fix the Clopper-Pearson limits for 7 of 20. Left: under $p = 0.154$, the probability of 7 or more is 0.025 (shaded). Right: under $p = 0.592$, the probability of 7 or fewer is 0.025.
:::

## Exact coverage

For a fixed $p$, the coverage of any of these intervals is a finite sum: the interval depends on the data only through $X$.

::: algorithm alg:cint-coverage (Exact coverage of an interval for a proportion)
Input: a method that maps a count $k$ to an interval $C(k)$, the number $n$ of trials, and $p \in (0, 1)$. Output: $\gamma(p) = P_p(p \in C(X))$.

1. Set $\gamma = 0$ and $\pi = (1 - p)^n$, the probability of $X = 0$.
2. For $k = 0, 1, \ldots, n$: if $p \in C(k)$, add $\pi$ to $\gamma$. Then multiply $\pi$ by $\frac{n - k}{k + 1} \cdot \frac{p}{1 - p}$, which gives the probability of $X = k + 1$.
3. Return $\gamma$.
:::

The Go function `Coverage` of `examples/P2/interval` carries out the steps.

```go file=examples/P2/interval/interval.go region=coverage
c := 0.0
pk := math.Pow(1-p, float64(n)) // P(X = 0)
for k := 0; k <= n; k++ {
    if m(k, n, alpha).Contains(p) {
        c += pk
    }
    pk *= float64(n-k) / float64(k+1) * p / (1 - p)
}
```

::: figure fig:cint-coverage {fig=p2-cint-coverage width=1}
The exact coverage of three 95 percent intervals for $p$ with $n = 30$, computed by @alg:cint-coverage at 981 values of $p$. The Wald interval (accent) falls far below 0.95 near the ends, below the bottom of the axis at 0.7. The Wilson interval (dark) stays near 0.95. The Clopper-Pearson interval (muted) is always above 0.95, with the minimum 0.954.
:::

The coverage curves jump, because $p \in C(k)$ changes for some $k$ as $p$ crosses a limit. Over $p \in [0.01, 0.99]$ the mean coverage is 0.889 for the Wald interval, 0.953 for Wilson's and 0.973 for Clopper-Pearson's. The exact interval pays for its guarantee with extra width.

::: pitfall pit:cint-wald-proportion (The Wald interval for a proportion)
Do not use $\hat p \pm z_{\alpha/2} \sqrt{\hat p (1 - \hat p)/n}$ for small $n$ or for $p$ near 0 or 1. With 0 successes it gives the single point 0. A common rule asks for $n\hat p \ge 5$ and $n(1 - \hat p) \ge 5$, but the coverage can be poor even then: for $n = 30$ and $p = 0.35$ it is 0.911. The Wilson interval costs one line more.
:::

::: check chk:cint-proportion
1. Give the Wald and the Wilson 95 percent intervals for 15 successes in 50 trials.
2. Show that the Wilson centre $c$ lies between $\hat p$ and $\frac12$.
3. Write the equation for the upper Clopper-Pearson limit when $x = 0$, and solve it for $n = 20$ and $\alpha = 0.05$.
:::
