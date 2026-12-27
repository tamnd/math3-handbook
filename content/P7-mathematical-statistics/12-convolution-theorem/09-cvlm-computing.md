---
title: Computing
---

Is an estimator efficient? A simulation gives evidence, but no proof.

The exact risk @eq:cvlm-hodges-risk is one line of code, and a search over $\mu$ finds the largest value. This gave the tables of Sections 12.1 and 12.8.

```go file=examples/P7/efficiency/efficiency.go region=risk
// CutRisk is the mean of (Y - mu)^2 for the law N(mu, 1) of Z,
// where Y = Z if |Z| >= c, and Y = 0 if not.
func CutRisk(mu, c float64) float64 {
    zero := Phi(c-mu) - Phi(-c-mu) // the chance of Y = 0
    return 1 + (mu*mu-1)*zero + (c-mu)*Dens(c-mu) + (c+mu)*Dens(c+mu)
}

// WorstCut returns the largest risk for mu >= 0, and its place.
func WorstCut(c float64) (worst, at float64) {
    for mu := 0.0; mu <= c+5; mu += 1e-4 {
        if r := CutRisk(mu, c); r > worst {
            worst, at = r, mu
        }
    }
    return worst, at
}
```

## A check with the score

By @eq:cvlm-split a regular estimator has the form $S_n \approx \dot\psi I^{-1} \Delta_n + R$ with an $R$ that is independent of $\Delta_n$. So with $\Delta$ and $R$ as in that formula
$$ E \, S \Delta^{\mathsf T} = \dot\psi , \qquad E \, (S - \dot\psi I^{-1} \Delta)^2 = E R^2 , $$ {#eq:cvlm-check}
if $L$ has finite second moments and $m = 1$. The first number tests regularity, and the second one tests efficiency. Both need samples at one parameter only.

::: algorithm alg:cvlm-efficiency (Check of an estimator with the score)
Input: a real estimator $T$, a law $P_{\theta_0}$ from which we can draw, the score $s$, the information $I$, the numbers $\psi(\theta_0)$ and $\dot\psi$, the sample size $n$ and the number $N$ of samples. Output: estimates of the two means in @eq:cvlm-check with standard errors.

1. For $j = 1, \ldots, N$ draw $x_1, \ldots, x_n$ from $P_{\theta_0}$. Compute $S_j = \sqrt n \, (T - \psi(\theta_0))$, $\Delta_j = n^{-1/2} \sum_i s(x_i)$ and $R_j = S_j - \dot\psi I^{-1} \Delta_j$.
2. Return the means of $S_j \Delta_j^{\mathsf T}$ and of $R_j^2$. For each one return its standard deviation over the $N$ samples divided by $\sqrt N$.
3. If the first mean is far from $\dot\psi$ in units of its error, $T$ is probably not regular. If it is near $\dot\psi$ and the second mean is near $0$ compared with $\dot\psi I^{-1} \dot\psi^{\mathsf T}$, the estimator looks efficient at $\theta_0$.
:::

```go file=examples/P7/efficiency/efficiency.go region=check
for range reps {
    for i := range x {
        x[i] = draw(rng)
    }
    s := root * rule(x)      // the scaled error
    delta := score(x) / root // the scaled sum of the scores
    r := s - delta/info      // what the score does not explain
    slope += s * delta
    slope2 += s * delta * s * delta
    rest += r * r
    rest2 += r * r * r * r
}
```

We ran it with $n = 100$, $N = 20{,}000$ and a fixed seed, for the centre $\theta_0 = 0$ of a location family. The logistic law has the score $\tanh \frac x2$ and the information $\frac13$, so the bound is $3$.

| law and estimator | mean of $S \Delta$ | mean of $R^2$ | limit of $R^2$ |
| --- | --- | --- | --- |
| logistic, mean | $0.998 \pm 0.010$ | $0.287 \pm 0.003$ | $\frac{\pi^2}{3} - 3 = 0.290$ |
| logistic, median | $0.999 \pm 0.011$ | $0.949 \pm 0.010$ | $4 - 3 = 1$ |
| logistic, one step from the median | $1.002 \pm 0.010$ | $0.008 \pm 0.000$ | $0$ |
| normal, Hodges's estimator | $0.015 \pm 0.003$ | $1.006 \pm 0.010$ | $1$ |

The first three rules are regular, and only the one-step estimator has almost no noise. For Hodges's estimator the first mean is near $0$ and not $1$.

What the check cannot show:

- It is for one $\theta_0$ and one $n$. For the median the mean of $R^2$ is still $5$ percent from its limit at $n = 100$.
- Rare large errors can change the second moments but not the limit law.
- A mean of $S \Delta$ near $\dot\psi$ does not prove regularity.

::: check chk:cvlm-computing
1. An estimator of a normal mean has the mean $0.50$ for $S \Delta$ with the error $0.01$. Guess an estimator.
2. How does the error of the estimates change if $N$ is four times as large?
3. For regular estimators $E S^2 = \dot\psi I^{-1} \dot\psi^{\mathsf T} + E R^2$. Why does the check not use $E S^2$ alone?
:::
