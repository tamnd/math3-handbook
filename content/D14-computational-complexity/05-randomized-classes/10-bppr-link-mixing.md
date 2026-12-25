---
title: "Link: mixing times"
---

This section is for the readers of P4 Stochastic Processes. The later chapters do not depend on it.

## The gap bounds the mixing time {#sec:bppr-link-mixing-time link=P4}

The walk of @sec:bppr-walks is a Markov chain. Its states are the $n$ vertices of a $d$-regular graph $G$, and its transition matrix is $P = \frac1d A$. This matrix is symmetric, so the uniform law $\pi$ is stationary and the chain is reversible. The number that P4 calls $\lambda_*$, the largest absolute value of an eigenvalue of $P$ other than the first, is the spectral expansion $\lambda(G)/d$. Let $\Delta(t)$ be the largest distance in total variation between $\pi$ and the law after $t$ steps, over all starts. The mixing time $t_{\mathrm{mix}}(\varepsilon)$ is the least $t$ with $\Delta(t) \leq \varepsilon$ (@def:mixt-mixing-time).

::: proposition prop:bppr-mixing-time (A bound for each connected graph) {lean="none: rests on the gap lemma, which is not in Mathlib"}
Let $G$ be a connected $d$-regular graph with $n \geq 2$ vertices and at least one loop, and let $0 < \varepsilon < \frac12$. Then
$$ t_{\mathrm{mix}}(\varepsilon) \leq \Bigl\lceil d n^2 \ln \frac{\sqrt n}{2 \varepsilon} \Bigr\rceil . $$
If $\lambda(G) / d \leq \sigma < 1$, then $d n^2$ can be replaced by $\frac{1}{1 - \sigma}$.
:::

::: proof
As in the proof of @lem:bppr-converge, the law after $t$ steps from $u$ is $\frac1n \mathbf{1} + W^t f$ with $\|W^t f\| \leq \sigma^t$. The distance in total variation is half the sum of the absolute values of the entries of $W^t f$. By the inequality of Cauchy and Schwarz it is at most $\frac12 \sqrt n \, \sigma^t \leq \frac12 \sqrt n \, e^{-(1 - \sigma) t}$. This is at most $\varepsilon$ if $t \geq \frac{1}{1 - \sigma} \ln \frac{\sqrt n}{2 \varepsilon}$. By @lem:bppr-walk-gap we can take $\sigma = 1 - \frac{1}{d n^2}$.
:::

For the row of $30$ rooms we have $d = 4$ and $\sigma = \frac12 \bigl( 1 + \cos \frac{\pi}{30} \bigr) = 0.99726$. With $\varepsilon = \frac14$ the first bound is $8618$ steps. The second bound, with the true gap, is $874$ steps. The powers of the matrix give the true value $341$.

In an expander graph with $n$ vertices the mixing time is $O(\log n)$. P4 compares both sides: there $t_{\mathrm{mix}}$ also has a lower bound by the gap (@thm:mixt-spectral-bounds).

::: check chk:bppr-link-mixing
1. The graph $G$ has two vertices, one edge between them, and one loop at each. What is $t_{\mathrm{mix}}(\frac14)$?
2. Why does the proposition need a loop?
:::
