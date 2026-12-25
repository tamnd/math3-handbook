---
title: Kings and scores
---

A tournament ranks its players, but often no ranking is fair: in a directed cycle of length 3 each player beats one and loses to one. This section asks what the scores can say. A player with the most wins is close to everybody, and the possible lists of scores have a simple test.

## Kings

::: definition def:dig-king (King)
A **king** of a tournament $T$ is a vertex $v$ that reaches every other vertex along a directed path of length at most 2. So for each $w \ne v$, either $v \to w$, or $v \to x \to w$ for some vertex $x$.
:::

::: lean def:dig-king
:::

H. G. Landau studied the pecking order of hens in 1953 [@landau1953]. He noticed that the hen with the most wins is always a king.

::: theorem thm:dig-landau-king (Landau's king theorem)
In every tournament, a vertex of largest score is a king.
:::

::: proof
Let $v$ have the largest score, and let $w \ne v$ be a vertex that $v$ does not beat, so $w \to v$. Suppose that no vertex that $v$ beats beats $w$. Then $w$ beats every vertex that $v$ beats, and it beats $v$ as well. So $s(w) \ge s(v) + 1$, against the choice of $v$. So $v \to x \to w$ for some $x$.
:::

::: lean thm:dig-landau-king
:::

@fig:dig-king shows the paths from a king. A tournament can have many kings: in the directed cycle of length 3 all three vertices are kings. A vertex that beats all others is the only king. If no vertex beats all others, there are at least three kings (@exr:dig-three-kings).

::: figure fig:dig-king {fig=d3-dig-king width=0.62}
A tournament on six vertices. The king $v$ has the largest score, 3. It beats $a$, $b$ and $c$ along the thick arcs, and it reaches $d$ and $e$, which beat $v$, along the dashed paths $v \to a \to d$ and $v \to b \to e$. The other arcs are thin.
:::

## Score sequences

::: definition def:dig-score-sequence (Score sequence)
The **score sequence** of a tournament on $n$ vertices is the list of its scores in increasing order, $s_1 \le s_2 \le \dots \le s_n$.
:::

::: lean def:dig-score-sequence
:::

The scores satisfy a simple necessary condition. Any $k$ vertices play $\binom{k}{2}$ games among themselves, and each of these games gives a point to one of the $k$. So the $k$ smallest scores add up to at least $\binom{k}{2}$. Landau proved that this condition is enough.

::: theorem thm:dig-landau-scores (Landau's theorem on score sequences) {lean="none: Mathlib has no tournaments and no score sequences; the proof is long"}
Integers $0 \le s_1 \le s_2 \le \dots \le s_n$ are the score sequence of a tournament if and only if
$$ \sum_{i=1}^{k} s_i \ge \binom{k}{2} \quad \text{for } k = 1, \dots, n, \quad \text{with equality for } k = n . $$ {#eq:dig-landau}
:::

::: proof
We showed above that the condition is necessary. For the converse, let the $s_i$ satisfy @eq:dig-landau, and take vertices $1, \dots, n$. We look for an orientation of $K_n$ in which vertex $i$ wins exactly $s_i$ games. Build a bipartite graph $H$. Its side $X$ has one vertex for each pair $\{u, v\}$ of the vertices, a game. Its side $Y$ has $s_v$ copies of each vertex $v$. A game $\{u, v\}$ is adjacent to all copies of $u$ and all copies of $v$.

We check Hall's condition (@thm:hall) for $X$. Let $S$ be a set of games, and let $U$ be the set of the vertices that play in them, with $\lvert U \rvert = k$. The neighbours of $S$ are all copies of the vertices of $U$, so
$$ \lvert N(S) \rvert = \sum_{v \in U} s_v \ge s_1 + \dots + s_k \ge \binom{k}{2} \ge \lvert S \rvert . $$
The first inequality holds because $s_1, \dots, s_k$ are the $k$ smallest values, and the last because the games of $S$ are pairs inside $U$. So $H$ has a matching that covers $X$. Both sides have $\binom{n}{2}$ vertices, by the equality for $k = n$, so the matching covers $Y$ as well. Let the winner of each game be the vertex whose copy it is matched to. Then vertex $v$ wins exactly the $s_v$ games matched to its copies.
:::

The test needs only a sort and one pass. The function `Landau` in `examples/D3/digraph` does it, and the test runs it on all tournaments with at most six vertices.

```go file=examples/D3/digraph/digraph.go region=landau
s = slices.Sorted(slices.Values(s))
sum := 0
for k, x := range s {
    sum += x
    if sum < (k+1)*k/2 { // the k+1 smallest scores
        return false
    }
}
n := len(s)
return sum == n*(n-1)/2
```

The condition says that the score sequence lies above the staircase $0, 1, \dots, n - 1$ of the transitive tournament, in the sense of partial sums. @fig:dig-landau shows the four score sequences on four vertices. A tournament is strong exactly when each partial sum with $k < n$ is strictly larger than $\binom{k}{2}$ (@exr:dig-strong-scores).

::: figure fig:dig-landau {fig=d3-dig-landau width=0.9}
The four score sequences of tournaments on four vertices, drawn as columns of heights $s_1, \dots, s_4$. The dashed outline is the staircase $0, 1, 2, 3$ of the transitive tournament. The partial sums of each sequence are at least those of the staircase, and the totals are all 6.
:::

## Cyclic triangles and transitive pieces

The scores also count the directed cycles of length 3, the [cyclic triangles]{.idx}. Three vertices span either a cyclic triangle or a transitive tournament, and a transitive one has exactly one vertex that beats the other two. A vertex $v$ beats both vertices of exactly $\binom{s(v)}{2}$ pairs. So the number of cyclic triangles is
$$ \binom{n}{3} - \sum_{v} \binom{s(v)}{2} . $$ {#eq:dig-cyclic-triangles}
By convexity the sum is smallest when the scores are as equal as possible, so the score sequence decides how far a tournament is from a ranking.

Every tournament on $n$ vertices contains a transitive tournament on $1 + \lfloor \log_2 n \rfloor$ vertices. Indeed, some vertex $v$ has score at least $(n - 1)/2$, the average, so it beats at least $\lfloor n/2 \rfloor$ vertices. Take $v$ and, by induction, a transitive tournament among the vertices that $v$ beats. The bound has the right order. A random tournament, with each game decided by a fair coin, contains on average
$$ \binom{n}{k} \, k! \, 2^{-\binom{k}{2}} < \left(n \, 2^{-(k-1)/2}\right)^{k} $$
transitive tournaments on $k$ vertices. For $k \ge 2 \log_2 n + 2$ this is less than 1, so by the first moment principle (@prop:dp-first-moment) some tournament has none.

::: check chk:dig-kings-scores
1. Is $(0, 2, 2, 2)$ a score sequence? Is $(0, 0, 3, 3)$?
2. Find the kings of the tournament on $\{1, 2, 3, 4\}$ in which 1 beats all others and $2 \to 3 \to 4 \to 2$.
3. Use @eq:dig-cyclic-triangles to count the cyclic triangles of a tournament on five vertices with all scores equal to 2.
:::
