---
title: The hardcore model at low activity
---

Let $G$ be a graph with $n$ vertices and the largest degree $\Delta \ge 1$, and let $\Omega$ be the set of independent sets of $G$. Glauber dynamics for the hardcore model (@def:mcmc-hardcore) picks a vertex $v$ uniformly and tosses a coin with the chance $\lambda/(1 + \lambda)$ of heads. On tails $v$ becomes empty. On heads $v$ becomes occupied if no neighbour of $v$ is occupied, and else nothing changes. In both cases a blocked vertex stays empty, so this is the chain of @sec:mcmc-rules. The bound below is Theorem 5.9 of Levin, Peres and Wilmer [@levin2017], which they prove with a coupling of all starts. We prove it by path coupling.

::: proposition prop:mcmc-hardcore-fast (Fast mixing at low activity) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
If $(\Delta - 1) \lambda < 1$, then Glauber dynamics for the hardcore model on $G$ satisfies
$$
t_{\mathrm{mix}}(\varepsilon)
    \le \Big\lceil \frac{(1 + \lambda) \, n}{1 - (\Delta - 1) \lambda} \,
    \ln \frac{n}{\varepsilon} \Big\rceil .
$$
:::

::: proof
The chain is irreducible on $\Omega$, since each independent set can move down to $\emptyset$ and up again, and $\pi$ is stationary by @prop:mcmc-glauber-reversible. We use @thm:mcmc-path-coupling with $S = \Omega$. Let $H$ join $I$ and $I \cup \{v\}$ for each $I \in \Omega$ and each vertex $v \notin I$ with $I \cup \{v\} \in \Omega$.

First, $\rho(I, J) = |I \triangle J|$, the size of the symmetric difference. Each edge of $H$ changes the symmetric difference by one element, so $\rho(I, J) \ge |I \triangle J|$. Conversely, remove the elements of $I \setminus J$ one at a time, and then add the elements of $J \setminus I$ one at a time. Each set on the way is a subset of $I$ or of $J$, so it is independent. This path has $|I \triangle J|$ edges. So $D \le n$.

Let $I$ and $J = I \cup \{v\}$ be the ends of an edge. Both copies pick the same vertex $w$ and use the same coin.

1. If $w = v$, then no neighbour of $v$ is occupied in $I$ or in $J$. Both copies do the same at $v$, so they agree. This has the chance $\frac1n$.
2. If $w$ is a neighbour of $v$, then $w$ is blocked in $J$ and stays empty there. In $I$ the vertex $w$ can become occupied only on heads, which has the chance $\lambda/(1 + \lambda)$. Then the copies differ at $v$ and $w$, and $\rho = 2$. Else they differ only at $v$.
3. Otherwise the neighbours of $w$ have the same states in $I$ and in $J$. Both copies do the same at $w$, and $\rho$ stays $1$.

There are at most $\Delta$ neighbours of $v$. So
$$
\mathbb{E} \rho(X_1, Y_1) \le 1 - \frac1n + \frac{\Delta}{n}
    \cdot \frac{\lambda}{1 + \lambda}
    = 1 - \frac{1 - (\Delta - 1) \lambda}{(1 + \lambda) \, n} .
$$
Put $\alpha = (1 - (\Delta - 1)\lambda)/((1 + \lambda) n)$. Then $0 < \alpha \le 1$, and @thm:mcmc-path-coupling with $D \le n$ gives the bound.
:::

The condition is $\lambda < 1/(\Delta - 1)$ for $\Delta \ge 2$. @sec:mcmc-known compares it with the uniqueness threshold $\lambda_c(\Delta)$, which is about $e/(\Delta - 2)$ for large $\Delta$.

::: example ex:mcmc-hardcore-p3 (The path with three vertices)
Let $G$ be the path $1, 2, 3$ with the middle vertex $2$, and $\lambda = \frac12$. The independent sets $\emptyset$, $\{1\}$, $\{2\}$, $\{3\}$, $\{1, 3\}$ have the weights $1, \frac12, \frac12, \frac12, \frac14$, so $Z = \frac{11}{4}$ and $\pi = (\frac{4}{11}, \frac{2}{11}, \frac{2}{11}, \frac{2}{11}, \frac{1}{11})$. In this order the transition matrix is
$$
P = \frac19 \begin{pmatrix}
    6 & 1 & 1 & 1 & 0 \\
    2 & 6 & 0 & 0 & 1 \\
    2 & 0 & 7 & 0 & 0 \\
    2 & 0 & 0 & 6 & 1 \\
    0 & 2 & 0 & 2 & 5
    \end{pmatrix}.
$$
For example, from $\emptyset$ the chain picks $v$ with the chance $\frac13$ and gets heads with the chance $\frac13$, so it moves to $\{v\}$ with the chance $\frac19$. Here $\Delta = 2$ and $\alpha = \frac19$, and the bound at $\varepsilon = \frac14$ is $\lceil 9 \ln 12 \rceil = \lceil 22.364 \rceil = 23$. The program `TestNumbersHardcoreP3` finds $d(4) \approx 0.2869$ and $d(5) \approx 0.2357$, so $t_{\mathrm{mix}}(\frac14) = 5$.
:::

The program `TestHardcoreCoupling` builds the coupling of the proof as an exact joint law on all graphs with at most $5$ vertices, with $\lambda = 1/\Delta$. It checks the marginals and the bound on $\mathbb{E} \rho(X_1, Y_1)$ for each edge of $H$. As for colourings, the sampler that runs the chain for the number of steps of the bound is a Monte Carlo algorithm.

::: check chk:mcmc-hardcore

1. In the case 2 of the proof, why can $w$ not become occupied in $J$?
2. For which $\lambda$ does @prop:mcmc-hardcore-fast apply to a cycle?
:::
