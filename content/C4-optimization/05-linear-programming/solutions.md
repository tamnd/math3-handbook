---
title: Solutions
---

## Check yourself

::: answer chk:lpsx-programs
Maximizing $x_1 - x_2$ is minimizing $-x_1 + x_2$. Write $x_1 = u - v$ with $u, v \ge 0$, add a slack $s_1$ to the first constraint and a surplus $s_2$ to the second. With the variables $(u, v, x_2, s_1, s_2)$,
$$ A = \begin{pmatrix} 1 & -1 & 1 & 1 & 0 \\ 1 & -1 & -1 & 0 & -1 \end{pmatrix} , \qquad b = \begin{pmatrix} 2 \\ -1 \end{pmatrix} , \qquad c = (-1, 1, 1, 0, 0) . $$
The second row may be multiplied by $-1$ to make $b \ge 0$, as phase one needs. The optimum is $x = (2, 0)$, with the value $2$.
:::

::: answer chk:lpsx-geometry
With $x_1 = s_3 = 0$, the third equation gives $3x_2 = 6$, so $x_2 = 2$. Then $s_1 = 2 - 4 = -2$ and $s_2 = 2 - 3 = -1$. The basic solution is not feasible. It is the point $(0, 2)$, where the third line meets the axis $x_1 = 0$, and it misses the first demand by $2$ and the second by $1$.
:::

::: answer chk:lpsx-simplex
At $(6, 0)$ the basis is $x_1, s_1, s_2$, and only the third demand is tight. The multipliers solve $A_B^{\mathsf T} y = c_B = (3, 0, 0)$, so $y = (0, 0, 3)$. The reduced cost of $x_2$ is $5 - \langle (1, 1, 3), y \rangle = 5 - 9 = -4$, and that of $s_3$ is $0 - \langle -e_3, y \rangle = 3$. So $x_2$ is the only candidate, and it enters as before.
:::

::: answer chk:lpsx-degeneracy
The equations are $x + s_1 = 1$, $y + s_2 = 1$ and $x + y + s_3 = 2$. At $(1, 1)$ all three slacks are $0$, so a basis that names this corner contains $x$ and $y$ and one slack. The three bases $\{x, y, s_1\}$, $\{x, y, s_2\}$ and $\{x, y, s_3\}$ have the determinants $-1$, $-1$ and $1$, so all three are invertible. In each of them the basic slack is $0$, so each basic feasible solution is degenerate.
:::

::: answer chk:lpsx-start
The row of $a_2$ in the final tableau is $w^{\mathsf T}$ times the original rows, for the row $w^{\mathsf T}$ of $A_B^{-1}$. Its entries $0$ in the columns of $A$ say that $w^{\mathsf T} A = 0$, with $w \ne 0$. So the rows of $A$ are linearly dependent, and the row $i$ with $w_i \ne 0$ is a combination of the others. Since $P$ is not empty, the equation $i$ is redundant. The method deletes the row and the variable $a_2$, and goes on with $m - 1$ rows.
:::

::: answer chk:lpsx-duality
The point $x = (1, 2)$ gives the left sides $4$, $3$ and $7$, so it is feasible, and only the third constraint is slack. The point $y = (1, 1, 0)$ is $\ge 0$ and gives $A^{\mathsf T} y = (2 + 1, 1 + 1) = (3, 2) = c$, so it is feasible and both dual constraints are tight. Complementary slackness holds: $y_3 = 0$ on the slack constraint, and $x_1, x_2 > 0$ go with tight dual constraints. So both are optimal, with the value $7$. The basis $x_1, x_2, s_3$ is not degenerate, so @prop:lpsx-shadow-prices gives the cost $7 + 0.1 \cdot 1 = 7.1$ for the demand $3.1$. It is exact: the point $(0.9, 2.2)$ costs $7.1$.
:::

::: answer chk:lpsx-applications
The game has no saddle point in pure strategies: the row minima are $-1$ and $-1$, and the column maxima are $2$ and $1$. For $y = (y_1, y_2)$ the payments against the two columns are $2y_1 - y_2$ and $-y_1 + y_2$. They are equal for $y = (\frac25, \frac35)$, with the value $\frac15$. In the same way $Px$ has equal entries for $x = (\frac25, \frac35)$, with the value $\frac15$. Then $\min_j (P^{\mathsf T} y)_j = \frac15 = \max_i (Px)_i$, so both are optimal by @eq:lpsx-minimax, and the value is $\frac15$.
:::

::: answer chk:lpsx-link-c3
The eta matrix is the identity with the column $3$ replaced by $d$:
$$ E = \begin{pmatrix} 1 & 0 & 3 \\ 0 & 1 & 5 \\ 0 & 0 & 2 \end{pmatrix} . $$
The first two columns of $A_B E$ are those of $x_1$ and $s_1$. The third is $3(2, 1, 1) + 5(-1, 0, 0) + 2(0, -1, 0) = (1, 1, 3)$, the column of $x_2$.
:::

## Exercises

::: solution exr:lpsx-standard-form
Minimize $-2x_1 + x_2 - x_3$. Split the free variable as $x_2 = x_2^+ - x_2^-$, subtract a surplus $s_1$ in the first constraint and add a slack $s_2$ in the second. With the variables $(x_1, x_2^+, x_2^-, x_3, s_1, s_2)$,
$$ A = \begin{pmatrix} 1 & 1 & -1 & 0 & -1 & 0 \\ 1 & 0 & 0 & -1 & 0 & 1 \\ 0 & 1 & -1 & 1 & 0 & 0 \end{pmatrix} , \qquad b = \begin{pmatrix} 1 \\ 4 \\ 3 \end{pmatrix} , \qquad c = (-2, 1, -1, -1, 0, 0) . $$
Here $s_1$ is the surplus variable, $s_2$ is the slack variable, and $x_2^+, x_2^-$ are the split variables. The maximum of the original problem is minus the minimum of this one.
:::

::: solution exr:lpsx-basic-solutions
The six bases give these points $(x_1, x_2, s_1, s_2, s_3)$.

| basis | point | lines | missed demands |
| --- | --- | --- | --- |
| $x_1, x_2, s_2$ | $(\frac65, \frac85, 0, -\frac15, 0)$ | $s_1 = 0$, $s_3 = 0$ | second, by $\frac15$ |
| $x_1, s_1, s_3$ | $(3, 0, 2, 0, -3)$ | $x_2 = 0$, $s_2 = 0$ | third, by $3$ |
| $x_1, s_2, s_3$ | $(2, 0, 0, -1, -4)$ | $x_2 = 0$, $s_1 = 0$ | second and third |
| $x_2, s_1, s_2$ | $(0, 2, -2, -1, 0)$ | $x_1 = 0$, $s_3 = 0$ | first and second |
| $x_2, s_1, s_3$ | $(0, 3, -1, 0, 3)$ | $x_1 = 0$, $s_2 = 0$ | first, by $1$ |
| $s_1, s_2, s_3$ | $(0, 0, -4, -3, -6)$ | $x_1 = 0$, $x_2 = 0$ | all three |

The two nonbasic variables are $0$, so each point lies on two of the five lines. The five lines meet in $\binom52 = 10$ points, and the other four are the corners of the region.
:::

::: solution exr:lpsx-dual-max
As a minimization the problem is "minimize $-x_1 - x_2$ subject to $-x_1 - 2x_2 \ge -4$, $-3x_1 - x_2 \ge -6$, $x \ge 0$". The table gives "maximize $-4u_1 - 6u_2$ subject to $-u_1 - 3u_2 \le -1$, $-2u_1 - u_2 \le -1$, $u \ge 0$". In plain form the dual is
$$ \text{minimize } 4y_1 + 6y_2 \quad \text{subject to} \quad y_1 + 3y_2 \ge 1 , \quad 2y_1 + y_2 \ge 1 , \quad y \ge 0 . $$
The primal optimum is the corner where both constraints are tight, $x = (\frac85, \frac65)$, with the value $\frac{14}5$. Both $x_j > 0$, so both dual constraints are tight: $y_1 + 3y_2 = 1$ and $2y_1 + y_2 = 1$. This gives $y = (\frac25, \frac15) \ge 0$, with the value $\frac85 + \frac65 = \frac{14}5$.
:::

::: solution exr:lpsx-transport-small
Let $x_{11} = t$. The four equations give $x_{12} = 10 - t$, $x_{21} = 12 - t$ and $x_{22} = 3 + t$, and $x \ge 0$ means $0 \le t \le 10$. The cost is
$$ 2t + 4(10 - t) + 3(12 - t) + (3 + t) = 79 - 4t , $$
so the best plan is $t = 10$: $x_{11} = 10$, $x_{12} = 0$, $x_{21} = 2$, $x_{22} = 13$, with the cost $39$. Take $w = (0, -1)$ and $v = (2, 0)$. Then $v_1 - w_1 = 2 = c_{11}$, $v_1 - w_2 = 3 = c_{21}$ and $v_2 - w_2 = 1 = c_{22}$ on the three routes in use, and $v_2 - w_1 = 0 \le 4$. So the prices are feasible and satisfy the condition of @prop:lpsx-transport-dual, and the plan is optimal. The dual value is $12 \cdot 2 + 13 \cdot 0 - (10 \cdot 0 - 15) = 39$.
:::

::: solution exr:lpsx-phase-one-example
Phase one minimizes $a_1 + a_2 = 5 - 2x_1 - 3x_3$. The reduced costs are $-2$, $0$ and $-3$, so $x_3$ enters. The ratios are $4$ and $\frac12$, and $a_2$ leaves. Now $a_1 = \frac72 - \frac12 x_1 - \frac32 x_2 + \frac12 a_2$, and the sum is $\frac72$ at the point $(0, 0, \frac12)$. The reduced cost of $x_2$ is $-\frac32$, the most negative, so $x_2$ enters, and $a_1$ leaves at $x_2 = \frac73$. The point is $(0, \frac73, \frac53)$, and the sum is $0$.

In phase two the basis $x_2, x_3$ gives $x_2 = \frac73 - \frac13 x_1$ and $x_3 = \frac53 - \frac23 x_1$, and the cost is $\frac{19}3 - \frac13 x_1$. So $x_1$ enters. The ratios are $7$ and $\frac52$, and $x_3$ leaves. The point is $(\frac52, \frac32, 0)$, with the cost $\frac{11}2$. On the feasible set $x_3 = t$ gives the cost $\frac{11}2 + \frac12 t$, so this point is optimal. The multipliers are $y = (\frac32, -\frac12)$, and $\langle b, y \rangle = 6 - \frac12 = \frac{11}2$.
:::

::: solution exr:lpsx-rps
With the rows and columns in the order rock, paper, scissors,
$$ P = \begin{pmatrix} 0 & -1 & 2 \\ 1 & 0 & -1 \\ -2 & 1 & 0 \end{pmatrix} . $$
It is skew-symmetric, so the value is $0$, as for the usual game. The equations $P^{\mathsf T} y = 0$ say $y_2 = 2y_3$ and $y_1 = y_3$, so $y = (\frac14, \frac12, \frac14)$. Then $\min_j (P^{\mathsf T} y)_j = 0$, and $x = y$ gives $\max_i (Px)_i = 0$ since $Px = -P^{\mathsf T} y = 0$. By @eq:lpsx-minimax both strategies are optimal. The row player plays paper half of the time. The strategy is unique: if $y'$ is optimal, then $P^{\mathsf T} y' \ge 0$ and $\langle P^{\mathsf T} y', x \rangle = \langle y', Px \rangle = 0$ with $x > 0$, so $P^{\mathsf T} y' = 0$.
:::

::: solution exr:lpsx-complementary-check
The point is feasible: the left sides are $2 + 2 = 4$ and $4 + 1 = 5$, and the cost is $16$. Since $x_1, x_3 > 0$, an optimal $y$ must make the first and the third dual constraints tight: $y_1 + 2y_2 = 5$ and $2y_1 + y_2 = 6$. So $y = (\frac73, \frac43)$. It is $\ge 0$, and the second dual constraint reads $y_1 + y_2 = \frac{11}3 \le 4$. So $y$ is dual feasible. Both primal constraints are tight, so complementary slackness holds, and $x$ and $y$ are optimal. The check: $4 \cdot \frac73 + 5 \cdot \frac43 = \frac{48}3 = 16$.
:::

::: solution exr:lpsx-beale-pivots
The rows of reduced costs $(\bar c_1, \dots, \bar c_7)$ are these.

| basis | reduced costs |
| --- | --- |
| $x_1, x_2, x_3$ | $(0, 0, 0, -\frac34, 20, -\frac12, 6)$ |
| $x_4, x_2, x_3$ | $(3, 0, 0, 0, -4, -\frac72, 33)$ |
| $x_4, x_5, x_3$ | $(1, 1, 0, 0, 0, -2, 18)$ |
| $x_6, x_5, x_3$ | $(-2, 3, 0, \frac14, 0, 0, -3)$ |

In each ratio test the minimum is $0$, in a row with $x_{B(i)} = 0$, so each pivot is degenerate. The point stays at $(0, 0, 1, 0, 0, 0, 0)$, and the cost stays $0$. At the basis $x_6, x_5, x_3$ two reduced costs are negative. Dantzig's rule brings in $x_7$, with $-3$, and goes on to cycle. Bland's rule brings in $x_1$, with the smaller index, and $x_5$ leaves. From there Bland's rule reaches the optimal value $-\frac54$ after six pivots in all.
:::

::: solution exr:lpsx-unique-dual
Let $x$ be the basic feasible solution of $B$, with $x_{B(i)} > 0$ for all $i$, and let $y'$ be any optimal dual solution. By complementary slackness (@prop:lpsx-complementary-slackness), $x_j > 0$ forces $(c - A^{\mathsf T} y')_j = 0$. So $A_B^{\mathsf T} y' = c_B$, and $y' = A_B^{-\mathsf T} c_B = y$ since $A_B$ is invertible. For an example, minimize $x_1$ subject to $x_1 + x_2 = 0$, $x \ge 0$. The only feasible point is $0$, and the basis $x_2$ is optimal and degenerate. The dual is "maximize $0 \cdot y$ subject to $y \le 1$, $y \le 0$", and every $y \le 0$ is optimal, for example $y = 0$ and $y = -1$.
:::

::: solution exr:lpsx-dominance
Let $v$ be the value of $P$ and $v'$ the value of $P$ without the column $k$. A strategy of the smaller game is a strategy of the larger one with $x_k = 0$, so $v \le v'$. Conversely, let $x$ be optimal for $P$. Move the weight $x_k$ to the column $j$: the new $x'$ has $(Px')_i = (Px)_i - x_k (P_{ik} - P_{ij}) \le (Px)_i$ for all $i$. So $\max_i (Px')_i \le v$, and $x'$ is a strategy of the smaller game, which gives $v' \le v$.

In the example the column $(3, 2)$ dominates the column $(1, 0)$, so the second column goes. The game $\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$ has the optimal strategies $y = (\frac23, \frac13)$ and $x = (\frac23, \frac13)$, with the value $\frac23$. For the full game $x = (\frac23, 0, \frac13)$ gives $Px = (\frac23, \frac23)$, and $P^{\mathsf T} y = (\frac23, \frac83, \frac23)$ has the minimum $\frac23$. So the value is $\frac23$.
:::

::: solution exr:lpsx-support
1. Let $S$ be the support of $x$. A linear dependence $\sum_{j \in S} z_j A_j = 0$ with some $z_j \ne 0$ gives $Az = 0$ when $z_j = 0$ for $j \notin S$.
2. Replace $z$ by $-z$ if needed, so that $\langle c, z \rangle < 0$. For $t \ge 0$ the point $x + tz$ satisfies the equations, and it stays $\ge 0$ for small $t$, since $x_j > 0$ wherever $z_j \ne 0$. Its cost $\langle c, x \rangle + t \langle c, z \rangle$ decreases. If $z \ge 0$, then $x + tz \in P$ for all $t \ge 0$, and $p^* = -\infty$. Otherwise let $t^* = \min \{ x_j / (-z_j) : z_j < 0 \}$. The point $x + t^* z$ lies in $P$, has a lower cost, and has a new entry $0$ in the place that attains the minimum.
3. Now replace $z$ by $-z$ if needed, so that $z$ has a negative entry. The same $t^*$ gives a point of $P$ with the same cost and a smaller support.
4. If $p^*$ is finite, the case $z \ge 0$ of part 2 does not occur. Repeat parts 2 and 3 as long as the columns of the support are dependent. The support shrinks at each step, so the process stops at a point $x'$ whose support columns are independent, with $\langle c, x' \rangle \le \langle c, x \rangle$. By @prop:lpsx-bfs-extreme, $x'$ is a basic feasible solution. There are finitely many basic feasible solutions. Let $v$ be one with the least cost. Then $\langle c, v \rangle \le \langle c, x \rangle$ for every $x \in P$, so $p^*$ is attained at $v$.
:::

::: solution exr:lpsx-farkas-from-duality
The problem "minimize $\langle 0, x \rangle$ subject to $Ax = b$, $x \ge 0$" has the dual "maximize $\langle b, y \rangle$ subject to $A^{\mathsf T} y \le 0$". The dual is feasible, with $y = 0$, so the cases 2 and 4 of @prop:lpsx-four-cases do not occur. In case 1 the primal is feasible, so $Ax = b$, $x \ge 0$ has a solution. Also $d^* = 0$, so no $y$ has $A^{\mathsf T} y \le 0$ and $\langle b, y \rangle > 0$. In case 3 the primal is infeasible, and the dual is unbounded, so some $y$ has $A^{\mathsf T} y \le 0$ and $\langle b, y \rangle > 0$. Then $-y$ satisfies $A^{\mathsf T}(-y) \ge 0$ and $\langle b, -y \rangle < 0$. Exactly one case holds, and this is @thm:cvxs-farkas.

The proof of @prop:lpsx-four-cases uses @thm:lpsx-duality and weak duality. The second proof of @thm:lpsx-duality uses the two-phase method with Bland's rule, which is a finite sequence of pivots, each one a finite computation with rational operations. So no separating hyperplane, no closed set and no limit enters the proof.
:::

::: solution exr:lpsx-bland-reverse
Number the variables in the reverse order: $x_j$ gets the new index $n + 1 - j$. The problem and the sequence of tableaux of the simplex method do not depend on the names of the variables. The largest index in the old order is the smallest index in the new order, in both places. So the rule of the exercise is Bland's rule for the problem with the columns in the reverse order, and it never cycles by @thm:lpsx-bland. The same argument works for any fixed order of the variables, if both choices use that order.
:::

::: solution exr:lpsx-kantorovich
1. The problem is
$$ \text{maximize } z \quad \text{subject to} \quad z - \sum_i a_i t_i \le 0 , \quad z + \sum_i b_i t_i \le \sum_i b_i , \quad t_i \le 1 , \quad t \ge 0 , $$
with $z$ free. Give the multipliers $\lambda$, $\mu$ and $\nu_i$, all $\ge 0$, to the three kinds of constraints. The dual minimizes $\mu \sum_i b_i + \sum_i \nu_i$ subject to $\lambda + \mu = 1$, from the free variable $z$, and $-a_i \lambda + b_i \mu + \nu_i \ge 0$, from $t_i \ge 0$. For fixed $\lambda, \mu$ the best $\nu_i$ is $\max(0, a_i \lambda - b_i \mu)$, and the objective becomes $\sum_i \max(a_i \lambda, b_i \mu)$.
2. By complementary slackness, $t_i > 0$ forces $a_i \lambda - b_i \mu = \nu_i \ge 0$, and $t_i < 1$ forces $\nu_i = 0$, so $a_i \lambda \le b_i \mu$. Hence $a_i \lambda > b_i \mu$ gives $t_i = 1$, and $a_i \lambda < b_i \mu$ gives $t_i = 0$. A machine with $0 < t_i < 1$ has $a_i \lambda = b_i \mu$, so its ratio $a_i / b_i$ equals $\mu / \lambda$. When the ratios are distinct, at most one machine shares its day. In the example the ratios are $2$, $1$ and $\frac12$. Machine $1$ makes the first part and machine $3$ the second, and $t = (1, s, 0)$ gives $4 + 3s$ units of the first part and $5 - 3s$ of the second. They are equal for $s = \frac16$, and $z = \frac92$.
3. Machine $2$ shares its day, so $3\lambda = 3\mu$, and $\lambda = \mu = \frac12$. The dual value is $\max(2, 1) + \max(\frac32, \frac32) + \max(\frac12, 1) = \frac92 = z$. In the reading of prices, a unit of each part is worth $\frac12$ of a complete product. Each machine is worth the most value it can make in a day, and the plan makes a machine work only on the part where its value is largest.
:::

::: solution exr:lpsx-hitchcock
1. The column of $x_{ij}$ has the entry $1$ in the supply row $i$ and in the demand row $j$. So the sum of the supply rows equals the sum of the demand rows, and the rank is at most $p + q - 1$. Delete the demand row $q$. The columns of $x_{1j}$ for $j < q$ and of $x_{iq}$ for all $i$ are $p + q - 1$ columns. On the demand rows $1, \dots, q - 1$ the first group is the identity and the second group is $0$. On the supply rows the second group is the identity. So these columns form a block triangular matrix with identity blocks, and the rank is $p + q - 1$.
2. Suppose that the routes $T$ contain a cycle $i_1 j_1 i_2 j_2 \dots i_k j_k i_1$. Give the signs $+1$ and $-1$ alternately to its edges. Each node of the cycle meets two of its edges with opposite signs, so the signed sum of the columns is $0$, and $T$ is not a basis. Suppose now that $T$ is a spanning tree, and that $\sum_{e \in T} \alpha_e A_e = 0$. A tree with at least one edge has two leaves, so it has a leaf other than the demand node $q$. The row of that leaf meets only its own edge in $T$, so $\alpha_e = 0$ for that edge. Remove the edge and repeat. So all $\alpha_e = 0$, and $T$ is a basis. A set of $p + q - 1$ edges on $p + q$ nodes with no cycle is a spanning tree, so the bases are exactly the spanning trees.
3. Solve for the basic variables by the same peeling. At a leaf other than $q$, its edge is the only basic variable in its row, so the value is the supply or the demand of the leaf, an integer. Subtract it from the equation at the other end of the edge, and remove the leaf. Each step subtracts integers, so every basic variable is an integer.
:::

::: solution exr:lpsx-random-pivots
The program of @fig:lpsx-pivots does this computation with ten problems for each $m$, and the Go test `TestRandomPivots` runs $20$ problems with $m = 20$ and Bland's rule. With $20$ problems for $m = 20$, from another seed, Dantzig's rule took from $2$ to $9$ pivots, with the mean $4.75$, and Bland's rule from $4$ to $22$, with the mean $10.85$. At $m = 40$ the means were $8.2$ and $25.4$. The number of bases is $\binom{40}{20} \approx 1.4 \cdot 10^{11}$ at $m = 20$ and $\binom{80}{40} \approx 1.1 \cdot 10^{23}$ at $m = 40$. The counts grow slowly with $m$, and Dantzig's rule takes fewer pivots than Bland's rule.
:::

::: solution exr:lpsx-klee-minty-compute
The function `KleeMinty` of the Go package builds the problem, and `TestKleeMinty` checks the counts. Dantzig's rule takes $7, 15, 31, \dots, 1023$ pivots for $n = 3, \dots, 10$, which is $2^n - 1$. For $n = 3$ the values along the path are $0$, $100$, $900$, $1000$, $9000$, $9100$, $9900$ and $10000$: the path visits all $8$ vertices of the cube. Bland's rule takes $5, 9, 15, 25, 41, 67, 109$ and $177$ pivots, as @fig:lpsx-klee-minty shows.
:::

::: solution exr:lpsx-lean-weak
The proof follows @eq:lpsx-gap: move $A$ to the other side of the inner product, then compare the sums term by term.

```lean
import Mathlib

theorem lp_weak_duality {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (b : Fin m → ℝ)
    (c x : Fin n → ℝ) (y : Fin m → ℝ) (hx : 0 ≤ x) (hAx : A.mulVec x = b)
    (hy : ∀ j, (A.transpose.mulVec y) j ≤ c j) :
    b ⬝ᵥ y ≤ c ⬝ᵥ x := by
  calc b ⬝ᵥ y = y ⬝ᵥ A.mulVec x := by rw [hAx, dotProduct_comm]
    _ = A.transpose.mulVec y ⬝ᵥ x := by rw [Matrix.dotProduct_mulVec, Matrix.mulVec_transpose]
    _ ≤ c ⬝ᵥ x := Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_right (hy j) (hx j)
```
:::
