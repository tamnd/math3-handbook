---
title: How many parts?
---

## A tower of twos

In one step of the proof $k$ parts can become $k \, 2^{k+1}$ parts, so each step takes an exponential. To write down the result we use the *tower function*, defined by $t(0) = 1$ and $t(j + 1) = 2^{t(j)}$ for each integer $j \ge 0$. Its first values are $1, 2, 4, 16, 65536$, and $t(5) = 2^{65536}$ has 19729 digits.

::: proposition prop:szrl-tower (The bound of the proof)
Let $0 < \varepsilon \le 1$. Every graph with at least one vertex has an $\varepsilon$-regular partition with at most $t(\lfloor \varepsilon^{-5} \rfloor + 2)$ parts, where $t$ is the tower function.
:::

::: proof
The proof of @thm:szrl-regularity with $m_0 = 1$ gives the bound $k_S$ with $S = \lfloor \varepsilon^{-5} \rfloor$, $k_0 = 1$ and $k_{s+1} = k_s \, 2^{k_s + 1}$. We show by induction that $2 k_s + 2 \le t(s + 2)$. For $s = 0$ both sides are 4. Let $k = k_s$ and let the claim hold for $s$. As $k \le 2^{k-1}$, we have $k_{s+1} \le 2^{2k}$. Then $2 k_{s+1} + 2 \le 2^{2k + 2} \le 2^{t(s+2)} = t(s + 3)$. So $k_S \le t(S + 2)$.
:::

::: example ex:szrl-tower (The number for one half)
Let $\varepsilon = \frac{1}{2}$. Then $\varepsilon^{-5} = 32$, so there are at most 32 steps. The bounds for the numbers of parts begin with $k_0 = 1$, $k_1 = 4$, $k_2 = 4 \cdot 2^5 = 128$ and $k_3 = 128 \cdot 2^{129} = 2^{136}$. The number $k_3$ has 41 digits, and the number of digits of $k_4 = 2^{136} \cdot 2^{k_3 + 1}$ is itself a number with 41 digits. After 32 steps the bound is a tower of about 32 twos, for a rough description that allows errors of $\frac{1}{2}$ in the densities.
:::

For a graph with fewer vertices than $M$ the theorem says nothing, since the partition into single vertices is regular. So the lemma is a theorem about the limit behavior of large graphs. This does not make it weak. Statements such as "each graph with $o(n^3)$ triangles becomes triangle-free after $o(n^2)$ deletions" follow from it, and they do not depend on the size of $M$.

Is the tower a weakness of the proof? No.

::: remark rem:szrl-lower-bounds (A tower is necessary)
We state these results without proof. W. T. Gowers constructed for each small $\varepsilon$ a graph for which every $\varepsilon$-regular equitable partition has at least $t(h)$ parts, where $h$ is at least a constant times a power of $\frac{1}{\varepsilon}$ [@gowers1997]. J. Fox and L. M. Lovász determined the order $\varepsilon^{-2}$ of the height for one version of the lemma [@foxlovasz2017]. No proof in this book uses these results.
:::

## The half graph

Can we choose the partition so well that all pairs are regular? The following graph shows that we cannot.

::: definition def:szrl-half-graph (Half graph)
Let $n \ge 1$. The **half graph** $H_n$ is the bipartite graph with the $2n$ vertices $a_1, \dots, a_n$ and $b_1, \dots, b_n$ in which $a_i$ and $b_j$ are adjacent if and only if $i \le j$.
:::

@fig:szrl-half-graph shows the matrix of the pair $(A, B)$, with $A = \{a_1, \dots, a_n\}$ and $B = \{b_1, \dots, b_n\}$. It is a black triangle.

::: figure fig:szrl-half-graph {fig=d7-szrl-half-graph width=0.9}
The matrix of the pair $(A, B)$ in the half graph with $n = 24$. The rows are $a_1, \dots, a_{24}$ from top to bottom, the columns are $b_1, \dots, b_{24}$ from left to right. (a) The 300 edges. (b) Both sides are cut into 6 intervals of 4 vertices. The 30 blocks off the diagonal have density 0 or 1. The 6 blocks on the diagonal have density $\frac{5}{8}$ and are not $\varepsilon$-regular for $\varepsilon \le \frac{1}{2}$.
:::

::: example ex:szrl-half-graph (Eight and eight vertices)
Let $n = 8$. The vertex $a_i$ has the $9 - i$ neighbors $b_i, \dots, b_8$. So there are $8 + 7 + \dots + 1 = 36$ edges, and $d(A, B) = \frac{36}{64} = \frac{9}{16}$. Now split $A$ into $A_1 = \{a_1, \dots, a_4\}$ and $A_2 = \{a_5, \dots, a_8\}$, and $B$ in the same way. For $i \le 4 < j$ always $i \le j$, so $d(A_1, B_2) = 1$ and $d(A_2, B_1) = 0$. On the diagonal there are $4 + 3 + 2 + 1 = 10$ edges in each block, so $d(A_1, B_1) = d(A_2, B_2) = \frac{10}{16} = \frac{5}{8}$. The mean of the four densities is $\frac{1}{4} \left( 1 + 0 + \frac{5}{8} + \frac{5}{8} \right) = \frac{9}{16}$, as it must be.

The pair $(A_2, B_1)$ is a witness that $(A, B)$ is not $\frac{1}{2}$-regular, since $\left\lvert 0 - \frac{9}{16} \right\rvert > \frac{1}{2}$. The blocks $(A_1, B_1)$ and $(A_2, B_2)$ show the same picture in a smaller size. The irregular region on the diagonal shrinks, but it does not disappear.
:::

::: proposition prop:szrl-half-graph (Irregular pairs cannot be avoided)
Let $0 < \varepsilon < \frac{1}{8}$, let $k \ge 1$, and let $n \ge \frac{2k}{1 - 8 \varepsilon}$. Then for every partition of the vertex set of the half graph $H_n$ into at most $k$ parts there is an ordered pair of parts, possibly twice the same part, that is not $\varepsilon$-regular.
:::

::: proof
Plan: we look for a number $x$ that cuts the $a$-vertices of a part $P$ and the $b$-vertices of a part $Q$, such that many of them are on each side of the cut. Then $(P, Q)$ contains a black block and a white block, and both are large.

For a part $P$ let $I_P$ be the set of all $x$ with $a_x \in P$ such that $P$ contains at least $\varepsilon \lvert P \rvert$ vertices $a_i$ with $i \le x$, and at least $\varepsilon \lvert P \rvert$ vertices $a_i$ with $i > x$. List the numbers $x$ with $a_x \in P$ in increasing order. The first condition fails for fewer than $\varepsilon \lvert P \rvert$ of them, the first ones. The second one fails for fewer than $\varepsilon \lvert P \rvert + 1$ of them, the last ones. The sets $I_P$ of different parts are disjoint. The parts have $2n$ vertices together, so the union $I$ of all $I_P$ has more than $n - 2 \varepsilon \cdot 2n - k$ elements.

In the same way let $J_Q$ be the set of all $x$ with $b_x \in Q$ such that $Q$ contains at least $\varepsilon \lvert Q \rvert$ vertices $b_j$ with $j \ge x$, and at least $\varepsilon \lvert Q \rvert$ vertices $b_j$ with $j < x$. The union $J$ of all $J_Q$ has more than $n - 4 \varepsilon n - k$ elements too. Now $\lvert I \rvert + \lvert J \rvert > 2n - 8 \varepsilon n - 2k = n + \big( (1 - 8 \varepsilon) n - 2k \big) \ge n$. Both sets are subsets of $\{1, \dots, n\}$, so they have a common element $x$. Let $x \in I_P$ and $x \in J_Q$. Consider the sets
$$ X = \{ a_i \in P : i \le x \}, \quad Y = \{ b_j \in Q : j \ge x \}, \quad X' = \{ a_i \in P : i > x \}, \quad Y' = \{ b_j \in Q : j < x \} . $$
For $a_i \in X$ and $b_j \in Y$ we have $i \le x \le j$, so $d(X, Y) = 1$. For $a_i \in X'$ and $b_j \in Y'$ we have $i > x > j$, so $d(X', Y') = 0$. One of these two numbers differs from $d(P, Q)$ by at least $\frac{1}{2} > \varepsilon$. As $\lvert X \rvert, \lvert X' \rvert \ge \varepsilon \lvert P \rvert$ and $\lvert Y \rvert, \lvert Y' \rvert \ge \varepsilon \lvert Q \rvert$, the pair $(P, Q)$ is not $\varepsilon$-regular.
:::

So the exceptions in @def:szrl-regular-partition are necessary. The proof shows more: most numbers $x$ lead to an irregular pair. @exr:szrl-half-graph-count counts these pairs. There are at least a constant times $k$ of them, and this can be enough.

::: pitfall pit:szrl-all-pairs (All pairs or almost all pairs)
Do not write "divide $G$ into parts such that all pairs are regular". A correct proof by regularity always says what happens with the irregular pairs. Usually it deletes their edges and counts them with @prop:szrl-cleaning.
:::

::: check chk:szrl-bounds
1. Compute $k_1, k_2$ of the proof of @thm:szrl-regularity for $m_0 = 2$.
2. Find the density of the pair $(A, B)$ of the half graph $H_n$ for each $n$. What is its limit?
3. In the half graph with $n = 24$ and the 12 parts of @fig:szrl-half-graph, how large is the total weight of the 12 ordered pairs of parts on the diagonal?
:::
