---
title: Exercises
---

::: exercise exr:dbc-table {level=1}
A table of 0s and 1s has 12 rows and 9 columns. Each row holds three 1s, and for each two columns there is exactly one row with a 1 in both. (a) Show that each column holds four 1s. (b) Write such a table, with the 12 lines of @ex:dbc-grid as its rows.
:::

::: exercise exr:dbc-sum-sizes {level=1}
(a) Count the pairs $(A, i)$ with $A \subseteq \{1, \dots, n\}$ and $i \in A$ in two ways, and show that $\sum_{A} \lvert A \rvert = n \, 2^{n-1}$, where the sum runs over all subsets $A$. (b) In the same way, show that $\sum_{A} \binom{\lvert A \rvert}{2} = \binom{n}{2} 2^{n-2}$ for $n \ge 2$. Check both for $n = 3$.
:::

::: exercise exr:dbc-k33 {level=1}
(a) Check @eq:dbc-cherries for the complete bipartite graph $K_{3,3}$: count its cherries by middles and by ends. (b) In the Petersen graph of @fig:dbc-no-c4, show that two vertices that are not adjacent have exactly one common neighbour. Use the count of the figure: 30 cherries, 30 pairs that are not adjacent, and at most one cherry for each pair.
:::

::: exercise exr:dbc-triangles {level=1}
(a) Let $T$ be the number of triangles of a graph. Show that $3T$ is the sum, over the edges $uv$, of the number of common neighbours of $u$ and $v$. (b) Compute both sides for the complete graph $K_4$ and for the graph of @fig:dbc-cherries.
:::

::: exercise exr:dbc-judges-small {level=1}
Three judges rate four contestants, as in @prop:dbc-judges. (a) Show that some two judges agree on at least two contestants. (b) Find a table in which no two judges agree on more than two contestants.
:::

::: exercise exr:dbc-chains-between {level=1}
(a) How many maximal chains of subsets of $\{1, \dots, 5\}$ pass through both $\{1\}$ and $\{1, 2, 3\}$? (b) Let $A \subseteq B \subseteq \{1, \dots, n\}$. Show that the maximal chains through both $A$ and $B$ number $\lvert A \rvert! \, (\lvert B \rvert - \lvert A \rvert)! \, (n - \lvert B \rvert)!$.
:::

::: exercise exr:dbc-cycles-four {level=1}
Check @ex:dbc-cycles for $n = 4$. Sort the 24 permutations of $\{1, 2, 3, 4\}$ by the numbers of their cycles, and show that the cycles number $24 \bigl( 1 + \frac12 + \frac13 + \frac14 \bigr) = 50$ in all.
:::

::: exercise exr:dbc-second-moment {level=2}
Let $n \ge 2$. (a) Count the triples $(\sigma, i, j)$, where $i \ne j$ are both fixed points of the permutation $\sigma$, in two ways, and show that $\sum_k k (k - 1) \, p_n(k) = n!$. (b) Deduce that $\sum_k k^2 \, p_n(k) = 2 \cdot n!$, and that the number $X$ of fixed points of a random permutation has the variance $\mathbb{E}[X^2] - \mathbb{E}[X]^2 = 1$.
:::

::: exercise exr:dbc-steiner {level=2}
Suppose that $n$ people form committees of three, so that each two people sit together on exactly one committee. Use @prop:dbc-design to show that $n$ leaves the remainder 1 or 3 when divided by 6. Which examples of this chapter have $n = 7$ and $n = 9$?
:::

::: exercise exr:dbc-inversions {level=2}
An inversion of a permutation $\sigma$ of $\{1, \dots, n\}$ is a pair $i < j$ with $\sigma(i) > \sigma(j)$, as in @sec:ivt-permutations. Show that the average number of inversions over all $n!$ permutations is $n(n - 1)/4$. (Pair each permutation with the one that lists the same values in the opposite order.)
:::

::: exercise exr:dbc-mantel-sharp {level=2}
(a) For odd $n$, show that a graph on $n$ vertices with no triangle has at most $(n^2 - 1)/4$ edges. (b) Find, for every $n$, a graph with no triangle and $\lfloor n^2/4 \rfloor$ edges. (c) Show that in the proof of @ex:dbc-mantel equality for even $n$ forces all degrees to be $n/2$.
:::

::: exercise exr:dbc-ekr-star {level=2}
(a) Show that the star of 1 in @thm:dbc-ekr is an intersecting family with $\binom{n-1}{k-1}$ sets. (b) For $k < n < 2k$, show that the family of all $k$-sets is intersecting, and that it is larger than the star. (c) For $n = 2k$, find an intersecting family of size $\binom{n-1}{k-1}$ that is not a star. (Pair each $k$-set with its complement.)
:::

::: exercise exr:dbc-intersecting-all {level=2}
A family of subsets of $\{1, \dots, n\}$ is intersecting. Show that it has at most $2^{n-1}$ sets, and find an intersecting family with exactly $2^{n-1}$ sets.
:::

::: exercise exr:dbc-tournament {level=2}
A tournament on $n$ players is a complete graph with a direction on each edge: in each pair, one player beats the other. Let $s_v$ be the number of players that $v$ beats. A triple of players is cyclic if each of them beats exactly one of the other two. Show that the number of cyclic triples is
$$ \binom{n}{3} - \sum_{v} \binom{s_v}{2} . $$
(A triple that is not cyclic has exactly one player who beats the other two.)
:::

::: exercise exr:dbc-random-judges {level=2 compute=true}
Take 10000 random tables with $b = 5$ judges and $a = 20$ contestants, where each rating is a pass or a fail with probability $\frac12$. Compute $k$ for each table, with the function `Agreement` of examples/D11/doublecount or a program of your own. Record the least and the average $k$, and compare them with the bound $k \ge 8$ of @prop:dbc-judges. Then build a table with $a = 20$ and $k = 8$ from the columns with exactly two passes.
:::

::: exercise exr:dbc-imo1989 {level=3}
Let $n$ and $k$ be positive integers, and let $S$ be a set of $n$ points in the plane. No three points of $S$ lie on a line, and for each point $P$ of $S$ there are at least $k$ points of $S$ at the same distance from $P$. Prove that $k < \frac12 + \sqrt{2n}$. This is IMO 1989, Problem 3 [@imo1989].
:::

::: exercise exr:dbc-sperner {level=3}
(a) Deduce from @thm:dbc-lym that an antichain of subsets of $\{1, \dots, n\}$ has at most $\binom{n}{\lfloor n/2 \rfloor}$ sets. (b) For even $n$, show that equality forces the antichain to be the family of all sets of size $n/2$. (c) For $n = 3$, find both antichains of size 3 that consist of sets of one size.
:::

::: exercise exr:dbc-balanced {level=3}
Let $x_1, \dots, x_n$ be integers with the sum $s = qn + r$, where $0 \le r < n$. Show that
$$ \sum_{i=1}^{n} \binom{x_i}{2} \ge (n - r) \binom{q}{2} + r \binom{q + 1}{2} , $$
with equality when $n - r$ of the $x_i$ equal $q$ and the other $r$ equal $q + 1$. (If $x_i \ge x_j + 2$, replace $x_i$ by $x_i - 1$ and $x_j$ by $x_j + 1$, and watch the sum.) Use this to check the claim of @ex:dbc-overlap with integers.
:::

::: exercise exr:dbc-bipartite-c4 {level=3}
A bipartite graph has two parts of $n$ vertices each and no cycle of length 4. Show that it has at most $\frac{n}{2} \bigl( 1 + \sqrt{4n - 3} \bigr)$ edges. Check that the incidence graph of the Fano plane, with the 7 points on one side, the 7 lines on the other and an edge for each 1 of @fig:dbc-opening, meets the bound.
:::

::: exercise exr:dbc-max-cyclic {level=3}
Use @exr:dbc-tournament to show that a tournament on $n = 2m + 1$ players has at most $\frac{n (n^2 - 1)}{24}$ cyclic triples. Find a tournament on 5 players with 5 cyclic triples.
:::

::: exercise exr:dbc-unit-distances {level=3}
Let $n$ points lie in the plane. Show that at most $\frac{n}{4} \bigl( 1 + \sqrt{8n - 7} \bigr)$ pairs of them are at distance 1. (Two circles of radius 1 with different centres meet in at most two points.)
:::

::: exercise exr:dbc-kst {level=4 source=kovari1954}
Let $t \ge 2$, and let a graph on $n$ vertices have no copy of $K_{t,t}$: no $t$ vertices have $t$ common neighbours. Show that it has at most
$$ \frac12 (t - 1)^{1/t} \, n^{2 - 1/t} + \frac12 (t - 1) \, n $$
edges. Count the pairs $(v, T)$ where $T$ is a set of $t$ neighbours of $v$.
:::

## Talk about it

- In each proof of this chapter one side of the count was exact and the other was a bound. Pick three proofs, and talk with a friend about which side was which. Could you have guessed from the statement which set to count?
- @thm:dbc-lym and @prop:dbc-fixed-points can both be read as an expectation. Discuss when the words of probability make a double count easier to find, and when they hide it.
- Teach the proof of @prop:dbc-judges to a friend. Start with the table of @fig:dbc-judges, let your friend count the agreements by columns, and then ask how many pairs of judges share them.
- A small project: write a program that searches for a graph on $n$ vertices with no 4-cycle and as many edges as possible, for $n = 5, 6, \dots, 10$. Compare your best graphs with the bound of @prop:dbc-no-c4.
