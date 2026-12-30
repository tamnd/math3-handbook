---
title: Sperner's lemma and the KKM lemma
---

The Hilbert curve raises the question of what dimension is. The first tool for the answer is a counting lemma about labels on a triangulated simplex, due to Sperner [@sperner1928a]. It gives the KKM lemma of Knaster, Kuratowski and Mazurkiewicz [@knaster1929], and Brouwer's fixed point theorem, with no homology. Chapter 6 uses the KKM lemma to show that $I^n$ has covering dimension $n$.

## Triangulations

The standard $n$-simplex is $\Delta^n = \{ x \in \mathbb{R}^{n+1} : x_i \ge 0, \ x_0 + \dots + x_n = 1 \}$, with vertices $e_0, \dots, e_n$. The carrier of $x \in \Delta^n$ is $\chi(x) = \{ i : x_i > 0 \}$, and the facet $F_i$ is the set of $x \in \Delta^n$ with $x_i = 0$. Simplices and faces are as in @def:exc-subdivision.

::: definition def:pean-triangulation (Triangulation) {lean="none: Mathlib has geometric simplicial complexes as Geometry.SimplicialComplex; the tie waits for Math3/G27/Ch01Peano.lean"}
A triangulation of $\Delta^n$ is a finite set $T$ of simplices in $\Delta^n$ with three properties. Each face of a member is a member. Any two members meet in a common face or not at all. The $n$-simplices of $T$ cover $\Delta^n$. Its vertices are its $0$-simplices.
:::

By @def:exc-subdivision and G5 Section 12.3, the barycentric subdivision of a triangulation is a triangulation. By @lem:exc-diameter, its $k$-th iterate has simplices of diameter at most $(n / (n+1))^k \sqrt{2}$. So $\Delta^n$ has triangulations whose simplices are as small as we like.

We use barycentric coordinates. If $\tau = [u_0, \dots, u_n]$ is an $n$-simplex in the hyperplane $x_0 + \dots + x_n = 1$, each point $x$ of this hyperplane is $x = \sum_j t_j u_j$ for unique numbers $t_j$ with sum $1$, which are affine functions of $x$. The point $x$ lies in $\tau$ exactly when all $t_j \ge 0$. A point of a simplex $\sigma$ is in its relative interior when all its coordinates for $\sigma$ are positive. If an affine function is $\ge 0$ on $\sigma$ and vanishes at a point of its relative interior, then it vanishes on $\sigma$.

::: lemma lem:pean-pseudomanifold (Two neighbours across each face) {lean="none: this library has not stated it yet"}
Let $T$ be a triangulation of $\Delta^n$, with $n \ge 1$, and let $\sigma$ be an $(n-1)$-simplex of $T$. If $\sigma$ lies in $\partial \Delta^n$, then it lies in a facet and in exactly one $n$-simplex of $T$. Otherwise it lies in exactly two.
:::

::: proof
Let $p$ be the barycentre of $\sigma$. The affine hull $A$ of $\sigma$ cuts the hyperplane $x_0 + \dots + x_n = 1$ into two open sides. An $n$-simplex of $T$ that contains $\sigma$ has one more vertex $u \notin A$, and its points $p + s(u - p)$ show that $\Delta^n$ meets the side of $u$ near $p$.

*At most one on each side.* Let $\tau \ne \tau'$ be $n$-simplices of $T$ that contain $\sigma$, with the extra vertices $u$ and $u'$ on the same side. The barycentric coordinate of $u'$ for $\tau'$ is an affine function that vanishes on $A$ and is positive at $u'$. So it is positive on the side of $u'$. The coordinates of the vertices of $\sigma$ for $\tau'$ are positive at $p$, so they are positive near $p$. So $\tau'$ contains the points $p + s (u - p)$ for small $s > 0$. They lie in $\tau$, and not in $A$. But $\tau \cap \tau'$ is a common face that contains $\sigma$ and is not $\tau$ or $\tau'$, so it is $\sigma \subseteq A$. This is a contradiction.

*One on each side that meets $\Delta^n$ near $p$.* Let $q_k \to p$ be points of $\Delta^n$ on one side. Finitely many $n$-simplices cover $\Delta^n$, so one of them, $\tau$, contains infinitely many $q_k$, and $p \in \tau$. The face $\tau \cap \sigma$ of $\sigma$ contains $p$, so it is $\sigma$, and $\sigma \subseteq \tau$. The extra vertex of $\tau$ lies on the side of the $q_k$.

If some $p_i = 0$, then $x_i$ vanishes on $\sigma$, so $\sigma \subseteq F_i$ and $A$ is the affine hull of $F_i$. Then $\Delta^n$ lies on the side $x_i \ge 0$, and the points $p + s(e_i - p)$ show that it meets this side near $p$: exactly one $n$-simplex. If all $p_i > 0$, then $\sigma \not\subseteq \partial \Delta^n$, a ball about $p$ in the hyperplane lies in $\Delta^n$, and both sides meet $\Delta^n$ near $p$: exactly two.
:::

The $(n-1)$-simplices of $T$ inside a facet $F_i$ cover $F_i$. Indeed, a point of $F_i$ lies in an $n$-simplex $\tau$, and $\tau \cap F_i$ is a face of $\tau$, since $x_i \ge 0$ on $\tau$. So the simplices of $T$ inside $F_i$ cover $F_i$, and they form a triangulation of $F_i$ once we know that the $(n-1)$-simplices among them cover. The others are finitely many closed sets with empty interior in $F_i$. The union of the $(n-1)$-simplices is closed, so its complement in $F_i$ is open, and a nonempty open set is not covered by finitely many closed sets with empty interior.

## Sperner's lemma

A Sperner labelling of a triangulation $T$ of $\Delta^n$ gives each vertex $v$ of $T$ a label $\ell(v) \in \chi(v)$. So $e_i$ gets the label $i$, and a vertex in $F_i$ never gets the label $i$. An $n$-simplex of $T$ is fully labelled when its vertices carry all the labels $0, \dots, n$. **Sperner's lemma** says that a fully labelled simplex exists.

::: theorem thm:pean-sperner (Sperner's lemma) {lean="none: this library has not stated it yet"}
Every Sperner labelling of a triangulation of $\Delta^n$ has an odd number of fully labelled $n$-simplices. In particular, it has one.
:::

::: proof
The plan: we count the pairs of an $n$-simplex and a door face in two ways. The count by the simplices has the parity of the number of fully labelled simplices. The count by the doors has the parity of the number of doors in the boundary, and induction on $n$ shows that this number is odd.

We use induction on $n$. For $n = 0$ the only simplex is the point $e_0$, with label $0$. Let $n \ge 1$. A door is an $(n-1)$-simplex of $T$ whose labels are $0, \dots, n-1$. An $n$-simplex has one door face if it is fully labelled, two if its labels are exactly $0, \dots, n-1$ (one label twice), and none otherwise. We count the pairs $(\tau, \sigma)$ of an $n$-simplex $\tau$ and a door face $\sigma$ of $\tau$ in two ways. By the $n$-simplices, the count is odd exactly when the number of fully labelled $n$-simplices is odd. By the doors and @lem:pean-pseudomanifold, the count is twice the number of inner doors plus the number of doors in $\partial \Delta^n$.

A door in $\partial \Delta^n$ lies in a facet $F_i$, and its labels miss $i$, so $i = n$. The simplices of $T$ in $F_n$ triangulate $F_n$, which is a copy of $\Delta^{n-1}$, and the labels on $F_n$ form a Sperner labelling of it. The doors in $F_n$ are its fully labelled $(n-1)$-simplices, so their number is odd by induction. So the count is odd, and so is the number of fully labelled $n$-simplices.
:::

The proof is also an algorithm. Enter $\Delta^n$ through a door on $F_n$, and leave each $n$-simplex by its other door. No simplex is entered twice, so the walk ends, and it ends at a fully labelled simplex or at another door on $F_n$.

::: example ex:pean-sperner-walk (A walk through six triangles)
Subdivide the triangle $\Delta^2$ barycentrically, with the midpoints $m_{01}, m_{12}, m_{02}$ of the edges and the centre $c$. Label $e_0, e_1, e_2$ by $0, 1, 2$, and $m_{01}, m_{12}, m_{02}, c$ by $0, 2, 0, 1$. The doors are the edges with labels $0$ and $1$. The triangles $e_0 m_{01} c$, $e_1 m_{01} c$, $e_1 m_{12} c$, $e_2 m_{12} c$, $e_2 m_{02} c$, $e_0 m_{02} c$ have $2, 2, 0, 0, 1, 2$ door faces. On $F_2$, the edge $e_0 e_1$, the one door is $m_{01} e_1$. The walk from it passes $e_1 m_{01} c$, $e_0 m_{01} c$, $e_0 m_{02} c$ and stops at $e_2 m_{02} c$, the only fully labelled triangle. @fig:pean-sperner shows it, and the program `curves` checks the lemma on $1000$ random labellings.
:::

::: figure fig:pean-sperner {fig=g27-pean-sperner width=0.8}
The walk of @ex:pean-sperner-walk. The labels $0$, $1$, $2$ are written at the vertices, and the doors (edges labelled $0$ and $1$) are thick. The arrows go from the door on the bottom edge through three triangles into the fully labelled one (shaded).
:::

## The KKM lemma and Brouwer's theorem

The next lemma is the **KKM lemma**, after the initials of its three authors. It turns the count of Sperner into a statement about closed sets.

::: lemma lem:pean-kkm (Knaster, Kuratowski and Mazurkiewicz) {lean="none: this library has not stated it yet"}
Let $C_0, \dots, C_n$ be closed subsets of $\Delta^n$ such that each $x \in \Delta^n$ lies in $C_i$ for some $i \in \chi(x)$. Then $C_0 \cap \dots \cap C_n \ne \varnothing$.
:::

::: proof
For each $k$ take a triangulation $T_k$ of $\Delta^n$ by simplices of diameter less than $1/k$. Label each vertex $v$ of $T_k$ by some $i \in \chi(v)$ with $v \in C_i$. This is a Sperner labelling, so by @thm:pean-sperner some $n$-simplex of $T_k$ has vertices $v^0_k, \dots, v^n_k$ with $v^i_k \in C_i$. Pass to a subsequence with $v^0_k \to x$. As the diameters tend to $0$, $v^i_k \to x$ for each $i$, and $x \in C_i$ because $C_i$ is closed.
:::

The condition says that each face spanned by $\{ e_i : i \in S \}$ lies in the union of the $C_i$ with $i \in S$. @fig:pean-kkm shows the sets $C_i = \{ x : x_i \ge \tfrac13 \}$ in $\Delta^2$. They meet the condition, since a point with carrier $S$ has some $x_i \ge 1/\lvert S \rvert \ge \tfrac13$, and their intersection is the single point $(\tfrac13, \tfrac13, \tfrac13)$.

::: figure fig:pean-kkm {fig=g27-pean-kkm width=0.75}
The KKM sets $C_i = \{ x_i \ge \tfrac13 \}$ in the triangle $\Delta^2$. The part of $C_i$ in no other set has a tint of its own, and the parts in two sets are grey. Each edge is covered by the two sets of its end points, and the three sets have one common point, the centre.
:::

::: corollary cor:pean-brouwer (Brouwer's fixed point theorem) {lean="none: this library has not stated it yet"}
Every map $f \colon \Delta^n \to \Delta^n$ has a fixed point, and so does every map $g \colon D^n \to D^n$.
:::

::: proof
Let $C_i = \{ x \in \Delta^n : f(x)_i \le x_i \}$, a closed set. If $x$ has carrier $S$, then $\sum_{i \in S} f(x)_i \le 1 = \sum_{i \in S} x_i$, so $x \in C_i$ for some $i \in S$. By @lem:pean-kkm some $x$ has $f(x)_i \le x_i$ for all $i$. Both sums are $1$, so $f(x) = x$.

The set $\Delta' = \{ y \in \mathbb{R}^n : y_i \ge -1, \ y_1 + \dots + y_n \le n \}$ is an $n$-simplex, the image of $\Delta^n$ under an affine bijection, and it contains $D^n$, since $\lvert y \rvert \le 1$ gives $y_i \ge -1$ and $\sum y_i \le \sqrt{n}$. The map $\rho(y) = y / \max \{ 1, \lvert y \rvert \}$ retracts $\Delta'$ onto $D^n$. The map $g \circ \rho$ of $\Delta'$ into $D^n \subseteq \Delta'$ has a fixed point $y$, by the first part. Then $y \in D^n$, $\rho(y) = y$, and $g(y) = y$.
:::

G5 proves the same theorem with homology (@cor:exc-brouwer), and N3 states it (@thm:cmap-brouwer). The proof here uses only compactness and a parity count, and Section 1.7 builds on it.

::: check chk:pean-sperner
1. In @ex:pean-sperner-walk, change the label of $c$ to $2$. Which triangles are fully labelled now, and how many are there?
2. Why can the walk after the proof of @thm:pean-sperner not enter a simplex twice?
3. Does the map $x \mapsto -x$ of $D^n$ have a fixed point? Does a rotation of the circle $S^1$?
:::
