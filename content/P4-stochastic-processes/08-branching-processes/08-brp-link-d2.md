---
title: "Links: random trees in D2 and the SIR model in N4"
---

This section compares results of this chapter with two chapters of other volumes. Nothing later depends on it.

## Galton-Watson trees and Lagrange inversion {#sec:brp-trees-link link=D2}

D2 Chapter 12 looks at the same lines as random plane trees, the [[galton-watson-tree|Galton-Watson trees]]. A finite plane tree $t$ has the probability $\prod_v p_{c(v)}$, where $c(v)$ is the number of children of the node $v$ (@eq:lgi-gw-probability). This is the product in the proof of @lem:brp-spine, for a whole finite tree.

Let $G(x) = \sum_n \mathbb{P}(N = n) x^n$. The founder counts 1, and each child has its own independent total, so
$$ G(x) = x f(G(x)) . $$ {#eq:brp-progeny-gf}
D2 writes $\phi$ for $f$ and $T$ for $G$. The formula of Lagrange (@thm:lgi-lagrange-inversion) solves this equation by coefficients: $[x^n] G$ is $\frac1n$ times the coefficient of $w^{n-1}$ in $f(w)^n$. This coefficient is $\mathbb{P}(S_n = n - 1)$, so the formula is @prop:brp-dwass, and D2 states it as @thm:lgi-dwass. The two proofs use different facts. Here the $\xi_i$ are exchangeable, and exactly one cyclic shift is good. There the coefficients of a power series are compared.

The link works in both directions. For the geometric law $p_k = 2^{-k-1}$ a plane tree with $n$ nodes has $n - 1$ edges, so its probability is $2^{-(n-1) - n}$. This depends only on $n$. So the tree, given $N = n$, is uniform among all plane trees with $n$ nodes, and a question about the number of trees becomes one about a branching process.

## The SIR model {#sec:brp-sir-link link=N4}

N4 Chapter 9 describes an epidemic by differential equations for the fractions $S$, $I$ and $R$ of the susceptible, infected and recovered people (@eq:lzn-sir). There, too, one number decides: with $\rho = \gamma/\beta$ the infected fraction grows while $S > \rho$. At the start $S \approx 1$, so the condition is $1/\rho > 1$, and $1/\rho = \beta/\gamma$ is the mean number of infections by one person. It is $R_0$.

The first integral of @ex:lzn-sir gives $S_\infty - \rho \ln S_\infty = 1 - \rho \ln S_0$ for the final fraction $S_\infty$. For a start with nearly no infected people, $S_0 \to 1$, this becomes $S_\infty = e^{-(1 - S_\infty)/\rho}$. With $z = 1 - S_\infty$ it is @eq:brp-final-size. For $\rho = \frac13$ and $S_0 = 0.99$ N4 finds $S_\infty = 0.0588$, and the extinction probability for $R_0 = 3$ is $0.0595$.

So the two models agree on a large outbreak. They differ at the start. The differential equations let the infected fraction grow from any small positive value if $R_0 > 1$ and nearly everybody else is susceptible. They describe averages over many infected people. While there are only a few, chance decides, and with probability $q$ the epidemic ends before the equations become a good description.
