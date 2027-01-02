---
title: Diameter n and girth 2n
---

In this section we define generalized polygons by their incidence graphs. Then we find them for $n = 2, 3$, and we give a second form of the definition for $n = 4$.

We use the following conventions in the whole chapter. The letter $n$ is the $n$ of an $n$-gon. In @sec:shlt-opening and the rest of Chapter 7, the letter $n$ was the rank of a polar space. Here the rank is always $2$, and we do not need a letter for it. The points and the lines of a geometry are its elements. All distances are distances in the incidence graph (@def:plax-incidence-graph). A graph can be infinite, and then a vertex can have infinitely many neighbours. The neighbours of a point are the lines through it, and the neighbours of a line are its points.

## The definition

::: definition def:gpol-polygon (Generalized polygon) {lean="none: the tie waits for Math3/G25/Ch08GeneralizedPolygons.lean"}
Let $n \ge 2$. A **weak generalized polygon**, or weak generalized $n$-gon, is a point-line geometry whose incidence graph is connected, has diameter $n$, and has girth $2n$. It is thick if each point lies on at least three lines and each line contains at least three points. A thick weak generalized $n$-gon is a **generalized polygon**, or a generalized $n$-gon.

For $n = 3, 4, 6, 8$ we also say generalized triangle, **generalized quadrangle**, generalized hexagon and generalized octagon.
:::

So the geometry of @sec:gpol-opening is a generalized quadrangle. Many books use the words in another way. Some say "generalized polygon" for the weak ones and "thick generalized polygon" for the others. In this chapter "generalized polygon" always means a thick one. The definition is symmetric in points and lines: the dual geometry has the same incidence graph, with the two kinds of vertices exchanged. So the dual of a weak generalized $n$-gon is again one (@exr:gpol-dual).

The smallest example is the ordinary $n$-gon. It has $n$ points $0, 1, \dots, n - 1$ and $n$ lines $L_0, \dots, L_{n - 1}$, and $L_i$ contains the two points $i$ and $i + 1$, taken modulo $n$. Its incidence graph is a cycle of length $2n$. @exr:gpol-ordinary shows that it is a weak generalized $n$-gon. It is not thick, since each vertex has only two neighbours. In a weak generalized $n$-gon, a subgraph that is a cycle of length $2n$ is called an apartment. @sec:gpol-order shows that any two elements lie in a common apartment.

::: figure fig:gpol-graph {fig=g25-gpol-graph width=0.9}
Two incidence graphs. (a) The Heawood graph of the Fano plane: $14$ vertices, diameter $3$, girth $6$. (b) The graph of the quadrangle of @sec:gpol-opening: $30$ vertices, diameter $4$, girth $8$. In both drawings the black vertices are the points and the white vertices are the lines. The outer cycle goes through all vertices, and the chords are the other edges.
:::

@fig:gpol-graph shows the graph of a generalized triangle and the graph of a generalized quadrangle. Each is drawn as one long cycle with chords.

## Paths without return

A path $x_0, x_1, \dots, x_l$ is without return if $x_{i + 1} \ne x_{i - 1}$ for $0 < i < l$. So the path never goes along an edge and at once back along the same edge. A shortest path between two vertices is without return, and all its vertices are different. The next lemma is the main tool of the chapter. It says that short paths without return behave as in a tree, a graph without cycles.

::: lemma lem:gpol-paths (Short paths) {lean="none: this library has not stated it yet"}
Let $n \ge 2$, and let $\Gamma$ be a graph with no cycle of length less than $2n$.

1. If $x_0, \dots, x_l$ is a path without return and $l < 2n$, then the vertices $x_0, \dots, x_l$ are all different.
2. Let $P$ and $Q$ be two different paths from $x$ to $y$, of lengths $k$ and $l$, and let the vertices of $P$ be all different, and also the vertices of $Q$. Then $k + l \ge 2n$.
3. Let $P$ be a path without return of length $l \le n$ from $x$ to $y$. Then $d(x, y) = l$. If $l < n$, then $P$ is the only path of length $l$ from $x$ to $y$.
:::

::: proof
1. Suppose that two of the vertices are equal. Take $i < j$ with $x_i = x_j$ and with $j - i$ as small as possible. Then $x_i, x_{i + 1}, \dots, x_{j - 1}$ are different. We have $j - i \ne 1$, since no vertex is its own neighbour, and $j - i \ne 2$, since the path is without return. So $j - i \ge 3$, and $x_i, \dots, x_{j - 1}$ is a cycle of length $j - i \le l < 2n$. This is not possible.
2. Write $P = x_0, \dots, x_k$ and $Q = y_0, \dots, y_l$, with $x_0 = y_0 = x$ and $x_k = y_l = y$. Let $i$ be the largest number such that $x_h = y_h$ for all $h \le i$. If $i = k$, then $y_k = x_k = y_l$, so $k = l$, since the vertices of $Q$ are different. Then $P = Q$, which is false. So $i < k$, and in the same way $i < l$, and $x_{i + 1} \ne y_{i + 1}$. Now let $j > i$ be the least index such that $x_j$ is a vertex of $Q$. It exists, since $x_k = y_l$ is a vertex of $Q$. Let $x_j = y_m$. The vertices $y_0, \dots, y_i$ are $x_0, \dots, x_i$, and they differ from $x_j$, so $m > i$. Look at the sequence
$$ x_i, \ x_{i + 1}, \ \dots, \ x_{j - 1}, \ x_j = y_m, \ y_{m - 1}, \ \dots, \ y_{i + 1}. $$
Consecutive vertices are neighbours, and so are $y_{i + 1}$ and $y_i = x_i$. The vertices $x_{i + 1}, \dots, x_{j - 1}$ are not on $Q$, and the vertices $y_i, \dots, y_m$ are different. So all vertices of the sequence are different. It has $(j - i) + (m - i)$ vertices, and this number is at least $3$, since $j = m = i + 1$ would give $x_{i + 1} = y_{i + 1}$. So it is a cycle of length at most $k + l$, and $k + l \ge 2n$.
3. By part 1 the vertices of $P$ are different. Let $Q$ be a shortest path from $x$ to $y$, of length $d = d(x, y) \le l$. If $d < l$, then $P \ne Q$, and part 2 gives $l + d \ge 2n$. But $l + d < 2l \le 2n$. So $d = l$. If $l < n$ and $Q$ is any path of length $l$ from $x$ to $y$, then $Q$ is a shortest path, so its vertices are different. If $Q \ne P$, then part 2 gives $2l \ge 2n$, which is false. So $Q = P$.
:::

In a weak generalized $n$-gon the girth is $2n$, so the lemma applies. Part 3 says that two elements at a distance $d < n$ are joined by exactly one shortest path. For $d = n$ there can be several.

::: lemma lem:gpol-far (Far elements) {lean="none: this library has not stated it yet"}
Let $\mathcal{G}$ be a weak generalized $n$-gon, and let $C$ be a cycle in its incidence graph. Then each element has distance $n$ from some vertex of $C$. Each element has at least two neighbours.
:::

::: proof
Let $x$ be an element, and let $C = c_0, c_1, \dots, c_{m - 1}$. Each cycle has a length of at least $2n$, so $m \ge 2n$. Let $k$ be the least distance from $x$ to a vertex of $C$. Then $k \le n$, since the diameter is $n$. We number the cycle so that $d(x, c_0) = k$. If $k = n$, the vertex $c_0$ has distance $n$ from $x$.

Let $k < n$, and take a shortest path $x = y_0, y_1, \dots, y_k = c_0$. If $k \ge 1$, then $y_{k - 1}$ is not on $C$, since $d(x, y_{k - 1}) = k - 1 < k$. Now look at the path
$$ y_0, \ y_1, \ \dots, \ y_k = c_0, \ c_1, \ \dots, \ c_{n - k}. $$
It has length $n$, and it is without return: the shortest path has no return, the part on $C$ has no return since the $m \ge 4$ vertices of $C$ are different, and at $c_0$ the vertex $y_{k - 1}$ differs from $c_1$. By part 3 of @lem:gpol-paths the distance from $x$ to $c_{n - k}$ is $n$.

Now let $x$ have only one neighbour $y$. The girth is $2n$, so there is a cycle, and by the first part there is an element $z$ with $d(y, z) = n$. Then $z \ne x$, since $d(y, x) = 1$. Each path from $x$ to $z$ begins with $x, y$, so $d(x, z) = 1 + n$. This is more than the diameter. The graph is connected and has more than one vertex, so no vertex has no neighbour. So each element has at least two neighbours.
:::

## The cases n = 2 and n = 3

For $n = 2$ the definition gives nothing of interest. Let $\mathcal{G}$ be a weak generalized $2$-gon. The distance between a point and a line is odd and at most $2$, so it is $1$: each point lies on each line. So the incidence graph is a complete bipartite graph, with all edges between the set of the points and the set of the lines. Each set has at least two elements, by @lem:gpol-far. Conversely, let $\mathcal{G}$ have at least two points, at least two lines, and each point on each line. Then two points have a common neighbour, and so do two lines, so the diameter is $2$. Two points and two lines form a cycle of length $4$, and no cycle is shorter, since the graph has no edge between two points or between two lines. So these geometries are exactly the weak generalized $2$-gons, and the thick ones are those with at least three points and at least three lines. They are called generalized digons, and we do not look at them again.

For $n \ge 3$ the girth $2n$ is at least $6$, so there is no cycle of length $4$. Each line has at least two points, by @lem:gpol-far. By the remark after @def:plax-incidence-graph, a weak generalized $n$-gon with $n \ge 3$ is a partial linear space. So we treat its lines as sets of points. For $n = 3$ we find the projective planes of G2, Chapter 8, and one more family, the [[near-pencil|near-pencils]] of @def:plax-linear-space.

::: proposition prop:gpol-three (Generalized triangles) {lean="none: this library has not stated it yet"}
Let $\mathcal{G}$ be a point-line geometry.

1. $\mathcal{G}$ is a generalized $3$-gon if and only if it is a projective plane (@def:rpp-projective-plane).
2. $\mathcal{G}$ is a weak generalized $3$-gon that is not thick if and only if it is a near-pencil.
:::

::: proof
1. Let $\mathcal{G}$ be a generalized $3$-gon. It has at least one point, at least three points on each line, and at least three lines through each point. Its incidence graph is connected with diameter $3$ and girth $6$. So it is a projective plane by @prop:plax-graph. Conversely, let $\mathcal{G}$ be a projective plane. By @thm:rpp-counts all lines have the same number of points, and this number is at least $3$: it is $m + 1$ with $m \ge 2$ if it is finite. The dual of $\mathcal{G}$ is again a projective plane by @thm:rpp-duality, so each point lies on at least three lines. $\mathcal{G}$ has points, by P3. So @prop:plax-graph applies, and the incidence graph is connected with diameter $3$ and girth $6$. So $\mathcal{G}$ is a generalized $3$-gon.
2. Let $\mathcal{G}$ be a weak generalized $3$-gon. It is a partial linear space, as we saw above. Two different points have an even distance of at most $3$, so they lie on a common line, and $\mathcal{G}$ is a linear space. In the same way, any two lines have a common point. The diameter is $3$, so some point has distance $3$ from some line, and not all points lie on one line. So @prop:plax-meeting applies, and $\mathcal{G}$ is a projective plane or a near-pencil. If $\mathcal{G}$ is not thick, it is not a projective plane, by part 1. So it is a near-pencil.

    Conversely, let $\mathcal{G}$ be a near-pencil with the line $L$ and the point $Q$ off $L$. Its lines are $L$ and the lines $\{P, Q\}$ with $P$ on $L$, and $L$ has at least two points. So each line $\{P, Q\}$ has only two points, and $\mathcal{G}$ is not thick. We find the distances. Two points lie on a common line, so they have distance $2$, and so have two lines, since $L$ meets $\{P, Q\}$ in $P$, and two lines $\{P, Q\}$ and $\{P', Q\}$ meet in $Q$. A point off a line has distance $3$ from it, by a path through a point of the line. The point $Q$ is off $L$. So the graph is connected with diameter $3$. It has no cycle of length $4$, since it is a linear space. For two points $P \ne P'$ on $L$, the points $P, P', Q$ and the lines $L$, $\{P', Q\}$, $\{P, Q\}$ form a cycle of length $6$. So the girth is $6$, and $\mathcal{G}$ is a weak generalized $3$-gon.
:::

The near-pencil with three points is the ordinary triangle. The near-pencils with more points have one point $Q$ on many lines, and lines with two points. They are weak, but far from thick. @prop:gpol-thick shows what thickness adds in general: a thick weak polygon contains an ordinary $(n + 1)$-gon. For $n = 3$ these are the four points of P3.

## Quadrangles

In @sec:gpol-opening we saw the sentence "exactly one way from a point to a line". For $n = 4$ this sentence, together with some small conditions, is a second definition. We say that a pair $(x, M)$ is a way from a point $p$ to a line $L$ if $x$ is a point and $M$ is a line such that $p$ lies on $M$, $x$ lies on $M$, and $x$ lies on $L$. In the graph it is the path $p, M, x, L$.

::: proposition prop:gpol-four (Quadrangles by one way) {lean="none: this library has not stated it yet"}
A point-line geometry is a weak generalized $4$-gon if and only if it has the following properties:

1. each line contains at least two points, and each point lies on at least two lines;
2. some point does not lie on some line;
3. for each point $p$ and each line $L$ such that $p$ does not lie on $L$ there is exactly one way $(x, M)$ from $p$ to $L$.
:::
::: proof
Let $\mathcal{G}$ be a weak generalized $4$-gon. Property 1 is @lem:gpol-far. The diameter is $4$, so there are two elements $y, z$ with $d(y, z) = 4$. Take a shortest path $y, a, b, c, z$. Then $d(y, c) \le 3$, and $d(y, c)$ is odd since $y$ and $c$ have different kinds. If $d(y, c) = 1$, then $d(y, z) \le 2$. So $d(y, c) = 3$, and of the two elements $y$ and $c$ one is a point that does not lie on the other. This is property 2. Let $p$ be a point that does not lie on the line $L$. The distance $d(p, L)$ is odd, at most $4$, and not $1$, so it is $3$. A shortest path $p, M, x, L$ gives a way $(x, M)$. If $(x', M')$ is a second way, then $p, M, x, L$ and $p, M', x', L$ are two different paths of length $3$ from $p$ to $L$. Their vertices are different, since they are shortest paths. By part 2 of @lem:gpol-paths, $3 + 3 \ge 8$. This is false, so the way is unique. This is property 3.

Conversely, let $\mathcal{G}$ have the properties 1, 2 and 3. We prove in six steps that the incidence graph is connected with diameter $4$ and girth $8$.

Step 1: if two different points $x, y$ lie on two different lines $L, M$, then $L$ and $M$ contain the same points. Let $z$ be a point of $M$ that is not on $L$. Then $(x, M)$ and $(y, M)$ are two ways from $z$ to $L$, and they are different since $x \ne y$. This is not possible. So each point of $M$ lies on $L$, and in the same way each point of $L$ lies on $M$.

Step 2: no two different points lie on two different lines. Suppose that $x \ne y$ lie on $L \ne M$. By step 1 the lines $L$ and $M$ contain the same set $S$ of points. First, some point is not on $L$. Otherwise each point lies on $L$. By property 2 there is a point $p$ and a line $K$ such that $p$ is not on $K$. By property 1 the line $K$ has two different points $u$ and $v$. They lie on $L$, and so does $p$. So $(u, L)$ and $(v, L)$ are two different ways from $p$ to $K$. This is not possible. So let $z$ be a point that is not on $L$. Then $z$ is not in $S$, so it is not on $M$ either. By property 3 there is a way $(w, N)$ from $z$ to $L$. So $z$ and $w$ lie on $N$, and $w$ is in $S$.

- Let $w = x$. Suppose that $y$ lies on $N$. Then $x$ and $y$ lie on the two lines $L$ and $N$, and these lines are different, since $z$ is on $N$ and not on $L$. By step 1 the lines $L$ and $N$ contain the same points, but $z$ is on $N$ and not on $L$. So $y$ is not on $N$. Then $(x, L)$ and $(x, M)$ are two different ways from $y$ to $N$. This is not possible.
- Let $w \ne x$. If $x$ lies on $N$, then $x$ and $w$ lie on the two different lines $L$ and $N$. By step 1 these lines contain the same points, and again $z$ is on $N$ and not on $L$. So $x$ is not on $N$. Then $(w, L)$ and $(w, M)$ are two different ways from $x$ to $N$. This is not possible.

So the incidence graph has no cycle of length $4$. Together with property 1, $\mathcal{G}$ is a partial linear space.

Step 3: there is no triangle. Let the points $p, a, b$ and the lines $M_1, L, M_2$ form a cycle $p, M_1, a, L, b, M_2$ of length $6$. If $p$ lies on $L$, then $p$ and $a$ lie on the two different lines $M_1$ and $L$, against step 2. So $p$ is not on $L$. Then $(a, M_1)$ and $(b, M_2)$ are two ways from $p$ to $L$, and they are different since $a \ne b$. This is not possible. So there is no cycle of length $6$.

Step 4: the graph is connected, and its diameter is at most $4$. Let $p$ be a point and $L$ a line. If $p$ lies on $L$, then $d(p, L) = 1$. Otherwise a way $(x, M)$ gives the path $p, M, x, L$, so $d(p, L) \le 3$. Let $p$ and $q$ be points. By property 1 there is a line $K$ through $q$, and $d(p, q) \le d(p, K) + 1 \le 4$. Let $L$ and $K$ be lines. There is a point $q$ on $K$, and $d(L, K) \le d(L, q) + 1 \le 4$.

Step 5: the diameter is $4$. By property 2 there is a point $p$ off a line $L$. Let $(x, M)$ be the way from $p$ to $L$. By property 1 the line $L$ has a point $x' \ne x$. The distance $d(p, x')$ is even and at most $4$, and it is not $0$, since $p$ is not on $L$. Suppose that $d(p, x') = 2$. Then $p$ and $x'$ lie on a common line $M'$, and $(x', M')$ is a second way from $p$ to $L$. This is not possible. So $d(p, x') = 4$.

Step 6: there is a cycle of length $8$. We keep $p$, $L$, $x$, $M$ and $x'$ from step 5. By property 1 there is a line $M_2 \ne M$ through $p$. The point $x'$ is not on $M_2$, since $d(p, x') = 4$. Let $(y, N)$ be the way from $x'$ to $M_2$. So $x'$ and $y$ lie on $N$, and $y$ lies on $M_2$. Look at the sequence
$$ p, \ M, \ x, \ L, \ x', \ N, \ y, \ M_2. $$
Consecutive elements are incident, and $M_2$ contains $p$. We check that the eight elements are different. The points $x$ and $x'$ are different, and both differ from $p$, since they are on $L$. If $y = p$, then $p$ and $x'$ lie on $N$, against $d(p, x') = 4$. If $y = x$, then $p$ and $x$ lie on the two lines $M$ and $M_2$, against step 2. And $y \ne x'$, since $y$ is on $M_2$ and $x'$ is not. Among the lines, $M \ne L$ and $M_2 \ne L$, since $p$ is on $M$ and $M_2$ and not on $L$. Also $M \ne M_2$. If $N = L$, then $(y, M_2)$ is a way from $p$ to $L$ that differs from $(x, M)$, since $M_2 \ne M$. This is not possible. The point $x'$ is on $N$, but not on $M$ and not on $M_2$, so $N \ne M$ and $N \ne M_2$. So the sequence is a cycle of length $8$.

Each cycle has an even length. By steps 2 and 3 no cycle has the length $4$ or $6$, and by step 6 there is a cycle of length $8$. So the girth is $8$. Together with steps 4 and 5, $\mathcal{G}$ is a weak generalized $4$-gon.
:::

Polar spaces of rank $2$ have the property 3, by @prop:shlt-rank-two. So they are quadrangles.

::: corollary cor:gpol-rank-two (Polar spaces of rank two) {lean="none: this library has not stated it yet"}
An axiomatic polar space of rank $2$ (@def:shlt-polar-space, @def:shlt-rank) is a weak generalized quadrangle with at least three points on each line.
:::

::: proof
Let $\mathcal{S}$ be an axiomatic polar space of rank $2$. We check the properties of @prop:gpol-four. By P1 each line has at least three points, and by part 2 of @prop:shlt-rank-two each point lies on at least two lines. This is property 1. There is a line $L$, and a point $x$ on it. By P3 there is a point $z$ that is not collinear with $x$. Then $z$ is not on $L$, and this is property 2. Let $p$ be a point off a line $L$. By part 1 of @prop:shlt-rank-two there is exactly one point $x$ of $L$ that is collinear with $p$, and then $M = px$ is the only line through $p$ and $x$. A way $(x', M')$ from $p$ to $L$ has a point $x'$ of $L$ that is collinear with $p$, so $x' = x$ and $M' = M$. This is property 3.
:::

The converse holds too. Let $\mathcal{G}$ be a weak generalized quadrangle with at least three points on each line. It is a partial linear space, and P1 holds. A point $p$ off a line $L$ is collinear with the point $x$ of the way $(x, M)$, and with no other point $x'$ of $L$, since the line through $p$ and $x'$ would give a second way. So P2 holds, with the case "one" only. By @lem:gpol-far each point $p$ has an element at distance $4$, and this is a point that is not collinear with $p$. So P3 holds. Three points that are collinear in pairs lie on one line, since there is no triangle. So each singular subspace (@def:shlt-rank) with two points is a line, and the rank is $2$.

So the grids of Chapter 7 are weak generalized quadrangles. More generally, let $A$ and $B$ be sets with at least two elements each. The grid $A \times B$ has the points $(a, b)$, the rows $\{a\} \times B$ and the columns $A \times \{b\}$. It is a weak generalized quadrangle by @prop:gpol-four: a point $(a, b)$ off a row $\{a'\} \times B$ has the only way $((a', b), A \times \{b\})$, and the case of a column is the same. Each point lies on exactly two lines. So a grid is not thick, and its dual is not thick either. @exr:gpol-thin shows that the weak quadrangles with exactly two points on each line are exactly the duals of the grids. The polar spaces of @thm:shlt-forms of rank $2$ give the thick examples, and @sec:gpol-classical finds their numbers.

::: check chk:gpol-definition
1. Is the ordinary $4$-gon a grid? If so, of which sets $A$ and $B$?
2. A weak generalized $5$-gon has two elements $x, y$ at distance $3$. How many shortest paths join them?
3. In the near-pencil with five points, find the distance between the point $Q$ and the line $L$, and a cycle of length $6$.
:::
