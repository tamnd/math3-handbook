---
title: Solutions
---

## Check yourself

::: answer chk:lgv-weighted-paths
1. There is one path from $a_2$ to $b_1$, the path $a_2 \to v_1 \to b_1$. Its weight is $2 \cdot 1 = 2$, so $m(a_2, b_1) = 2$.
2. By @eq:lgv-lattice-count, $m\bigl((0, 0), (2, 2)\bigr) = \binom{4}{2} = 6$, $m\bigl((0, 0), (3, 2)\bigr) = \binom{5}{3} = 10$, $m\bigl((1, 0), (2, 2)\bigr) = \binom{3}{1} = 3$ and $m\bigl((1, 0), (3, 2)\bigr) = \binom{4}{2} = 6$. So $M = \begin{pmatrix} 6 & 10 \\ 3 & 6 \end{pmatrix}$ and $\det M = 36 - 30 = 6$.
:::

::: answer chk:lgv-lemma
1. Of the six permutations, only the identity, the transposition $(1\;2)$ and the transposition $(2\;3)$ give nonzero terms, since $m(a_1, b_3) = m(a_3, b_1) = 0$. The terms are $2 \cdot 3 \cdot 2 = 12$, $-1 \cdot 2 \cdot 2 = -4$ and $-2 \cdot 1 \cdot 1 = -2$, with the sum 6.
2. The swap at $(3, 3)$ gives the path $NEENEE$ from $A_1$ to $B_2$ and the path $ENNENN$ from $A_2$ to $B_1$. These still meet first at $(2, 2)$, so the swap of the proof works at $(2, 2)$. It gives $NEEENN$ from $A_1$ to $B_1$ and $ENNNEE$ from $A_2$ to $B_2$. This is not the old pair, so the swap at a later meeting point is not undone by the swap of the proof.
:::

::: answer chk:lgv-noncrossing
1. The sources are $(0, 1)$ and $(1, 0)$ and the sinks $(1, 2)$ and $(2, 1)$. From $(0, 1)$ the paths $NE$ and $EN$ go to $(1, 2)$, and from $(1, 0)$ the paths $NE$ and $EN$ go to $(2, 1)$. Of the four pairs, only $EN$ from $(0, 1)$ with $NE$ from $(1, 0)$ meets, at $(1, 1)$. So 3 pairs do not meet, and $\binom{2}{1}^2 - \binom{2}{0}\binom{2}{2} = 4 - 1 = 3$.
2. Yes: the sources have $x = 0 \le 2$ and equal $y$, and the sinks have $1 \le 3$ and $2 \ge 1$. The path matrix is $\begin{pmatrix} 3 & 4 \\ 0 & 2 \end{pmatrix}$, since there is no path from $(2, 0)$ to $(1, 2)$. So there are $3 \cdot 2 - 4 \cdot 0 = 6$ pairs, and indeed no two such paths can meet.
:::

::: answer chk:lgv-plane-partitions
1. The rows are 0-1 sequences $00$, $10$ or $11$, and the upper row must be at least the lower row in each column. The pairs (upper, lower) are $(00, 00)$, $(10, 00)$, $(10, 10)$, $(11, 00)$, $(11, 10)$ and $(11, 11)$, six in all. The determinant is $9 - 3 = 6$.
2. Row $(2, 2, 1)$ gives the heights $0, 1, 1$, and $L_1 = NENEE$ from $(1, -1)$ to $(4, 1)$. Row $(2, 1, 0)$ gives the heights $-2, -1, 0$, and $L_2 = ENENE$ from $(2, -2)$ to $(5, 0)$. They share no point.
:::

::: answer chk:lgv-hankel
1. $\det \begin{pmatrix} 1 & 2 \\ 2 & 5 \end{pmatrix} = 1$ and $\det \begin{pmatrix} 2 & 5 \\ 5 & 14 \end{pmatrix} = 3$, which is $n + 1$ for $n = 2$.
2. $\det \begin{pmatrix} 1 & 1 & 2 \\ 1 & 2 & 4 \\ 2 & 4 & 9 \end{pmatrix} = 1 \cdot 2 - 1 \cdot 1 + 2 \cdot 0 = 1$.
:::

::: answer chk:lgv-tableaux
1. A tableau has the first row $a \le b$ and the entry $c > a$ below $a$. For $a = 1$ there are 3 choices of $b$ and 2 of $c$, and for $a = 2$ there are 2 choices of $b$ and 1 of $c$. So there are 8 tableaux, and $3 \cdot 8 / 3 = 8$.
2. The paths are $L_1 = ENEENN$ from $(0, 1)$ to $(3, 4)$, $L_2 = NNEEN$ from $(-1, 1)$ to $(1, 4)$ and $L_3 = NNNE$ from $(-2, 1)$ to $(-1, 4)$. At each height the points of $L_3$ lie to the left of those of $L_2$, and those of $L_2$ to the left of those of $L_1$.
:::

## Exercises

::: solution exr:lgv-small-matrices
1. $m(A_1, B_1) = \binom{4}{2} = 6$, $m(A_1, B_2) = \binom{4}{3} = 4$, $m(A_2, B_1) = \binom{4}{1} = 4$ and $m(A_2, B_2) = \binom{4}{2} = 6$. The determinant is $36 - 16 = 20$.
2. The paths $EENN$, $ENEN$, $ENNE$, $NEEN$, $NENE$ and $NNEE$ have the weights $1$, $q$, $q^2$, $q^2$, $q^3$ and $q^4$. So $m = 1 + q + 2q^2 + q^3 + q^4$. At $q = 1$ this is $\binom{4}{2} = 6$.
:::

::: solution exr:lgv-bareiss-run
Step $k = 1$ has the pivot 2 and $p = 1$. It gives $a_{22} = 3 \cdot 2 - 2 \cdot 1 = 4$, $a_{23} = 1 \cdot 2 - 2 \cdot 0 = 2$, $a_{32} = 1 \cdot 2 - 0 \cdot 1 = 2$ and $a_{33} = 2 \cdot 2 - 0 \cdot 0 = 4$, and then $p = 2$. Step $k = 2$ gives $a_{33} = (4 \cdot 4 - 2 \cdot 2) / 2 = 6$. No rows were exchanged, so the result is 6.
:::

::: solution exr:lgv-pascal-matrix
The matrix is $\begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & 6 \end{pmatrix}$, with the determinant $1 \cdot 3 - 1 \cdot 3 + 1 \cdot 1 = 1$. A path from $(-i, 0)$ to $(0, j)$ has $i$ steps E and $j$ steps N, so there are $\binom{i+j}{i}$ of them. A nonintersecting family is the family of hooks $N^i E^i$ from $(-i, 0)$ to $(0, i)$. In reversed order both lists are in southeast order, so by @thm:lgv-noncrossing-count the determinant counts the families, and the hooks are the only one.
:::

::: solution exr:lgv-hexagon-count
1. One tiling shows a single cube, with three lozenges as its top and its two front faces. The other shows the empty box: the floor and the two back walls. The plane partitions are $(1)$ and $(0)$.
2. By the sums $0, 1, \dots, 8$ the numbers are $1, 1, 3, 3, 4, 3, 3, 1, 1$, with the total 20.
:::

::: solution exr:lgv-tableau-small
A tableau has the rows $a\,b$ and $c\,d$ with $a < c$ and $b < d$, so $c, d \ge 2$. The six tableaux are $11/22$, $11/23$, $11/33$, $12/23$, $12/33$ and $22/33$. The determinant is $\det \begin{pmatrix} \binom{4}{2} & \binom{3}{2} \\ \binom{5}{2} & \binom{4}{2} \end{pmatrix} = 36 - 30 = 6$.
:::

::: solution exr:lgv-one-row
A plane partition in a $1 \times b \times c$ box is a weakly decreasing sequence of $b$ numbers in $\{0, \dots, c\}$. Its path goes from $(1, -1)$ to $(1 + b, c - 1)$ with $b$ steps E and $c$ steps N, and each such path comes from one sequence. So there are $\binom{b + c}{b}$ of them. In a tiling of $H(1, b, c)$ there is one chain of lozenges. It is a path with $b$ steps of one kind and $c$ of the other, and the rest of the tiling is forced. This gives the same number.
:::

::: solution exr:lgv-swap-involution
1. The swap uses the same edges and vertices, only grouped into other paths. So each vertex lies on as many paths before the swap as after it.
2. Take $P_1$ from $(0, 1)$ through $(1, 1)$ to $(1, 3)$, $P_3$ from $(1, 0)$ through $(1, 1)$ and $(2, 1)$ to $(3, 1)$, and $P_2$ from $(3, 0)$ to $(3, 2)$. Here $P_1$ meets only $P_3$, at $(1, 1)$, so $i = 1$, $j = 3$ and the swap is at $(1, 1)$. After it, $P'_1$ ends at $(3, 1)$ and meets $P_2$. So the next swap uses $j = 2$, at $(3, 1)$, and does not give the old family back.
:::

::: solution exr:lgv-log-concave
1. A path from $(0, y)$ to $(k, y')$ has $k$ steps E and $y' - y$ steps N. So the path matrix is $\begin{pmatrix} \binom{m}{k} & \binom{m-1}{k} \\ \binom{m+1}{k} & \binom{m}{k} \end{pmatrix}$. Both lists are in southeast order, so by @prop:lgv-two-paths its determinant counts pairs and is at least 0.
2. Take $A_1 = (0, 1)$, $A_2 = (1, 0)$, $B_1 = (k, n - k + 1)$ and $B_2 = (l + 1, n - l)$. The sinks are in southeast order because $k \le l + 1$ and $n - k + 1 \ge n - l$. The path matrix has the rows $\binom{n}{k}, \binom{n}{l+1}$ and $\binom{n}{k-1}, \binom{n}{l}$, and its determinant counts pairs.
:::

::: solution exr:lgv-hankel-shifted
A path from $A_i$ to $B_j$ is a Dyck path of semilength $i + j + 1$, so the path matrix is $(C_{i+j+1})$. Each path $P_i$ has one point on the line $x = 1$, at an odd height $y_i \le \min(2i + 1, 2\sigma(i) + 1)$. The $n$ heights are distinct odd numbers in $\{1, 3, \dots, 2n - 1\}$, so each occurs once. As in the proof of @thm:lgv-catalan-hankel, going down from $2n - 1$ gives $\sigma = \mathrm{id}$ and $y_i = 2i + 1$. Then $P_i$ is the tent $U^{2i+1} D^{2i+1}$, the only nonintersecting family, and the determinant is 1. The computer gives $2, 3, 4, 5$ for the shift 2 and $n = 1, \dots, 4$.
:::

::: hint exr:lgv-other-involution
The swap keeps the multiset of vertices, by part 1 of @exr:lgv-swap-involution. So the set of vertices on two or more paths stays the same, and $v$ stays. The paths through $v$ keep their indices, so $i$ and $j$ stay. The sign changes by @lem:sign-exchange.
:::

::: hint exr:lgv-macmahon-two
For the product, the factors with $i = 1$ give $\binom{b + c}{b}$ as in the proof for $a = 1$, and those with $i = 2$ telescope over $k$ to $\prod_{j=1}^{b} \frac{j + c + 1}{j + 1}$. For the determinant, use $\binom{N}{b+1} = \binom{N}{b} \frac{c}{b+1}$ and $\binom{N}{b-1} = \binom{N}{b} \frac{b}{c+1}$ with $N = b + c$.
:::

::: hint exr:lgv-motzkin-hankel
Use `Hankel(Motzkin(30), n, 1)` and `Det` from `examples/D2/lgv`. The values repeat with the period 6: $1, 0, -1, -1, 0, 1$. For $n = 2$ there are two families: $H$ from $(0, 0)$ with $UHD$ from $(-1, 0)$, of sign $+1$, and $UD$ from $(0, 0)$ to $(2, 0)$ with $UD$ from $(-1, 0)$ to $(1, 0)$, of sign $-1$.
:::

::: hint exr:lgv-shape-two-one
The matrix is $\begin{pmatrix} \binom{n+1}{2} & 1 \\ \binom{n+2}{3} & n \end{pmatrix}$. For the direct count, the column $a < c$ and the entry $b \ge a$ give $\sum_{a=1}^{n} (n - a)(n - a + 1)$.
:::

::: hint exr:lgv-binomial-determinants
Take the sources $(0, -a_i)$ and the sinks $(b_j, -b_j)$. A path between them has $b_j$ steps E and $a_i - b_j$ steps N. Both lists are in southeast order. If $b_i \le a_i$ for all $i$, the family of paths that first go east and then north does not meet.
:::

::: hint exr:lgv-calissons
Each chain of @prop:lgv-plane-partition-tiling crosses $b$ lozenges of the first kind and $c$ of the second, and there are $a$ chains. The area of $H(a, b, c)$ is $ab + bc + ca$ lozenges. For the moves, add or remove one cube of the stack.
:::

::: hint exr:lgv-karlin-mcgregor
Use the graph on the points $(t, x)$ with the edges $(t, x) \to (t + 1, x \pm 1)$ of weight $\frac{1}{2}$. Two walkers that change order must be at the same place at the same time, since they have the same parity.
:::
