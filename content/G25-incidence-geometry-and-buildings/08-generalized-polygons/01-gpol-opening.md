---
title: Fifteen pairs
---

Take the six letters $1, 2, 3, 4, 5, 6$. A pair is a set of two letters, and we write $ab$ for the pair $\{a, b\}$. There are $15$ pairs. A splitting is a way to split the six letters into three pairs, such as $\{12, 34, 56\}$. There are $15$ splittings as well: the letter $1$ has $5$ possible partners, and then the four other letters split into two pairs in $3$ ways. We take the pairs as points and the splittings as lines, and a pair lies on a splitting if it is one of its three pairs. This is the polar space of @ex:shlt-doily. In this section we look at it through its [[incidence-graph|incidence graph]] (@def:plax-incidence-graph). We find two numbers, a diameter and a girth, and the rest of the chapter takes these two numbers as the axioms.

## Points and lines

Each splitting has three pairs, so each line has three points. The pair $12$ lies on the three splittings
$$ \{12, 34, 56\}, \qquad \{12, 35, 46\}, \qquad \{12, 36, 45\}, $$
one for each way to split $\{3, 4, 5, 6\}$ into two pairs. In the same way each point lies on three lines. The pairs of a splitting are disjoint. Conversely, two disjoint pairs $ab$ and $cd$ lie on exactly one splitting, $\{ab, cd, ef\}$, where $e$ and $f$ are the two other letters. So two different points are collinear if and only if they are disjoint pairs, and then they lie on exactly one common line. The geometry is a [[partial-linear-space|partial linear space]].

There is no triangle. Three points that are collinear in pairs are three disjoint pairs. They use all six letters, so they form a splitting, and they lie on one common line.

## One way from a point to a line

Let $p = ab$ be a point and let $L$ be a line that does not contain $p$. The letters $a$ and $b$ lie in different pairs of $L$, since otherwise $ab$ is a pair of $L$. So $L = \{ax, by, zw\}$, where $a, b, x, y, z, w$ are the six letters. The pairs $ax$ and $by$ meet $ab$, so they are not collinear with $p$. The pair $zw$ is disjoint from $ab$, and the line $\{ab, zw, xy\}$ joins $p$ to it. So $p$ is collinear with exactly one point of $L$.

In a projective plane, a point off a line is joined to each point of the line. Here there is exactly one way to go from $p$ to $L$: one line $M$ through $p$ and one point $x$ on $L$ such that $x$ lies on $M$. For $p = 12$ and $L = \{13, 25, 46\}$ the way is $M = \{12, 35, 46\}$ and $x = 46$.

## Diameter and girth

The incidence graph has $15 + 15 = 30$ vertices. Each line has three points, so it has $45$ edges, and each vertex lies on three of them. @fig:gpol-pairs draws this graph in layers, by the distance from the point $12$. The next example finds the layers.

::: example ex:gpol-pairs-layers (The layers from a pair)
We start at the point $12$, and we let $D_i$ be the set of the vertices at distance $i$ from it.

- $D_0 = \{12\}$.
- $D_1$ is the set of the three lines through $12$.
- $D_2$ is the set of the other points of these lines. These are $34, 56, 35, 46, 36, 45$, the six pairs of $\{3, 4, 5, 6\}$. So $D_2$ has $6$ elements.
- Each point of $D_2$ lies on three lines. One of them contains $12$, and the two others do not. A splitting that does not contain $12$ has $1$ and $2$ in different pairs, so it is $\{1x, 2y, zw\}$, and it contains exactly one pair of $D_2$, namely $zw$. So the $15 - 3 = 12$ lines that do not contain $12$ all lie in $D_3$, and each of them meets $D_2$ in exactly one point. So $D_3$ has $6 \cdot 2 = 12$ elements.
- The points that are left are the eight pairs $1x$ and $2x$ with $x \in \{3, 4, 5, 6\}$. Each of them lies on a line of $D_3$, so $D_4$ is the set of these $8$ points.

So the numbers of vertices at the distances $0, 1, 2, 3, 4$ are
$$ 1 + 3 + 6 + 12 + 8 = 30. $$
A permutation of the six letters maps pairs to pairs and splittings to splittings, so it is a collineation. It maps $12$ to any other pair. So the layers are the same from each point.

Now we start at the line $L = \{12, 34, 56\}$. Then $D_1$ is the set of its three points, and $D_2$ is the set of the $3 \cdot 2 = 6$ other lines through them. These six lines are different, because two lines meet in at most one point. Each of them has two points off $L$. These $12$ points are different: a point on two lines of $D_2$ would give a triangle with $L$, or two lines through two common points. So $D_3$ has $12$ elements, and these are all $15 - 3$ points off $L$. The $15 - 1 - 6 = 8$ lines that are left form $D_4$. So the layers from a line are $1, 3, 6, 12, 8$ as well.
:::

So each vertex has distance at most $4$ from each other vertex, and the distance $4$ occurs. The diameter of the graph is $4$. What is its girth? A cycle of length $4$ would give two points on two common lines, and a cycle of length $6$ would give a triangle. Neither exists. Here is a cycle of length $8$:
$$ 12, \ \{12, 34, 56\}, \ 34, \ \{34, 15, 26\}, \ 15, \ \{15, 24, 36\}, \ 36, \ \{36, 12, 45\}. $$
Its eight vertices are different, consecutive ones are incident, and the last line contains the first point $12$. So the girth is $8$, twice the diameter.

For a projective plane the diameter is $3$ and the girth is $6$, by @prop:plax-graph. The remark after that proposition shows that a connected graph in which each cycle has an even length has a girth of at most twice its diameter. So both geometries have the largest girth that their diameter allows. The next section takes this as a definition: a generalized $n$-gon is a geometry whose incidence graph has diameter $n$ and girth $2n$. The sentence "exactly one way from a point to a line" comes back in @prop:gpol-four as a second form of the definition for $n = 4$.

::: check chk:gpol-opening
1. Which point of the line $\{14, 26, 35\}$ is collinear with the point $12$, and which line joins them?
2. How many points have distance $4$ from the point $34$? Which are they?
3. Find a cycle of length $8$ through the points $12$ and $13$.
:::
