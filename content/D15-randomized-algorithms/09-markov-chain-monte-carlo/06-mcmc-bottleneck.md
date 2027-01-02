---
title: A lower bound from a bottleneck
---

Path coupling gives upper bounds. A chain can also be slow, and the bottleneck bound of P4 (@prop:mixt-bottleneck) shows it. Recall the flow $Q(A, B) = \sum_{x \in A, \, y \in B} \pi(x) P(x, y)$ and the conductance $\Phi(A) = Q(A, A^c)/\pi(A)$ of a set $A$ (@def:mixt-conductance). If $0 < \pi(A) \le \frac12$, then $t_{\mathrm{mix}}(\frac14) \ge 1/(4 \Phi(A))$.

Let $K_{n, n}$ be the complete bipartite graph with the sides $L$ and $R$ of $n$ vertices each. A set is independent exactly when it lies inside $L$ or inside $R$. So there are $2 \cdot 2^n - 1$ independent sets, and
$$
Z(\lambda) = 2 (1 + \lambda)^n - 1 .
$$
A typical independent set at a large activity is a large subset of one side. To move to the other side, the chain must empty the first side down to $\emptyset$, against the pull of $\lambda$ (@fig:mcmc-bottleneck).

::: proposition prop:mcmc-bipartite-bottleneck (A bottleneck on the complete bipartite graph) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
For each $\lambda > 0$, Glauber dynamics for the hardcore model on $K_{n, n}$ satisfies
$$
t_{\mathrm{mix}}(\tfrac14)
    \ge \frac{(1 + \lambda) \big((1 + \lambda)^n - 1\big)}{2 \lambda} .
$$
For $\lambda = 1$ the bound is $2^n - 1$.
:::

::: proof
The chain is irreducible (@sec:mcmc-rules). Let $A$ be the set of the nonempty subsets of $L$. Then
$$
\pi(A) = \frac{(1 + \lambda)^n - 1}{2 (1 + \lambda)^n - 1} < \frac12 .
$$
Let $I \in A$. A step changes the state at one vertex. Each vertex of $R$ is a neighbour of each vertex of $I$, so it is blocked and stays empty. A step can leave $A$ only if it empties the last vertex of $I$, so only if $I = \{u\}$ and the step goes to $\emptyset$. This step picks $u$ among $2n$ vertices and gets tails, so $P(\{u\}, \emptyset) = 1/(2n(1 + \lambda))$. With $\pi(\{u\}) = \lambda/Z$,
$$
Q(A, A^c) = n \cdot \frac{\lambda}{Z} \cdot \frac{1}{2n (1 + \lambda)}
    = \frac{\lambda}{2 Z (1 + \lambda)} .
$$
Divide by $\pi(A) = ((1 + \lambda)^n - 1)/Z$. This gives
$$
\Phi(A) = \frac{\lambda}{2 (1 + \lambda) \big((1 + \lambda)^n - 1\big)} .
$$
The bottleneck bound $t_{\mathrm{mix}}(\frac14) \ge 1/(4 \Phi(A))$ gives the claim.
:::

The graph $K_{n, n}$ has $2n$ vertices and $\Delta = n$. So for each fixed $\lambda > 0$ the mixing time grows exponentially in the number of vertices. Here @prop:mcmc-hardcore-fast gives fast mixing only for $\lambda < 1/(n - 1)$.

::: example ex:mcmc-k33 (Three vertices on each side)
Let $n = 3$ and $\lambda = 1$. There are $15$ independent sets, and $\pi$ is uniform. So $\pi(A) = \frac{7}{15}$, $Q(A, A^c) = 3 \cdot \frac{1}{15} \cdot \frac{1}{12} = \frac{1}{60}$, $\Phi(A) = \frac{1}{28}$, and the bound is $7$. The program `TestNumbersBottleneck` computes $d(29) \approx 0.2538$ and $d(30) \approx 0.2463$, so $t_{\mathrm{mix}}(\frac14) = 30$. For $n = 1, 2, 3, 4, 5$ the bounds are $1, 3, 7, 15, 31$, and the exact values are $3, 12, 30, 63, 124$.
:::

::: figure fig:mcmc-bottleneck {fig=d15-mcmc-bottleneck width=0.85}
The $15$ independent sets of $K_{3, 3}$, as the states of the chain. On the left are the $7$ nonempty subsets of $L$, by size, and on the right the $7$ of $R$. Lines join the states that one step can join. The only way from one side to the other is through $\emptyset$ in the middle, and only the three sets of size $1$ on each side lead there.
:::

The same idea gives lower bounds for colourings. On the star $K_{1, n}$ with $3$ colours, the set of colourings with the colour $1$ at the centre has the chance $\frac13$ and a small conductance (@exr:mcmc-star).

::: check chk:mcmc-bottleneck

1. Why is $\pi(A) < \frac12$ for every $\lambda > 0$?
2. Give $\Phi(A)$ for $K_{2, 2}$ with $\lambda = 1$.
:::
