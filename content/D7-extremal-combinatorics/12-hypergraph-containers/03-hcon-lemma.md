---
title: The container lemma
---

## Independent sets and degrees

A triangle in $K_n$ is a set of three edges. So the triangle-free graphs on $[n]$ are the sets of pairs that contain none of certain sets with three elements. We put this into the language of [[uniform-hypergraph|uniform hypergraphs]] (@def:fmm-hypergraph). For $k \ge 1$ a $k$-uniform hypergraph $\mathcal{H}$ has a finite set $V(\mathcal{H})$ of vertices, and its edges are sets of $k$ vertices. We write $e(\mathcal{H})$ for the number of edges. For $k = 2$ it is a graph.

::: definition def:hcon-independent (Independent sets)
Let $\mathcal{H}$ be a hypergraph. An **independent set of a hypergraph** $\mathcal{H}$ is a set $I \subseteq V(\mathcal{H})$ that contains no edge of $\mathcal{H}$ as a subset.
:::

Each subset of an independent set is independent. For a graph this is the usual notion. For $U \subseteq V(\mathcal{H})$ let $\mathcal{H}[U]$ be the hypergraph with the vertex set $U$ and with all edges of $\mathcal{H}$ that lie in $U$. So $U$ is independent if and only if $\mathcal{H}[U]$ has no edge.

::: definition def:hcon-codegree (Maximum codegree)
Let $\mathcal{H}$ be a $k$-uniform hypergraph and $T \subseteq V(\mathcal{H})$. The *degree* $d_{\mathcal{H}}(T)$ is the number of edges of $\mathcal{H}$ that contain $T$. For $1 \le \ell \le k$ the **maximum codegree**
$$ \Delta_\ell(\mathcal{H}) = \max \{ d_{\mathcal{H}}(T) : T \subseteq V(\mathcal{H}), \ \lvert T \rvert = \ell \} $$
is the largest degree of a set with $\ell$ vertices. If there is no such set, we put $\Delta_\ell(\mathcal{H}) = 0$.
:::

So $\Delta_1(\mathcal{H})$ is the largest degree of a vertex. An edge that contains a set also contains all its subsets, so
$$ \Delta_1(\mathcal{H}) \ge \Delta_2(\mathcal{H}) \ge \dots \ge \Delta_k(\mathcal{H}) , $$ {#eq:hcon-delta-falls}
and $\Delta_k(\mathcal{H}) = 1$ if there is an edge. We count the pairs of an edge and a vertex in it. This gives $\sum_v d_{\mathcal{H}}(\{v\}) = k\, e(\mathcal{H})$.

::: example ex:hcon-triangles (The hypergraph of the triangles)
Let $n \ge 3$. The vertices of $\mathcal{T}_n$ are the $N = \binom n2$ pairs in $[n]$, and its edges are the $\binom n3$ sets $\{xy, xz, yz\}$. This is a 3-uniform hypergraph. An independent set of $\mathcal{T}_n$ is the same as the set of edges of a triangle-free graph on $[n]$.

A pair $xy$ lies in one triangle for each other vertex, so $\Delta_1 = n - 2$. Two pairs lie in at most one common triangle: if they share a vertex, the third side is given, and otherwise there is none. So $\Delta_2 = \Delta_3 = 1$.
:::

## Fingerprints and containers

::: definition def:hcon-fingerprint (Fingerprints and containers)
Let $\mathcal{H}$ be a hypergraph with the vertex set $V$. Suppose that to each independent set $I$ of $\mathcal{H}$ a set $S(I) \subseteq I$ is given, and that there is a function $f$ from subsets of $V$ to subsets of $V$ such that $I \subseteq f(S(I))$ for each $I$. Then $S(I)$ is called the **fingerprint of an independent set** $I$, and $f(S(I))$ is called the **container** of $I$.
:::

The function $f$ is the point of the definition: the container depends on the fingerprint and on nothing else. So if all fingerprints have at most $s$ elements, there are at most
$$ \sum_{j=0}^{s} \binom{\lvert V \rvert}{j} \le (\lvert V \rvert + 1)^s $$ {#eq:hcon-number-of-containers}
containers. The bound on the right holds because each set with at most $s$ elements is the set of the members of $V$ in a sequence of length $s$ from $V \cup \{\ast\}$.

There are two useless extremes. We can take $S(I) = I$ and $f(S) = S$. Then the containers are as small as possible, but there are as many as independent sets. Or we can take $S(I) = \emptyset$ and $f(\emptyset) = V$. Then there is one container, but it is too large. We want small fingerprints and containers that are smaller than $V$ by a fixed part. @fig:hcon-fingerprint shows the sets.

::: figure fig:hcon-fingerprint {fig=d7-hcon-fingerprint width=0.85}
An independent set $I$ in the vertex set $V$, with its fingerprint $S$ and its container $f(S)$. The fingerprint is a small part of $I$. The gray part of $V$ is excluded. A second independent set $I'$ (dashed) with the same fingerprint lies in the same container.
:::

## The lemma

::: lemma lem:hcon-container (Hypergraph container lemma)
Let $k \ge 2$, and let $\mathcal{H}$ be a $k$-uniform hypergraph with the vertex set $V$, with $N$ vertices and at least one edge. Let $b$ and $r$ be positive whole numbers such that
$$ \Delta_\ell(\mathcal{H}) \le \Big( \frac bN \Big)^{\ell - 1} \frac{e(\mathcal{H})}{r} \qquad \text{for } \ell = 1, 2, \dots, k . $$ {#eq:hcon-condition}
Let $\delta = 2^{-k(k+1)}$. Then there are fingerprints $S(I)$ and a function $f$ as in @def:hcon-fingerprint with the following properties for each independent set $I$ of $\mathcal{H}$ and $S = S(I)$.

1. $S \subseteq I$ and $\lvert S \rvert \le (k-1) b$.
2. $S \subseteq I \subseteq f(S)$ and $\lvert f(S) \rvert \le N - \delta r$.
3. If $S \subseteq I' \subseteq I$, then $S(I') = S$. So $I'$ has the same container as $I$.
:::

This is the **hypergraph container lemma**, in the form of the survey of Balogh, Morris and Samotij [@baloghmorris2018]. The proof is in @sec:hcon-proof. First we read the statement.

*The number $r$.* By $k e(\mathcal{H}) \le N \Delta_1(\mathcal{H})$ and @eq:hcon-condition for $\ell = 1$ we have $r \le N/k$. The best case is a hypergraph in which all vertices have nearly the same degree. Then $r$ can be near $N/k$, and the lemma excludes a fixed part of all vertices.

*The number $b$.* For $\ell \ge 2$ the condition says that the edges are not too close together. If we choose the elements of a random set $B$ with probability $b/N$ each, then @eq:hcon-condition for $\ell = k$ says that $B$ contains on average at least $r b/N$ edges, since $\Delta_k = 1$. This is the average number of elements in the intersection of $B$ with a set of size $r$. So $b/N$ is the density at which the edges inside a random set become about as many as its elements. We shall meet this density again in @sec:hcon-random-turan.

*Large $b$.* The lemma allows $b > N$. Then it says little about $S$, but it is still true.

*Property 3.* With $I' = S$ it says that the set $S$ is its own fingerprint. So we can find $f(S)$ from $S$: we run the algorithm of the proof with $S$ as the independent set. The property becomes useful when we apply the lemma several times (@cor:hcon-iterate).

::: example ex:hcon-numbers (The numbers for triangles)
Let $n \ge 3$ and take $\mathcal{T}_n$ from @ex:hcon-triangles, with $N = \binom n2$ vertices and $\binom n3 = \frac{n-2}{3} N$ edges. The condition @eq:hcon-condition for $\ell = 1$ is $n - 2 \le \frac{n-2}{3} \cdot \frac Nr$, that is, $r \le \frac N3$. We take $r = \lfloor \frac N3 \rfloor$. Then $e(\mathcal{T}_n)/r \ge n - 2$. The conditions for $\ell = 2$ and $\ell = 3$ hold if
$$ \frac bN (n - 2) \ge 1 \quad \text{and} \quad \Big( \frac bN \Big)^2 (n - 2) \ge 1 . $$
The second one is stronger, since $b/N \le 1$ in the case that interests us. So we take
$$ b = \Big\lceil \frac{N}{\sqrt{n-2}} \Big\rceil . $$
This is about $\frac12 n^{3/2}$. The lemma gives for each triangle-free graph $I$ a fingerprint with at most $2b \approx n^{3/2}$ edges and a container with at most $N - 2^{-12} \lfloor \frac N3 \rfloor$ edges.

The constant is small. For $n = 158$ we have $N = 12\,403$, $r = 4134$ and $b = 994$. Then $2^{-12} r = 1.009\ldots$, so the container has at least two pairs fewer than $K_{158}$. This is the first $n$ for which more than one pair must be excluded. The lemma is a tool for large $n$, and we must use it many times.
:::

::: pitfall pit:hcon-independent-large (The container is not independent)
The container $f(S)$ may contain edges of $\mathcal{H}$, and it usually contains many. The lemma does not say that $f(S)$ has few edges. It says only that $f(S)$ is smaller than $V$. Few edges come from a repeated use of the lemma.
:::

::: check chk:hcon-lemma
1. Let $\mathcal{H}$ be a 3-uniform hypergraph with 7 vertices and one edge. What is the largest $r$ in @eq:hcon-condition, and which $b$ are possible?
2. Which inequality in @eq:hcon-condition says that no vertex lies in too many edges?
3. Why can $f$ not be defined as "the container of $I$", as a function of $I$?
:::
