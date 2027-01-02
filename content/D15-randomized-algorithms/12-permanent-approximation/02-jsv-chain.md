---
title: Hole weights and the chain
---

In this section we fix $n \ge 1$ and work on the complete bipartite graph $K_{n,n}$. Its rows are $u_1, \dots, u_n$ and its columns are $v_1, \dots, v_n$. We keep the letters $u$ and $y$ for rows and $v$ and $z$ for columns, and we write $uv$ or $(u, v)$ for the edge between the row $u$ and the column $v$.

We write $\mathcal{M}$ for the set of perfect matchings of $K_{n,n}$, and $\mathcal{M}(u, v)$ for the set of near-perfect matchings with the holes $u$ and $v$ (@def:canp-near-perfect). In Chapter 11 the same letter with a subscript counted edges; here $\mathcal{M}$ is always the set of the $n!$ perfect matchings. Each hole pair $(u, v)$ is possible, and the state space of our chain is
$$
\Omega = \mathcal{M} \cup \bigcup_{u, v} \mathcal{M}(u, v) .
$$
A near-perfect matching with the holes $u$ and $v$ is a perfect matching of $K_{n-1,n-1}$, so $|\mathcal{M}(u, v)| = (n-1)!$ and $|\Omega| = n! + n^2 (n-1)! = (n + 1) \, n!$. We call $\mathcal{M}$ and the $n^2$ sets $\mathcal{M}(u, v)$ the $n^2 + 1$ *classes* of $\Omega$.

## Activities and hole weights

::: definition def:jsv-activities (Edge activities) {lean="none: planned for Math3/D15/Ch12Permanent.lean, as a function on Fin n × Fin n with positive values and the product over the edges of a matching"}
An assignment of **edge activities** is a function $\lambda$ that gives each pair $(u, v)$ of a row and a column a number $\lambda(u, v) > 0$. For a matching $M$ and a set $S$ of matchings we write
$$
\lambda(M) = \prod_{uv \in M} \lambda(u, v) , \qquad \lambda(S) = \sum_{M \in S} \lambda(M) .
$$
:::

By @sec:jsv-opening, $\lambda(\mathcal{M})$ is the permanent of the matrix $(\lambda(u_i, v_j))$. In the same way, $\lambda(\mathcal{M}(u, v))$ is the permanent of this matrix without the row $u$ and the column $v$. A matrix $A$ with entries $\ge 0$ gives activities by $\lambda(u_i, v_j) = a_{ij}$ only if all entries are positive. @sec:jsv-annealing replaces each entry $0$ by a small positive number, so that all activities are positive, and shows that this changes the permanent very little.

::: definition def:jsv-hole-weight (Hole weights) {lean="none: planned for Math3/D15/Ch12Permanent.lean, as a second positive function on Fin n × Fin n and a weight on the states"}
An assignment of **hole weights** is a function $w$ that gives each pair $(u, v)$ a number $w(u, v) > 0$. Together with edge activities $\lambda$ it defines the weight
$$
\Lambda(M) = \begin{cases}
\lambda(M) & \text{if } M \in \mathcal{M} , \\
\lambda(M) \, w(u, v) & \text{if } M \in \mathcal{M}(u, v) ,
\end{cases}
$$
of each state $M \in \Omega$, and the law $\pi(M) = \Lambda(M)/Z$ on $\Omega$, where $Z = \Lambda(\Omega)$.
:::

So a near-perfect matching gets the factor $w(u, v)$ for the places $u$ and $v$ of its holes. With $\lambda = 1$ and $w = 1$, the law $\pi$ is uniform on $\Omega$, as for the Broder chain. We write
$$
p = \pi(\mathcal{M}) , \qquad \mu(M) = \frac{\pi(M)}{p} = \frac{\lambda(M)}{\lambda(\mathcal{M})} \quad (M \in \mathcal{M})
$$
for the share of the perfect matchings and for the law $\pi$ conditioned on $\mathcal{M}$. The law $\mu$ does not depend on $w$. It is the law that we want to sample: with $\lambda$ from a matrix $A > 0$, it chooses the perfect matching of the permutation $\sigma$ with a probability proportional to the term $\prod_i a_{i \sigma(i)}$ of $\operatorname{per} A$.

## The chain

::: definition def:jsv-chain (Chain with hole weights) {lean="none: planned for Math3/D15/Ch12Permanent.lean, as a Matrix.rowStochastic matrix on the perfect and near-perfect matchings of the complete bipartite graph"}
Let $\lambda$ be edge activities and $w$ hole weights. The chain on $\Omega$ moves from the state $M$ as follows. With probability $\frac12$ it stays at $M$. Else it chooses a pair $(u, v)$ uniformly at random among the $n^2$ pairs of a row and a column, and it forms a proposal $M'$:

1. if $M \in \mathcal{M}$ and $uv \in M$, then $M' = M - uv$, which is in $\mathcal{M}(u, v)$;
2. if $M \in \mathcal{M}(u, v)$, then $M' = M + uv$, which is in $\mathcal{M}$;
3. if $M \in \mathcal{M}(u, z)$ with $z \ne v$, and $yv \in M$, then $M' = M + uv - yv$, which is in $\mathcal{M}(y, z)$;
4. if $M \in \mathcal{M}(y, v)$ with $y \ne u$, and $uz \in M$, then $M' = M + uv - uz$, which is in $\mathcal{M}(y, z)$;
5. in all other cases $M' = M$.

Then it moves to $M'$ with probability $\min\{1, \Lambda(M')/\Lambda(M)\}$, and else it stays at $M$.
:::

We call the moves of the four kinds *down moves*, *up moves*, *row slides* and *column slides*. A row slide moves the row hole from $u$ to $y$, and a column slide moves the column hole from $v$ to $z$. The proposal is the proposal of @def:canp-js-chain for the edge $uv$ of $K_{n,n}$. For a near-perfect $M$ with $uv \in M$, the proposal of @def:canp-js-chain is a down move, and it leaves $\Omega$; our chain stays at $M$ in this case, as the Broder chain does (@def:canp-broder-chain). So the chain of @def:canp-broder-chain on $K_{n,n}$ is our chain with $\lambda = 1$ and $w = 1$, and in general our chain is the Broder chain on $K_{n,n}$ with the Metropolis rule for the weight $\Lambda$. This is the chain of [@jerrumsinclairvigoda2000, p. 9], where the four kinds are listed in the same order.

The ratio $\Lambda(M')/\Lambda(M)$ needs only the few numbers that the move changes:

- for a down move it is $w(u, v)/\lambda(u, v)$, and for an up move $\lambda(u, v)/w(u, v)$;
- for a row slide from $\mathcal{M}(u, z)$ to $\mathcal{M}(y, z)$ it is $\lambda(u, v) \, w(y, z) / (\lambda(y, v) \, w(u, z))$;
- for a column slide from $\mathcal{M}(y, v)$ to $\mathcal{M}(y, z)$ it is $\lambda(u, v) \, w(y, z) / (\lambda(u, z) \, w(y, v))$.

So one step of the chain costs a constant number of operations, if the chain stores the matching in two arrays, the column of each row and the row of each column. The function `propose` of the program computes these ratios, and `Step` makes one step. The program calls the row slides `slide` and the column slides `twist`.

```go file=examples/D15/permanent/chain.go region=step
// propose returns the kind of the proposal for the pair (u, v), the
// vertex y or z that loses its edge, and the ratio Lambda(M')/Lambda(M).
func (c *Chain) propose(u, v int) (kind, x int, r float64) {
	hu, hv := c.HU, c.HV
	switch {
	case hu < 0:
		if c.Row[u] == v {
			return down, -1, c.W[u][v] / c.Lam[u][v]
		}
	case u == hu && v == hv:
		return up, -1, c.Lam[u][v] / c.W[u][v]
	case u == hu:
		y := c.Col[v]
		r = c.Lam[u][v] / c.Lam[y][v] * c.W[y][hv] / c.W[hu][hv]
		return slide, y, r
	case v == hv:
		z := c.Row[u]
		r = c.Lam[u][v] / c.Lam[u][z] * c.W[hu][z] / c.W[hu][hv]
		return twist, z, r
	}
	return none, -1, 1
}

// Step makes one move: stay with probability 1/2, else choose (u, v)
// uniformly among the n^2 pairs and accept the proposal with the
// probability min{1, Lambda(M')/Lambda(M)}.
func (c *Chain) Step(rng *rand.Rand) {
	if rng.IntN(2) == 0 {
		return
	}
	u, v := rng.IntN(c.N), rng.IntN(c.N)
	kind, x, r := c.propose(u, v)
	if kind != none && (r >= 1 || rng.Float64() < r) {
		c.apply(kind, u, v, x)
	}
}
```

::: proposition prop:jsv-chain-reversible (The chain is reversible) {lean="none: planned for Math3/D15/Ch12Permanent.lean, with detailed balance checked case by case for the four kinds of move"}
The chain of @def:jsv-chain is lazy, irreducible and reversible with respect to $\pi$. For two states $M \ne M'$ with $P(M, M') > 0$,
$$
Q(M, M') = \pi(M) \, P(M, M') = \frac{\min\{\pi(M), \pi(M')\}}{2 n^2} .
$$ {#eq:jsv-flow}
:::

::: proof
Let $M \ne M'$ be two states, and suppose that the pair $(u, v)$ proposes $M'$ at $M$. Then $uv$ is the edge that the move adds or removes, and for the slides it is the edge that the move adds. So at most one pair proposes $M'$ at $M$, and
$$
P(M, M') = \frac12 \cdot \frac{1}{n^2} \min\Big\{1, \frac{\Lambda(M')}{\Lambda(M)}\Big\} .
$$
The reverse move has the same form. The up move at $(u, v)$ reverses the down move at $(u, v)$. A row slide takes $M \in \mathcal{M}(u, z)$ to $M' = M + uv - yv \in \mathcal{M}(y, z)$. At $M'$ the pair $(y, v)$ gives a row slide, since $y$ is the row hole and $v$ is covered by the edge $uv$, and it gives $M' + yv - uv = M$. In the same way, the pair $(u, z)$ reverses a column slide. So $P(M', M) > 0$ exactly when $P(M, M') > 0$, and then
$$
\pi(M) P(M, M') = \frac{1}{2 n^2 Z} \min\{\Lambda(M), \Lambda(M')\} = \pi(M') P(M', M) .
$$
This is @eq:jsv-flow. By @prop:detailed-balance-stationary, $\pi$ is stationary and the chain is reversible. The chain stays with probability at least $\frac12$, so it is lazy.

All weights are positive, so each proposal is accepted with positive probability. From $M \in \mathcal{M}(u, v)$ the up move reaches a perfect matching. Let $M \in \mathcal{M}$ contain the edges $uv$ and $yz$. The down move at $(u, v)$, the row slide at $(u, z)$ and the up move at $(y, v)$ lead to $M - uv - yz + uz + yv$. As permutations, this is $M$ followed by a transposition of two columns. The transpositions generate all permutations, so each state leads to each perfect matching, and each perfect matching leads to each state by a down move and slides. So the chain is irreducible.
:::

::: example ex:jsv-k22 (The chain on $K_{2,2}$)
Take $n = 2$, $\lambda = 1$ and $w = 2$ on all four pairs. The two perfect matchings are $M_1 = \{u_1 v_1, u_2 v_2\}$ and $M_2 = \{u_1 v_2, u_2 v_1\}$. Each class $\mathcal{M}(u, v)$ has one element, the single edge that misses $u$ and $v$. So $\Lambda = 1$ on $\mathcal{M}$, $\Lambda = 2$ on the $4$ near-perfect matchings, $Z = 10$, and each of the $5$ classes has the probability $\frac15$.

From $M_1$, the pairs $(u_1, v_1)$ and $(u_2, v_2)$ give down moves with the ratio $2$, which are always accepted. So $P(M_1, N) = \frac18$ for the two states $N$ below $M_1$, and $M_1$ stays with probability $\frac34$. From $N = \{u_2 v_2\} \in \mathcal{M}(u_1, v_1)$, the pair $(u_1, v_1)$ gives the up move to $M_1$, with the ratio $\frac12$. The pair $(u_1, v_2)$ gives the row slide to $\{u_1 v_2\} \in \mathcal{M}(u_2, v_1)$, and the pair $(u_2, v_1)$ gives the column slide to $\{u_2 v_1\} \in \mathcal{M}(u_1, v_2)$, both with the ratio $1$. The pair $(u_2, v_2)$ proposes to delete the only edge, and the chain stays. So $P(N, M_1) = \frac1{16}$, and detailed balance holds: $\frac1{10} \cdot \frac18 = \frac2{10} \cdot \frac1{16}$. The $4$ near-perfect matchings form a cycle of slides, and each perfect matching is joined to two opposite states of this cycle.
:::

::: pitfall pit:jsv-slide-ratio (A slide changes the hole weight)
A slide does not change the number of edges, so it is easy to forget the hole weights in its ratio. But it moves a hole, and $\Lambda$ changes by $w(y, z)/w(u, z)$ for a row slide, besides the change of the activities. With this factor left out, the chain is reversible for a wrong law.
:::

The program `TestChainLaw` runs the chain on $K_{3,3}$ with random activities in $[0.1, 1]$ and random hole weights within the factor $2$ of the ideal ones of @sec:jsv-ideal. After $2 \cdot 10^6$ steps from the seed $(9, 10)$, the observed shares of the $10$ classes differ from the exact shares by at most $0.00096$.

::: check chk:jsv-chain

1. On $K_{3,3}$, let $M = \{u_2 v_1, u_3 v_3\} \in \mathcal{M}(u_1, v_2)$. Which proposal does each of the pairs $(u_1, v_1)$, $(u_3, v_2)$ and $(u_2, v_3)$ give?
2. In @ex:jsv-k22, replace the hole weights by $w = 1$. Find the share of the perfect matchings.
:::
