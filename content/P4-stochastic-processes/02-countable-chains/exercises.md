---
title: Exercises
---

::: exercise exr:cmc-rain-spells-law {level=1}
In the rain chain @eq:cmc-rain-chain, a wet spell is a maximal run of wet days.

1. Find the law of the length of a wet spell, and its mean. Compare the mean with the mean $1.97$ of the $263$ complete wet spells of the record.
2. Do the same for the dry spells, with the mean $7.17$ of the $241$ complete dry spells.
3. The longest dry spell of the record has $44$ days. Find the probability that a dry spell of the chain has $44$ days or more, and the expected number of such spells among $241$.
:::

::: exercise exr:cmc-walk-transient {level=1}
Let $0 < p < 1$ with $p \ne \frac12$, and let $q = 1 - p$. For the walk on $\mathbb{Z}$ with $P(x, x + 1) = p$ and $P(x, x - 1) = q$, show that $P^{2n}(0, 0) = \binom{2n}{n} (pq)^n \le (4pq)^n$. Deduce with P1, @thm:recurrence-criterion that the walk is transient, without the strong law.
:::

::: exercise exr:cmc-two-step {level=1}
Let $(X_n)$ be the rain chain @eq:cmc-rain-chain. Show that $Y_n = X_{2n}$ is a Markov chain with the matrix $P^2$. Find $P^2(0, 1)$ and $P^2(1, 1)$, and show that $Y$ has the same stationary law as $X$.
:::

::: exercise exr:cmc-finite-recurrent {level=1}
Let $P$ be a chain on a finite set $S$.

1. Show that some state is recurrent.
2. Show that each closed class is recurrent.
3. Deduce with @thm:cmc-positive-recurrence and P1, @thm:stationary-exists-unique that an irreducible chain on $S$ is positive recurrent.
:::

::: exercise exr:cmc-reflected-walk {level=2}
Let $P$ be the reflected walk @eq:cmc-reflected-walk.

1. Let $p > \frac12$. Run the walk on $\mathbb{Z}$ of @prop:cmc-transient-invariant with the same steps. Show that the reflected walk is at least as high, and deduce that it is transient.
2. Let $p = \frac12$, and let $(S_n)$ be the simple random walk on $\mathbb{Z}$. Put $g(x) = x$ for $x \ge 0$ and $g(x) = -1 - x$ for $x < 0$. Show that $g(S_n)$ is the reflected walk.
3. Deduce that for $p = \frac12$ the reflected walk is recurrent, and that the counting measure is invariant. Show that it is null recurrent.
:::

::: exercise exr:cmc-ehrenfest {level=3 source=ehrenfest1907}
In the Ehrenfest chain with $N$ balls, the state is the number of balls in the first urn. At each step one of the $N$ balls is chosen uniformly and moved to the other urn. Its stationary law is $\pi(k) = \binom{N}{k} 2^{-N}$ (P1, @ex:markov-ehrenfest-stationary).

1. Find the mean return time to $N$ and to $N/2$, for $N$ even.
2. For $N = 10$, compare them with the simulated means $1023.0$ over $3000$ returns to $10$ and $4.06$ over $10^5$ returns to $5$.
3. For $N = 100$ with one step per second, how long is the mean return time to $N$, in years?
:::

::: exercise exr:cmc-dry-counter {level=2}
Let $(X_n)$ be the rain chain with a wet start, $X_0 = 1$, and let $Z_n$ be the number of dry days since the last wet day, with $Z_n = 0$ when the day $n$ is wet.

1. Show that $(Z_n)$ is a Markov chain on $\mathbb{N}$, with $P(0, 0) = 1 - b$, $P(0, 1) = b$, $P(k, 0) = a$ and $P(k, k + 1) = 1 - a$ for $k \ge 1$.
2. Find its stationary law, and check that $\pi(0) = 269/1343$.
3. Find the stationary mean of $Z_n$.
:::

::: exercise exr:cmc-all-invariant {level=2}
For the walk on $\mathbb{Z}$ of @prop:cmc-transient-invariant with $p \ne \frac12$, show that each invariant measure is $\alpha \lambda_1 + \beta \lambda_2$ with $\alpha, \beta \ge 0$. What changes for $p = \frac12$?
:::

::: exercise exr:cmc-lazy {level=2}
Let $P$ be irreducible on $S$.

1. Show that if $P(x, x) > 0$ for one $x$, then $P$ is aperiodic.
2. Let $Q = \frac12 (I + P)$. Show that $Q$ is irreducible and aperiodic, and that $\pi Q = \pi$ if and only if $\pi P = \pi$.
3. Let $P$ be positive recurrent with stationary law $\pi$. Deduce that $Q^n(x, y) \to \pi(y)$ for all $x, y$, also when $P$ is periodic.
:::

::: exercise exr:cmc-descent {level=2}
Let $P$ be the reflected walk @eq:cmc-reflected-walk with $p < \frac12$, and let $k \ge 1$.

1. Show that before $\tau_0$ the walk from $k$ moves as the walk on $\mathbb{Z}$ with the same steps.
2. Use Wald's identity (P3, @thm:mart-wald) to show that $\mathbb{E}_k[\tau_0] = k / (1 - 2p)$.
3. Check that this agrees with @eq:cmc-reflected-m0, and with the $200$ steps of @pit:cmc-slow-start.
:::

::: exercise exr:cmc-pairs {level=3}
Let $P$ be irreducible and positive recurrent on $S$ with stationary law $\pi$, and let $S_2 = \{(x, y) : P(x, y) > 0\}$.

1. Show that $Y_k = (X_k, X_{k+1})$ is an irreducible chain on $S_2$, with the stationary law $\pi_2(x, y) = \pi(x) P(x, y)$.
2. Deduce that $\frac1n \sum_{k < n} g(X_k, X_{k+1}) \to \sum_{x, y} \pi(x) P(x, y) \, g(x, y)$ almost surely for each bounded $g$, from each start.
3. Let $N_n(x, y)$ count the steps $k < n$ from $x$ to $y$, and $N_n(x) = \sum_y N_n(x, y)$. Show that $N_n(x, y) / N_n(x) \to P(x, y)$. Explain why this justifies the estimates $a$ and $b$ of @sec:cmc-opening.
4. For the rain chain, compare $\pi_2(0, 0)$ with the fraction of dry pairs among the $2678$ pairs of the record. Why is this agreement no test of the model?
:::

::: exercise exr:cmc-birth-death-recurrence {level=3}
Let $P$ be the birth and death chain @eq:cmc-birth-death with $p_k > 0$ for $k \ge 0$ and $q_k > 0$ for $k \ge 1$. Let $\rho_0 = 1$ and $\rho_j = \prod_{i=1}^{j} q_i / p_i$.

1. Let $\varphi(k) = \sum_{j < k} \rho_j$. Show that $P\varphi(k) = \varphi(k)$ for $k \ge 1$.
2. Let $0 < k < n$. Show that $\mathbb{P}_k(\tau_0 < \tau_n) = 1 - \varphi(k) / \varphi(n)$.
3. Deduce that the chain is recurrent if and only if $\sum_j \rho_j = \infty$.
4. Apply this to the reflected walk, and compare with @exr:cmc-reflected-walk.
:::

::: exercise exr:cmc-product-walks {level=3}
Let $X^1, X^2, X^3$ be independent simple random walks on $\mathbb{Z}$ from $0$, and let $u_n = \binom{2n}{n} 4^{-n}$.

1. Show that $(X^1_n, X^2_n)$ is a Markov chain on $\mathbb{Z}^2$, and that its probability of being at $(0, 0)$ at the time $2n$ is $u_n^2$.
2. Use @eq:cmc-srw-tail to show that the chain is recurrent on its class.
3. Show that $(X^1_n, X^2_n, X^3_n)$ is transient.
4. The pair chain is not irreducible on $\mathbb{Z}^2$. Find the class of $(0, 0)$.
5. Show that the pair chain on this class is irreducible and null recurrent, but that the product chain of two independent copies of it is transient. So the product of two null recurrent chains can be transient.
:::

::: exercise exr:cmc-ratio-limit {level=3}
Let $P$ be irreducible and recurrent, positive or null, and fix $x$. Let $V_y(n)$ count the times $k < n$ with $X_k = y$.

1. Show that $V_y(n) / V_x(n) \to \mu_x(y)$ $\mathbb{P}_x$-almost surely, with the excursion measure @eq:cmc-excursion-measure.
2. For the simple random walk on $\mathbb{Z}$, deduce that $V_y(n) / V_0(n) \to 1$ for each $y$, although $V_y(n) / n \to 0$.
3. Let $P$ be null recurrent. Deduce from part 1 that $V_x(n)/n \to 0$ $\mathbb{P}_x$-almost surely, without P3, @prop:slaw-infinite-mean.
:::

::: exercise exr:cmc-doeblin1938 {level=4 source=doeblin1938}
The coupling argument for finite chains is usually credited to Doeblin [@doeblin1938]. Let $P$ be a chain on a finite set with the stationary law $\pi$, and suppose that some power $P^m$ has all its entries positive. Run two copies of the chain independently, one from $x$ and one from $\pi$, until they first meet, and then together. Prove that $d_{TV}(P^n(x, \cdot), \pi) \le (1 - \varepsilon)^{\lfloor n/m \rfloor}$ for some $\varepsilon > 0$. Which step of the proof needs a finite state space, and what does the proof of @thm:cmc-convergence use in its place?
:::

::: exercise exr:cmc-kac1947 {level=4 source=kac1947}
The formula of this exercise is due to Kac [@kac1947]. Let $X_0, X_1, \ldots$ be a stationary sequence with values in a countable set $S$, and let $A \subseteq S$ with $\mathbb{P}(X_0 \in A) > 0$. Suppose that almost every path visits $A$. Let $r = \min\{n \ge 1 : X_n \in A\}$.

1. Prove that $\mathbb{E}[r \mid X_0 \in A] = 1/\mathbb{P}(X_0 \in A)$. Use $b_n = \mathbb{P}(X_0 \notin A, \ldots, X_{n-1} \notin A)$.
2. Show that the formula fails without the assumption that almost every path visits $A$. Use a fair mixture of the constant sequences $0$ and $1$, with $A = \{1\}$.
3. Deduce @eq:cmc-kac, and apply the formula to @exr:cmc-ehrenfest.
:::

::: exercise exr:cmc-winters-compute {level=2 compute=true}
Use `SimulateWinters`, `Spells` and `Mean` of `examples/P4/chains` with $a = 269/2148$ and $b = \frac12$. Take the lengths of the $30$ winters of the record, $90$ or $91$ days each.

1. Draw $1000$ sets of $30$ winters with the seed $11$, and find the mean of the complete dry spells in each set. Find the mean and the standard deviation of these $1000$ numbers.
2. Find the fraction of the sets with a mean of at most $7.17$. Is the record unusual for the model?
3. Explain why the mean of the complete dry spells is less than $1/a$.
:::

::: exercise exr:cmc-lean-reversible {level=2 lean=true}
Mathlib defines a reversible kernel as `ProbabilityTheory.Kernel.IsReversible`, and proves with `Kernel.IsReversible.invariant` that a reversible measure is invariant. This is P1, @prop:detailed-balance-stationary for kernels. Prove that a reversible measure is invariant for the two-step kernel, and write the invariance as an integral.

```lean
import Mathlib.Probability.Kernel.Invariance
open MeasureTheory ProbabilityTheory

example {α : Type*} [MeasurableSpace α] (κ : Kernel α α) [IsMarkovKernel κ] (π : Measure α)
    (h : κ.IsReversible π) : (κ ∘ₖ κ).Invariant π := by
  sorry

example {α : Type*} [MeasurableSpace α] (κ : Kernel α α) [IsMarkovKernel κ] (π : Measure α)
    (h : κ.IsReversible π) (s : Set α) (hs : MeasurableSet s) : ∫⁻ x, κ x s ∂π = π s := by
  sorry
```
:::
