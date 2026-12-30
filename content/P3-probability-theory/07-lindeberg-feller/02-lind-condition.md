---
title: Lindeberg's condition
---

A normal limit cannot come from one term. If one term of a row keeps a fixed part of the variance, the law of that term stays visible in the sum, as in the heavy array. Lindeberg's condition says more: the large values of all the terms together carry a vanishing part of the variance.

::: definition def:lind-lindeberg (Lindeberg's condition)
Let $(X_{n,k})$ be a triangular array. For $\varepsilon > 0$, Lindeberg's sum is
$$ L_n(\varepsilon) = \sum_{k=1}^{k_n} \mathbb{E}\big[ X_{n,k}^2 \, \mathbf{1}\{\lvert X_{n,k} \rvert > \varepsilon\} \big] . $$
The array satisfies **Lindeberg's condition** when $L_n(\varepsilon) \to 0$ as $n \to \infty$, for each $\varepsilon > 0$.
:::

::: lean def:lind-lindeberg
:::

For the array @eq:lind-sequence-array, $\lvert X_{n,k} \rvert > \varepsilon$ means $\lvert Y_k - \mu_k \rvert > \varepsilon s_n$, and $L_n(\varepsilon)$ is the sum of @eq:clt-lindeberg in P1. Since $\sum_k \sigma_{n,k}^2 = 1$, the sum $L_n(\varepsilon)$ is the part of the variance that comes from the values above $\varepsilon$. It lies in $[0, 1]$, and it decreases as $\varepsilon$ grows.

::: algorithm alg:lind-lindeberg (Lindeberg's sum for discrete laws) {lean="none: checked by the Go tests"}
Given the laws of $Y_1, \ldots, Y_n$, each with finitely many values, compute the means $\mu_k$ and the total variance $s_n^2$. Then add $\mathbb{P}(Y_k = y)(y - \mu_k)^2$ over the values with $\lvert y - \mu_k \rvert > \varepsilon s_n$, and divide by $s_n^2$.

```go file=examples/P3/clt/clt.go region=lindeberg
means := make([]float64, len(laws))
s2 := 0.0
for i, law := range laws {
    for j, x := range law.Values {
        means[i] += law.Probs[j] * x
    }
    for j, x := range law.Values {
        d := x - means[i]
        s2 += law.Probs[j] * d * d
    }
}
cut, tail := eps*math.Sqrt(s2), 0.0
for i, law := range laws {
    for j, x := range law.Values {
        if d := x - means[i]; math.Abs(d) > cut {
            tail += law.Probs[j] * d * d
        }
    }
}
return tail / s2
```
:::

The Go program applies @alg:lind-lindeberg to four arrays. The signs with $a_k = 1/k$ are a fifth case, where $s_n^2 = \sum_{k \le n} 1/k^2$ stays below $\pi^2/6$.

| $n$ | cycles, $\varepsilon = 0.5$ | cycles, $\varepsilon = 0.2$ | $a_k = k$, $\varepsilon = 0.1$ | $a_k = 1/k$, $\varepsilon = 0.1$ | rare values, $\varepsilon = 0.1$ |
| --- | --- | --- | --- | --- | --- |
| $10$ | $0.6540$ | $0.9229$ | $0.9974$ | $0.9856$ | $1.0000$ |
| $100$ | $0.4659$ | $0.9133$ | $0.8028$ | $0.9247$ | $0.9900$ |
| $1000$ | $0$ | $0.9458$ | $0$ | $0.9196$ | $0.9970$ |
| $10\,000$ | $0$ | $0.9303$ | $0$ | $0.9191$ | $0.9990$ |

The columns behave in three ways.

- Cycles: each centered term $I_k - 1/k$ lies in $[-1, 1]$. Once $\varepsilon s_n \ge 1$, no value counts, and $L_n(\varepsilon) = 0$. For $\varepsilon = 0.5$ it suffices that $s_n \ge 2$, which holds at $n = 1000$, where $s_n = 2.42$. For $\varepsilon = 0.2$ it needs $s_n \ge 5$, so $H_n - \sum 1/k^2 \ge 25$ and $n$ is about $2 \cdot 10^{11}$. The condition holds, but it takes effect slowly, as $s_n$ grows like $\sqrt{\log n}$.
- Signs with $a_k = k$: the term $k$ is $\pm k / s_n$, and $s_n^2 = n(n + 1)(2n + 1)/6$. Once $n / s_n \le \varepsilon$, no term is above $\varepsilon$. For $\varepsilon = 0.1$ this holds for $n \ge 299$.
- Signs with $a_k = 1/k$, and the rare values: the condition fails. For the signs, $L_n(0.1)$ tends to $\sum_{k \le 7} k^{-2} / (\pi^2/6) = 0.9191$, since the first few terms carry most of the variance. For the rare values, $L_n(0.1)$ tends to $1$: each variance is $1$, but it sits on values $\pm k$ of the probability $1/k^2$, far above $\varepsilon \sqrt{n}$.

@fig:lind-condition draws $L_n(\varepsilon)$ as a function of $\varepsilon$.

::: figure fig:lind-condition {fig=p3-lind-condition width=1.0 panels=2}
Lindeberg's sum $L_n(\varepsilon)$ for $0 < \varepsilon \le 1$. (a) The cycle array for $n = 10^2$, $10^4$ and $10^6$: the step where $L_n$ falls to $0$ is at $\varepsilon = 1/s_n$ (approximately), and it moves to the left slowly. (b) The rare values for $n = 10^2$ and $10^4$, where $L_n(\varepsilon) = 1 - \lfloor \varepsilon \sqrt{n} \rfloor / n$ stays close to $1$.
:::

Two other conditions are easier to check, and they imply Lindeberg's condition.

::: definition def:lind-lyapunov (Lyapunov's condition)
A triangular array satisfies **Lyapunov's condition** when for some $\delta > 0$,
$$ \sum_{k=1}^{k_n} \mathbb{E} \lvert X_{n,k} \rvert^{2 + \delta} \to 0 . $$
:::

::: lean def:lind-lyapunov
:::

::: proposition prop:lind-lyapunov-implies (Consequences of the conditions)
Let $(X_{n,k})$ be a triangular array.

1. Lyapunov's condition implies Lindeberg's condition.
2. Lindeberg's condition implies Feller's condition $\max_k \sigma_{n,k}^2 \to 0$.
3. If $Y_1, Y_2, \ldots$ have the same law with a finite positive variance, the array @eq:lind-sequence-array satisfies Lindeberg's condition.
4. If $\lvert X_{n,k} \rvert \le c_n$ for all $k$, and $c_n \to 0$, the array satisfies Lindeberg's condition.
:::

::: proof
1. On the event $\lvert X_{n,k} \rvert > \varepsilon$, we have $X_{n,k}^2 \le \lvert X_{n,k} \rvert^{2+\delta} / \varepsilon^\delta$. So $L_n(\varepsilon) \le \varepsilon^{-\delta} \sum_k \mathbb{E} \lvert X_{n,k} \rvert^{2 + \delta} \to 0$.

2. For each $k$ and each $\varepsilon > 0$, split $\sigma_{n,k}^2$ on the event $\lvert X_{n,k} \rvert \le \varepsilon$ and its complement:
$$ \sigma_{n,k}^2 \le \varepsilon^2 + \mathbb{E}\big[ X_{n,k}^2 \, \mathbf{1}\{\lvert X_{n,k} \rvert > \varepsilon\} \big] \le \varepsilon^2 + L_n(\varepsilon) . $$
So $\limsup_n \max_k \sigma_{n,k}^2 \le \varepsilon^2$ for each $\varepsilon > 0$.

3. Let $\mu$ and $v > 0$ be the mean and the variance. Then $s_n^2 = nv$, and
$$ L_n(\varepsilon) = \frac{n}{nv} \mathbb{E}\big[ (Y_1 - \mu)^2 \, \mathbf{1}\{\lvert Y_1 - \mu \rvert > \varepsilon \sqrt{nv}\} \big] . $$
The variable inside tends to $0$ pointwise and is bounded by $(Y_1 - \mu)^2$, which is integrable. By dominated convergence, $L_n(\varepsilon) \to 0$.

4. Once $c_n \le \varepsilon$, every term of $L_n(\varepsilon)$ is $0$.
:::

::: lean prop:lind-lyapunov-implies
:::

Part 4 covers the cycles and the records, with $c_n = 1/s_n$. Part 2 shows why the heavy array fails: its largest variance is $\frac34$. Lyapunov's condition with $\delta = 1$ is the one used most: it asks that $\sum_k \mathbb{E} \lvert X_{n,k} \rvert^3 \to 0$, and the same sum appears in the Berry-Esseen bound of @sec:lind-berry-esseen.

::: example ex:lind-lyapunov-signs (Lyapunov's condition for weighted signs)
For the signs with $a_k = k$, $\mathbb{E}\lvert X_{n,k} \rvert^3 = k^3 / s_n^3$. With $\sum_{k \le n} k^3 = n^2 (n + 1)^2 / 4$ and $s_n^2 \ge n^3/3$,
$$ \sum_{k=1}^{n} \mathbb{E} \lvert X_{n,k} \rvert^3 \le \frac{n^2 (n + 1)^2 / 4}{(n^3/3)^{3/2}} = \frac{3^{3/2}}{4} \cdot \frac{(n + 1)^2}{n^{5/2}} \to 0 . $$
For $n = 100$ the sum is $0.1296$, and the bound is $0.1325$.
:::

::: check chk:lind-condition
1. For a row with one term, $X_{n,1} = Z$ standard normal, compute $L_n(\varepsilon)$. Does the array satisfy Lindeberg's condition? Does $S_n$ converge to the normal law?
2. For the cycles, show that $L_n(0.5) = 0$ when $s_n \ge 2$, and find the smallest such $n$ with a short program.
3. Show that Lyapunov's condition with $\delta = 2$ holds for the cycle array.
:::
