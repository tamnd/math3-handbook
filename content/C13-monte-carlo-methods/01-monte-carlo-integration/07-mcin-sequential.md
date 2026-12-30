---
title: Stopping when the interval is short
---

In practice we rarely fix $n$ in advance. We want the half width of the interval below a target $\varepsilon$, and $\sigma$ is unknown. The natural plan is to sample until the estimated half width $z s_n/\sqrt{n}$ falls below $\varepsilon$. This section shows that the plan works if the rule is built with care, and fails if it is not.

::: definition def:mcin-sequential-stopping-rule (Sequential stopping rule) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Let $z > 0$, $\varepsilon > 0$ and an integer $n_0 \ge 2$. The *plain rule* stops at

$$ N = \inf\{ n \ge n_0 : z s_n \le \varepsilon \sqrt{n} \} . $$

The *rule of Chow and Robbins* stops at $N = \inf\{ n \ge n_0 : z^2 (s_n^2 + 1/n) \le n \varepsilon^2 \}$. Each **sequential stopping rule** reports $\hat{\theta}_N$ and the interval $\hat{\theta}_N \pm \varepsilon$.
:::

Both rules stop almost surely when $\pi(f^2) < \infty$. Indeed $s_n^2 \to \sigma^2$ almost surely: by @thm:mcin-clt-interval if $\sigma > 0$, and because $s_n = 0$ for every $n$ if $\sigma = 0$. So $z^2 (s_n^2 + 1/n)/n \to 0$, and the condition holds for all large $n$. The event $\{N = n\}$ depends only on $Y_1, \dots, Y_n$. In the language of P3, $N$ is a [[stopping-time|stopping time]].

To run such a rule, the program updates $\hat{\theta}_n$ and $s_n^2$ after each sample, in one pass, by Welford's recurrence. With $m_n = \hat{\theta}_n$ and $S_n = \sum_{i \le n} (Y_i - m_n)^2$, a new value $x = Y_n$ gives $m_n = m_{n-1} + (x - m_{n-1})/n$ and $S_n = S_{n-1} + (x - m_{n-1})(x - m_n)$, and then $s_n^2 = S_n/(n - 1)$.

```go file=examples/C13/mcint/mcint.go region=welford
w.n++
d := x - w.mean
w.mean += d / float64(w.n)
w.m2 += d * (x - w.mean)
```

To check the update of $S_n$, let $\delta = x - m_{n-1}$. Then $m_n - m_{n-1} = \delta/n$ and $x - m_n = \delta(n - 1)/n$. Moving the centre of the first $n - 1$ values from $m_{n-1}$ to $m_n$ adds $(n - 1)(\delta/n)^2$, and the new value adds $(x - m_n)^2$. The sum is $\delta^2 (n - 1)/n = (x - m_{n-1})(x - m_n)$. The recurrence avoids the loss of digits in $\sum Y_i^2 - n m_n^2$ when the mean is large against $\sigma$. The loop of the rule is short; `extra` is 0 for the plain rule and 1 for the rule of Chow and Robbins.

```go file=examples/C13/mcint/mcint.go region=sequential
for w.N() < nmax {
    w.Add(sample())
    n := float64(w.N())
    if w.N() >= n0 && z*z*(w.Var()+extra/n) <= n*eps*eps {
        break
    }
}
```

## The theorem of Chow and Robbins

If $\sigma$ were known, we would take $n = C$ with $C = z^2 \sigma^2/\varepsilon^2$. The theorem says that the rule of Chow and Robbins behaves like this $n$ when $\varepsilon$ is small. We state it and do not prove it.

::: theorem thm:mcin-chow-robbins (Chow and Robbins) {lean="none: not in Mathlib"}
Let $Y_1, Y_2, \dots$ be independent with one law, the mean $\theta$ and the variance $0 < \sigma^2 < \infty$. Fix $a \in (0, 1)$, $z = \Phi^{-1}(1 - a/2)$ and $n_0 \ge 2$. Let $N_\varepsilon$ be the rule of Chow and Robbins with the target $\varepsilon$, and let $C_\varepsilon = z^2 \sigma^2/\varepsilon^2$. Then, as $\varepsilon \to 0$,

1. $N_\varepsilon/C_\varepsilon \to 1$ almost surely;
2. $\mathbb{E} N_\varepsilon/C_\varepsilon \to 1$;
3. $\mathbb{P}(\lvert \hat{\theta}_{N_\varepsilon} - \theta \rvert \le \varepsilon) \to 1 - a$.
:::

The theorem is due to [@chowrobbins1965]. We state it in the form of [@mukhopadhyaydatta1996, Section 1], who restate the rule and its first-order properties. Part 1 says that the rule wastes no samples in the limit, and part 3 says that the coverage is right in the limit.

## A rule that stops too early

Take the quarter disc, so $Y_i$ is an indicator with $p = 0.785398$ and $\sigma^2 = 0.168548$. Let $z = 1.959964$. The program ran each rule $10^5$ times for $\varepsilon = 0.05$ and $2 \cdot 10^4$ times for $\varepsilon = 0.01$, with the seeds $(13, r)$. Coverage means $\lvert \hat{\theta}_N - p \rvert \le \varepsilon$.

| rule | coverage, $\varepsilon = 0.05$ | mean of $N$ | coverage, $\varepsilon = 0.01$ | mean of $N$ |
| --- | --- | --- | --- | --- |
| plain, $n_0 = 2$ | $0.316$ | $88.5$ | $0.318$ | $2166$ |
| plain, $n_0 = 30$ | $0.935$ | $257.4$ | $0.947$ | $6466$ |
| Chow and Robbins, $n_0 = 2$ | $0.941$ | $263.5$ | $0.948$ | $6479$ |
| known $\sigma$, $n = C$ | | $259.0$ | | $6474.7$ |

The plain rule with $n_0 = 2$ fails, and a smaller $\varepsilon$ does not help. The reason is the first two samples. If they are equal, then $s_2 = 0$, and the rule stops at once with $\hat{\theta}_2 = 0$ or $1$. This happens with the probability $p^2 + (1 - p)^2 = 0.6629$, for every $\varepsilon$. The program found $N = 2$ in a fraction $0.6645$ of the runs, within two standard errors of this value. The term $1/n$ of Chow and Robbins forces $n^2 \varepsilon^2 \ge z^2$, that is $N \ge z/\varepsilon$, and so it rules out these early stops. A larger $n_0$ also helps, but it needs a guess of the right size. @fig:mcin-sequential follows one run of the rule of Chow and Robbins.

::: figure fig:mcin-sequential {fig=c13-mcin-sequential width=0.85}
One run of the rule of Chow and Robbins on the quarter disc with $z = 1.96$ and $\varepsilon = 0.05$, with a fixed seed. The curve is the estimated half width $z\sqrt{s_n^2 + 1/n}/\sqrt{n}$ against $n$, on log scales. The dashed line is $\varepsilon$, and the rule stops where the curve first meets it, at $N = 244$. With a known $\sigma$ the size would be $C = 259$. The faint curve is $z\sigma/\sqrt{n}$ with the true $\sigma$.
:::

::: pitfall pit:mcin-peeking (Peeking changes the coverage)
If you look at the interval after each sample and stop when it looks good, the coverage of @thm:mcin-clt-interval no longer applies. The stopping time depends on the data. Use a rule with a known limit theorem, and a first sample that is not too small.
:::

::: check chk:mcin-sequential

1. Why does the plain rule with $n_0 = 2$ stop at once with probability $p^2 + (1 - p)^2$ on an indicator?
2. Show that the rule of Chow and Robbins never stops before $n = z/\varepsilon$.
3. For $\sigma = 2$, $z = 1.96$ and $\varepsilon = 0.01$, about how many samples will the rule take?
:::
