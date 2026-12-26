---
title: Computing the bounds
---

## The information by simulation

If the integral @eq:unbi-information has no closed form, we draw data from the model and take means. The same draws test the condition that the mean of the score is $0$.

::: algorithm alg:unbi-information (Information from a log-density)
Input: a function for $\ln p_\theta(x)$, a point $\theta \in \mathbb{R}^k$, a source of draws from $P_\theta$, the number $N$ of draws, and a step $\varepsilon > 0$. Output: the mean score $\bar s$, a matrix $\hat I$, and the largest standardized mean $z$.

1. For each draw $x$ compute the score by central differences, $s_i = \frac{1}{2\varepsilon} \big( \ln p_{\theta + \varepsilon e_i}(x) - \ln p_{\theta - \varepsilon e_i}(x) \big)$ for $i = 1, \ldots, k$, with the unit vectors $e_i$.
2. Let $\bar s$ be the mean of the vectors $s$, and let $\hat I$ be the mean of the matrices $s s^{\mathsf T}$.
3. Let $z = \max_i \lvert \bar s_i \rvert \, \big( (\hat I_{ii} - \bar s_i^2)/N \big)^{-1/2}$. If $z > 4$, report that a condition may fail.
:::

```go file=examples/P7/bounds/bounds.go region=information
for range n {
    s := Score(logp, theta, draw(), step)
    for i := range s {
        mean[i] += s[i] / size
        for j := range s {
            info[i][j] += s[i] * s[j] / size
        }
    }
}
for i := range mean {
    spread := math.Sqrt((info[i][i] - mean[i]*mean[i]) / size)
    worst = max(worst, math.Abs(mean[i])/spread)
}
```

For the gamma law with $a = 2$, $b = 1$ and $N = 200{,}000$ draws the program gives $z = 0.21$ and the entries $0.6449$, $0.9996$ and $1.9984$ of $\hat I$. The true ones are $0.6449$, $1$ and $2$.
For the uniform law on $(0, 1)$ with the parameter $\theta = 1$ the score is $-1$ for every draw. The program reports it. A small $z$ does not prove the conditions.

## Three bounds and three models

The table is for ten values. The first two bounds are for the variance of unbiased estimators at one point. The van Trees bound is for the mean squared error of every estimator, averaged over the cosine prior on the interval of the half-length $1$ around the point.

| model and target | Cramér-Rao | Hammersley-Chapman-Robbins | van Trees | best unbiased |
| --- | --- | --- | --- | --- |
| Poisson, $e^{-\lambda}$ at $\lambda = 3.6$ | $2.69 \cdot 10^{-4}$ | $3.24 \cdot 10^{-4}$ | $0.67 \cdot 10^{-4}$ | $3.24 \cdot 10^{-4}$ |
| $N(\theta, 1)$, $\theta$ at $0$ | $0.1$ | $0.1$ | $0.0503$ | $0.1$ |
| uniform on $(0, \theta)$, $\theta$ at $1$ | none | $0.00559$ | none | $0.00833$ |

In the first row a search over $\lambda' < \lambda$ finds the best distance $0.36$, as in @ex:unbi-hcr-poisson. In the second row the supremum is a limit for $\theta' \to \theta$. The word "none" means that the conditions fail.

## An unbiased estimate from the jackknife

The [[jackknife]] of P2 leaves out one value at a time. For a statistic $\hat\psi$ with the values $\hat\psi_{(i)}$ without $X_i$ it is
$$ \hat\psi_J = n \hat\psi - \frac{n - 1}{n} \sum_{i=1}^n \hat\psi_{(i)} . $$ {#eq:unbi-jackknife}
If the bias of $\hat\psi$ is exactly $\frac an$ for all sample sizes, the jackknife removes it (@thm:boot-jackknife-bias). For example the plug-in variance becomes $S^2$. If the bias has other terms, a part of them stays.

::: example ex:unbi-jackknife (The jackknife is not exact)
Let $\hat\psi = e^{-\bar X}$ for $n$ Poisson counts. Its mean is $f(n) = \exp \big( n \lambda (e^{-1/n} - 1) \big)$, and the mean of the jackknife is $n f(n) - (n - 1) f(n - 1)$. For $n = 10$ and $\lambda = 3.6$ the bias changes from $0.00520$ to $-0.00031$. It is much smaller, but not $0$. For the counts of @eq:smod-counts the jackknife gives $0.0242$, between $0.9^{36} = 0.0225$ and $e^{-3.6} = 0.0273$.
:::

::: check chk:unbi-computing
1. Let $\ln p_\theta(x)$ be a polynomial of degree $2$ in $\theta$. Show that the central difference gives the exact score. For which model of the table is this true?
2. A program for $\ln p_\theta$ leaves out the factor $\frac{1}{b^a}$ of the gamma law. What mean of the score does @alg:unbi-information report for $a = 2$ and $b = 1$?
3. Apply the jackknife to $\bar X^2$ for the two values $1$ and $3$. Which U-statistic do you get?
:::
