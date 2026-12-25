---
title: The involution principle
---

Suppose that two signed sets $A$ and $B$ have the same signed sum, and that each has a sign-reversing involution with only positive fixed points. Then the two sets of fixed points have the same size, by @thm:invol-signed-sum. But the proof gives no map between them. Garsia and Milne found a way to build one [@garsiamilne1981a]. Their method takes the two involutions and a bijection between the whole sets, and returns a bijection between the fixed points.

## The principle

::: theorem thm:invol-garsia-milne (The involution principle) {lean="none: the iteration of four maps and its termination is a long proof"}
Let $A$ and $B$ be finite signed sets, and let $f: A \to B$ be a bijection with $\operatorname{sgn} f(a) = \operatorname{sgn} a$ for all $a$. Let $\alpha$ and $\beta$ be sign-reversing involutions of $A$ and of $B$ whose fixed points are all positive. For $a \in \operatorname{Fix} \alpha$, apply $f$, and then the maps $\beta$, $f^{-1}$, $\alpha$, $f$ in turn, until the first time that an element of $\operatorname{Fix} \beta$ appears after a step $f$. This process stops, and the map $\Phi$ that sends $a$ to that element is a bijection $\operatorname{Fix} \alpha \to \operatorname{Fix} \beta$.
:::

The construction is the **involution principle**. In symbols, the process computes $b_1 = f(a)$ and then $b_{t+1} = f(\alpha(f^{-1}(\beta(b_t))))$ while $b_t \notin \operatorname{Fix} \beta$.

::: proof
Make a graph $G$ whose vertices are the elements of $A$ and of $B$, taken as disjoint sets. Join $a$ to $f(a)$ for each $a \in A$, by an $f$-edge. Join $a$ to $\alpha(a)$ when $a \neq \alpha(a)$, and $b$ to $\beta(b)$ when $b \neq \beta(b)$. Every vertex lies on exactly one $f$-edge, since $f$ is a bijection. It lies on one more edge, unless it is a fixed point of $\alpha$ or of $\beta$. So the fixed points have degree 1 and all other vertices have degree 2. A finite graph with these degrees is a disjoint union of cycles and paths, and the ends of the paths are exactly the fixed points.

Start at $a \in \operatorname{Fix} \alpha$. Its only edge is the $f$-edge, so the walk along its path is forced: it uses the edges $f$, $\beta$, $f^{-1}$, $\alpha$, $f$, and so on, as in the statement. The graph is finite, so the walk reaches the other end of the path, a fixed point. We show that this end lies in $B$.

The $f$-edges keep the sign, and the other edges reverse it. The walk starts at a positive element of $A$. After the steps $f$ and $\beta$ it is at a negative element of $B$, then at a negative element of $A$ after $f^{-1}$, and at a positive element of $A$ after $\alpha$. So it arrives in $A$ only at negative elements, by a step $f^{-1}$. A fixed point of $\alpha$ is positive, so the walk never ends in $A$. It ends at a fixed point of $\beta$, reached by a step $f$, and this is $\Phi(a)$.

Each path has two ends, so the paths that start in $\operatorname{Fix} \alpha$ end in $\operatorname{Fix} \beta$, and the same argument from the side of $B$ shows that each path that starts in $\operatorname{Fix} \beta$ ends in $\operatorname{Fix} \alpha$. So the paths match the two sets of fixed points, and $\Phi$ is a bijection. Its inverse walks the same path backward.
:::

The proof also shows that no step repeats: the walk follows a path, so it visits each element at most once. So the number of steps is at most $\lvert A \rvert$, but it can be large.

## An example

Here is a small case that you can follow by hand. Let $A$ and $B$ both be the set of the subsets of $[5]$ with at most two elements, with the sign $(-1)^{\lvert S \rvert}$. On $A$, let $\alpha$ toggle 5, as in @prop:invol-alternating-binomial. On $B$, let $\beta$ toggle 1 in the same way. The fixed points of $\alpha$ are the six 2-subsets of $\{1, 2, 3, 4\}$, and those of $\beta$ are the six 2-subsets of $\{2, 3, 4, 5\}$. Let $f$ add 2 to each element modulo 5, with the values $1, \dots, 5$. It keeps the size, so it keeps the sign.

Start with $\{3, 4\} \in \operatorname{Fix} \alpha$. Then $f$ gives $\{5, 1\}$, which contains 1, so it is not fixed by $\beta$. The process continues:
$$ \{3, 4\} \xrightarrow{\;f\;} \{1, 5\} \xrightarrow{\;\beta\;} \{5\} \xrightarrow{\;f^{-1}\;} \{3\} \xrightarrow{\;\alpha\;} \{3, 5\} \xrightarrow{\;f\;} \{2, 5\} . $$
The set $\{2, 5\}$ has two elements and does not contain 1, so it is fixed by $\beta$, and $\Phi(\{3, 4\}) = \{2, 5\}$. @fig:invol-garsia-milne draws the chain.

::: figure fig:invol-garsia-milne {fig=d2-invol-garsia-milne width=0.8}
The chain of the involution principle from $\{3, 4\}$, with the elements of $A$ in the top row and those of $B$ in the bottom row. The steps $f$ and $f^{-1}$ move between the rows, and the involutions move along them. The start and the end, circled, are fixed points of $\alpha$ and of $\beta$.
:::

For three of the six fixed points of $\alpha$ the image $f(a)$ is already fixed by $\beta$, and $\Phi(a) = f(a)$. For the other three the chain has one round more, as for $\{3, 4\}$. @exr:invol-gm-table asks for the whole table.

## Where the principle is used

The example is small enough that a direct bijection is easy to see. The principle matters when the two signed sums come from identities of generating functions, and the sets of fixed points are families of partitions with no visible map between them. Garsia and Milne built the principle to find the first bijective proof of the Rogers-Ramanujan identities [@garsiamilne1981], which Chapter 5 states. Their bijection is long, but every step is explicit, so a program can run it.

The principle shows that a proof by sign-reversing involutions always contains a bijection. If two sums of signs are equal because of bijections and involutions, then a bijection between the fixed points exists and can be computed. This is a strong reason to prefer involutions to algebra: the algebra proves an equality of numbers, while the involutions prove it with maps.

::: check chk:invol-garsia-milne
1. In the example, compute $\Phi(\{1, 2\})$ and $\Phi(\{2, 4\})$.
2. In the proof, why can the walk not end at a fixed point of $\alpha$ other than its start?
:::
