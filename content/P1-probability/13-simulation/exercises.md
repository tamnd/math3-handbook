---
title: Exercises
---

::: exercise exr:sim-inverse-practice {level=1}
Find the quantile function $F^{-1}$ and the sample for $u = 0.25$ by the inverse transform for each law.

1. The density $f(x) = 2x$ on $[0, 1]$.
2. The Cauchy law, with $F(x) = \frac12 + \frac1\pi \arctan x$ on $\mathbb{R}$.
3. The logistic law, with $F(x) = 1 / (1 + e^{-x})$ on $\mathbb{R}$.
:::

::: exercise exr:sim-lcg-hand {level=1}
Run the generator $x_{k+1} = a x_k \bmod 7$ from the seed 1, first with $a = 3$ and then with $a = 2$. Find the period in each case. What happens from the seed 0? Which multipliers $a$ in $\{1, \dots, 6\}$ give the period 6?
:::

::: exercise exr:sim-discrete-order {level=1}
A law on $\{1, 2, 3, 4\}$ has $p(k) = k / 10$.

1. Draw it by the table method of @sec:sim-discrete for $U = 0.35$ and $U = 0.72$.
2. Find the mean number of comparisons of the linear search when the values are tested in the order 1, 2, 3, 4, and when they are tested in the order 4, 3, 2, 1.
:::

::: exercise exr:sim-sample-size {level=1}
A simulation estimates a probability $p$ near $0.3$. How many samples give a 95 percent confidence interval of the half-width $0.005$? How many are enough for every $p$? How does the number change when the half-width is halved?
:::

::: exercise exr:sim-chi-squared-hand {level=1}
A sampler of the law $(0.5, 0.3, 0.2)$ on $\{0, 1, 2\}$ gives the counts $(540, 280, 180)$ in 1000 draws. Compute $X^2$ of @def:sim-chi-squared. Does the test reject the law at the level $0.05$?
:::

::: exercise exr:sim-alias-hand {level=2}
Build the alias table of the law $\left(\frac12, \frac13, \frac1{12}, \frac1{12}\right)$ on $\{0, 1, 2, 3\}$ by @alg:alias-method, taking the last element of each list as the Go code does. Check with @eq:sim-alias-law that the table gives the law.
:::

::: exercise exr:sim-truncated {level=2}
Let $f$ be a density and $A$ a set with $\mathbb{P}_f(A) = q > 0$. The truncated law has the density $f(x) \mathbf{1}_A(x) / q$.

1. Show that the program "draw from $f$ until the value is in $A$" is the rejection sampler with $g = f$ and $M = 1/q$. Find the mean number of rounds.
2. For $\mathcal N(0, 1)$ and $A = (3, \infty)$, find the mean number of rounds.
3. Take the proposal $Y = 3 + E$ with $E \sim \operatorname{Exp}(3)$. Show that the best envelope gives the acceptance probability $e^{-(Y - 3)^2/2}$ for the proposal $Y$. The rate of acceptance is about $0.914$; derive it from $\Phi$.
:::

::: exercise exr:sim-antithetic-square {level=2}
Estimate $\int_0^1 u^2 \, du = \frac13$ with $2n$ uniform numbers.

1. Find the variance of the plain estimator.
2. Find the variance of the antithetic estimator with $n$ pairs, and the ratio of the two.
3. Repeat for $h(u) = (u - \frac12)^2$. Why does @prop:sim-antithetic not help here?
:::

::: exercise exr:sim-metropolis-hand {level=2}
Let $\pi(i) \propto i$ on $\{1, 2, 3, 4\}$. The proposal moves to $i - 1$ or $i + 1$ with the probability $\frac12$ each, and a proposal outside $\{1, 2, 3, 4\}$ is rejected. Write the transition matrix of @alg:metropolis. Check detailed balance, and say why the chain converges to $\pi$.
:::

::: exercise exr:sim-ks-hand {level=2}
Let $x_{(1)} \le \dots \le x_{(n)}$ be a sorted sample and $F$ a continuous distribution function.

1. Show that
$$ D_n = \max_{1 \le k \le n} \max\Big( \frac kn - F(x_{(k)}), \ F(x_{(k)}) - \frac{k - 1}n \Big) . $$
2. Compute $D_4$ for the sample $(0.9, 0.1, 0.4, 0.35)$ against the uniform law on $[0, 1]$.
:::

::: exercise exr:sim-lean {level=2 lean=true}
In Mathlib, `volume` on `ℝ` is the Lebesgue measure, and the uniform number $U$ is a point of `Set.Ioc 0 1` under `volume`. Prove the step of @thm:inverse-transform that needs measure: if $G$ satisfies the switching rule $G(u) \le x \iff u \le F(x)$ on $(0, 1]$ and $F \le 1$, then the set where $G(U) \le x$ has the measure $F(x)$.

```lean
open MeasureTheory Set

example (F G : ℝ → ℝ) (hF : ∀ x, F x ≤ 1)
    (hG : ∀ u ∈ Ioc (0 : ℝ) 1, ∀ x, G u ≤ x ↔ u ≤ F x) (x : ℝ) :
    volume {u : ℝ | u ∈ Ioc 0 1 ∧ G u ≤ x} = ENNReal.ofReal (F x) := by
  sorry
```
:::

::: exercise exr:sim-envelope-compute {level=2 compute=true}
Use the function `Reject` of `examples/P1/sampling` to sample $\operatorname{Beta}(2, 4)$ with the uniform proposal, once with the right constant $M = 2.109375$ and once with $M = 1.5$, which breaks @eq:sim-envelope near the mode. Draw $10^5$ samples each time and compare the means and the distances $D_n$ with the bound $1.36 / \sqrt n$. Which law does the second sampler draw?
:::

::: exercise exr:sim-metropolis-compute {level=2 compute=true}
Run the Metropolis chain of `examples/P1/sampling` on the two humps of @ex:sim-two-humps with $w = 0.5$ and $w = 2.5$, for $2 \cdot 10^5$ steps. Drop 1000 steps, and compare the naive standard error with the error of `BatchMeans` with 20 batches. A run of $n$ correlated states is worth $n_{\text{eff}} = n \, (\text{naive SE} / \text{batch SE})^2$ independent samples. Compute $n_{\text{eff}}$ for both step sizes.
:::

::: exercise exr:sim-rejection-general {level=3}
Prove two extensions of @thm:rejection-correct.

1. Discrete laws: let $p$ and $q$ be laws on a countable set with $p(x) \le M q(x)$ for all $x$. Accept the proposal $Y \sim q$ when $V M q(Y) \le p(Y)$, with $V$ uniform. Show that the output has the law $p$ and that the rate of acceptance is $\frac1M$.
2. Unnormalized densities: let $\tilde f = c f$ with an unknown constant $c > 0$, and $\tilde f \le \tilde M g$. Accept when $V \tilde M g(Y) \le \tilde f(Y)$. Show that the output has the density $f$, and find the rate of acceptance.
:::

::: exercise exr:sim-box-muller-full {level=3}
Prove @thm:box-muller in the other direction. Write the inverse map $(z_1, z_2) \mapsto (u_1, u_2)$ with $u_1 = e^{-(z_1^2 + z_2^2)/2}$ and $u_2 = \theta / (2\pi)$, where $\theta \in [0, 2\pi)$ is the angle of $(z_1, z_2)$. Compute its Jacobian determinant, and get the density of $(Z_1, Z_2)$ with @thm:jd-change-of-variables.
:::

::: exercise exr:sim-polar-method {level=3}
In @ex:sim-polar-method, let $(V_1, V_2)$ be uniform in the unit disk without its center, and write $V_1 = \sqrt S \cos \Theta$, $V_2 = \sqrt S \sin \Theta$.

1. Show that $S$ is uniform on $(0, 1)$, that $\Theta$ is uniform on $[0, 2\pi)$, and that they are independent.
2. Conclude with @thm:box-muller that the polar method returns two independent standard normal numbers.
3. Show that the mean number of uniform pairs per output pair is $\frac4\pi$.
:::

::: exercise exr:sim-control-optimal {level=3}
Prove @eq:sim-control. Then take $h(u) = e^u$ and $c(u) = u$ with $U$ uniform on $(0, 1)$. Compute $b^*$ and $\rho_{hc}^2$, and check the claim that the control removes 98 percent of the variance.
:::

::: exercise exr:sim-hastings {level=3}
Let $\pi > 0$ be a law on a finite set and $Q$ a transition matrix with $Q(i, j) > 0$ exactly when $Q(j, i) > 0$. From $i$, propose $j$ with the probability $Q(i, j)$ and accept it with the probability
$$ a(i, j) = \min\Big( 1, \frac{\pi(j) \, Q(j, i)}{\pi(i) \, Q(i, j)} \Big) . $$
Show that the chain satisfies detailed balance with $\pi$, so that $\pi$ is stationary by @prop:detailed-balance-stationary. Show that the algorithm needs $\pi$ only up to a constant.
:::

::: exercise exr:sim-importance {level=3}
Importance sampling. Let $f$ and $g$ be densities with $g > 0$ where $h f \ne 0$, and let $Y_1, \dots, Y_n$ be independent with the density $g$.

1. Show that $\hat\theta = \frac1n \sum_k h(Y_k) f(Y_k) / g(Y_k)$ is an unbiased estimator of $\theta = \mathbb{E}_f[h(X)]$, and find its variance.
2. For $h \ge 0$ and $\theta > 0$, show that $g = h f / \theta$ gives the variance 0. Why can a program not use this $g$?
3. Let $p = \mathbb{P}(Z > 4) \approx 3.167 \cdot 10^{-5}$ for $Z \sim \mathcal N(0, 1)$. With $g$ the density of $\mathcal N(4, 1)$, show that the weight is $f(y) / g(y) = e^{8 - 4y}$. Show that the variance of one term is $e^{16} (1 - \Phi(8)) - p^2$. Compare the number of samples for a relative error of 10 percent with the plain estimator.
:::

::: exercise exr:sim-alias-split {level=3}
Prove that @alg:alias-method ends with a correct table, and that at most $n - 1$ columns have an alias different from their own value. Hint: show that the heights of the columns that are not yet finished always add up to their number.
:::

::: exercise exr:sim-randu-planes {level=4}
This exercise studies RANDU, $x_{k+1} = 65539 \, x_k \bmod 2^{31}$, after Marsaglia [@marsaglia1968].

1. Derive @eq:sim-randu-planes, and show that the integer $c$ is one of $-5, \dots, 9$.
2. Show that the distance between two neighbouring planes $9x - 6y + z = c$ is $1 / \sqrt{118}$.
3. For uniform independent $U_0, U_1, U_2$, the sum $S = 9 U_0 - 6 U_1 + U_2$ has a density $f_S$. Explain why the share of the RANDU triples on the plane $c$ should be close to $f_S(c)$. Compute $f_S(-5)$ and $f_S(2)$, and compare them with the counts 9356 and 111655 of $10^6$ triples in @sec:sim-testing.
4. Marsaglia proved that the triples of any linear congruential generator with the modulus $m$ lie on at most $(6m)^{1/3}$ parallel planes. Compute this bound for $m = 2^{31}$ and compare it with 15.
:::
