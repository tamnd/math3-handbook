---
title: Hamiltonian paths and the limits of the mean
---

The last application uses the mean in the other direction: a count is at least its mean somewhere. Then we look at what the mean cannot tell us, which is the subject of the next two chapters.

## Szele's theorem

A [[hamiltonian-path|Hamiltonian path]] of a tournament is an order $v_1, \dots, v_n$ of all players in which $v_i$ beats $v_{i+1}$ for each $i$. Rédei proved that every tournament has one, and in fact an odd number of them (@thm:dig-redei). How many can a tournament have? The transitive tournament has exactly one. In 1943 Szele asked for the largest number, and he found the first lower bound with a random tournament [@szele1943]. It is one of the first uses of probability in combinatorics.

::: proposition prop:fmm-szele (Szele)
For every $n \ge 1$, some tournament on $n$ players has at least $n!/2^{n-1}$ Hamiltonian paths.
:::

::: proof
Choose a random tournament on the players $1, \dots, n$, each game decided by a fair coin. For each of the $n!$ orders $\sigma = (v_1, \dots, v_n)$ of the players, let $A_\sigma$ be the event that $v_i$ beats $v_{i+1}$ for $i = 1, \dots, n - 1$. These are $n - 1$ distinct games, so $P(A_\sigma) = 2^{-(n-1)}$. The number $X$ of Hamiltonian paths is the number of events $A_\sigma$ that occur. By @eq:fmm-mean-count,
$$
\mathbb{E} X = \sum_\sigma P(A_\sigma) = \frac{n!}{2^{n-1}},
$$
and by @prop:dp-first-moment some tournament has $X \ge n!/2^{n-1}$.
:::

The function `HamPaths` of the package `examples/D4/tournament` counts Hamiltonian paths by dynamic programming over the sets of players. For $n = 3, 4, 5, 6$ the bound is $1.5$, $3$, $7.5$ and $22.5$, and the true maxima are $3$, $5$, $15$ and $45$. The tournament $Q_7$ of @fig:fmm-opening has 189 Hamiltonian paths, against the bound $7!/2^6 = 78.75$. Alon proved that no tournament on $n$ players has more than $c \, n^{3/2} \, n!/2^{n-1}$ Hamiltonian paths, for a constant $c$. So the random tournament is optimal up to a factor polynomial in $n$, although $n!/2^{n-1}$ itself grows faster than any exponential.

## A large mean and a zero count

The first moment method has two halves, and they are not equal. If $\mathbb{E} X < 1$, then $P(X = 0) > 0$. If $\mathbb{E} X$ is large, we may want $P(X > 0)$ close to 1, but the mean does not give it. A count can have a large mean because it is huge on a rare event.

Here is a natural example. Let $G$ be a random graph on $n$ vertices in which each of the $\binom{n}{2}$ pairs is an edge with probability $p$, independently. Let $H$ be the graph $K_4$ with one more vertex joined to one vertex of the $K_4$. It has 5 vertices and 7 edges. Let $X$ be the number of copies of $H$ in $G$, and $Y$ the number of copies of $K_4$. A copy of $H$ occupies 5 vertices and needs 7 edges, so
$$
\mathbb{E} X \ge c_1 n^5 p^7, \qquad \mathbb{E} Y \le n^4 p^6,
$$
for a constant $c_1 > 0$ and $n \ge 5$. Take $p = n^{-0.7}$. Then $\mathbb{E} X \ge c_1 n^{0.1} \to \infty$, while $\mathbb{E} Y \le n^{-0.2} \to 0$. Every copy of $H$ contains a copy of $K_4$, so by @eq:fmm-first-moment,
$$
P(X > 0) \le P(Y > 0) \le \mathbb{E} Y \le n^{-0.2} \to 0.
$$
So $X$ has a mean that tends to infinity, and $X = 0$ with probability tending to 1. The mean is large because, on the rare event that $G$ has a $K_4$, that $K_4$ has many pendant vertices.

The same happens in @fig:fmm-mean in reverse: the mean of the number of monochromatic $K_4$ is $74.375$, but the count can be $0$. The mean is a single number and it does not see the shape of the law.

To prove that a count is positive with high probability, we need more than its mean. Chapter 3 bounds $P(X = 0)$ by the variance: $P(X = 0) \le \operatorname{Var} X / (\mathbb{E} X)^2$, the second moment method. It applies when the copies of a structure are nearly independent, which fails for $H$ above. Chapter 2 keeps the first moment but repairs the random object: it deletes the bad features instead of asking for none.

## What the chapter did not cover

Besides Chapters 2 and 3, the local lemma of Chapter 5 gives a coloring when each edge of a hypergraph meets few others, even if the hypergraph has many edges. The proofs of this chapter give existence, and Chapter 11 turns several of them into deterministic algorithms by conditional expectations. Explicit constructions, such as the quadratic residue tournaments of @rem:fmm-paley, need the bounds on character sums of number theory, which this volume does not develop. The averaging arguments behind the first moment, written as double counting without probability, are the subject of Chapter 6 of the volume on olympiad combinatorics. The volume on combinatorics gives sharper estimates of binomial coefficients through generating functions.

::: check chk:fmm-limits
1. What is the mean number of Hamiltonian paths in a random tournament on 4 players?
2. A count $X$ has $\mathbb{E} X = 100$. Can $P(X = 0)$ be $0.99$? Give an example.
3. Why does every copy of $H$ above contain a copy of $K_4$, and why does that give $P(X > 0) \le P(Y > 0)$?
:::
