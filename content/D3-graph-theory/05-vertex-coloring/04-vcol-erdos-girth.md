---
title: Large girth and large chromatic number
---

A graph of large girth looks like a tree near each vertex: the ball of radius $r$ around a vertex is a tree when the girth is more than $2r + 1$. Trees need two colors. In 1959 P. Erdős proved that a graph can look like a tree near every vertex and still need many colors [@erdos1959]. His proof keeps the promise of the notes of D1, Chapter 13. It uses a random graph and only the finite probability of D1, Chapter 15.

::: theorem thm:vcol-erdos-girth (Erdős's theorem on girth and chromatic number) {lean="none: Mathlib has the random graph G(V, p), but not the bounds on short cycles and independent sets in it"}
For all integers $k \ge 1$ and $g \ge 3$, there is a graph with girth more than $g$ and chromatic number more than $k$.
:::

## The random graph

Fix $n$ and a number $p$ with $0 < p < 1$. Let $N = \binom{n}{2}$. The space $\mathcal{G}(n, p)$ consists of all $2^N$ graphs on the vertex set $\{1, \dots, n\}$, and a graph with $m$ edges has the weight
$$ p^m (1 - p)^{N - m} . $$
Think of a coin, thrown once for each pair of vertices, that makes the pair an edge with the probability $p$. By the binomial theorem the weights add up to $(p + (1 - p))^N = 1$, so this is a finite probability space as in D1.

::: lemma lem:vcol-random-pairs (Fixed pairs in a random graph) {lean="none: Mathlib has the random graph G(V, p) and the probability of one graph, but not the probability that all pairs of a set are edges"}
Let $F$ be a set of $f$ pairs of vertices. In $\mathcal{G}(n, p)$, the probability that all pairs of $F$ are edges is $p^f$, and the probability that no pair of $F$ is an edge is $(1 - p)^f$.
:::

::: proof
A graph that contains all pairs of $F$ is $F$ together with a set $E'$ of the other $N - f$ pairs. Its weight is $p^f \cdot p^{\lvert E' \rvert} (1 - p)^{N - f - \lvert E' \rvert}$. The sum over all $E'$ is $p^f (p + 1 - p)^{N - f} = p^f$. The second claim follows in the same way.
:::

## The proof

The idea has two steps. First, a random graph with the right $p$ has few short cycles and no large independent set, with a positive probability. Second, we remove one vertex from each short cycle. This is the [deletion method]{.idx}. @fig:vcol-girth shows the second step on a small example.

::: figure fig:vcol-girth {fig=d3-vcol-girth width=1.0}
The deletion method on a random graph with 14 vertices and $p = 0.2$. (a) The thick edges form the cycles of length 3 and 4, and one hollow vertex on each of them is chosen. (b) Without the hollow vertices, the graph has girth 5.
:::

::: proof
Fix a number $\theta$ with $0 < \theta < 1/g$, and let $p = n^{\theta - 1}$. We take $n$ large, and in each step we say how large it must be.

*Short cycles.* Let $X$ be the number of cycles of length at most $g$ in the random graph. A cycle of length $i$ in $K_n$ is given by a sequence of $i$ distinct vertices, so $K_n$ has at most $n^i$ of them. By @lem:vcol-random-pairs each one is in the random graph with the probability $p^i$. By linearity of expectation (@thm:linearity-expectation-finite, in the form @eq:dp-count-mean),
$$ \mathbb{E}[X] \le \sum_{i=3}^{g} n^i p^i = \sum_{i=3}^{g} n^{\theta i} \le g \, n^{\theta g} . $$
By Markov's inequality (@prop:dp-markov),
$$ \mathbb{P}\left( X \ge \frac{n}{2} \right) \le \frac{2 \, \mathbb{E}[X]}{n} \le 2 g \, n^{\theta g - 1} . $$
Since $\theta g < 1$, the right side tends to 0. So it is less than $1/2$ for large $n$.

*Independent sets.* Let $a = \lceil 3 \ln n / p \rceil$, and let $Y$ be the number of independent sets of size $a$. A set of $a$ vertices is independent when none of its $\binom{a}{2}$ pairs is an edge. With @lem:vcol-random-pairs, $\binom{n}{a} \le n^a$ and $1 - p \le e^{-p}$,
$$ \mathbb{E}[Y] = \binom{n}{a} (1 - p)^{\binom{a}{2}} \le n^a e^{-p a (a - 1)/2} = \left( n \, e^{-p (a - 1)/2} \right)^a . $$
Here $p(a - 1)/2 \ge (3 \ln n - p)/2 \ge \tfrac{3}{2} \ln n - \tfrac{1}{2}$, so the base is at most $e^{1/2} n^{-1/2}$. For $n \ge 3$ the base is less than 1, so $\mathbb{E}[Y] \le e^{1/2} n^{-1/2}$, and this is less than $1/2$ for large $n$. By Markov's inequality, $\mathbb{P}(\alpha \ge a) = \mathbb{P}(Y \ge 1) \le \mathbb{E}[Y] < 1/2$.

*The deletion.* The two bad events have probabilities less than $1/2$ each, so with a positive probability neither happens. Fix a graph $G$ with $X < n/2$ and $\alpha(G) < a$. Remove one vertex from each cycle of length at most $g$. The graph $G'$ that remains has more than $n/2$ vertices and no cycle of length at most $g$. An independent set of $G'$ is independent in $G$, so $\alpha(G') < a$. By @eq:vcol-bounds,
$$ \chi(G') \ge \frac{\lvert V(G') \rvert}{\alpha(G')} > \frac{n/2}{a} \ge \frac{n}{2 (3 n^{1 - \theta} \ln n + 1)} \ge \frac{n^\theta}{8 \ln n} , $$
where the last step holds for $n \ge 3$. The right side tends to infinity, so it is more than $k$ for large $n$. Then $G'$ has girth more than $g$ and $\chi(G') > k$.
:::

For large $n$, most graphs in $\mathcal{G}(n, p)$ give a good $G'$, but the proof does not tell how to build one.

::: remark rem:vcol-local-global (Coloring is not a local property)
In a graph with girth more than $2r + 1$, each ball of radius $r$ is a tree and is 2-colorable. Yet by @thm:vcol-erdos-girth the whole graph may need more than $k$ colors. So no local information decides the chromatic number.
:::

::: check chk:vcol-erdos-girth
1. Where does the proof use $\theta < 1/g$?
2. Why does the proof remove vertices and not edges? What could go wrong with edges?
3. Why are the two events in the proof each made less likely than $1/2$, and not less than 1?
:::
