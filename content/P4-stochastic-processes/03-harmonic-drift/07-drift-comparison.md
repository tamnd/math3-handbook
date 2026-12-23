---
title: Moments by drift
---

Positive recurrence says that the queue has a stationary law $\pi$ for $\rho < 1$. How long is the line on average under $\pi$? A drift condition with a function $g$ in place of the constant $\varepsilon$ answers such questions.

::: theorem thm:drift-comparison (Comparison theorem) {lean="none: the proof needs the Cesàro limits from the ergodic theorem for Markov chains, which is not in Lean yet"}
Let $P$ be irreducible and positive recurrent with the stationary law $\pi$. Let $V, g, s : S \to [0, \infty)$ with $s$ bounded, and suppose that
$$ PV \le V - g + s \quad \text{on } S . $$ {#eq:drift-comparison}
Then $\pi(g) \le \pi(s)$. In particular, if $PV \le V - g + b \mathbf{1}_F$ for a set $F \subseteq S$ and a number $b \ge 0$, then $\pi(g) \le b \, \pi(F)$.
:::

::: proof
Plan: sum the inequality along the path, divide by the time, and let the time grow.

We apply $P^k$ to @eq:drift-comparison and find $P^{k+1} V + P^k g \le P^k V + P^k s$. By induction all these functions are finite. We sum over $k < n$, and we drop $P^n V \ge 0$:
$$ \sum_{k=0}^{n-1} P^k g(x) \le V(x) + \sum_{k=0}^{n-1} P^k s(x) . $$ {#eq:drift-summed}
Fix $x$ and a number $M$, and divide by $n$. By @thm:cmc-ergodic the time averages of the bounded functions $g \wedge M$ and $s$ tend to $\pi(g \wedge M)$ and $\pi(s)$ almost surely. By dominated convergence the same holds for their means under $\mathbb{P}_x$. So $\pi(g \wedge M) \le \pi(s)$, since $V(x)/n \to 0$. Let $M \to \infty$.
:::

It looks shorter to sum @eq:drift-comparison against $\pi$ and to cancel $\pi(PV) = \pi(V)$. This is allowed only if $\pi(V) < \infty$. When this is known and @eq:drift-comparison is an equality, the short way gives $\pi(g) = \pi(s)$.

::: example ex:drift-mean-queue (The mean length of the line)
Let $\rho < 1$ in @eq:drift-queue, and let $V(x) = x^2$. A Poisson variable $A$ of mean $\rho$ has $\mathbb{E}[A^2] = \rho + \rho^2$ and $\mathbb{E}[(A - 1)^2] = 1 - \rho + \rho^2$. So
$$ PV(x) - V(x) = -2 (1 - \rho) x + 1 - \rho + \rho^2 \ (x \ge 1) , \qquad PV(0) - V(0) = \rho + \rho^2 . $$ {#eq:drift-queue-square}
This is @eq:drift-comparison with $g(x) = 2(1 - \rho) x$ and the bounded function $s$ with $s(0) = \rho + \rho^2$ and $s(x) = 1 - \rho + \rho^2$ for $x \ge 1$. By @eq:drift-queue-empty, $\pi(0) = 1 - \rho$. So
$$ \pi(s) = (1 - \rho)(\rho + \rho^2) + \rho (1 - \rho + \rho^2) = \rho (2 - \rho) , \qquad \sum_x x \, \pi(x) \le \frac{\rho (2 - \rho)}{2 (1 - \rho)} . $$ {#eq:drift-mean-queue}
For $\rho = 0.8$ the bound is $2.4$, for $\rho = 0.9$ it is $4.95$, and for $\rho = 0.99$ it is about $50$. @exr:drift-general-arrivals shows that the bound is the exact mean, also for other laws of the arrivals. The variance of the arrivals enters it, although it plays no part in the mean time to empty.
:::

## Geometric drift

For the queue the drift of $V(x) = x$ is a constant. For $V(x) = z^x$ with $z > 1$ it is a multiple of $V$ itself: for $x \ge 1$,
$$ PV(x) = \lambda V(x) , \qquad \lambda = \mathbb{E}\big[z^{A - 1}\big] = \frac{e^{\rho (z - 1)}}{z} . $$ {#eq:drift-queue-geometric}
This is smallest at $z = 1/\rho$, where $\lambda = \rho \, e^{1 - \rho}$. Since $e^u > 1 + u$ for $u \ne 0$, we have $e^{\rho - 1} > \rho$, and so $\lambda < 1$ for $\rho < 1$. For $\rho = 0.8$ it is about $0.977$.

Let $V \ge 1$ satisfy $PV \le \lambda V$ off a set $F$, with $0 < \lambda < 1$. Then $\lambda^{-(n \wedge \tau_F)} V(X_{n \wedge \tau_F})$ is a nonnegative supermartingale, by the proof of @lem:drift-supermartingale. Its mean is at most $V(x)$, and $V \ge 1$. Let $n \to \infty$, with Fatou's lemma:
$$ \mathbb{E}_x\big[\lambda^{-\tau_F}\big] \le V(x) , \qquad \text{so} \quad \mathbb{P}_x(\tau_F \ge n) \le V(x) \lambda^n . $$ {#eq:drift-exponential-moment}
So the time to reach $F$ has an exponential tail. If the drift is of this kind, the chain also converges to its stationary law at a geometric rate.

::: proposition prop:drift-geometric (Geometric drift, stated) {lean="none: the geometric ergodic theorem is not in Mathlib"}
Let $P$ be irreducible and aperiodic. Let $F$ be finite, $V : S \to [1, \infty)$, $0 < \lambda < 1$ and $b < \infty$ with
$$ PV \le \lambda V + b \mathbf{1}_F \quad \text{on } S . $$ {#eq:drift-geometric}
Then $P$ is positive recurrent, and there are constants $C < \infty$ and $r < 1$ with
$$ \sum_{y \in S} |P^n(x, y) - \pi(y)| \, V(y) \le C \, V(x) \, r^n \quad \text{for all } x \in S , \ n \ge 0 . $$ {#eq:drift-geometric-rate}
:::

The first claim follows from @thm:drift-foster with $\varepsilon = 1 - \lambda$: off $F$ we have $PV \le V - (1 - \lambda) V \le V - \varepsilon$, since $V \ge 1$. One proof of the rate @eq:drift-geometric-rate couples two copies of the chain that can meet when both are in $F$. We do not prove it here. Meyn and Tweedie prove such a theorem for general state spaces [@meyn2009, Theorem 15.0.1]. The queue with $\rho < 1$ is aperiodic, since $P(0, 0) = e^{-\rho} > 0$, so its law converges to $\pi$ at a geometric rate.

::: check chk:drift-comparison
1. Apply @thm:drift-comparison to the queue with $V(x) = x$ and $g = (1 - \rho) \mathbf{1}_{\{x \ge 1\}}$. What does it say about $\pi(0)$?
2. For $\rho = 0.5$, find the bound of @eq:drift-mean-queue.
3. For $\rho = 0.8$ and a line of $10$ customers, use @eq:drift-exponential-moment to bound the probability that the line has not been empty at any time in the first $300$ steps.
:::
