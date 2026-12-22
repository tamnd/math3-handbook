---
title: Exercises
---

::: exercise exr:renw-exponential {level=1}
Let the gaps be exponential with the rate $\lambda$.

1. Use @eq:renw-series and the gamma densities of the $S_n$ to show that $U(t) = \lambda t$.
2. Check that $U$ solves @eq:renw-function-equation.
3. Find $\mathbb{E}[R_t]$ from @eq:renw-count-residual.
:::

::: exercise exr:renw-cost {level=1}
A bulb costs 3 units, and the caretaker asks 12 units for each visit. The bulbs live 2 thousand hours on average and are replaced at failure.

1. Find the long-run cost per year of $8.76$ thousand hours.
2. A better bulb costs 8 units and has the mean life 3 thousand hours. Which bulb is cheaper in the long run?
:::

::: exercise exr:renw-uniform {level=1}
The lifetimes are uniform on $[0, 2]$. Find the limits as $t \to \infty$ of the densities of $R_t$ and of $L_t$, of $\mathbb{P}(L_t \le 1)$, of the means of $R_t$ and $L_t$, and of $U(t) - t$.
:::

::: exercise exr:renw-stock {level=1}
Use @cor:renw-clt-counts for the lamp with $t = 87.6$. Replace the event $\{N_t \le n\}$ by $\{N_t < n + \frac12\}$, since $N_t$ is a whole number.

1. With which probability is a stock of 52 new bulbs enough for ten years?
2. Which stock is enough with a probability of $0.99$?
:::

::: exercise exr:renw-finite-zero {level=2}
Let the gaps satisfy $X \ge 0$ and $r = \mathbb{P}(X = 0) < 1$, so that several renewals can occur at one time. Let $q = \mathbb{E}[e^{-X}]$.

1. Show that the bounds of @prop:renw-finite on $\mathbb{P}(N_t \ge n)$ and $U(t)$ still hold.
2. Find the law of $N_0$, and show that $U(0) = \frac{r}{1 - r}$.
:::

::: exercise exr:renw-replace-exponential {level=2}
As in @ex:renw-replacement a planned replacement costs $1$, a failure costs $5$, and bulbs are replaced at the age $c$ at the latest.

1. Find the long-run cost per time for exponential lifetimes of mean $2$. Show that it decreases in $c$, so a planned replacement never pays.
2. Find the best age $c$ for lifetimes uniform on $[0, 2]$, and the saving against $c = 2$.
:::

::: exercise exr:renw-pk-wait {level=2}
In the M/G/1 queue let $W_q = W - \mathbb{E}[B]$ be the mean time that a customer waits before the service begins.

1. Show that
$$ W_q = \frac{\lambda \, \mathbb{E}[B^2]}{2 (1 - \rho)} = \frac{\rho}{1 - \rho} \cdot \frac{\mathbb{E}[B^2]}{2 \, \mathbb{E}[B]} . $$
2. Show that for services of a constant length the mean number in the system is $\rho + \frac{\rho^2}{2 (1 - \rho)}$, and that customers wait half as long as with exponential services of the same mean.
3. A server has the load $0.8$ and exponential services. Is it better for $W_q$ to make all services equally long, or to make each service 10 percent shorter?
:::

::: exercise exr:renw-last-first {level=2}
In the M/G/1 queue with $\rho < 1$ and $\mathbb{E}[B^2] < \infty$ the server now always takes the customer who came last. A service that has begun is not interrupted.

1. Show that $W$ is the same as in the order of arrival.
2. In one cycle customers arrive at the times $0$, $1$ and $2$, and the services last $3$, $1$ and $2$ in the order in which they are given. Find the times in the system for both rules.
:::

::: exercise exr:renw-on-off {level=2}
A machine works for a time $Y_n$ and is then repaired for a time $Z_n$, for $n = 1, 2, \ldots$. The pairs $(Y_n, Z_n)$ are i.i.d., and $X_n = Y_n + Z_n > 0$ has the mean $\mu < \infty$. Let $p(t)$ be the probability that the machine works at the time $t$.

1. Find the renewal equation of $p$.
2. Let the law of $X$ be non-arithmetic. Find the limit of $p(t)$.
3. What happens for $Y_n = Z_n = 1$?
:::

::: exercise exr:renw-two-state-check {level=2}
Consider the two-state chain of @ex:renw-two-state.

1. Compute $\sigma^2$ again with excursions from the state $1$.
2. Let the chain be stationary, and let $C_n$ be the number of visits to $1$ at the times $0, \ldots, n - 1$. Show that the covariance of $f(X_0)$ and $f(X_k)$ is $\pi_0 \pi_1 \lambda^k$, and that
$$ \operatorname{Var}(C_n) = n \, \pi_0 \pi_1 \frac{1 + \lambda}{1 - \lambda} - 2 \pi_0 \pi_1 \frac{\lambda (1 - \lambda^n)}{(1 - \lambda)^2} . $$
3. How much does the second term change the standard deviation $5.63$ of the wet days in 90 days?
:::

::: exercise exr:renw-clt-infinite {level=2}
Let $X$ be a random variable on $\{1, 2, \ldots\}$ with the mean $\mu < \infty$ and $\mathbb{P}(X = k) > 0$ for all $k$. A chain on $\mathbb{N}$ goes from $0$ to $k - 1$ with the probability $\mathbb{P}(X = k)$, and from $j \ge 1$ to $j - 1$. Show that it is positive recurrent, and find $s^2$ and $\sigma^2$ for $f = \mathbf{1}_{\{0\}}$. When are they infinite? Compare with @cor:renw-clt-counts.
:::

::: exercise exr:renw-stationary {level=3}
Let $\mu < \infty$, and let $S'_0$ be independent of the gaps with the density $\mathbb{P}(X > s) / \mu$. Let $S'_n = S'_0 + S_n$ for $n \ge 1$, and let $N'_t$ be the number of $n \ge 0$ with $S'_n \le t$. This is a renewal process that starts with a residual life.

1. Show that $V(t) = \mathbb{E}[N'_t]$ satisfies the renewal equation with $z = G$, the distribution function of $S'_0$.
2. Show that $V(t) = t / \mu$ exactly, for all $t \ge 0$.
3. Let $R'_t$ be the time from $t$ to the first $S'_n > t$. Show that $R'_t$ has the law of $S'_0$ for each $t$. So the process looks the same from each time.
:::

::: exercise exr:renw-blackwell-infinite {level=3}
Prove part 1 of @thm:renw-blackwell for $\mu = \infty$. Let the span be $1$, let $u_n$ be as in the proof there, let $\alpha = \limsup u_n$, and choose $n_1 < n_2 < \cdots$ with $u_{n_i} \to \alpha$.

1. Use $u_n = \sum_{k=1}^n p_k u_{n-k}$ to show that $u_{n_i - k} \to \alpha$ for each $k$ with $p_k > 0$.
2. Show that there is a number $j_0$ with $u_{n_i - j} \to \alpha$ for each $j \ge j_0$.
3. Show that $\sum_{j=0}^{n} \mathbb{P}(X > j) \, u_{n-j} = 1$ for each $n$, and deduce that $\alpha = 0$.
:::

::: exercise exr:renw-uniform-split {level=3}
Let the law of $X$ be non-arithmetic with $\mu < \infty$.

1. Use the key renewal theorem to show that for $0 < u < 1$ and $x > 0$,
$$ \mathbb{P}(A_t \le u L_t, \ L_t \le x) \to u \, \frac{\mathbb{E}[X \mathbf{1}_{\{X \le x\}}]}{\mu} . $$
So in the limit the point $t$ lies uniformly in its gap, independently of the length of the gap.
2. Get @eq:renw-joint again from this statement.
:::

::: exercise exr:renw-blackwell-coupling {level=4 source=blackwell1948}
Prove part 2 of @thm:renw-blackwell by a coupling for a gap $X$ with a density and $\mu < \infty$. Let $(S'_n)$ be the process of @exr:renw-stationary with its own gaps $X'_1, X'_2, \ldots$, independent of $(S_n)$. Take two facts from Durrett [@durrett2019, Theorems 5.4.8 and 5.4.1]. A random walk on $\mathbb{R}$ with integrable steps of mean $0$ is recurrent. It then comes close to each point of the smallest closed group that carries its steps, infinitely often.

1. Fix $\varepsilon > 0$. Show that the index $K = \min\{n \ge 0 : |S_n - S'_n| < \varepsilon\}$ is finite almost surely.
2. Let $S''_n = S'_n$ for $n \le K$, and $S''_n = S'_K + (S_n - S_K)$ for $n > K$. Show that $(S''_n)$ has the law of $(S'_n)$.
3. Let $J$ be a window $(t, t + h]$. Show that the mean number of indices $n < K$ with $S_n \in J$ tends to $0$ as $t \to \infty$, and the same for $S''_n$. Hint: use @eq:renw-window after the first renewal in $J$.
4. Finish the proof by comparing the windows $(t, t + h]$ and $(t - \varepsilon, t + h + \varepsilon]$.
:::

::: exercise exr:renw-smith {level=4 source=smith1958}
This exercise takes the key renewal theorem to functions $z$ that are not monotone and to regenerative processes.

1. Let $z$ be continuous at almost every point, with $|z| \le g$ for a decreasing function $g \ge 0$ with $g(0) < \infty$ and $\int_0^\infty g(s) \, ds < \infty$. Show that $z$ is directly Riemann integrable. Use that a bounded function on $[0, b]$ that is continuous at almost every point is Riemann integrable.
2. Let $(Q_t)$ be regenerative with values in a countable set, and suppose that its paths are step functions, continuous from the right, with finitely many jumps in each bounded time. Let the law of $X$ be non-arithmetic with $\mu < \infty$. Show that for each state $y$
$$ \mathbb{P}(Q_t = y) \to \frac1\mu \, \mathbb{E}\Big[\int_0^{X_1} \mathbf{1}_{\{Q_s = y\}} \, ds\Big] \quad \text{as } t \to \infty . $$
3. Show that in the M/G/1 queue with $\rho < 1$ the probability that the system is empty at the time $t$ tends to $1 - \rho$.
:::

::: exercise exr:renw-compute {level=2 compute=true}
Let the lifetimes have the gamma law with the shape $3$ and the rate $\frac32$, with the mean $2$.

1. Solve the renewal equation for $U$ on $[0, 10]$ with @alg:renw-equation and the step $0.01$. Give $U(1)$, $U(2)$ and $U(10)$.
2. Compare with the means of $N_1$, $N_2$ and $N_{10}$ over $10^6$ simulated paths each. Are the differences of the size that you expect?
3. Compare $U(10)$ with the limit in @eq:renw-mean-residual.
:::

::: exercise exr:renw-lean-slln {level=2 lean=true}
The rate $1/\mu$ of a renewal process rests on the strong law $S_n / n \to \mu$. Mathlib has it for pairwise independent variables, as `ProbabilityTheory.strong_law_ae_real`. Prove it for the sums of i.i.d. gaps. Then prove that the renewal times of gaps with a positive mean tend to infinity.

```lean
import Mathlib.Probability.StrongLaw
open MeasureTheory ProbabilityTheory Filter Topology

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} (X : ℕ → Ω → ℝ)
    (hint : Integrable (X 0) P) (hindep : iIndepFun X P)
    (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    ∀ᵐ ω ∂P, Tendsto (fun n : ℕ => (∑ i ∈ Finset.range n, X i ω) / n) atTop
      (𝓝 (∫ ω, X 0 ω ∂P)) := by
  sorry

example (S : ℕ → ℝ) (μ : ℝ) (hμ : 0 < μ)
    (h : Tendsto (fun n : ℕ => S n / n) atTop (𝓝 μ)) : Tendsto S atTop atTop := by
  sorry
```
:::
