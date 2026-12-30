---
title: Sperner's lemma
---

Sperner's lemma is a fact about labels on a grid in a simplex. We prove it with a count of pairs and an induction on the dimension, and we do the geometry in coordinates, so that a program can follow every step.

## The grid and its labels

Fix integers $n \ge 0$ and $k \ge 1$. We number the coordinates of $\mathbb{R}^{n + 1}$ from $0$ to $n$, and we write $\Delta_{n + 1}$ for the simplex of @eq:cvxs-simplex in $\mathbb{R}^{n + 1}$. The grid of fineness $k$ is
$$ V_k = \{ v \in \mathbb{Z}^{n + 1} : v_0 , \dots , v_n \ge 0 , \ v_0 + \dots + v_n = k \} . $$
Each $v \in V_k$ gives the point $v / k$ of $\Delta_{n + 1}$. The support of $v$ is $\operatorname{supp} v = \{ i : v_i > 0 \}$.

::: definition def:nfix-sperner-labeling (Sperner labeling) {lean="none: no Lean tie is planned"}
A **Sperner labeling** of $V_k$ is a map $\lambda \colon V_k \to \{ 0, \dots, n \}$ with $\lambda(v) \in \operatorname{supp} v$ for every $v \in V_k$.
:::

So the corner $k e_i$ has the label $i$, and the label $i$ does not occur on the face $v_i = 0$. A set of $n + 1$ points of $V_k$ is fully labeled if its labels are $0, 1, \dots, n$.

To cut the simplex into small simplices we change the coordinates. For $v \in V_k$ let
$$ y_j = v_0 + v_1 + \dots + v_{j - 1} \qquad (j = 1, \dots, n) . $$
With $y_0 = 0$ and $y_{n + 1} = k$ we get back $v_j = y_{j + 1} - y_j$ for $j = 0, \dots, n$. So the map $v \mapsto y$ is a bijection from $V_k$ onto the integer points of the region
$$ Y_k = \{ y \in \mathbb{R}^n : 0 \le y_1 \le y_2 \le \dots \le y_n \le k \} , $$
and the face $v_j = 0$ of the grid goes to the face $y_j = y_{j + 1}$ of $Y_k$. @fig:nfix-partial-sums shows the case $n = 2$. For $n = 0$ the grid is the single point $(k)$, and $Y_k$ is the space $\mathbb{R}^0$ with one point.

::: figure fig:nfix-partial-sums {fig=c21-nfix-partial-sums width=0.85}
The grid $V_3$ for $n = 2$, left, and its image under the partial sums $y_1 = v_0$, $y_2 = v_0 + v_1$, right. The triangle $\Delta_3$ becomes the triangle $0 \le y_1 \le y_2 \le 3$. The sides $v_0 = 0$, $v_1 = 0$ and $v_2 = 0$ go to the sides $y_1 = 0$, $y_1 = y_2$ and $y_2 = 3$.
:::

## Kuhn cells

::: definition def:nfix-kuhn-cell (Kuhn cell) {lean="none: no Lean tie is planned"}
Let $n \ge 1$, let $z \in \mathbb{Z}^n$, and let $\pi$ be a [[permutation]] of $\{ 1, \dots, n \}$. Put $y^0 = z$ and $y^j = y^{j - 1} + e_{\pi(j)}$ for $j = 1, \dots, n$. The set $\{ y^0, \dots, y^n \}$ is the chain of $(z, \pi)$. If all its points lie in $Y_k$, the corresponding $n + 1$ points of $V_k$ form a **Kuhn cell** of $V_k$. A facet of a chain or of a cell is a subset of $n$ of its points. For $n = 0$ the only cell is the point $(k)$.
:::

The step from $y^{j - 1}$ to $y^j$ adds $1$ to $y_{\pi(j)}$. In the coordinates $v$ it adds $1$ to $v_{\pi(j) - 1}$ and subtracts $1$ from $v_{\pi(j)}$. So two points $y^a$ and $y^b$ with $a < b$ differ by the sum of $e_j$ over the set $J = \{ \pi(a + 1), \dots, \pi(b) \}$ of distinct indices. Then $v_i$ changes by $[i + 1 \in J] - [i \in J]$, where $[P]$ is $1$ if $P$ is true and $0$ if not. This gives the fact that we use most: for two points $u$, $u'$ of one chain,
$$ | v_i(u) - v_i(u') | \le 1 \qquad (i = 0, \dots, n) . $$ {#eq:nfix-near}

The chain of $(z, \pi)$ is the set of corners of the simplex $\{ z + t : 1 \ge t_{\pi(1)} \ge t_{\pi(2)} \ge \dots \ge t_{\pi(n)} \ge 0 \}$. These simplices fill the space without overlap, and those in $Y_k$ fill $Y_k$; @exr:nfix-cube treats the unit cube. We do not use these facts. All our proofs work with the points. @fig:nfix-kuhn-cells shows the $36$ Kuhn cells of $V_6$ for $n = 2$.

::: figure fig:nfix-kuhn-cells {fig=c21-nfix-kuhn-cells width=0.85}
The Kuhn cells of $V_6$ for $n = 2$, in the coordinates $y$, left, and in the simplex, right. Each cell is a triangle $z, z + e_1, z + e_1 + e_2$ or $z, z + e_2, z + e_1 + e_2$. In the simplex each step moves one unit from one coordinate of $v$ to the next lower one, so the triangles are the small triangles of the usual grid.
:::

::: lemma lem:nfix-kuhn-cells (Kuhn cells) {lean="none: no Lean tie is planned"}
Let $n \ge 1$ and $k \ge 1$.

1. A chain determines $z$ and $\pi$.
2. Let $F$ be a facet of the chain $C$ of $(z, \pi)$. There is exactly one other chain $C'$ that contains $F$. If $C$ is a Kuhn cell of $V_k$ and $C'$ is not, then there is an $i$ with $v_i = 0$ at every point of $F$.
3. Let $F$ be a facet of a Kuhn cell of $V_k$ with $v_n = 0$ at every point of $F$. Drop the last coordinate of these points. Then $F$ becomes a Kuhn cell of the grid $V_k$ of dimension $n - 1$, every Kuhn cell of that grid arises in this way, and each such $F$ lies in exactly one Kuhn cell of $V_k$.
:::

::: proof
1. The coordinate sum of $y^j$ is $z_1 + \dots + z_n + j$. So the sums order the points of a chain, $y^0 = z$ is the point with the smallest sum, and $\pi(j)$ is the coordinate in which $y^j$ differs from $y^{j - 1}$.

2. The coordinate sums of the points of a chain are $n + 1$ consecutive integers $s, s + 1, \dots, s + n$, and $y^n - y^0 = (1, \dots, 1)$. Let $F = C \setminus \{ y^j \}$, and let $C' = F \cup \{ w \}$ be a chain.

If $0 < j < n$, the sums of the points of $F$ are $s, \dots, s + n$ without $s + j$. So $w$ has the sum $s + j$, and $w - y^{j - 1}$ and $y^{j + 1} - w$ are unit vectors with the sum $e_{\pi(j)} + e_{\pi(j + 1)}$. Thus $w = y^{j - 1} + e_{\pi(j)}$, which gives $C$, or $w = y^{j - 1} + e_{\pi(j + 1)}$, which gives the chain of $z$ and the permutation with $\pi(j)$ and $\pi(j + 1)$ exchanged.

If $j = 0$, the points of $F$ have the sums $s + 1, \dots, s + n$, so $w$ has the sum $s$ or $s + n + 1$. In the first case $w$ is the lowest point of $C'$ and $w = y^n - (1, \dots, 1) = y^0$, which gives $C$. In the second case $w = y^1 + (1, \dots, 1) = y^n + e_{\pi(1)}$, which gives the chain of $y^1$ and $(\pi(2), \dots, \pi(n), \pi(1))$. If $j = n$, in the same way $w = y^n$ or $w = y^{n - 1} - (1, \dots, 1) = z - e_{\pi(n)}$, with the chain of $z - e_{\pi(n)}$ and $(\pi(n), \pi(1), \dots, \pi(n - 1))$.

Now let $C$ lie in $Y_k$ and $C'$ not. Then $w \notin Y_k$, so some coordinate $v_i(w) = y_{i + 1} - y_i$ is negative, that is, at most $-1$. By @eq:nfix-near for the chain $C'$, each $u \in F$ has $v_i(u) \le v_i(w) + 1 \le 0$, and $v_i(u) \ge 0$ since $u \in Y_k$. So $v_i = 0$ on $F$.

3. The points with $v_n = 0$ are those with $y_n = k$. Let $C$ be the chain of $(z, \pi)$ in $Y_k$, and let $\pi(j_0) = n$. Along the chain $y_n$ is $z_n$ up to $y^{j_0 - 1}$ and $z_n + 1$ from $y^{j_0}$ on. Since $y_n \le k$ on $C$, at most the $n + 1 - j_0$ points $y^{j_0}, \dots, y^n$ have $y_n = k$. The facet $F$ has $n$ such points, so $j_0 = 1$, $z_n = k - 1$ and $F = \{ y^1, \dots, y^n \}$. Without the last coordinate, $F$ is the chain of $(z_1, \dots, z_{n - 1})$ and $(\pi(2), \dots, \pi(n))$. The first $n - 1$ partial sums of $(v_0, \dots, v_{n - 1})$ are $y_1, \dots, y_{n - 1}$, so $F$ is a Kuhn cell of the smaller grid. So $C$ is determined by $F$: it is the chain of $z = (z', k - 1)$ and $\pi = (n, \pi')$, where $z'$ and $\pi'$ belong to $F$.

For $n = 1$ the face is the point $y_1 = k$, the cell is $\{ k - 1, k \}$, and the claims are clear. Let $n \ge 2$. Conversely, let $(z', \pi')$ give a Kuhn cell of the smaller grid. Its top point $z' + (1, \dots, 1)$ lies in $Y_k$ of dimension $n - 1$, so $z'_{n - 1} \le k - 1$. Then the point $(z', k - 1)$ lies in $Y_k$, and so do the other points $(y', k)$ of the chain of $(z', k - 1)$ and $(n, \pi')$. This chain is a Kuhn cell of $V_k$ with the facet $F$. By part 2 the only other chain through $F$ adds the point $y^n + e_n$, whose coordinate $y_n = k + 1$ is too large. So $F$ lies in exactly one Kuhn cell of $V_k$.
:::

## Doors and the lemma

Fix a Sperner labeling $\lambda$ of $V_k$, with $n \ge 1$. A **fully labeled cell** is a Kuhn cell whose $n + 1$ points have the labels $0, 1, \dots, n$. A door of a cell is a facet whose $n$ labels are $0, 1, \dots, n - 1$.

::: lemma lem:nfix-doors (Doors) {lean="none: no Lean tie is planned"}
1. A fully labeled cell has exactly one door. Every other Kuhn cell has no door or two doors.
2. If a door lies in only one Kuhn cell of $V_k$, then $v_n = 0$ at its points. The restriction of $\lambda$ to the face $v_n = 0$ is a Sperner labeling, and the door is a fully labeled cell of the grid of dimension $n - 1$ for this labeling. Conversely, each fully labeled cell of that grid is a door that lies in exactly one Kuhn cell of $V_k$.
:::

::: proof
1. Let the cell $C$ have a door $F = C \setminus \{ w \}$. If $\lambda(w) = n$, then $C$ is fully labeled. Every other facet contains $w$, so it has the label $n$ and is not a door. If $\lambda(w) \ne n$, then $\lambda(w)$ is the label of exactly one point $u \in F$, the other labels of $F$ occur once, and the doors of $C$ are $F$ and $C \setminus \{ u \}$. A fully labeled cell has a door, the facet without the point with the label $n$.

2. By @lem:nfix-kuhn-cells, part 2, there is an $i$ with $v_i = 0$ on the door. Its labels lie in the supports, so the label $i$ does not occur on it. It has all labels $0, \dots, n - 1$, so $i = n$. On the face $v_n = 0$ we have $\lambda(v) \in \operatorname{supp} v \subseteq \{ 0, \dots, n - 1 \}$, so $\lambda$ is a Sperner labeling of the smaller grid, and the door is fully labeled for it. The converse is @lem:nfix-kuhn-cells, part 3.
:::

::: theorem thm:nfix-sperner (Sperner's lemma) {lean="none: no Lean tie is planned"}
For all $n \ge 0$ and $k \ge 1$, every Sperner labeling of $V_k$ has an odd number of fully labeled cells.
:::

The plan of the proof:

- use induction on $n$; for $n = 0$ there is one cell, with the label $0$;
- count the pairs (cell, door): their number has the parity of the number of fully labeled cells;
- a door that lies in two cells counts twice;
- a door that lies in one cell is a fully labeled cell of the face $v_n = 0$, and by induction there is an odd number of these.

::: proof
For $n = 0$ the only cell is the point $(k)$, with the label $0$. Let $n \ge 1$, and let $P$ be the number of pairs $(C, F)$ of a Kuhn cell $C$ and a door $F$ of $C$. By @lem:nfix-doors, part 1, a fully labeled cell gives one pair and every other cell gives $0$ or $2$. So $P$ has the parity of the number of fully labeled cells.

Count the same pairs by doors. By @lem:nfix-kuhn-cells, part 2, each door lies in one or two Kuhn cells. A door in two cells gives two pairs. By @lem:nfix-doors, part 2, the doors in one cell are exactly the fully labeled cells of the face $v_n = 0$ of dimension $n - 1$, for a Sperner labeling of that grid. By the induction hypothesis there is an odd number of them. So $P$ is odd, and so is the number of fully labeled cells.
:::

The proof also says where the fully labeled cells are. Join two cells when they share a door, and join a cell to the outside when it has a door on the face $v_n = 0$. Every cell has at most two doors, so the cells with doors form paths and cycles. A path ends at a fully labeled cell or at the outside. @fig:nfix-sperner-doors shows such a path for a labeling of $V_6$ with $n = 2$. @sec:nfix-complexity turns this walk into an algorithm.

::: figure fig:nfix-sperner-doors {fig=c21-nfix-sperner-doors width=0.7}
A Sperner labeling of $V_6$ for $n = 2$, with the labels $0$, $1$ and $2$ at the points. The doors are the sides with the labels $0$ and $1$, drawn thick. The bottom side $v_2 = 0$ has three doors. The fully labeled cells are shaded. The walk in accent starts at a door on the bottom side, goes from cell to cell through doors, and stops at a fully labeled cell. The other paths join a door on the bottom side to a fully labeled cell, or join two fully labeled cells.
:::

::: check chk:nfix-sperner
1. For $n = 1$, the grid $V_k$ is a path from $(k, 0)$ to $(0, k)$. What are its Kuhn cells and its doors?
2. A Kuhn cell for $n = 2$ has the labels $0$, $0$ and $1$. How many doors does it have?
:::
