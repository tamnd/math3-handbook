---
title: Solutions
---

## Check yourself

::: answer chk:hcon-opening
1. There are 7: the four stars $K_{1,3}$ and the three 4-cycles, which are the graphs $K_{2,2}$. A maximal graph without a triangle on four vertices has no odd cycle, so it is bipartite, and it is complete bipartite.
2. Then @eq:hcon-short-list gives the bound $2^{(1/2 + \varepsilon) n^2}$. This is worse than the number $2^{\binom n2}$ of all graphs on $[n]$.
3. No. Suppose that no $y_j$ is joined to both $x_1$ and $x_2$. Then we can add the edge $x_1 x_2$, and no triangle arises.
:::

::: answer chk:hcon-graphs
1. We ask about 1, and the answer is "no". The path $2, 3, \dots, 8$ remains. The first vertex with two open neighbors is 3, with the answer "no". Now $2, 4, 5, 6, 7, 8$ are open, and 5 is the first one with two open neighbors. The answer is "yes", so $4, 5, 6$ are removed. Three vertices are open, and $S(I) = \{5\}$, $A(I) = \{2, 7, 8\}$.
2. In each open set all degrees are equal, so we ask about $v_1, v_2, \dots$ in this order. The last vertex $v_n$ is never asked. So the fingerprints are $\emptyset$ and $\{v_i\}$ for $1 \le i \le n - 1$. The sets $\emptyset$ and $\{v_n\}$ have the fingerprint $\emptyset$.
3. It gives the lower bound $d - 1$ for all degrees in $F_m$. This is used for the bound $d \le \sqrt m + 2$ and for the inequality $\sum_z d_U(z) \ge D \lvert U \rvert$, which makes $G$ dense.
:::

::: answer chk:hcon-lemma
1. All three numbers $\Delta_\ell$ are 1. For $\ell = 1$ we need $1 \le \frac1r$, so $r = 1$. For $\ell = 3$ we need $(b/7)^2 \ge 1$, so $b \ge 7$.
2. The one for $\ell = 1$.
3. This sentence defines a function of $I$. The definition asks for a function of $S(I)$. We must show that two independent sets with the same fingerprint have the same container. Without this property we cannot count containers.
:::

::: answer chk:hcon-proof
1. The triples $235, 246, 257$ and $347$ remain. The number 2 lies in three of them, and each other number lies in at most two. So 2 is asked next.
2. In step 5 of @alg:hcon-round, and part 2 of @lem:hcon-round needs it. Without it a set $T$ could have a large degree in $\mathcal{G}^*$. Then the next family does not satisfy its degree bounds, and we do not know that the next round excludes many vertices.
3. There are at most two rounds. The first one makes a list of single vertices from the edges. If it does not exclude enough vertices itself, the second one asks about the vertices on this list. All answers are "no", so it excludes all of them.
:::

::: answer chk:hcon-main
1. The graph has 4 vertices and 5 edges, so it gives $\frac{5-1}{4-2} = 2$. The triangles in it give 2, too. The other subgraphs give less. So $m_2 = 2$.
2. The process stops at once. So $S = \emptyset$ and $f(S) = V$.
3. By @ex:hcon-two-densities $m_2(C_4) = \frac32$, so the power is $n^{2 - 2/3} = n^{4/3}$. A graph without a 4-cycle can have about $\frac12 n^{3/2}$ edges. So for large $n$ the fingerprint is a small part of such a graph.
:::

::: answer chk:hcon-counting
1. The limit is $\frac13$. By Turán's theorem $\operatorname{ex}(n, K_4) = \big( \frac13 + o(1) \big) n^2$.
2. We take $\varepsilon' = 0.001$. Then $D \le (0.25 - 0.24 + 0.006)\, n^2 = 0.016\, n^2$.
3. All these containers together have at most $2^{(1/4 - \eta) n^2 + o(n^2)}$ subgraphs. This is a small part of the $2^{\lfloor n^2/4 \rfloor}$ or more triangle-free graphs.
:::

::: answer chk:hcon-random-turan
1. By @ex:hcon-two-densities $m_2(K_4) = \frac52$. So it holds for $0 \le a < \frac25$: then $n^{-a} \ge C n^{-2/5}$ for all large $n$. For $a = \frac25$ the constant $C$ matters.
2. In the first step. If $V_p$ contains $I$, then it contains $S(I)$, and this has the probability $p^{\lvert S \rvert}$. This factor makes the sum over all fingerprints small.
3. The triangle. It gives the maximum 2, and the whole graph gives only $\frac{4-1}{4-2} = \frac32$.
:::

::: answer chk:hcon-applications
1. The container $\{2, 3, 4, 5\}$. The sums that lie in it are $2 + 2 = 4$ and $2 + 3 = 5$.
2. The sum of two members is at least $2 \lfloor n/2 \rfloor + 2 > n$. So it is not a member. The set has $n - \lfloor n/2 \rfloor = \lceil n/2 \rceil$ members.
3. Such an edge $\{x, 2x\}$ has only two elements, but all edges must have three. We only need that each sum-free set is independent. This is true if we leave out some forbidden sets.
:::

::: answer chk:hcon-computing
1. When $z = 2$ is reached with 1 in the set, bit 2 of `sums` is 1, because of $1 + 1 = 2$. So the test fails, and 2 is not put into the set.
2. The vertex $v$ has two open neighbors. The answer "yes" removes $v$ and these two.
3. It is $R = 20$. For $R < 20$ the algorithm asks about vertex 1 first, and the set $\{1\}$ has the fingerprint $\{1\}$.
:::

## Exercises

::: solution exr:hcon-two-densities
*The graph $K_{3,3}$.* It has 6 vertices and 9 edges and gives $\frac{9-1}{6-2} = 2$. A subgraph with 5 vertices has at most the 6 edges of $K_{2,3}$ and gives at most $\frac53$. One with 4 vertices has at most 4 edges and gives at most $\frac32$. One with 3 vertices gives at most 1. So $m_2(K_{3,3}) = 2$, and the power is $n^{-1/2}$.

*The graph $K_5$.* A subgraph with $v$ vertices has at most $\binom v2$ edges, and
$$ \frac{\binom v2 - 1}{v - 2} = \frac{(v-2)(v+1)}{2(v-2)} = \frac{v+1}{2} . $$
This is largest for $v = 5$. So $m_2(K_5) = 3$, and the power is $n^{-1/3}$.
:::

::: solution exr:hcon-four-cycles
1. It has $N = \binom n2$ vertices. Four points carry three 4-cycles. So it has $3 \binom n4$ edges.
2. A pair $xy$ lies in the 4-cycles $x, y, z, w$ with an ordered choice of two other points $z, w$. So $\Delta_1 = (n-2)(n-3)$. Two pairs $xy, yz$ with a common point lie in $n - 3$ cycles, one for each choice of the fourth point. Two pairs without a common point lie in 2 cycles. For $n \ge 5$ we have $n - 3 \ge 2$, so $\Delta_2 = n - 3$. Three edges of a 4-cycle form a path, and they determine the fourth edge. So $\Delta_3 = \Delta_4 = 1$.
3. We need $r \le e/\Delta_1$. Each vertex of $\mathcal{C}_n$ has the degree $\Delta_1$, so $4 e = N \Delta_1$. Hence the condition is $r \le \frac N4$, and the largest value is $\big\lfloor \frac14 \binom n2 \big\rfloor$.
:::

::: solution exr:hcon-maximal-five
1. Suppose that $G$ contains a 5-cycle. A sixth edge is a chord of this cycle and makes a triangle. So $G$ is the 5-cycle. Suppose that $G$ contains no 5-cycle. It has no triangle, so it has no odd cycle, and it is bipartite with sides $A$ and $B$. All edges between $A$ and $B$ can be added without a triangle, so all of them are in $G$. Neither side is empty, since the graph without edges is not maximal.
2. All these graphs are maximal: a new edge inside one side of a complete bipartite graph makes a triangle with each vertex of the other side. There are 5 stars $K_{1,4}$, $\binom52 = 10$ graphs $K_{2,3}$ and $\frac{4!}{2} = 12$ cycles. Together there are 27.
:::

::: solution exr:hcon-sum-free-four
They are
$$ \emptyset, \ \{1\}, \ \{2\}, \ \{3\}, \ \{4\}, \ \{1, 3\}, \ \{1, 4\}, \ \{2, 3\}, \ \{3, 4\} . $$
The pairs $\{1, 2\}$ and $\{2, 4\}$ are missing because of $1 + 1 = 2$ and $2 + 2 = 4$. A set with three members either contains one of these pairs, or it is $\{1, 3, 4\}$, and $1 + 3 = 4$. So there are 9 sum-free subsets. The four pairs in the list are not contained in a larger one.
:::

::: solution exr:hcon-path-seven
1. *The set $\{2, 5, 7\}$.* The first vertex with degree 2 is 2, and the answer is "yes". So $1, 2, 3$ are removed. In the path $4, 5, 6, 7$ the first vertex with degree 2 is 5. The answer is "yes", and $4, 5, 6$ are removed. So $S = \{2, 5\}$ and $A = \{7\}$.

*The set $\{1, 3, 7\}$.* The answers on 2, 4 and 6 are "no". Now $1, 3, 5, 7$ are open. These are four vertices without an edge, and we ask about 1. The answer is "yes". So $S = \{1\}$ and $A = \{3, 5, 7\}$.

2. The other runs are found in the same way.

| $S(I)$ | $A(I)$ | number of independent sets $I$ |
| --- | --- | --- |
| $\emptyset$ | $\{3, 5, 7\}$ | 8 |
| $\{1\}$ | $\{3, 5, 7\}$ | 8 |
| $\{2\}$ | $\{4, 6, 7\}$ | 6 |
| $\{4\}$ | $\{1, 6, 7\}$ | 6 |
| $\{6\}$ | $\{1, 3\}$ | 4 |
| $\{2, 5\}$ | $\{7\}$ | 2 |

The sum is 34, the number of all independent sets of the path.
:::

::: solution exr:hcon-same-fingerprint
1. If $J$ is independent with $S(J) = S$, then $A(J) = A$ by @lem:hcon-graph-container, and $S \subseteq J \subseteq S \cup A$. So $J = S \cup T$ with $T = J \setminus S \subseteq A$, and $T$ is independent.

Now let $T \subseteq A$ be independent, and let $J = S \cup T$. The neighbors of the members of $S$ were removed, so no vertex of $A$ is a neighbor of a member of $S$. Hence $J$ is independent. We compare the runs for $I$ and $J$. A vertex $v$ that is asked in the run for $I$ is removed, so $v \notin A$ and $v \notin T$. So $v \in J$ if and only if $v \in S$, and this holds if and only if $v \in I$. All answers agree. So the runs are equal, and $S(J) = S$.

In the table for the 8-cycle we count the independent subsets of $A(I)$. The set $\{2, 4, 6, 8\}$ has no edge and gives $2^4 = 16$. The set $\{3\} \cup \{5, 6, 7\}$ gives $2 \cdot 5 = 10$. The path $5, 6, 7, 8$ gives 8. The set $\{2\} \cup \{7, 8\}$ gives $2 \cdot 3 = 6$. The sets $\{2, 4\}$ and $\{6, 7\}$ give 4 and 3.

2. Let $S = S(I)$ for the new rule. We show that the run for $S$ is equal to the run for $I$. Suppose that they agree up to some step, and let $M$ be the set of the open vertices of largest degree. If $M \cap I$ is empty, then so is $M \cap S$, and both runs take the first vertex of $M$ with the answer "no". If $M \cap I$ is not empty, then the run for $I$ takes its first vertex $v$ and puts it into $S$. So $v \in M \cap S$. Since $M \cap S \subseteq M \cap I$, the vertex $v$ is also the first one of $M \cap S$. So the run for $S$ takes it too. Hence the set $A(I)$ is the result of a run that uses only $S$, and the container $S \cup A(I)$ is determined by $S$.
:::

::: solution exr:hcon-regular
1. The sum of the degrees of the vertices in $U$ is $d \lvert U \rvert$. It counts each edge inside $U$ twice and each edge from $U$ to $V \setminus U$ once. There are at most $d(n - \lvert U \rvert)$ edges of the second kind. So $2 e(G[U]) \ge d \lvert U \rvert - d (n - \lvert U \rvert)$.
2. Let $A$ be an open set with $\lvert A \rvert > R$. By part 1 its average degree is at least
$$ d \Big( 2 - \frac{n}{\lvert A \rvert} \Big) \ge d \Big( 2 - \frac{2}{1 + \varepsilon} \Big) = \frac{2 \varepsilon d}{1 + \varepsilon} \ge \varepsilon d . $$
So each answer "yes" removes more than $\varepsilon d$ vertices. All removed vertices are different. Hence there are at most $\frac{n}{\varepsilon d}$ answers "yes".
3. An independent set is given by its fingerprint $S$ and by a subset of $A(I)$, and $A(I)$ depends only on $S$. We use $\sum_{s \le x} \binom ns \le \big( \frac{en}{x} \big)^x$ for $0 < x \le n$. With $\varepsilon = d^{-1/2}$ and $x = \frac{n}{\sqrt d}$ the number of independent sets is at most
$$ \big( e \sqrt d\, \big)^{n / \sqrt d} \cdot 2^{(1 + 1/\sqrt d)\, n/2} . $$
So $\eta(d) = \frac{1}{\sqrt d} \log_2 (e \sqrt d) + \frac{1}{2 \sqrt d}$, and this tends to 0.
4. Take $\frac{n}{2d}$ disjoint copies of $K_{d,d}$. All degrees are $d$. Each copy has more than $2^d$ independent sets, namely all subsets of its two sides. So there are at least $(2^d)^{n/(2d)} = 2^{n/2}$ independent sets.
:::

::: solution exr:hcon-few-triangles
1. Let $D$ be the smallest number of edges whose deletion makes $W$ bipartite. By @lem:tstb-far
$$ \frac{1000}{6} \big( 245\,000 + D - 250\,000 \big) \le 10^6 . $$
So $D \le 6000 + 5000 = 11\,000$.
2. With $D = 0$ we get $m \le 250\,000 + 6000 = 256\,000$.
3. There are $\binom{1000}{3} = 166\,167\,000$ triangles, and $10^6$ is about $0.6$ percent of them.
:::

::: solution exr:hcon-lower-bound
1. Two vertices in $A$ have a common neighbor in $B$, except with probability $\big( \frac34 \big)^{\lvert B \rvert}$, because each $y \in B$ is joined to both with probability $\frac14$. The same is true for two vertices in $B$, with $\lvert A \rvert$ in the exponent. There are at most $n^2$ such pairs. So with probability at least $1 - n^2 \big( \frac34 \big)^{\lfloor n/2 \rfloor}$ any two vertices on the same side have a common neighbor. Then the graph is connected: all vertices of $A$ lie in one component, all vertices of $B$ lie in one component, and there is an edge between $A$ and $B$.
2. By part 1, for each partition a part $1 - o(1)$ of the $2^{\lfloor n^2/4 \rfloor}$ bipartite graphs with these sides is connected. In a connected bipartite graph the two sides are determined by the graph. So different partitions give different connected graphs. The number of partitions into sides of the sizes $\lfloor n/2 \rfloor$ and $\lceil n/2 \rceil$ is $\binom{n}{\lfloor n/2 \rfloor}$ if $n$ is odd, and half of this if $n$ is even.
3. The new factor is at most $2^n$, and $2^n = 2^{o(n^2)}$. The theorem does not see such factors.
:::

::: solution exr:hcon-density
1. Let $H$ contain a cycle with $\ell$ vertices. This subgraph gives $m_2(H) \ge \frac{\ell - 1}{\ell - 2} > 1$.
2. Let $v = v(H)$ and $e = e(H)$. If $e \le v$, then $\frac ev \le 1 < m_2(H)$. Let $e > v$. Then
$$ v(e - 1) - e(v - 2) = 2e - v > 0 , $$
so $m_2(H) \ge \frac{e-1}{v-2} > \frac ev$. Now let $F$ be a subgraph. If it has a cycle, then $m_2(H) \ge m_2(F) > \frac{e(F)}{v(F)}$, because each subgraph of $F$ is a subgraph of $H$. If it has no cycle, then $e(F) < v(F)$, and the quotient is smaller than 1.
3. Let $\mu$ be the largest quotient $e(F)/v(F)$. The threshold for a copy of $H$ is $n^{-1/\mu}$. By part 2 it is smaller than $n^{-1/m_2(H)}$ by a factor that is a power of $n$. So for $p \ge C n^{-1/m_2(H)}$ the random graph typically contains copies of $H$.
4. By part 2 the graph $H$ has no cycle, so $\frac{e(H)}{v(H)} < 1$. If $H$ has a vertex of degree at least 2, then $m_2(H) \ge 1$. So the largest degree is 1, and $H$ has $s \ge 1$ separate edges. If $s \ge 2$, then two of them give $m_2(H) \ge \frac{2-1}{4-2} = \frac12 \ge \frac{s}{v(H)}$. If $s = 1$, then $m_2(H) = 0 < \frac{1}{v(H)}$. So the answer is: exactly the graphs with one edge.
:::

::: solution exr:hcon-progression-degrees
1. Let $D = \big\lfloor \frac{n-1}{k-1} \big\rfloor$ be the largest possible $d$. For each $d \le D$ there are $n - (k-1)d$ progressions. By $(k-1) D \le n - 1$ we have
$$ e(\mathcal{P}) = \sum_{d=1}^{D} \big( n - (k-1) d \big) = D \Big( n - \frac{(k-1)(D+1)}{2} \Big) \ge \frac{D (n - k + 2)}{2} . $$
Also $D \ge \frac{n - 1 - (k-2)}{k-1} = \frac{n - (k-1)}{k-1}$. By $k - 1 \le \frac n4$ both $n - (k-1)$ and $n - k + 2$ are at least $\frac34 n$. So $e(\mathcal{P}) \ge \frac{9 n^2}{32 (k-1)} \ge \frac{n^2}{4(k-1)}$.
2. A number can be the first, the second, ... or the $k$-th term. For each place there are at most $D$ choices of $d$. So $\Delta_1 \le k D \le \frac{k}{k-1} n \le 2n$. If a progression contains two given numbers, then the places of these two numbers determine it, and there are $\binom k2$ pairs of places. So $\Delta_2 \le \binom k2$, and by @eq:hcon-delta-falls the same bound holds for $\ell \ge 2$.
3. We have $r \ge 1$ and $\frac{e(\mathcal{P})}{r} \ge \frac{n^2}{4(k-1)} \cdot \frac{8(k-1)}{n} = 2n$. This is the condition for $\ell = 1$. For $\ell \ge 2$ we have $\frac bn \ge k^2 n^{-1/(k-1)}$ and $\ell - 1 \le k - 1$. So
$$ \Big( \frac bn \Big)^{\ell - 1} \frac{e(\mathcal{P})}{r} \ge 2 k^{2(\ell - 1)}\, n^{1 - (\ell-1)/(k-1)} \ge 2 k^2 \ge \binom k2 \ge \Delta_\ell(\mathcal{P}) . $$
:::

::: solution exr:hcon-count-containers
Let $m = m_2(H)$. By @cor:hcon-number there are at most $\exp \big( C' n^{2 - 1/m} \log n \big)$ containers. For $n \ge 2$ we have $\binom n2 \ge \frac{n^2}{4}$. So the union bound gives at most
$$ \exp \Big( C' n^{2 - 1/m} \log n - \frac{\varepsilon^2}{80}\, p n^2 \Big) . $$
This tends to 0 if $p \ge C n^{-1/m} \log n$ with $C = 160\, C'/\varepsilon^2$. So the short proof works for these $p$. The theorem is better by the factor $\log n$. The factor $p^{\lvert S \rvert}$ in @lem:hcon-union pays for the logarithm.
:::

::: solution exr:hcon-two-uniform
1. We have $e = \frac{dN}{2}$, $\Delta_1 = d$ and $\Delta_2 = 1$. The condition for $\ell = 1$ is $r \le \frac N2$, so $r = \lfloor \frac N2 \rfloor$. The condition for $\ell = 2$ is $1 \le \frac bN \cdot \frac{dN}{2r}$, that is, $b \ge \frac{2r}{d}$. So $b = \lceil \frac{2r}{d} \rceil$, which is about $\frac Nd$. The lemma gives fingerprints with at most $b$ elements and containers with at most $N - 2^{-6} \lfloor \frac N2 \rfloor$ elements.
2. Let $\lvert A \rvert > \frac34 N$. By part 1 of @exr:hcon-regular the average degree of $G[A]$ is at least $d \big( 2 - \frac{N}{\lvert A \rvert} \big) > \frac23 d$. So each answer "yes" removes more than $\frac23 d$ vertices. Before the last answer "yes" fewer than $\frac N4$ vertices were removed. So $(\lvert S \rvert - 1) \cdot \frac23 d \le \frac N4$, and $\lvert S \rvert \le \frac{3N}{8d} + 1$. The container $S \cup A$ has at most $\frac34 N + \frac{3N}{8d} + 1$ elements. The bounds for $S$ have the same order in both parts, but this container is much smaller.
3. @alg:hcon-graph-container excludes the neighbors of a chosen vertex at once. The first round of the lemma only puts them on a list. They stay in $V$, and they can still be asked about. They are excluded in the second round. The list can contain a vertex many times. So the lemma needs the rule of the full sets, and part (c) of the proof of @lem:hcon-round counts what this rule deletes. This part has no counterpart in @sec:hcon-graphs.
:::

::: solution exr:hcon-k2t
As in the proof of @thm:hcon-c4-free it is enough to show $g(m) \le e^{c \sqrt m}$ for all large $m$. For the other $m$ we use $g(m) \le 2^m$. For $d \le \sqrt m / \log(m+1)$ there are at most $e^{\sqrt m}$ sets $I$ with $d$ elements. So let $d$ be larger than this.

1. If $t$ members of $I$ had a common neighbor $z$ in $F_m$, then $z$ and $u_{m+1}$ would be joined to all of them. This is a $K_{2,t}$. If two vertices of $F_m$ had $t$ common neighbors, this would be a $K_{2,t}$ too. More than two vertices have no more common neighbors than two of them.
2. Each vertex of $F_m$ has at least $D$ neighbors, so the choice is possible. We have $\frac{Du}{2m} \ge t$, so $w \ge t$. The sum of the numbers $\lvert U_z \rvert$ is $Du$. The rests have fewer than $mw \le \frac{Du}{2}$ elements together. So the blocks have at least $\frac{Du}{2}$ elements together, and there are at least $\frac{Du}{2w}$ of them.
3. The blocks of one $z$ are disjoint. A set of $t$ vertices in blocks of two different $z$ would give a $K_{2,t}$. So each edge lies in exactly one block, and
$$ e(\mathcal{H}) \ge \frac{Du}{2w} \binom wt = \frac{Du}{2t} \binom{w-1}{t-1} . $$
A vertex $x$ lies in at most $D$ blocks, one for each chosen neighbor. In each of them it lies in $\binom{w-1}{t-1}$ edges. Let $\ell \ge 2$. By part 1 a set of $\ell$ vertices lies in at most $t - 1$ blocks, and in each of them it lies in $\binom{w-\ell}{t-\ell}$ edges.
4. Put $r = \lfloor \frac{u}{2t} \rfloor$. It is positive, since $\frac mD \ge 1$. Then $e(\mathcal{H})/r \ge D \binom{w-1}{t-1}$, and the condition for $\ell = 1$ holds. For $\ell \ge 2$ we have
$$ \binom{w - \ell}{t - \ell} \Big/ \binom{w-1}{t-1} = \prod_{i=1}^{\ell-1} \frac{t - i}{w - i} \le \Big( \frac tw \Big)^{\ell-1} . $$
So it is enough that $\frac{t-1}{D} \big( \frac tw \big)^{\ell - 1} \le \big( \frac bu \big)^{\ell-1}$ for $2 \le \ell \le t$. For large $m$ we have $D \ge t - 1$. Then the condition for $\ell = t$ is the strongest one, and we take
$$ b = \Big\lceil \frac{tu}{w} \Big( \frac{t-1}{D} \Big)^{1/(t-1)} \Big\rceil . $$
By $w \ge \frac{Du}{4m}$ we get $b \le 1 + c_1 m D^{-1 - 1/(t-1)}$ with a constant $c_1$. For large $m$ we have $D \ge \frac{\sqrt m}{2 \log(m+1)}$. So
$$ b \le 1 + 4 c_1 m^{1/2 - 1/(2t-2)} \log^2(m+1) . $$
By part 1 the set $I \cap U$ is independent in $\mathcal{H}$. The lemma replaces $U$ by a container, and at least $2^{-t(t+1)} r \ge 2^{-t(t+1)} \frac{u}{4t}$ vertices are removed. So $\lvert U \rvert$ falls by a constant factor in each step, and there are at most $c_2 \log(m+1)$ steps. Each fingerprint has at most $(t-1) b$ elements. So all together have at most $m^{1/2 - \gamma}$ elements for large $m$, for example with $\gamma = \frac{1}{4t}$.
5. We begin with $U = V(F_m)$. For large $m$ it has at least $2tm/D$ vertices. The hypergraph of each step is determined by $U$, if we fix the choices in part 2. So the last set $U$ is determined by the sequence of the fingerprints. We write this sequence as one word, with a new letter $\ast$ at the end of each fingerprint. It has at most $m^{1/2 - \gamma} + c_2 \log(m+1)$ letters from an alphabet of $m + 1$ letters. So there are at most $e^{\sqrt m}$ sequences for large $m$.

The set $I$ is a subset of the last $U$, which has fewer than $R = 2tm/D$ elements. If $d > R$, there is no such $I$. If not, then by $D \ge \frac d2$ there are at most
$$ \binom{\lfloor R \rfloor}{d} \le \Big( \frac{eR}{d} \Big)^d \le \Big( \frac{4etm}{d^2} \Big)^d \le \exp \Big( \frac 2e \sqrt{4etm} \Big) $$
choices of $I$ for each sequence. We take the sum over the at most $c_0 \sqrt m$ values of $d$. So $g(m) \le e^{c \sqrt m}$, and @eq:hcon-c4-product finishes the proof.
:::

::: solution exr:hcon-random-progressions
1. Let $d \le \frac{\eta n}{4M}$. A number $x$ with $(M-1) d < x \le n - (M-1) d$ lies in exactly $M$ of the progressions $Q$. At most $2(M-1) d \le \frac{\eta n}{2}$ members of $A$ are not of this kind. So $\sum_Q \lvert A \cap Q \rvert \ge \frac{\eta n}{2} M$. There are at most $n$ progressions $Q$. Those with fewer than $\frac \eta4 M$ members of $A$ give at most $\frac{\eta n}{4} M$ to the sum. So the others give at least $\frac{\eta n}{4} M$, and each of them gives at most $M$.
2. For $n \ge 4M/\eta$ there are at least $\frac{\eta n}{8M}$ values of $d$. So we have at least $\frac{\eta n}{8M} \cdot \frac{\eta n}{4}$ progressions $Q$ with at least $\frac \eta4 M$ members of $A$. Each of them looks like $[M]$, so it contains a progression with three terms in $A$. A given progression with three terms lies in at most $M^2$ of the $Q$: the places of its first two terms in $Q$ determine $Q$. So $A$ contains at least $\frac{\eta^2 n^2}{32 M^3}$ progressions with three terms.
3. A number $v$ is the middle term of at most $\frac n2$ progressions, and the first or the last term of at most $\frac n2$. So $\Delta_1 \le n$. Two numbers lie in at most 3 progressions, one for each pair of places, and $\Delta_3 \le 1$. We use @cor:hcon-iterate with $k = 3$, $N = n$ and
$$ E = c n^2 , \qquad r = \lfloor c n \rfloor , \qquad b = \lceil \sqrt n\, \rceil , $$
for $n \ge \max(9, \frac1c)$. Then $\frac Er \ge n$. The conditions are $n \le n$, $3 \le b$ and $1 \le \frac{b^2}{n}$, and they hold. So each set $I \subseteq [n]$ without a progression with three terms has a subset $S$ with $I \subseteq f(S)$, where $f(S)$ contains fewer than $c n^2$ progressions. By part 2 we have $\lvert f(S) \rvert < \eta n = \frac \delta4 n$ for $n \ge 4M/\eta$. With $b \le 2 \sqrt n$ and $r \ge \frac{cn}{2}$ we get
$$ \lvert S \rvert \le 2^{12} \cdot 2 \cdot \frac{bn}{r} \le K \sqrt n , \qquad K = \frac{2^{15}}{c} . $$
4. We use @lem:hcon-union with $V = [n]$, $\alpha = 0$ and $\varepsilon = \delta$. The family $\mathcal{I}$ consists of the sets without a progression with three terms. Let $C = 400 K/\delta^3$. For $p \ge C n^{-1/2}$ we have $\frac{\delta^3}{400}\, p n \ge K \sqrt n \ge \lvert S \rvert$. So the probability that $V_p$ contains a set in $\mathcal{I}$ with at least $\delta p n$ members is at most $e^{-\delta^2 p n/40}$. This tends to 0, since $p n \ge C \sqrt n$.
:::

::: solution exr:hcon-two-colors
1. Let $n \ge 6$. Take six points in $[n]$ such that no pair of them is in $D$. Give a pair the color 1 if it is in $W_1$, and the color 2 if not. Then it is in $W_2$. There is a triangle of one color, so the six points contain a triangle of $W_1$ or of $W_2$. Each triangle lies in $\binom{n-3}{3}$ sets with six points, and each pair in $\binom{n-2}{4}$. So
$$ \binom n6 \le 2 \varepsilon n^3 \binom{n-3}{3} + \lvert D \rvert \binom{n-2}{4} . $$
We divide by $\binom{n-2}{4}$ and get
$$ \lvert D \rvert \ge \frac{n(n-1)}{30} - \frac{8 \varepsilon n^3}{n-2} = \Big( \frac{1}{30} - \frac{8}{1000} + o(1) \Big) n^2 . $$
Since $\frac{1}{30} - \frac{8}{1000} > 0.025 > \frac{1}{60}$, the claim holds for large $n$.
2. Let $G_1$ and $G_2$ be the graphs of the two colors, and let $S_i$ be the fingerprint of $G_i$. Then $S_1 \cup S_2 \subseteq G(n, p)$. Each edge of $G(n, p)$ lies in $f(S_1)$ or in $f(S_2)$. So no pair in $D$ is an edge of $G(n, p)$. By part 1 we have $\lvert D \rvert \ge \frac{n^2}{60}$ for large $n$.
3. The set $D$ and the set $T = S_1 \cup S_2$ are disjoint. So for given $S_1$ and $S_2$ the probability of the two events in part 2 is $p^{\lvert T \rvert} (1 - p)^{\lvert D \rvert} \le p^{\lvert T \rvert} e^{-p n^2/60}$. A set $T$ with $s$ elements is the union of at most $3^s$ pairs $(S_1, S_2)$, since each element is in $S_1$ only, in $S_2$ only, or in both. We have $s \le 2 K n^{3/2}$. The sum over all pairs is the bound in the exercise.

Let $N = \binom n2$ and $\mu = \frac{1}{2000}$, and let $q = 3 \mu p N$. We choose $C = 6000 K$. For $n \ge 2$ we have $N \ge \frac{n^2}{4}$, so $q \ge \frac{3}{8000}\, C n^{3/2} \ge 2 K n^{3/2}$. As in the proof of @lem:hcon-union
$$ \sum_{s \le q} \binom Ns (3p)^s \le \sum_{s \le q} \frac{(3pN)^s}{s!} \le \mu^{-q} e^q = \exp \big( \mu ( 1 + \log 2000 ) \cdot 3 p N \big) . $$
Here $\log 2000 < 7.7$ and $3N \le \frac32 n^2$, so the exponent is at most $0.0066\, p n^2$. Since $\frac{1}{60} > 0.0166$, the probability is at most $e^{-0.01 p n^2}$. This tends to 0, because $p n^2 \ge C n^{3/2}$.
:::

::: solution exr:hcon-explicit
1. We have $\Delta_1 \le n$ and $\Delta_2 = \Delta_3 = 1$, and $\frac Er \ge n$. Also $\frac bN \ge \frac{2 b}{n^2} \ge 2 n^{-1/2}$. So $\frac bN \cdot n \ge 2 \sqrt n \ge 1$ and $\big( \frac bN \big)^2 n \ge 4 \ge 1$, and @eq:hcon-iterate-condition holds. For large $n$ we have $b \le 2 n^{3/2}$, $r \ge \frac12 \varepsilon' n^2$ and $N \le \frac12 n^2$. So
$$ \lvert S \rvert \le 2^{12} \cdot 2 \cdot \frac{bN}{r} \le 2^{13} \cdot \frac{2 n^{3/2}}{\varepsilon'} = \frac{100 \cdot 2^{14}}{\varepsilon}\, n^{3/2} . $$
2. Let the container have $m$ edges. It has fewer than $\varepsilon' n^3$ triangles. By @lem:tstb-far with $D = 0$ we have $m < \frac{n^2}{4} + 6 \varepsilon' n^2 = \frac{n^2}{4} + 0.06\, \varepsilon n^2$. On the other side
$$ \Big( \frac12 + \frac \varepsilon4 \Big) N = \frac{n^2}{4} + 0.125\, \varepsilon n^2 - \frac n4 - \frac{\varepsilon n}{8} . $$
So it is enough that $0.065\, \varepsilon n \ge \frac14 + \frac \varepsilon8$. For $n \ge 6/\varepsilon$ the left side is at least $0.39$, and the right side is at most $0.375$.
3. The random graph must contain $S$, and this has the probability $p^s$. It must also have at least $\big( \frac12 + \varepsilon \big) p N - s \ge \big( \frac12 + \frac{3 \varepsilon}{4} \big) p N$ edges in $f(S) \setminus S$. These two events are independent. The second step in the proof of @lem:hcon-union, with $\alpha = \frac12$, bounds the probability of the second event by $e^{-\varepsilon^2 p N/20}$.
4. We have $N \ge \frac{n^2}{4}$ for $n \ge 2$, so
$$ \lambda p N \ge \frac{\varepsilon^3}{1600}\, C n^{3/2} = \frac{3 \cdot 10^9}{1600\, \varepsilon}\, n^{3/2} = \frac{1\,875\,000}{\varepsilon}\, n^{3/2} \ge \frac{1\,638\,400}{\varepsilon}\, n^{3/2} = q . $$
Let $q' = \lambda p N$. For $s \le q'$ we have $\binom Ns p^s \le \frac{(pN)^s}{s!} = \lambda^{-s} \frac{q'^s}{s!} \le \lambda^{-q'} \frac{q'^s}{s!}$. The sum over all $s$ is at most $\lambda^{-q'} e^{q'}$.
5. By part 4 each fingerprint has at most $\lambda p N \le \frac \varepsilon4 p N$ edges, so part 3 holds for it. The sum of the $P_S$ over all fingerprints is at most
$$ e^{-\varepsilon^2 p N/20} \Big( \frac e\lambda \Big)^{\lambda p N} \le e^{-\varepsilon^2 p N/40} , $$
because $\lambda \big( 1 + \log \frac1\lambda \big) \le \frac{\varepsilon^2}{40}$, as in the proof of @lem:hcon-union. Since $p N \ge \frac C4 n^{3/2}$, this tends to 0.
:::

::: solution exr:hcon-count-sum-free
1. The program in @sec:hcon-computing gives these values.

| $n$ | $s(n)$ | $n$ | $s(n)$ | $n$ | $s(n)$ | $n$ | $s(n)$ | $n$ | $s(n)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 5 | 16 | 10 | 151 | 15 | 1400 | 20 | 9583 |
| 1 | 2 | 6 | 24 | 11 | 253 | 16 | 1954 | 21 | $15\,456$ |
| 2 | 3 | 7 | 42 | 12 | 369 | 17 | 3139 | 22 | $20\,982$ |
| 3 | 6 | 8 | 61 | 13 | 607 | 18 | 4398 | 23 | $32\,816$ |
| 4 | 9 | 9 | 108 | 14 | 847 | 19 | 6976 | 24 | $45\,417$ |

2. For even $n$ the quotient grows from 1 for $n = 0$ to $4.72$ for $n = 10$ and to $11.09$ for $n = 24$. For odd $n$ it grows from $1.41$ for $n = 1$ to $5.59$ for $n = 11$ and to $11.33$ for $n = 23$. For each odd $n$ from 13 to 23 the quotient is larger than the quotients for $n - 1$ and $n + 1$. So the two cases should be looked at separately. The table does not show that the quotient is bounded. This is the theorem of Green and Sapozhenko.
3. The number $s(n) - s(n-1)$ counts the sum-free subsets of $[n]$ that contain $n$. Let $n$ be odd. Each set of odd numbers that contains $n$ is one of them. There are $\frac{n-1}{2} = \lfloor \frac n2 \rfloor$ smaller odd numbers, so there are $2^{\lfloor n/2 \rfloor}$ such sets.
:::

::: solution exr:hcon-lean-path
The vertices of `SimpleGraph.pathGraph 5` are the members of `Fin 5`, and two vertices are adjacent when one follows the other. A set of vertices is independent if and only if it has no $i$ and $j$ with $i + 1 = j$. This is the second theorem. The first theorem counts the sets with this property among the $2^5 = 32$ subsets with `decide +kernel`. The last theorem joins the two.

```lean
/-- The check of the 32 subsets of the vertices. -/
theorem path_count :
    (Finset.univ.filter fun s : Finset (Fin 5) =>
      ∀ i ∈ s, ∀ j ∈ s, i.val + 1 ≠ j.val).card = 13 := by
  decide +kernel

/-- Independence in the path means that no two members follow each other. -/
theorem indep_iff (s : Finset (Fin 5)) :
    (SimpleGraph.pathGraph 5).IsIndepSet (s : Set (Fin 5)) ↔
      ∀ i ∈ s, ∀ j ∈ s, i.val + 1 ≠ j.val := by
  constructor
  · intro h i hi j hj hij
    have hne : i ≠ j := by
      rintro rfl
      omega
    exact h (Finset.mem_coe.2 hi) (Finset.mem_coe.2 hj) hne
      (SimpleGraph.pathGraph_adj.2 (Or.inl hij))
  · intro h i hi j hj _ hadj
    rcases SimpleGraph.pathGraph_adj.1 hadj with hij | hij
    · exact h i (Finset.mem_coe.1 hi) j (Finset.mem_coe.1 hj) hij
    · exact h j (Finset.mem_coe.1 hj) i (Finset.mem_coe.1 hi) hij

/-- The path with 5 vertices has exactly 13 independent sets. -/
theorem path_independent_sets :
    {s : Finset (Fin 5) |
      (SimpleGraph.pathGraph 5).IsIndepSet (s : Set (Fin 5))}.ncard = 13 := by
  simp only [indep_iff]
  rw [← path_count, ← Set.ncard_coe_finset]
  congr 1
  ext s
  simp
```
:::
