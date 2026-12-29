---
title: Two lists
---

We start with two lists and one question. The first list comes from linear algebra, the second from graph theory. Put them side by side, and they agree. The aim of the chapter is to find out what the two lists have in common, and why a list made at random does not have it.

## Five vectors

Take the five vectors of $\mathbb{Q}^3$ in @fig:mtd-two-lists:
$$ a = (1,0,0), \quad b = (0,1,0), \quad c = (1,1,0), \quad d = (0,0,1), \quad e = (1,1,1). $$ {#eq:mtd-five-vectors}
Which subsets of $\{a, b, c, d, e\}$ are linearly independent? The empty set is independent. Each single vector is independent, since no vector is zero. Each pair is independent, since no vector is a multiple of another. No set of four vectors is independent, since the space has dimension 3. That leaves the ten sets of three vectors. Two relations hold:
$$ a + b = c, \qquad c + d = e . $$ {#eq:mtd-two-relations}
So $\{a, b, c\}$ and $\{c, d, e\}$ are dependent. The other eight sets of three vectors are independent. For example, $\{a, b, d\}$ is the standard basis, and for $\{a, b, e\}$ the determinant of the three vectors is $1$. In total the list of independent sets has
$$ 1 + 5 + 10 + 8 = 24 $$
members: all sets with at most two elements, and the eight sets of three elements other than $abc$ and $cde$. Here and below we write $abd$ for $\{a, b, d\}$ when no confusion can arise.

## Five edges

Now take the graph on the right of @fig:mtd-two-lists. It has the vertices $1, 2, 3, 4$ and five edges:
$$ a = 12, \quad b = 13, \quad c = 23, \quad d = 24, \quad e = 34 . $$
It is the complete graph $K_4$ without the edge $14$. Which sets of edges contain no [[graph-cycle|cycle]]? A set of edges with no cycle is a [[forest|forest]]. The graph has three cycles: the triangle $abc$ on the vertices $1, 2, 3$, the triangle $cde$ on the vertices $2, 3, 4$, and the cycle $abde$ of length 4 through $1, 2, 4, 3$. A forest on four vertices has at most three edges (@prop:tree-forest-edges). So the forests are the sets with at most two edges, and the sets of three edges that are not one of the two triangles. That is the same list of 24 sets as for the vectors.

This is not luck. The vectors were chosen to fit the graph. Give each vertex $i$ the unit vector $u_i$ of $\mathbb{Q}^4$, and give the edge $ij$ with $i < j$ the vector $u_j - u_i$. Then a set of edges is a forest exactly when its vectors are independent, as @sec:mtd-independence proves. The five vectors @eq:mtd-five-vectors are a shorter code for the same pattern: the relations @eq:mtd-two-relations correspond to the two triangles, and their sum $a + b + d = e$ corresponds to the cycle $abde$.

## What the lists have in common

Both lists contain the empty set, and both are closed under subsets: a subset of an independent set is independent, and a subset of a forest is a forest. Many lists have these two properties. Here is a list on three elements $x, y, z$ that has both:
$$ \{\, \emptyset, \ \{x\}, \ \{y\}, \ \{z\}, \ \{y, z\} \,\}. $$ {#eq:mtd-bad-list}
It is the list of the sets of edges with no common end in the path $y\,x\,z$ with three edges, where $x$ is the middle edge. These sets are the [[matching|matchings]] of the path. The list fails a third law, which the two lists above obey. In the list @eq:mtd-bad-list, the set $\{x\}$ cannot grow: neither $y$ nor $z$ can join it. But the larger set $\{y, z\}$ is also on the list.

For vectors this cannot happen. If $I$ and $J$ are independent and $J$ has more vectors than $I$, then some vector of $J$ is not in the span of $I$, and we can add it to $I$. For forests it cannot happen either. A forest with more edges has fewer components (@prop:tree-forest-edges), so some edge of $J$ joins two components of $I$ and does not close a cycle. This is the third law: *a smaller member of the list can always grow with an element of a larger member*. A list with the three laws is a matroid. The word comes from Whitney, who studied the two examples of this section [@whitney1935].

The third law has a strong effect. In the list @eq:mtd-bad-list, the maximal members $\{x\}$ and $\{y, z\}$ have different sizes. In a matroid all maximal members have the same size, as for bases of a vector space. And in @sec:mtd-greedy we will see that the third law is exactly what a greedy choice needs. Give the edges $x, y, z$ the weights $3, 2, 2$. A greedy choice takes the heaviest element $x$ first and then is stuck with weight 3, but the matching $\{y, z\}$ has weight 4.

::: check chk:mtd-opening

1. Which of the ten sets of three edges of the graph in @fig:mtd-two-lists are spanning trees? Compare with the sets of three vectors.
2. Replace $e = (1,1,1)$ by $e' = (1,0,1)$. Which sets of three vectors are now dependent? Find a graph with four vertices and five edges with the same list.
3. Show that the list $\{\emptyset, \{x\}, \{y\}\}$ obeys the third law, and that the list $\{\emptyset, \{x\}, \{y\}, \{x, y\}, \{z\}\}$ does not.
:::
