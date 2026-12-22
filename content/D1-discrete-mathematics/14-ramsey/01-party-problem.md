---
title: The party problem
---

Put the six people of the party on the vertices of the complete graph $K_6$. Draw the edge between two people in red if they have met before, and in blue if they are strangers. Three people who all know each other are a red triangle, and three mutual strangers are a blue triangle. So the party problem is a question about colorings of the edges of $K_6$.

## Colorings of the edges

::: definition def:monochromatic (Coloring of the edges, monochromatic)
Let $n \ge 1$ and $r \ge 1$. A coloring of the edges of $K_n$ with $r$ colors is a function $c$ from the set of edges of $K_n$ to $\{1, \dots, r\}$. A set $S$ of vertices is **monochromatic** in the color $i$ if each edge with both ends in $S$ has the color $i$. If $|S| = s$, we call $S$ a $K_s$ in the color $i$. A monochromatic triangle is a monochromatic set of 3 vertices.
:::

::: lean def:monochromatic
:::

With two colors we call them red and blue. A set of one vertex has no edges, so it is monochromatic in each color.

::: pitfall pit:ram-not-proper (Not a proper edge coloring)
The colorings of this chapter have no condition. Two edges with a common end may have the same color, and they usually do. The edge colorings of @def:edge-coloring in Chapter 13 are different: there, edges with a common end must have different colors.
:::

A coloring of the edges of $K_n$ in red and blue is the same thing as a graph $G$ on the $n$ vertices. The red edges are the edges of $G$, and the blue edges are the edges of its complement $\overline{G}$ (@def:complement-graph). A red $K_s$ is a clique of size $s$ in $G$, and a blue $K_t$ is an independent set of size $t$ in $G$ (@def:col-clique-independent). We use both languages. The colors make the symmetry between the two cases visible, and graphs connect the results to Chapter 13.

## Six people are enough

::: theorem thm:r33 (The party problem)
Each coloring of the edges of $K_6$ in red and blue has a monochromatic triangle.
:::

::: proof
Fix a vertex $v$. It has 5 edges, and each of them is red or blue. By the general pigeonhole principle (@thm:pigeonhole-general), at least $\lceil 5/2 \rceil = 3$ of them have the same color. Say that the edges from $v$ to $a$, $b$ and $c$ are red; the other case is the same with the colors swapped. Look at the three edges $ab$, $bc$ and $ac$. If one of them is red, say $ab$, then $v$, $a$ and $b$ form a red triangle. If none of them is red, then $a$, $b$ and $c$ form a blue triangle.
:::

::: lean thm:r33
:::

@fig:k6-coloring shows the proof on one coloring. The argument does not find the triangle by a search. It looks at one vertex, and the pigeonhole principle points to three of its neighbours.

In the language of graphs, @thm:r33 says: every graph on 6 vertices has a triangle, or its complement has a triangle. For example, the cycle $C_6$ has no triangle, and its complement contains the triangles $\{1, 3, 5\}$ and $\{2, 4, 6\}$.

## Five people are not enough

The theorem fails for $K_5$. @fig:k5-no-triangle shows a coloring of the edges of $K_5$ with no monochromatic triangle.

::: figure fig:k5-no-triangle {fig=d1-k5-no-triangle width=0.85}
A coloring of the edges of $K_5$ with no monochromatic triangle. (a) The red edges form the pentagon, a cycle $C_5$. (b) The blue edges form the pentagram, another cycle $C_5$. (c) Both together. A cycle of length 5 has no triangle, so neither color has one.
:::

::: example ex:ram-k5 (The pentagon and the pentagram)
Put the vertices $0, 1, 2, 3, 4$ on a circle. Color the edge $\{i, j\}$ red if $j - i \equiv \pm 1 \pmod 5$, and blue if $j - i \equiv \pm 2 \pmod 5$. The red edges form the cycle $0, 1, 2, 3, 4$, and the blue edges form the cycle $0, 2, 4, 1, 3$. A triangle $\{i, j, k\}$ in a cycle of length 5 would need three vertices that are pairwise neighbours on the cycle, and a cycle of length 5 has no such three. So neither color has a triangle.
:::

So 6 is the least number of people for which the statement of the party problem holds. In the language of Section 2, this is $R(3, 3) = 6$.

The coloring of @ex:ram-k5 is the only one of its kind, up to the names of the vertices. Take any coloring of $K_5$ with no monochromatic triangle. If a vertex had three red edges, the proof of @thm:r33 would find a monochromatic triangle among its neighbours and itself. So each vertex has at most two red edges and at most two blue edges. It has four edges, so it has exactly two of each. Then the red graph is 2-regular on 5 vertices, so it is a union of disjoint cycles. Each cycle has at least 3 vertices, and 5 is not a sum of two or more numbers that are each at least 3. So the red graph is a single cycle of length 5, and so is the blue graph.

## More triangles

@thm:r33 gives one monochromatic triangle. A coloring of $K_6$ has in fact at least two (@exr:ram-goodman). For larger complete graphs the count grows. In each coloring of the edges of $K_n$, roughly a quarter of all triangles or more are monochromatic. A. W. Goodman found the exact minimum in 1959 [@goodman1959].

::: check chk:ram-party
1. Color the edges of $K_6$ on the vertices $1, \dots, 6$: the edge $\{i, j\}$ is red if $i + j$ is even. Find a monochromatic triangle.
2. Seven people meet. Show that there are three mutual acquaintances or three mutual strangers, by @thm:r33.
3. In the coloring of @ex:ram-k5, how many red edges and how many blue edges meet at each vertex?
:::
