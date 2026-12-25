---
title: Beyond the first thresholds
---

On a countable vertex set the random graph is almost surely one fixed graph. This section proves that fact and then states the thresholds of perfect matchings and Hamilton cycles.

## The countable random graph

Let $0 < p < 1$. List the pairs of $\mathbb{N} = \{0, 1, 2, \dots\}$ as $e_1, e_2, \dots$. The laws $\nu_n$ of $n$ independent Bernoulli variables with mean $p$ are consistent, so @thm:indep-kolmogorov-extension gives independent variables $X_1, X_2, \dots$ with these laws. The graph $G(\mathbb{N}, p)$ has the edge $e_k$ when $X_k = 1$.

::: definition def:gnp-rado (Extension property and Rado graph)
A countable graph $R$ has the *extension property* when the following holds. For every two disjoint finite sets $U$ and $W$ of vertices there is a vertex $z \notin U \cup W$ that is adjacent to every vertex of $U$ and to no vertex of $W$. A **Rado graph** is a countable graph with the extension property.
:::

::: lean def:gnp-rado
:::

The definition is not empty: @ex:gnp-bit gives a Rado graph, and @prop:gnp-rado shows that a random countable graph is one with probability 1.

::: proposition prop:gnp-rado (The countable random graph) {lean="none: needs `G(ℕ, p)` as a measure and a back-and-forth isomorphism; the proof is long"}
Let $0 < p < 1$.

1. With probability 1, $G(\mathbb{N}, p)$ has the extension property.
2. Any two Rado graphs are isomorphic.

So with probability 1, $G(\mathbb{N}, p)$ is [[graph-isomorphism|isomorphic]] to one fixed graph, for every $p$.
:::

::: proof
1. Fix disjoint finite sets $U$ and $W$ with $a$ and $b$ vertices. For each $z \notin U \cup W$ let $A_z$ be the event that $z$ is adjacent to all of $U$ and to none of $W$. Then $\mathbb{P}(A_z) = p^a (1 - p)^b > 0$. The events $A_z$ for different $z$ depend on disjoint sets of pairs, so they are mutually independent. Their probabilities have an infinite sum, so by @thm:borel-cantelli-second infinitely many of them happen with probability 1, and at least one does. There are countably many pairs $(U, W)$, and a countable union of events of probability 0 has probability 0. So with probability 1 the property holds for all pairs at once.

2. Let $G$ and $H$ be Rado graphs with vertices $g_0, g_1, \dots$ and $h_0, h_1, \dots$. We build bijections $f_k$ from finite sets of vertices of $G$ onto finite sets of vertices of $H$, each extending the one before. Each $f_k$ is such that $x$ and $y$ are adjacent in $G$ exactly when $f_k(x)$ and $f_k(y)$ are adjacent in $H$. Start with the empty map. At an even step let $g$ be the first vertex of $G$ outside the domain of $f_k$. Let $U$ be the images of the domain vertices adjacent to $g$, and $W$ the images of the others. The extension property of $H$ gives $z \notin U \cup W$, so $z$ is outside the image, and $f_{k + 1} = f_k \cup \{(g, z)\}$ keeps the adjacencies. At an odd step do the same from $H$ to $G$ with the inverse map. This is the back and forth method. Every $g_i$ enters the domain and every $h_i$ enters the image, so the union of the maps is an isomorphism.
:::

A Rado graph contains every finite graph as an induced subgraph: add the vertices one at a time, each by the extension property (@exr:gnp-rado-universal).

::: example ex:gnp-bit (The graph of binary digits)
Take the vertices $0, 1, 2, \dots$, and for $i < j$ join $i$ and $j$ when the binary digit of $j$ at the place $2^i$ is 1. Let $U$ and $W$ be disjoint finite sets, and let $M$ be larger than every element of $U \cup W$. Put
$$ z = 2^M + \sum_{u \in U} 2^u . $$
Then $z \ge 2^M > M$, so $z \notin U \cup W$, and each $x \in U \cup W$ is less than $z$. The digit of $z$ at $2^x$ is 1 for $x \in U$ and 0 for $x \in W$. So $z$ is adjacent to all of $U$ and to none of $W$, and this graph is a Rado graph. In @fig:gnp-rado the sets $U = \{0, 1\}$ and $W = \{2\}$ have the witness $z = 3$, the least one, since $3$ has the digits 1, 1 and 0 at the places 1, 2 and 4.
:::

::: figure fig:gnp-rado {fig=d4-gnp-rado width=1}
The extension property. (a) For disjoint finite sets $U$ and $W$ a vertex $z$ outside both is adjacent to all of $U$ and to none of $W$. (b) The graph of binary digits on the vertices 0 to 7, with 12 edges. For $U = \{0, 1\}$ and $W = \{2\}$ the least witness is $z = 3$.
:::

## Perfect matchings and Hamilton cycles

A [[perfect-matching|perfect matching]] needs no isolated vertex, and a [[hamiltonian-cycle|Hamilton cycle]] needs every degree to be at least 2. For both properties this local obstacle is the last one.

::: proposition prop:gnp-hamilton (Matchings and Hamilton cycles, stated) {lean="none: a cited result, stated without proof in the book"}
Let $c$ be a real constant.

1. Let $n$ be even and $p = (\ln n + c)/n$. Then $\mathbb{P}(G(n, p) \text{ has a perfect matching}) \to e^{-e^{-c}}$.
2. Let $p = (\ln n + \ln \ln n + c)/n$. Then $\mathbb{P}(G(n, p) \text{ has a Hamilton cycle}) \to e^{-e^{-c}}$.
:::

Part 1 is due to Erdős and Rényi [@erdosrenyi1966], and part 2 to Komlós and Szemerédi [@komlosszemeredi1983]. In both parts the limit is the limit probability that the least degree is at least 1, or at least 2. For part 2, the mean number of vertices of degree 1 is
$$ n (n - 1) p (1 - p)^{n - 2} = (1 + o(1)) \, n \ln n \, e^{-\ln n - \ln \ln n - c} \to e^{-c} , $$
and the number of isolated vertices has a mean that tends to 0. So the threshold moves by $\ln \ln n / n$ from that of connectivity.

The proofs use the rotations of Pósa [@posa1976]. Take a longest path $P = v_0 v_1 \dots v_k$. If $v_k$ is adjacent to $v_i$ with $i < k - 1$, then $v_0 \dots v_i v_k v_{k - 1} \dots v_{i + 1}$ is another longest path with the new end $v_{i + 1}$. In a random graph the rotations give many ends, and one pair of ends is an edge that closes a cycle. D18 Random Graphs gives the full proof.

::: check chk:gnp-beyond
1. Why are the events $A_z$ in the proof of @prop:gnp-rado mutually independent?
2. In the graph of @ex:gnp-bit, find the witness of $U = \{1\}$ and $W = \{0, 2\}$ that the proof gives with $M = 3$, and the least witness.
3. At $p = (\ln n + c)/n$, what is the limit of the probability of a Hamilton cycle?
:::
