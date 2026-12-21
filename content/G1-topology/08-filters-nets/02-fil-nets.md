---
title: Nets
---

A sequence is a function on $\mathbb{N}$, and its limit depends only on the order of $\mathbb{N}$: the terms with a large index must lie near the limit. A net keeps this idea and allows any index set in which two indices always have a common later index.

::: definition def:fil-directed-set (Directed set)
A **directed set** is a nonempty set $D$ with a relation $\le$ that is reflexive and transitive, such that any two $d, e \in D$ have an upper bound: some $f \in D$ with $d \le f$ and $e \le f$.
:::

::: lean def:fil-directed-set
:::

The relation need not be antisymmetric, and two indices need not be comparable. These are directed sets.

- $\mathbb{N}$ with its order, and each totally ordered set, as $[0, \omega_1)$.
- The family $\mathcal{N}(x)$ of the neighbourhoods of a point $x$, with $N \le M$ when $M \subseteq N$. The set $N \cap M$ is an upper bound of $N$ and $M$. This is the order of @fig:fil-opening.
- The finite subsets of a set $I$, ordered by inclusion. The union is an upper bound.
- The tagged partitions of $[a, b]$: points $a = t_0 < t_1 < \dots < t_k = b$ with a tag $s_i \in [t_{i-1}, t_i]$ in each interval. A partition $Q$ comes after $P$ when each point of $P$ is a point of $Q$. Two partitions have the union of their points as an upper bound, with any tags. Two partitions with the same points and other tags each come after the other, so the order is not antisymmetric.
- The product $D \times E$ of two directed sets, with $(d, e) \le (d', e')$ when $d \le d'$ and $e \le e'$.

@fig:fil-directed draws three of them.

::: figure fig:fil-directed {fig=g1-fil-directed width=1.0}
Three directed sets. (a) The natural numbers, a chain. (b) The subsets of $\{ 1, 2, 3 \}$ ordered by inclusion; the sets $\{ 1 \}$ and $\{ 2 \}$ are not comparable, and $\{ 1, 2 \}$ is an upper bound of both. (c) Three partitions of $[0, 1]$; the two upper ones are not comparable, and the lowest one, with the points of both, comes after each of them.
:::

::: definition def:fil-net (Net)
A **net** in a space $X$ is a function $x \colon D \to X$ from a directed set $D$. We write $x_d$ for $x(d)$ and $(x_d)_{d \in D}$ for the net. The net is *eventually* in a set $A$ when some $d_0 \in D$ has $x_d \in A$ for all $d \ge d_0$. It is *frequently* in $A$ when for each $d_0$ some $d \ge d_0$ has $x_d \in A$.
:::

::: lean def:fil-net
:::

A net that is eventually in $A$ and eventually in $B$ is eventually in $A \cap B$: if $d_1$ works for $A$ and $d_2$ for $B$, an upper bound of $d_1$ and $d_2$ works for both. This step uses the upper bounds of a directed set, and the proofs below use it again and again.

::: definition def:fil-net-limit (Limit of a net)
A net $(x_d)_{d \in D}$ in $X$ *converges* to $x \in X$, written $x_d \to x$, when it is eventually in each neighbourhood of $x$. Then $x$ is a *limit* of the net.
:::

::: lean def:fil-net-limit
:::

For $D = \mathbb{N}$ this is the convergence of sequences (@def:tsp-convergence). The family $(\alpha)_{\alpha < \omega_1}$, with $x_\alpha = \alpha$, is a net in $[0, \omega_1]$ indexed by $[0, \omega_1)$. It converges to $\omega_1$: a neighbourhood of $\omega_1$ contains an interval $(\gamma, \omega_1]$, and $x_\alpha$ lies in it for each $\alpha \ge \gamma + 1$.

Two nets come from analysis. Let $f \colon [a, b] \to \mathbb{R}$ be continuous. The Riemann sum $\sum_i f(s_i)(t_i - t_{i-1})$ of a tagged partition is a net indexed by the tagged partitions, and it converges to $\int_a^b f$ (@exr:fil-riemann). Let $(a_i)_{i \in I}$ be real numbers. The partial sum $\sum_{i \in K} a_i$ is a net indexed by the finite sets $K \subseteq I$. For $I = \mathbb{N}$ this net converges exactly when the series $\sum a_n$ converges absolutely. These limits led E. H. Moore and H. L. Smith to nets in 1922 [@moore1922].

## Closure, continuity and limits

The first theorem repairs @thm:sax-sequence-lemma for each space.

::: theorem thm:fil-closure-nets (Closure by nets)
Let $A \subseteq X$. A point $x$ lies in $\overline{A}$ exactly when some net of points of $A$ converges to $x$.
:::

::: proof
Let $x \in \overline{A}$. Each $N \in \mathcal{N}(x)$ contains an open set about $x$, and this set meets $A$ by @prop:tsp-closure-limit-points. Choose a point $x_N \in N \cap A$ for each $N$. This gives a net indexed by $\mathcal{N}(x)$. If $N_0$ is a neighbourhood of $x$ and $N \ge N_0$, then $x_N \in N \subseteq N_0$. So $x_N \to x$.

Conversely, let $x_d \to x$ with each $x_d \in A$. Each open set about $x$ holds some $x_d$, so it meets $A$, and $x \in \overline{A}$.
:::

::: lean thm:fil-closure-nets
:::

The proof chooses a point in each neighbourhood, so it uses the axiom of choice. In $[0, \omega_1]$ the net $(\alpha)_{\alpha < \omega_1}$ above reaches $\omega_1$ with no choice, and in $\mathbb{R}_c$ @exr:fil-cocountable-net gives a net in $[0, 1]$ that converges to $2$.

::: theorem thm:fil-continuity-nets (Continuity by nets)
A map $f \colon X \to Y$ is continuous at $x$ exactly when $f(x_d) \to f(x)$ for each net $(x_d)$ with $x_d \to x$. So $f$ is continuous exactly when it keeps the limits of all nets.
:::

::: proof
Let $f$ be continuous at $x$, let $x_d \to x$, and let $V$ be a neighbourhood of $f(x)$. Some neighbourhood $U$ of $x$ has $f(U) \subseteq V$, the net is eventually in $U$, and so $f(x_d)$ is eventually in $V$.

Let $f$ not be continuous at $x$. Then some neighbourhood $V$ of $f(x)$ has $f(N) \not\subseteq V$ for each $N \in \mathcal{N}(x)$. Choose $x_N \in N$ with $f(x_N) \notin V$. As in @thm:fil-closure-nets, $x_N \to x$, and $f(x_N)$ is never in $V$. The last claim follows by @thm:tmap-equivalent-forms, since $f$ is continuous when it is continuous at each point.
:::

::: lean thm:fil-continuity-nets
:::

::: theorem thm:fil-hausdorff-nets (The Hausdorff property by nets)
A space $X$ is a Hausdorff space exactly when each net in $X$ has at most one limit.
:::

::: proof
@exr:fil-unique-limit proves that in a Hausdorff space a net has at most one limit. Conversely, let $x \ne y$ be points that no two disjoint open sets separate. Then $N \cap M$ is not empty for $N \in \mathcal{N}(x)$ and $M \in \mathcal{N}(y)$, since $N$ and $M$ contain open sets about $x$ and $y$. Index a net by the directed set $\mathcal{N}(x) \times \mathcal{N}(y)$, and choose $z_{(N, M)} \in N \cap M$. For a neighbourhood $N_0$ of $x$, each index $(N, M) \ge (N_0, X)$ has $z_{(N, M)} \in N \subseteq N_0$. So $z \to x$, in the same way $z \to y$, and the net has two limits.
:::

::: lean thm:fil-hausdorff-nets
:::

Sequences do not test the Hausdorff property. In $\mathbb{R}_c$ a sequence has at most one limit, since it is constant from some point on. But two nonempty open sets of $\mathbb{R}_c$ have countable complements, so they meet, and $\mathbb{R}_c$ is not a Hausdorff space.

## Subnets and cluster points

A sequence has subsequences. A net has subnets, and their indices can come from a new directed set.

::: definition def:fil-subnet (Subnet)
Let $(x_d)_{d \in D}$ be a net. A net $(y_e)_{e \in E}$ is a **subnet** of it when $y_e = x_{\varphi(e)}$ for a map $\varphi \colon E \to D$ with this property: for each $d_0 \in D$ there is an $e_0 \in E$ with $\varphi(e) \ge d_0$ for all $e \ge e_0$.
:::

::: lean def:fil-subnet
:::

The map $\varphi$ need not be injective or increasing. It must only move the indices of $E$ far out in $D$. A subsequence is a subnet, with $E = \mathbb{N}$ and $\varphi(k) = n_k$. A subnet of a sequence need not be a subsequence, as @fig:fil-subnet shows. A subnet of a net that converges to $x$ converges to $x$. If the net is in $N$ for $d \ge d_0$, then the subnet is in $N$ for $e \ge e_0$.

::: figure fig:fil-subnet {fig=g1-fil-subnet width=1.0}
(a) The sequence $x_n = (-1)^n (1 + 1/n)$, which has no limit. (b) The subnet $y_t = x_{2 \lfloor t \rfloor}$, indexed by the real numbers $t \ge 1$ with their order. The map $\varphi(t) = 2 \lfloor t \rfloor$ has $\varphi(t) \ge n$ for $t \ge n$. The subnet converges to $1$, the dashed line, and it is not a subsequence, since its index set is not $\mathbb{N}$.
:::

::: definition def:fil-cluster-point (Cluster point of a net)
A point $x$ is a **cluster point** of a net when the net is frequently in each neighbourhood of $x$.
:::

::: lean def:fil-cluster-point
:::

A limit is a cluster point. The sequence of @fig:fil-subnet has the two cluster points $1$ and $-1$, and no limit.

::: theorem thm:fil-cluster-subnet (Cluster points and subnets)
A point $x$ is a cluster point of a net $(x_d)_{d \in D}$ exactly when some subnet of the net converges to $x$.
:::

::: proof
Let $x$ be a cluster point. Let $E$ be the set of the pairs $(d, N)$ with $d \in D$, $N \in \mathcal{N}(x)$ and $x_d \in N$. Put $(d, N) \le (d', N')$ when $d \le d'$ and $N' \subseteq N$. The set $E$ is directed. Let $(d_1, N_1)$ and $(d_2, N_2)$ be in $E$, let $d_3$ be an upper bound of $d_1$ and $d_2$, and let $N = N_1 \cap N_2$. The net is frequently in $N$, so some $d \ge d_3$ has $x_d \in N$, and $(d, N)$ is an upper bound in $E$.

Let $\varphi(d, N) = d$. For $d_0 \in D$ the pair $(d_0, X)$ is in $E$, and each $(d, N) \ge (d_0, X)$ has $\varphi(d, N) \ge d_0$. So $y_{(d, N)} = x_d$ is a subnet. Let $N_0 \in \mathcal{N}(x)$. Some $d$ has $x_d \in N_0$, and each $(d', N') \ge (d, N_0)$ has $x_{d'} \in N' \subseteq N_0$. So the subnet converges to $x$.

Conversely, let a subnet $(x_{\varphi(e)})_{e \in E}$ converge to $x$. Let $N \in \mathcal{N}(x)$ and $d_0 \in D$. Some $e_1$ has $\varphi(e) \ge d_0$ for $e \ge e_1$, and some $e_2$ has $x_{\varphi(e)} \in N$ for $e \ge e_2$. An upper bound $e$ of $e_1$ and $e_2$ gives the index $d = \varphi(e) \ge d_0$ with $x_d \in N$.
:::

::: lean thm:fil-cluster-subnet
:::

For sequences the theorem fails. The sequence of @exr:tcpt-not-sequential has a cluster point, since it lies in a compact space (@thm:fil-compact-nets), and it has no convergent subsequence. The subnet that the proof builds has the index set $E$, which can be much larger than $\mathbb{N}$.

::: check chk:fil-nets
1. Is the set of the open intervals that contain $0$, ordered by reverse inclusion, a directed set? Is it totally ordered?
2. Let $x_n = n$ in $\mathbb{R}$ for $n \ge 1$. Is $y_t = x_{\lfloor t \rfloor}$, for real $t \ge 1$, a subnet? Does it converge?
3. In the proof of @thm:fil-cluster-subnet, why is $(d_0, X)$ in $E$ for each $d_0$?
:::
