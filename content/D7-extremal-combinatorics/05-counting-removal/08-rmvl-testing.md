---
title: Tests with few questions
---

A network has a billion vertices, and we want to know if it contains a triangle. To be certain, we must look at a large part of it. But suppose that a weaker answer is enough: is the network triangle-free, or is it *far* from triangle-free? Then a fixed number of random vertices is enough, and the number does not depend on the size of the network.

::: definition def:rmvl-far (Far from a property)
A *property* of graphs is a set $\mathcal{P}$ of graphs that contains with a graph also all graphs isomorphic to it. Let $\varepsilon > 0$. A graph $G$ on $n$ vertices is *$\varepsilon$-far* from $\mathcal{P}$ if no graph in $\mathcal{P}$ on the same vertices has edit distance at most $\varepsilon n^2$ from $G$.
:::

**Property testing** asks for a random algorithm that looks at few vertices of $G$ and separates the graphs in $\mathcal{P}$ from the graphs that are $\varepsilon$-far from $\mathcal{P}$. For the graphs in between any answer is allowed. The test looks at $q$ random vertices and at all pairs of them, where $q$ depends on $\varepsilon$ but not on $n$. It must give the right answer with probability at least $\frac{2}{3}$. If it accepts every graph in $\mathcal{P}$ with probability 1, it has *one-sided error*. If not, it has *two-sided error*.

::: algorithm alg:rmvl-tester (Test for triangle-free graphs)
Input: a graph $G$ with $n \ge 1$ vertices and an integer $q \ge 3$.

1. choose the vertices $v_1, \dots, v_q$ of $G$ independently and uniformly
2. for all $i < j < k$: if $v_i v_j$, $v_j v_k$ and $v_i v_k$ are edges, return "reject"
3. return "accept"
:::

::: theorem thm:rmvl-tester (The test works)
For each $\varepsilon > 0$ there is a number $q$ such that @alg:rmvl-tester has the following two properties for all graphs $G$.

1. If $G$ is triangle-free, the test accepts.
2. If $G$ is $\varepsilon$-far from triangle-free, the test rejects with probability at least $\frac{2}{3}$.
:::

::: proof
The first part is clear, since the test rejects only when it sees a triangle.

Let $\delta$ be the number of @thm:rmvl-triangle-removal for $\varepsilon$, let $s = \lceil \frac{1}{5 \delta} \rceil$ and $q = 3s$. Let $G$ have $n$ vertices and be $\varepsilon$-far from triangle-free. Then the deletion of $\varepsilon n^2$ edges does not make $G$ triangle-free, so $G$ has more than $\delta n^3$ triangles. Three independent random vertices form a triangle with probability more than $\frac{6 \delta n^3}{n^3} = 6 \delta$, since each triangle has 6 orders. Divide the $q$ vertices into $s$ groups of three. The groups are independent. So the probability that no group is a triangle is at most $(1 - 6 \delta)^s \le e^{-6 \delta s} \le e^{-6/5} < \frac{1}{3}$.
:::

The theorem is the removal lemma in other words. The hard part is not the test. It is the fact that a graph that needs many deletions has many triangles.

::: example ex:rmvl-test (A complete tripartite graph)
Let $G$ be the complete tripartite graph with the classes $A$, $B$, $C$ of the sizes $a \le b \le c$. It becomes triangle-free if we delete the $ab$ edges between $A$ and $B$. Fewer deletions are not enough. Number the vertices of each class from 0, and take the triangles with the numbers $i$, $j$ and $(i + j) \bmod c$ for $i < a$ and $j < b$. These $ab$ triangles have no common edges.

Let $a = 0.1 n$ and $b = c = 0.45 n$. Then $ab = 0.045 n^2$, so $G$ is $\varepsilon$-far from triangle-free for each $\varepsilon < 0.045$. Three random vertices form a triangle with probability $6 \cdot 0.1 \cdot 0.45^2 = 0.1215$. With 9 groups of three, the bound of the proof gives $1 - 0.8785^9 \ge 0.68$, so $q = 27$ is enough here. The test looks at all triples of the sample, and it sees a triangle if the sample meets all three classes. This has probability
$$ 1 - 0.9^q - 2 \cdot 0.55^q + 0.1^q + 2 \cdot 0.45^q . $$
For $q = 11$ it is already above $\frac{2}{3}$. @fig:rmvl-tester compares the two.
:::

::: figure fig:rmvl-tester {fig=d7-rmvl-tester width=0.72}
The probability that the test rejects the graph of @ex:rmvl-test, against the number $q$ of sampled vertices. Filled points: the test looks at all triples of the sample. Open points: it looks only at $\frac{q}{3}$ groups of three, as in the proof. The dashed line is at $\frac{2}{3}$.
:::

## Two-sided tests

Some properties can be tested, but not with one-sided error. The number of edges is the first example. A sample shows it with a small error.

::: proposition prop:rmvl-sample (The density of a sample)
Let $G$ be a graph with $n \ge 1$ vertices and $m$ edges. Choose $v_1, \dots, v_q$ independently and uniformly with $q \ge 2$, and let $X$ be the part of the $\binom{q}{2}$ pairs $i < j$ for which $v_i v_j$ is an edge. Then for each $\eta > 0$
$$ \mathbb{P}\left( \left\lvert X - \frac{2m}{n^2} \right\rvert \ge \eta \right) \le 2 e^{-q \eta^2 / 2} . $$
:::

::: proof
For $i < j$ the pair $(v_i, v_j)$ is one of $n^2$ pairs, and $2m$ of them are edges. So $\mathbb{E} X = \frac{2m}{n^2}$. If we change one $v_i$, then only the $q - 1$ pairs with $i$ can change, so $X$ changes by at most $\frac{q-1}{\binom{q}{2}} = \frac{2}{q}$. The sum of the squares of these bounds is $q \cdot \frac{4}{q^2} = \frac{4}{q}$. The inequality of bounded differences (@thm:expo-bounded-differences) gives $\mathbb{P}(X - \mathbb{E}X \ge \eta) \le e^{-2 \eta^2 q / 4}$, and the same bound for the other side.
:::

For $\eta = \frac{1}{10}$ and $q = 359$ the right side is less than $\frac{1}{3}$. So 359 vertices are enough to know the density up to $0.1$ with probability $\frac{2}{3}$, for each graph of any size. @exr:rmvl-edge-test builds a test from this.

## Stated results

Four theorems go further in the same direction. We state them without proof, and no proof in this book uses them.

1. *Induced removal.* For each graph $H$ with $h$ vertices and each $\varepsilon > 0$ there is a $\delta > 0$ with the following property. A graph on $n$ vertices with at most $\delta n^h$ induced copies of $H$ can be changed in at most $\varepsilon n^2$ pairs such that no induced copy is left. Alon, Fischer, Krivelevich and Szegedy proved this in 2000 [@alonfischer2000]. Here one must also add edges, and a pair of parts that is not regular cannot be emptied without care.
2. *Hereditary properties.* A property is hereditary if with a graph it contains all its induced subgraphs. Examples are the bipartite graphs, the perfect graphs, and the graphs without an induced $H$. N. Alon and A. Shapira proved that each hereditary property can be tested with one-sided error [@alonshapira2008]. The test takes a random set of $q$ vertices and accepts if the induced subgraph has the property.
3. *A better bound.* In the graph removal lemma for a graph $H$ one can take $\frac{1}{\delta}$ to be a tower of twos of height at most $C \log \frac{1}{\varepsilon}$ for $\varepsilon \le \frac{1}{2}$, where $C$ depends on $H$. This is the theorem of J. Fox [@fox2011]. The proof with the regularity lemma gives only a height that is a power of $\frac{1}{\varepsilon}$.
4. *Hypergraphs.* Let $\mathcal{H}$ be a $k$-uniform hypergraph with $h$ vertices and at least one edge, and let $\varepsilon > 0$. There is a $\delta > 0$ with the following property. A $k$-uniform hypergraph on $n$ vertices with at most $\delta n^h$ copies of $\mathcal{H}$ becomes $\mathcal{H}$-free after the deletion of at most $\varepsilon n^k$ edges. W. T. Gowers [@gowers2007] and B. Nagle, V. Rödl and M. Schacht [@naglerodlschacht2006] proved this with regularity lemmas for hypergraphs. It gives Szemerédi's theorem in the same way as @thm:rmvl-triangle-removal gives Roth's theorem.

::: pitfall pit:rmvl-far-close (Not far is not the same as free)
A graph with one triangle is not triangle-free, but the test accepts it nearly always if $n$ is large. This is no error of the test. The graph is not $\varepsilon$-far from triangle-free, so the test has no duty there.
:::

::: check chk:rmvl-testing
1. A graph on $n$ vertices has $n$ edge-disjoint triangles and no others. For which $\varepsilon$ is it $\varepsilon$-far from triangle-free? What will the test say for large $n$?
2. Is the property "the graph has at least one edge" hereditary? Is the property "the graph has no edge"?
3. How large must $q$ be in @prop:rmvl-sample for an error of $\frac{1}{100}$ with probability $\frac{2}{3}$?
:::
