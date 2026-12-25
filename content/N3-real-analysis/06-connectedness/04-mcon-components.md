---
title: Components
---

A space with a separation falls into pieces. This section finds the largest connected pieces, and then a coarser form of them that a program can compute.

## Components and their properties

::: definition def:mcon-component (Component)
Let $X$ be a metric space and let $x \in X$. The **component** of $x$ is the union $C(x)$ of all connected subsets of $X$ that contain $x$.
:::

::: lean def:mcon-component
:::

::: theorem thm:mcon-components (Components)
Let $X$ be a metric space.

1. Each component $C(x)$ is connected, and each connected set that contains $x$ lies in $C(x)$.
2. Two components are equal or disjoint, so the components form a partition of $X$.
3. Each connected subset of $X$ lies in one component.
4. Each component is closed. If there are finitely many components, each of them is also open.
:::

::: proof
*Part 1.* The set $\{ x \}$ is connected, so $C(x)$ is a union of connected sets with the common point $x$. It is connected by @prop:mcon-unions. The second claim is the definition.

*Part 2.* Suppose that $z \in C(x) \cap C(y)$. By @prop:mcon-unions the set $C(x) \cup C(y)$ is connected. It contains $x$, so it lies in $C(x)$ by part 1, and $C(y) \subseteq C(x)$. In the same way $C(x) \subseteq C(y)$. Each point $x$ lies in its own component, so the components cover $X$.

*Part 3.* A connected set $A$ that contains a point $x$ lies in $C(x)$ by part 1.

*Part 4.* The closure of $C(x)$ is connected by @prop:mcon-closure, and it contains $x$. So it lies in $C(x)$, and $C(x)$ is closed. If there are finitely many components, the complement of one of them is the union of the others. It is a finite union of closed sets, and so it is closed. So the component is open.
:::

::: lean thm:mcon-components
:::

@fig:mcon-components shows a set with three components.

::: figure fig:mcon-components {fig=n3-mcon-components width=0.75}
A set with three components: a region $C_1$, a circle $C_2$ and a segment $C_3$. Each is a connected set, and no connected subset of the set meets two of them.
:::

A space is connected exactly when it has at most one component. The components are the classes of the relation "some connected set contains both $x$ and $y$". By parts 1 and 2, this relation is an equivalence relation.

::: example ex:mcon-open-line (The open sets of the line)
Let $U \subseteq \mathbb{R}$ be open. The component $C(x)$ of a point $x \in U$ is connected, so it is an interval by @thm:mcon-intervals. It is open: for $y \in C(x)$ there is an $r > 0$ with $(y - r, y + r) \subseteq U$, and this interval meets $C(x)$, so it lies in $C(x)$ by @prop:mcon-unions and part 1. So $U$ is a disjoint union of open intervals. Each of them contains a rational number, and different intervals contain different rationals. So there are countably many of them.
:::

The last part of @thm:mcon-components needs finitely many components. In the next example each component is a point, and no point is an open set.

## Totally disconnected spaces

::: definition def:mcon-totally-disconnected (Totally disconnected space)
A metric space is **totally disconnected** when each of its components is a single point.
:::

::: lean def:mcon-totally-disconnected
:::

Equivalently, no connected subset has two or more points. A connected subset $A$ of a subspace $Y \subseteq X$ is connected as a subset of $X$, since it has the same metric. We use this in the examples.

::: example ex:mcon-totally-disconnected (Totally disconnected spaces)
1. The space $\mathbb{Q}$ is totally disconnected. A connected set $A \subseteq \mathbb{Q}$ is a connected subset of $\mathbb{R}$, so it is an interval. If it had two points $x < y$, it would contain the irrational numbers between them.
2. The Cantor set $C$ is totally disconnected. A connected subset of $C$ is an interval, and $C$ contains no interval of positive length by @thm:cpt-cantor-set.
3. A space with an ultrametric, such as $\mathbb{Q}_p$ of @def:cmpl-p-adic-numbers, is totally disconnected. Let $A$ contain two points $x \ne y$, and let $r = d(x, y)$. By @thm:ms-ultrametric-balls each point of the open ball $B = B(x, r)$ is a centre of it. So two such balls are equal or disjoint, and the complement of $B$ is a union of open balls of radius $r$. So $B$ is open and closed, and it contains $x$ but not $y$. So $(A \cap B, A \setminus B)$ is a separation of $A$.
4. A space with the discrete metric is totally disconnected, by @ex:mcon-not-connected.
:::

In $\mathbb{Q}$ and in the Cantor set the components are not open. So a totally disconnected space can have points that are not isolated. The Cantor set is compact, it has no isolated points, and it is totally disconnected. A theorem of Brouwer says that each nonempty compact metric space with these three properties is homeomorphic to the Cantor set. This book does not prove it.

## Chains of small steps

A second way to split a space looks at how far apart its pieces are.

::: definition def:mcon-epsilon-chain (ε-chain)
Let $\varepsilon > 0$. An **ε-chain** from $x$ to $y$ in a metric space $X$ is a finite list of points $x = x_0, x_1, \dots, x_m = y$ of $X$ with $d(x_{k-1}, x_k) < \varepsilon$ for $k = 1, \dots, m$.
:::

Write $x \sim_\varepsilon y$ when an ε-chain joins $x$ to $y$. This is an equivalence relation: we can reverse a chain, and we can put two chains one after the other. Its classes are the [ε-components]{.idx} of $X$.

::: proposition prop:mcon-epsilon-chain (Chains in a connected space)
Let $\varepsilon > 0$. Each ε-component of a metric space $X$ is open and closed. If $X$ is connected, then an ε-chain joins any two of its points.
:::

::: proof
Let $E$ be the ε-component of $x$. If $y \in E$ and $d(y, z) < \varepsilon$, then a chain from $x$ to $y$ followed by $z$ is a chain from $x$ to $z$. So $B(y, \varepsilon) \subseteq E$, and $E$ is open. The complement of $E$ is the union of the other ε-components, so it is open, and $E$ is closed. If $X$ is connected, then $E = X$ by @prop:mcon-two-values.
:::

Each component is connected by part 1 of @thm:mcon-components, so by the proposition it lies in one ε-component. The converse of the proposition fails. Any two points of $\mathbb{Q}$ are joined by an ε-chain for each $\varepsilon$, with steps of rational length less than $\varepsilon$, but $\mathbb{Q}$ is not connected. For compact spaces the converse holds (@exr:mcon-epsilon-chains).

A program can compute the ε-components of a finite set of points. The set is a graph in which two points are neighbours when their distance is less than $\varepsilon$, and the ε-components are the connected parts of this graph. A union-find forest keeps the classes found so far. Each class is a tree, and its root names it.

::: algorithm alg:mcon-epsilon-chains (The ε-components of a finite set)
1. given points $p_1, \dots, p_n$ of a metric space and $\varepsilon > 0$
2. make $n$ classes $\{ p_1 \}, \dots, \{ p_n \}$, and set $c = n$
3. for each pair $i < j$
4. | if $d(p_i, p_j) < \varepsilon$ and $p_i$, $p_j$ are in different classes
5. | | join the two classes, and decrease $c$ by $1$
6. return the classes and their number $c$
:::

After all pairs, two points share a class exactly when a chain of neighbours joins them, so the classes are the ε-components. The Go program follows the pairs as below. The call `f.union(i, j)` joins the classes of $i$ and $j$, and it reports whether they were different.

```go file=examples/N3/components/components.go region=chains
for j := i + 1; j < len(pts); j++ {
    if Dist(pts[i], pts[j]) < eps && f.union(i, j) {
        count-- // two ε-components merge into one
    }
}
```

The program checks all pairs, so its work grows with $n^2$. For points of the line in increasing order it is enough to compare neighbours, and the tests check that both methods agree on $300$ random points.

The tests also run the program on the $2^{11}$ ends of the intervals of step $10$ of the Cantor construction of @sec:cpt-cantor-set. Two intervals of step $j$ are at least $3^{-j}$ apart. So for $3^{-(j+1)} < \varepsilon \le 3^{-j}$ with $j < 10$, the gaps of length $3^{-j}$ or more stay open, the smaller gaps close, and there are $2^j$ ε-components. As $\varepsilon \to 0$ the count grows without bound, and this fits the fact that the Cantor set is totally disconnected. @exr:mcon-epsilon-components-compute applies the program to samples of other sets.

::: check chk:mcon-components
1. Find the components of $\{ x \in \mathbb{R} : \sin x \ne 0 \}$.
2. What are the components of $\mathbb{Z}$? Of $\mathbb{R} \setminus \mathbb{Z}$?
3. Find the ε-components of $\{ 0, 1, 3, 7 \} \subseteq \mathbb{R}$ for $\varepsilon = 1.5$, $2.5$ and $5$.
:::
