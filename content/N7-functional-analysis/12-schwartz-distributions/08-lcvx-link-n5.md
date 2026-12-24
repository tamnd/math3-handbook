---
title: "Link: holomorphic functions as a Fréchet space"
---

This section uses N5. N5 Chapter 10 gave the holomorphic functions on an open set a metric and proved Montel's theorem. Here that space becomes a Fréchet space with no norm. Nothing else in this book depends on this section.

## The seminorms of compact convergence {#sec:lcvx-holomorphic link=N5}

Let $U \subseteq \mathbb{C}$ be a nonempty open set, and let $H(U)$ be the space of the holomorphic functions on $U$, as in N5. Let $(K_n)$ be an exhaustion of $U$ (@def:rmt-exhaustion): each $K_n$ is compact and lies in the interior of $K_{n+1}$, and the union is $U$. Then each compact subset of $U$ lies in some $K_n$. Let
$$ p_n(f) = \sup_{z \in K_n} |f(z)| \qquad (f \in H(U)) . $$
Each $p_n$ is a seminorm, and the family is separating. By @def:cif-locally-uniform, $p_n(f_k - f) \to 0$ for each $n$ exactly when $f_k \to f$ locally uniformly on $U$.

::: proposition prop:lcvx-holomorphic-frechet (The holomorphic functions form a Fréchet space) {lean="none: Mathlib has no theorem of Montel for holomorphic functions and no metric on their space"}
Let $U \subseteq \mathbb{C}$ be a nonempty open set, with $H(U)$ and $p_n$ as above.

1. $H(U)$ with the seminorms $p_n$ is a Fréchet space. Its metric @eq:lcvx-metric is the metric @eq:rmt-metric of N5.
2. Let $B \subseteq H(U)$ be closed, and bounded in the sense that each $p_n$ is bounded on $B$. Then $B$ is compact.
3. No norm on $H(U)$ gives its topology.
:::

::: proof
Part 1. The two metrics have the same formula. Let $p_n(f_k - f_j) \to 0$ for each $n$. Then $(f_k)$ converges uniformly on each $K_n$ to a function $f$, so locally uniformly on $U$. By Weierstrass's theorem (@thm:cif-weierstrass), $f$ is holomorphic, so $f \in H(U)$, and $f_k \to f$ in $H(U)$.

Part 2. The set $B$ is locally bounded. By Montel's theorem (@thm:rmt-montel), each sequence in $B$ has a subsequence that converges locally uniformly, and its limit lies in $B$ since $B$ is closed. In the metric space $H(U)$ this means that $B$ is compact.

Part 3. Suppose that a norm $\lVert \cdot \rVert$ gives the topology. Each $p_n$ is continuous for it, so $p_n \le C_n \lVert \cdot \rVert$ by @prop:lcvx-continuity. So the closed unit ball of the norm is bounded and closed, and it is compact by part 2. By @cor:nsp-compact-ball, $H(U)$ is then finite-dimensional. But the functions $1, z, z^2, \ldots$ are linearly independent in $H(U)$.
:::

So $H(U)$ is a Fréchet space with the metric @eq:rmt-metric, as N5 Chapter 10 announced.

## Montel spaces {#sec:lcvx-montel link=N5}

A Fréchet space in which each closed bounded set is compact is called a Montel space. Part 2 says that $H(U)$ is one. By @cor:nsp-compact-ball, an infinite-dimensional normed space is never one, and this is the reason for part 3.

::: check chk:lcvx-link-n5
1. For $U = \mathbb{C}$ and $K_n = \{ |z| \le n \}$, find $p_n(e^z)$ and $p_n(z^k)$.
2. Is the set $\{ z^k : k \ge 1 \}$ bounded in $H(\mathbb{C})$? Is it bounded in $H(D)$ for the unit disc $D$?
3. Does $f_k(z) = z^k$ converge in $H(D)$? Find the limit.
:::
