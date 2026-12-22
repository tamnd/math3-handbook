---
title: Summary
---

- For a nontrivial up-set $\mathcal{F}$, $\mu_p(\mathcal{F})$ increases from $0$ to $1$, and the critical probability $p_c(\mathcal{F})$ is the $p$ with $\mu_p(\mathcal{F}) = 1/2$.
- A cover has a member inside each minimal element, and its cost at $p$ is $\sum_T p^{|T|}$. The expectation threshold $q(\mathcal{F})$ is the largest $p$ with a cover of cost at most $1/2$, and $q(\mathcal{F}) \le p_c(\mathcal{F})$.
- The rows of an $n \times n$ grid have $q < 1/n$ and $p_c$ of order $(\ln n)/n$, so a factor $\ln \ell$ can be needed.
- Weak covers give $q(\mathcal{F}) \le q_f(\mathcal{F}) \le p_c(\mathcal{F})$, and a $\tau$-spread measure on the minimal elements gives $q_f(\mathcal{F}) \le \tau$.
- The Park-Pham theorem: $p_c(\mathcal{F}) \le 16 \, q(\mathcal{F}) \big( \lfloor \log_2 \ell(\mathcal{F}) \rfloor + 1 \big)$. If a random set built in rounds misses $\mathcal{F}$, its large fragments form a cover, and this cover is cheap on average.
- Spread measures give thresholds $O(\log n / n)$ for Hamilton cycles and spanning trees of bounded degree, and $O(\log n / n^{k-1})$ for perfect matchings of $k$-uniform hypergraphs.
- More than $w! \, (r - 1)^w$ sets of size $w$ hold a sunflower with $r$ petals. Spread families give the bound $(C r^3 \ln w \ln \ln w)^w$ of Alweiss, Lovett, Wu and Zhang.
- The best constant in the theorem is open. Two preprints from 2026, not refereed, claim proofs of the conjecture $q_f \le K' q$ of Talagrand and of the sunflower conjecture.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p_c(\mathcal{F})$ | the critical probability of an up-set $\mathcal{F}$, the $p$ with $\mu_p(\mathcal{F}) = 1/2$ | @sec:kkc-opening |
| $\ell(\mathcal{F})$ | the largest size of a minimal element of an up-set $\mathcal{F}$ | @sec:kkc-opening |
| $q(\mathcal{F})$ | the expectation threshold of an up-set $\mathcal{F}$, the largest $p$ at which $\mathcal{F}$ is $p$-small | @sec:kkc-expectation |
| $q_f(\mathcal{F})$ | the fractional expectation threshold of an up-set $\mathcal{F}$ | @sec:kkc-conjecture |
