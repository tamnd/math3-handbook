---
title: Exercises
---

::: exercise exr:mati-double-edge-ranks {level=1}
A graph has the vertices 1, 2, 3, two parallel edges $a, b$ between 1 and 2, an edge $c = 23$ and an edge $d = 13$. Find the rank of all 16 sets of edges, all circuits and all bases.
:::

::: exercise exr:mati-cycle-dual {level=1}
Let $M$ be the matroid of a cycle with $n \ge 2$ edges. Find the bases, the rank function and the circuits of $M^*$. Of which graph is $M^*$ the matroid?
:::

::: exercise exr:mati-not-a-matroid {level=1}
A path has the three edges $a, b, c$ in this order. Call a set of edges independent if it is a matching. Show that this is not a matroid. Give weights for which the greedy algorithm fails, and write the family as the common independent sets of two partition matroids.
:::

::: exercise exr:mati-arboricity-k7 {level=1}
Show that the arboricity of $K_7$ is 4, and find four forests that cover it. What is the arboricity of $K_n$?
:::

::: exercise exr:mati-circuit-elimination {level=2}
Let $C_1 \neq C_2$ be two circuits of a matroid with a common element $e$.

1. Show that $(C_1 \cup C_2) - e$ contains a circuit.
2. Let $f \in C_1 \setminus C_2$. Show that some circuit in $(C_1 \cup C_2) - e$ contains $f$.
:::

::: exercise exr:mati-rank-to-independent {level=2}
Let $r$ be a function with the three properties of @thm:mati-rank-axioms, and call $S$ independent if $r(S) = \lvert S \rvert$. Show that this gives a matroid, and that $r$ is its rank function. Begin with $r(S + e) \le r(S) + 1$, and then prove @lem:mati-no-gain from the three properties.
:::

::: exercise exr:mati-common-representatives {level=2}
Let $A_1, \dots, A_n$ and $B_1, \dots, B_n$ be subsets of $E$. We write $A(I)$ for the union of the $A_i$ with $i \in I$, and $B(J)$ in the same way. We look for $n$ different elements that represent the sets $A_i$, one for each $i$, and in some other order also the sets $B_j$.

1. Show with @prop:mati-rado and the matroid of @exr:mati-transversal: they exist if and only if $\lvert A(I) \cap B(J) \rvert \ge \lvert I \rvert + \lvert J \rvert - n$ for all $I, J \subseteq \{1, \dots, n\}$.
2. A class of $nd$ children is divided into $n$ teams of $d$ children for sports, and in another way into $n$ teams of $d$ children for music. Show that $n$ children can be chosen so that each team of both kinds has one of them.
:::

::: exercise exr:mati-arborescence {level=2}
Let $D$ be a digraph with $n$ vertices and a root $r$. Describe the arborescences with the root $r$ as the common bases of a graphic matroid and a partition matroid. Then derive from @cor:mati-common-base that such an arborescence exists if each vertex can be reached from $r$.
:::

::: exercise exr:mati-greedy-half {level=2}
Let $w \ge 0$ be weights, and let $M_1$, $M_2$ be matroids on $E$. Go through the elements with decreasing weight, and take an element if the set stays independent in both matroids. Show that the result has at least half of the weight of a heaviest common independent set. Find an example where it has not much more than half.
:::

::: exercise exr:mati-red-edges {level=2}
Each edge of a connected graph is red or blue. Let $p$ be the smallest and $q$ the largest number of red edges in a spanning tree. Show that for each $k$ with $p \le k \le q$ there is a spanning tree with exactly $k$ red edges. Find formulas for $p$ and $q$ with the rank function.
:::

::: exercise exr:mati-dual-minors {level=2}
Show that $(M \setminus S)^* = M^* / S$ and $(M / S)^* = M^* \setminus S$ for each matroid $M$ on $E$ and each $S \subseteq E$. What does this say about the edge $e$ of a plane graph and the edge $e^*$?
:::

::: exercise exr:mati-edge-connected {level=2}
Let $G$ be a $2k$-edge-connected graph. Show that $G$ has $k$ spanning trees without a common edge, and that this is still true after the removal of any $k$ edges. For $k \ge 2$ find a $(2k - 1)$-edge-connected graph without $k$ such trees.
:::

::: exercise exr:mati-shannon {level=3 source=lehman1964}
Two players, Cut and Join, play on a connected graph with at least two vertices. They move by turns, and Cut begins. Cut removes an edge that is not fixed. Join fixes an edge, and nobody can remove it later. Join wins if in the end the fixed edges contain a spanning tree. Show that Join has a winning strategy if and only if the graph has two spanning trees without a common edge.
:::

::: exercise exr:mati-base-exchange-edges {level=3}
Let $B \neq B'$ be bases of a matroid.

1. Let $x \in B \setminus B'$. Show that there is an element $y \in B' \setminus B$ such that $B - x + y$ and $B' - y + x$ are both bases.
2. Show that the segment from $\chi^B$ to $\chi^{B'}$ is an edge of the base polytope of @cor:mati-bases if and only if $\lvert B \setminus B' \rvert = 1$.
:::

::: exercise exr:mati-transversal {level=3}
Let $G$ be a bipartite graph with the sides $X$ and $Y$. Write the family of the sets $I \subseteq X$ that some matching covers as a union of $\lvert Y \rvert$ matroids of rank at most 1. Conclude that it is a matroid, find its rank function, and derive the theorem of Hall.
:::

::: exercise exr:mati-weighted-algorithm {level=4}
This exercise proves that the algorithm of Section 8.8 is correct. Let $I$ be a common independent set with $k$ elements, and let $w = w_1 + w_2$. For $i = 1, 2$ let $I$ have the largest weight $w_i$ among the independent sets of $M_i$ with $k$ elements. For $I = \emptyset$ take $w_1 = w$. Let an arc $y \to x$ of $M_1$ have the length $w_1(y) - w_1(x)$, and let an arc $x \to y$ of $M_2$ have the length $w_2(y) - w_2(x)$.

1. Show that these lengths are not negative. For a path from a start $x_0$ to an end $x_m$ add $-w_1(x_0) - w_2(x_m)$ to the sum of its arcs. Show that you get the length of Section 8.8.
2. Let $d(e)$ be the minimum, over all paths from a start $x_0$ to $e$, of $-w_1(x_0)$ plus the sum of the arcs. Take a large number if no path exists. Put $w_1' = w_1 + d$ and $w_2' = w_2 - d$. Show that $w_1'(x) \le w_1'(y)$ for each arc $y \to x$ and $w_2'(x) \le w_2'(y)$ for each arc $x \to y$, with equality on the path of the algorithm.
3. Let an end be reachable. Show that $w_1'(x) \le 0$ for each start $x$, and $w_1'(y) \ge 0$ for each $y \in I$. Conclude that no independent set of $M_1$ has a larger weight $w_1'$ than $I$. What is the corresponding statement for $M_2$?
4. Let the path have the smallest length, and among such paths the fewest arcs. Show with @lem:mati-exchange that $I'$ is independent in both matroids.
5. Show that $I'$ is a heaviest common independent set with $k + 1$ elements, and that $w_1'$ and $w_2'$ prove it.
:::

::: exercise exr:mati-random-rainbow {level=2 compute=true}
Take random graphs with 10 vertices and $m$ edges, and give each edge one of 9 colors at random. Count for $m = 15, 20, 25, 30, 40$ how many of 1000 graphs are connected and have all 9 colors. How many of these have a spanning tree with all colors? How often does the greedy choice in the order of the edges find one?
:::

::: exercise exr:mati-lean-bound {level=2 lean=true}
Mathlib has the rank of a set $S$ in a matroid $M$ as `M.eRk S`. State and prove in Lean the easy half of @thm:mati-intersection: $\lvert I \rvert \le r_1(S) + r_2(E \setminus S)$ for each common independent set $I$ and each $S$.
:::

## Talk about it

- *Teach it.* Draw the opening graph with its colors for a friend. Let your friend choose lanes one by one until no lane fits. Then find a chain of exchanges together.
- A town wants rules for a fair choice of firms. Which rules are partition matroids? Which rules are too many?
- A certificate convinces somebody who does not trust your program. Where else do you want such a proof?
- Project: Take a network that you know, for example the paths of a park. How many spanning trees without a common edge does it have, and which partition is the reason?
