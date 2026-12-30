---
title: Totally dual integral systems
---

Return to the triangle $x_1 + x_2 \le 1$, $x_1 - x_2 \le 1$, $-x_1 \le 0$. Its corners are integer points. Maximize $x_1$: the value is 1, at $(1, 0)$. Now prove this value with the dual. We need $y \ge 0$ with
$$ y_1 + y_2 - y_3 = 1, \qquad y_1 - y_2 = 0, \qquad y_1 + y_2 = 1 . $$
The only solution is $y = (1/2, 1/2, 0)$. So the primal program has an integer solution, and the dual has none. Add the superfluous row $x_1 \le 1$. The triangle stays the same, and now there is an integer dual solution: take the new row once.

## The definition

::: definition def:pldy-tdi (Totally dual integral)
Let $A$ and $b$ be rational. The system $Ax \le b$ is **totally dual integral** if for each integer row $c$ for which $\max \{cx : Ax \le b\}$ is finite, the dual program
$$ \min \{yb : y \ge 0, \ yA = c\} $$
has an integer optimal solution $y$.
:::

::: lean def:pldy-tdi
:::

We write TDI for totally dual integral. A system without a solution is TDI, since no maximum is finite. Other rows are read as in Section 2.3: an equation is two rows with $\le$, and $x_j \ge 0$ is the row $-x_j \le 0$. For an integer matrix we can leave out the multipliers $v_j$ of the rows $-x_j \le 0$. They are $v = yA - c$, so they are integers if the other multipliers are.

::: theorem thm:pldy-tdi (A totally dual integral system gives an integral polyhedron) {lean="none: not in Mathlib"}
Let $A$ be a rational matrix and $b$ an *integer* column. If the system $Ax \le b$ is totally dual integral, then the polyhedron $P = \{x : Ax \le b\}$ is integral.
:::

::: proof
Let $c$ be an integer row for which the maximum of $cx$ over $P$ is finite. By duality the maximum is equal to $\min \{yb : y \ge 0, yA = c\}$. By assumption there is an integer optimal solution $y$. So the maximum is $yb$, a sum of products of integers. Now @thm:pldy-edmonds-giles says that $P$ is integral.
:::

The right side must be integer. The system with the one row $x_1 \le 1/2$ in $\mathbb{R}^1$ is TDI: the maximum of $cx_1$ is finite only for $c \ge 0$, and $y = c$ is the dual solution. Its polyhedron is not integral.

The theorem gives more than integer corners. Let $A$, $b$ and $c$ be integer, let $Ax \le b$ be TDI, and let the maximum be finite. Then
$$ \max \{cx : Ax \le b, \ x \in \mathbb{Z}^n\} = \min \{yb : y \ge 0, \ yA = c, \ y \in \mathbb{Z}^m\} . $$ {#eq:pldy-integer-min-max}
Both sides are now problems about integer vectors. *A combinatorial min-max theorem is often the statement that a system is TDI.* One such pair is the largest flow and the smallest cut. Another one is the largest matching and the smallest vertex cover in a bipartite graph.

## A property of the system

The triangle shows that TDI is not a property of the polyhedron. The next statement tells what decides it: the rows that are tight at a minimal face. As in C4, $\operatorname{cone}$ of some vectors is the set of their sums with nonnegative multipliers.

::: proposition prop:pldy-tdi-cones (Test with the cones at the minimal faces) {lean="none: not in Mathlib"}
Let $A$ and $b$ be rational. For a minimal face $F$ of $P = \{x : Ax \le b\}$, let $I(F)$ be the set of the rows that are tight at each point of $F$. The system $Ax \le b$ is totally dual integral if and only if for each minimal face $F$, each integer vector in $\operatorname{cone} \{a_i : i \in I(F)\}$ is a sum of rows $a_i$ with $i \in I(F)$ and nonnegative *integer* multipliers.
:::

::: proof
Let the system be TDI, let $F$ be a minimal face and $c$ an integer vector in the cone. So $c = \sum_{i \in I(F)} y_i a_i$ with real $y_i \ge 0$. For $x \in P$ we have $cx \le \sum y_i b_i$, with equality on $F$. So each point of $F$ is optimal. Let $y'$ be an integer optimal dual solution. By @prop:pldy-slackness, $y'_i = 0$ for each row that is not tight at some point of $F$. So $c = \sum_{i \in I(F)} y'_i a_i$.

Conversely, let the condition hold, and let $c$ be an integer row with a finite maximum. By @cor:pldy-optimal-face each point of some minimal face $F$ is optimal. Let $y$ be an optimal dual solution. By slackness $y_i = 0$ for $i \notin I(F)$, so $c$ is in the cone of $F$. By the condition $c = \sum_{i \in I(F)} y'_i a_i$ with integers $y'_i \ge 0$. This $y'$, with 0 for the other rows, is feasible for the dual. It satisfies slackness with each point of $F$, so it is optimal.
:::

::: example ex:pldy-cone-systems (One cone, two systems)
The system $x_1 \le 0$, $x_1 + 2x_2 \le 0$ has the rows $(1, 0)$ and $(1, 2)$. Both are tight at the only corner $(0, 0)$. The cone of the rows is $\{(p, q) : 0 \le q \le 2p\}$. The integer vector $(1, 1)$ is in this cone, and
$$ (1, 1) = \tfrac{1}{2} (1, 0) + \tfrac{1}{2} (1, 2) $$
is the only way to write it. So the system is not TDI. In general $(p, q) = (p - q/2)(1, 0) + (q/2)(1, 2)$, and the multipliers are integers exactly when $q$ is even. Among the 169 integer vectors of the cone with $p \le 12$, there are 78 with an odd $q$.

Add the row $x_1 + x_2 \le 0$. It is half the sum of the other two, so the polyhedron stays the same. Now each integer vector $(p, q)$ of the cone is a sum with integer multipliers. If $q$ is even, use the formula above. If $q$ is odd, then $1 \le q \le 2p - 1$, and $(p, q) - (1, 1)$ has the even second coordinate $q - 1 \ge 0$ with $q - 1 \le 2(p - 1)$. So it is in the cone, and the first case applies. The new system is TDI.
:::

@fig:pldy-tdi shows the cone for both systems.

::: figure fig:pldy-tdi {fig=c7-pldy-tdi width=0.95}
The cone of the rows $(1, 0)$ and $(1, 2)$ with its integer vectors. Left: the filled dots are the sums of the two rows with nonnegative integer multipliers. The hollow squares, with an odd second coordinate, are not. Right: with the third row $(1, 1)$, the dashed arrow, all integer vectors are sums.
:::

In the triangle at the start of the section the rows $(1, 1)$ and $(1, -1)$ at the corner $(1, 0)$ have the same defect, with $(1, 0)$ in the middle between them. The new row $x_1 \le 1$ repairs it. At the two other corners the rows form a matrix with the determinant $\pm 1$, so all multipliers are integers there. Hence the triangle with four rows is TDI.

Such a repair is always possible: each rational polyhedron has a TDI system with an integer matrix (@exr:pldy-tdi-system). For a nonempty polyhedron, the system of that exercise has an integer right side exactly when the polyhedron is integral. A TDI system can need superfluous rows, so it can be much longer than the list of the facets.

## A family that is totally dual integral

How do we prove that a whole family of systems is TDI? We must find an integer solution of the dual for each integer $c$. Here is a case in which we can write it down.

::: example ex:pldy-nested (Nested sets)
Let $S_1 \subset S_2 \subset \dots \subset S_k = E$ be sets, and let $0 \le b_1 \le \dots \le b_k$ be rational numbers. Take the system $x \ge 0$, $x(S_i) \le b_i$ for $i = 1, \dots, k$. For example, $x_e$ is the production in the period $e$, and at most $b_i$ units can be made in the first $i$ periods.

The dual is to minimize $\sum_i y_i b_i$ with $y \ge 0$, so that for each $e$ the sum of the $y_i$ with $e \in S_i$ is at least $c_e$. Let $e$ be in $S_j$ and not in $S_{j-1}$, where $S_0 = \emptyset$. Then $e$ is in $S_j, \dots, S_k$. So put $z_j = y_j + \dots + y_k$ and $z_{k+1} = 0$, $b_0 = 0$. The dual says that $z_1 \ge z_2 \ge \dots \ge z_k \ge 0$ and $z_j \ge c_e$ for $e \in S_j \setminus S_{j-1}$, and its objective function is
$$ \sum_{i=1}^{k} (z_i - z_{i+1})\, b_i = \sum_{i=1}^{k} z_i\, (b_i - b_{i-1}) . $$
All factors $b_i - b_{i-1}$ are at least 0. So the smallest possible $z$ is optimal: $z_j$ is the maximum of 0 and all $c_e$ with $e \notin S_{j-1}$. If $c$ is integer, then $z$ is integer, and so are the $y_i = z_i - z_{i+1}$. The system is TDI. If the $b_i$ are integers, then the polyhedron is integral by @thm:pldy-tdi.
:::

Chapter 8 treats a much larger family of sets, and an exchange argument there leads back to nested sets.

::: check chk:pldy-tdi
1. Is the system $2x_1 \le 2$ in $\mathbb{R}^1$ TDI? And the system $x_1 \le 1$?
2. In @ex:pldy-nested let $E = \{1, 2, 3\}$, $S_i = \{1, \dots, i\}$, $b = (2, 3, 7)$ and $c = (5, 1, 4)$. Find $z$, $y$ and the optimal value, and an optimal $x$.
3. A system is TDI. Is it still TDI after we multiply each row by 2? After we add one more valid inequality with an integer row?
:::
