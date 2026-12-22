---
title: Many common neighbors
---

Let $G$ be a bipartite graph with parts $X$ and $Y$ of $n$ vertices each, and with $e$ edges. We look for a large set $U \subseteq X$ in which every $r$ vertices have at least $m$ common neighbors. Such a set holds copies of sparse bipartite graphs, as @sec:drch-embedding shows.

::: definition def:drch-common-neighborhood (Common neighborhood)
Let $G$ be a graph, and let $S$ be a set of vertices of $G$. The [common neighborhood]{.idx} of $S$ is
$$ N(S) = \{ v \in V(G) : v \text{ is adjacent to every vertex of } S \} . $$
For one vertex, $N(\{v\}) = N(v)$ is the [[neighbourhood|neighborhood]] of $v$. For the empty set, $N(\emptyset) = V(G)$, since each vertex is adjacent to every vertex of $\emptyset$. For a list $T$ of vertices, possibly with repeats, $N(T)$ is the common neighborhood of the set of its entries.
:::

::: lean def:drch-common-neighborhood
:::

A graph has no loops, so a vertex of $S$ is never in $N(S)$ when $S$ is not empty. In the bipartite graph $G$, the common neighborhood of a nonempty set in $Y$ lies in $X$.

## A random common neighborhood

Choose $t$ vertices $y_1, \dots, y_t$ of $Y$, each uniformly at random, independently, and with repetition allowed. Let $T$ be the list $(y_1, \dots, y_t)$, and let $A = N(T)$. A vertex $x \in X$ lies in $A$ exactly when each $y_i$ is a neighbor of $x$. Each $y_i$ is a neighbor with probability $d(x)/n$, where $d(x)$ is the [[vertex-degree|degree]] of $x$. So
$$ \mathbb{P}(x \in A) = \left( \frac{d(x)}{n} \right)^t , \qquad \mathbb{E} \lvert A \rvert = \sum_{x \in X} \left( \frac{d(x)}{n} \right)^t . $$ {#eq:drch-mean-a}
The second formula is linearity of expectation (@thm:linearity-expectation-finite). The mean degree of a vertex of $X$ is $e/n$. The function $z \mapsto \max(z, 0)^t$ is convex on $\mathbb{R}$, so Jensen's inequality (@thm:jensen) for a uniform random vertex of $X$ gives
$$ \mathbb{E} \lvert A \rvert \ge n \left( \frac{e}{n^2} \right)^t . $$ {#eq:drch-mean-bound}
In @fig:drch-opening, $n = 12$, $e = 74$ and $t = 2$. The sum @eq:drch-mean-a is $3.74$, and the bound @eq:drch-mean-bound is $12 \cdot (74/144)^2 = 3.17$.

Now let $S$ be a set of vertices of $X$. The set $S$ lies in $A$ exactly when each $y_i$ is adjacent to all of $S$, that is, when each $y_i$ lies in $N(S)$. So
$$ \mathbb{P}(S \subseteq A) = \left( \frac{\lvert N(S) \rvert}{n} \right)^t . $$ {#eq:drch-subset}
A set with few common neighbors rarely lies in $A$, and its chance falls fast as $t$ grows. This way of choosing a random set is **dependent random choice**. The events $x \in A$ are not independent: two vertices with many common neighbors tend to lie in $A$ together.

::: example ex:drch-two-blocks (Two blocks)
Let $n$ be even. Split $X$ into halves $X_1, X_2$ and $Y$ into halves $Y_1, Y_2$, and join each vertex of $X_i$ to each vertex of $Y_i$. Then $e = n^2/2$, and each vertex has degree $n/2$. A pair $x_1 \in X_1$, $x_2 \in X_2$ has no common neighbor. A random set of $a$ vertices of $X$ contains about $a^2/4$ such pairs.

Dependent random choice avoids them. If all of $T$ falls in $Y_1$, then $A = X_1$, and every nonempty set of vertices in $A$ has $n/2$ common neighbors. If all of $T$ falls in $Y_2$, then $A = X_2$. Otherwise $A$ is empty. So $\mathbb{P}(A \ne \emptyset) = 2 \cdot 2^{-t}$, and $\mathbb{E} \lvert A \rvert = 2^{1-t} \cdot n/2 = n \, 2^{-t}$, which is the value of @eq:drch-mean-a.
:::

The example shows the price of the method. The mean of $\lvert A \rvert$ falls like $(e/n^2)^t$, so $t$ must stay small. In the example the bad pairs never enter $A$, but in a general graph some bad sets do. @sec:drch-lemma counts them and removes one vertex from each, as the deletion method of Chapter 2 does.

::: check chk:drch-opening
1. Why does no vertex of $Y$ lie in $A$?
2. Let $t = 1$. What is $A$, and what is $\mathbb{E} \lvert A \rvert$? Is the bound @eq:drch-mean-bound sharp?
3. In @ex:drch-two-blocks with $n = 100$ and $t = 3$, find $\mathbb{P}(A \ne \emptyset)$ and $\mathbb{E} \lvert A \rvert$.
:::
