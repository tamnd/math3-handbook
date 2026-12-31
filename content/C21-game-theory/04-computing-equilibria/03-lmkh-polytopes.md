---
title: Best-response polytopes
---

Support enumeration treats each pair of supports as a new problem. A better method looks at the geometry of all best responses at once. If we add a constant $c$ to every entry of $A$, the payoff $x^{\mathsf T} A y$ grows by $c$ for every pair of mixed strategies. So the best responses do not change, and neither do the equilibria or nondegeneracy. The same holds for $B$. So in this section and the next we assume that all entries of $A$ and $B$ are positive.

::: definition def:lmkh-labels (Best-response polytopes and labels) {lean="none: no Lean tie is planned"}
Let $(A, B)$ be an $m \times n$ bimatrix game with $A > 0$ and $B > 0$. Its **best-response polytopes** are
$$ P = \{ x \in \mathbb{R}^m : x \ge 0 , \ B^{\mathsf T} x \le \mathbf 1 \} , \qquad Q = \{ y \in \mathbb{R}^n : y \ge 0 , \ A y \le \mathbf 1 \} . $$
The labels are the numbers $1, \dots, m + n$: the rows are $1, \dots, m$ and the columns are $m + 1, \dots, m + n$. A point $x \in P$ has the label $i$ if $x_i = 0$, and the label $m + j$ if $(B^{\mathsf T} x)_j = 1$. A point $y \in Q$ has the label $m + j$ if $y_j = 0$, and the label $i$ if $(A y)_i = 1$. We write $L(x)$ and $L(y)$ for the sets of labels. A pair $(x, y) \in P \times Q$ is **completely labeled** if $L(x) \cup L(y) = \{ 1, \dots, m + n \}$.
:::

Each [[best-response-polytope]] is a polyhedron (@def:cvxs-polyhedron), and it is bounded: if $x \in P$, then $x_i B_{i1} \le (B^{\mathsf T} x)_1 \le 1$, so $0 \le x_i \le 1 / B_{i1}$. So it is a polytope by @prop:cvxs-minkowski-weyl-bounded. Each label of $P$ belongs to exactly one of its $m + n$ inequalities, and we say that the label is the label of that inequality. The label $i$ says "the row $i$ is not played" when it comes from $x$, and "the row $i$ is a best response" when it comes from $y$. A [[completely-labeled-pair]] says that every row is unused or a best response, and so is every column. This is the support condition @eq:sgam-support in other words.

::: proposition prop:lmkh-labels (Equilibria are completely labeled pairs) {lean="none: no Lean tie is planned"}
Let $A > 0$ and $B > 0$. If $(x, y) \in P \times Q$ is completely labeled and $(x, y) \ne (0, 0)$, then $x \ne 0$, $y \ne 0$, and
$$ \bar x = \frac{x}{\mathbf 1^{\mathsf T} x} , \qquad \bar y = \frac{y}{\mathbf 1^{\mathsf T} y} $$
is a Nash equilibrium. Every Nash equilibrium $(\bar x, \bar y)$ arises in this way from exactly one completely labeled pair, namely $x = \bar x / \max_j (B^{\mathsf T} \bar x)_j$ and $y = \bar y / \max_i (A \bar y)_i$.
:::

::: proof
The point $x = 0$ has the labels $1, \dots, m$ and no other, since $B^{\mathsf T} 0 = 0$. If $x = 0$, the labels $m + 1, \dots, m + n$ must come from $y$, so $y_j = 0$ for all $j$, and $(x, y) = (0, 0)$. In the same way $y = 0$ forces $x = 0$. So $x \ne 0$ and $y \ne 0$, and $\bar x \in \Delta_m$, $\bar y \in \Delta_n$.

Let $\bar x_i > 0$. Then $x_i > 0$, so $i \notin L(x)$, and the label $i$ comes from $y$: $(A y)_i = 1$. Since $A y \le \mathbf 1$, the row $i$ gives the largest entry of $A y$, so of $A \bar y = A y / \mathbf 1^{\mathsf T} y$, and it is a best response to $\bar y$. In the same way every column in the support of $\bar y$ is a best response to $\bar x$. By @prop:sgam-support, $(\bar x, \bar y)$ is an equilibrium.

Conversely, let $(\bar x, \bar y)$ be an equilibrium, and let $u = \max_i (A \bar y)_i$ and $v = \max_j (B^{\mathsf T} \bar x)_j$. These are positive since $A, B > 0$. Then $x = \bar x / v \in P$ and $y = \bar y / u \in Q$. For each row $i$, either $\bar x_i = 0$, and $i \in L(x)$, or $i$ is a best response to $\bar y$ by @prop:sgam-support, so $(A y)_i = 1$ and $i \in L(y)$. The same holds for the columns, so $(x, y)$ is completely labeled, and its normalization is $(\bar x, \bar y)$. If a completely labeled pair $(x', y')$ has the normalization $(\bar x, \bar y)$, then $x' = s \bar x$ for some $s > 0$, and some column $j$ in the support of $\bar y$ gives $(B^{\mathsf T} x')_j = 1$ and $(B^{\mathsf T} \bar x)_j = v$. So $s = 1 / v$ and $x' = x$. In the same way $y' = y$.
:::

The pair $(0, 0)$ is completely labeled too, but it is no equilibrium. It is often called the artificial equilibrium, and it is the start of the algorithm of @sec:lmkh-algorithm. The algorithm walks along the edges of $P$ and $Q$, so we need the shape of these polytopes in a nondegenerate game. A vertex of $P$ is an extreme point (@def:cvxs-extreme-point). By @prop:cvxs-extreme-active, $x \in P$ is a vertex if and only if the inequalities that hold with equality at $x$ include $m$ with linearly independent normals.

::: lemma lem:lmkh-simple (The polytopes of a nondegenerate game) {lean="none: no Lean tie is planned"}
Let $(A, B)$ be a nondegenerate game with $A > 0$ and $B > 0$.

1. Every point of $P$ has at most $m$ labels.
2. A point of $P$ is a vertex if and only if it has exactly $m$ labels. The normals of its $m$ inequalities are linearly independent, and the vertex is the only point with these labels.
3. Let $u$ be a vertex of $P$ and $k \in L(u)$. The points of $P$ whose labels include $L(u) \setminus \{ k \}$ form a segment from $u$ to a second vertex $u'$, and $L(u') = (L(u) \setminus \{ k \}) \cup \{ \ell \}$ for one label $\ell \notin L(u)$.
4. Conversely, if every vertex of $P$ has at most $m$ labels and every vertex of $Q$ at most $n$, then the game is nondegenerate.

The same holds for $Q$ with $n$ in place of $m$.
:::

::: proof
Part 1. The point $0$ has the $m$ labels $1, \dots, m$. Let $x \in P$, $x \ne 0$, with the support $I$, and let $\bar x = x / \mathbf 1^{\mathsf T} x$. The labels of $x$ in $\{ 1, \dots, m \}$ are the $m - |I|$ rows outside $I$. If $x$ has the label $m + j$, then $(B^{\mathsf T} x)_j = 1 \ge (B^{\mathsf T} x)_l$ for all $l$, so $j \in \mathrm{BR}_2(\bar x)$. By nondegeneracy there are at most $|I|$ such $j$. So $x$ has at most $m$ labels.

Part 2. A vertex has $m$ inequalities with equality and independent normals, so it has at least $m$ labels, and by part 1 exactly $m$. Conversely, let $x \in P$ have exactly $m$ labels, and suppose that the normals of their inequalities are dependent. Then some $d \ne 0$ is orthogonal to all $m$ normals, and on the line $x + t d$ the $m$ inequalities stay equalities. The line meets the bounded set $P$ in a segment, and the $m$ equations do not end it. So at an end of the segment some other inequality of $P$ holds with equality. That end has $m + 1$ labels, which contradicts part 1. So the normals are independent, and $x$ is a vertex, and the only solution of its $m$ equations.

Part 3. The $m - 1$ equations of the labels in $L(u) \setminus \{ k \}$ have independent normals, so their solutions form a line through $u$. Let $a$ be the normal of the inequality $a^{\mathsf T} z \le b$ of the label $k$. It is independent of the other $m - 1$ normals, so we can choose a direction $d$ of the line with $a^{\mathsf T} d < 0$. The points $u - t d$ with $t > 0$ violate the inequality of $k$, so they are not in $P$. The points $u + t d$ with small $t > 0$ are in $P$: the inequality of $k$ becomes strict, the other $m - 1$ stay equalities, and the inequalities that are strict at $u$ stay strict. Since $P$ is bounded, there is a largest $t^* > 0$ with $u + t^* d \in P$, and at $u' = u + t^* d$ a new inequality holds with equality. Its label $\ell$ is not in $L(u)$. By part 1, $u'$ has exactly the labels $(L(u) \setminus \{ k \}) \cup \{ \ell \}$, and by part 2 it is a vertex.

Part 4. Let $\bar x \in \Delta_m$ have the support $I$ and let $v = \max_j (B^{\mathsf T} \bar x)_j$. The point $x = \bar x / v$ of $P$ has the labels of the rows outside $I$ and the labels $m + j$ of the columns $j \in \mathrm{BR}_2(\bar x)$. Suppose that $|\mathrm{BR}_2(\bar x)| > |I|$, so that $x$ has a set $M$ of at least $m + 1$ labels. The points of $P$ at which the inequalities of $M$ are equalities form a nonempty compact convex set $F$. By @thm:cvxs-minkowski it has an extreme point $z$. If $z = \frac12 (a + b)$ with $a, b \in P$, then each inequality of $M$ is an equality at $a$ and at $b$, so $a, b \in F$ and $a = b = z$. So $z$ is a vertex of $P$ with at least $m + 1$ labels. The case of $Q$ is the same.
:::

So the nondegeneracy of a game is a finite test: list the vertices of $P$ and $Q$, and count their labels. Each vertex is fixed by its set of labels, so $P$ has at most $\binom{m + n}{m}$ vertices. By part 3 each vertex lies on exactly $m$ edges of this kind, one for each label that we drop, and polytopes with this property are called simple. If we drop a label at a vertex and follow the edge, we pick up exactly one new label at the other end.

Take the $3 \times 2$ game
$$ A = \begin{pmatrix} 6 & 1 \\ 4 & 2 \\ 1 & 3 \end{pmatrix} , \qquad B = \begin{pmatrix} 5 & 4 \\ 4 & 5 \\ 3 & 1 \end{pmatrix} . $$ {#eq:lmkh-example}
Here $P \subset \mathbb{R}^3$ has the inequalities $x \ge 0$ (labels $1, 2, 3$), $5 x_1 + 4 x_2 + 3 x_3 \le 1$ (label $4$) and $4 x_1 + 5 x_2 + x_3 \le 1$ (label $5$). The polygon $Q \subset \mathbb{R}^2$ has $y \ge 0$ (labels $4, 5$), $6 y_1 + y_2 \le 1$ (label $1$), $4 y_1 + 2 y_2 \le 1$ (label $2$) and $y_1 + 3 y_2 \le 1$ (label $3$). The vertices and their labels are in the table, and @fig:lmkh-polytopes draws them.

| Vertex of $P$ | Labels | Vertex of $Q$ | Labels |
| --- | --- | --- | --- |
| $(0, 0, 0)$ | $1, 2, 3$ | $(0, 0)$ | $4, 5$ |
| $(0, 0, \frac13)$ | $1, 2, 4$ | $(0, \frac13)$ | $3, 4$ |
| $(0, \frac2{11}, \frac1{11})$ | $1, 4, 5$ | $(\frac1{10}, \frac3{10})$ | $2, 3$ |
| $(0, \frac15, 0)$ | $1, 3, 5$ | $(\frac18, \frac14)$ | $1, 2$ |
| $(\frac19, \frac19, 0)$ | $3, 4, 5$ | $(\frac16, 0)$ | $1, 5$ |
| $(\frac15, 0, 0)$ | $2, 3, 4$ | | |

Every vertex of $P$ has three labels and every vertex of $Q$ has two, so by part 4 of @lem:lmkh-simple the game is nondegenerate. The completely labeled pairs other than $(0, 0)$ are three:

- $(\frac15, 0, 0)$ with $(\frac16, 0)$, which gives the pure equilibrium $\bar x = (1, 0, 0)$, $\bar y = (1, 0)$;
- $(\frac19, \frac19, 0)$ with $(\frac18, \frac14)$, which gives $\bar x = (\frac12, \frac12, 0)$, $\bar y = (\frac13, \frac23)$;
- $(0, \frac2{11}, \frac1{11})$ with $(\frac1{10}, \frac3{10})$, which gives $\bar x = (0, \frac23, \frac13)$, $\bar y = (\frac14, \frac34)$.

We call them $E_1$, $E_2$ and $E_3$. The payoffs are $1 / \mathbf 1^{\mathsf T} y$ to the row player and $1 / \mathbf 1^{\mathsf T} x$ to the column player: $(6, 5)$, $(\frac83, \frac92)$ and $(\frac52, \frac{11}3)$. For $E_2$, for example, $A \bar y = (\frac83, \frac83, \frac73)$ and $B^{\mathsf T} \bar x = (\frac92, \frac92)$.

::: figure fig:lmkh-polytopes {fig=c21-lmkh-polytopes width=0.9}
The best-response polytopes of the game @eq:lmkh-example. Left: $P$, with its six vertices and their labels; the hidden edges are dashed. Right: $Q$, with the label of each side. The three equilibria $E_1$, $E_2$ and $E_3$ are the pairs of vertices whose labels together are $1, \dots, 5$.
:::

The polytope $P$ is also the set of feasible solutions of a linear program in the form of C4. Add the slack variables $r = \mathbf 1 - B^{\mathsf T} x$. Then $P$ is the set of $(x, r) \ge 0$ with $B^{\mathsf T} x + r = \mathbf 1$, and the labels of a point are the variables $x_i$ and $r_j$ that are zero there. By @prop:lpsx-bfs-extreme the vertices of $P$ correspond to the basic feasible solutions of this system (@def:lpsx-basic-solution), and the labels of a vertex are its nonbasic variables. Part 1 of @lem:lmkh-simple says that no basic variable is zero, so no basic feasible solution is degenerate in the sense of @def:lpsx-degenerate. This is the reason for the word nondegenerate.

::: check chk:lmkh-polytopes
1. Which labels does the point $(\frac1{10}, \frac1{10}, 0)$ of $P$ in @eq:lmkh-example have?
2. Why is $(0, 0)$ completely labeled?
3. In the game @eq:lmkh-example, which vertices of $Q$ have the label $2$?
:::
