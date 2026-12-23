---
title: Exercises
---

::: exercise exr:match-find {level=1}
For each graph, find a maximum matching and a minimum vertex cover, and use them to give $\nu(G)$ and $\beta(G)$.

1. The bipartite graph with $X = \{a, b, c, d\}$, $Y = \{1, 2, 3, 4\}$ and $N(a) = \{1, 2\}$, $N(b) = \{1\}$, $N(c) = \{2, 3, 4\}$, $N(d) = \{2\}$.
2. The cube $Q_3$.
3. The cycle $C_7$.
:::

::: exercise exr:match-hall-check {level=1}
Decide whether the sets have distinct representatives. Give the representatives, or a group of sets that fails Hall's condition.

1. $A_1 = \{1, 2\}$, $A_2 = \{1, 2\}$, $A_3 = \{1, 2, 3, 4\}$, $A_4 = \{3\}$.
2. $A_1 = \{1, 2\}$, $A_2 = \{2, 3\}$, $A_3 = \{1, 3\}$, $A_4 = \{3, 4, 5\}$, $A_5 = \{1, 2, 3\}$.
:::

::: exercise exr:match-gs-run {level=1}
1. Run @alg:gale-shapley on the lists of @fig:stable-blocking with the receivers as proposers. Show that the result is the matching of @fig:gale-shapley-rounds.
2. Four proposers $a$, $b$, $c$, $d$ and four receivers $1$, $2$, $3$, $4$ have the lists
$$ \begin{gathered} a\colon 1, 2, 3, 4 \quad b\colon 1, 4, 3, 2 \quad c\colon 2, 1, 3, 4 \quad d\colon 4, 2, 3, 1 \\ 1\colon d, c, b, a \quad 2\colon a, c, d, b \quad 3\colon b, a, d, c \quad 4\colon c, b, a, d . \end{gathered} $$
Run the algorithm with $a$, $b$, $c$, $d$ as proposers, and count the proposals. Then run it with $1$, $2$, $3$, $4$ as proposers. Are the two results the same?
:::

::: exercise exr:match-tutte-small {level=1}
1. Let $G$ consist of three triangles and one more vertex $s$, with one edge from $s$ to each triangle. Show with @eq:match-tutte-condition that $G$ has no perfect matching.
2. Show that $K_{2,4}$ has no perfect matching, with a set $S$ of two vertices.
3. Find a set $S$ that shows that the tree with the edges $12$, $23$, $24$, $45$, $46$ has no perfect matching.
:::

::: exercise exr:match-regular {level=2}
1. Let $G$ be a bipartite graph with the sides $X$ and $Y$ and let $k \ge 1$. Each vertex of $X$ has degree at least $k$, and each vertex of $Y$ has degree at most $k$. Show that $G$ has a matching that covers $X$.
2. In a school each club has at least 3 members, and each student is in at most 3 clubs. Show that each club can choose one of its members as its president, with no student president of two clubs.
3. By @sec:hall-theorem, the edges of a $k$-regular bipartite graph split into $k$ perfect matchings. Show that this fails for graphs that are not bipartite: the Petersen graph has a perfect matching, but its edges do not split into three perfect matchings. (Hint: in such a split, two of the matchings form a union of cycles of even length through all ten vertices. The Petersen graph has no cycle of length less than 5, and no Hamiltonian cycle by @exr:conn-petersen-hamilton.)
:::

::: exercise exr:match-latin-square {level=2}
1. Show that each $r \times n$ Latin rectangle with $r < n$ can be extended to an $n \times n$ Latin square, one row at a time.
2. Extend the rectangle of @fig:latin-rectangle with its new row to a $5 \times 5$ Latin square.
3. Show that there are at least $n! \, (n-1)! \cdots 2! \, 1!$ Latin squares of size $n$. You may use without proof that a $k$-regular bipartite graph has at least $k!$ perfect matchings, which follows from a theorem of Marshall Hall from 1948 [@hall1948].
:::

::: exercise exr:match-greedy-half {level=2}
Let $M$ be a maximal matching in a graph $G$, and let $M^*$ be a maximum matching.

1. Show that the $2 \lvert M \rvert$ ends of the edges of $M$ form a vertex cover.
2. Deduce that $\lvert M^* \rvert \le 2 \lvert M \rvert$ and $\beta(G) \le 2 \nu(G)$.
3. Give a graph and a maximal matching for which $\lvert M^* \rvert = 2 \lvert M \rvert$.
:::

::: exercise exr:match-chessboard {level=2}
A domino covers two squares of a chessboard that share a side. A tiling of a board by dominoes is a perfect matching of the graph whose vertices are the squares and whose edges join squares that share a side.

1. Show that this graph is bipartite.
2. Two opposite corners are removed from an $8 \times 8$ board. Show that the other 62 squares cannot be tiled by dominoes, and find a set $S$ of white squares with $\lvert N(S) \rvert < \lvert S \rvert$.
3. Show that a $2 \times n$ board has $F_{n+1}$ tilings, where $F_1 = F_2 = 1$ and $F_{k+1} = F_k + F_{k-1}$ are the Fibonacci numbers.
:::

::: exercise exr:match-sdr {level=2}
1. The 52 cards of a deck are dealt into 13 piles of 4 cards each. Show that one can choose one card from each pile so that the 13 chosen cards have the 13 different values $A, 2, \dots, 10, J, Q, K$.
2. Let $A_1, \dots, A_n$ be subsets of an $n$-set, each with $k \ge 1$ elements, such that each element is in exactly $k$ of the sets. Show that the sets have distinct representatives.
:::

::: exercise exr:match-tutte-hall {level=2}
Let $G$ be a bipartite graph with the sides $X$ and $Y$ that satisfies @eq:match-tutte-condition.

1. For $S \subseteq X$, show that each vertex of $S$ is a component of $G - N(S)$ with one vertex. Deduce that $\lvert S \rvert \le \lvert N(S) \rvert$.
2. Deduce from @thm:hall that $G$ has a perfect matching. This proves @thm:tutte for bipartite graphs.
:::

::: exercise exr:match-bipartite-compute {level=2 compute=true}
Use `Max` from `examples/D1/matching`. In the random bipartite graph $G(n, n, p)$, each of the $n^2$ pairs $xy$ with $x \in X$ and $y \in Y$ is an edge with probability $p$, independently.

1. Let $n = 100$ and $p = (\ln n + c)/n$. Estimate the probability of a perfect matching for $c = 0.5, 1, 1.5, 2$, with 2000 graphs each.
2. Compare the results with the limit $e^{-2 e^{-c}}$ for large $n$, found by Erdős and Rényi.
3. Estimate the probability that some vertex has degree 0, and compare it with part 1. What does this suggest?
:::

::: exercise exr:match-gs-compute {level=2 compute=true}
Use `Match` from `examples/D1/galeshapley`. Give each of the $2n$ people a random list, with each order equally likely.

1. For $n = 100$ and $n = 1000$, find the average number of proposals over 200 runs, and compare it with $n \ln n$.
2. Find the average place of the partner in the list of a proposer, and in the list of a receiver. Compare them with $\ln n$ and $n / \ln n$.
:::

::: exercise exr:match-konig-hall {level=3}
@thm:konig was proved from @thm:hall. Prove the converse: assume @thm:konig, and let $G$ satisfy @eq:match-hall-condition. Let $C$ be a minimum vertex cover, and let $S = X \setminus C$.

1. Show that $N(S) \subseteq C \cap Y$.
2. Deduce that $\lvert C \rvert \ge \lvert X \rvert$, and that $G$ has a matching that covers $X$.
:::

::: exercise exr:match-gs-optimal {level=3}
Call a receiver $r$ [possible]{.idx} for a proposer $p$ if some stable matching pairs $p$ with $r$.

1. Show that no proposer is ever rejected by a receiver that is possible for it. (Hint: look at the first such rejection, of $p$ by $r$ in favour of $q$, and at a stable matching that pairs $p$ with $r$.)
2. Deduce that @alg:gale-shapley gives each proposer its best possible receiver, whatever the order of the proposals.
3. Show that in this matching each receiver gets its worst possible proposer.
4. Use part 1 of @exr:match-gs-run to show that the lists of @fig:stable-blocking have exactly one stable matching.
:::

::: exercise exr:match-tree-perfect {level=3}
1. Show that a tree has at most one perfect matching. (Hint: a leaf must be matched with its neighbour.)
2. Show that a tree $T$ has a perfect matching if and only if $\operatorname{odd}(T - v) = 1$ for every vertex $v$.
:::

::: exercise exr:match-receiver-lies {level=3}
Three proposers $A$, $B$, $C$ and three receivers $1$, $2$, $3$ have the lists
$$ A\colon 3, 2, 1 \quad B\colon 3, 2, 1 \quad C\colon 2, 3, 1 \qquad 1\colon C, B, A \quad 2\colon A, C, B \quad 3\colon C, A, B . $$

1. Run @alg:gale-shapley and find the partner of receiver $2$.
2. Receiver $2$ gives the false list $A, B, C$. Run the algorithm again, and show that $2$ gets a partner it truly prefers.
3. Find all stable matchings for the true lists.
:::

::: exercise exr:match-birkhoff {level=4}
This exercise uses matrices from A1, and it may be skipped. A square matrix with entries $a_{ij} \ge 0$ is doubly stochastic if each row and each column adds up to 1. A permutation matrix has one entry 1 in each row and each column, and 0 elsewhere. Birkhoff proved in 1946 [@birkhoff1946] that each doubly stochastic matrix $A$ is a sum $t_1 P_1 + \dots + t_k P_k$ of permutation matrices with $t_i > 0$ and $t_1 + \dots + t_k = 1$.

1. Join row $i$ to column $j$ when $a_{ij} > 0$. For a set $S$ of rows, add the entries in these rows in two ways, and show that $\lvert N(S) \rvert \ge \lvert S \rvert$.
2. Let $P$ be the permutation matrix of a perfect matching of this graph, and let $t$ be the smallest entry of $A$ at the places of the ones of $P$. Show that if $t < 1$, then $(A - tP)/(1 - t)$ is doubly stochastic, with fewer nonzero entries than $A$. Prove the theorem by induction on the number of nonzero entries.
3. Write the matrix with the rows $(\tfrac12, \tfrac12, 0)$, $(0, \tfrac12, \tfrac12)$, $(\tfrac12, 0, \tfrac12)$ in this form.
:::
