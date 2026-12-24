---
title: Containers for graphs
---

## An algorithm of Kleitman and Winston

We begin with the smallest case. The forbidden subsets have two elements, so they are the edges of a graph $G$, and we look at the [[independent-set|independent sets]] of $G$. In 1982 D. Kleitman and K. Winston found the following way to describe an independent set $I$ by a small part of it [@kleitmanwinston1982].

Let $V = \{v_1, \dots, v_n\}$ be the set of vertices of $G$, in a fixed order, and let $R \ge 0$ be a real number. The algorithm keeps a set $A$ of *open* vertices and a set $S \subseteq I$ of *chosen* vertices.

::: algorithm alg:hcon-graph-container (Fingerprint of an independent set in a graph)
Input: a graph $G$ on the ordered set $V$, a limit $R \ge 0$ and an independent set $I$ of $G$.

1. Start with $A = V$ and $S = \emptyset$.
2. If $\lvert A \rvert \le R$, stop. The output is $S$ and $A$.
3. Let $v \in A$ be a vertex of largest degree in $G[A]$. If there are several, take the first one in the order.
4. If $v \in I$, put $v$ into $S$, and remove $v$ and all its neighbors from $A$. If $v \notin I$, remove only $v$ from $A$. Go to step 2.
:::

Each time step 4 removes at least one vertex, so the algorithm stops. We write $S(I)$ and $A(I)$ for its output. @fig:hcon-graph-algorithm shows one run.

::: figure fig:hcon-graph-algorithm {fig=d7-hcon-graph-algorithm width=1}
The algorithm on the 8-cycle with the vertices $1, \dots, 8$ and the limit $R = 4$, for the independent set $I = \{1, 4, 7\}$ (squares). Large filled squares are chosen, crosses are excluded, and the other vertices are open. Left: after the question on 1, with the answer "yes". Middle: after the question on 4, with the answer "yes". Now two vertices are open, and the algorithm stops. Right: the container $\{1, 4\} \cup \{6, 7\}$.
:::

::: lemma lem:hcon-graph-container (Containers for graphs)
Let $G$ be a graph with $n \ge 1$ vertices in a fixed order, and let $R \ge 0$.

1. For each independent set $I$ of $G$ we have $S(I) \subseteq I \subseteq S(I) \cup A(I)$, the sets $S(I)$ and $A(I)$ are disjoint, and $\lvert A(I) \rvert \le R$.
2. If $I$ and $I'$ are independent sets with $S(I) = S(I')$, then $A(I) = A(I')$.
3. Let $0 < \beta \le 1$, let $R > 0$, and let $q \ge 0$ be a whole number with $n e^{-\beta q} \le R$. Suppose that
$$ e(G[U]) \ge \beta \binom{\lvert U \rvert}{2} \qquad \text{for each } U \subseteq V \text{ with } \lvert U \rvert > R . $$ {#eq:hcon-dense}
Then $\lvert S(I) \rvert \le q$ for each independent set $I$ of $G$.
:::

::: proof
*Part 1.* The algorithm puts only members of $I$ into $S$. It removes a vertex $u$ from $A$ in three cases. Either $u$ goes into $S$, or $u$ was the vertex $v$ of step 3 and $u \notin I$, or $u$ is a neighbor of a vertex $v \in I$. In the last case $u \notin I$, because $I$ is independent. So each member of $I$ is in $S$ or still in $A$ at the end. A vertex in $S$ is no longer in $A$, and step 2 gives the bound for $\lvert A \rvert$.

*Part 2.* The set $I$ is used only in step 4, in the question "is $v \in I$?" If the answer is "yes", then $v \in S(I)$. If it is "no", then $v \notin S(I)$, since $S(I) \subseteq I$. So for each vertex $v$ of step 3 the answer is the answer to the question "is $v \in S(I)$?" Now let $S(I) = S(I')$, and compare the two runs. They start with the same sets. As long as the sets $A$ agree, step 3 takes the same vertex in both runs, since ties are broken by the fixed order. Then the answers agree, so the new sets $A$ agree. Hence the runs are equal, and so are the results.

*Part 3.* Suppose that step 3 is reached with a set $A$. Then $\lvert A \rvert > R$, and by @eq:hcon-dense the average degree of $G[A]$ is
$$ \frac{2 e(G[A])}{\lvert A \rvert} \ge \beta \big( \lvert A \rvert - 1 \big) . $$
So $v$ has at least $\beta(\lvert A \rvert - 1)$ neighbors in $A$. If $v \in I$, step 4 removes at least $1 + \beta(\lvert A \rvert - 1) \ge \beta \lvert A \rvert$ vertices. So the new set has at most $(1 - \beta)\lvert A \rvert \le e^{-\beta} \lvert A \rvert$ members. Steps with $v \notin I$ make $A$ smaller too. After $q$ answers "yes" we have $\lvert A \rvert \le n e^{-\beta q} \le R$, and the algorithm stops. So there is no further answer "yes".
:::

By part 2 we can write $f(S(I)) = S(I) \cup A(I)$. This set is determined by $S(I)$ and contains $I$. It is the container of $I$. In the situation of part 3 let $I$ be an independent set with $m$ elements. Then $S(I)$ has $s \le q$ elements, and the other $m - s$ elements of $I$ lie in $A(I)$. This set has at most $R$ members and depends only on $S(I)$. So the number of independent sets of $G$ with $m$ elements is at most
$$ \sum_{s=0}^{\min(q, m)} \binom ns \binom{\lfloor R \rfloor}{m - s} . $$ {#eq:hcon-kw-count}

::: example ex:hcon-cycle (The independent sets of the 8-cycle)
Let $G$ be the cycle with the vertices $1, 2, \dots, 8$ in this order, and let $R = 4$. A set with more than 4 vertices of $C_8$ contains two neighbors, so @eq:hcon-dense holds with some $\beta > 0$.

In the first step all degrees are 2, so we ask about 1. If $1 \in I$, then $1, 2, 8$ are removed, and the vertices $3, \dots, 7$ are open. The first one with two open neighbors is 4, and so on. The runs give six pairs.

| $S(I)$ | $A(I)$ | number of independent sets $I$ |
| --- | --- | --- |
| $\emptyset$ | $\{2, 4, 6, 8\}$ | 16 |
| $\{1\}$ | $\{3, 5, 6, 7\}$ | 10 |
| $\{3\}$ | $\{5, 6, 7, 8\}$ | 8 |
| $\{5\}$ | $\{2, 7, 8\}$ | 6 |
| $\{7\}$ | $\{2, 4\}$ | 4 |
| $\{1, 4\}$ | $\{6, 7\}$ | 3 |

For example, the sets with the fingerprint $\{3\}$ are $\{3\}$ together with an independent subset of the path $5, 6, 7, 8$, and there are 8 such subsets. The sum is 47, the number of all independent sets of $C_8$. So 47 sets lie in six containers, and each container has at most 5 elements.
:::

::: pitfall pit:hcon-order (The choice of the vertex must be known from $S$)
Suppose that in step 3 we prefer vertices of largest degree that are *not* in $I$, to keep $S$ small. Then part 2 fails. Let $G$ have the two vertices 1 and 2 and no edge, and let $R = 1$. For $I = \{1\}$ we ask about 2, for $I = \{2\}$ we ask about 1, and both answers are "no". Both sets have the fingerprint $\emptyset$, but the open vertex is 1 in the first case and 2 in the second.
:::

## Graphs without a 4-cycle

How many graphs on $[n]$ have no 4-cycle? By @thm:tur-c4 we have $\operatorname{ex}(n, C_4) = \big( \frac12 + o(1) \big) n^{3/2}$. The subgraphs of one extremal graph give at least $2^{(1/2 + o(1)) n^{3/2}}$ of them. In the other direction, there are at most
$$ \sum_{m \le \operatorname{ex}(n, C_4)} \binom{\binom n2}{m} \le 2^{C' n^{3/2} \log n} $$
of them, for a constant $C'$, because each has at most $\operatorname{ex}(n, C_4)$ edges. The two exponents differ by the factor $\log n$. The theorem for which Kleitman and Winston invented their algorithm removes it.

::: theorem thm:hcon-c4-free (Kleitman and Winston)
There is a constant $C$ such that for each $n \ge 1$ there are at most $2^{C n^{3/2}}$ graphs on $[n]$ without a 4-cycle.
:::

The plan of the proof is as follows. We build the graph vertex by vertex. The new vertex is joined to a set $I$ of old vertices, and no two members of $I$ may have a common neighbor among the old vertices. So $I$ is an independent set of a certain graph. We choose the order of the vertices such that the old vertices have large degrees. Then this graph has many edges in each large set, and @lem:hcon-graph-container bounds the number of the sets $I$.

::: proof
*The order.* Let $F$ be a graph on $[n]$ without a 4-cycle. Let $u_n$ be a vertex of smallest degree in $F$, let $u_{n-1}$ be a vertex of smallest degree in $F - u_n$, and so on. So we have an order $u_1, \dots, u_n$ of the vertices in which, for each $m < n$, the vertex $u_{m+1}$ has the smallest degree in $F_{m+1} = F[\{u_1, \dots, u_{m+1}\}]$. There are $n!$ orders. If the order and the graph $F_m$ are given, then $F_{m+1}$ is given by the set $I$ of the neighbors of $u_{m+1}$ in $F_m$. For $m \ge 1$ let $g(m)$ be the largest number of possible sets $I$ for one graph $F_m$. Then the number of graphs $F$ is at most
$$ n! \prod_{m=1}^{n-1} g(m) . $$ {#eq:hcon-c4-product}
We shall show that $g(m) \le e^{c \sqrt m}$ with a constant $c$ for all $m \ge 1$. Since $\sum_{m < n} \sqrt m \le n^{3/2}$ and $n! \le n^n = e^{n \log n}$, this proves the theorem.

*The sets $I$ are independent.* Let $m \ge 1$, let $F_m$ be given, and let $d = \lvert I \rvert$. The degree of $u_{m+1}$ in $F_{m+1}$ is $d$, and this is the smallest degree. So each vertex of $F_m$ has degree at least $d$ in $F_{m+1}$ and at least $d - 1$ in $F_m$. Let $G$ be the graph on the vertices of $F_m$ in which two vertices are joined if they have a common neighbor in $F_m$. If two members $x, y$ of $I$ had a common neighbor $z$ in $F_m$, then $u_{m+1}, x, z, y$ would be a 4-cycle in $F$. So $I$ is an independent set of $G$ with $d$ elements.

*The degree $d$ is not large.* A vertex $x$ of $F_m$ has at least $d - 1$ neighbors in $F_m$. If $d \ge 2$, each of them has at least $d - 2$ neighbors other than $x$. All these vertices are different, because two neighbors of $x$ have no common neighbor except $x$. So $m \ge 1 + (d-1)(d-2) \ge (d-2)^2$, and $d \le \sqrt m + 2 \le 3 \sqrt m$.

*Small $d$.* If $d \le \sqrt m / \log (m+1)$, there are at most $(m+1)^d \le e^{\sqrt m}$ sets $I$ with $d$ elements.

*Large $d$.* Now let $d > \sqrt m / \log(m+1)$ and $d \ge 4$. Put $D = d - 1$, so $D \ge \frac34 d$. For a set $U$ of vertices of $F_m$ let $d_U(z)$ be the number of neighbors of $z$ in $U$, with neighbors in $F_m$. Two vertices of $U$ have at most one common neighbor in $F_m$. So the edges of $G[U]$ correspond to the pairs in $U$ with a common neighbor $z$, and
$$ e(G[U]) = \sum_z \binom{d_U(z)}{2} , \qquad \sum_z d_U(z) = \sum_{u \in U} d_{F_m}(u) \ge D \lvert U \rvert . $$
Suppose that $\lvert U \rvert > R = 2m/D$. Then the average $a$ of the $m$ numbers $d_U(z)$ is at least $D \lvert U \rvert / m \ge 2$. The function $x(x-1)/2$ is convex, and it increases for $x \ge \frac12$. So
$$ e(G[U]) \ge m \cdot \frac{a(a-1)}{2} \ge \frac{m a^2}{4} \ge \frac{D^2 \lvert U \rvert^2}{4m} \ge \frac{D^2}{2m} \binom{\lvert U \rvert}{2} . $$
So @eq:hcon-dense holds with $\beta = D^2/(2m)$ for each $U$ with more than $R$ elements. If $R \ge m$, then $D \le 2$, which is not the case. So $U = V(F_m)$ is such a set, and $e(G[U]) \le \binom{\lvert U \rvert}2$ gives $\beta \le 1$. We choose $q = \lceil \beta^{-1} \log(m + 1) \rceil$. Then $m e^{-\beta q} < 1 < R$, since $D \le m - 1$. The bound @eq:hcon-kw-count says that there are at most
$$ \sum_{s=0}^{q} \binom ms \cdot \max_{x \le d} \binom{\lfloor R \rfloor}{x} \le (m+1)^q \max_{x \le d} \binom{\lfloor R \rfloor}{x} $$
sets $I$ with $d$ elements. The inequality holds since each set with at most $q$ members comes from $q$ choices, each from the $m$ elements and "none". We bound the two factors.

First, $\beta^{-1} = 2m/D^2 \le 4m/d^2 < 4 \log^2(m+1)$. So $q \le 1 + 4 \log^3(m+1)$, and $(m+1)^q \le e^{\log(m+1) + 4\log^4(m+1)}$. The exponent is at most $c_1 \sqrt m$ with a constant $c_1$.

Second, $R = 2m/D \le 3m/d$. If $R \le d$, then the second factor is at most $2^R \le 2^d \le e^{3 \sqrt m}$. If $R > d$, we use $\binom{\lfloor R \rfloor}{x} \le (eR/x)^x$ for $x \ge 1$. The function $x \mapsto (eR/x)^x$ increases for $0 < x \le R$. So the second factor is at most
$$ \Big( \frac{eR}{d} \Big)^d \le \Big( \frac{3em}{d^2} \Big)^d = \exp \Big( 2d \log \frac{\sqrt{3em}}{d} \Big) \le \exp \Big( \frac 2e \sqrt{3em} \Big) \le e^{3 \sqrt m} . $$
Here we used that $x \log (b/x)$ has its maximum $b/e$ at $x = b/e$.

*The sum.* So for each $d \ge 4$ there are at most $e^{(c_1 + 3) \sqrt m}$ sets $I$ with $d$ elements, and for $d \le 3$ there are at most $(m+1)^3$. There are at most $3\sqrt m + 1$ values of $d$. So $g(m) \le e^{c \sqrt m}$ for a constant $c$ and all $m \ge 1$.
:::

The step with large $d$ shows why the logarithm goes away. The fingerprint has only $\log^3 m$ elements up to a constant, so it may cost a factor $\log m$ for each element. The other $d - s$ elements are chosen from a set with $2m/D$ members and not from all $m$ vertices. For $d$ near $\sqrt m$ this set has only about $2 \sqrt m$ members.

::: check chk:hcon-graphs
1. In @ex:hcon-cycle, which pair $S(I)$, $A(I)$ belongs to $I = \{5, 8\}$? Follow the run.
2. Let $G$ be the complete graph on $n$ vertices and $R = 1$. What are the possible fingerprints?
3. Where does the proof of @thm:hcon-c4-free use that the new vertex has the smallest degree?
:::
