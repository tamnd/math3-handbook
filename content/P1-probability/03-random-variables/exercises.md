---
title: Exercises
---

::: exercise exr:rv-cdf-die {level=1}
Let $X$ be the number shown by a fair die.

1. Find $F_X(x)$ for all real $x$ and sketch its graph.
2. Use $F_X$ to find $\mathbb{P}(2 < X \le 4)$, $\mathbb{P}(X < 3.5)$ and $\mathbb{P}(X \ge 5)$.
3. Find the pmf and the distribution function of $Y = \lvert X - 3 \rvert$.
:::

::: exercise exr:rv-density-constant {level=1}
Let $f(x) = c x^2$ for $0 \le x \le 2$ and $f(x) = 0$ elsewhere.

1. Find the constant $c$ for which $f$ is a density.
2. Find the distribution function $F$ of a random variable $X$ with this density.
3. Find $\mathbb{P}(X > 1)$, $\mathbb{P}(X = 1)$ and the median of $X$.
:::

::: exercise exr:rv-events-preimage {level=1}
Roll a fair die, so $\Omega = \{1, 2, \ldots, 6\}$ with the uniform probability, and let $X(\omega) = (\omega - 3)^2$.

1. List the values of $X$ and find its pmf.
2. Write the events $\{X \le 1\}$, $\{X = 4\}$ and $\{X \in (0.5, 5)\}$ as subsets of $\Omega$, and find their probabilities.
3. Find a Borel set $B$ with $\{X \in B\} = \{1, 5\}$. Is there a Borel set $B$ with $\{X \in B\} = \{1\}$?
:::

::: exercise exr:rv-cdf-check {level=1}
Which of the following functions are distribution functions? For each one that is, find the jumps, and say whether it has a density.

1. $F(x) = \frac{1}{1 + e^{-x}}$.
2. $F(x) = 0$ for $x \le 0$ and $F(x) = 1$ for $x > 0$.
3. $F(x) = \frac12 + \frac{1}{\pi} \arctan x$.
4. $F(x) = 0$ for $x < 0$, $F(x) = \frac{1 + x}{4}$ for $0 \le x < 1$, and $F(x) = 1$ for $x \ge 1$.
5. $F(x) = e^{-e^{-x}}$.
:::

::: exercise exr:rv-pmf-constant {level=1}
Let $p(k) = \frac{c}{k(k + 1)}$ for $k = 1, 2, 3, \ldots$.

1. Find $c$ so that $p$ is a pmf. Use $\frac{1}{k(k+1)} = \frac1k - \frac{1}{k+1}$.
2. For a random variable $X$ with the pmf $p$, find $\mathbb{P}(X \ge n)$ for each $n \ge 1$.
3. Find the smallest $n$ with $\mathbb{P}(X \le n) \ge 0.99$.
:::

::: exercise exr:rv-linear-density {level=2}
Let $X$ have the distribution function $F_X$, and let $Y = aX + b$ with $a < 0$.

1. Show that $F_Y(y) = 1 - \mathbb{P}\big(X < \frac{y - b}{a}\big)$, and write this with $F_X$ and a limit from the left.
2. Let $X$ have a continuous density $f_X$. Show that $f_Y(y) = \frac{1}{\lvert a \rvert} f_X\big(\frac{y - b}{a}\big)$ is a density of $Y$, for every $a \ne 0$.
3. A density $f$ is symmetric when $f(-x) = f(x)$ for all $x$. Show that $X$ and $-X$ then have the same distribution.
:::

::: exercise exr:rv-square-density {level=2}
Let $X$ have a density $f_X$ that is continuous on $\mathbb{R}$, and let $Y = X^2$.

1. Show that $F_Y(y) = F_X(\sqrt y) - F_X(-\sqrt y)$ for $y \ge 0$.
2. Show that $Y$ has the density
$$ f_Y(y) = \frac{f_X(\sqrt y) + f_X(-\sqrt y)}{2 \sqrt y} \quad \text{for } y > 0 , $$
and $f_Y(y) = 0$ for $y \le 0$. Check that it gives @ex:rv-square.
3. Find the density of $T^2$, where $T$ is exponential with rate 1. Here $f_T$ has a jump at 0; explain why the formula of part 2 still holds for $y > 0$.
:::

::: exercise exr:rv-max-uniforms {level=2}
Let $U_1, \ldots, U_n$ be independent random variables, each uniform on $[0, 1]$, and let $M = \max(U_1, \ldots, U_n)$ and $L = \min(U_1, \ldots, U_n)$.

1. Show that $\{M \le x\} = \{U_1 \le x\} \cap \cdots \cap \{U_n \le x\}$, and find $F_M$ and a density of $M$.
2. Find $F_L$ and a density of $L$. Use $\{L > x\}$.
3. For $n = 10$, find $\mathbb{P}(M > 0.9)$ and $\mathbb{P}(L > 0.1)$.
4. Sketch the densities of $M$ for $n = 1, 2, 5$. Where does the probability move as $n$ grows?
:::

::: exercise exr:rv-products {level=2}
Let $X$ and $Y$ be random variables on the same probability space.

1. Show that $X^2$ is a random variable, by writing $\{X^2 \le y\}$ with events of the form $\{X \le x\}$ and $\{X < x\}$.
2. Show that $XY$ is a random variable. Use $XY = \frac14 \big( (X + Y)^2 - (X - Y)^2 \big)$ and @prop:rv-sums.
3. Let $Y(\omega) \ne 0$ for all $\omega$. Show that $X / Y$ is a random variable.
:::

::: exercise exr:rv-broken-stick {level=2}
A stick of length 1 breaks at a point $U$ that is uniform on $[0, 1]$. Let $S$ be the length of the shorter piece and $L = 1 - S$ the length of the longer piece.

1. Show that $S$ is uniform on $[0, \frac12]$ and that $L$ is uniform on $[\frac12, 1]$.
2. Find the distribution function and a density of the ratio $R = S / L$.
3. Find the median of $R$. Is it the ratio of the medians of $S$ and $L$?
:::

::: exercise exr:rv-lean-cdf-limits {level=2 lean=true}
In Mathlib, a probability on $\mathbb{R}$ is a measure `μ : Measure ℝ` with the instance `IsProbabilityMeasure μ`, and `ProbabilityTheory.cdf μ` is its distribution function. Prove the two statements below. The first is part 3 of @thm:cdf-properties; look up `ProbabilityTheory.tendsto_cdf_atTop` and `ProbabilityTheory.tendsto_cdf_atBot`. For the second, use the first limit with a neighbourhood of 1.

```lean
open MeasureTheory ProbabilityTheory Filter Topology

example (μ : Measure ℝ) [IsProbabilityMeasure μ] :
    Tendsto (cdf μ) atTop (𝓝 1) ∧ Tendsto (cdf μ) atBot (𝓝 0) := by
  sorry

example (μ : Measure ℝ) [IsProbabilityMeasure μ] :
    ∃ x : ℝ, 1 / 2 < cdf μ x := by
  sorry
```

Which theorem of this chapter says that the point $x$ of the second statement gives an upper bound for the median $F^{-1}(\frac12)$?
:::

::: lean exr:rv-lean-cdf-limits
:::

::: exercise exr:rv-ecdf-compute {level=2 compute=true}
Write a program that draws $n$ waiting times with the distribution function $F(x) = 1 - e^{-x}$ by the quantile transform, and computes the distance $D_n = \sup_x \lvert F_n(x) - F(x) \rvert$ of their empirical distribution function to $F$.

1. Compute $D_n$ and $\sqrt{n} \, D_n$ for $n = 10, 100, \ldots, 10^5$. Compare with the table in @sec:rv-quantiles.
2. Make a mistake on purpose: use $-\frac12 \ln(1 - u)$ in place of $-\ln(1 - u)$. What happens to $D_n$ as $n$ grows? Find its limit by hand.
3. Explain why it is enough to evaluate $F_n - F$ at the sample points and immediately to their left.
:::

::: exercise exr:rv-cdf-determines {level=3}
Let $X$ and $Y$ have the same distribution function $F$.

1. Show that $\mu_X(I) = \mu_Y(I)$ for each interval $I$, bounded or not, open, closed or half open. Use the formulas for intervals in @sec:rv-distribution-functions.
2. Show that $\mu_X(A) = \mu_Y(A)$ for each finite union $A$ of intervals.
3. Use the continuity of probability to show that $\mu_X(O) = \mu_Y(O)$ for each open set $O \subseteq \mathbb{R}$.
:::

::: exercise exr:rv-probability-integral {level=3}
Let $X$ have a continuous distribution function $F$.

1. Show that $\mathbb{P}(F(X) \le u) = u$ for each $u \in (0, 1)$. Hint: let $x$ be the largest point with $F(x) = u$.
2. Conclude that $F(X)$ is uniform on $[0, 1]$.
3. Let $X$ be the number of heads in one toss of a fair coin, with $X = 1$ for a head and $X = 0$ for a tail. Find the distribution of $F(X)$, and show that it is not uniform.
:::

::: exercise exr:rv-jumps-countable {level=3}
Let $F$ be a distribution function.

1. Show that for each $n \ge 1$, $F$ has at most $n$ jumps of size more than $\frac1n$.
2. Conclude that the set of the points where $F$ is not continuous is finite or countable.
3. Give a distribution function whose jumps lie at all the rational numbers.
:::

::: exercise exr:rv-halflines-other {level=3}
Let $(\Omega, \mathcal{F})$ be a measurable space and $X : \Omega \to \mathbb{R}$ a function.

1. Show that $X$ is measurable if and only if $\{X < x\} \in \mathcal{F}$ for each $x \in \mathbb{R}$.
2. Show the same with $\{X > x\}$ in place of $\{X < x\}$.
3. Show that it is enough to know $\{X \le q\} \in \mathcal{F}$ for each rational number $q$.
:::

::: exercise exr:rv-quantile-properties {level=3}
Let $F$ be a distribution function with the quantile function $F^{-1}$.

1. Show that $F^{-1}$ is nondecreasing and continuous from the left.
2. Show that $F^{-1}(F(x)) \le x$ for each $x$ with $0 < F(x) < 1$, and find an example in which the inequality is strict.
3. Show that $F(F^{-1}(u)) = u$ for all $u \in (0, 1)$ if and only if $F$ is continuous.
4. Let $X$ have the distribution function $F$. Show that $\mathbb{P}(F^{-1}(F(X)) = X) = 1$.
:::

::: exercise exr:rv-cantor {level=4 source=cantor1884}
Toss a fair coin forever, as in @thm:cp-coin-tossing. Let $B_k = 1$ if toss $k$ is a head and $B_k = 0$ otherwise, and let
$$ X = \sum_{k=1}^{\infty} \frac{2 B_k}{3^k} . $$
The point $X$ has the digits 0 and 2 in base 3, chosen by the coin.

1. Show that $X$ is a random variable with values in $[0, 1]$.
2. Let $C_n$ be the union of the $2^n$ closed intervals of length $3^{-n}$ that remain after $n$ steps of removing middle thirds from $[0, 1]$. Show that $\mathbb{P}(X \in C_n) = 1$ for each $n$.
3. Show that $\mathbb{P}(X = x) = 0$ for each $x$, so that $F_X$ is continuous.
4. Show that $X$ has no density. Hint: if $f$ were a density, compare $\int_{C_n} f$ with the total length $(\frac23)^n$ of $C_n$.
5. Show that $F_X$ is the function of @fig:rv-cantor: for $x = \sum_k 2 b_k 3^{-k}$ with $b_k \in \{0, 1\}$, $F_X(x) = \sum_k b_k 2^{-k}$.
:::

## Talk about it

- A random variable is neither random nor a variable. Explain the name to a friend who knows functions, and say what is random about it.
- Two students answer the question "what is the distribution of the sum of two dice?". One draws a table of 11 probabilities, the other a step function. Are both answers complete? Which one would you use to find $\mathbb{P}(S \le 7)$, and which to find $\mathbb{P}(S = 7)$?
- The Cantor distribution is continuous but has no density. Does it matter for applications that such distributions exist? Think of a measurement that a computer stores with finitely many digits.
- The quantile transform turns one uniform number into a number with any distribution. Why do programs still use other methods for some distributions? Think about distributions whose quantile function has no formula.
