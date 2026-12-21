---
title: Infinitely many coins
---

For the coin there is a model. P3 put the uniform law on the sequences $\{0, 1\}^{\mathbb{N}}$ with the product σ-algebra, and showed that the binary digits of a uniform point of $[0, 1)$ have this law (@prop:pspace-three-models). N6 built independent variables $X_1, X_2, \ldots$ with any given laws on $[0, 1)$ (@prop:fub-independent-sequences). So the tosses and the steps of the walk exist, with $S_n = X_1 + \cdots + X_n$.

These constructions use independence. Many sequences are not given in this form. A Markov chain is given by its kernel, and Pólya's urn by its rule of draws. In each case we know, for each $n$, the law of the first $n$ terms. P3 proved that such laws come from one law on $\mathbb{R}^{\mathbb{N}}$ when they agree with each other (@thm:indep-kolmogorov-extension), and P3 used this for chains on a countable set.

## Times that cannot be listed

The Gaussian walk is also a family of Gaussian vectors. For $m \le n$ the step sum $S_n - S_m$ is independent of $S_m$, so
$$ \operatorname{Cov}(S_m, S_n) = \operatorname{Var}(S_m) = m = \min(m, n) . $$ {#eq:kext-min-cov}
So for times $t_1, \ldots, t_k$ the vector $(S_{t_1}, \ldots, S_{t_k})$ has the law $\mathcal{N}(0, K)$ with $K_{ij} = \min(t_i, t_j)$. The formula makes sense for real times $s, t \ge 0$. A random function $(B_t)_{t \ge 0}$ whose values at finitely many times have these laws is Brownian motion without the condition on its paths.

P3 built Brownian motion by Lévy's construction, with a series that is special to it (@thm:brown-levy-construction). For a general covariance there is no such series. The times $[0, \infty)$ cannot be listed as $t_1, t_2, \ldots$, so @thm:indep-kolmogorov-extension does not apply.

## What the chapter does

We start from a set $T$ of times, a state space $E$, and for each finite set $J \subseteq T$ a law $\mu_J$ on $E^J$. If these laws agree with each other, is there one law on the set $E^T$ of all functions from $T$ to $E$ whose images on the $E^J$ are the $\mu_J$? Kolmogorov proved in 1933 that the answer is yes when $E$ is the line [@kolmogorov1933]. We prove it for each Polish space $E$ and each set $T$. This keeps the promise of P3, Section 3.2.

The law on $E^T$ lives on a σ-algebra that sees countably many times at once and no more. So "the path is continuous" is not an event for this law. Chapter 10 of this volume returns to this point when it builds Brownian motion on the continuous paths. @fig:kext-map shows the plan of the chapter.

::: figure fig:kext-map {fig=p4-kext-map width=1.0}
The plan of the chapter. Finite-dimensional laws (Section 1.2) that are consistent (Section 1.3) give one law on the paths (Section 1.4), and the coordinates of the paths then form the canonical process (Section 1.5). The two lower boxes show what this law cannot see (Section 1.6) and the chains that it builds (Sections 1.7 and 1.8).
:::

::: check chk:kext-opening
1. Find the covariance matrix of $(S_1, S_2, S_3)$ for the Gaussian walk, and the law of $S_3 - S_1$.
2. Given the law $\mathcal{N}(0, K)$ of $(S_1, S_2, S_3)$, how do you get the law of $(S_1, S_3)$? Write it with a $2 \times 3$ matrix.
3. Why do the laws of $S_1, S_2, \ldots$ one at a time not fix the law of the sequence? Give two sequences with the same laws of single terms.
:::
