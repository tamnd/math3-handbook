---
title: The matroid intersection theorem
---

Go back to the nine lanes, with the lane $f$ in the color 4. The program says that only four lanes fit. Split the edges into $S = \{a, b, c, e, h\}$ and the rest $T = \{d, f, g, i\}$. A set without cycles has at most $r_1(S) = 3$ edges in $S$, because $S$ joins only four villages. A set with different colors has at most $r_2(T) = 1$ edge in $T$. So a set that is good for both has at most $3 + 1 = 4$ edges. This small sum proves the maximum.

## A bound that is always reached

Let $M_1$ and $M_2$ be two matroids on the same set $E$, with the rank functions $r_1$ and $r_2$. The problem of **matroid intersection** is to find a largest set that is independent in both. We call such sets *common independent sets*. For each of them, say $I$, and for each $S \subseteq E$ we have
$$ \lvert I \rvert = \lvert I \cap S \rvert + \lvert I \setminus S \rvert \le r_1(S) + r_2(E \setminus S) . $$ {#eq:mati-weak}

::: theorem thm:mati-intersection (Edmonds: matroid intersection) {lean="none: not in Mathlib; checked by the Go tests, the easy half in exr:mati-lean-bound"}
Let $M_1$ and $M_2$ be matroids on $E$ with the rank functions $r_1$ and $r_2$. Then
$$ \max \{ \lvert I \rvert : I \text{ is independent in } M_1 \text{ and } M_2 \} = \min_{S \subseteq E} \big( r_1(S) + r_2(E \setminus S) \big) . $$
:::

::: figure fig:mati-certificate {fig=c7-mati-certificate width=0.72}
A certificate. The solid edges are $S = \{a, b, c, e, h\}$, and the dashed edges are all edges of the color 4. The solid edges leave three parts, so $r_1(S) = 6 - 3 = 3$. The dashed edges have one color, so $r_2(E \setminus S) = 1$. No tree with different colors exists, and four edges are the maximum.
:::

@fig:mati-certificate shows the example of the start. The proof removes one element in two ways, by deletion and by contraction, and it combines the two results with submodularity.

::: proof
The inequality $\le$ is @eq:mati-weak. We show by induction on $\lvert E \rvert$ that some common independent set and some $S$ have the same number. For $E = \emptyset$ both numbers are 0.

First suppose that each element is a loop in $M_1$ or in $M_2$. Let $S$ be the set of the loops of $M_1$. Then $r_1(S) = 0$, and the elements of $E \setminus S$ are loops of $M_2$, so $r_2(E \setminus S) = 0$. The empty set has the size 0.

Now let $e$ be a loop in neither matroid. Let $k$ be the minimum of $r_1(S) + r_2(E \setminus S)$ over all $S \subseteq E$. Suppose that no common independent set has $k$ elements. We look for a contradiction. Put $E' = E - e$.

*Deletion.* The matroids $M_1 \setminus e$ and $M_2 \setminus e$ have no common independent set with $k$ elements. By induction there is a set $S \subseteq E'$ with
$$ r_1(S) + r_2(E' \setminus S) \le k - 1 . $$

*Contraction.* If $I$ is a common independent set of $M_1 / e$ and $M_2 / e$, then $I + e$ is one of $M_1$ and $M_2$. So $\lvert I \rvert \le k - 2$. By induction, and by the rank formula @eq:mati-contraction-rank with $r_i(\{e\}) = 1$, there is a set $T \subseteq E'$ with
$$ \big( r_1(T + e) - 1 \big) + \big( r_2((E' \setminus T) + e) - 1 \big) \le k - 2 . $$
Since $(E' \setminus T) + e = E \setminus T$, this says that $r_1(T + e) + r_2(E \setminus T) \le k$.

*Together.* Add the two results. Submodularity for $r_1$ with the sets $S$ and $T + e$, and for $r_2$ with the sets $E' \setminus S$ and $E \setminus T$, gives
$$ \big[ r_1(S \cap T) + r_2(E \setminus (S \cap T)) \big] + \big[ r_1((S \cup T) + e) + r_2(E \setminus ((S \cup T) + e)) \big] \le 2k - 1 . $$
Indeed $S \cap (T + e) = S \cap T$ and $S \cup (T + e) = (S \cup T) + e$. The union of $E' \setminus S$ and $E \setminus T$ is $E \setminus (S \cap T)$, and their intersection is $E' \setminus (S \cup T)$. But each of the two brackets is at least $k$, by the choice of $k$. This is a contradiction.
:::

The proof does not tell us how to find the set. The next section does, and it gives a second proof.

::: corollary cor:mati-common-base (A common base) {lean="none: a case of the theorem"}
Let $r_1(E) = r_2(E) = r$. The two matroids have a common base if and only if $r_1(S) + r_2(E \setminus S) \ge r$ for each $S \subseteq E$.
:::

## The answer to the opening question

::: corollary cor:mati-rainbow (Trees with different colors) {lean="none: checked by the Go tests"}
Let $G$ be a connected graph with colored edges. It has a spanning tree in which no color comes twice if and only if, for each $k \ge 0$, the removal of all edges of any $k$ colors leaves at most $k + 1$ components.
:::

::: proof
Let $M_1$ be the matroid of the graph and $M_2$ the partition matroid of the colors with the limits 1. Let $n$ be the number of vertices. We need a common independent set with $n - 1$ elements. By @thm:mati-intersection it exists if and only if $r_1(S) + r_2(E \setminus S) \ge n - 1$ for each $S$. Let $k$ be the number of colors in $E \setminus S$. If we remove from $S$ all other edges of these $k$ colors, then $r_2(E \setminus S)$ is still $k$, and $r_1(S)$ does not grow. So it is enough to look at the sets $S$ that we get by the removal of all edges of $k$ colors. For them the condition is $(n - c(S)) + k \ge n - 1$, that is, $c(S) \le k + 1$.
:::

This is the promise of Section 8.1: if no tree with different colors exists, then some set of colors proves it.

## Kőnig and Hall again

::: example ex:mati-bipartite (Two partition matroids)
Let $G$ be a bipartite graph with the sides $X$ and $Y$. On its edge set we have two partition matroids. In $M_1$ a set may use each vertex of $X$ at most once, and in $M_2$ each vertex of $Y$ at most once. The common independent sets are exactly the matchings.

Take $X = \{1, 2, 3\}$, $Y = \{p, q, s\}$ and the edges $1p, 2p, 3p, 3q, 3s$. The largest matching has two edges, for example $1p, 3q$. Let $S = \{3p, 3q, 3s\}$. These edges have the same end 3 in $X$, so $r_1(S) = 1$. The other two edges have the same end $p$ in $Y$, so $r_2(E \setminus S) = 1$. The sum is 2, and the vertices 3 and $p$ cover all edges.
:::

This is no accident. In general let $X'$ be the set of the ends of $S$ in $X$, and $Y'$ the set of the ends of $E \setminus S$ in $Y$. Then $r_1(S) + r_2(E \setminus S) = \lvert X' \rvert + \lvert Y' \rvert$, and $X' \cup Y'$ meets each edge. So the smallest value of the sum is at least the size $\beta(G)$ of a smallest vertex cover. By @thm:mati-intersection there is a matching of this size, and a matching is never larger than a vertex cover. So $\nu(G) = \beta(G)$, and we have proved the theorem of Kőnig again (@thm:konig). It says that for two partition matroids with the limits 1 the set $S$ can be read as a set of vertices.

The theorem of Hall (@thm:hall) follows too, and we can prove more. Rado found the following form in 1942 [@rado1942]. The numbers that we choose must not only be different. They must form an independent set.

::: proposition prop:mati-rado (Rado: independent representatives) {lean="none: Mathlib has Hall's theorem, not Rado's"}
Let $A_1, \dots, A_n$ be subsets of $E$, and let $M$ be a matroid on $E$ with the rank function $r$. There are different elements $a_1 \in A_1, \dots, a_n \in A_n$ such that $\{a_1, \dots, a_n\}$ is independent if and only if
$$ r \Big( \bigcup_{i \in J} A_i \Big) \ge \lvert J \rvert \qquad \text{for each } J \subseteq \{1, \dots, n\} . $$
:::

::: proof
If the elements exist, then the union for $J$ contains the independent set of the $a_i$ with $i \in J$, and the condition holds.

For the converse let $P$ be the set of all pairs $(i, e)$ with $e \in A_i$. On $P$ we take two matroids. In $M_1$ each number $i$ may occur in at most one pair. In $M_2$ a set of pairs is independent if its second entries are all different and form an independent set of $M$. This is a matroid: we replaced each element $e$ by parallel copies, and the rank of a set of pairs is $r$ of the set of its second entries. We look for a common independent set with $n$ pairs.

Let $S \subseteq P$, and let $J$ be the set of the numbers $i$ that do not occur in $S$. Then $r_1(S) = n - \lvert J \rvert$. The set $P \setminus S$ contains all pairs $(i, e)$ with $i \in J$, so $r_2(P \setminus S) \ge r(\bigcup_{i \in J} A_i) \ge \lvert J \rvert$. The sum is at least $n$, and @thm:mati-intersection gives the $n$ pairs.
:::

If all subsets of $E$ are independent, then $r(S) = \lvert S \rvert$, and this is the theorem of Hall. If $M$ is itself a partition matroid or a transversal matroid, we get conditions for two families at the same time (@exr:mati-common-representatives).

::: check chk:mati-intersection
1. Find a set $S$ which proves that the opening graph has no common independent set with six elements.
2. Let $M_1 = M_2$. What does the theorem say, and which $S$ gives the minimum?
3. Let $M_2 = M_1^*$. Show that a common base exists if and only if $E$ is the union of two disjoint bases of $M_1$.
4. In the graph of @fig:mati-certificate, which $k$ and which colors violate the condition of @cor:mati-rainbow?
:::
