---
title: The inverse transform
---

The quantile transform of Chapter 3 turns one uniform number into a sample of any law on the line (@thm:quantile-transform). It is the first and the most general method of simulation. This section states it as a method, adds its converse, and shows where it is fast and where it is slow.

## The method and its converse

Recall the quantile function $F^{-1}(u) = \inf \{x : F(x) \ge u\}$ of a distribution function $F$, for $0 < u < 1$ (@def:quantile-function), and the switching rule $F^{-1}(u) \le x \iff u \le F(x)$ (@prop:rv-quantile-switch).

::: theorem thm:inverse-transform (The inverse transform)
Let $F$ be a distribution function.

1. If $U$ is uniform on $(0, 1)$, then $X = F^{-1}(U)$ has the distribution function $F$.
2. If $X$ has the distribution function $F$ and $F$ is continuous, then $F(X)$ is uniform on $(0, 1)$.
:::

::: proof
Part 1 is @thm:quantile-transform: by the switching rule, $\mathbb{P}(X \le x) = \mathbb{P}(U \le F(x)) = F(x)$.

For part 2, first let $0 < u < 1$ and $y = F^{-1}(u)$. We show $F(y) = u$. By the switching rule with $x = y$, $u \le F(y)$. Each $x < y$ has $F(x) < u$, again by the switching rule. Since $F$ is continuous, $F(y) = \lim_{x \uparrow y} F(x) \le u$. So $F(y) = u$.

Now the switching rule gives $\{F(X) \ge u\} = \{X \ge y\}$. So
$$ \mathbb{P}(F(X) \ge u) = 1 - \mathbb{P}(X < y) = 1 - F(y) = 1 - u , $$
where $\mathbb{P}(X < y) = \mathbb{P}(X \le y) = F(y)$ because $F$ has no jump at $y$. So $\mathbb{P}(F(X) < u) = u$ for all $u \in (0, 1)$. The events $\{F(X) < u + \frac1n\}$ decrease to $\{F(X) \le u\}$, so $\mathbb{P}(F(X) \le u) = \lim_n (u + \frac1n) = u$ by the continuity of probability (@thm:continuity-of-probability). For $u$ near 1 use the limit through numbers below 1, and $F(X) \in [0, 1]$ with $\mathbb{P}(F(X) = 0) = \mathbb{P}(F(X) = 1) = 0$ by the same formula. This is the distribution function of the uniform law on $(0, 1)$.
:::

Part 2 is called the probability integral transform. It needs the continuity of $F$: for a coin with $X \in \{0, 1\}$, $F(X)$ takes only the values $\frac12$ and 1. @sec:sim-testing uses part 2 to turn every test of a continuous sampler into a test of uniform numbers.

::: algorithm alg:inverse-transform (Inverse transform sampling)
Input: the quantile function $F^{-1}$ of a law. Output: one sample of the law.

1. Draw $U$ uniform on $(0, 1)$. If the generator returned 0, draw again.
2. Return $F^{-1}(U)$.
:::

The Go function `Inverse` of `examples/P1/sampling` is the algorithm. It takes the quantile function as an argument.

```go file=examples/P1/sampling/sampling.go region=inverse
u := rng.Float64()
for u == 0 { // Float64 can return 0; the quantile at 0 may be infinite
    u = rng.Float64()
}
return q(u)
```

For the exponential law with the rate $\lambda$, $F(x) = 1 - e^{-\lambda x}$ and $F^{-1}(u) = -\ln(1 - u)/\lambda$. The package computes this as `-math.Log1p(-u) / lambda`. The function `Log1p(t)` computes $\ln(1 + t)$ with full precision for small $t$, where $1 + t$ would lose the digits of $t$. The test draws $10^5$ samples of $\operatorname{Exp}(2)$ with a fixed seed. Their mean is $0.5006$ and their variance is $0.2531$, against the true $\frac12$ and $\frac14$ of @prop:cl-exponential-moments. The largest distance between the empirical distribution function and $F$ is $0.00209$, well below the bound $0.00430$ of @sec:sim-testing.

@fig:inverse-transform shows the method. The uniform numbers on the vertical axis go across to the graph of $F$ and down to the horizontal axis. Where $F$ is steep, many values of $u$ give values of $x$ close together, and the density is high. Where $F$ is flat, the values spread out.

::: figure fig:inverse-transform {fig=p1-inverse-transform width=1}
The inverse transform for $\operatorname{Exp}(1)$. (a) Eight uniform numbers $u$ go across to the graph of $F(x) = 1 - e^{-x}$ and down to $x = F^{-1}(u) = -\ln(1 - u)$. Equal gaps in $u$ give wide gaps in $x$ where $F$ is flat. (b) The histogram of $10^4$ samples $-\ln(1 - U)$, against the density $e^{-x}$.
:::

## Laws with a formula for the quantile

@sec:cl-sampling gave the quantile functions of the uniform, exponential, Cauchy and $\operatorname{Beta}(\alpha, 1)$ laws. Many others follow in the same way: solve $F(x) = u$ for $x$.

::: example ex:sim-inverse-laws (A worked example: Pareto and Weibull samples)
The Pareto law with the index $\alpha > 0$ has $F(x) = 1 - x^{-\alpha}$ for $x \ge 1$. Solve $1 - x^{-\alpha} = u$: $x = (1 - u)^{-1/\alpha}$. Since $1 - U$ is also uniform (@prop:cl-uniform-facts), $U^{-1/\alpha}$ is a sample too. For $\alpha = 2$ and $u = 0.75$ the sample is $0.25^{-1/2} = 2$.

The Weibull law with the shape $k > 0$ has $F(x) = 1 - e^{-x^k}$ for $x \ge 0$. Solve $e^{-x^k} = 1 - u$: $x = (-\ln(1 - u))^{1/k}$. So a Weibull sample is a power of an exponential sample. For $k = 2$ this is the Rayleigh law, the law of the distance $R$ of @ex:jd-polar-normal up to the factor $\sqrt 2$.
:::

The inverse transform also works for laws on the integers. Their distribution function is a step function, and the quantile function finds the step.

::: example ex:sim-geometric (A worked example: the geometric law by inversion)
Let $X$ be geometric with the parameter $p$ on $\{1, 2, \dots\}$ (@def:geometric), so $\mathbb{P}(X > k) = (1 - p)^k$ for $k \ge 0$. Let $U$ be uniform on $(0, 1)$, and set
$$ X = \left\lceil \frac{\ln U}{\ln(1 - p)} \right\rceil . $$
For an integer $k \ge 0$, $X > k$ means $\ln U / \ln(1 - p) > k$. The number $\ln(1 - p)$ is negative, so this is $\ln U < k \ln(1 - p)$, that is $U < (1 - p)^k$. So $\mathbb{P}(X > k) = (1 - p)^k$, and $X$ is geometric. One logarithm gives the sample, while the count of trials up to the first success needs $X$ uniform numbers, with the mean $1/p$.
:::

## Where the inverse transform is slow

For the normal law there is no formula for $\Phi^{-1}$. A program can solve $\Phi(x) = u$ by bisection, as the function `Quantile` of `examples/P1/normalcdf` does in @sec:cl-sampling, at the cost of about 100 evaluations of $\Phi$. Better polynomial and rational approximations of $\Phi^{-1}$ exist, with errors near $10^{-15}$, and statistical software uses them. For the gamma and beta laws with general parameters, $F$ itself has no formula, and the inverse transform is slow. @sec:sim-rejection and @sec:sim-normal give faster methods for such laws.

The inverse transform has an advantage that other methods lack: it is monotone. A larger $u$ gives a larger $x$. So two simulations with the same uniform numbers and two nearby laws give nearby samples. @sec:sim-monte-carlo uses this to make two estimates that move together, and to make antithetic pairs.

::: pitfall pit:sim-inverse-tail (The grid in the tail)
The method `Float64` returns multiples of $2^{-53}$. So $1 - U$ takes the values $2^{-53}, 2 \cdot 2^{-53}, \dots$, and $-\ln(1 - U)$ is at most $53 \ln 2 \approx 36.7$. Its values beyond 30 lie on a coarse grid. For $\operatorname{Exp}(1)$ this does not matter, because the tail beyond $36.7$ has the probability $e^{-36.7} \approx 2^{-53}$. It matters when a simulation must reach events of a probability near $2^{-53}$, or when a law has a heavy tail. Such questions need other methods, such as the importance sampling of @exr:sim-importance.
:::

::: check chk:sim-inverse
1. The density $f(x) = 3x^2$ on $[0, 1]$. Find $F^{-1}$ and the sample for $u = 0.125$.
2. The law of the maximum of $n$ independent uniform numbers has $F(x) = x^n$ on $[0, 1]$. Give a sampler that uses one uniform number.
3. A program uses $X = \lfloor 6U \rfloor + 1$ for a die. Show that this is the inverse transform for the uniform law on $\{1, \dots, 6\}$.
:::
