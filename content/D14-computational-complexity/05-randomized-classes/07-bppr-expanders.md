---
title: Expander graphs
---

The gap $1 - \frac{\lambda(G)}{d}$ can be tiny, as for a long cycle. Which graphs have a large gap? The complete graph with a loop at each vertex has $A(u, v) = 1$ everywhere, and all eigenvalues other than the first are $0$. But its degree is $n$. We want both: a gap that does not go to $0$, and a degree that does not grow.

::: definition def:bppr-expander (Expander graphs) {lean="none: Mathlib has regular graphs, but not this notion"}
Let $G$ be a $d$-regular graph. The number $\lambda(G) / d$ is its [[spectral-expansion|**spectral expansion**]]. Take a sequence of $d$-regular graphs, with one $d$ for all, whose numbers of vertices are not bounded. It is a family of [[expander-graph|**expander graphs**]] if there is a $\sigma < 1$ with $\lambda(G) / d \leq \sigma$ for each $G$ of the sequence.
:::

A *small* spectral expansion is good. By @lem:bppr-converge a walk in such a graph is close to the uniform distribution after $O(\log n)$ steps, and not after $n^2$ steps as in a cycle. No connected graph can do better than this order: with the degree $d$, a walk of $t$ steps reaches at most $(d + 1)^t$ vertices.

## Counting edges

Let $S$ and $T$ be sets of vertices, not necessarily disjoint. Put
$$ e(S, T) = \sum_{u \in S} \sum_{v \in T} A(u, v) . $$
This counts the edges from $S$ to $T$. An edge with both ends in $S \cap T$ that is not a loop counts twice, once for each direction. If the $d |S|$ edge ends that leave $S$ fell on all vertices equally, then $e(S, T)$ would be $\frac{d |S| |T|}{n}$. In a graph with small $\lambda$ this is nearly true for all sets.

::: lemma lem:bppr-mixing (Expander mixing lemma) {lean="none: the mixing lemma is not in Mathlib"}
Let $G$ be a $d$-regular graph with $n$ vertices and $\lambda = \lambda(G)$. For all sets $S$ and $T$ of vertices
$$ \Bigl| e(S, T) - \frac{d \, |S| \, |T|}{n} \Bigr| \leq \lambda \sqrt{ |S| \, |T| \Bigl( 1 - \frac{|S|}{n} \Bigr) \Bigl( 1 - \frac{|T|}{n} \Bigr) } \leq \lambda \sqrt{|S| \, |T|} . $$
:::

This is the [[expander-mixing-lemma|**expander mixing lemma**]]. The idea: split the vector of each set into its mean and a part orthogonal to the constants.

::: proof
Let $\mathbf{1}_S$ be the vector with $1$ at the vertices of $S$ and $0$ elsewhere, and write $\mathbf{1}_S = \frac{|S|}{n} \mathbf{1} + f$ and $\mathbf{1}_T = \frac{|T|}{n} \mathbf{1} + g$. Then $f$ and $g$ are orthogonal to $\mathbf{1}$, and
$$ \|f\|^2 = |S| - \frac{|S|^2}{n} = |S| \Bigl( 1 - \frac{|S|}{n} \Bigr) , \qquad \|g\|^2 = |T| \Bigl( 1 - \frac{|T|}{n} \Bigr) . $$
Since $A \mathbf{1} = d \mathbf{1}$, the vectors $A \mathbf{1}$ and $g$ are orthogonal, and so are $A f$ and $\mathbf{1}$. Hence
$$ e(S, T) = \langle A \mathbf{1}_S, \mathbf{1}_T \rangle = \frac{|S| \, |T|}{n^2} \, d n + \langle A f, g \rangle . $$
In the basis of eigenvectors $f$ has no part along $\mathbf{1}$, so $\|A f\| \leq \lambda \|f\|$. By the inequality of Cauchy and Schwarz $|\langle A f, g \rangle| \leq \lambda \|f\| \|g\|$. This is the first inequality, and the second is clear.
:::

::: example ex:bppr-mixing (Twenty-five vertices)
The next section gives an $8$-regular graph on the $25$ pairs $(x, y)$ modulo $5$ with $\lambda = 5.325\ldots$ (@fig:bppr-mixing). Let $S$ be the five vertices with $x = 0$. The lemma says that $e(S, S)$ differs from $\frac{8 \cdot 5 \cdot 5}{25} = 8$ by at most $5.325 \cdot 5 \cdot \frac{20}{25} = 21.30$. The count gives $e(S, S) = 24$, a difference of $16$. For the five vertices with $x = 2$ as $T$ the count is $e(S, T) = 4$.

Let now $S$ be the block of the nine vertices with $x, y \in \{0, 1, 2\}$. The mean is $\frac{8 \cdot 81}{25} = 25.92$, the count is $e(S, S) = 48$, and the lemma permits a difference of $5.325 \cdot 9 \cdot \frac{16}{25} = 30.67$.
:::

::: figure fig:bppr-mixing {fig=d14-bppr-mixing width=0.95}
The graph of @sec:bppr-gabber-galil on the $25$ pairs modulo $5$. Left, the edges inside the block of nine vertices. Right, the edges from the block to the other vertices. The two pictures have $e(S, S) = 48$ and $e(S, \overline{S}) = 24$. A thick line is two parallel edges. A loop is a small ring, with the number of loops next to it.
:::

## Large boundaries

::: corollary cor:bppr-edge-expansion (Edge expansion) {lean="none: rests on the eigenvalues of a graph with parallel edges"}
Let $G$ be $d$-regular with $n$ vertices. For each set $S$ of vertices, $e(S, \overline{S}) \geq (d - \lambda) \, \frac{|S| (n - |S|)}{n}$. If $0 < |S| \leq \frac n2$, then $e(S, \overline{S}) \geq \frac{d - \lambda}{2} |S|$.
:::

::: proof
Take $T = \overline{S}$ in the mixing lemma. The mean is $\frac{d |S| (n - |S|)}{n}$. The root is $\sqrt{|S| (n - |S|) \cdot \frac{n - |S|}{n} \cdot \frac{|S|}{n}} = \frac{|S| (n - |S|)}{n}$.
:::

So $h(G) \geq \frac{d - \lambda}{2}$ for the edge expansion $h(G)$ of D3. This is the first half of the inequality of Cheeger (@thm:gmx-cheeger), now for graphs with loops and parallel edges.

::: remark rem:bppr-bipartite (Bipartite expanders)
Codes use graphs with two sides in which each small set on the left has many neighbours on the right (@def:expc-expander). An expander graph gives such a graph: take two copies of $V$ and join $u$ on the left with $v$ on the right for each edge $uv$. For a set $S$ let $N(S)$ be the set of its neighbours, and put $\sigma = \lambda / d$. There is no edge from $S$ to $T = V \setminus N(S)$. With $e(S, T) = 0$ the mixing lemma gives, after squaring,
$$ |S| \, |T| \leq \sigma^2 (n - |S|)(n - |T|) , \qquad \text{hence} \qquad |N(S)| \geq \frac{|S|}{\sigma^2 + (1 - \sigma^2) \frac{|S|}{n}} . $$
So small sets grow by a factor near $\sigma^{-2}$. The codes of D5 need a factor above $\frac d2$. This bound cannot give it, since for large graphs $\sigma^{-2}$ is at most about $\frac{d^2}{4(d - 1)}$ (@exr:bppr-lower-bound).
:::

## Every size

The explicit graphs of the next section have $n^2$ vertices. In Chapter 11 we need a graph for each number of vertices. We get it when we glue vertices together.

::: corollary cor:bppr-expander-every-size (An expander of each size) {lean="none: rests on the eigenvalues of a graph with parallel edges"}
For each $n \geq 1$ let $G_n$ be a $d$-regular graph with $n^2$ vertices and $\lambda(G_n) \leq \lambda_0$, where $\lambda_0 < d$. Then for each $N \geq 1$ there is a $4d$-regular graph $H_N$ with $N$ vertices and $\lambda(H_N) \leq 3d + \lambda_0$. A list of the edges of $H_N$ can be computed from a list of the edges of $G_{\lceil \sqrt N \, \rceil}$ in time polynomial in $N$.
:::

::: proof
*The graph.* Let $n = \lceil \sqrt N \, \rceil$. Then $n^2 \geq N$. Moreover $n^2 \leq 4N$, since $n < \sqrt N + 1 \leq 2 \sqrt N$. Number the vertices of $G_n$ from $0$ to $n^2 - 1$, and glue two vertices if their numbers are equal modulo $N$. This gives $N$ classes, and class $i$ has $s_i$ vertices with $1 \leq s_i \leq 4$. Keep all edges: an edge between two classes becomes an edge of $H_N$. An edge inside a class that is not a loop has two ends there, and it becomes two loops. A loop stays one loop. So class $i$ gets the degree $d s_i$. At last add $d (4 - s_i)$ loops to it. Then $H_N$ is $4d$-regular.

*The form.* Let $B$ be the adjacency matrix of $H_N$ and $A$ that of $G_n$. For a vector $f$ on the classes let $F$ be the vector on the vertices of $G_n$ with $F_v = f_i$ for each $v$ in class $i$. By the construction
$$ \langle B f, f \rangle = \langle A F, F \rangle + \sum_i d (4 - s_i) f_i^2 , \qquad \|F\|^2 = \sum_i s_i f_i^2 . $$

*The upper end.* Let $f$ be orthogonal to $\mathbf{1}$ with $\|f\| = 1$. Write $F = c \mathbf{1} + F'$ with $F'$ orthogonal to $\mathbf{1}$. Then $\langle A F, F \rangle \leq d \|c \mathbf{1}\|^2 + \lambda_0 \|F'\|^2 = d \|F\|^2 - (d - \lambda_0) \|F'\|^2$. So
$$ \langle B f, f \rangle \leq 4d - (d - \lambda_0) \|F'\|^2 . $$
Choose one vertex in each class. The sum of $(F_v - c)^2$ over these $N$ vertices is $\sum_i (f_i - c)^2 = 1 + N c^2 \geq 1$, because $\sum_i f_i = 0$. So $\|F'\|^2 \geq 1$, and $\langle B f, f \rangle \leq 3d + \lambda_0$.

*The lower end.* We have $\langle A F, F \rangle \geq d \|c \mathbf{1}\|^2 - \lambda_0 \|F'\|^2 \geq - \lambda_0 \|F\|^2 \geq - 4 \lambda_0$. So $\langle B f, f \rangle \geq - 4 \lambda_0 > - (3d + \lambda_0)$.

Each eigenvalue of $B$ other than the first is a value $\langle B f, f \rangle$ of this kind.
:::

More loops do little harm. If we add $\ell$ loops at each vertex of a $d$-regular graph, then each eigenvalue grows by $\ell$. The degree is $d + \ell$, and $\lambda$ becomes at most $\lambda + \ell$. So the difference $d - \lambda$ does not fall.

::: check chk:bppr-expanders
1. What does the mixing lemma say if $T$ is the set of all vertices?
2. Is the family of the cycles a family of expander graphs?
3. In @cor:bppr-expander-every-size let $N = 5$. What are $n$ and the numbers $s_i$?
:::
