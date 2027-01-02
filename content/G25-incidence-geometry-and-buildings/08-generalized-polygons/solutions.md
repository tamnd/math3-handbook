---
title: Solutions
---

## Check yourself

::: answer chk:gpol-opening
1. The points of $\{14, 26, 35\}$ that meet $12$ are $14$ and $26$. The pair $35$ is disjoint from $12$, so it is the point collinear with $12$, and the line $\{12, 35, 46\}$ joins them.
2. The points at distance $4$ from $34$ are the pairs with exactly one letter in common with $34$. These are the eight pairs $13$, $23$, $35$, $36$, $14$, $24$, $45$, $46$.
3. The pairs $12$ and $13$ share the letter $1$, so they are at distance $4$. Two paths of length $4$ between them are $12, \{12, 34, 56\}, 56, \{13, 24, 56\}, 13$ and $12, \{12, 35, 46\}, 46, \{13, 25, 46\}, 13$. Their inner vertices are different, so together they give the cycle
$$ 12, \ \{12, 34, 56\}, \ 56, \ \{13, 24, 56\}, \ 13, \ \{13, 25, 46\}, \ 46, \ \{12, 35, 46\} $$
of length $8$.
:::

::: answer chk:gpol-definition
1. Yes. Let $A = B = \{1, 2\}$, and map the points $0, 1, 2, 3$ to $(1, 1)$, $(1, 2)$, $(2, 2)$, $(2, 1)$. Then $L_0 = \{0, 1\}$ goes to the row $\{1\} \times B$, $L_1$ to the column $A \times \{2\}$, $L_2$ to the row $\{2\} \times B$ and $L_3$ to the column $A \times \{1\}$.
2. Exactly one. The distance $3$ is less than $5$, so part 3 of @lem:gpol-paths applies.
3. Let $L$ have the points $P_1, P_2, P_3, P_4$. The point $Q$ is off $L$, so $d(Q, L)$ is odd and not $1$. The path $Q, \{P_1, Q\}, P_1, L$ has length $3$, so $d(Q, L) = 3$. A cycle of length $6$ is $P_1, L, P_2, \{P_2, Q\}, Q, \{P_1, Q\}$.
:::

::: answer chk:gpol-order
1. We need five points, each disjoint from the next one and the last one disjoint from $12$, and five different lines. One choice is
$$ 12, \ \{12, 34, 56\}, \ 34, \ \{15, 26, 34\}, \ 15, \ \{15, 23, 46\}, \ 23, \ \{16, 23, 45\}, \ 45, \ \{12, 36, 45\} . $$
The five points and the five lines are different, consecutive elements are incident, and the last line contains $12$. So this is a cycle of length $10$.
2. It has $(1 + 3)(1 + 9) = 40$ points. The points opposite to a given point form the last layer, with $s^2 t = 27$ points.
3. The grid over $\mathbb{F}_2$ has $3$ rows and $3$ columns. Let $x = (a, b)$ and $y = (a', b')$ with $a \ne a'$ and $b \ne b'$. The neighbours of $x$ are its row $\{a\} \times B$ and its column $A \times \{b\}$. The row of $x$ meets the column of $y$ in $(a, b')$, so they have distance $2$, and the row of $x$ does not meet the row of $y$. So $\pi$ maps the row of $x$ to the column of $y$, and the column of $x$ to the row of $y$.
:::

::: answer chk:gpol-classical
1. For $q = 3$ the quadrangle $H(3, 9)$ has the order $(9, 3)$. It has $(9 + 1)(27 + 1) = 280$ points and $(3 + 1)(27 + 1) = 112$ lines, and $t + 1 = 4$ lines go through each point.
2. We have $B(e_1, v) = v_2$. So the line $\langle e_1, v \rangle$ is totally isotropic if and only if $v_2 = 0$. These are the lines $\langle e_1, \alpha e_3 + \beta e_4 \rangle$ with $(\alpha, \beta) \ne (0, 0)$, the $|F| + 1$ lines through $\langle e_1 \rangle$ in the plane $x_2 = 0$.
3. With $u = e_1$ and $v = e_3$ we get $x_{13} = 1$, and all other $x_{ij}$ with $i < j$ are $0$. So $\varphi(\langle e_1, e_3 \rangle) = \langle (0, 1, 0, 0, 0) \rangle$. Here $x_0 = x_2 = x_3 = x_4 = 0$, so $Q = x_0^2 + x_1 x_2 + x_3 x_4 = 0$, and this is a point of $Q(4, F)$.
:::

::: answer chk:gpol-higman
1. The order $(2, 5)$ is excluded, since $5 > 2^2$. The order $(4, 17)$ is excluded, since $17 > 4^2$. The orders $(3, 9)$ and $(4, 16)$ satisfy both inequalities. They are the orders of $Q^{-}(5, 3)$ and $Q^{-}(5, 4)$.
2. Here $s = t = 2$. So $N = 8 - 4 - 2 + 2 = 4$, $S_1 = 3 \cdot 1 \cdot 2 = 6$ and $S_2 = 3 \cdot 2 \cdot 1 = 6$. The inequality reads $36 \le 4 \cdot 12 = 48$.
3. It is thick for each even $q \ge 4$. For $q = 8$ we get $s = 7$ and $t = 9$.
:::

::: answer chk:gpol-free
1. The cycle $\Gamma_0$ has length $10$, and the pairs at distance $5$ are the five pairs $\{c_i, c_{i + 5}\}$ with $0 \le i \le 4$. Each new path has length $3$ and two new vertices. So $\Gamma_1$ has $10 + 5 \cdot 2 = 20$ vertices and $10 + 5 \cdot 3 = 25$ edges, as in the table.
2. Let the new path go from $x$ to $y$. The rest of the cycle is a path in $\Gamma_i$ from $y$ back to $x$, so its length is at least $d_i(x, y) = n + 1$. The cycle has a length of at least $(n - 1) + (n + 1) = 2n$.
3. No. The pair $\{m_0, m_3\}$ has the distance $7$ in $\Gamma_1$, so the diameter is not $5$.
:::

::: answer chk:gpol-octonions
1. The element $1$ is $(I, 0)$, and $t(1) = \operatorname{tr} I = 1 + 1 = 0$ in characteristic $2$. So $1 \in V$. But $1^2 = 1 \ne 0$. This agrees with part 2 of @lem:gpol-octonion-rules, since $x^2 = -N(x)$ and $N(1) = 1$.
2. The trace of $x$ is $\operatorname{tr} 0 = 0$, so $x \in V$. The norm is $N(x) = \det 0 - \det E_{11} = 0$, and so $x^2 = -N(x) = 0$. Directly, $(0, E_{11})(0, E_{11}) = (\bar E_{11} E_{11}, 0) = (E_{22} E_{11}, 0) = 0$.
3. With the rule $(0, d)(0, d') = (\bar d' d, 0)$ we get $y z' = \big( (E_{11} - E_{12}) E_{12}, 0 \big) = (E_{12}, 0) = x$. This agrees with $z' = y + z$ and $y z' = y^2 + y z = 0 + x$.
:::

::: answer chk:gpol-hexagon
1. The hexagon $H(4)$ has $(1 + 4)(1 + 16 + 256) = 1365$ points and $1365$ lines. The points opposite to a given point form the last layer, with $s^3 t^2 = 4^5 = 1024$ points.
2. Both $y$ and $z$ lie in $K_x$, so $x y = 0$ and $x z = 0$. By part 2 of @lem:gpol-hexagon-lines the lines are $\langle x, y \rangle$ and $\langle x, z \rangle$. The space $\langle y, z \rangle$ is not a line, since $y z = x \ne 0$.
3. By the formula of @ex:gpol-kernel, $x y = (E_{12} \cdot 0, \ E_{11} E_{12}) = (0, E_{12}) \ne 0$. The polar form is $N(x, y) = 0 - 0 = 0$, by @eq:gpol-det-polar. By part 2 of @lem:gpol-hexagon-lines the two points are not collinear, since $x y \ne 0$. By part 4 the point $\langle (0, E_{12}) \rangle$ is collinear with both. So their distance in the incidence graph is $4$.
:::

::: answer chk:gpol-known
1. The root is $([0 : 1 : 0], \ l, \ [1 : 0 : 0], \ m)$. The lines $k \ne l$ through $P$ meet $m$ in the points $[a : 0 : 1]$ with $a \in \mathbb{F}_3$, and $k$ is the line $x = a z$. So there are $3$ apartments through the root, one for each $a$. The maps $[x : y : z] \mapsto [x + s z : y : z]$ with $s = 1, 2$ send $[a : 0 : 1]$ to $[a + s : 0 : 1]$. So they permute the three apartments in a cycle.
2. By @lem:gpol-root there is one apartment for each neighbour of $x_0$ other than $x_1$. So there are $t$ apartments if $x_0$ is a point, and $s$ apartments if $x_0$ is a line.
3. The order $(8, 64)$ is $(q, q^2)$ with $q = 8 = 2^{2 \cdot 1 + 1}$, and $2 s t = 1024 = 32^2$. Such an octagon exists by @thm:gpol-exceptional. The order $(2, 4)$ has $2 s t = 16 = 4^2$. It passes the test, and the octagon of @ex:gpol-known-counts has this order.
:::

## Exercises

::: solution exr:gpol-grid
1. A row $\{x\} \times B$ has $b \ge 2$ points, and a column $A \times \{y\}$ has $a \ge 2$ points. The point $(x, y)$ lies on exactly two lines, its row and its column. This is property 1. Since $a \ge 2$, there is an $x' \ne x$, and $(x, y)$ is not on the row $\{x'\} \times B$. This is property 2.
2. Here $y \ne y'$. A way $(z, M)$ has a line $M$ through $(x, y)$ that meets $A \times \{y'\}$. The column $A \times \{y\}$ does not meet it, since $y \ne y'$. The row $\{x\} \times B$ meets it in $(x, y')$. So the only way is $((x, y'), \{x\} \times B)$.
3. All lines have the same number of points if and only if $a = b$. Each point lies on exactly two lines. So the grid has an order if and only if $a = b$, and then the order is $(a - 1, 1)$.
4. With $s = a - 1$ and $t = 1$, @prop:gpol-counts gives $(1 + s)(1 + st) = a \cdot a$ points and $(1 + t)(1 + st) = 2a$ lines. The grid has $a^2$ points, and $a$ rows and $a$ columns.
:::

::: solution exr:gpol-count-39
1. By @prop:gpol-counts with $m = 2$ and $st = 27$, there are $(1 + 3)(1 + 27) = 112$ points and $(1 + 9)(1 + 27) = 280$ lines.
2. By @eq:gpol-layers and the proof of @prop:gpol-counts, the layers from a point have the sizes
$$ 1, \quad t + 1 = 10, \quad (t + 1) s = 30, \quad (t + 1) s t = 270, \quad s^2 t = 81 . $$
The even layers are points: $1 + 30 + 81 = 112$. The odd layers are lines: $10 + 270 = 280$.
3. From a line we use the dual order $(9, 3)$, by @exr:gpol-dual. The layers have the sizes
$$ 1, \quad 3 + 1 = 4, \quad 4 \cdot 9 = 36, \quad 4 \cdot 27 = 108, \quad 9^2 \cdot 3 = 243 . $$
The lines are $1 + 36 + 243 = 280$, and the points are $4 + 108 = 112$.
4. The elliptic quadric $Q^{-}(5, 3)$ has the order $(q, q^2) = (3, 9)$.
:::

::: solution exr:gpol-dual
1. The incidence graph of $\mathcal{G}^{D}$ has the same vertices and the same edges as the incidence graph of $\mathcal{G}$. Only the names "point" and "line" are exchanged. Connectedness, the diameter and the girth depend only on the graph. So the two conditions are the same.
2. Thickness says that each vertex of the incidence graph has at least three neighbours. This is again a condition on the graph alone.
3. A line of $\mathcal{G}^{D}$ is a point of $\mathcal{G}$, and its points in $\mathcal{G}^{D}$ are the $t + 1$ lines of $\mathcal{G}$ through it. In the same way each point of $\mathcal{G}^{D}$ lies on $s + 1$ lines of $\mathcal{G}^{D}$. So $\mathcal{G}^{D}$ has the order $(t, s)$.
:::

::: solution exr:gpol-ordinary
Number the vertices of the incidence graph as $v_{2i} = i$ and $v_{2i + 1} = L_i$ for $0 \le i \le n - 1$. The line $L_i$ contains exactly the points $i$ and $i + 1$. So the edges are exactly the pairs $\{v_j, v_{j + 1}\}$, with the indices taken modulo $2n$. The graph is a cycle of length $2n$, and $2n \ge 4$.

A cycle graph is connected. Its only cycle is the whole graph, since a cycle through a vertex must use both edges at it, and then, step by step, all edges. So the girth is $2n$. The distance between $v_j$ and $v_k$ is the shorter way around the cycle, $\min(|j - k|, 2n - |j - k|)$. This is at most $n$, and it is $n$ for $v_0$ and $v_n$. So the diameter is $n$, and the ordinary $n$-gon is a weak generalized $n$-gon.

From the point $0 = v_0$, the point $i$ has the distance $\min(2i, 2n - 2i)$, and the line $L_i$ has the distance $\min(2i + 1, 2n - 2i - 1)$.
:::

::: solution exr:gpol-moore
1. The set $D_1$ is the set of the neighbours of $v$, so $|D_1| \le k$. Let $i \ge 1$. Each $w \in D_{i + 1}$ has a neighbour in $D_i$, the vertex before $w$ on a shortest path from $v$. Each $u \in D_i$ has a neighbour in $D_{i - 1}$ for the same reason, so it has at most $k - 1$ neighbours in $D_{i + 1}$. Count the edges between $D_i$ and $D_{i + 1}$: there are at least $|D_{i + 1}|$ and at most $(k - 1) |D_i|$ of them.
2. By part 1 and induction, $|D_i| \le k (k - 1)^{i - 1}$ for $1 \le i \le n$. The diameter is $n$, so each vertex lies in one of $D_0, \dots, D_n$. So the number of vertices is at most
$$ 1 + k \sum_{i = 0}^{n - 1} (k - 1)^i = 1 + k \, \frac{(k - 1)^n - 1}{(k - 1) - 1} , $$
and $k - 2 \ne 0$ since $k \ge 3$.
3. We use a stronger form of part 2 of @lem:gpol-paths. Its proof finds a cycle of length at most $k' + l'$ in two different paths of lengths $k'$ and $l'$ with the same ends, when each path has different vertices. Here each cycle has a length of at least $2n + 1$, so $k' + l' \ge 2n + 1$.

    Let $1 \le i \le n$ and $w \in D_i$. If $w$ has two neighbours $u \ne u'$ in $D_{i - 1}$, then shortest paths from $v$ to $u$ and to $u'$, each followed by $w$, are two different paths of length $i$ from $v$ to $w$. Each has different vertices, since its vertices have the distances $0, 1, \dots, i$ from $v$. So $2i \ge 2n + 1$, which is false. So $w$ has exactly one neighbour in $D_{i - 1}$.

    Let $1 \le i \le n - 1$, and let $w, w' \in D_i$ be neighbours. A shortest path from $v$ to $w$, followed by $w'$, has length $i + 1$ and different vertices. A shortest path from $v$ to $w'$ has length $i$. These two paths are different, so $2i + 1 \ge 2n + 1$, and $i \ge n$. This is false. So $w$ has no neighbour in $D_i$.

    So for $1 \le i \le n - 1$ each $u \in D_i$ has one neighbour in $D_{i - 1}$, none in $D_i$, and so exactly $k - 1$ neighbours in $D_{i + 1}$. Each element of $D_{i + 1}$ has exactly one neighbour in $D_i$. So $|D_{i + 1}| = (k - 1) |D_i|$, and $|D_1| = k$. All inequalities of part 2 are equalities. A graph with equality is called a Moore graph.
4. For the Fano plane, $n = 3$ and $k = 3$. The bound is $1 + 3 + 6 + 12 = 22$, but the Heawood graph has $14$ vertices. The girth is $6 = 2n$, not $2n + 1$. From a point the layers are $1, 3, 6, 4$ by @ex:gpol-counts: the last layer has $4$ lines instead of $12$, since each line of $D_3$ has all its $3$ neighbours in $D_2$.
:::

::: solution exr:gpol-far-points
1. By @prop:gpol-counts there are $(1 + s)(1 + st) = 1 + s + st + s^2 t$ points. The point $x$ is collinear with $(t + 1) s$ other points. So
$$ (1 + s + st + s^2 t) - 1 - (t + 1) s = s^2 t $$
points are not collinear with $x$ and are not $x$.
2. Count by $y$. There are $(t + 1) s$ points $y \sim x$. Fix one. The points $z \sim y$ on the line $xy$ are $x$ or collinear with $x$, so they do not count. Let $M$ be one of the other $t$ lines through $y$. The point $x$ is not on $M$, since $M \ne xy$. By fact 1 the point $y$ is the only point of $M$ that is collinear with $x$. So the $s$ points $z \ne y$ of $M$ all count. This gives $(t + 1) s \cdot t s$ pairs.

    Count by $z$. Let $z \ne x$ be a point not collinear with $x$. The points $y$ with $y \sim x$ and $y \sim z$ form the set $\{x, z\}^\perp$, and it has $t + 1$ points by fact 3. So the number of pairs is $(t + 1)$ times the number of these points $z$. Comparing, this number is $(t + 1) t s^2 / (t + 1) = s^2 t$.
:::

::: solution exr:gpol-no-23
We use the facts 1, 2 and 3 of @sec:gpol-higman. A point $q \in X$ is not on $L_i$, since otherwise $q \sim \infty$. So $q$ is collinear with exactly one point of $L_i$, and this point is not $\infty$. So the label $f(q)$ is well defined.

1. Let $M = qr$. The point $\infty$ is not on $M$, so it is collinear with exactly one point $u$ of $M$. Then $u \ne q, r$, since $q, r \in X$, and $M = \{q, r, u\}$. The line $\infty u$ is one of the lines $L_i$, so $u = p_i^{c}$ for some $i$ and $c$. The point $u$ is collinear with $q$ and with $r$, so $f(q)_i = c = f(r)_i$. Let $j \ne i$, and suppose that $f(q)_j = f(r)_j = c'$. The point $p = p_j^{c'}$ is collinear with $q$ and with $r$. It is not on $M$: it is not $q$ or $r$, since $p \sim \infty$, and it is not $u$, since $L_i$ and $L_j$ meet only in $\infty$. So $p$ is a point off $M$ that is collinear with two points of $M$, against fact 1. So the labels agree exactly in the position $i$.
2. By part 1, $f(w)$ agrees with $f(q)$ only in one position $i$, where $L_i$ contains the third point $u$ of the line $wq$. In the same way $f(r)$ agrees with $f(w)$ only in one position $j$, where $L_j$ contains the third point $u'$ of $wr$. Suppose that $i = j$. Then $u$ and $u'$ are points of $L_i$ that are collinear with $w$, and $w$ is not on $L_i$. By fact 1, $u = u'$. Then the lines $wq$ and $wr$ have the two common points $w$ and $u$, so they are equal, and $q \sim r$. This is false. So $i \ne j$. Each entry is $0$ or $1$, so an entry that changes twice comes back. The entries in the positions other than $i$ and $j$ change from $f(q)$ to $f(w)$ and again from $f(w)$ to $f(r)$. The entries in the positions $i$ and $j$ change once. So $f(q)$ and $f(r)$ agree exactly in the two positions other than $i$ and $j$.
3. By fact 3, the set $\{q, r\}^\perp$ has $t + 1 = 4$ points. None of them is in $X$, so each of them is collinear with $\infty$. None of them is $\infty$, since $q \in X$. So each lies on one of the lines $L_i$. Two of them are not on the same $L_i$: both are collinear with $q$, and $q$ is collinear with only one point of $L_i$. So there is exactly one of them on each $L_i$. This point of $L_i$ is collinear with $q$ and with $r$, so $f(q)_i = f(r)_i$ for each $i$.
4. Let $u = p_i^{f(q)_i}$. Then $u \sim q$. Let $r$ be the third point of the line $qu$. The point $\infty$ is not on $qu$, since $q \in X$, and it is collinear with $u$. By fact 1 it is not collinear with $r$, and $r \ne \infty$. So $r \in X$ and $r \sim q$. By part 1, $f(q)$ and $f(r)$ agree only in the position of the line $L_i$ that contains $u$, that is, in the position $i$.
5. By part 4 there are points $r_1 \sim q$, $r_2 \sim r_1$ and $u \sim r_2$ in $X$ such that consecutive labels agree only in the positions $1$, $2$ and $3$, in this order. The entry in the position $1$ changes in the second and the third step, so it comes back to $f(q)_1$. In the same way the positions $2$ and $3$ change twice. The position $4$ changes in all three steps. So $f(u)$ and $f(q)$ agree in exactly three positions. In particular $u \ne q$. By parts 1, 2 and 3, two different points of $X$ have labels that agree in $1$, $2$ or $4$ positions. This is a contradiction. So there is no generalized quadrangle of order $(2, 3)$.

This is the argument of Cameron for each $t$ [@cameronpps, Theorem 7.3]. With $t + 1$ lines through $\infty$ in place of $4$, the same steps give $3 = t + 1$ or $3 = (t + 1) - 2$, so $t = 2$ or $t = 4$, if $t \ge 2$.
:::

::: solution exr:gpol-spread
1. The five splittings
$$ \{12, 34, 56\}, \quad \{13, 25, 46\}, \quad \{14, 26, 35\}, \quad \{15, 24, 36\}, \quad \{16, 23, 45\} $$
contain each of the $15$ pairs exactly once. So they are pairwise disjoint.
2. Pairwise disjoint lines have pairwise disjoint sets of points. Each line has $3$ points, and there are $15$ points. So there are at most $5$ such lines. Five of them contain $15$ different points, so they contain each point exactly once.
3. Two lines are disjoint if and only if, in the dual geometry, the two points are not on a common line. So a set of five pairwise disjoint lines is a set of five points of the dual, no two of them collinear. This is an ovoid of the dual, in the sense of the proof of @prop:gpol-doily. By @exr:gpol-dual the dual is a generalized quadrangle of order $(2, 2)$, so Step 7 of that proof applies to it, and the dual has exactly $6$ ovoids. So there are exactly $6$ sets of five pairwise disjoint lines. In the language of the letters, each of them splits the $15$ pairs into five splittings.
:::

::: solution exr:gpol-opposite-paths
1. A path of length $6$ from $x$ to $y$ is a shortest path, since $d(x, y) = 6$. Its second vertex is a line $L$ through $x$. As in the proof of @prop:gpol-apartment, $d(L, y) = 5$. By part 3 of @lem:gpol-paths there is exactly one path of length $5$ from $L$ to $y$. So the paths of length $6$ correspond to the lines through $x$, and there are $t + 1$ of them.
2. Let $P = x_0, \dots, x_6$ and $Q = z_0, \dots, z_6$ be different paths of this kind. By part 1 their second vertices differ. The proof of part 1 of @prop:gpol-apartment shows that they have no common vertex other than $x$ and $y$: if $x_i = z_j$ with $0 < i, j < 6$, then $i = j$, and part 3 of @lem:gpol-paths gives $x_1 = z_1$. So $P$, followed by $Q$ backwards, is a cycle of length $12$, an apartment.
3. On an apartment through $x$ and $y$, the two vertices have the distance $6$ in the graph. By the remark before @prop:gpol-apartment they are opposite vertices of the cycle. So the cycle is the union of two different paths of length $6$ from $x$ to $y$. Conversely, by part 2 each pair of different paths gives an apartment, and the apartment determines the pair. So there are $\binom{t + 1}{2} = (t + 1) t / 2$ apartments through $x$ and $y$.
4. The points opposite to $x$ form the last layer $D_6$, and by the proof of @prop:gpol-counts with $m = 3$ it has $s^3 t^2$ elements. For $H(2)$ we get $3$ paths, $3$ apartments and $32$ opposite points, as in @ex:gpol-hexagon-layers.
:::

::: solution exr:gpol-compute-35
The test `TestThreeFive` of examples/G25/polygon makes this computation.

1. The incidence graph has diameter $4$ and girth $8$.
2. There are $64 \cdot 45 / 2 = 1440$ pairs of points that are not collinear. For each of them the program finds $N = 32$, $S_1 = 72$ and $S_2 = 120$. The formulas of the proof give $N = s^2 t - st - s + t = 45 - 15 - 3 + 5 = 32$, $S_1 = (t + 1)(t - 1) s = 6 \cdot 4 \cdot 3 = 72$ and $S_2 = (t + 1) t (t - 1) = 6 \cdot 5 \cdot 4 = 120$.
3. The program finds only the values $n(z) = 0$, $2$ and $4$. Over all pairs and all $z$, these occur $2880$, $34560$ and $8640$ times, out of $1440 \cdot 32 = 46080$. If only these three values occur for one pair, the three counts $N$, $S_1$ and $S_2$ fix their numbers: with $a_0 + a_2 + a_4 = 32$, $2 a_2 + 4 a_4 = 72$ and $2 a_2 + 12 a_4 = 120$ we get $a_4 = 6$, $a_2 = 24$ and $a_0 = 2$. This agrees with the totals, since $1440 \cdot 2 = 2880$, $1440 \cdot 24 = 34560$ and $1440 \cdot 6 = 8640$. The program does not explain why the values are even.
4. There are $46080 / 3 = 15360$ sets of three points that are not collinear in pairs, since each set arises from three choices of the pair $p_1, p_2$. Of these, $960$ have $0$ common neighbours, $11520$ have $2$, and $2880$ have $4$. The numbers are not all equal. This agrees with part 2 of @exr:gpol-triads, since $t = 5 < 9 = s^2$.
:::

::: solution exr:gpol-symplectic
1. A line of $\mathbf{P}^3(F)$ through $p$ is $\langle x, v \rangle$ with $v \notin \langle x \rangle$. Since $B$ is alternating, $B(\alpha x + \beta v, \gamma x + \delta v) = (\alpha \delta - \beta \gamma) B(x, v)$. So the line is totally isotropic if and only if $B(x, v) = 0$, that is, $v \in x^\perp$. The map $v \mapsto B(x, v)$ is a linear form, and it is not $0$, since $B$ is nondegenerate. So $x^\perp$ has the dimension $3$, and it contains $x$. So the lines through $p$ are the lines through $p$ in the plane $\mathbf{P}(x^\perp)$. For $F = \mathbb{F}_q$ there are $q + 1$ of them.
2. A linear form on a space of dimension $2$ is $0$, or its image is $F$ and its kernel has the dimension $2 - 1 = 1$.
3. First the fact. Let $W$ be a subspace with $B(W, W) = 0$. The map $E \to W^*$ that sends $e$ to $B(e, \cdot)$ restricted to $W$ is onto: each linear form on $W$ extends to $E$, and each linear form on $E$ is $B(e, \cdot)$ for some $e$, since $B$ is nondegenerate. Its kernel is $W^\perp$. So $\dim W^\perp = 4 - \dim W$. Since $W \subseteq W^\perp$, we get $\dim W \le 2$. Now suppose that the form of part 2 is $0$. Then $B(x, u) = B(x, v) = 0$, and also $B(u, v) = 0$ and $B(w, w) = 0$ for each $w$. So $W = \langle x, u, v \rangle$ has $B(W, W) = 0$. Since $p$ is not on $L$, the vector $x$ is not in $\langle u, v \rangle$, and $\dim W = 3$. This contradicts the fact.
4. So the kernel is $\langle w \rangle$ for some $w \in \langle u, v \rangle$, $w \ne 0$. Then $\langle w \rangle$ is a point of $L$, and $M = \langle x, w \rangle$ is a totally isotropic line through $p$ and $\langle w \rangle$. So $(\langle w \rangle, M)$ is a way from $p$ to $L$. Let $(\langle w' \rangle, M')$ be a way. Then $M'$ is totally isotropic and contains $x$ and $w'$, so $B(x, w') = 0$, and $\langle w' \rangle = \langle w \rangle$. The line $M'$ passes through the two different points $p$ and $\langle w \rangle$, so $M' = M$. This is property 3. Each line has $|F| + 1 \ge 3$ points, and by part 1 each point lies on $|F| + 1 \ge 3$ lines. This is property 1. The line $\langle e_1, e_3 \rangle$ is totally isotropic, since $B(e_1, e_3) = 0$, and the point $\langle e_2 \rangle$ is not on it. This is property 2. By @prop:gpol-four the geometry is a weak generalized quadrangle. For $F = \mathbb{F}_q$ it has the order $(q, q)$.
:::

::: solution exr:gpol-thin
1. Let $p_0$ lie on the two lines $A_0$ and $B_0$.

    Step 1. Each line $L \ne A_0, B_0$ meets exactly one of $A_0$ and $B_0$. The point $p_0$ is not on $L$, since $A_0$ and $B_0$ are the only lines through $p_0$. By property 3 of @prop:gpol-four there is exactly one way $(x, M)$ from $p_0$ to $L$. Here $M$ is $A_0$ or $B_0$, and it meets $L$ in $x$. If $L$ met $A_0$ in $a$ and $B_0$ in $b$, then $(a, A_0)$ and $(b, B_0)$ would be two different ways.

    Step 2. Two classes. Let $\mathcal{R}$ be the set of the lines other than $A_0$ that meet $A_0$, and let $\mathcal{C}$ be the set of the lines other than $B_0$ that meet $B_0$. Then $B_0 \in \mathcal{R}$ and $A_0 \in \mathcal{C}$. By Step 1 each line lies in exactly one of the two sets.

    Step 3. Each point $z$ lies on exactly one line of $\mathcal{R}$ and on exactly one line of $\mathcal{C}$. Let $z$ be on $A_0$. Then $A_0 \in \mathcal{C}$, and the other line through $z$ meets $A_0$, so it is in $\mathcal{R}$. Let $z$ be off $A_0$, and let $(a, M)$ be the way from $z$ to $A_0$. Then $M \in \mathcal{R}$. Let $K$ be the other line through $z$. If $K \in \mathcal{R}$, then $K$ meets $A_0$ in a point $a'$, and $(a', K)$ is a second way from $z$ to $A_0$. So $K \in \mathcal{C}$. We write $R(z)$ and $C(z)$ for the two lines through $z$. In particular, two different lines of the same class have no common point.

    Step 4. Each $R \in \mathcal{R}$ and each $C \in \mathcal{C}$ meet in exactly one point. They have at most one common point, since the incidence graph has no cycle of length $4$. Let $x$ be a point of $C$, and suppose that $x$ is not on $R$. The way $(y, M)$ from $x$ to $R$ has $M = C$ or $M = R(x)$. If $M = R(x)$, then $R(x)$ and $R$ are lines of $\mathcal{R}$ with the common point $y$, so $R(x) = R$ by Step 3, and $x$ is on $R$. This is false. So $M = C$, and $C$ meets $R$ in $y$.

    Step 5. The map $z \mapsto (R(z), C(z))$ is a bijection from the points onto $\mathcal{R} \times \mathcal{C}$. It is injective, since two points on two common lines would give a cycle of length $4$. It is onto by Step 4. A point $z$ lies on a line $R \in \mathcal{R}$ if and only if $R(z) = R$, so the points of $R$ go to the row $\{R\} \times \mathcal{C}$. In the same way the points of $C \in \mathcal{C}$ go to the column $\mathcal{R} \times \{C\}$. So $\mathcal{H}$ is isomorphic to the grid $\mathcal{R} \times \mathcal{C}$. Each point of $A_0$ lies on exactly one line of $\mathcal{R}$, and each line of $\mathcal{R}$ meets $A_0$ in exactly one point, so $|\mathcal{R}|$ is the number of points of $A_0$. This is at least $2$ by @lem:gpol-far. In the same way $|\mathcal{C}| \ge 2$.
2. Let $\mathcal{G}$ be a weak generalized quadrangle with exactly two points on each line. By @exr:gpol-dual its dual is a weak generalized quadrangle in which each point lies on exactly two lines. By part 1 the dual is a grid, so $\mathcal{G}$ is the dual of a grid. Conversely, a grid is a weak generalized quadrangle by @sec:gpol-definition, so its dual is one by @exr:gpol-dual. The lines of the dual are the points of the grid, and each of them has the two points "row" and "column". The dual of the grid $A \times B$ has an order if and only if $|A| = |B|$. For $|A| = |B| = m$ finite, the order is $(1, m - 1)$.
:::

::: solution exr:gpol-triads
1. Let $\{x, y, z\}$ be a triad. Take $p_1 = x$ and $p_2 = y$ in the proof of @thm:gpol-higman. Then $z \in Z$. The centers of the triad lie in $T = \{x, y\}^\perp$, so their number is $n(z)$. Let $t = s^2$. The last steps of the proof are equivalences: $S_1^2 \le N (S_1 + S_2)$ holds with equality if and only if $t (s - 1)(s^2 - t) = 0$. So $S_1^2 = N \sum n(z)^2$, and this is equality in @eq:gpol-squares. Then $\sum_{i < j} (a_i - a_j)^2 = 0$, so all numbers $n(z)$ are equal, and each of them is $S_1 / N$. Now
$$ N = s^4 - s^3 - s + s^2 = s (s - 1)(s^2 + 1), \qquad S_1 = (s^2 + 1)(s^2 - 1) s , $$
so $n(z) = (s^2 - 1)/(s - 1) = s + 1$. For $Q^{-}(5, 2)$ this is the number $3$ of @sec:gpol-higman.
2. If all $n(z)$ are equal, then @eq:gpol-squares is an equality, so $S_1^2 = N (S_1 + S_2)$. By the same steps $t (s - 1)(s^2 - t) = 0$. In a generalized quadrangle $s, t \ge 2$, so $t = s^2$.
3. In $W(3, q)$ two points $\langle u \rangle$ and $\langle v \rangle$ are collinear if and only if $B(u, v) = 0$. Let $\{\langle x \rangle, \langle y \rangle, \langle z \rangle\}$ be a triad. A point $\langle w \rangle$ is a center if and only if $w \in \langle x, y, z \rangle^\perp$ and $\langle w \rangle$ is none of the three points. A center $\langle w \rangle = \langle x \rangle$ is not possible, since $B(x, y) \ne 0$. By the fact in part 3 of @exr:gpol-symplectic, $\dim U^\perp = 4 - \dim U$ for each subspace $U$. If $x, y, z$ are independent, then $\langle x, y, z \rangle^\perp$ has the dimension $1$, and there is exactly $1$ center. Otherwise $z \in \langle x, y \rangle$, since $x$ and $y$ are independent, and $\langle x, y \rangle^\perp$ has the dimension $2$. Then there are $q + 1$ centers. So the triads with $q + 1$ centers are the sets of three points on a line of $\mathbf{P}^3(\mathbb{F}_q)$ that is not totally isotropic. Any three points of such a line form a triad: two different points of the line span it, so $B$ is not $0$ on them. For $q = 3$ there are $130 - 40 = 90$ such lines, each with $\binom{4}{3} = 4$ triads. This gives the $360$ triads with $4$ centers that the test `TestHigman` finds. It finds $2880$ triads with $1$ center.
:::

::: solution exr:gpol-63
1. By part 2 of @lem:gpol-octonion-rules, $x^2 = -N(x)$ for $x \in V$. By @def:gpol-split-octonions, $N(x) = \det a - \det b$. So $x^2 = 0$ if and only if $\det a = \det b$.
2. Over $\mathbb{F}_2$ we have $-u = u$, so a matrix of trace $0$ is $a = \begin{pmatrix} u & v \\ w & u \end{pmatrix}$. Its determinant is $u^2 - v w = u + v w$, since $u^2 = u$ in $\mathbb{F}_2$. For each of the $4$ choices of $(v, w)$ exactly one $u$ gives the determinant $0$, and the other one gives $1$. So $4$ matrices have the determinant $0$, and $4$ have the determinant $1$.
3. An invertible matrix has a first column $\ne 0$, in $3$ ways, and a second column outside the span of the first, in $4 - 2 = 2$ ways. So $6$ of the $16$ matrices are invertible, and their determinant is $1$. The other $10$ have the determinant $0$.
4. By part 1 we count the pairs $(a, b)$ with $\operatorname{tr} a = 0$ and $\det a = \det b$. There are $4 \cdot 10 + 4 \cdot 6 = 64$ of them. Without $x = 0$ there are $63$.
5. Let $A(\delta)$ be the number of matrices of trace $0$ with the determinant $\delta$, and $B(\delta)$ the number of all matrices with the determinant $\delta$. A matrix of trace $0$ is $\begin{pmatrix} u & v \\ w & -u \end{pmatrix}$, with the determinant $-u^2 - v w$. For $u = 0$ the equation $v w = 0$ has $2q - 1$ solutions, and for each $u \ne 0$ the equation $v w = -u^2$ has $q - 1$ solutions. So $A(0) = (2q - 1) + (q - 1)^2 = q^2$, and the sum of $A(\delta)$ over $\delta \ne 0$ is $q^3 - q^2$. The group $GL_2(\mathbb{F}_q)$ has $(q^2 - 1)(q^2 - q)$ elements, as in part 3. The determinant is a homomorphism onto $\mathbb{F}_q^\times$, so $B(\delta) = (q^2 - 1) q$ for each $\delta \ne 0$, and $B(0) = q^4 - (q^2 - 1)(q^2 - q) = q^3 + q^2 - q$. So the number of pairs is
$$ A(0) B(0) + \sum_{\delta \ne 0} A(\delta) B(\delta) = q^2 (q^3 + q^2 - q) + (q^3 - q^2)(q^3 - q) = q^6 . $$
So $q^6 - 1$ elements $x \ne 0$ of $V$ have $x^2 = 0$. Each point of $H(q)$ has $q - 1$ nonzero vectors, so there are $(q^6 - 1)/(q - 1) = (1 + q)(1 + q^2 + q^4)$ points. This is the number of @thm:gpol-hexagon.
:::

::: solution exr:gpol-subpolygon
1. An ordinary $k$-gon in $\mathcal{G}$ gives a cycle of length $2k$ in the incidence graph of $\mathcal{G}$. But $2k < 2n$, the girth.
2. The incidence graph of $\mathcal{H}$ is a subgraph of the incidence graph of $\mathcal{G}$. It has a cycle of length $2m$, and this is a cycle in the graph of $\mathcal{G}$. So $2m \ge 2n$. For an example, take a cycle of length $10$ in the quadrangle of @sec:gpol-opening, as in the first check of @sec:gpol-order, and take its five points and five lines. The subgeometry has no incidence other than the edges of the cycle. Indeed, a further edge would join two vertices of the cycle at a distance $d \in \{3, 5\}$ along the cycle, and it would close a cycle of length at most $d + 1 \le 6 < 8$. So the subgeometry is an ordinary pentagon, a weak generalized $5$-gon by @exr:gpol-ordinary. In each thick weak generalized $n$-gon, @prop:gpol-thick gives in the same way an ordinary $(n + 1)$-gon.
3. Let $x$ and $y$ be elements of $\mathcal{H}$ at the distance $k \le n$ in $\mathcal{H}$. A shortest path in $\mathcal{H}$ from $x$ to $y$ has no return, and it is a path in $\mathcal{G}$. Its length is $k \le n$, so by part 3 of @lem:gpol-paths the distance in $\mathcal{G}$ is $k$.
4. A splitting of three of these pairs uses each letter once, so it matches $\{1, 2, 3\}$ with $\{4, 5, 6\}$. Write it as $\{1 \, (\pi(1) + 3), \ 2 \, (\pi(2) + 3), \ 3 \, (\pi(3) + 3)\}$ for a permutation $\pi$ of $\{1, 2, 3\}$. So there are $6$ lines, and each has $3$ of the $9$ points. Two lines for $\pi$ and $\pi'$ have a common pair $a (\pi(a) + 3)$ if and only if $\pi^{-1} \pi'$ fixes $a$. If $\pi$ and $\pi'$ are different and both even, or both odd, then $\pi^{-1} \pi'$ is a $3$-cycle, and it fixes nothing. If one is even and the other odd, then $\pi^{-1} \pi'$ is a transposition, and it fixes exactly one letter. So the three lines of even permutations are pairwise disjoint, and they cover the $9$ points. The same holds for the three lines of odd permutations, and a line of each kind meet in exactly one point. As in Step 5 of the solution of @exr:gpol-thin, the map from a point to its two lines is a bijection onto the pairs of an even and an odd line. So the subgeometry is the grid with the even lines as rows and the odd lines as columns. It has the order $(2, 1)$.
:::

::: solution exr:gpol-compute-dual
1. Let $L$ be a line through $x$. As in the proof of @prop:gpol-apartment, $d(L, y) = 5$. By part 3 of @lem:gpol-paths there is exactly one path of length $5$ from $L$ to $y$. Its second vertex is a point $z$ of $L$ with $d(z, y) = 4$, and $z \ne x$, since $d(x, y) = 6$. A second point $z'$ of $L$ with $d(z', y) = 4$ would give a second path of length $5$ from $L$ to $y$. So $L$ has exactly one point of $x^{y}$.
2. An isomorphism $\varphi$ maps points to points, lines to lines, and keeps incidence. So it keeps the distances in the incidence graph, and it maps $x^{y}$ onto $\varphi(x)^{\varphi(y)}$. So the triples $(x, y, y')$ with a given number $k$ of common points go bijectively to the triples of the same kind in the image.
3. The test `TestHexagonDual` of examples/G25/polygon computes the numbers. For $H(2)$ it finds $24192$ pairs with $k = 1$ and $7056$ pairs with $k = 3$, and no pair with $k = 0$ or $k = 2$. For the dual it finds $4032$ pairs with $k = 0$, $12096$ with $k = 1$, $12096$ with $k = 2$ and $3024$ with $k = 3$. In both cases the total is $63 \binom{32}{2} = 31248$, since each point has $32$ opposite points.
4. The numbers differ, so by part 2 there is no isomorphism from $H(2)$ onto its dual.
:::

::: solution exr:gpol-lean-flags
```lean
import Mathlib

open Finset in
theorem flags {P L : Type*} [Fintype P] [Fintype L] (I : P → L → Prop) [DecidableRel I]
    (s t : ℕ) (hs : ∀ l, (univ.filter (fun p => I p l)).card = s + 1)
    (ht : ∀ p, (univ.filter (fun l => I p l)).card = t + 1) :
    Fintype.card P * (t + 1) = Fintype.card L * (s + 1) := by
  calc Fintype.card P * (t + 1) = ∑ p, (univ.filter (fun l => I p l)).card := by
        simp [ht]
    _ = ∑ l, (univ.filter (fun p => I p l)).card :=
        sum_card_bipartiteAbove_eq_sum_card_bipartiteBelow I
    _ = Fintype.card L * (s + 1) := by simp [hs]
```

The first sum counts the flags by the points: each point contributes its $t + 1$ lines. The second sum counts them by the lines. The lemma says that the two sums of a relation between two finite sets are equal.
:::
