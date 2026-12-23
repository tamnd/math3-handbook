---
title: Complete k-partite hypergraphs
---

The bound of Kővári, Sós and Turán (@thm:tur-kst) says that a graph with a positive density contains $K_{t,t}$ once $n$ is large. Erdős proved the same for hypergraphs in 1964 [@erdos1964a]. This is the step that turns many copies into a blow-up.

::: definition def:esst-complete-partite (Complete k-partite hypergraph)
Let $k \ge 2$. A $k$-uniform hypergraph is [$k$-partite]{.idx} if its vertices can be split into $k$ classes, some of them possibly empty, such that each edge has exactly one vertex in each class. A **complete k-partite hypergraph** has $k$ nonempty disjoint classes $V_1, \dots, V_k$, and its edges are all sets with exactly one vertex in each class. If every class has $t \ge 1$ vertices, we write $K^{(k)}(t)$.
:::

The hypergraph $K^{(k)}(t)$ has $kt$ vertices and $t^k$ edges. For $k = 2$ it is $K_{t,t}$. The hypergraph $K^{(3)}(2)$ has the classes $\{1, 1'\}$, $\{2, 2'\}$, $\{3, 3'\}$ and 8 edges. They are the 8 triangles of the octahedron.

::: pitfall pit:esst-partite (Partite and colorable)
A $k$-partite hypergraph has one vertex of each edge in each class. It is not enough that no edge lies inside a class. Take all triples on 4 vertices. The classes $\{1, 2\}$ and $\{3, 4\}$ have no edge inside. But the hypergraph is not 3-partite: with 3 classes, two of the 4 vertices share a class, and some triple contains both.
:::

::: theorem thm:esst-erdos-partite (Erdős)
Let $k \ge 2$ and $t \ge 1$. There is an $n_0$, which depends on $k$ and $t$, such that every $k$-uniform hypergraph on $n \ge n_0$ vertices with more than $n^{k - 1/t^{k-1}}$ edges contains $K^{(k)}(t)$.
:::

The proof is by induction on $k$. It finds a set $T$ of $t$ vertices whose links have a large common part, and it applies the case $k - 1$ to this common part. @fig:esst-partite shows the step from $k = 3$ to $k = 2$. The *link* of a vertex $x$ is the $(k-1)$-uniform hypergraph of all sets $S$ for which $S \cup \{x\}$ is an edge and $x \notin S$.

::: figure fig:esst-partite {fig=d7-esst-partite width=1}
The step from $k = 3$ to $k = 2$ with $t = 2$. (a) The link of $x$ and (b) the link of $y$ are graphs on the same six vertices. (c) Their common part has a 4-cycle, which is $K_{2,2}$ with the classes $\{1, 2\}$ and $\{4, 5\}$. With the class $\{x, y\}$ it gives the 8 edges of $K^{(3)}(2)$.
:::

::: proof
For $t = 1$ one edge is enough, and the hypergraph has more than $n^{k-1} \ge 1$ edges. So let $t \ge 2$. We use induction on $k$.

*The case $k = 2$.* By @thm:tur-kst with $s = t$, a graph without $K_{t,t}$ has at most $\frac{1}{2} (t-1)^{1/t} n^{2 - 1/t} + \frac{1}{2} (t-1) n$ edges. We have $(t-1)^{1/t} \le t^{1/t} < 2$, since $t < 2^t$. So the first term is $c \, n^{2 - 1/t}$ with a constant $c < 1$. The second term is $o(n^{2 - 1/t})$. So for large $n$ the sum is less than $n^{2 - 1/t}$.

*The step.* Let $k \ge 3$, and suppose that the theorem holds for $k - 1$ with the number $n_0(k - 1, t)$. Let $\mathcal{G}$ have $n$ vertices and $e > n^{k - 1/t^{k-1}}$ edges. For a set $S$ of $k - 1$ vertices let $d(S)$ be the number of edges that contain $S$. Then $\sum_S d(S) = ke$, so the mean of $d(S)$ over all $\binom{n}{k-1}$ sets is
$$ a = \frac{ke}{\binom{n}{k-1}} \ge \frac{k! \, e}{n^{k-1}} > k! \; n^{1 - 1/t^{k-1}} . $$
Count the pairs $(T, S)$ such that $T$ is a set of $t$ vertices and $S \cup \{x\}$ is an edge for each $x \in T$. Each $S$ is in $\binom{d(S)}{t}$ pairs. Let $\varphi(z) = z (z - 1) \cdots (z - t + 1)/t!$ for $z \ge t - 1$, and $\varphi(z) = 0$ for $z < t - 1$. This function is convex on $\mathbb{R}$, and $\varphi(d) = \binom{d}{t}$ for each integer $d \ge 0$. By Jensen's inequality (@thm:jensen) the number of pairs is at least $\binom{n}{k-1} \varphi(a)$. There are $\binom{n}{t} \le n^t/t!$ sets $T$. If $a \ge t$, then $\varphi(a) \ge (a - t + 1)^t/t!$. So some $T$ is in at least
$$ \frac{\binom{n}{k-1} \, \varphi(a)}{\binom{n}{t}} \ge \binom{n}{k-1} \left( \frac{a - t + 1}{n} \right)^t $$ {#eq:esst-link}
pairs. Fix such a $T$, and let $\mathcal{G}_T$ be the $(k-1)$-uniform hypergraph of the sets $S$ in its pairs.

*Large $n$.* Since $t \ge 2$, the number $n^{1 - 1/t^{k-1}}$ tends to infinity. So there is an $n_1$, which depends on $k$ and $t$, such that for $n \ge n_1$
$$ a - t + 1 \ge (k! - 1) \, n^{1 - 1/t^{k-1}} \qquad \text{and} \qquad \binom{n}{k-1} \ge \frac{n^{k-1}}{2 \, (k-1)!} . $$
So $a - t + 1 \ge k! - 1 \ge 5$. Hence $a \ge t$, and the right side of @eq:esst-link is at least
$$ \frac{(k! - 1)^t}{2 \, (k - 1)!} \; n^{k - 1 - 1/t^{k-2}} > n^{(k-1) - 1/t^{k-2}} , $$
because $(k! - 1)^t \ge (k! - 1)^2 > 2 \, (k-1)!$ for $k \ge 3$. Let $n \ge n_0(k, t) = \max(n_1, n_0(k-1, t))$. Then $\mathcal{G}_T$ contains $K^{(k-1)}(t)$ by the induction hypothesis. Its vertices are not in $T$, since an edge $S$ of $\mathcal{G}_T$ contains no vertex of $T$, and each vertex of $K^{(k-1)}(t)$ lies in an edge. So $T$ and the $k - 1$ classes of $K^{(k-1)}(t)$ are $k$ disjoint classes of size $t$. Each set with one vertex in each class is $S \cup \{x\}$ for an edge $S$ of $\mathcal{G}_T$ and an $x \in T$, so it is an edge of $\mathcal{G}$.
:::

::: corollary cor:esst-partite-zero (Partite hypergraphs have Turán density 0)
Let $\mathcal{H}$ be a $k$-partite $k$-uniform hypergraph with at least one edge. Then $\pi(\mathcal{H}) = 0$. For each $\varepsilon > 0$ and $t \ge 1$, every $k$-uniform hypergraph on $n$ vertices with at least $\varepsilon n^k$ edges contains $K^{(k)}(t)$ when $n$ is large enough in terms of $k$, $t$ and $\varepsilon$.
:::

::: proof
Since $n^{-1/t^{k-1}} \to 0$, we have $\varepsilon n^k > n^{k - 1/t^{k-1}}$ for large $n$. This gives the second claim. Now $\mathcal{H}$ is contained in $K^{(k)}(t)$ with $t = v(\mathcal{H})$, since each class of $\mathcal{H}$ has at most $t$ vertices. So for each $\varepsilon > 0$ and all large $n$ we get $\operatorname{ex}(n, \mathcal{H}) < \varepsilon n^k$. By $\binom{n}{k} \ge n^k/(2 \, k!)$ for large $n$, the quotient is less than $2 \, k! \, \varepsilon$. So $\pi(\mathcal{H}) = 0$.
:::

::: example ex:esst-partite-numbers (When does the theorem say something?)
Let $k = 3$ and $t = 2$. The bound is $n^{3 - 1/4} = n^{2.75}$. A hypergraph on $n$ vertices has fewer than $n^3/6$ edges, so the hypothesis can hold only if $n^{-1/4} < 1/6$, that is, $n > 6^4 = 1296$. For $t = 3$ the exponent is $3 - 1/9$, and we need $n > 6^9 = 10\,077\,696$. The theorem is a statement about large $n$. The exponent is close to $k$, and it is not known to be the best one: @exr:esst-random-partite gives a lower bound with a smaller exponent.
:::

::: check chk:esst-partite
1. How many edges does $K^{(3)}(4)$ have, and what is its density as a hypergraph on 12 vertices?
2. In the proof, why does no edge of $\mathcal{G}_T$ contain a vertex of $T$?
3. Which hypergraph does the theorem find when $t = 1$?
:::
