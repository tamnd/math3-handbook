---
title: The zero-one law
---

Section 9.1 counted the graphs on $n$ vertices in which one pair $(U, V)$ has no witness. Here we count all pairs, and we combine the count with the completeness of the theory of $\mathfrak{R}$. The result is a law about all finite graphs: each first-order property is true in almost all of them or false in almost all of them.

## Counting graphs

A *graph on $\{1, \dots, n\}$* is a graph with this vertex set. Such a graph is a choice of a set of edges among the $\binom{n}{2}$ pairs, so there are $2^{\binom{n}{2}}$ of them. For a sentence $\sigma$ in the language of graphs, let $\mu_n(\sigma)$ be the fraction of the graphs on $\{1, \dots, n\}$ in which $\sigma$ is true. We count labeled graphs: two isomorphic graphs with different edge sets count twice.

The fraction is the probability that $\sigma$ is true when we toss a fair coin for each pair. We use the language of counting, and we need one fact. Cut the pairs into disjoint groups, and for each group $i$ let $S_i$ be a set of choices for the edges inside it. Then the fraction of graphs that follow a choice in $S_i$ in each group $i$ is the product of the fractions of the $S_i$.

::: lemma lem:frai-count (Almost all graphs satisfy an extension axiom)
Let $m \geq 1$ and $n \geq m$. The fraction of graphs on $\{1, \dots, n\}$ that fail some extension axiom for $k$ and $l$ with $k + l = m$ is at most
$$ f(n, m) = \binom{n}{m} \, 2^m \, \big(1 - 2^{-m}\big)^{n - m} , $$
and $f(n, m) \to 0$ as $n \to \infty$.
:::

::: proof
A graph fails such an axiom when it has disjoint sets $U$ and $V$ with $|U \cup V| = m$ and no witness outside $U \cup V$. Fix such $U$ and $V$. For each vertex $z \notin U \cup V$, the $m$ pairs from $z$ to $U \cup V$ form a group, and the groups of different $z$ are disjoint. In each group, one choice out of $2^m$ makes $z$ a witness. By the fact above, the fraction of graphs without a witness is $(1 - 2^{-m})^{n - m}$. There are $\binom{n}{m}$ choices of $U \cup V$ and $2^m$ ways to split it into $U$ and $V$. The fraction of a union of sets of graphs is at most the sum of the fractions, and this gives the bound.

For the limit, let $c = 1 - 2^{-m}$, so $0 < c < 1$. As $\binom{n}{m} 2^m \leq (2n)^m$, we have $f(n, m) \leq (2n)^m c^{n - m}$. The ratio of the values of $n^m c^n$ at $n + 1$ and $n$ is $(1 + 1/n)^m c$, which tends to $c$. So from some $n_0$ on, the ratio is at most $(1 + c)/2 < 1$, and $n^m c^n$ tends to $0$ at least as fast as a geometric sequence.
:::

The bound is useful for small $m$ only. It is below $1$ from $n = 5, 28, 111, 363$ for $m = 1, 2, 3, 4$, and below $0.01$ from $n = 13, 48, 153, 448$. @fig:frai-bound shows it. A program in Section 9.9 tests the axioms in actual graphs.

::: figure fig:frai-bound {fig=f8-frai-bound width=0.85}
The bound $f(n, m)$ of @lem:frai-count for $m = 1, 2, 3, 4$ and $n$ up to $500$, on a scale of logarithms; each curve carries its value of $m$. For $m \geq 2$ the curve rises first, because of the factor $\binom{n}{m}$. Each curve falls to $0$ in the end, because of the factor $(1 - 2^{-m})^{n - m}$. The dotted line is the value $1$.
:::

## The law

::: theorem thm:frai-zero-one (Zero-one law for graphs)
Let $\sigma$ be a sentence in the language of graphs. Then $\mu_n(\sigma)$ tends to $1$ or to $0$ as $n \to \infty$. It tends to $1$ if and only if $\mathfrak{R} \models \sigma$.
:::

::: proof
Let $\mathcal{K}$ be the class of finite graphs, and suppose first that $\mathfrak{R} \models \sigma$. The theory $T_{\mathcal{K}}$ is complete, and it is the theory of $\mathfrak{R}$ by @thm:frai-random-graph and @thm:frai-theory. So $T_{\mathcal{K}} \models \sigma$. By @cor:lsk-compactness-consequence, a finite set $T_0$ of axioms of $T_{\mathcal{K}}$ also gives $\sigma$. The axioms of the first kind hold in each graph. Each extension axiom in $T_0$ follows, for graphs, from the extension axioms of @def:frai-extension-property, since we can add the new vertices one at a time. So there is a number $M$ such that $T_0$ holds in each graph that satisfies those axioms for all $k$ and $l$ with $k + l \leq M$. The axiom for $k = l = 0$ holds in each graph with a vertex. By @lem:frai-count, for $n \geq M$ the fraction of graphs that fail one of these axioms is at most $f(n, 1) + \cdots + f(n, M)$, which tends to $0$. Each other graph satisfies $T_0$, and so it satisfies $\sigma$. So $\mu_n(\sigma) \to 1$.

If $\mathfrak{R} \not\models \sigma$, then $\mathfrak{R} \models \neg \sigma$, so $\mu_n(\neg \sigma) \to 1$ and $\mu_n(\sigma) = 1 - \mu_n(\neg \sigma) \to 0$.
:::

The same statement for a language of relations is the **zero-one law for first-order logic**. It says that for each sentence $\sigma$, the fraction of the structures with universe $\{1, \dots, n\}$ in which $\sigma$ is true tends to $0$ or to $1$. The proof above works for each finite language of relations. The class of all finite structures is a Fraïssé class by free amalgamation, and its limit has extension axioms that hold in almost all finite structures, by the same count.

The law gives a decision procedure for limits of fractions. To find the limit of $\mu_n(\sigma)$, ask whether $\mathfrak{R} \models \sigma$. Since $T_{\mathcal{K}}$ is a complete theory with a list of axioms that a program can write down, a search for a proof of $\sigma$ or of $\neg \sigma$ from $T_{\mathcal{K}}$ ends. For example, the sentence that says that some vertex is joined to all other vertices is false in $\mathfrak{R}$, by the extension axiom for $k = 0$ and $l = 1$. So almost no finite graph has such a vertex.

## What first-order logic cannot say

::: example ex:frai-even (An even number of vertices)
No sentence $\sigma$ in the language of graphs is true in exactly the finite graphs with an even number of vertices. Suppose that such a $\sigma$ exists. Then $\mu_n(\sigma) = 1$ for even $n$ and $\mu_n(\sigma) = 0$ for odd $n$, so $\mu_n(\sigma)$ has no limit. This contradicts @thm:frai-zero-one. A similar argument works for the number of edges. For $n \geq 2$, exactly half of the graphs on $\{1, \dots, n\}$ have an even number of edges, since a change at one fixed pair exchanges the two kinds. So no sentence is true in exactly the finite graphs with an even number of edges, since its fraction would tend to $1/2$.
:::

## Pseudofinite structures

Recall from @def:ulpr-pseudofinite that an infinite structure is pseudofinite if each sentence true in it has a finite model.

::: corollary cor:frai-pseudofinite (The random graph is pseudofinite)
The random graph $\mathfrak{R}$ is pseudofinite.
:::

::: proof
The graph $\mathfrak{R}$ is infinite. Let $\mathfrak{R} \models \sigma$. By @thm:frai-zero-one, $\mu_n(\sigma) > 0$ for all large $n$, so some graph on $\{1, \dots, n\}$ satisfies $\sigma$.
:::

For the Henson graph $\mathfrak{H}_3$ the count does not help. Its age is the class of finite graphs without a triangle, and almost no finite graph is in it. Indeed, cut $\{1, \dots, n\}$ into $\lfloor n/3 \rfloor$ disjoint triples and maybe a rest. Each triple is a triangle in $1/8$ of the graphs. The pairs inside different triples are disjoint groups, so the fraction of graphs without a triangle is at most $(7/8)^{\lfloor n/3 \rfloor}$, which tends to $0$.

The question for $\mathfrak{H}_3$ is the following. Let $\mathcal{K}$ be the class of finite graphs without a triangle. Then $\mathfrak{H}_3$ is pseudofinite if and only if for each $k$ there is a finite graph without a triangle that satisfies each extension axiom of $T_{\mathcal{K}}$ for structures with at most $k$ elements. One direction holds because these axioms, with the axioms of the first kind for $n \leq 3$, are finitely many sentences that are true in $\mathfrak{H}_3$. For the other direction, a sentence true in $\mathfrak{H}_3$ follows from finitely many axioms of $T_{\mathcal{K}}$, by @thm:frai-theory and compactness. The axioms of the first kind for $n \leq 3$ give all the others, since a subgraph of a graph without a triangle has no triangle. The notes at the end of the chapter tell what is known about these finite graphs.

::: check chk:frai-zero-one

1. What is $\mu_3(\sigma)$ for the sentence $\sigma$ that says that there is a triangle?
2. Does $\mu_n(\sigma)$ tend to $0$ or to $1$ for the sentence $\sigma$ that says that there are five vertices without an edge between any two of them?
3. Is the countably infinite graph without edges pseudofinite?

:::
