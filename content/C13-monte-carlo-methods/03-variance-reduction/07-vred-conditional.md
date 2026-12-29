---
title: Conditioning and common random numbers
---

This section has two methods that use the structure of the model rather than the shape of $f$. The first replaces a random quantity by its [[conditional-expectation|conditional expectation]], when we can compute it. The second uses the same random numbers for two estimates whose difference we want.

## Conditional Monte Carlo

::: definition def:vred-conditional-monte-carlo (Conditional Monte Carlo) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Let $Y \in L^2$ with $\theta = \mathbb{E} Y$, and let $W$ be a random element such that $\mathbb{E}[Y \mid W] = \psi(W)$ for a Borel function $\psi$ that we can compute. Let $W_1, \dots, W_n$ be independent copies of $W$. The estimator $\frac{1}{n} \sum_{i=1}^{n} \psi(W_i)$ is **conditional Monte Carlo**.
:::

The estimator is unbiased, since $\mathbb{E}\psi(W) = \mathbb{E}\,\mathbb{E}[Y \mid W] = \theta$ by the tower rule (@thm:cexp-properties). It never has a larger variance than the crude estimator of $\mathbb{E} Y$.

::: proposition prop:vred-conditional (Conditioning reduces the variance) {lean="none: Mathlib has the conditional expectation MeasureTheory.condExp, but not this inequality by name"}
Let $Y \in L^2$ and let $\mathcal{G}$ be a sub-σ-algebra. Then

$$ \operatorname{Var} Y = \mathbb{E}\big( Y - \mathbb{E}[Y \mid \mathcal{G}] \big)^2 + \operatorname{Var} \mathbb{E}[Y \mid \mathcal{G}] \ge \operatorname{Var} \mathbb{E}[Y \mid \mathcal{G}] . $$
:::

::: proof
Apply @prop:cexp-best-predictor with $X = Y$ and the constant $Z = \theta$, which is $\mathcal{G}$-measurable. The left side is $\mathbb{E}(Y - \theta)^2 = \operatorname{Var} Y$. The last term is $\mathbb{E}(\mathbb{E}[Y \mid \mathcal{G}] - \theta)^2$, which is $\operatorname{Var} \mathbb{E}[Y \mid \mathcal{G}]$ because $\mathbb{E}\,\mathbb{E}[Y \mid \mathcal{G}] = \theta$.
:::

This is the law of total variance in the general form. P1 proves it in the discrete case and the case with densities (@thm:total-variance). The gain of conditioning is the mean conditional variance $\mathbb{E}(Y - \mathbb{E}[Y \mid \mathcal{G}])^2$, the part of the randomness that the computation of $\psi$ removes. The cost is the cost of $\psi$.

*A sum of two exponentials.* Let $X$ and $Y'$ be independent with the [[exponential-distribution|exponential law]] of rate 1, and let $p = \mathbb{P}(X + Y' > t)$. The sum has a gamma law with the shape 2, and $p = (1 + t)e^{-t}$. The crude estimator averages $\mathbf{1}\{X + Y' > t\}$. Condition on $X$ instead:

$$ \psi(x) = \mathbb{P}(Y' > t - x) = \min\big(1, e^{-(t - x)}\big) . $$

To see that $\mathbb{E}[\mathbf{1}\{X + Y' > t\} \mid X] = \psi(X)$, let $B$ be a Borel set. By @prop:indep-product-law the pair has the product law, and Fubini's theorem (@thm:fub-fubini) gives $\mathbb{E}[\mathbf{1}\{X + Y' > t\}\mathbf{1}_B(X)] = \int_B \psi(x)\,\mathbb{P}_X(dx) = \mathbb{E}[\psi(X)\mathbf{1}_B(X)]$. This is the defining property of the conditional expectation given $X$.

```go file=examples/C13/varred/varred.go region=conditional
x := r.ExpFloat64()
return math.Min(1, math.Exp(-(t - x)))
```

The variance of $\psi(X)$ is $\mathbb{E}\psi(X)^2 - p^2 = 2e^{-t} - e^{-2t} - p^2$, and the crude variance is $p(1 - p)$. For $t = 5$, $p = 0.040428$, the crude variance is $0.038793$, and the conditional variance is $0.011796$, a gain of 3.29. The program ran $10^6$ conditional estimates with the seed $(13, 5)$, with the mean $0.04045 \pm 0.00011$ and the sample variance $0.01182 \pm 0.00009$. For $t = 10$ the gain is 5.51. Conditioning helps more for rarer events here, but it does not fix the cost of rare events; Chapter 4 does that.

## Common random numbers

Often we want a difference $\mathbb{E} f(U) - \mathbb{E} g(U)$: the change in a price when the strike moves, or the gain of one design over another. Two independent runs give the variance $(\operatorname{Var} f + \operatorname{Var} g)/n$. One run that feeds the same $U_i$ to both is often far better.

::: definition def:vred-common-random-numbers (Common random numbers) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Let $U_1, \dots, U_n$ be independent and uniform on $[0, 1]^d$, and let $f, g \in L^2[0, 1]^d$. The estimator $\frac{1}{n}\sum_{i=1}^{n} (f(U_i) - g(U_i))$ of $\mathbb{E} f(U) - \mathbb{E} g(U)$ uses **common random numbers**.
:::

::: proposition prop:vred-common-random-numbers (Common random numbers for monotone functions) {lean="none: not in Mathlib"}
Let $f, g : [0, 1]^d \to \mathbb{R}$ be Borel, square-integrable and nondecreasing in each coordinate. Let $U$ and $U'$ be independent and uniform on $[0, 1]^d$. Then

$$ \operatorname{Var}(f(U) - g(U)) \le \operatorname{Var}(f(U) - g(U')) = \operatorname{Var} f(U) + \operatorname{Var} g(U) . $$
:::

::: proof
By @prop:jd-covariance-rules, $\operatorname{Var}(f(U) - g(U)) = \operatorname{Var} f(U) + \operatorname{Var} g(U) - 2\operatorname{Cov}(f(U), g(U))$. For bounded $f$ and $g$, extended to $\mathbb{R}^d$ as in the proof of @thm:vred-antithetic-monotone, @lem:vred-monotone-correlation gives $\operatorname{Cov}(f(U), g(U)) \ge 0$. For square-integrable $f$ and $g$, the truncations $f_M$ and $g_M$ have a nonnegative covariance and converge in $L^2$, so the limit is $\ge 0$ too. For independent $U$ and $U'$ the covariance of $f(U)$ and $g(U')$ is 0, and $g(U')$ has the law of $g(U)$.
:::

The same holds when $f$ and $g$ are both nonincreasing in some coordinates. The condition is that they move in the same direction. In practice, common random numbers help whenever $f$ and $g$ respond in the same way to the inputs, but the proposition needs the monotone structure.

*Two calls.* Let $f$ and $g$ be the discounted payoffs of the calls of @sec:vred-control with the strikes $K = 100$ and $K = 105$, as functions of $u$ through $Z = \Phi^{-1}(u)$. Both are nondecreasing in $u$. The program computes, by Simpson's rule,

$$ \begin{aligned} \mathbb{E} f - \mathbb{E} g &= 2.4292 , & \operatorname{Var} f &= 216.661 , & \operatorname{Var} g &= 174.044 , \\ \operatorname{Cov}(f, g) &= 192.709 , & \operatorname{Var}(f - g) &= 5.286 . \end{aligned} $$

With independent runs the variance per pair of values is $216.661 + 174.044 = 390.705$. With common random numbers it is $5.286$, a gain of 73.9. The two payoffs differ only when $S_T > 100$, and then by at most 5.

::: check chk:vred-conditional

1. In the example with two exponentials, why can't conditioning on $X + Y'$ help?
2. Let $f(u) = u$ and $g(u) = 1 - u$. Compare the variance of $f(U) - g(U)$ with common random numbers and with independent numbers. Which condition of the proposition fails?
3. Can conditional Monte Carlo be worse than crude Monte Carlo for the same number of samples? For the same cost?
:::
