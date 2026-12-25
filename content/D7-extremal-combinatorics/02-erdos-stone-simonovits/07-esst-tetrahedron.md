---
title: Four vertices, three at a time
---

Write $K_s^{(k)}$ for the $k$-uniform hypergraph on $s \ge k$ vertices with all $\binom{s}{k}$ edges. For $k = 2$ Turán's theorem gives $\pi(K_s)$ for every $s$. For $k \ge 3$ no value $\pi(K_s^{(k)})$ with $s > k$ is known [@keevash2011]. The smallest case is $K_4^{(3)}$, which is also called the tetrahedron: 4 vertices and all 4 triples. Turán asked for $\operatorname{ex}(n, K_4^{(3)})$ in 1941, in the paper with his theorem for graphs [@turan1941].

## Turán's construction

Split $n$ vertices into three classes $V_0, V_1, V_2$, and read the indices modulo 3. Take all triples of two types:

- one vertex in each class;
- two vertices in $V_i$ and one vertex in $V_{i+1}$, for $i = 0, 1, 2$.

@fig:esst-turan-construction shows one triple of each type.

::: figure fig:esst-turan-construction {fig=d7-esst-turan-construction width=1}
Turán's construction. (a) An edge of the first type has one vertex in each class. (b) An edge of the second type has two vertices in a class and one in the next class, in the direction of the arrows. A triple with two vertices in $V_1$ and one in $V_0$, against the arrow, is not an edge.
:::

::: proposition prop:esst-turan-construction (Turán's construction)
For all sizes $a_0, a_1, a_2 \ge 0$ of the classes the construction contains no $K_4^{(3)}$. It has
$$ a_0 a_1 a_2 + \binom{a_0}{2} a_1 + \binom{a_1}{2} a_2 + \binom{a_2}{2} a_0 $$
edges. For $n = 3a$ and $a_0 = a_1 = a_2 = a$ this is $\frac{1}{2}(5a^3 - 3a^2)$. So $\pi(K_4^{(3)}) \ge \frac{5}{9}$.
:::

::: proof
Let $Q$ be a set of four vertices. We find a triple in $Q$ that is not an edge.

- If three vertices of $Q$ lie in one class, they are not an edge.
- If two vertices lie in $V_i$ and two in $V_{i+1}$, then one vertex in $V_i$ with the two in $V_{i+1}$ is not an edge.
- If two vertices $x, y$ lie in $V_i$ and one in each other class, then $x$, $y$ and the vertex in $V_{i-1}$ are not an edge.

Four vertices in three classes have one of these forms. The number of edges is the sum over the two types. With equal classes it is $a^3 + 3 \cdot \frac{a^2(a-1)}{2}$. Its quotient with $\binom{3a}{3}$ tends to $\frac{5/2}{27/6} = \frac{5}{9}$, and the limit $\pi(K_4^{(3)})$ exists by @prop:esst-density-exists.
:::

For $n = 4, \dots, 9$ and classes as equal as possible the numbers are $3, 7, 14, 23, 36, 54$. Turán conjectured that the construction is best for every $n$, so that $\pi(K_4^{(3)}) = \frac{5}{9}$. This is still open. If it is true, there are many extremal hypergraphs: @exr:esst-second-construction gives others with the same number of edges.

## De Caen's bound

From $\operatorname{ex}(4, K_4^{(3)}) = 3$ and @prop:esst-density-exists we get $\pi(K_4^{(3)}) \le \frac{3}{4}$. A double count of pairs of triples gives more.

::: theorem thm:esst-decaen (De Caen)
For every $n \ge 3$,
$$ \operatorname{ex}(n, K_4^{(3)}) \le \left( 1 - \frac{n - 3}{3(n - 2)} \right) \binom{n}{3} . $$
So $\pi(K_4^{(3)}) \le \frac{2}{3}$.
:::

::: proof
Let $\mathcal{G}$ be a $K_4^{(3)}$-free hypergraph on $n$ vertices with $e$ edges. We may assume $e > 0$. Count the set $P$ of the pairs $(A, B)$ such that $A$ is an edge, $B$ is a triple that is not an edge, and $\lvert A \cap B \rvert = 2$.

*From below.* Let $A$ be an edge and $v$ one of the $n - 3$ other vertices. The four vertices $A \cup \{v\}$ do not form a $K_4^{(3)}$, and $A$ is an edge. So one of the three other triples in $A \cup \{v\}$ is not an edge. It contains $v$ and two vertices of $A$. Different $v$ give different triples $B$, so $\lvert P \rvert \ge (n - 3) \, e$.

*Exactly.* For a pair $S$ of vertices let $d(S)$ be the number of edges that contain $S$. There are $n - 2$ triples that contain $S$, so there are $d(S) (n - 2 - d(S))$ pairs in $P$ with $A \cap B = S$. We use $\sum_S d(S) = 3e$ and the inequality $\sum_S d(S)^2 \ge (\sum_S d(S))^2 / \binom{n}{2}$ of Cauchy and Schwarz (@thm:cauchy-schwarz-expectation):
$$ \lvert P \rvert = \sum_S d(S) (n - 2 - d(S)) = 3 (n - 2) e - \sum_S d(S)^2 \le 3 (n - 2) e - \frac{9 e^2}{\binom{n}{2}} . $$
Compare the two bounds and divide by $e$:
$$ \frac{9 e}{\binom{n}{2}} \le 3 (n - 2) - (n - 3) . $$
Since $\binom{n}{3} = \frac{n - 2}{3} \binom{n}{2}$, this is
$$ e \le \frac{3(n - 2) - (n - 3)}{9} \binom{n}{2} = \left( 1 - \frac{n - 3}{3 (n - 2)} \right) \binom{n}{3} . $$
The factor tends to $1 - \frac{1}{3} = \frac{2}{3}$.
:::

::: example ex:esst-decaen-small (De Caen's bound for small $n$)
The bound is $\frac{2n - 3}{3(n - 2)} \binom{n}{3}$. After rounding down it gives the third row.

| $n$ | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- |
| Turán's construction | 3 | 7 | 14 | 23 | 36 | 54 |
| de Caen's bound | 3 | 7 | 15 | 25 | 40 | 60 |

For $n = 4$ and $n = 5$ the two rows agree, so $\operatorname{ex}(4, K_4^{(3)}) = 3$ and $\operatorname{ex}(5, K_4^{(3)}) = 7$. The construction is best for all $n \le 9$, as @sec:esst-computing shows.
:::

De Caen's proof works for each $K_s^{(k)}$ [@decaen1983]. It gives $\pi(K_s^{(k)}) \le 1 - 1/\binom{s-1}{k-1}$, and @exr:esst-decaen-five asks for the case $K_5^{(3)}$.

## What is known

Razborov proved $\pi(K_4^{(3)}) \le 0.561666$ with his method of flag algebras [@razborov2010]. Chapter 10 presents this method. A preprint of Baber from 2012 claims the bound $0.5615$ [@baber2012]. In 2026 two more preprints claimed smaller upper bounds. We know of no refereed version of these three, and we use them nowhere.

- Jeong, Park, Im, Lee and Yang claim $\pi(K_4^{(3)}) < 0.557789$, with an exact certificate and a formal proof in Lean (arXiv 2609.27495, version 1 of September 23, 2026 and version 2 of October 2, 2026) [@jeong2026].
- Lidický and Volec report the bound $0.55753$ from a numerical computation (arXiv 2610.33850, October 24, 2026) [@lidickyvolec2026].

Both numbers are above $\frac{5}{9} = 0.5555\dots$, so Turán's conjecture stays open.

For larger complete hypergraphs the conjectured value is $\pi(K_s^{(3)}) = 1 - \frac{4}{(s-1)^2}$, which is $\frac59$ for $s = 4$. A preprint of J. Ma and Z. Zhao, dated December 17, 2026, claims that $\pi(K_s^{(3)})$ is larger than this value for every $s \ge 5$ [@mazhao2026]. It is not refereed, and its statement does not cover $K_4^{(3)}$.

Some other Turán densities are known. The Fano plane is the 3-uniform hypergraph of the 7 lines in @fig:fmm-fano. Split the vertices into two halves, and take all triples that meet both halves. This hypergraph has a density that tends to $1 - 2 \cdot \frac{1}{8} = \frac{3}{4}$. It does not contain the Fano plane, since each coloring of the 7 points with two colors has a line of one color (@prop:fmm-m3). De Caen and Füredi proved that this is best: the Fano plane has Turán density $\frac{3}{4}$ [@decaenfuredi2000]. We state this without proof.

::: check chk:esst-tetrahedron
1. Which triples in $\{x, y\} \cup \{z, w\}$ with $x, y \in V_2$ and $z, w \in V_0$ are edges of Turán's construction?
2. In the proof of @thm:esst-decaen, when is $\lvert P \rvert = (n - 3) e$?
3. Compute the number of edges of the construction for $(a_0, a_1, a_2) = (3, 3, 1)$ and compare it with $(3, 2, 2)$.
:::
