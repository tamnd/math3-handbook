---
title: Containers for graphs without H
---

## The lemma, again and again

The container lemma makes $V$ smaller by a small part. We apply it again to the hypergraph inside the container, and so on, as long as there are enough edges. The next corollary does this. In it $E$ is the number of edges that we accept at the end.

::: corollary cor:hcon-iterate (Containers with few edges)
Let $k \ge 2$, let $\mathcal{H}$ be a $k$-uniform hypergraph with a vertex set $V$ of $N \ge 1$ elements, and let $E > 0$ be a real number. Let $b$ and $r$ be positive whole numbers such that
$$ \Delta_\ell(\mathcal{H}) \le \Big( \frac bN \Big)^{\ell - 1} \frac Er \qquad \text{for } \ell = 1, 2, \dots, k . $$ {#eq:hcon-iterate-condition}
Then there is a function $f$ from subsets of $V$ to subsets of $V$ such that each independent set $I$ of $\mathcal{H}$ has a subset $S$ with
$$ \lvert S \rvert \le 2^{k(k+1)} (k-1)\, \frac{b N}{r} \qquad \text{and} \qquad S \subseteq I \subseteq f(S) , $$
and $\mathcal{H}[f(S)]$ has fewer than $E$ edges.
:::

::: proof
We define sets $A_0 \supseteq A_1 \supseteq \dots$ that contain $I$. Let $A_0 = V$. Suppose that $A_j$ is given. If $\mathcal{H}[A_j]$ has fewer than $E$ edges, stop. If not, let $N_j = \lvert A_j \rvert$. By $N_j \le N$ and $e(\mathcal{H}[A_j]) \ge E$ we have
$$ \Delta_\ell(\mathcal{H}[A_j]) \le \Delta_\ell(\mathcal{H}) \le \Big( \frac bN \Big)^{\ell-1} \frac Er \le \Big( \frac{b}{N_j} \Big)^{\ell-1} \frac{e(\mathcal{H}[A_j])}{r} . $$
So @lem:hcon-container holds for $\mathcal{H}[A_j]$ with the same numbers $b$ and $r$. We use the order of $V$ also for its subsets. The set $I$ is independent in $\mathcal{H}[A_j]$. The lemma gives its fingerprint $S_j$ and its container $A_{j+1} \subseteq A_j$.

Each step removes at least $\delta r$ vertices, where $\delta = 2^{-k(k+1)}$. So there are at most $N/(\delta r)$ steps. Let $S$ be the union of all sets $S_j$. Then $S \subseteq I$ and
$$ \lvert S \rvert \le (k-1) b \cdot \frac{N}{\delta r} . $$

It remains to show that the last set $A_j$ depends only on $S$. We do the same steps with $S$ in place of $I$. We claim that the sets $A_j$ are the same. This is true for $A_0$. Suppose that it is true for $A_j$. We have $S_j \subseteq S \subseteq I$. So property 3 of @lem:hcon-container says that $S$ has the fingerprint $S_j$ in $\mathcal{H}[A_j]$, too. Then it also has the same container $A_{j+1}$. So the last set is the result of a process that uses only $S$, and we call it $f(S)$. For all other sets $S$ we put $f(S) = \emptyset$.
:::

The proof says more than "there is a sequence of fingerprints". The union $S$ has no mark that tells which element belongs to which step. Property 3 shows that we do not need such marks.

## The 2-density

We want to use the corollary for the hypergraph of the copies of a graph $H$ in $K_n$. Then we need to know how many copies contain a given set of $\ell$ edges. This depends on the number of vertices that $\ell$ edges of $H$ must cover.

::: definition def:hcon-two-density (2-density)
Let $H$ be a graph with $v(H) \ge 3$ and at least one edge. The **2-density** of $H$ is
$$ m_2(H) = \max \Big\{ \frac{e(F) - 1}{v(F) - 2} : F \text{ is a subgraph of } H, \ v(F) \ge 3 \Big\} . $$ {#eq:hcon-two-density}
:::

::: example ex:hcon-two-densities (Four 2-densities)
*The triangle.* The graph itself gives $\frac{3-1}{3-2} = 2$. Its other subgraphs with three vertices have fewer edges. So $m_2(K_3) = 2$.

*The 4-cycle.* The graph itself gives $\frac{4-1}{4-2} = \frac32$. A subgraph with three vertices has at most two edges and gives at most 1. So $m_2(C_4) = \frac32$.

*The graph $K_4$.* It gives $\frac{6-1}{4-2} = \frac52$, and the triangles in it give 2. So $m_2(K_4) = \frac52$.

*The 6-cycle.* It gives $\frac{6-1}{6-2} = \frac54$. A smaller subgraph with $v$ vertices has at most $v - 1$ edges and gives at most $\frac{v-2}{v-2} = 1$. So $m_2(C_6) = \frac54$.
:::

@fig:hcon-two-density shows these graphs and one more, the fourth. In it the maximum comes from a proper subgraph.

::: figure fig:hcon-two-density {fig=d7-hcon-two-density width=1}
Five graphs with their 2-densities. The thick edges form a subgraph that attains the maximum in @eq:hcon-two-density. In the fourth graph this is only the triangle. The last line gives the power $n^{-1/m_2(H)}$, which is the density of the fingerprints in @thm:hcon-containers.
:::

If some vertex of $H$ has degree at least 2, then a path with two edges gives $m_2(H) \ge \frac{2-1}{3-2} = 1$. If the largest degree is 1, then a subgraph with $s \ge 1$ edges has at least $2s$ vertices. So its quotient is at most $\frac12$. The next lemma is the reason for the definition.

::: lemma lem:hcon-codegrees (Copies that contain given edges)
Let $H$ be a graph without isolated vertices that has a vertex of degree at least 2. Let $h = v(H)$, $k = e(H)$ and $m = m_2(H)$. For $n \ge 1$ let $\mathcal{H}_n$ be the $k$-uniform hypergraph whose vertices are the pairs in $[n]$ and whose edges are the edge sets of the copies of $H$ in $K_n$. Then
$$ \Delta_\ell(\mathcal{H}_n) \le h^h\, n^{h - 2 - (\ell-1)/m} \qquad \text{for } 1 \le \ell \le k . $$
:::

::: proof
Let $T$ be a set of $\ell$ pairs that lies in some copy of $H$. The pairs in $T$ form a graph $F$ without isolated vertices, which is isomorphic to a subgraph of $H$. We claim that
$$ v(F) \ge 2 + \frac{\ell - 1}{m} . $$ {#eq:hcon-span}
For $\ell = 1$ both sides are 2. For $\ell \ge 2$ we have $v(F) \ge 3$, so $\frac{\ell - 1}{v(F) - 2} \le m$ by the definition of $m$. This is @eq:hcon-span.

Each copy of $H$ that contains $T$ is the image of $H$ under an injective map $V(H) \to [n]$ whose image contains $V(F)$. For each vertex of $F$ we choose the vertex of $H$ that is mapped to it. There are at most $h^{v(F)} \le h^h$ choices. For the other $h - v(F)$ vertices of $H$ there are at most $n^{h - v(F)}$ choices of the images. So there are at most $h^h n^{h - v(F)}$ copies, and @eq:hcon-span gives the bound.
:::

## The container theorem

::: theorem thm:hcon-containers (Containers for $H$-free graphs)
Let $H$ be a graph that has a vertex of degree at least 2, and let $\varepsilon > 0$. There is a constant $C$ that depends only on $H$ and $\varepsilon$. For each $n \ge 1$ there is a function $f$ from the graphs on $[n]$ to the graphs on $[n]$ with two properties.

1. Each $H$-free graph $G$ on $[n]$ has a subgraph $S$ on $[n]$ with at most $C n^{2 - 1/m_2(H)}$ edges such that $S \subseteq G \subseteq f(S)$.
2. For each graph $S$ on $[n]$ the graph $f(S)$ has fewer than $\varepsilon n^{v(H)}$ copies of $H$.
:::

::: proof
*Isolated vertices.* Let $H'$ be the graph $H$ without its isolated vertices, and let $h' = v(H')$. A copy of $H$ in a graph on $[n]$ consists of a copy of $H'$ and of $v(H) - h'$ other vertices. So a graph with fewer than $\varepsilon n^{h'}$ copies of $H'$ has fewer than $\varepsilon n^{v(H)}$ copies of $H$. If $n \ge v(H)$, a graph on $[n]$ is $H$-free if and only if it is $H'$-free. If $n < v(H)$, there are no copies of $H$ on $[n]$. Then $S = G$ and $f(S) = S$ have the two properties if $C \ge v(H)^2$. The maximum in @eq:hcon-two-density is at least 1, so it is attained by a subgraph with at least two edges. If we remove its isolated vertices, the quotient does not become smaller. So $m_2(H') = m_2(H)$. Hence it is enough to prove the theorem for graphs without isolated vertices.

*The numbers.* Let $H$ have no isolated vertex, and let $h = v(H)$, $k = e(H) \ge 2$, $m = m_2(H) \ge 1$ and $c = h^h$. Let $\mathcal{H}_n$ be the hypergraph of @lem:hcon-codegrees. It has $N = \binom n2$ vertices.

First let $\varepsilon n^2 < c$. We take $S = G$ and $f(S) = S$ if $S$ is $H$-free. In this case $e(S) \le \frac12 n^2 \le \frac{c}{2\varepsilon}$. For all other graphs $S$ let $f(S)$ be the graph without edges. Both properties hold if $C \ge \frac{c}{2 \varepsilon}$, because $n^{2 - 1/m} \ge 1$.

Now let $\varepsilon n^2 \ge c$. So $n \ge 2$, if we take $\varepsilon < 1$, as we may. We put
$$ E = \varepsilon n^h , \qquad r = \Big\lfloor \frac{\varepsilon n^2}{c} \Big\rfloor , \qquad b = \big\lceil n^{2 - 1/m} \big\rceil . $$ {#eq:hcon-choice}
Then $\frac Er \ge c\, n^{h-2}$ and $\frac bN \ge \frac{2 b}{n^2} \ge n^{-1/m}$. By @lem:hcon-codegrees
$$ \Delta_\ell(\mathcal{H}_n) \le c\, n^{h-2} \big( n^{-1/m} \big)^{\ell - 1} \le \Big( \frac bN \Big)^{\ell - 1} \frac Er \qquad (1 \le \ell \le k) . $$
So @cor:hcon-iterate applies to $\mathcal{H}_n$. An $H$-free graph $G$ on $[n]$ is an independent set of $\mathcal{H}_n$. The corollary gives $S \subseteq G \subseteq f(S)$, where $f(S)$ contains fewer than $E = \varepsilon n^h$ edges of $\mathcal{H}_n$, that is, copies of $H$. For the sets $S$ that are not fingerprints, $f(S)$ is empty and has no copy.

*The size of $S$.* We have $r \ge \frac{\varepsilon n^2}{2c}$, $b \le 2 n^{2-1/m}$ and $N \le \frac12 n^2$. So
$$ \lvert S \rvert \le 2^{k(k+1)} (k-1) \cdot \frac{2 n^{2 - 1/m} \cdot \frac12 n^2 \cdot 2c}{\varepsilon n^2} = 2^{k(k+1) + 1} (k-1)\, \frac{c}{\varepsilon}\, n^{2 - 1/m} . $$
This also covers the case of small $n$, since $\frac{c}{2\varepsilon}$ is smaller than the factor in this bound.
:::

What drives the iteration? At each step the present container has at least $\varepsilon n^h$ copies of $H$, and this is all that the lemma needs. No theorem on extremal numbers was used. The number of steps is at most $N/(\delta r) \le 2^{k(k+1)} c/\varepsilon$, which does not depend on $n$. @fig:hcon-iteration shows a small example.

::: figure fig:hcon-iteration {fig=d7-hcon-iteration width=1}
The containers of @cor:hcon-iterate for the nine triples $\{x, y, x + y\}$ in $[7]$ (@ex:hcon-link), with $b = 4$, $r = 1$ and $E = 5$, found by a program. The height of a point is the number of triples in the container, and the dashed line has the height $E = 5$. The first use of the lemma gives seven containers in place of $[7]$. Two of them still have 5 triples (hollow points), so the lemma is used once more on each. The ten last containers (filled points) have fewer than 5 triples and contain all 61 independent sets.
:::

## Two consequences

::: corollary cor:hcon-number (The number of containers)
Let $H$ and $\varepsilon$ be as in @thm:hcon-containers. There is a constant $C'$ with the following property. For each $n \ge 2$ there is a list of at most $n^{C' n^{2 - 1/m_2(H)}}$ graphs on $[n]$, each with fewer than $\varepsilon n^{v(H)}$ copies of $H$. Each $H$-free graph on $[n]$ is a subgraph of a graph on the list.
:::

::: proof
Take the graphs $f(S)$ for all graphs $S$ on $[n]$ with at most $s = C n^{2-1/m_2(H)}$ edges. By @eq:hcon-number-of-containers their number is at most $\big( \binom n2 + 1 \big)^s \le n^{2s}$. So $C' = 2C$ is enough.
:::

For triangles $2 - \frac{1}{m_2} = \frac32$. This gives the short list that we wanted in @sec:hcon-opening.

The containers have few copies of $H$. Do they also have few edges? This is the place where we need [[supersaturation]]. We write $\pi(H)$ for the [[turan-density|Turán density]] (@def:tur-turan-density).

::: corollary cor:hcon-few-edges (Containers have few edges)
Let $H$ be a graph with a vertex of degree at least 2, and let $\varepsilon > 0$. There are constants $C$ and $n_0$ such that for each $n \ge n_0$ there is a function $f$ from the graphs on $[n]$ to the graphs on $[n]$ with property 1 of @thm:hcon-containers and with
$$ e(f(S)) \le (\pi(H) + \varepsilon) \binom n2 \qquad \text{for each } S . $$
:::

::: proof
By @thm:esst-supersaturation, for $k = 2$, there are $\delta > 0$ and $n_0$ such that each graph on $n \ge n_0$ vertices with at least $(\pi(H) + \varepsilon) \binom n2$ edges has at least $\delta n^{v(H)}$ copies of $H$. We use @thm:hcon-containers with $\delta$ in place of $\varepsilon$. Then $f(S)$ has fewer than $\delta n^{v(H)}$ copies, so it has fewer than $(\pi(H) + \varepsilon) \binom n2$ edges.
:::

::: pitfall pit:hcon-large-constant (The constant $C$ is large)
For the triangle, $k = 3$ and $c = 27$. The proof gives $C = 2^{13} \cdot 2 \cdot 27/\varepsilon$, which is more than $400\,000/\varepsilon$. A graph on $[n]$ has fewer than $\frac12 n^2$ edges, and this is less than $C n^{3/2}$ as long as $\sqrt n < 2C$. So the theorem says nothing for $n < 10^{11}$. It is a theorem on the growth of numbers, not a method to make lists for small $n$.
:::

::: check chk:hcon-main
1. Compute $m_2$ of the graph that consists of a 4-cycle and one of its diagonals.
2. In @cor:hcon-iterate, what are $S$ and $f(S)$ if $\mathcal{H}$ has fewer than $E$ edges?
3. Let $H = C_4$. Which power of $n$ bounds the fingerprints in @thm:hcon-containers? Compare it with the number of edges that a graph on $[n]$ without a 4-cycle can have.
:::
