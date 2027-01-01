---
title: Two rules
---

Let $\pi$ be a law on a finite set $S$ with $\pi(x) > 0$ for all $x$. We want a Markov chain on $S$ with the stationary law $\pi$, whose steps are easy to compute. Often we know $\pi$ only up to a constant factor, as for the uniform law on the proper colourings of a large graph. Both rules below use only ratios of values of $\pi$.

## The Metropolis chain

::: definition def:mcmc-metropolis (Metropolis chain) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean, with the matrix as Matrix.rowStochastic"}
Let $H$ be a connected graph with the vertex set $S$, the graph of moves, and let $M$ be at least the largest degree of $H$. The **Metropolis chain** for $\pi$ on $H$ has the transition matrix
$$
P(x, y) = \frac1M \min\Big(1, \frac{\pi(y)}{\pi(x)}\Big)
$$
for the neighbours $y$ of $x$ in $H$, $P(x, y) = 0$ for the other $y \ne x$, and $P(x, x) = 1 - \sum_{y \ne x} P(x, y)$.
:::

From $x$ the chain proposes each neighbour of $x$ with the chance $1/M$, and it stays at $x$ with the rest of the chance. It accepts a proposed $y$ with the chance $\min(1, \pi(y)/\pi(x))$. The proposal $Q(x, y) = 1/M$ for neighbours and $Q(x, x) = 1 - \deg(x)/M$ is symmetric. So the Metropolis theorem of P1 (@thm:metropolis-stationary) applies: $\pi$ satisfies detailed balance, it is stationary, and the chain is irreducible because $H$ is connected.

::: example ex:mcmc-die (A loaded die)
Let $S = \{1, \dots, 6\}$, $\pi(i) = i/21$, let $H$ be the path $1, 2, \dots, 6$ and $M = 2$. A move up is always accepted, and a move from $i$ down to $i - 1$ is accepted with the chance $(i - 1)/i$ (@fig:mcmc-metropolis). So $P(i, i + 1) = \frac12$ for $i \le 5$, $P(i, i - 1) = \frac{i - 1}{2i}$ for $i \ge 2$, and
$$
P(1, 1) = \tfrac12, \quad P(i, i) = \tfrac{1}{2i} \ (2 \le i \le 5),
    \quad P(6, 6) = \tfrac{7}{12}.
$$
The program `TestNumbersMetropolis` computes $d(t)$ exactly. The worst start is $1$, and $d(8) \approx 0.2751$ and $d(9) \approx 0.2351$, so $t_{\mathrm{mix}}(\frac14) = 9$. From the start $6$ the distance is $0.2102$ at the time $4$, already below $\frac14$.
:::

::: figure fig:mcmc-metropolis {fig=d15-mcmc-metropolis width=0.8}
The Metropolis chain of @ex:mcmc-die. Each arrow up is a proposal with the chance $\frac12$ that is always accepted. The arrow down from $i$ is accepted with the chance $(i - 1)/i$, which is its label. The bars show $\pi(i) = i/21$.
:::

## Glauber dynamics

Now let $S \subseteq A^V$, where $V$ is a set of $n$ sites, often the vertices of a graph, and $A$ is a finite set of spins or colours. For $x \in S$ and $v \in V$ let $S_{x, v}$ be the set of $y \in S$ that agree with $x$ at all sites other than $v$. It contains $x$.

::: definition def:mcmc-glauber (Glauber dynamics) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean, as a ProbabilityTheory.Kernel"}
**Glauber dynamics** for $\pi$ is the chain that picks a site $v$ uniformly and then moves from $x$ to $y \in S_{x, v}$ with the chance $\pi(y)/\pi(S_{x, v})$. So
$$
P(x, y)
    = \frac1n \sum_{v \,:\, y \in S_{x, v}} \frac{\pi(y)}{\pi(S_{x, v})}.
$$
:::

In each step the new spin at $v$ has the law of the spin at $v$ under $\pi$, given all other spins. This is why physicists call the chain the heat bath. For $y \ne x$ the sum has at most one term, the site where $x$ and $y$ differ.

::: proposition prop:mcmc-glauber-reversible (Glauber dynamics is reversible) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
The law $\pi$ satisfies detailed balance for Glauber dynamics. So $\pi$ is a stationary law.
:::

::: proof
Let $x \ne y$. If $x$ and $y$ differ at two or more sites, then no set $S_{x, v}$ contains $y$, and no set $S_{y, v}$ contains $x$. So $P(x, y) = P(y, x) = 0$. If they differ exactly at $v$, then $x$ and $y$ agree off $v$, so $S_{x, v} = S_{y, v}$. Then
$$
\pi(x) P(x, y) = \frac{\pi(x) \pi(y)}{n \, \pi(S_{x, v})} = \pi(y) P(y, x).
$$
Detailed balance gives a stationary law (@prop:detailed-balance-stationary).
:::

For proper $q$-colourings of a graph $G = (V, E)$ with the uniform law, let $A_v(x)$ be the set of colours that no neighbour of $v$ has under $x$. The map $y \mapsto y(v)$ is a bijection from $S_{x, v}$ onto $A_v(x)$. So Glauber dynamics gives $v$ a uniform colour from $A_v(x)$, and this is the rule of @sec:mcmc-opening.

::: definition def:mcmc-hardcore (Hardcore model) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Let $G = (V, E)$ be a graph and $\lambda > 0$, the activity. The **hardcore model** is the law on the independent sets $I$ of $G$ with
$$
\pi(I) = \frac{\lambda^{|I|}}{Z(\lambda)},
    \qquad Z(\lambda) = \sum_{J} \lambda^{|J|},
$$
where the sum is over all independent sets $J$.
:::

Write an independent set as a vector in $\{0, 1\}^V$. If a neighbour of $v$ is in $I$, then $S_{I, v} = \{I\}$. Otherwise $S_{I, v} = \{I \setminus \{v\}, I \cup \{v\}\}$. So Glauber dynamics picks $v$ and makes it empty if a neighbour is occupied. Else it makes $v$ occupied with the chance $\lambda/(1 + \lambda)$ and empty with the chance $1/(1 + \lambda)$. The chain is irreducible, since each set can go down to $\emptyset$ and back.

::: definition def:mcmc-ising (Ising model) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Let $G = (V, E)$ be a graph and $\beta \ge 0$, the inverse temperature. The **Ising model** is the law on $\{-1, +1\}^V$ with
$$
\pi(\sigma)
    = \frac1Z \exp\Big(\beta \sum_{uv \in E} \sigma_u \sigma_v\Big).
$$
:::

Let $d(\sigma)$ be the number of edges whose ends have different spins. Then the sum in the exponent is $|E| - 2 d(\sigma)$, so $\pi(\sigma)$ is proportional to $r^{-d(\sigma)}$ with $r = e^{2\beta}$. Let $s_v(\sigma)$ be the sum of the spins of the neighbours of $v$. Glauber dynamics sets the spin at $v$ to $+1$ with the chance
$$
p_v(\sigma) = \frac{e^{\beta s_v(\sigma)}}{e^{\beta s_v(\sigma)}
    + e^{-\beta s_v(\sigma)}}
    = \frac{r^{s_v(\sigma)}}{r^{s_v(\sigma)} + 1},
$$
and to $-1$ otherwise. With $r = 2$ and largest degree $2$ these chances are $\frac15$, $\frac13$, $\frac12$, $\frac23$ and $\frac45$.

## Irreducibility for colourings

Let $\Delta$ be the largest degree of $G$. With $q \ge \Delta + 1$ colours a proper colouring exists, by the greedy method. But @sec:mcmc-opening shows that $q = \Delta + 1$ is not enough for irreducibility. One colour more is enough.

::: proposition prop:mcmc-colouring-irreducible (Irreducibility with Δ + 2 colours) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
If $q \ge \Delta + 2$, then Glauber dynamics on the proper $q$-colourings of $G$ is irreducible and aperiodic.
:::

::: proof
Let $x$ and $y$ be proper colourings, and number the vertices $v_1, \dots, v_n$. We move from $x$ to $y$ in $n$ phases. Before the phase $k$ the present colouring $z$ is proper, and $z(v_i) = y(v_i)$ for all $i < k$.

In the phase $k$ let $c = y(v_k)$. Take each neighbour $u$ of $v_k$ with $z(u) = c$. It is not one of $v_1, \dots, v_{k-1}$: these have the colours of $y$, and $y(u) \ne y(v_k) = c$ since $u$ is a neighbour of $v_k$. The neighbours of $u$ use at most $\Delta$ colours. So at least $q - \Delta - 1 \ge 1$ colours are different from $c$ and from the colours of the neighbours of $u$. Give $u$ one of them. This is a move of the chain with a positive chance, it keeps $z$ proper, and it gives no neighbour of $v_k$ the colour $c$. After these moves, $c \in A_{v_k}(z)$, and a last move gives $v_k$ the colour $c$. The colours of $v_1, \dots, v_{k-1}$ did not change.

After the phase $n$ we have $z = y$. Each move has a positive chance, so $y$ can be reached from $x$, and the chain is irreducible. Since $x(v) \in A_v(x)$, we have $P(x, x) > 0$, so the irreducible chain is aperiodic (P1 Chapter 12).
:::

::: example ex:mcmc-many-colours (Cycles with three and four colours)
The cycle $C_6$ has $\Delta = 2$. With $3$ colours it has $2^6 + 2 = 66$ proper colourings. The $6$ colourings of the form $abcabc$ are frozen: each vertex sees two different colours, so $P(x, x) = 1$. The program `TestC6ThreeColours` finds that the other $60$ colourings form one closed class. With $4$ colours there are $3^6 + 3 = 732$ proper colourings, and with $5$ colours on $C_5$ there are $1020$. Here $q \ge \Delta + 2$, so the chain is irreducible by @prop:mcmc-colouring-irreducible, and `TestManyColoursIrreducible` checks this.
:::

The program also checks @prop:mcmc-glauber-reversible exactly on all graphs with at most $5$ vertices, one graph for each class of isomorphic graphs, $52$ graphs in all. It does this for colourings with $\Delta + 2$ colours, for the hardcore model with $\lambda = \frac23$, for the Ising model with $r = 2$ and for the Metropolis chain. It compares the number of colourings with a count by inclusion and exclusion over the sets of edges, and the sum $Z(\lambda)$ with a count by a recursion over the vertices.

::: check chk:mcmc-rules

1. Write the Metropolis chain for the uniform law on the vertices of a cycle. What is it?
2. On the path with $3$ vertices, give the chance that Glauber dynamics for the hardcore model moves from $\emptyset$ to $\{2\}$, where $2$ is the middle vertex.
:::
