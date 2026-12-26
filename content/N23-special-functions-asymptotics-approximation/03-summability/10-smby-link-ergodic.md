---
title: "Link: means along an orbit"
---

This section shows that the time averages of ergodic theory are Cesàro means, and what the inclusions of this chapter add to them.

## Means along an orbit {#sec:smby-link-orbit link=N16}

Let $T$ be a map that preserves a probability measure $\mu$ on $X$, and let $f$ be a function on $X$. A point $x$ has the orbit $x, Tx, T^2 x, \dots$, and along it we see the numbers $f(x), f(Tx), f(T^2 x), \dots$ This sequence seldom converges. For the rotation $Tx = x + \sqrt2$ modulo 1 and the function $f = 1$ on $[0, \frac12)$, $f = 0$ on $[\frac12, 1)$, the sequence jumps between 0 and 1 forever.

The time averages of N16 are
$$ A_N f(x) = \frac1N \sum_{n=0}^{N-1} f(T^n x) . $$
This is the Cesàro mean $\sigma_{N-1}$ of the sequence $s_n = f(T^n x)$. So an ergodic theorem says that a sequence is summable $(C, 1)$, and it finds the sum. The pointwise ergodic theorem (@thm:bkh-birkhoff) gives this for each integrable $f$ and almost every $x$. The sum is the conditional expectation of $f$ on the invariant sets, and for an ergodic $T$ it is the constant $\int f \, d\mu$. The mean ergodic theorem (@thm:bkh-von-neumann) is a statement on the space $L^2(\mu)$: for each $f \in L^2(\mu)$ the functions $f \circ T^n$ have Cesàro means that converge in the norm.

What does this chapter add? By @thm:smby-cesaro-inclusion and @thm:smby-cesaro-abel the same sum comes from other means, for the same points $x$:
$$ \lim_{r \to 1-} (1 - r) \sum_{n=0}^{\infty} r^n f(T^n x) = \lim_{N \to \infty} A_N f(x) \quad \text{for almost every } x . $$ {#eq:smby-discounted}
On the left side the future counts less and less, with the factor $r$ for each step. Such sums occur when a payment in the future has a smaller value today. No new ergodic theorem is needed, because the implication is true for each single sequence.

And @thm:smby-steinhaus sets a limit. No regular matrix sums all sequences of zeros and ones. So an ergodic theorem cannot hold for every point $x$ of a system in which each sequence of zeros and ones is an orbit. The words "almost every" are necessary there, for the means of every regular matrix.

::: check chk:smby-link-ergodic
1. Let $T$ be a rotation by $\alpha = \frac13$ on $[0, 1)$ modulo 1. Compute $\lim A_N f(x)$ for $f = 1$ on $[0, \frac12)$, $f = 0$ on $[\frac12, 1)$ and $x = 0$. Is it $\int f$?
2. Let $s_n = f(T^n x)$ be summable $(C, 1)$. Does the sequence $s_{2n}$ have to be summable $(C, 1)$?
:::
