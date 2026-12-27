---
title: The algorithm of Christofides and Serdyukov
---

## Repair only what is broken

Why did we double the tree? An Euler circuit needs an even degree at each vertex. But look at the tree of the map. The degrees of A to H are 1, 4, 2, 2, 2, 1, 1, 1. The towns B, C, D and E are in order already. Only A, F, G and H have an odd degree. To double all seven roads costs 31 km. We only need to give one more edge to each of these four towns.

Which edges are cheapest? Try it with the table of Section 12.1 before you read on. The four towns can be paired in three ways:
$$ AF + GH = 11 + 12 = 23, \qquad AG + FH = 15 + 14 = 29, \qquad AH + FG = 5 + 6 = 11 . $$
So we add AH and FG. The tree and the two pairs have the length $31 + 11 = 42$, and now each degree is even. An Euler circuit from A is A, B, E, D, G, F, C, B, H, A. The shortcuts leave out the second visit of B, and the tour is A, B, E, D, G, F, C, H.

::: algorithm alg:trsp-christofides (Christofides and Serdyukov) {lean="none: the statement is about an algorithm; checked by the Go tests"}
Input: a set $V$ with $n \ge 3$ vertices and costs $c \ge 0$ with the triangle inequality.

1. Find a cheapest spanning tree $T$.
2. Let $S$ be the set of the vertices with an odd degree in $T$. Find a cheapest [[perfect-matching|perfect matching]] $M$ of the complete graph on $S$.
3. Put the edges of $T$ and of $M$ together. An edge that is in both counts twice. Find an Euler circuit $W$ of this multigraph.
4. Return the vertices in the order of their first visits in $W$.
:::

This is the **Christofides-Serdyukov algorithm**. The number of vertices with an odd degree is even in every graph, since the sum of all degrees is twice the number of edges. So a perfect matching on $S$ exists. And $S$ is not empty, because a tree with an edge has leaves. @fig:trsp-christofides shows the four steps.

::: figure fig:trsp-christofides {fig=c7-trsp-christofides width=0.98}
The algorithm on the eight towns. (a) The cheapest spanning tree. The squares are the four towns with an odd degree. (b) The cheapest perfect matching on these towns, AH and FG, as dashed lines. (c) The Euler circuit of 42 km. The numbers give its order. (d) The tour. The shortcut from C to H passes the town B.
:::

## Half of a tour

The cost of the matching is the only new thing in the analysis. It is at most half of a best tour. Do you see why? Take a best tour and look only at the towns of $S$, as in @fig:trsp-matching-half.

::: theorem thm:trsp-christofides (Christofides 1976, Serdyukov 1978) {lean="none: Mathlib has no minimum spanning trees or matchings with costs; checked by the Go tests"}
@alg:trsp-christofides returns a tour of cost at most
$$ \Bigl( \frac32 - \frac1n \Bigr) \operatorname{opt} . $$
So it has the ratio $\frac32$ for the metric travelling salesman problem. It needs $O(n^4)$ steps.
:::

::: proof
*The answer is a tour.* The multigraph of step 3 is connected, because it contains $T$. A vertex of $S$ has an odd degree in $T$ and gets one edge of $M$. The other vertices have an even degree in $T$ and get none. So all degrees are even, and an Euler circuit $W$ exists by @thm:euler-trail. It visits all vertices. By @lem:trsp-shortcut the first visits form a tour of cost at most $c(W) = c(T) + c(M)$.

*The tree.* A best tour without its most expensive edge is a spanning tree, so $c(T) \le (1 - \frac1n) \operatorname{opt}$.

*The matching.* Let $C$ be a best tour. List the vertices of $S$ in their order on $C$: $s_1, s_2, \dots, s_{2q}$. By @lem:trsp-shortcut the closed walk along this list costs at most $c(C) = \operatorname{opt}$. Its steps fall into two sets, which take turns:
$$ M_1 = \{s_1 s_2, \ s_3 s_4, \ \dots, \ s_{2q-1} s_{2q}\}, \qquad M_2 = \{s_2 s_3, \ s_4 s_5, \ \dots, \ s_{2q} s_1\} . $$
Both are perfect matchings on $S$. For $q = 1$ both are the same edge, and the walk uses it twice. We have $c(M_1) + c(M_2) \le \operatorname{opt}$, so one of the two costs at most $\frac12 \operatorname{opt}$. The matching $M$ is a cheapest one, so $c(M) \le \frac12 \operatorname{opt}$. The sum is at most $(1 - \frac1n + \frac12) \operatorname{opt}$.

*The time.* The tree needs $O(n^2)$ steps. The matching needs $O(n^4)$ steps by @thm:wmat-edmonds-weighted, because the complete graph on $S$ has at most $n^2/2$ edges. The multigraph has at most $n - 1 + n/2$ edges, and the rest is linear in this number.
:::

::: figure fig:trsp-matching-half {fig=c7-trsp-matching-half width=0.9}
A best tour with 38 km, drawn as a circle, and the four towns A, F, G, H of $S$ as squares. The closed walk A, F, G, H uses shortcuts and has $11 + 6 + 12 + 5 = 34$ km. Its steps fall into two perfect matchings: the solid lines AF, GH with 23 km, and the dashed lines FG, HA with 11 km.
:::

On the map the bound for the tree is $31 \le \frac78 \cdot 38 = 33.25$, and the bound for the matching is $11 \le 19$. The tour has 42 km, and the theorem promises at most $\frac{11}{8} \cdot 38 = 52.25$.

## Where the triangle inequality is used

The proof uses the inequality in two places, and each one is a use of @lem:trsp-shortcut. The first place is the end of the algorithm, when the Euler circuit becomes a tour. The second place is the proof about the matching, when the best tour becomes a closed walk on $S$. The algorithm itself never sees this second walk.

If the costs come from a graph with missing roads, there is a second way to say what $M$ does. The two pairs AH and FG stand for shortest paths, and the edges of these paths form a cheapest $T$-join for the set $S$ (@thm:wmat-t-join). We come back to this in Section 12.5. There a matching is compared with a linear program, and $T$-joins make this possible.

::: pitfall pit:trsp-matching-all (The matching is not for all towns)
A cheapest perfect matching on all eight towns has the roads AH, BE, CF and DG with 18 km. It does not help. Together with the tree it makes the degrees 2, 5, 3, 3, 3, 2, 2, 2, and there is no Euler circuit. Only the towns with an odd degree get an edge, and their number is even also when $n$ is odd.
:::

## The program

The package `examples/C7/tour` puts the steps together. The tree comes from Chapter 3 and the matching from Section 5.9.

```go file=examples/C7/tour/christofides.go region=christofides
n := len(d)
s := Steps{Tree: tree}
s.Odd = Odd(n, s.Tree)
s.Match = CheapestMatching(d, s.Odd)
s.Walk = Euler(n, slices.Concat(s.Tree, s.Match), 0)
s.Tour = Shortcut(s.Walk)
return s
```

The function `Euler` joins closed walks until all edges are used, as in the algorithm of Hierholzer (@alg:hierholzer). The order of the edges decides which Euler circuit it finds, and different circuits can give different tours. On the map the circuit of the program gives ABEDGFCH with 42 km, and the circuit A, B, C, F, G, D, E, B, H, A gives ABCFGDEH with 38 km. One could try more circuits and keep the best tour. The theorem holds for each of them.

The tour is easy to improve. Take the tour A, B, E, D, G, F, C, H and turn the part E, D, G, F, C around. Then BC and EH replace BE and CH, and the length falls by $4 + 9 - 5 - 4 = 4$ km. The result ABCFGDEH has 38 km. In the plane such a change removes a crossing of two lines (@exr:trsp-crossing). But the theorem does not get a better number from this step.

::: check chk:trsp-christofides
1. A cheapest spanning tree is a path with $n \ge 3$ vertices. What does the algorithm return?
2. A cheapest spanning tree is a star with $n - 1$ leaves, and $n$ is even. How many edges has $M$?
3. Where does the proof break if some costs violate the triangle inequality?
4. The algorithm returns a tour of 150 km for some map with 100 towns. What is the smallest possible length of a best tour?
:::
