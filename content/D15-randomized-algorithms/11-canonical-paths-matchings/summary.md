---
title: Summary
---

- The Dirichlet form $\mathcal{E}(f) = \frac12 \sum_{x, y} Q(x, y) (f(x) - f(y))^2$ measures the change of $f$ along one stationary step. For a reversible chain the spectral gap is the least ratio $\mathcal{E}(f) / \operatorname{Var}_\pi(f)$ over the functions $f$ that are not constant (@def:canp-dirichlet-form, @prop:canp-variational). For a lazy chain, $t_{\mathrm{mix}}(\varepsilon) \le \lceil \gamma^{-1} \ln(1/(\varepsilon \pi_{\min})) \rceil$ (@eq:canp-lazy-mixing).
- A canonical path system gives a path $\Gamma_{xy}$ of transitions for each ordered pair of states. If no transition $t$ carries more than $\rho \, Q(t)$ of the weight $\pi(x) \pi(y)$ of the pairs, and no path is longer than $\ell$, then $1/\gamma \le \rho \ell$ (@def:canp-canonical-path, @def:canp-congestion, @thm:canp-canonical-paths). On the lazy cube $\{0, 1\}^d$ the routes that fix the bits from left to right give $\rho = \ell = d$, so $1/\gamma \le d^2$, against the true value $d$ (@ex:canp-cube).
- The monomer-dimer model gives a matching $M$ the weight $\lambda^{|M|}/Z(\lambda)$. The Jerrum-Sinclair chain is a lazy Metropolis chain for it, with down moves, up moves and slides. It is reversible, and its flows are $\min\{\pi(M), \pi(M')\}/(2m)$ (@def:canp-monomer-dimer, @def:canp-js-chain, @prop:canp-js-reversible).
- The path from $I$ to $F$ unwinds the components of $I \oplus F$ in the order of their smallest vertices. For a fixed transition $t$, the encoding $\eta_t(I, F)$ is a matching that determines the pair, and it pays for the weight of the pair up to the factor $\bar\lambda^2$ (@lem:canp-encoding). So $\rho \le 2 m \bar\lambda^2$, $\ell \le n$ and $\gamma \ge 1/(2 n m \bar\lambda^2)$ (@thm:canp-monomer-dimer).
- The activities $0, 1/m, \dots, \lambda^*$, with the factor $1 + 2/n$ between neighbours, keep each ratio $Z(\lambda_{i-1})/Z(\lambda_i)$ at least $1/e$, in at most $2 + \frac{n + 2}{2} \ln(m \lambda^*)$ steps (@prop:canp-activity-steps). With the product estimator of Chapter 10 and the chain, this gives a Monte Carlo approximation scheme for $Z(\lambda^*)$, and so for the number of matchings (@thm:canp-count-matchings).
- The Broder chain moves on the perfect and the near-perfect matchings, with the uniform law. It gives the perfect matchings the weight $1/(1 + q)$, and its gap is at least $1/(8 m n (1 + q)^2)$ (@def:canp-broder-chain, @thm:canp-broder). The numbers $m_k$ are log-concave (@lem:canp-log-concave). So at the activity $2 \hat q$ with $\hat q \ge q$ the perfect matchings carry more than half the weight, and $m_n$ can be counted in time polynomial in $n$, $m$ and $\hat q$ (@cor:canp-perfect-count).
- In a dense bipartite graph each vertex has at least $n/2$ neighbours. Then $q \le n^2$, and the permanent of a dense $0/1$ matrix has an approximation scheme (@prop:canp-dense-ratio, @cor:canp-dense-permanent).
- The graph $H_k$, a chain of $k$ hexagons, has one perfect matching and $2^k$ near-perfect ones with the holes $u$ and $v$. So $q \ge 2^{(n-1)/3}$. The perfect matchings get the weight at most $1/(1 + 2^k)$ under the Broder chain, and at most $\frac12$ under the monomer-dimer model unless $\lambda > 2^k$ (@prop:canp-exponential-ratio).
- The Jerrum-Sinclair chain mixes in about $\Delta^2 m$ steps, and the bases of every matroid have an approximation scheme. As of 2026-12-31, the preprints of 2026 on the common bases of two matroids and on the switch chain are not refereed (@sec:canp-known).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{E}(f)$ | the Dirichlet form of a chain at the function $f$, half the mean squared change of $f$ in one stationary step | @sec:canp-dirichlet |
| $\operatorname{Var}_\pi(f)$ | the variance $\pi(f^2) - \pi(f)^2$ of a function $f$ under the law $\pi$ | @sec:canp-dirichlet |
| $Q(x, y)$, $Q(t)$ | the flow $\pi(x) P(x, y)$ of a chain from $x$ to $y$ in the stationary state, and the flow of a transition $t$ | @sec:canp-dirichlet |
| $\lambda_i$ | the $i$-th largest eigenvalue of a transition matrix, and in @sec:canp-count the $i$-th activity of a sequence from $0$ to $\lambda^*$ | @sec:canp-dirichlet |
| $\Gamma_{xy}$ | the canonical path from the state $x$ to the state $y$ | @sec:canp-paths |
| $\ell$ | the largest length of a path of a canonical path system | @sec:canp-paths |
| $\rho$ | the congestion of a canonical path system | @sec:canp-paths |
| $\mathcal{M}(G)$ | the set of the matchings of the graph $G$, the empty matching included | @sec:canp-monomer-dimer |
| $\pi_\lambda$ | the law of the monomer-dimer model with the activity $\lambda$ on the matchings of a graph | @sec:canp-monomer-dimer |
| $Z(\lambda)$ | the partition function $\sum_k m_k \lambda^k$ of the monomer-dimer model | @sec:canp-monomer-dimer |
| $m_k$ | the number of the matchings with $k$ edges of a graph | @sec:canp-monomer-dimer |
| $\bar\lambda$ | the larger of $1$ and the activity $\lambda$, $\max\{1, \lambda\}$ | @sec:canp-monomer-dimer |
| $\eta_t(I, F)$ | the encoding of the pair $(I, F)$ of matchings at the transition $t$, again a matching | @sec:canp-monomer-dimer |
| $\tau$ | the number $1$ if the transition is a slide on a cycle for the pair, and $0$ else | @sec:canp-monomer-dimer |
| $r$ | the number of the steps of the sequence of activities | @sec:canp-count |
| $\mathcal{M}_k$ | the set of the matchings with $k$ edges of a graph | @sec:canp-broder |
| $\mathcal{M}(u, v)$ | the set of the near-perfect matchings with the holes $u$ and $v$ | @sec:canp-broder |
| $q$ | the ratio $m_{n-1}/m_n$ of the numbers of near-perfect and perfect matchings | @sec:canp-broder |
| $\Omega$ | the set $\mathcal{M}_n \cup \mathcal{M}_{n-1}$ of the states of the Broder chain | @sec:canp-broder |
| $H_k$ | the graph with a vertex $u$, a chain of $k$ hexagons and a vertex $v$ | @sec:canp-fails |
