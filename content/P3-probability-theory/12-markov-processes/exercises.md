---
title: Exercises
---

::: exercise exr:mkv-ar1-square {level=1}
Let $P$ be the kernel of the AR(1) chain of @ex:mkv-ar1, and let $f(y) = y^2$ and $g(y) = y^4$.

1. Find $P^n f$ by applying $Pf(x) = a^2 x^2 + 1$ $n$ times, and check it against the law $P^n(x, \cdot)$.
2. Find $Pg$.
:::

::: exercise exr:mkv-no-arrival {level=1}
Let $(N_t)$ be a Poisson process of rate $\lambda$, and fix $s, t > 0$.

1. Find the probability of no arrival in $[s, s + t]$.
2. Show that $\mathbb{P}(N_t \ge 2) / t \to 0$ as $t \to 0$.
:::

::: exercise exr:mkv-order-mean {level=1}
Given $N_t = n$, find $\mathbb{E}[T_k]$ for $k = 1, \ldots, n$.
:::

::: exercise exr:mkv-two-state-q {level=1}
A machine works for a time with the law $\operatorname{Exp}(\alpha)$, and then it is repaired in a time with the law $\operatorname{Exp}(\beta)$, and so on. Write its Q-matrix on $\{0, 1\}$, with $0$ for working. Find the jump matrix and the stationary law.
:::

::: exercise exr:mkv-ar1-stationary {level=2}
In the AR(1) chain of @ex:mkv-ar1, let $\pi = \mathcal{N}(0, 1/(1 - a^2))$ for $\lvert a \rvert < 1$.

1. Show with @thm:chf-levy-continuity that $P^n(x, \cdot)$ converges weakly to $\pi$ for each $x$.
2. Deduce that $\pi$ is the only stationary law.
3. Show that there is no stationary law for $a = 1$.
:::

::: exercise exr:mkv-superposition-race {level=2}
Let $N^1$ and $N^2$ be independent Poisson processes of the rates $\lambda_1$ and $\lambda_2$. Show that the number $K$ of arrivals of $N^1$ before the first arrival of $N^2$ has $\mathbb{P}(K = k) = r^k (1 - r)$, $k \ge 0$, with $r = \lambda_1 / (\lambda_1 + \lambda_2)$.
:::

::: exercise exr:mkv-two-state-exp {level=2}
For the Q-matrix of @exr:mkv-two-state-q, show that $Q^2 = -(\alpha + \beta) Q$. Deduce
$$ e^{tQ} = I + \frac{1 - e^{-(\alpha + \beta) t}}{\alpha + \beta} Q , $$
and find $P_{00}(t)$ and its limit.
:::

::: exercise exr:mkv-mm1-line {level=2}
In the M/M/1 queue with $\rho < 1$, let $L_q$ be the stationary mean number of customers who wait, not counting the one in service. Find $L_q$ and the mean wait $W_q$ before the service starts. Check that $L_q = \lambda W_q$, and evaluate both for $\lambda = 2$ and $\mu = 3$.
:::

::: exercise exr:mkv-expected-exit {level=2}
For the walk on $\{0, \ldots, 6\}$ with up steps of probability $p = 0.4$, let $g(i) = \mathbb{E}_i[H_A]$ with $A = \{0, 6\}$. Use @prop:mkv-chain-martingale to show that a bounded $g$ with $g(0) = g(6) = 0$ and $g - Pg = 1$ on $\{1, \ldots, 5\}$ equals this mean. Find $g$ and $g(3)$.
:::

::: exercise exr:mkv-inspection-limit {level=2}
Let $L_t$ be the gap that covers $t$, as in @prop:mkv-inspection, and let $g(x) = \lambda e^{-\lambda x}$ be the density of a typical gap.

1. Show that $L_t$ converges in law, as $t \to \infty$, to the law with the density $\lambda^2 x e^{-\lambda x}$.
2. Show that this limit density equals $x g(x) / \int_0^\infty y g(y) \, dy$, and explain the factor $x$.
:::

::: exercise exr:mkv-restart-route {level=3}
Let $S$ be countable, and let $\tau$ be a stopping time, such as the first hitting time $H_B$ of a set $B$. Prove the strong Markov property for $\tau$ from P1, @prop:markov-restart, without the canonical space: show that for $A \in \mathcal{F}_\tau$ and states $y, z_1, \ldots, z_m$,
$$ \mathbb{P}(A, \tau < \infty, X_\tau = y, X_{\tau + i} = z_i \text{ for } 1 \le i \le m) = \mathbb{P}(A, \tau < \infty, X_\tau = y) \, \mathbb{P}_y(X_i = z_i \text{ for } 1 \le i \le m) . $$
:::

::: exercise exr:mkv-grid-route {level=3}
This exercise proves @thm:mkv-poisson-increments a second way, from the Bernoulli grid of P1, Chapter 5. For $m \ge 1$ toss a coin with the success probability $\lambda / m$ in each slot $((j-1)/m, j/m]$. Let $N^{(m)}_t$ count the successes in the slots inside $[0, t]$, and let $T^{(m)}_n$ be the right end of the slot of the $n$-th success.

1. Show that for $0 = t_0 < t_1 < \cdots < t_k$ the increments of $N^{(m)}$ converge in law to independent $\operatorname{Poisson}(\lambda (t_i - t_{i-1}))$ variables (P1, @thm:poisson-limit).
2. Show that $(T^{(m)}_1, \ldots, T^{(m)}_K)$ converges in law to the arrival times $(T_1, \ldots, T_K)$ of @eq:mkv-gaps, for each $K$.
3. Deduce parts 2 and 3 of @def:mkv-poisson-process for the process built from @eq:mkv-gaps, with @thm:wconv-portmanteau.
:::

::: exercise exr:mkv-colouring {level=3}
Prove the colouring theorem. Each point of a Poisson process of rate $\lambda$ gets one of $m$ colours, with the probabilities $p_1, \ldots, p_m$, independently. Show that the points of the $m$ colours form independent Poisson processes of the rates $p_1 \lambda, \ldots, p_m \lambda$.
:::

::: exercise exr:mkv-finite-queue {level=3}
1. Let $Q$ be a Q-matrix on a finite set $S$ and let $\pi Q = 0$. Show that for each $C \subseteq S$ the flow out of $C$ equals the flow in: $\sum_{x \in C, \, y \notin C} \pi(x) q(x, y) = \sum_{x \notin C, \, y \in C} \pi(x) q(x, y)$. Deduce @prop:mkv-birth-death-stationary on $\{0, \ldots, N\}$ with $C = \{0, \ldots, k\}$.
2. The M/M/1/N queue turns away the customers who find $N$ in the system. Find its stationary law $\pi_N$, the stationary probability that it turns an arrival away, and the limit of $\pi_N$ as $N \to \infty$ for $\rho < 1$. What is the law when $\lambda = \mu$?
:::

::: exercise exr:mkv-erlang1909 {level=4 source=erlang1909}
Read Erlang's paper of 1909 on telephone calls. What does he assume about the times of the calls, and what does he prove about the number of calls in an interval? Restate his result with @def:mkv-poisson-process and @thm:mkv-poisson-increments.
:::

::: exercise exr:mkv-kolmogorov1931 {level=4 source=kolmogorov1931b}
Kolmogorov's paper of 1931 sets up processes in continuous time by their transition functions. Find the forward and backward equations in it, and compare them with @prop:mkv-forward-backward. Which conditions does he put on the transition functions?
:::

::: exercise exr:mkv-gillespie-compute {level=2 compute=true}
Use `Gillespie`, `TimeFractions` and `Stationary` of `examples/P3/markov` with the Q-matrix of @eq:mkv-q3.

1. Run the chain from the state $1$ (index $0$ in Go) up to $T = 10^4$ with the seeds $1$ to $5$, and compare the time fractions with $\pi$.
2. Count the jumps per unit time, and compare with $\sum_x \pi(x) q(x)$.
3. Repeat part 1 with $T = 10^2$, $10^3$ and $10^5$. How does the largest error change with $T$?
:::

::: exercise exr:mkv-lean-poisson-sum {level=2 lean=true}
Mathlib proves that the sum of two independent Poisson variables is Poisson as `ProbabilityTheory.IndepFun.hasLaw_add_poissonMeasure`. By @prop:mkv-superposition this is the count at the time $1$ of two merged processes. Prove the case of the rates $2$ and $3$.

```lean
open MeasureTheory ProbabilityTheory Real
open scoped NNReal Nat

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} {X Y : Ω → ℕ}
    (hXY : IndepFun X Y P) (hX : HasLaw X Po(2) P) (hY : HasLaw Y Po(3) P) (k : ℕ) :
    P.real {ω | X ω + Y ω = k} = exp (-5) * 5 ^ k / k ! := by
  sorry
```
:::
