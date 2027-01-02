---
title: What is known
---

For the hardcore model, @prop:mcmc-hardcore-fast gives fast mixing for $\lambda < 1/(\Delta - 1)$, and @prop:mcmc-bipartite-bottleneck gives slow mixing on $K_{n, n}$ for each fixed $\lambda$, where $\Delta = n$ grows. The true border for graphs of the largest degree $\Delta \ge 3$ lies at the **uniqueness threshold**
$$
\lambda_c(\Delta)
    = \frac{(\Delta - 1)^{\Delta - 1}}{(\Delta - 2)^{\Delta}} .
$$
It is the largest activity at which the hardcore model on the infinite tree with all degrees $\Delta$ has only one limit law, in the sense of statistical physics [@sly2010]. Write $\lambda_c(\Delta) = \frac{1}{\Delta - 2} \big(1 + \frac{1}{\Delta - 2}\big)^{\Delta - 1}$. The last factor tends to $e$, so $\lambda_c(\Delta)$ is about $e/(\Delta - 2)$ for large $\Delta$. The program `TestNumbersThreshold` computes the values below (@fig:mcmc-threshold).

| $\Delta$ | $\lambda_c(\Delta)$ | decimal | $1/(\Delta - 1)$ | $e/(\Delta - 2)$ |
|---:|---:|---:|---:|---:|
| 3 | $4$ | 4.0000 | 0.5000 | 2.7183 |
| 4 | $27/16$ | 1.6875 | 0.3333 | 1.3591 |
| 5 | $256/243$ | 1.0535 | 0.2500 | 0.9061 |
| 6 | $3125/4096$ | 0.7629 | 0.2000 | 0.6796 |
| 8 | $7^7/6^8$ | 0.4903 | 0.1429 | 0.4530 |
| 10 | $9^9/8^{10}$ | 0.3608 | 0.1111 | 0.3398 |

::: figure fig:mcmc-threshold {fig=d15-mcmc-threshold width=0.8}
The uniqueness threshold $\lambda_c(\Delta)$ for $\Delta = 3, \dots, 10$ (upper points), the curve $e/(\Delta - 2)$ (dotted), and the bound $1/(\Delta - 1)$ of @prop:mcmc-hardcore-fast (lower points). Path coupling stops far below the threshold.
:::

The results below are stated as of 2026-12-31, and each comes from a paper that we name.

1. Below the threshold, Weitz gave a deterministic algorithm that approximates $Z(\lambda)$ within a factor $1 \pm \varepsilon$ in polynomial time for each fixed $\Delta$, on graphs of the largest degree $\Delta$ with $\lambda < \lambda_c(\Delta)$ [@weitz2006]. Anari, Liu and Oveis Gharan proved that Glauber dynamics mixes in polynomial time in this whole range [@anariliuoveisgharan2020]. Chen, Liu and Vigoda improved the time to $O(n \ln n)$ for each fixed $\Delta$ [@chenliuvigoda2021].
2. Above the threshold, Sly proved that for each $\Delta \ge 3$ there is an $\varepsilon(\Delta) > 0$ such that no polynomial randomized algorithm approximates $Z(\lambda)$ for $\lambda_c(\Delta) < \lambda < \lambda_c(\Delta) + \varepsilon(\Delta)$, unless $\mathrm{NP} = \mathrm{RP}$ [@sly2010]. The range $\Delta \ge 3$ is the one that Galanis, Štefankovič and Vigoda state [@galanisstefankovicvigoda2016]. Sly and Sun proved this for all $\lambda > \lambda_c(\Delta)$, on graphs with all degrees $\Delta$ [@slysun2014]. Galanis, Štefankovič and Vigoda proved the same for the antiferromagnetic Ising model [@galanisstefankovicvigoda2016].
3. At the threshold, Chen, Chen, Yin and Zhang proved that Glauber dynamics for $\lambda = \lambda_c(\Delta)$ mixes in polynomial time, but on some graphs it does not mix in nearly linear time [@chenchenyinzhang2025].

So the threshold for the hardcore model is known: below and at $\lambda_c(\Delta)$ there are samplers that run in polynomial time; above it, approximate counting and sampling are hard unless $\mathrm{NP} = \mathrm{RP}$. Hardness here is in the sense of D12.

For colourings less is known. Jerrum proved $O(n \ln n)$ mixing for $q > 2\Delta$ [@jerrum1995], and @thm:mcmc-colourings is his bound. Vigoda showed that for $q > \frac{11}{6} \Delta$ Glauber dynamics mixes in $O(n^2 \ln n)$ steps, by a chain that recolours larger pieces [@vigoda2000; @levin2017, Notes to Chapter 14]. As of 2026-12-31, the best refereed bound for all graphs of a large degree is due to Carlson and Vigoda. For each fixed $\Delta \ge 125$ and $q \ge 1.809 \Delta$, Glauber dynamics mixes in $O(n \ln n)$ steps [@carlsonvigoda2025]. Levin, Peres and Wilmer call it "a key open question" whether $q > \Delta + C$, for a constant $C$, is enough for polynomial mixing, or even for $O(n \ln n)$ [@levin2017, Notes to Chapter 14]. We found no refereed answer to it. Two preprints of late 2026, not refereed, claim bounds much closer to $\Delta$, and the notes of this chapter describe them.

::: check chk:mcmc-known

1. Which is larger for $\Delta = 4$: the bound $1/(\Delta - 1)$ or $\lambda_c(\Delta)$, and by what factor?
:::
