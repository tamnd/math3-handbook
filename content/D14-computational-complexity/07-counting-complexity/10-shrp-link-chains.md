---
title: "Link: Markov chains that sample"
---

This section is for the readers of P4 Stochastic Processes. The later chapters do not depend on it.

## A chain on matchings {#sec:shrp-link-matchings link=P4}

Let $\Gamma$ be a graph with $r \geq 1$ edges. We count all its matchings, also the empty one and those that are not perfect. How can we draw one at random? A Markov chain walks through the set of all matchings. In one step from the matching $M$ it stays with probability $\frac12$. Otherwise it draws an edge $uv$ uniformly.

1. If $uv \in M$, it removes $uv$.
2. If $u$ and $v$ are both free, it adds $uv$.
3. If exactly one of $u$ and $v$ is covered, it puts $uv$ in the place of the edge that covers it.
4. In all other cases it stays.

Each move can go back, by the edge that was removed or added last, and with the same probability $\frac{1}{2r}$. So the transition matrix is symmetric, and the uniform law is stationary. All matchings can reach the empty one, so the chain is irreducible. It is lazy (@def:mixt-lazy), and it converges to the uniform law.

::: proposition prop:shrp-matchings-samples (From samples to a count) {lean="none: a bound for a product of independent means, for an algorithm that draws matchings"}
Let $e_1, \dots, e_r$ be the edges, and let $N_i$ be the number of the matchings that use only $e_1, \dots, e_i$. Let $e \geq 1$. For each $i$ draw $t = 18 r e^2$ independent uniform matchings among these $N_i$, and let $Y_i$ be the fraction that does not contain $e_i$. Then $1 / (Y_1 \cdots Y_r)$ differs from $N_r$ by at most $\frac1e N_r$ with probability at least $\frac34$.
:::

::: proof
The mean of $Y_i$ is $\rho_i = N_{i-1} / N_i$, and $N_0 = 1$, so the product of the means is $1 / N_r$. If we remove $e_i$ from the matchings that contain it, we get different matchings without $e_i$. So $N_i \leq 2 N_{i-1}$ and $\rho_i \geq \frac12$. Then $\mathbb{E}[Y_i^2] = \rho_i^2 + \frac{\rho_i (1 - \rho_i)}{t} \leq \rho_i^2 (1 + \frac1t)$. For the product $Y$ of the independent $Y_i$ and $\delta = \frac{1}{18 e^2}$ we get
$$ \frac{\operatorname{Var}(Y)}{\mathbb{E}[Y]^2} \leq \left( 1 + \tfrac1t \right)^r - 1 \leq \exp(\delta) - 1 \leq \delta + \delta^2 \leq \frac{1}{16 e^2} . $$
By @thm:chebyshev-inequality $Y N_r$ is in the interval from $1 - \frac{1}{2e}$ to $1 + \frac{1}{2e}$ with probability at least $\frac34$. Then $1/Y$ differs from $N_r$ by at most $\frac{1}{2e - 1} N_r \leq \frac1e N_r$.
:::

The path with three edges has $N_1, N_2, N_3 = 2, 3, 5$ and the ratios $\frac12, \frac23, \frac35$, with the product $\frac15$.

The chain does not give exact uniform samples. After $t_{\mathrm{mix}}(\varepsilon)$ steps (@def:mixt-mixing-time) the law is within $\varepsilon$ of the uniform law, and $r t$ samples raise the probability of an error by at most $r t \varepsilon$. So all depends on the mixing time. The smallest stationary probability $1/N_r$ is at least $2^{-r}$, and a polynomial bound for the relaxation time is enough by @thm:mixt-spectral-bounds. For a lazy reversible chain @thm:mixt-cheeger gives such a bound if the conductance (@def:mixt-conductance) is at least $1/p(r)$ for a polynomial $p$: from each set with at most half of the matchings, enough moves must lead out. A proof of this kind is the main part of the paper on the permanent [@jerrumsinclairvigoda2004].

::: check chk:shrp-link-chains
1. How many matchings does the path with four edges have? What is the last ratio $\rho_4$ if $e_4$ is an end edge?
2. Let $N_i$ count only the perfect matchings of the graph with the edges $e_1, \dots, e_i$. Why does the proof fail?
:::
