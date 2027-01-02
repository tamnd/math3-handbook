---
title: A chain that never returns
---

Take a number $\rho \in (-1, 1)$, let $s = \sqrt{1 - \rho^2}$, and let $\xi_1, \xi_2, \ldots$ be i.i.d. standard normal variables. The *AR(1) chain* is
$$ X_{n+1} = \rho X_n + s \, \xi_{n+1} , \qquad n \ge 0 . $$ {#eq:gssc-ar1}
It is the chain of @ex:mkv-ar1 with the noise variance $1 - \rho^2$, so that the law $\mathcal{N}(0, 1)$ will be invariant. In this chapter $\rho = 0.9$ unless we say otherwise, and then $s = 0.43589$.

## No state is visited twice

Fix a point $x$. Given $X_0, \ldots, X_n$, the next state $X_{n+1}$ has the normal law with the mean $\rho X_n$ and the variance $s^2 > 0$. A normal law gives no mass to the point $x$, so $\mathbb{P}(X_{n+1} = x) = 0$ for each $n$. A countable union of null events is null, so
$$ \mathbb{P}(X_n = x \text{ for some } n \ge 1) = 0 \quad \text{for every } x \in \mathbb{R} . $$
In the words of P4, every state is transient. The return times $\tau_x^+$ are infinite with the probability $1$, there are no excursions, and the proofs of @thm:cmc-invariant-measure and @thm:cmc-ergodic have nothing to start from.

## The averages converge all the same

@fig:gssc-opening shows a path from $X_0 = 3$. It forgets its start after about 30 steps and then moves around $0$. The program `examples/C13/chains` runs a longer path from $X_0 = 3$ with the seed $(2026, 61)$. The table gives the running mean of $X_k^2$ and the fraction of the times $k < n$ with $X_k \in [-1, 1]$.

| $n$ | $\frac1n \sum_{k<n} X_k^2$ | fraction in $[-1, 1]$ |
| --- | --- | --- |
| $10^2$ | $1.9461$ | $0.5600$ |
| $10^3$ | $1.0272$ | $0.6880$ |
| $10^4$ | $0.9490$ | $0.7024$ |
| $10^5$ | $0.9968$ | $0.6829$ |
| $10^6$ | $1.0083$ | $0.6809$ |

The limits seem to be $1$ and $0.6827$, the mean of $Z^2$ and the probability $\mathbb{P}(\lvert Z \rvert \le 1) = 2\Phi(1) - 1 = 0.682689$ for a standard normal $Z$. Here $\Phi$ is the distribution function of $Z$. So the chain behaves like a positive recurrent chain with the invariant law $\mathcal{N}(0, 1)$, although no state recurs.

## What replaces a recurrent state

The chain does not return to a point, but it returns to the interval $C = [-1, 1]$ again and again. From any $x \in C$ the density of the next state is at least a fixed function $g$ with the mass $\varepsilon = 0.03895$ (@sec:gssc-irreducible). So at each visit to $C$ we can toss a coin: with the probability $\varepsilon$ the next state is drawn from a law $\nu$ that does not depend on $x$. At such a time the chain starts again, as a countable chain does at a return to a state. The times of these restarts cut the path into i.i.d. cycles, and the proofs of P4 go through with cycles in place of excursions.

The chapter carries out this plan. @sec:gssc-kernels sets up invariant laws for kernels, and @sec:gssc-irreducible defines small sets. @sec:gssc-splitting builds the coin into a chain, and @sec:gssc-regeneration proves that the cycles are i.i.d. @sec:gssc-harris and @sec:gssc-ergodic prove the existence of the invariant law and the ergodic theorem, under a bound on the return time to $C$. @sec:gssc-doeblin proves a geometric rate when the whole space is small, and @sec:gssc-next explains why the convergence of the laws needs one more condition.

::: check chk:gssc-opening

1. Why is $\mathbb{P}(X_{n+1} = x \mid X_n) = 0$ for the AR(1) chain, and why does the same argument fail for a chain on $\mathbb{Z}$?
2. Let $\rho = 0$. What are the $X_n$, and what do the averages in the table converge to?
3. The fraction in $[-1, 1]$ at $n = 10^4$ is $0.7024$. Successive states are strongly correlated. As a rough guide, take the variance of the fraction to be $19$ times the i.i.d. value $p(1 - p)/n$ with $p = 0.6827$. The factor $19$ is the one that @exr:gssc-cycle-variance finds for $f(x) = x$. Is $0.7024$ far from $0.6827$?
:::
