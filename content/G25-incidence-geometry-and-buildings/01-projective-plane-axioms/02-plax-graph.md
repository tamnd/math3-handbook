---
title: Points, lines and a graph
---

The deck has pictures and cards, and the plane has points and lines. We need a word for both, and a picture that does not prefer the points to the lines.

## Geometries

::: definition def:plax-geometry (Point-line geometry) {lean="none: Mathlib uses a Membership instance between two types; the tie waits for Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
A **point-line geometry** is a triple $(\mathcal{P}, \mathcal{L}, I)$ of a set $\mathcal{P}$ of points, a set $\mathcal{L}$ of lines that is disjoint from $\mathcal{P}$, and a relation $I \subseteq \mathcal{P} \times \mathcal{L}$. If $(P, L) \in I$, then we say that $P$ lies on $L$, or that $L$ contains $P$. Its dual is the geometry with $\mathcal{L}$ as points, $\mathcal{P}$ as lines, and the same relation read backwards.

An isomorphism from one geometry to another is a bijection of the points together with a bijection of the lines, such that $P$ lies on $L$ if and only if the image of $P$ lies on the image of $L$. An isomorphism of a geometry with itself is called a collineation.
:::

::: lean def:plax-geometry
:::

A line need not be a set of points. Two different lines can contain the same points, and a line can contain no point. In most geometries of this book this does not happen.

::: definition def:plax-partial-linear (Partial linear space) {lean="none: Mathlib has the class Configuration.Nondegenerate, which also asks for a point off each line; the tie waits for Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
A **partial linear space** is a point-line geometry in which each line contains at least two points, and two different points lie on at most one common line.
:::

::: lean def:plax-partial-linear
:::

In a partial linear space two different lines have at most one common point, since two common points would lie on two common lines. A line is known from the set of its points, so we often treat the lines as sets of points. A collineation is then a bijection of the points that maps the set of lines onto itself. For a projective plane this agrees with @def:pmap-collineation. Let $\alpha$ be a bijection of the points that maps each line onto a line. The line through $\alpha(P)$ and $\alpha(Q)$ is the image of $PQ$, so each line is an image.

Each projective plane and each affine plane is a partial linear space. So is the grid: the nine points $(i, j)$ with $i, j \in \{1, 2, 3\}$, with the three rows and the three columns as lines. Here $(1, 1)$ and $(2, 2)$ lie on no common line. The circles and the points of $\mathbb{R}^2$ are no partial linear space, since two points lie on many circles.

## The incidence graph

Draw a dot for each point and a dot for each line of a geometry. Join the dots of $P$ and $L$ if $P$ lies on $L$. No dots of the same kind are joined.

::: definition def:plax-incidence-graph (Incidence graph) {lean="none: the tie waits for Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
The **incidence graph** of a point-line geometry has the points and the lines as its vertices. An edge joins a point and a line if the point lies on the line.

A path of length $m$ from $x$ to $y$ is a sequence $x = x_0, x_1, \dots, x_m = y$ of vertices in which consecutive ones are joined by an edge. The graph is connected if there is a path between any two vertices. The distance $d(x, y)$ is then the least length of a path from $x$ to $y$, and the diameter is the largest distance, if there is one. A cycle of length $m \ge 3$ is a sequence of $m$ different vertices $x_1, \dots, x_m$ in which consecutive ones are joined, and also $x_m$ and $x_1$. The girth is the least length of a cycle, and it is $\infty$ if there is none.
:::

::: lean def:plax-incidence-graph
:::

On a path, points and lines alternate. So the distance between two points is even, the distance between two lines is even, and the distance between a point and a line is odd. For the same reason each cycle has an even length. A cycle of length $4$ is $P, L, Q, M$ with two points on two common lines. So a geometry whose lines have at least two points is a partial linear space if and only if its incidence graph has no cycle of length $4$. A cycle of length $6$ is a triangle: three points $P, Q, R$ and three different lines that join them in pairs.

::: example ex:plax-heawood (The incidence graph of the Fano plane)
Take the lines $L_i = \{i, i + 1, i + 3\}$ of @eq:plax-fano-lines. The incidence graph has $7 + 7 = 14$ vertices. Each line has three points, so the graph has $21$ edges, and each vertex is on three of them. Start at the point $0$. It lies on $L_0$, $L_6$ and $L_4$. The other points of these lines are $1, 3$ on $L_0$, then $6, 2$ on $L_6$, and $4, 5$ on $L_4$. The other four lines $L_1, L_2, L_3, L_5$ have distance $3$ from $0$. So the numbers of vertices at the distances $0, 1, 2, 3$ are $1 + 3 + 6 + 4 = 14$.

The point $i$ lies on $L_i$, and $i + 1$ lies on $L_i$. So the sequence $0, L_0, 1, L_1, 2, \dots, 6, L_6$ is a cycle through all $14$ vertices. @fig:plax-heawood draws it as a circle, and the seven edges from $L_i$ to $i + 3$ as chords. This graph is called the Heawood graph.
:::

::: figure fig:plax-heawood {fig=g25-plax-heawood width=0.6}
The incidence graph of the plane of order 2. Black dots are the points 0 to 6 and white dots are the lines. A line $L_i$ is next to the points $i$ and $i + 1$ on the circle, and a chord joins it to the point $i + 3$. The thick edges show a cycle of length 6, the triangle with the points 0, 1, 2. There is no shorter cycle.
:::

A plane can be recognized from this graph by two numbers.

::: proposition prop:plax-graph (The graph of a plane) {lean="none: this library has not stated it yet"}
Let a point-line geometry with at least one point have at least three points on each line and at least three lines through each point. It is a projective plane if and only if its incidence graph is connected with diameter $3$ and girth $6$.
:::

::: proof
Suppose first that the geometry is a projective plane. Two different points have distance $2$ by P1, and two different lines have distance $2$ by P2. Let $P$ be a point not on the line $L$. Take a point $Q$ on $L$. The path $P, PQ, Q, L$ has length $3$. The distance is odd and it is not $1$, so it is $3$. By P3 there is a line $L$ and a point $P$ not on $L$. So the graph is connected with diameter $3$. By P1 there is no cycle of length $4$. Three points $A, B, C$ that are not on one line give the cycle $A, AB, B, BC, C, CA$. So the girth is $6$.

Conversely, let the graph be connected with diameter $3$ and girth $6$. The distance of two different points is even and at most $3$, so it is $2$: the points lie on a common line. They do not lie on two common lines, since there is no cycle of length $4$. This is P1. The same argument for two lines gives P2. For P3 take a point $x$, two lines $L \ne M$ through $x$, two points $A \ne A'$ on $L$ that are not $x$, and two points $B \ne B'$ on $M$ that are not $x$. They exist by the hypotheses. The lines $L$ and $M$ share only $x$. A line that contains three of the points $A, A', B, B'$ contains $A, A'$ or $B, B'$, so it is $L$ or $M$. But $L$ contains neither $B$ nor $B'$, and $M$ contains neither $A$ nor $A'$. So no line contains three of the four points.
:::

The proposition says that a plane is a graph with a small diameter and no short cycles. Let a connected graph have diameter $d$ and a cycle, and take a shortest cycle, of length $g$. Two of its vertices that are opposite on the cycle have distance $\lfloor g/2 \rfloor$, since a shorter path between them would give a shorter cycle. So $\lfloor g/2 \rfloor \le d$, and $g \le 2d$ if each cycle has an even length. So the graph of a plane has the largest girth that its diameter allows. In Chapter 8 the numbers $3$ and $6$ become $n$ and $2n$. The geometries with these graphs are the generalized polygons, and a projective plane is a generalized triangle.

::: pitfall pit:plax-two-sides (A symmetry of the graph can exchange points and lines)
In the Heawood graph let $\sigma$ map the point $i$ to the line $L_{-i}$, and the line $L_j$ to the point $-j$, modulo $7$. The point $i$ lies on $L_j$ when $i - j \in \{0, 1, 3\}$. The point $-j$ lies on $L_{-i}$ when $-j + i \in \{0, 1, 3\}$. These conditions are the same, so $\sigma$ is a symmetry of the graph. It is no collineation. It is an isomorphism of the plane with its dual. A collineation is a symmetry of the graph that maps points to points.
:::

::: check chk:plax-graph
1. In the Heawood graph, find all paths of length $3$ from the point $2$ to the line $L_0 = \{0, 1, 3\}$.
2. What are the diameter and the girth of the incidence graph of the grid with nine points and six lines?
3. Which axiom of a projective plane says that two vertices of the same kind are never at a distance larger than $2$?
:::
