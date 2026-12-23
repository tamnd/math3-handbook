---
title: Regular pairs
---

## The density of a pair

::: definition def:szrl-density (Edge density)
Let $A$ and $B$ be nonempty sets of vertices of a graph $G$. We write $e(A, B)$ for the number of pairs $(a, b)$ with $a \in A$, $b \in B$ such that $ab$ is an edge. The **edge density** of the pair $(A, B)$ is
$$ d(A, B) = \frac{e(A, B)}{\lvert A \rvert \, \lvert B \rvert} . $$
:::

For disjoint sets $e(A, B)$ is the number of edges between $A$ and $B$. The definition also allows sets that overlap, and it then counts an edge with both ends in $A \cap B$ twice, once for each order. In particular $e(V, V) = 2m$ for a graph with $m$ edges, by @thm:handshake. In terms of the matrix, $e(A, B)$ is the number of black cells in the block with the rows of $A$ and the columns of $B$. So $0 \le d(A, B) \le 1$ and $d(A, B) = d(B, A)$.

We use one simple fact again and again. If $A$ is split into parts $A_1, \dots, A_r$ and $B$ into parts $B_1, \dots, B_s$, then $e(A, B) = \sum_{i, j} e(A_i, B_j)$, and so
$$ d(A, B) = \sum_{i=1}^r \sum_{j=1}^s \frac{\lvert A_i \rvert \, \lvert B_j \rvert}{\lvert A \rvert \, \lvert B \rvert} \, d(A_i, B_j) . $$ {#eq:szrl-density-mean}
The density of a block is a weighted mean of the densities of its parts.

## Even gray

::: definition def:szrl-regular-pair (Regular pair)
Let $\varepsilon > 0$, and let $A$ and $B$ be nonempty sets of vertices of a graph $G$. The pair $(A, B)$ is an **ε-regular pair** if
$$ \lvert d(X, Y) - d(A, B) \rvert \le \varepsilon $$
for all sets $X \subseteq A$ and $Y \subseteq B$ with $\lvert X \rvert \ge \varepsilon \lvert A \rvert$ and $\lvert Y \rvert \ge \varepsilon \lvert B \rvert$. If the pair is not $\varepsilon$-regular, then sets $X$ and $Y$ of these sizes with $\lvert d(X, Y) - d(A, B) \rvert > \varepsilon$ are called a *witness*.
:::

::: lean def:szrl-regular-pair
:::

The number $\varepsilon$ has two tasks: it is the allowed error, and it says which sets are large enough to count. If a pair is $\varepsilon$-regular and $\varepsilon' \ge \varepsilon$, then it is $\varepsilon'$-regular too, because fewer sets must be tested and a larger error is allowed. For $\varepsilon \ge 1$ every pair is $\varepsilon$-regular, since densities lie in $[0, 1]$. @fig:szrl-regular-pair compares two pairs with a density of about $\frac{1}{2}$.

::: figure fig:szrl-regular-pair {fig=d7-szrl-regular-pair width=0.95}
Two pairs $(A, B)$ with 32 and 32 vertices, as blocks of a matrix. The rows are $A$, the columns are $B$. (a) Each cell is black with probability $\frac{1}{2}$. Of the 1024 cells 499 are black, so the density is 0.487. The frame shows $X$ and $Y$ with 12 vertices each, with the density 0.458. (b) Two quarters are black, so the density is $\frac{1}{2}$. The frame shows $X$ and $Y$ with 12 vertices each, with the density 1.
:::

Here are some pairs that are regular for each $\varepsilon > 0$: pairs with no edge between them, pairs with all edges, and pairs of two single vertices. The second pair of the figure is not $\varepsilon$-regular for any $\varepsilon < \frac{1}{2}$, since the two sets of a black quarter are a witness. For a random pair the density is close to the same number on all large sets.

::: example ex:szrl-random (A random pair)
Let $A$ and $B$ have $k$ vertices each, and join each $a \in A$ to each $b \in B$ with probability $\frac{1}{2}$, all choices independent. For fixed $X$ and $Y$ with $\varepsilon k$ or more vertices the density $d(X, Y)$ is a mean of at least $\varepsilon^2 k^2$ independent choices. By @thm:hoeffding it differs from $\frac{1}{2}$ by more than $\frac{\varepsilon}{2}$ with a probability of at most $2 e^{-\varepsilon^4 k^2/2}$. There are at most $4^k$ pairs $(X, Y)$, and $4^k$ grows much more slowly than $e^{\varepsilon^4 k^2/2}$. So for fixed $\varepsilon$ and large $k$ the pair is $\varepsilon$-regular with a probability close to 1. @exr:szrl-random-pair asks for the details and for a number $k$ that is large enough.
:::

## Large parts of a regular pair

The definition compares $d(X, Y)$ with $d(A, B)$ only for large sets. So a large part of a regular pair is again regular, with a parameter that is a little worse. This is called slicing.

::: lemma lem:szrl-slicing (Slicing)
Let $0 < \varepsilon \le \alpha \le 1$, and let $(A, B)$ be an $\varepsilon$-regular pair. Let $A' \subseteq A$ and $B' \subseteq B$ with $\lvert A' \rvert \ge \alpha \lvert A \rvert$ and $\lvert B' \rvert \ge \alpha \lvert B \rvert$. Then
$$ \lvert d(A', B') - d(A, B) \rvert \le \varepsilon , $$
and the pair $(A', B')$ is $\varepsilon'$-regular for $\varepsilon' = \max \left( \frac{\varepsilon}{\alpha}, 2 \varepsilon \right)$.
:::

::: proof
The first claim is the definition, since $\alpha \ge \varepsilon$. For the second let $X \subseteq A'$ and $Y \subseteq B'$ with $\lvert X \rvert \ge \varepsilon' \lvert A' \rvert$ and $\lvert Y \rvert \ge \varepsilon' \lvert B' \rvert$. Then
$$ \lvert X \rvert \ge \frac{\varepsilon}{\alpha} \cdot \alpha \lvert A \rvert = \varepsilon \lvert A \rvert , $$
and in the same way $\lvert Y \rvert \ge \varepsilon \lvert B \rvert$. So $\lvert d(X, Y) - d(A, B) \rvert \le \varepsilon$. With the first claim the difference of $d(X, Y)$ and $d(A', B')$ is at most $2 \varepsilon \le \varepsilon'$.
:::

For example, let $(A, B)$ be 0.01-regular, and let $A'$ and $B'$ contain a tenth of the vertices of $A$ and $B$. Then $(A', B')$ is 0.1-regular, and its density differs from $d(A, B)$ by at most 0.01. For halves of $A$ and $B$ the pair is 0.02-regular. If the parts are smaller than $\varepsilon \lvert A \rvert$, we know nothing about them.

## Most degrees are typical

In a regular pair of density $d$ a vertex of $A$ has $d \lvert B \rvert$ neighbors in $B$ on average. The next lemma says that almost all vertices are close to this number. It holds even if we count neighbors in a large subset of $B$ only. For a vertex $v$ let $N(v)$ be the set of its neighbors.

::: lemma lem:szrl-degrees (Typical degrees)
Let $(A, B)$ be an $\varepsilon$-regular pair with the density $d$, and let $Y \subseteq B$ with $\lvert Y \rvert \ge \varepsilon \lvert B \rvert$. Then fewer than $\varepsilon \lvert A \rvert$ vertices $a \in A$ satisfy
$$ \lvert N(a) \cap Y \rvert < (d - \varepsilon) \lvert Y \rvert , $$
and fewer than $\varepsilon \lvert A \rvert$ vertices $a \in A$ satisfy $\lvert N(a) \cap Y \rvert > (d + \varepsilon) \lvert Y \rvert$.
:::

::: proof
Let $X$ be the set of the vertices with the first property. If $X$ is nonempty, then $e(X, Y) = \sum_{a \in X} \lvert N(a) \cap Y \rvert < (d - \varepsilon) \lvert X \rvert \, \lvert Y \rvert$, so $d(X, Y) < d - \varepsilon$. By the definition of a regular pair $\lvert X \rvert < \varepsilon \lvert A \rvert$. The second claim has the same proof.
:::

This lemma is the entrance to most applications. To find a small graph such as a triangle in regular pairs, we choose its vertices one after the other. Each time we choose a vertex with typical degrees into the sets where the next vertices must lie. These sets shrink by a factor of about $d$ in each step, and as long as they stay larger than an $\varepsilon$-part, the lemma applies again. Chapter 5 turns this into the counting lemma.

::: pitfall pit:szrl-small-sets (Single vertices can be bad)
A regular pair says nothing about small sets, and nothing about a single vertex. Take a complete pair with 100 and 100 vertices and delete all 100 edges at one vertex $a$. The new pair has the density 0.99. It is 0.1-regular, because a set $X$ with at least 10 vertices contains $a$ at most once, and so $d(X, Y) \ge 0.9$ for each $Y$. But the vertex $a$ has no neighbor at all. In an argument with regular pairs one must first remove the vertices with bad degrees.
:::

::: check chk:szrl-regular-pairs
1. Let $A$ and $B$ have 4 vertices each, and let the edges between them form a perfect matching. Find $d(A, B)$, and find a witness that the pair is not $\frac{1}{4}$-regular.
2. Prove @eq:szrl-density-mean from the definition of the density.
3. The pair $(A, B)$ is 0.05-regular with the density 0.6 and $\lvert A \rvert = \lvert B \rvert = 1000$. Let $Y \subseteq B$ have 200 vertices. What can you say about the number of vertices in $A$ with fewer than 110 neighbors in $Y$? What if $Y$ has 40 vertices?
:::
