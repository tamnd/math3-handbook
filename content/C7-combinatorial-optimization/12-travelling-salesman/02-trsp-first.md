---
title: What cannot be done, and a first ratio
---

## Four towns and a bad road

Four towns lie in a row. The costs are $AB = BC = CD = 1$, $AC = BD = 2$ and $AD = M$ with a large number $M$. There are three tours. ABCD costs $3 + M$, ACBD costs $5 + M$, and ABDC costs $1 + 2 + 1 + 2 = 6$. Now start in A and go always to the nearest new town. You walk to B, to C and to D, and then only the bad road is left. The result costs $3 + M$ against 6. For $M = 6000$ this is a thousand times too much.

The costs are strange here. From A to D there is a way over B and C that costs only 3, so why should anybody pay $M$? If the costs satisfy the [[triangle-inequality|triangle inequality]], this cannot happen: $M \le 3$.

## Without the triangle inequality

The bad road is more than a bad example. It kills every fast algorithm that wants to promise a ratio.

::: proposition prop:trsp-no-ratio (No ratio for all costs) {lean="none: NP-hardness of concrete problems is not in Mathlib"}
Let $\rho$ be a function that gives an integer $\rho(n) \ge 1$ for each $n$ and that can be computed in time polynomial in $n$, for example $\rho(n) = 2^n$. If P $\neq$ NP, then there is no polynomial algorithm that returns, for each complete graph with $n \ge 3$ vertices and costs $c \ge 0$, a tour of cost at most $\rho(n) \cdot \operatorname{opt}$.
:::

::: proof
Suppose that such an algorithm exists. We use it to decide if a graph $G$ with $n \ge 3$ vertices has a [[hamiltonian-cycle|Hamiltonian cycle]]. Give each pair of vertices a cost: 1 if the pair is an edge of $G$, and $\rho(n) \, n + 1$ if it is not. The number $\rho(n)$ is computed in polynomial time, so it has only polynomially many digits, and the instance has polynomial size.

If $G$ has a Hamiltonian cycle, then $\operatorname{opt} = n$, and the algorithm returns a tour of cost at most $\rho(n) \, n$. This tour contains no expensive pair, so all its pairs are edges of $G$. If $G$ has no Hamiltonian cycle, every tour contains an expensive pair. So we run the algorithm and look at its tour. $G$ has a Hamiltonian cycle if and only if the tour uses only edges of $G$. This decides an NP-complete problem (@thm:ckl-hamiltonian, @prop:ckl-undirected) in polynomial time, and then P $=$ NP.
:::

The proof says nothing about costs with the triangle inequality. There the two costs 1 and $\rho(n) \, n + 1$ cannot stand together. So we now take this inequality as a rule of the problem.

::: definition def:trsp-metric (Metric travelling salesman problem) {lean="none: Mathlib has no optimization problems over tours"}
An instance of the **metric travelling salesman problem** is a finite set $V$ with $n \ge 3$ elements and a cost $c(uv) \ge 0$ for each pair of different elements, such that
$$ c(uw) \le c(uv) + c(vw) \qquad \text{for all different } u, v, w \in V . $$ {#eq:trsp-triangle}
A *tour* is a cycle in the complete graph on $V$ that contains all vertices. The task is to find a tour $C$ with the smallest cost $c(C)$, the sum of the costs of its $n$ edges. This smallest cost is $\operatorname{opt}$.
:::

The costs do not depend on the direction, and different elements can have the cost 0. The elements are towns in our stories, and vertices in the statements. The decision form is still NP-complete, because the costs 1 and 2 always satisfy @eq:trsp-triangle, and a graph has a Hamiltonian cycle if and only if some tour uses only pairs of cost 1.

A road map with missing roads is no problem. If the graph is connected, take for $c(uv)$ the length of a shortest way from $u$ to $v$, the [[metric-closure-of-a-graph|metric closure]]. By @prop:gopt-metric-closure a tour then stands for a closed walk on the roads of the same length. This walk can go through a town twice, as our driver does on her way from C to H.

## Shortcuts

A *closed walk* is a list $w_1, w_2, \dots, w_k$ of vertices. It goes from each one to the next, and from $w_k$ back to $w_1$. It can visit a vertex many times, and its cost is the sum of the $k$ steps. We set $c(vv) = 0$, so a step can also stand still. Then @eq:trsp-triangle holds for all $u, v, w$, also if some of them are equal, since the costs are not negative.

::: lemma lem:trsp-shortcut (Shortcuts) {lean="none: the exercise exr:trsp-lean-shortcut proves the inequality for lists of points in Lean"}
Let $W$ be a closed walk, and let $S$ be a nonempty set of vertices that $W$ visits. List the vertices of $S$ in the order of their first visits. The closed walk along this list costs at most $c(W)$.
:::

::: proof
We use induction on the number $k$ of the vertices in the list $W$. If $k = \lvert S \rvert$, then $W$ visits each vertex of $S$ exactly once and nothing else, and $W$ is the list that we want. Let $k > \lvert S \rvert$. Then some entry $w_i$ of the list is outside $S$, or it is a later visit of a vertex of $S$. Take it out of the list. Let $u$ be the entry before $w_i$ and $v$ the entry after it, where the list is read as a circle. The two steps from $u$ to $w_i$ and from $w_i$ to $v$ are replaced by one step from $u$ to $v$, and $c(uv) \le c(u w_i) + c(w_i v)$. So the new walk costs at most $c(W)$. It has $k - 1$ entries and the same order of first visits in $S$. By the induction hypothesis the walk along the list costs at most as much as the new walk.
:::

For $S = V$ the result is a tour. In the program the shortcuts are a short loop.

```go file=examples/C7/tour/tour.go region=shortcut
var tour []int
for _, v := range walk {
    if !slices.Contains(tour, v) {
        tour = append(tour, v)
    }
}
return tour
```

## A doubled tree

A tour without one of its edges is a spanning tree. So a cheapest spanning tree costs at most as much as a tour, and we can find one fast. How do we make a tour from a tree? Walk around it. If you use each edge once in each direction, you visit all vertices and come back.

::: theorem thm:trsp-double-tree (The doubled tree) {lean="none: Mathlib has no minimum spanning trees with costs"}
Let $T$ be a cheapest spanning tree of an instance of the metric travelling salesman problem. Take each edge of $T$ twice, follow an Euler circuit of this multigraph, and take the shortcuts. The result is a tour of cost at most
$$ 2 c(T) \le \Bigl( 2 - \frac 2n \Bigr) \operatorname{opt} . $$
The method needs $O(n^2)$ steps.
:::

::: proof
The multigraph with each edge of $T$ twice is connected, and each vertex has twice its degree in $T$, an even number. So it has an [[eulerian-circuit|Eulerian circuit]] by @thm:euler-trail. The circuit is a closed walk $W$ through all vertices, and $c(W) = 2 c(T)$. By @lem:trsp-shortcut the shortcuts give a tour of cost at most $2 c(T)$.

Let $C$ be a tour with the cost $\operatorname{opt}$. The most expensive edge of $C$ costs at least the mean $\operatorname{opt} / n$. Without this edge $C$ is a path through all vertices, which is a spanning tree. So $c(T) \le (1 - \frac1n) \operatorname{opt}$.

The algorithm of Prim (@alg:prim) finds $T$ in $O(n^2)$ steps for a complete graph with $n$ vertices. The multigraph has $2n - 2$ edges, and the circuit and the shortcuts need $O(n)$ steps, if we mark the visited vertices.
:::

::: example ex:trsp-double-map (The eight towns)
A cheapest spanning tree of the map has the roads BE, BH, DE, DG, AB, BC and CF, with the length 31. The walk around it from A is
$$ A, B, E, D, G, D, E, B, H, B, C, F, C, B, A \qquad \text{with } 62 \text{ km}. $$
The first visits have the order A, B, E, D, G, H, C, F. This tour has $5 + 4 + 4 + 4 + 12 + 9 + 5 + 11 = 54$ km. @fig:trsp-double-tree shows the three steps. The bound of the theorem is $(2 - \frac14) \cdot 38 = 66.5$.
:::

::: figure fig:trsp-double-tree {fig=c7-trsp-double-tree width=0.98}
The eight towns. (a) A cheapest spanning tree with 31 km. (b) The closed walk along the tree, which uses each road twice and has 62 km. The numbers give the order of its steps. (c) The tour A, B, E, D, G, H, C, F with 54 km. The dashed lines are the pairs that replace two or more steps of the walk.
:::

The number 2 is the best one for this method. In @exr:trsp-double-tight a star with a rim makes the tour almost twice as long as the best one.

## Two simple rules

Our driver uses the rule of the *nearest neighbor*. On the map the result depends on the start.

| Start | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Length of the tour | 42 | 38 | 48 | 38 | 48 | 50 | 38 | 38 |

Four starts find a shortest tour. But the rule gives no constant ratio. In the worst case its tour is longer than the best one by a factor that grows like $\log n$, and never by more [@rosenkrantzstearnslewis1977]. The last steps are the reason. The rule leaves some towns behind, and in the end it has to collect them.

The rule of *nearest insertion* starts with one town. It always takes a town that is nearest to the towns of the present round trip, and puts it into the place where the length grows least. From A it takes B, E, D, G, H, C and F, and the round trip grows as 10, 18, 24, 32, 34, 40, 42. This rule has the ratio 2, because its tour costs at most twice a cheapest spanning tree (@exr:trsp-insertion).

::: check chk:trsp-first
1. In the example with four towns, let $M = 3$. Which tours are the best ones now?
2. Why does the proof of @prop:trsp-no-ratio need that $\rho(n)$ has only polynomially many digits?
3. A closed walk visits the towns in the order A, B, C, B, D, A, E. Which tour do the shortcuts give? Which steps are replaced?
4. A cheapest spanning tree of some map with ten towns has 90 km. Give a lower and an upper bound for the shortest tour.
:::
