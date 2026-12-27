---
title: Duality in the form that we use
---

C4 states the duality theorem for a program in standard form, with equations and nonnegative unknowns. Our programs have inequalities, equations and free unknowns in one system. This section writes the dual for all of them.

## The main form

Here is a program with two unknowns and three constraints: maximize $x_1 + 2x_2$ subject to $x_1 \le 3$, $x_2 \le 2$ and $x_1 + x_2 \le 4$. The unknowns can have any sign. We want an upper bound. Multiply the constraints by numbers $y_1, y_2, y_3 \ge 0$ and add:
$$ (y_1 + y_3)\, x_1 + (y_2 + y_3)\, x_2 \le 3y_1 + 2y_2 + 4y_3 . $$
The left side is our function if $y_1 + y_3 = 1$ and $y_2 + y_3 = 2$. It must be *equal* to our function, since $x_1$ and $x_2$ can be negative. The best choice is $y = (0, 1, 1)$, with the bound 6, and the point $(2, 2)$ has this value.

In general, let $A$ be a matrix with $m$ rows and $n$ columns. We write $a_i$ for row $i$ and $A_j$ for column $j$. The main form of duality is
$$ \max \{ cx : Ax \le b \} = \min \{ yb : y \ge 0, \ yA = c \} , $$ {#eq:pldy-main-form}
where $x$ is a column and $y$ is a row. It holds when one of the two sides is finite. This is the theorem of C4: the program on the right has the equations $A^{\mathsf{T}} y^{\mathsf{T}} = c^{\mathsf{T}}$ and nonnegative unknowns, so it is in standard form, and its dual (@def:lpsx-dual) is the program on the left. By @prop:lpsx-four-cases it does not matter which side is known to be finite.

## All forms

::: proposition prop:pldy-duality (Duality for all forms) {lean="none: C4 has the duality theorem for the standard form"}
Let the *primal* program be to maximize $cx$, where each row $i$ is one of $a_i x \le b_i$, $a_i x = b_i$, $a_i x \ge b_i$, and each unknown $x_j$ is nonnegative, free or nonpositive. Let the *dual* program be to minimize $yb$ with these rules:

1. the unknown $y_i$ is nonnegative if row $i$ has $\le$, free if it has $=$, and nonpositive if it has $\ge$;
2. the dual has the constraint $yA_j \ge c_j$ if $x_j \ge 0$, the constraint $yA_j = c_j$ if $x_j$ is free, and $yA_j \le c_j$ if $x_j \le 0$.

Then $cx \le yb$ for all feasible $x$ and $y$. If one of the two programs has a finite optimum, then so has the other one, both optima are attained, and they are equal. If one of them is unbounded, then the other one is infeasible.
:::

::: proof
Write all conditions of the primal as inequalities $A'x \le b'$ with the sign $\le$. A row $a_i x \le b_i$ stays. A row $a_i x \ge b_i$ becomes $-a_i x \le -b_i$, and an equation gives both rows. The condition $x_j \ge 0$ becomes $-x_j \le 0$, and $x_j \le 0$ stays as a row.

The main form gives the dual: minimize $y'b'$ subject to $y' \ge 0$ and $y'A' = c$. Let $y_i$ be the multiplier of row $i$ if the row has $\le$. Let $y_i$ be the negative of the multiplier if the row has $\ge$, and the difference of the two multipliers if it is an equation. This gives the signs of rule 1, and each $y_i$ with such a sign comes from multipliers $y' \ge 0$. The rows for the signs of $x$ have the right side 0. So $y'b' = yb$. Let $v_j \ge 0$ be the multiplier of the row for the sign of $x_j$. Column $j$ of $y'A' = c$ is
$$ yA_j - v_j = c_j \ \text{ if } x_j \ge 0, \qquad yA_j = c_j \ \text{ if } x_j \text{ is free}, \qquad yA_j + v_j = c_j \ \text{ if } x_j \le 0 . $$
A number $v_j \ge 0$ with this property exists exactly when rule 2 holds. So the two dual programs have the same feasible values. The claims now follow from @prop:lpsx-weak-duality, @thm:lpsx-duality and @prop:lpsx-four-cases for the main form. If one program is unbounded, a feasible point of the other one would give a bound.
:::

Both programs can be infeasible. For example, maximize $x$ subject to $0 \cdot x \le -1$. The dual constraint $0 \cdot y = 1$ is impossible too.

@fig:pldy-table has the rules side by side. For a program that minimizes, read the tables from right to left. To check a sign, remember what the multipliers are for: they must give a valid *upper* bound for a maximum. A row with $\ge$ must be turned around before it can help, so its multiplier is never positive.

::: figure fig:pldy-table {fig=c7-pldy-table width=0.95}
The rules for a primal program that maximizes. Read a row of the left table from left to right: a constraint of the primal decides the sign of a dual unknown. The right table does the same for the unknowns of the primal. The middle row of each table is the case "equation, free".
:::

::: example ex:pldy-mixed (One program with all kinds of rows)
Maximize $3x_1 + x_2 + x_3$ subject to
$$ x_1 + x_2 + x_3 \le 4, \qquad x_1 - x_3 = 1, \qquad x_2 \ge 1, \qquad x_1 \ge 0, \ x_2 \ge 0, \ x_3 \text{ free} . $$
The dual has $y_1 \ge 0$, $y_2$ free and $y_3 \le 0$. It is to minimize $4y_1 + y_2 + y_3$ subject to
$$ y_1 + y_2 \ge 3, \qquad y_1 + y_3 \ge 1, \qquad y_1 - y_2 = 1 . $$
The point $x = (2, 1, 1)$ is feasible with the value 8. The point $y = (2, 1, -1)$ is feasible for the dual with the value $8 + 1 - 1 = 8$. So both are optimal, and no more proof is needed.
:::

::: example ex:pldy-triangle-dual (The dual of the triangle)
The relaxation of Section 2.1 has rows with $\le$ and unknowns $x \ge 0$. So its dual has $y \ge 0$ and constraints with $\ge$, one for each vertex: the multipliers of the two edges at a vertex have at least the sum 1. The solution $(1/2, 1/2, 1/2)$ proves the bound $3/2$. After the repair there is a new row $x_1 + x_2 + x_3 \le 1$, and so the dual has a new unknown $z$, which is in all three constraints. Now $z = 1$ and $y = 0$ is feasible with the value 1. *A new constraint of the primal is a new unknown of the dual.* This is how an integer dual solution can appear.
:::

## The lemma of Farkas in three forms

When does a system have no solution? A sum of its rows can give a contradiction such as $0 \le -1$. The lemma of Farkas says that this is the only way to fail. Each form of a system has its own form of the lemma.

::: theorem thm:pldy-farkas (Lemma of Farkas, three forms) {lean="none: Mathlib has the version for cones, ProperCone.hyperplane_separation"}
Let $A$ be a real matrix and $b$ a real column.

1. $Ax = b$ has a solution $x \ge 0$ if and only if $yb \ge 0$ for each $y$ with $yA \ge 0$.
2. $Ax \le b$ has a solution $x$ if and only if $yb \ge 0$ for each $y \ge 0$ with $yA = 0$.
3. $Ax \le b$ has a solution $x \ge 0$ if and only if $yb \ge 0$ for each $y \ge 0$ with $yA \ge 0$.

If $A$ and $b$ are rational and the system has a solution, then it has a rational one. If it has no solution, then there is an integer vector $y$ that satisfies the conditions of its form and has $yb < 0$.
:::

::: proof
Part 1 is @thm:cvxs-farkas, and part 2 is @cor:cvxs-farkas-inequalities. For part 3, write the system as $Ax \le b$, $-x \le 0$ and use part 2. The multipliers are $y \ge 0$ for the first rows and $z \ge 0$ for the others. The condition is $yA - z = 0$, and the number is $yb + z \cdot 0 = yb$. A vector $z \ge 0$ with $z = yA$ exists exactly when $yA \ge 0$. This is part 3.

Now let $A$ and $b$ be rational. Let a system $Ax = b$, $x \ge 0$ have a solution. Delete the equations that are combinations of the others. This does not change the solutions, and the rows that stay are independent. So there is a basic feasible solution by @thm:lpsx-fundamental. Its nonzero coordinates are the unique solution of rational equations, so they are rational. The other two forms are the first form in other letters: write $x = u - v$ with $u, v \ge 0$ where $x$ is free, and add slacks. So all three parts have rational solutions when they have real ones. Now let the system have no solution, and let $y$ be a vector as in its part with $yb < 0$. Multiply $y$ by a positive number so that $yb \le -1$. The conditions on $y$ and $yb \le -1$ are linear inequalities with rational coefficients, and they have a solution. So they have a rational solution. Multiply it by a common denominator.
:::

So a proof of infeasibility for rational data can be written down with integers. By @prop:gopt-lp-certificate there is one whose size is polynomial in the size of the data.

::: example ex:pldy-farkas (A system without a solution)
Take $x_1 + x_2 \le 1$, $-x_1 \le -1$, $-x_2 \le -1$. Add the three rows: $0 \le -1$. So $y = (1, 1, 1)$ proves that the system has no solution, in the sense of part 2.
:::

## Complementary slackness

::: proposition prop:pldy-slackness (Complementary slackness, all forms) {lean="none: C4 has the statement for the standard form"}
Let $x$ and $y$ be feasible for the primal and the dual program of @prop:pldy-duality. Both are optimal if and only if

1. for each row $i$, $y_i = 0$ or $a_i x = b_i$;
2. for each unknown $j$, $x_j = 0$ or $yA_j = c_j$.
:::

::: proof
Insert $yAx$ and sort by rows and by columns:
$$ yb - cx = (yb - yAx) + (yAx - cx) = \sum_{i} y_i (b_i - a_i x) + \sum_{j} (yA_j - c_j)\, x_j . $$
By the rules, the two factors of each term have the same sign, or one of them is 0. So no term is negative. The sum is 0 exactly when each term is 0, and this is the pair of conditions. By @prop:pldy-duality, two feasible points are both optimal exactly when $yb = cx$.
:::

For an equation and for a free unknown the condition holds without a test. So we test only the inequalities. In the example with the mixed rows, $y_1 = 2$ and $y_3 = -1$ are not 0, and the rows 1 and 3 hold with equality at $x = (2, 1, 1)$. Also $x_1 = 2$ and $x_2 = 1$ are not 0, and their dual constraints are equations at $y$.

The proposition gives a plan for combinatorial algorithms. There are three properties: $x$ is feasible, $y$ is feasible, and both conditions hold. Keep two of them, and work until the third one holds. Many algorithms of Chapters 3, 4, 5 and 8 have this form.

::: check chk:pldy-duality
1. Write the dual of: maximize $x_1 - x_2$ subject to $x_1 + 2x_2 \ge 3$, $x_1 = 4$, $x_1 \ge 0$, $x_2 \le 0$. Is the primal feasible?
2. Show with one vector $y$ that $x_1 + 3x_2 = 2$, $2x_1 + 5x_2 = 5$ has no solution $x \ge 0$.
3. In the triangle, let $x = (1/2, 1/2, 1/2)$. Why does complementary slackness leave only one optimal dual solution?
:::
