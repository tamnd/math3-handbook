---
title: The probabilistic method
---

Probability can prove that an object exists without building it. Choose an object at random. If it has the property you want with a positive probability, then some object has the property. This is the **probabilistic method**, which P. Erdős made into a central tool of combinatorics. Its simplest form needs only linearity of expectation.

## Two principles

::: proposition prop:dp-first-moment (Two principles of the method)
Let $X$ be a random variable on a finite space.

1. Some outcome $\omega$ has $X(\omega) \ge \mathbb{E}[X]$, and some outcome has $X(\omega) \le \mathbb{E}[X]$.
2. If $X$ takes values in $\{0, 1, 2, \dots\}$ and $\mathbb{E}[X] < 1$, then $\mathbb{P}(X = 0) > 0$, so some outcome has $X(\omega) = 0$.
:::

::: proof
Part 1: if $X(\omega) < \mathbb{E}[X]$ for every outcome, then $\mathbb{E}[X] = \sum_\omega p(\omega) X(\omega) < \sum_\omega p(\omega) \, \mathbb{E}[X] = \mathbb{E}[X]$, which is impossible. The other half is the same with the inequalities reversed. Part 2: by @prop:dp-markov with $a = 1$, $\mathbb{P}(X \ge 1) \le \mathbb{E}[X] < 1$, and $X \ge 1$ wherever $X \ne 0$.
:::

::: lean prop:dp-first-moment
:::

Part 1 says that a random variable cannot always lie below its average. Part 2 says that if the expected number of bad events is less than 1, then with a positive probability none of them happens.

## A large cut

::: definition def:dp-cut (Cut)
Let $G$ be a graph with the vertex set $V$. For a subset $S \subseteq V$, the **cut** $(S, V \setminus S)$ is the set of the edges with one end in $S$ and one end in $V \setminus S$. Its size is the number of these edges.
:::

::: lean def:dp-cut
:::

How large a cut must a graph have? A bipartite graph has a cut that contains all its edges. The complete graph $K_3$ has no cut with more than 2 of its 3 edges. A random set $S$ gives a general bound.

::: proposition prop:large-cut (Every graph has a large cut)
Every graph with $m$ edges has a cut with at least $m/2$ edges.
:::

::: proof
Put each vertex into $S$ with the probability $1/2$, independently: the space is the uniform space on all subsets $S \subseteq V$. Let $X$ be the size of the cut $(S, V \setminus S)$. For an edge $uv$, let $A_{uv}$ be the event that $u$ and $v$ lie on different sides. Of the four equally likely choices of the sides of $u$ and $v$, two separate them, so $\mathbb{P}(A_{uv}) = 1/2$. Now $X$ counts the events $A_{uv}$ that happen, so $\mathbb{E}[X] = m/2$ by @eq:dp-count-mean. By part 1 of @prop:dp-first-moment some set $S$ has $X \ge m/2$.
:::

::: lean prop:large-cut
:::

@fig:large-cut shows a random cut of the Petersen graph. The proof gives no rule for finding $S$, but the expectation helps with that too. If you run `RandomCut` in `examples/D1/simulate` a few times, half of the edges is a typical result, and a few tries find a cut at least that large. @exr:dp-cut-greedy gives a method that finds such a cut with no randomness at all.

::: figure fig:large-cut {fig=d1-large-cut width=0.95}
A random cut of the Petersen graph, which has 15 edges. (a) A fair coin put each vertex on the light side or the dark side; the 9 thick edges join the two sides. (b) The distribution of the cut size over all $2^{10}$ choices of the sides. Its mean is $15/2$, marked by the dashed line, so some cut has at least 8 edges. The largest cut has 12 edges.
:::

## Graphs with no large clique and no large independent set

A clique of size $k$ in a graph is a set of $k$ pairwise adjacent vertices. An independent set of size $k$ is a set of $k$ vertices with no edge between them. Ramsey's theorem of Chapter 14 says that every graph with enough vertices has one of the two. How many vertices are enough? Erdős showed in 1947 that the answer grows exponentially in $k$. His argument is the first application of the probabilistic method.

::: proposition prop:dp-random-graph (A graph with neither)
Let $k \ge 3$ and $n \le 2^{k/2}$. Then there is a graph on $n$ vertices with no clique of size $k$ and no independent set of size $k$.
:::

::: proof
Take the vertices $1, \dots, n$, and let each of the $\binom{n}{2}$ pairs be an edge with the probability $1/2$, independently. So each of the $2^{\binom{n}{2}}$ graphs on these vertices has the same weight. For a set $K$ of $k$ vertices, let $A_K$ be the event that $K$ is a clique or an independent set. The $\binom{k}{2}$ pairs inside $K$ must be all edges or all non-edges, so $\mathbb{P}(A_K) = 2 \cdot 2^{-\binom{k}{2}}$.

Let $X$ count the events $A_K$ that happen. By @eq:dp-count-mean,
$$ \mathbb{E}[X] = \binom{n}{k} 2^{1 - \binom{k}{2}} < \frac{n^k}{k!} \cdot 2^{1 - k(k-1)/2} \le \frac{2^{k^2/2}}{k!} \cdot 2^{1 - k^2/2 + k/2} = \frac{2^{1 + k/2}}{k!} . $$
Here we used $\binom{n}{k} \le n^k / k!$ and $n^k \le 2^{k^2/2}$. For $k \ge 3$ the right side is less than 1, since $k! \ge 2^{1 + k/2}$ holds for $k = 3$ and the left side grows faster. By part 2 of @prop:dp-first-moment some graph has $X = 0$.
:::

::: lean prop:dp-random-graph
:::

In the language of Chapter 14 this proves $R(k, k) > 2^{k/2}$, which is @thm:erdos-lower-bound. For $k = 20$ it gives a graph on 1024 vertices with no clique and no independent set of size 20. Nobody knows how to construct such a graph for large $k$: the best explicit constructions are far weaker than the random one.

::: remark rem:dp-method-limits (What the method gives)
The method proves existence, and often it gives more: in @prop:large-cut a random set is good with a probability that is not small, so a few random tries find one. In @prop:dp-random-graph the expectation is much less than 1 for large $k$, so almost every graph works. Yet to check a given graph of 1024 vertices for cliques of size 20, you would have to look at about $\binom{1024}{20}$ sets.
:::

::: check chk:dp-method
1. What does @prop:large-cut give for the complete graph $K_4$? Find a cut of $K_4$ of that size.
2. In the proof of @prop:dp-random-graph with $k = 4$ and $n = 4$, compute $\mathbb{E}[X]$.
3. A random variable with integer values has the mean $2.5$. Show that it takes a value of at least 3 at some outcome.
:::
