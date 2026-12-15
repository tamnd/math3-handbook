---
title: The expectation of a random variable with a density
---

A bus comes every 10 minutes, and you arrive at a random time. Your waiting time $W$ is uniform on $[0, 10]$, with the density $f_W = \frac{1}{10}$ on $[0, 10]$ and 0 elsewhere. The answer "5 minutes on average" is natural, but the recipe of @sec:exp-discrete does not apply: each single value has the probability 0. Cut $[0, 10]$ into $n$ pieces of length $h = 10/n$ and round $W$ down to the left end of its piece. The rounded time $W_n$ is discrete, with the values $kh$ and the probabilities $h/10$, so
$$ \mathbb{E}[W_n] = \sum_{k=0}^{n-1} k h \cdot \frac{h}{10} \approx \int_0^{10} x \cdot \frac{1}{10} \, dx = 5 . $$
The sum is a Riemann sum (N1, Chapter 10), and as $n \to \infty$ it tends to the integral. The weights $p(x)$ become $f(x) \, dx$, and the sum becomes an integral.

## The definition

::: definition def:expectation-density (Expectation of a random variable with a density)
Let $X$ be a random variable with the density $f_X$ (@def:density). If
$$ \int_{-\infty}^{\infty} |x| \, f_X(x) \, dx < \infty , $$
then $X$ has an expectation, and it is the number
$$ \mathbb{E}[X] = \int_{-\infty}^{\infty} x \, f_X(x) \, dx . $$
If the integral of $|x| \, f_X(x)$ is infinite, then $X$ has no expectation.
:::

::: lean def:expectation-density
:::

The integrals are improper Riemann integrals (N1, Chapter 12). The condition on $|x| \, f_X(x)$ plays the part of absolute convergence. It says that both $\int_0^\infty x f_X(x) \, dx$ and $\int_{-\infty}^0 |x| f_X(x) \, dx$ are finite. Then $\int_{-a}^{b} x f_X(x) \, dx$ has one limit as $a$ and $b$ tend to $\infty$ in any manner, and this limit is $\mathbb{E}[X]$. For $X \ge 0$ we again write $\mathbb{E}[X] = \infty$ when the integral diverges.

@fig:exp-density shows the mean of a density as a point of balance, as for the bars of @fig:exp-balance. Think of the density as a plate of metal with the thickness $f_X(x)$ at $x$. The plate balances on a support at $\mathbb{E}[X]$.

::: figure fig:exp-density {fig=p1-expectation-density width=1}
The mean of a density as a point of balance. (a) The density $2x$ on $[0, 1]$ balances at $\frac23$, not at the middle $\frac12$. (b) The exponential density $e^{-x}$ balances at 1, while its median is $\ln 2 \approx 0.69$.
:::

## Examples

::: example ex:exp-density-examples (Expectations from densities)
1. Uniform on $[a, b]$: $\mathbb{E}[X] = \int_a^b \frac{x}{b - a} \, dx = \frac{b^2 - a^2}{2(b - a)} = \frac{a + b}{2}$, the midpoint.
2. The density $2x$ on $[0, 1]$: $\mathbb{E}[X] = \int_0^1 2x^2 \, dx = \frac23$. Large values are more likely, so the mean lies right of the middle.
3. Exponential with the rate $\lambda > 0$, with the density $\lambda e^{-\lambda x}$ for $x \ge 0$. Integration by parts gives
$$ \int_0^b x \lambda e^{-\lambda x} \, dx = \Big[ -x e^{-\lambda x} \Big]_0^b + \int_0^b e^{-\lambda x} \, dx = -b e^{-\lambda b} + \frac{1 - e^{-\lambda b}}{\lambda} . $$
As $b \to \infty$, $b e^{-\lambda b} \to 0$, so $\mathbb{E}[X] = \frac{1}{\lambda}$. A lamp that fails at the rate of 1 per 1000 hours lasts 1000 hours on average.
:::

## The Cauchy law has no mean

The standard Cauchy law has the density
$$ f(x) = \frac{1}{\pi (1 + x^2)} , \qquad x \in \mathbb{R} . $$
It is a density, since $\int_{-\infty}^{\infty} f = \frac{1}{\pi} \big[ \arctan x \big]_{-\infty}^{\infty} = 1$. It is symmetric about 0, so 0 looks like its mean. It is not.

::: example ex:exp-cauchy (No expectation for the Cauchy law)
For $b > 0$,
$$ \int_0^b \frac{x}{\pi (1 + x^2)} \, dx = \frac{1}{2\pi} \ln(1 + b^2) \to \infty \quad (b \to \infty) . $$
So $\int |x| f(x) \, dx = \infty$, and a random variable with the Cauchy law has no expectation. The density decays like $\frac{1}{\pi x^2}$, so $x f(x)$ decays like $\frac{1}{\pi x}$, and the integral of $\frac1x$ diverges.
:::

The symmetric integrals $\int_{-b}^{b} x f(x) \, dx$ are 0 for each $b$, but the integrals $\int_{-b}^{2b} x f(x) \, dx$ tend to $\frac{\ln 2}{\pi}$ (@exr:exp-cauchy-no-mean). The answer depends on how the two ends go to infinity, so no number deserves the name of the mean. @fig:exp-cauchy shows what this means for data. The Cauchy density has heavy tails: values far from 0 are rare, but not rare enough. The running mean of normal samples settles near the mean 0. The running mean of Cauchy samples keeps jumping, because a single huge sample moves it again and again.

::: figure fig:exp-cauchy {fig=p1-cauchy-no-mean width=1}
(a) The standard Cauchy density (colour) and the standard normal density (grey). Far out, the Cauchy density is much larger. (b) Running means $\frac1n (X_1 + \cdots + X_n)$ of 10000 samples of each law, with a logarithmic scale for $n$. The normal running mean settles at 0. The Cauchy running mean jumps at each huge sample.
:::

The Go function below computes the running means. A Cauchy sample is $\tan(\pi(U - \frac12))$ for $U$ uniform in $[0, 1)$; @exr:exp-running-means asks you to check this.

```go file=examples/P1/runningmean/runningmean.go region=means
s := 0.0
for k := 1; k <= n; k++ {
    s += draw(rng)          // the sum of the first k samples
    m[k-1] = s / float64(k) // their mean
}
```

With a fixed seed, one run of each law gives these running means.

| samples $n$ | Cauchy | normal |
| --- | --- | --- |
| 10 | $-8.1954$ | $-0.3826$ |
| 100 | $-0.4181$ | $0.0645$ |
| 1000 | $0.3583$ | $-0.0264$ |
| 10000 | $-0.2762$ | $0.0232$ |
| 100000 | $0.4378$ | $0.0043$ |
| 1000000 | $2.6564$ | $0.0001$ |

The normal column shrinks to 0. The Cauchy column does not: after a million samples the mean is farther from 0 than after a thousand. In fact the mean of $n$ independent standard Cauchy variables has again the standard Cauchy law, as a later chapter shows, so it lies outside $[-1, 1]$ with the probability $\frac12$ for each $n$. In 400 runs of 1000 samples, the program found 197 such runs for the Cauchy law and none for the normal law.

::: example ex:exp-density-worked (A worked example: a mean from a distribution function)
A random variable $X$ has the distribution function $F_X(x) = 1 - x^{-3}$ for $x \ge 1$, and 0 for $x < 1$. Find $\mathbb{E}[X]$.

The distribution function has the derivative $3x^{-4}$ on $(1, \infty)$, so $f_X(x) = 3 x^{-4}$ for $x > 1$ is a density of $X$ (Chapter 3). Then
$$ \mathbb{E}[X] = \int_1^\infty x \cdot 3 x^{-4} \, dx = \int_1^\infty 3 x^{-3} \, dx = \Big[ -\tfrac32 x^{-2} \Big]_1^\infty = \frac32 . $$
With $F_X(x) = 1 - x^{-1}$ instead, the density is $x^{-2}$ and $\int_1^\infty x \cdot x^{-2} \, dx = \infty$: that $X$ has no mean.
:::

::: pitfall pit:exp-symmetric-mean (Symmetric does not mean centred)
If a density is symmetric about $c$ and $X$ has an expectation, then $\mathbb{E}[X] = c$. The condition "has an expectation" matters. The Cauchy density is symmetric about 0 and has no mean, and its samples do not average out near 0. Always check $\int |x| f_X(x) \, dx < \infty$ first.
:::

::: check chk:exp-densities
1. Find $\mathbb{E}[X]$ for the density $f(x) = \frac32 x^2$ on $[-1, 1]$.
2. For which $a > 1$ does the density $(a - 1) x^{-a}$ on $[1, \infty)$ have a mean? Find the mean.
3. Explain in one sentence why the Cauchy law has no mean, although its density is symmetric about 0.
:::
