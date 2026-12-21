---
title: Connected spaces
---

N3 defines a separation of a metric space by open sets (@def:mcon-separation). The definition uses no distance, so it works in each topological space.

::: definition def:tcon-connected (Connected space)
Let $X$ be a topological space. A separation of $X$ is a pair $(U, V)$ of disjoint nonempty open sets with $U \cup V = X$. The space $X$ is **connected** when it has no separation. A subset of $X$ is connected when it is connected as a subspace.
:::

::: lean def:tcon-connected
:::

For a metric space this is @def:mcon-connected, since the two definitions use the same open sets. By @def:spq-subspace, a subset $A$ of $X$ is not connected exactly when there are open sets $U$ and $V$ of $X$ that both meet $A$, with $A \subseteq U \cup V$ and $A \cap U \cap V = \varnothing$. @fig:tcon-separation shows such a pair. The sets $U$ and $V$ can meet outside $A$.

::: figure fig:tcon-separation {fig=g1-tcon-separation width=0.8}
A subset $A$ of the plane in two pieces, with open sets $U$ and $V$ that separate it. The sets $U$ and $V$ meet, but not in $A$.
:::

::: proposition prop:tcon-clopen (Connectedness by clopen sets and by maps)
For a topological space $X$, the following are equivalent.

1. The space $X$ is connected.
2. The only subsets of $X$ that are both open and closed are $\varnothing$ and $X$.
3. Each continuous map from $X$ to the discrete space $\{ 0, 1 \}$ is constant.
:::

::: proof
If $(U, V)$ is a separation, then $U$ is open, and closed as the complement of $V$. Conversely, if $U$ is open and closed with $U \ne \varnothing, X$, then $(U, X \setminus U)$ is a separation. So 1 and 2 are equivalent. A continuous map $g \colon X \to \{ 0, 1 \}$ gives the open and closed set $g^{-1}(0)$, and an open and closed set $U$ gives the continuous map that is $0$ on $U$ and $1$ off $U$. So 2 and 3 are equivalent.
:::

::: lean prop:tcon-clopen
:::

We call a set that is both open and closed a clopen set. Some examples:

- An indiscrete space is connected, since its only open sets are $\varnothing$ and $X$. So is the Sierpiński space $\{ 0, 1 \}$ with the open sets $\varnothing$, $\{ 1 \}$ and $\{ 0, 1 \}$, since $\{ 1 \}$ is not closed.
- A discrete space with two points or more is not connected, since each point is clopen.
- The Sorgenfrey line is not connected: the set $[0, \infty)$ is a union of basic sets $[a, b)$, and its complement $(-\infty, 0)$ is too.
- A subset of $\mathbb{R}$ with its usual topology is connected exactly when it is an interval (@thm:mcon-intervals).

The proofs of N3 for images, unions and closures use maps to $\{ 0, 1 \}$ and the closure, so they carry over. Here is the form we use.

::: theorem thm:tcon-image (Continuous images)
Let $f \colon X \to Y$ be continuous and let $A \subseteq X$ be connected. Then $f(A)$ is connected.
:::

::: proof
Let $g \colon f(A) \to \{ 0, 1 \}$ be continuous. Then $g \circ f$ is continuous on $A$, so it is constant, and $g$ is constant since each point of $f(A)$ has the form $f(a)$.
:::

::: lean thm:tcon-image
:::

So connectedness is a topological property: a space homeomorphic to a connected space is connected. A quotient of a connected space is connected, as the image of the quotient map. The circle, the torus and the projective plane of Chapter 3 are connected for this reason.

::: theorem thm:tcon-union (Unions of connected sets)
1. Let $(A_i)_{i \in I}$ be connected subsets of $X$ with a common point $p$. Then $\bigcup_i A_i$ is connected.
2. Let $A_1, A_2, \dots$ be connected subsets of $X$ with $A_n \cap A_{n+1} \ne \varnothing$ for each $n$. Then $\bigcup_n A_n$ is connected.
:::

::: proof
For part 1, let $g$ be a continuous map from $B = \bigcup_i A_i$ to $\{ 0, 1 \}$. On each $A_i$ it is constant with the value $g(p)$, so it is constant on $B$. Part 2 is @exr:tcon-union-proof.
:::

::: lean thm:tcon-union
:::

@fig:tcon-chain shows the two parts. In part 2 the sets need not have a common point.

::: figure fig:tcon-chain {fig=g1-tcon-chain width=0.95}
(a) Connected sets with a common point $p$. (b) A chain of connected sets in which each set meets the next. In both cases the union is connected.
:::

::: theorem thm:tcon-closure (Closures)
Let $A$ be a connected subset of $X$ and let $A \subseteq B \subseteq \overline{A}$. Then $B$ is connected.
:::

::: proof
Let $g \colon B \to \{ 0, 1 \}$ be continuous, and suppose that $g$ takes the value $0$ on $A$ and is not constant on $B$. The set $W = g^{-1}(1)$ is open in $B$, so $W = B \cap U$ for an open set $U$ of $X$. A point $b \in W$ lies in $\overline{A}$, so the open set $U$ about $b$ meets $A$. At a point of $A \cap U$ the value of $g$ is $1$, which is false. So $g$ is constant on $B$.
:::

::: lean thm:tcon-closure
:::

The proof in N3 used sequences. Here we used open sets, since in a topological space sequences need not find the closure.

::: check chk:tcon-connected
1. Is the set $\{ 0, 1 \}$ with the open sets $\varnothing$, $\{ 0 \}$, $\{ 1 \}$, $\{ 0, 1 \}$ connected? And with the open sets $\varnothing$, $\{ 0 \}$, $\{ 0, 1 \}$?
2. Let $X$ be connected and let $f \colon X \to \mathbb{R}$ be continuous. Show that $f(X)$ is an interval.
3. Show that the union of the two circles of the figure eight is connected.
:::
