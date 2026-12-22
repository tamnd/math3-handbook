---
title: Exercises
---

::: exercise exr:drift-two-servers {level=1}
With two servers the queue is $X_{n+1} = \max(X_n - 2, 0) + A_{n+1}$, where the arrivals are Poisson with the mean $\rho$.

1. Find the drift of $V(x) = x$ at $0$, at $1$ and at $x \ge 2$ for $\rho = 1.5$.
2. Show that the chain is positive recurrent for $\rho < 2$.
3. Let $\rho = 1.5$ and $F = \{0, 1\}$. Show with Wald's identity that $\mathbb{E}_{10}[\tau_F]$ lies between $18$ and $20$.
:::

::: exercise exr:drift-walk-numbers {level=1}
Let $p = 0.7$ in the reflected walk. Find the probability that the walk hits $0$ from $4$, the probability that it returns to $0$ from $0$, and the mean number of returns to $0$.
:::

::: exercise exr:drift-maximum {level=1}
Let $P$ be irreducible on a finite set $S$.

1. Show that each harmonic function is constant, without martingales. Look at a state where the function is largest.
2. Show that each superharmonic function is constant.
3. Which step fails for an infinite set $S$?
:::

::: exercise exr:drift-walk-mean {level=1}
Let $p < \frac12$ in the reflected walk @eq:cmc-reflected-walk. Use $V(x) = x^2$ and @thm:drift-comparison to bound the mean of its stationary law. Compare the bound with the exact mean, and compute both for $p = 0.4$.
:::

::: exercise exr:drift-uniqueness {level=2}
Let $A \subseteq S$ be nonempty. For a bounded function $\varphi$ on $A$, consider the bounded functions $f$ on $S$ that are harmonic off $A$ with $f = \varphi$ on $A$. Show that there is exactly one such $f$ for every bounded $\varphi$ if and only if $\mathbb{P}_x(\tau_A < \infty) = 1$ for all $x$.
:::

::: exercise exr:drift-outward-bounded {level=2}
Consider the outward walk of @ex:drift-outward, with the function $h$ of @eq:drift-outward.

1. Show that every harmonic function of this walk is of the form $\alpha + \beta h$. So all its harmonic functions are bounded.
2. Find the probability that the walk from $-3$ goes to $+\infty$.
3. The walk on $\mathbb{Z}$ with the constant probability $p = 0.6$ has the harmonic function $(\frac23)^x$. Why does this not contradict its Liouville property?
:::

::: exercise exr:drift-least {level=2}
Let $F \subseteq S$ be finite and nonempty.

1. Show that $V(x) = \mathbb{E}_x[\tau_F]$ is the smallest function $V : S \to [0, \infty]$ with $PV \le V - 1$ off $F$.
2. For the reflected walk with $p = 0.4$ and $F = \{0\}$, find all functions $V \ge 0$ with $PV = V - 1$ off $F$. Which is the smallest?
:::

::: exercise exr:drift-general-arrivals {level=2}
In the queue @eq:drift-queue let the arrivals have any law on $\mathbb{N}$ with the mean $\rho < 1$ and the variance $\sigma^2 < \infty$, such that the chain is irreducible on $\mathbb{N}$.

1. Show that $\pi(0) = 1 - \rho$ and
$$ \sum_x x \, \pi(x) \le \frac{\rho}{2} + \frac{\sigma^2}{2 (1 - \rho)} . $$ {#eq:drift-general-mean}
2. Let $\mathbb{E}[A_1^3] < \infty$. Use $V(x) = x^3$ to show that $\sum_x x^2 \pi(x) < \infty$, and deduce that @eq:drift-general-mean is an equality.
3. Let $A_1$ be $2$ with the probability $0.4$ and $0$ with $0.6$. Compare the mean line with the Poisson case of the same load.
:::

::: exercise exr:drift-tail {level=2}
For the queue @eq:drift-queue with $\rho < 1$ use $V(x) = \rho^{-x}$ and @eq:drift-queue-geometric to show that
$$ \sum_x \rho^{-x} \pi(x) \le \frac{(1 - \rho)^2 e^{1 - \rho}}{1 - \rho \, e^{1 - \rho}} . $$
Deduce a bound on $\pi(\{k, k + 1, \ldots\})$, and compute it for $\rho = 0.8$ and $k = 20$.
:::

::: exercise exr:drift-plane {level=3}
Let $V(x) = (\log |x|)^{1/2}$ for $x \in \mathbb{Z}^2$ with $x \ne 0$, and $V(0) = 0$. Show that the drift of $V$ for the simple random walk is negative for all large $|x|$. Deduce that the walk on $\mathbb{Z}^2$ is recurrent, without counting paths. Why is $\log |x|$ a worse choice?
:::

::: exercise exr:drift-green {level=3}
Let $P$ be irreducible and transient, and let $G(x, y) = \sum_{n \ge 0} P^n(x, y)$ be the mean number of visits to $y$ from $x$.

1. Show that $x \mapsto G(x, y)$ is bounded, harmonic off $y$, superharmonic and not constant.
2. Deduce that an irreducible chain is recurrent if and only if every bounded superharmonic function is constant. Compare this with @prop:drift-liouville, whose converse is false.
3. For the walk on $\mathbb{Z}$ with the constant probability $p = 0.6$ of a step up, find $G(x, 0)$ for each $x$. Check the drift at $0$.
:::

::: exercise exr:drift-finite-range {level=3}
Let $\xi_1, \xi_2, \ldots$ be i.i.d. steps in $\mathbb{Z}^d$ with finitely many values, the mean $0$ and the covariance matrix $\sigma^2 I$ with $\sigma^2 > 0$. Let the walk $X_n = x + \xi_1 + \cdots + \xi_n$ be irreducible on $\mathbb{Z}^d$, with $d \ge 3$. Show that it is transient.
:::

::: exercise exr:drift-reducible {level=3}
Let $F$, $V$ and $\varepsilon$ satisfy @eq:drift-foster, but let $P$ be any transition matrix, not necessarily irreducible.

1. Show that there is at least one closed class of positive recurrent states.
2. Show that there are at most $|F|$ closed classes, and that each of them is positive recurrent.
3. Show that from each start the chain enters one of them almost surely.
:::

::: exercise exr:drift-log-correction {level=3}
Let the chain of @prop:drift-birth-death have, for all large $x$, the probability of a step up
$$ p_x = \frac12 + \frac{1}{4x} + \frac{c}{x \log x} . $$
Use $V(x) = (\log x)^\beta$ to show that the chain is recurrent for $c < \frac14$ and transient for $c > \frac14$.
:::

::: exercise exr:drift-foster-queue {level=4 source=foster1953}
Let the arrivals in @eq:drift-queue have the law $a_k = \mathbb{P}(A_1 = k)$ with $a_0 > 0$, $a_0 + a_1 < 1$ and a finite mean $\rho$. Let $a(s) = \sum_k a_k s^k$ for $0 \le s \le 1$.

1. Show that the chain is irreducible, and that it is positive recurrent for $\rho < 1$, null recurrent for $\rho = 1$ and transient for $\rho > 1$.
2. For $\rho < 1$ show that $a(s) > s$ for $0 \le s < 1$, and that the generating function of the stationary law is
$$ \sum_x \pi(x) s^x = (1 - \rho) \, \frac{(1 - s) \, a(s)}{a(s) - s} , \qquad 0 \le s < 1 . $$ {#eq:drift-generating}
3. For Poisson arrivals deduce $\pi(1) = (1 - \rho)(e^\rho - 1)$, and compute it for $\rho = 0.8$.
:::

::: exercise exr:drift-general-state {level=4 source=meyn2009}
Drift conditions work for chains on a general state space, when a set $C$ from which the chain forgets its start replaces the finite set. Here is a case on $\mathbb{R}$. Let $0 < |a| < 1$, let $\xi_1, \xi_2, \ldots$ be independent standard normal variables, and let $X_{n+1} = a X_n + \xi_{n+1}$.

1. For $V(x) = 1 + x^2$ show that $\mathbb{E}_x[V(X_1)] = a^2 V(x) + 2 - a^2$.
2. Let $a^2 < \lambda < 1$ and $C = \{x : V(x) \le (2 - a^2)/(\lambda - a^2)\}$. Show that $\mathbb{E}_x[V(X_1)] \le \lambda V(x) + (2 - a^2) \mathbf{1}_C(x)$ and $\mathbb{E}_x[\lambda^{-\tau_C}] \le V(x)$.
3. Show that there are $\delta > 0$ and a probability $\nu$ on $\mathbb{R}$ with $\mathbb{P}_x(X_1 \in B) \ge \delta \nu(B)$ for all $x \in C$ and all Borel sets $B$.
4. Show that the normal law $\pi$ with the mean $0$ and the variance $1/(1 - a^2)$ is stationary, and that the law of $X_n$ converges weakly to $\pi$ from each start. Compare $\int V \, d\pi$ with the bound $(2 - a^2)/(1 - \lambda)$ that @thm:drift-comparison suggests.
:::

::: exercise exr:drift-compute {level=2 compute=true}
Take the queue with $\rho = 0.95$ from $x = 50$.

1. Use `MeanTimeToEmpty` of `examples/P4/drift` with $10^4$ runs to estimate $\mathbb{E}_{50}[\tau_0]$, and compare with @eq:drift-queue-empty.
2. Show that the variance of $\tau_0$ under $\mathbb{P}_x$ is $x \rho / (1 - \rho)^3$. Is the difference in part 1 typical?
3. How many runs give a standard error of $1$ step?
:::

::: exercise exr:drift-lean-supermartingale {level=2 lean=true}
The proof of @lem:drift-supermartingale uses the convergence of nonnegative supermartingales. Mathlib states the convergence theorem for submartingales that are bounded in $L^1$, as `MeasureTheory.Submartingale.exists_ae_tendsto_of_bdd`. Derive the version for nonnegative supermartingales.

```lean
import Mathlib.Probability.Martingale.Convergence
open MeasureTheory Filter Topology

example {Ω : Type*} {m0 : MeasurableSpace Ω} {μ : Measure Ω} [IsFiniteMeasure μ]
    {ℱ : Filtration ℕ m0} {f : ℕ → Ω → ℝ} (hf : Supermartingale f ℱ μ)
    (h0 : ∀ n ω, 0 ≤ f n ω) :
    ∀ᵐ ω ∂μ, ∃ c, Tendsto (fun n => f n ω) atTop (𝓝 c) := by
  sorry
```
:::
