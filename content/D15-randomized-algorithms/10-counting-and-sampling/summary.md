---
title: Summary
---

- A fully polynomial randomized approximation scheme gives an estimate within the factor $1 \pm \varepsilon$ with probability at least $\frac34$, in time polynomial in $|x|$ and $1/\varepsilon$. The median of an odd number, at least $8\ln(1/\delta)$, of runs lowers the probability of failure to $\delta$ (@def:cntg-fpras). A fully polynomial almost uniform sampler gives a law within $\delta$ of uniform in time polynomial in $|x|$ and $\ln(1/\delta)$ (@def:cntg-fpaus).
- A problem is self-reducible if its solutions split into those of a few smaller instances, down to leaves with at most one solution (@def:cntg-self-reducible). Matchings, satisfying assignments and colourings are examples.
- For the graphs $G_i$ with the first $i$ edges, each ratio $|\mathcal{M}(G_{i-1})|/|\mathcal{M}(G_i)|$ lies in $[\frac12, 1]$, and $|\mathcal{M}(G)|$ is the reciprocal of their product (@prop:cntg-matching-ratios).
- A product of $\ell$ independent estimates, each with relative variance at most $c/s$, has relative variance at most $(1 + c/s)^\ell - 1$, which is at most $\varepsilon^2/8$ for $s \ge 16c\ell/\varepsilon^2$ (@thm:cntg-product-estimator, @cor:cntg-median-product).
- A sampler within $\varepsilon/(6\ell)$ of uniform moves each ratio of at least $\frac12$ by a factor at most $1 \pm \varepsilon/(3\ell)$ (@lem:cntg-biased-ratios). With $\lceil 1152\ell/\varepsilon^2 \rceil$ samples for each ratio, the product of the shares gives either end of the chain within $1 \pm \varepsilon$ (@thm:cntg-jvv-counting).
- Karp and Luby: draw a pair of a set and one of its elements, and count it if the set is the first one that contains the element. The share of hits is at least $1/m$, so $\lceil 4m/\varepsilon^2 \rceil$ trials estimate the size of a union of $m$ sets, such as the solutions of a formula in disjunctive normal form (@alg:cntg-karp-luby, @thm:cntg-karp-luby).
- With a counter, walk down the tree of self-reducibility by estimated shares and accept the leaf with probability $\beta/\tilde p$. The output lies within $\delta$ of uniform, in time polynomial in $|x|$ and $\ln(1/\delta)$ (@alg:cntg-jvv-sampler, @thm:cntg-jvv-sampling). So for self-reducible problems counting and sampling are equally hard.
- Adding an edge to a graph of the largest degree at most $\Delta$ keeps at least the share $(q - \Delta)/(q - \Delta + 1)$ of its $q$-colourings (@prop:cntg-colouring-ratios). With Glauber dynamics this gives an approximation scheme for the number of $q$-colourings when $q > 2\Delta$ (@thm:cntg-colourings).
- Perfect matchings of planar graphs are easy to count exactly. If deciding is NP-complete, no scheme exists unless RP $=$ NP, and independent sets are hard to count approximately although deciding is trivial. The volume of a convex body has a scheme by random walks. As of 2026-12-31, two preprints on contingency tables are not refereed (@sec:cntg-known).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{M}(G)$ | the set of the matchings of the graph $G$, the empty matching included | @sec:cntg-opening |
| $\Omega(x)$, $f(x)$ | the set of the solutions of the instance $x$, and its size $f(x) = \lvert \Omega(x) \rvert$ | @sec:cntg-schemes |
| $\bot$ | the output of a sampler that fails; it is not a solution | @sec:cntg-schemes |
| $G_i$ | the graph with the vertices of $G$ and its first $i$ edges $e_1, \dots, e_i$ | @sec:cntg-schemes |
| $\rho_i$ | the ratio of the sizes of two neighbouring sets of a chain, at least $\frac12$ | @sec:cntg-schemes |
| $X_i$ | the share of the samples for the ratio $i$ that lie in the smaller set | @sec:cntg-product |
| $Y$ | the product $X_1 \cdots X_\ell$ of the estimated ratios | @sec:cntg-product |
| $\mu_i$ | the mean $\mathbb{E} X_i$, equal to $\rho_i$ for exact samples | @sec:cntg-product |
| $W$ | the sum $\lvert S_1 \rvert + \dots + \lvert S_m \rvert$ of the sizes of the sets of a union | @sec:cntg-karp-luby |
| $\hat C(y)$ | the result of one call of the counter at the node $y$, a median of runs | @sec:cntg-jvv-sampling |
| $\tilde{p}$ | the estimated probability of a path of the tree of self-reducibility | @sec:cntg-jvv-sampling |
| $\beta$ | the level of acceptance of the sampler of Jerrum, Valiant and Vazirani | @sec:cntg-jvv-sampling |
| $\Omega_q(H)$ | the set of the proper $q$-colourings of the graph $H$ | @sec:cntg-colourings |
