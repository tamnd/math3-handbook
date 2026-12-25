---
title: Blackwell's theorem and the key renewal theorem
---

Far from the start a window $(t, t + h]$ should hold $h / \mu$ renewals on average. There is one obstacle. If all lifetimes are whole numbers of days, a window of one hour can be empty on each day.

::: definition def:renw-arithmetic (Arithmetic law)
The law of $X > 0$ is an *arithmetic law* if $\mathbb{P}(X \in \{d, 2d, 3d, \ldots\}) = 1$ for some $d > 0$. The largest such $d$ is the *span* of the law. Otherwise the law is *non-arithmetic*.
:::

::: lean def:renw-arithmetic
:::

The largest $d$ exists: if $\mathbb{P}(X = x_0) > 0$, then each such $d$ is one of the numbers $x_0, \frac{x_0}{2}, \frac{x_0}{3}, \ldots$, and only finitely many of them are at least a given positive number. A law with a density is non-arithmetic.

::: theorem thm:renw-blackwell (Blackwell's renewal theorem) {lean="none: Blackwell's renewal theorem is not in Mathlib and needs a long coupling proof"}
1. Let the law of $X$ be arithmetic with the span $d$. Then $\mathbb{P}(nd \text{ is a renewal time}) \to \dfrac{d}{\mu}$ as $n \to \infty$ through the whole numbers.
2. Let the law of $X$ be non-arithmetic. Then $U(t + h) - U(t) \to \dfrac h\mu$ as $t \to \infty$, for each $h > 0$.

Both parts together are **Blackwell's renewal theorem**. They hold for $\mu = \infty$ too, with the limit $0$.
:::

We prove part 1 for $\mu < \infty$, and @exr:renw-blackwell-infinite does the case $\mu = \infty$. We do not prove part 2. Durrett gives a proof [@durrett2019, Theorem 2.6.4], and @exr:renw-blackwell-coupling leads through a shorter version of his coupling for laws with a density.

::: proof
*Part 1 for $\mu < \infty$.* Measure the time in units of $d$, so that $d = 1$. Write $p_k = \mathbb{P}(X = k)$ and $u_n = \mathbb{P}(n \text{ is a renewal time})$, with $u_0 = 1$. Let $A_n = n - S_{N_n}$ be the age at the time $n$. From the age $i$ the next age is $i + 1$ if the item lasts longer than $i + 1$, and $0$ if it fails at the age $i + 1$. So $(A_n)$ is a Markov chain from $0$ with
$$ P(i, 0) = \frac{p_{i+1}}{\mathbb{P}(X > i)} , \qquad P(i, i + 1) = \frac{\mathbb{P}(X > i + 1)}{\mathbb{P}(X > i)} , $$ {#eq:renw-age-chain}
on the states $i \ge 0$ with $\mathbb{P}(X > i) > 0$. The chain is in $0$ exactly at the renewal times, so $u_n = P^n(0, 0)$.

From $0$ the chain reaches each state $i$, by an item that lasts longer than $i$, and it returns to $0$ from each state, since $X$ is finite. So the chain is irreducible. The return time to $0$ has the law of $X$, so its mean is $\mu < \infty$, and the chain is positive recurrent with $\pi(0) = 1/\mu$ (@thm:cmc-positive-recurrence). The [[period]] of $0$ divides each $k$ with $p_k > 0$, since $P^k(0, 0) \ge p_k$. If the period were $r > 1$, all values of $X$ would be multiples of $r$, and the span would not be $1$. So the chain is aperiodic, and @thm:cmc-convergence gives $u_n = P^n(0, 0) \to \pi(0) = 1/\mu$.
:::

::: example ex:renw-dice (A walk around a board)
A token moves by the throws of a fair die. The gaps are uniform on $\{1, \ldots, 6\}$, the span is $1$, and $\mu = \frac72$. So the token stops on a far square with a probability close to $\frac27 \approx 0.2857$. Near the start the squares differ. The recursion $u_n = \sum_{k=1}^6 \frac16 u_{n-k}$ with $u_0 = 1$ and $u_n = 0$ for $n < 0$ gives $u_1 = 0.1667$, $u_6 = 0.3602$ and $u_7 = 0.2536$. At $n = 20$ the value is $0.2856$ (@fig:renw-blackwell (a)).
:::

::: figure fig:renw-blackwell {fig=p4-renw-blackwell width=1.0 panels=2}
Blackwell's theorem for an arithmetic and a non-arithmetic law. (a) The probability $u_n$ that a token moved by a die stops on the square $n$, with the limit $\frac27$. (b) The mean number $U(t + 1) - U(t)$ of renewals in a window of length $1$, for gamma gaps with the shape $8$ and the mean $2$, computed by @alg:renw-equation. The limit is $\frac12$.
:::

## Directly Riemann integrable functions

In @eq:renw-solution a renewal at the distance $s$ before $t$ has the weight $z(s)$, and a window of length $ds$ holds $ds/\mu$ of them on average. So one expects $Z(t) \to \frac1\mu \int_0^\infty z(s) \, ds$. For this limit $z$ must not have too many thin spikes far out.

::: definition def:renw-dri (Direct Riemann integrability)
For $z : [0, \infty) \to \mathbb{R}$ and $\delta > 0$ let $\overline z_k$ and $\underline z_k$ be the supremum and the infimum of $z$ on $[k \delta, (k + 1) \delta)$. The function $z$ is **directly Riemann integrable** if $\delta \sum_k \sup_{[k\delta, (k+1)\delta)} |z| < \infty$ for each $\delta > 0$, and
$$ \delta \sum_{k=0}^{\infty} (\overline z_k - \underline z_k) \to 0 \quad \text{as } \delta \to 0 . $$ {#eq:renw-dri}
:::

::: lean def:renw-dri
:::

The upper sum $\delta \sum_k \overline z_k$ and the lower sum $\delta \sum_k \underline z_k$ then have the same limit $\int_0^\infty z(s) \, ds$. Sums and multiples of such functions are directly Riemann integrable. This is stricter than a finite integral: a function with the value $1$ on $[n, n + 4^{-n})$ for each whole $n \ge 1$, and $0$ elsewhere, has the integral $\frac13$, but each upper sum is infinite.

::: lemma lem:renw-dri-monotone (Decreasing functions)
Let $z \ge 0$ be decreasing with $z(0) < \infty$ and $\int_0^\infty z(s) \, ds < \infty$. Then $z$ is directly Riemann integrable.
:::

::: proof
Here $\overline z_k = z(k \delta)$ and $\underline z_k \ge z((k + 1) \delta)$. Since $\delta \, z((k+1) \delta) \le \int_{k \delta}^{(k+1) \delta} z(s) \, ds$, the sum $\delta \sum_k \overline z_k$ is at most $\delta z(0) + \int_0^\infty z(s) \, ds < \infty$. The differences telescope: $\delta \sum_k (\overline z_k - \underline z_k) \le \delta \sum_k \big( z(k \delta) - z((k+1) \delta) \big) \le \delta z(0) \to 0$.
:::

::: lean lem:renw-dri-monotone
:::

## The key renewal theorem

::: theorem thm:renw-key (Key renewal theorem) {lean="none: the proof rests on Blackwell's renewal theorem, which is not in Lean yet"}
Let $Z$ be the solution @eq:renw-solution of the renewal equation for $z$.

1. If the law of $X$ is non-arithmetic and $z$ is measurable and directly Riemann integrable, then
$$ Z(t) \to \frac1\mu \int_0^\infty z(s) \, ds \quad \text{as } t \to \infty . $$ {#eq:renw-key}
2. If the law of $X$ is arithmetic with the span $d$ and $\sum_{k \ge 0} |z(kd)| < \infty$, then $Z(nd) \to \frac d\mu \sum_{k \ge 0} z(kd)$ as $n \to \infty$.

This is the **key renewal theorem**.
:::

::: proof
*Part 2.* The renewal times are multiples of $d$, so $Z(nd) = \sum_{k=0}^n z(kd) \, u_{n-k}$ with $u_m = \mathbb{P}(md \text{ is a renewal time})$, where $u_0 = 1$. For each $k$, $u_{n-k} \to d/\mu$ by @thm:renw-blackwell, and $0 \le u_m \le 1$. By dominated convergence for sums the limit is as claimed.

*Part 1 for steps.* Fix $\delta > 0$ and let $z = \sum_k a_k \mathbf{1}_{[k \delta, (k+1) \delta)}$ with $\sum_k |a_k| < \infty$. Then $z(t - S_n) = a_k$ exactly if $S_n$ lies in $I_k = (t - (k + 1) \delta, t - k \delta]$. So $Z(t) = \sum_k a_k \, v_k(t)$, where $v_k(t)$ is the mean number of $n \ge 0$ with $S_n \in I_k$. For $t > (k+1) \delta$ the time $0$ is not in $I_k$, so $v_k(t) = U(t - k\delta) - U(t - (k+1) \delta) \to \delta/\mu$ by @thm:renw-blackwell. By @eq:renw-window, $v_k(t) \le 2 + U(\delta)$ for all $k$ and $t$, where $1$ is added for the time $0$. By dominated convergence $Z(t) \to \frac \delta\mu \sum_k a_k$.

*Part 1 in general.* For $\delta > 0$ let $\overline z$ and $\underline z$ be the step functions with the values $\overline z_k$ and $\underline z_k$. Then $\underline z \le z \le \overline z$, and the solutions are ordered in the same way by @eq:renw-solution. By the first case,
$$ \frac \delta\mu \sum_k \underline z_k \le \liminf_{t \to \infty} Z(t) \le \limsup_{t \to \infty} Z(t) \le \frac \delta\mu \sum_k \overline z_k . $$
As $\delta \to 0$, both ends tend to $\frac1\mu \int_0^\infty z(s) \, ds$.
:::

Blackwell's theorem is the case $z = \mathbf{1}_{[0, h)}$, so the two theorems are equivalent.

::: pitfall pit:renw-span (Forgetting the span)
For an arithmetic law @eq:renw-key is false as $t$ runs through all real numbers. Let $X = 1$ be constant and $z = \mathbf{1}_{[0, 1/2)}$. Then $Z(t)$ is $1$ if the fractional part of $t$ is below $\frac12$, and else $0$. There is no limit.
:::

::: check chk:renw-key
1. Find the spans of the laws on $\{4, 6\}$, on $\{\frac12, \frac13\}$ and on $\{1, \sqrt 2\}$, each with two equal weights.
2. A token moves by the sum of two fair dice. With which probability does it stop on a far square?
3. Is $z(s) = \min(1, 1/s^2)$ directly Riemann integrable? And $z(s) = \min(1, 1/s)$?
:::
