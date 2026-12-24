---
title: Summary
---

- Let $R$ be a random subset of a finite set, let $A_i$ be the event $B_i \subseteq R$, and let $\mu$ and $\Delta$ be the mean and the sum over dependent ordered pairs. Then $\prod_i (1 - \mathbb{P}(A_i)) \le \mathbb{P}(\text{no } A_i) \le e^{-\mu + \Delta/2}$. The lower bound is Harris's inequality, and the upper bound is Janson's inequality.
- If $\Delta \ge \mu > 0$, the extended form gives $\mathbb{P}(\text{no } A_i) \le e^{-\mu^2/(2\Delta)}$. The two forms together give $\exp(-\frac12 \min(\mu, \mu^2/\Delta))$ for all $\mu > 0$.
- The probability that $G(n, p)$ has no triangle is $e^{-(1 + o(1))\mu}$ when $p n^{1/2} \to 0$ and $p > 0$, and at most $e^{-n^2 p/36}$ when $3(n - 3)p^2 \ge 1$.
- Brun's sieve bounds $\mathbb{P}(X = 0)$ by the alternating partial sums of $S_r = \mathbb{E}\binom{X}{r}$. If $S_r \to \lambda^r/r!$ for each $r$, then $X$ tends in law to the Poisson law with mean $\lambda$. This gives the Poisson limits for copies of a strictly balanced graph at its threshold and for the isolated vertices of $G(n, (\ln n + c)/n)$.
- For all large $n$, $\mathbb{P}(\omega(G(n, 1/2)) < k_0 - 3) \le \exp(-n^2/(6(2\log_2 n + 1)^8))$. The second moment of Chapter 3 gives a bound that decays only as a power of $n$.
- Bollobás's theorem: $\chi(G(n, 1/2)) = (1 + o(1))\, n/(2\log_2 n)$ whp. The upper bound removes an independent set of size near $2\log_2 n$ from every set of $n/\log_2^2 n$ vertices, by the lower tail and the union bound.
- A random subset of $[n]$ of density $p$ has no $3$-term progression with probability $e^{-\Theta(p^3 n^2)}$ for $p \le 1/(3\sqrt{n})$, and $e^{-\Theta(np)}$ for $1/(3\sqrt{n}) \le p \le 1/2$.
- Janson's inequality bounds the lower tail of a count. The upper tail of the number of triangles behaves in a different way. For $p = n^{-a}$ with $0 < a < 1$, the order $n^2 p^2 \ln n$ of its exponent was found in 2012.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $i \sim j$ | the sets $B_i$ and $B_j$ meet, with $i \ne j$ | @sec:jsn-opening |
| $\mu$ | the sum of the probabilities of the events $A_i$ | @sec:jsn-opening |
| $\Delta$ | the sum of $\mathbb{P}(A_i \cap A_j)$ over the ordered pairs with $i \sim j$ | @sec:jsn-opening |
| $S_r$ | the mean of the binomial coefficient of $X$ over $r$ | @sec:jsn-poisson |
| $\omega(G)$ | the clique number of a graph $G$ | @sec:jsn-clique |
| $\alpha(G)$ | the independence number of a graph $G$ | @sec:jsn-clique |
| $\chi(G)$ | the chromatic number of a graph $G$ | @sec:jsn-chromatic |
