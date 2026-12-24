---
title: Summary
---

- A Bernoulli variable takes the value 1 with the probability $p$ and 0 otherwise. The number of successes in $n$ independent trials is $\operatorname{Bin}(n, p)$, with the mean $np$ and the variance $np(1-p)$ (@def:binomial, @thm:binomial-mean-variance). The binomial probabilities rise up to $\lfloor (n+1)p \rfloor$ and then fall (@prop:dl-binomial-mode).
- The trial $T$ of the first success is $\operatorname{Geom}(p)$, with $\mathbb{P}(T > n) = (1-p)^n$, the mean $1/p$ and the variance $(1-p)/p^2$ (@def:geometric, @prop:dl-geometric-mean-variance). It is memoryless, and it is the only memoryless law on $\{1, 2, \ldots\}$ (@thm:geometric-memoryless, @exr:dl-memoryless-characterization).
- The trial of the $r$-th success is $\operatorname{NegBin}(r, p)$, a sum of $r$ independent geometric gaps, with the mean $r/p$ (@def:negative-binomial, @prop:dl-negative-binomial-sum).
- Draws without replacement give $\operatorname{Hyp}(N, K, n)$. Its mean is $np$ with $p = K/N$, as with replacement, and its variance is smaller by the factor $\frac{N-n}{N-1}$ (@def:hypergeometric, @prop:dl-hypergeometric-mean-variance). For a large urn it is close to the binomial law (@prop:hypergeometric-binomial-limit).
- $\operatorname{Poisson}(\lambda)$ has $\mathbb{P}(X = k) = e^{-\lambda} \lambda^k / k!$, and its mean and variance are both $\lambda$ (@def:poisson, @thm:poisson-mean-variance).
- The law of rare events: if $np_n \to \lambda$, then $\operatorname{Bin}(n, p_n)$ tends to $\operatorname{Poisson}(\lambda)$ (@thm:poisson-limit). Random moments in time give Poisson counts in intervals and waits with the tail $e^{-\lambda t}$ (@prop:dl-slots-limit).
- A Poisson law fits the horse kick data of Bortkiewicz: the mean 0.61 and the variance 0.608 are nearly equal, and the predicted counts are close to the observed counts (@sec:dl-rare-events).
- The table of @sec:dl-table collects the six laws, and @fig:dl-law-table shows how they are related by sums, special cases and limits.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Ber}(p)$ | the Bernoulli distribution with the success probability $p$ | @sec:dl-binomial |
| $\operatorname{Bin}(n, p)$ | the binomial distribution of the number of successes in $n$ independent trials | @sec:dl-binomial |
| $\operatorname{Geom}(p)$ | the geometric distribution of the trial of the first success | @sec:dl-geometric |
| $\operatorname{NegBin}(r, p)$ | the negative binomial distribution of the trial of the $r$-th success | @sec:dl-geometric |
| $\operatorname{Hyp}(N, K, n)$ | the hypergeometric distribution of the number of red balls in $n$ draws without replacement | @sec:dl-hypergeometric |
| $\operatorname{Poisson}(\lambda)$ | the Poisson distribution with the mean $\lambda$ | @sec:dl-poisson |
