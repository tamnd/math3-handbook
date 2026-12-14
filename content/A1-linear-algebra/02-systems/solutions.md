---
title: Solutions
---

## Check yourself

::: answer chk:two-pictures
1. $x \begin{bmatrix} 2 \\ 1 \end{bmatrix} + y \begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 5 \\ 1 \end{bmatrix}$. Adding the two equations gives $3x = 6$, so $x = 2$ and $y = 1$: $2(2, 1) + 1(1, -1) = (5, 1)$.
2. The second equation, halved, is $x + 2y = 2.5$, so the two lines are parallel and different. There is no solution.
3. By columns: $1 \cdot (1, 0) + 1 \cdot (0, 1) + 1 \cdot (2, -1) = (3, 0)$. By rows: $(1, 0, 2) \cdot (1, 1, 1) = 3$ and $(0, 1, -1) \cdot (1, 1, 1) = 0$. Both give $(3, 0)$.
4. $3x - y = 0$ and $x + 2 = y$ are linear. $xy = 1$ and $x + 1/y = 2$ are not.
:::

::: answer chk:elimination
1. $R_2 \to R_2 - 2R_1$ gives $-3y = -3$, so $y = 1$, and then $2x = 5 - 1$, so $x = 2$.
2. $R_3 \to R_3 + 4R_1$.
3. It is not one of the three kinds, but it is $R_1 \to 2R_1$ followed by $R_1 \to R_1 + R_2$, two row operations. So it does not change the solution set.
4. $z = 2$, then $y = 1 + z = 3$, then $x = 2 - y - z = -3$.
:::

::: answer chk:row-reduction
1. Yes. The pivot columns are 1 and 3.
2. $R_2 \to R_2 - 2R_1$ gives the row $(0, 0, 1)$, and $R_1 \to R_1 - 3R_2$ gives $(1, 2, 0)$. The reduced form is $\left[\begin{smallmatrix} 1 & 2 & 0 \\ 0 & 0 & 1 \end{smallmatrix}\right]$ and the rank is 2.
3. $x_1$ is the pivot variable and $x_2$, $x_3$ are free: $\mathbf{s}_2 = (-2, 1, 0)$ and $\mathbf{s}_3 = (1, 0, 1)$.
4. $5 - 3 = 2$.
:::

::: answer chk:solution-sets
1. $x_3$ is free, $x_1 = 2 - 4x_3$ and $x_2 = 3 + x_3$, so $\mathbf{x} = (2, 3, 0) + x_3(-4, 1, 1)$.
2. $R_2 \to R_2 - 2R_1$ gives $0 = h - 6$. The system is consistent exactly when $h = 6$.
3. Yes: $4 + 0 - 1 = 3$ and $4 - 0 - 3 = 1$. It is the point with $z = -1$.
4. Infinitely many. The homogeneous system has $6 - 4 = 2$ special solutions.
:::

::: answer chk:homogeneous
1. $x_1 = x_2 - 2x_3 + x_4$ with $x_2$, $x_3$, $x_4$ free: $\mathbf{s}_2 = (1, 1, 0, 0)$, $\mathbf{s}_3 = (-2, 0, 1, 0)$, $\mathbf{s}_4 = (1, 0, 0, 1)$.
2. Yes, by @cor:more-unknowns: 3 unknowns and 2 equations. The reduced form is $\left[\begin{smallmatrix} 1 & 0 & -1 \\ 0 & 1 & 2 \end{smallmatrix}\right]$, and the special solution is $(1, -2, 1)$.
3. $A(\mathbf{x} + \mathbf{y}) = \mathbf{0} + \mathbf{b} = \mathbf{b}$, so it solves $A\mathbf{x} = \mathbf{b}$.
4. $R_2 \to R_2 - kR_1$ gives $(4 - k^2)y = 0$. There is a nonzero solution exactly when $k^2 = 4$, that is $k = 2$ or $k = -2$.
:::

::: answer chk:networks
1. $2I_1 - 2I_3 = 8$. It is the left loop equation minus the right loop equation, so every solution of those two satisfies it; added to the system it reduces to a zero row and the rank stays 3.
2. No. With $x_4 = 0$ the general solution gives $x_2 = -200$, a negative flow on a one-way street.
3. Hydrogen gives $2x_1 = 2x_3$ and oxygen $2x_2 = x_3$, so $2\,\mathrm{H_2} + \mathrm{O_2} \to 2\,\mathrm{H_2O}$.
4. Each element gives one equation, so the system is homogeneous with 3 equations in 5 unknowns, and @cor:more-unknowns applies.
:::

::: answer chk:cost
1. Five: the multiplier $c/a$, then $d - (c/a)b$ (two operations) and $f - (c/a)e$ (two).
2. Four times as many equations cost about $4^3 = 64$ times as much: about 6.4 seconds.
3. The entry $-3$, the one of largest absolute value in column 1.
4. Subtracting gives $0.01y = 0.02$, so $y = 2$ and $x = 0$. A change of $0.01$ in the data moved the solution from $(1, 1)$ to $(0, 2)$.
:::

## Exercises

::: solution exr:two-by-two
(a) $R_2 \to R_2 - 2R_1$ gives $-7y = -7$, so $y = 1$, and $x = 5 - 3y = 2$. Check: $2 + 3 = 5$ and $4 - 1 = 3$.

(b) $R_2 \to R_2 - \frac{3}{2}R_1$ gives $(5 - 6)y = 7 - 9$, so $y = 2$, and $2x = 6 - 4y = -2$, so $x = -1$. Check: $-2 + 8 = 6$ and $-3 + 10 = 7$.

(c) Row picture: the line $x + 3y = 5$ through $(5, 0)$ and $(2, 1)$, and the line $2x - y = 3$ through $(0, -3)$ and $(2, 1)$; they cross at $(2, 1)$. Column picture: the columns $(1, 2)$ and $(3, -1)$, and $2(1, 2) + 1(3, -1) = (5, 3)$, the right side.
:::

::: solution exr:three-by-three
$R_2 \to R_2 - 2R_1$ gives $(0, 1, 1 \mid 2)$ and $R_3 \to R_3 + R_1$ gives $(0, 3, 5 \mid 12)$. Then $R_3 \to R_3 - 3R_2$ gives $(0, 0, 2 \mid 6)$. Back substitution: $z = 3$, $y = 2 - z = -1$, $x = 3 - 2y - z = 2$. The solution is $(2, -1, 3)$; check the third equation: $-2 - 1 + 12 = 9$.
:::

::: solution exr:which-echelon
(a) Reduced echelon form, pivot columns 1 and 2. (b) Echelon form but not reduced: the pivot in column 2 is 2, not 1, and the 4 above it is not 0; pivot columns 1 and 2. (c) Neither: the leading entry of row 2 is to the left of that of row 1. (d) Neither: a zero row lies above a nonzero row. (e) Reduced echelon form, pivot columns 1 and 3. (f) Reduced echelon form with no pivots; its rank is 0.
:::

::: solution exr:reduce-and-solve
$R_2 \to R_2 - 2R_1$ gives $(0, 0, 3 \mid 3)$, $R_2 \to \frac{1}{3}R_2$ gives $(0, 0, 1 \mid 1)$, and $R_1 \to R_1 + R_2$ gives $(1, 2, 0 \mid 2)$. The pivot variables are $x_1$ and $x_3$, and $x_2$ is free. The solutions are $(2 - 2t, t, 1)$ for all numbers $t$, that is $(2, 0, 1) + t(-2, 1, 0)$.
:::

::: solution exr:read-solution-sets
(a) Exactly one: $(3, -1, 2)$. (b) None: the last row says $0 = 1$. (c) Infinitely many: $x_2$ is free, and $\mathbf{x} = (2, 0, 5, -1) + t(3, 1, 0, 0)$. (d) The system is homogeneous with $x_3$ free: $\mathbf{x} = t(1, -2, 1)$, infinitely many.
:::

::: solution exr:special-solutions
$R_2 \to R_2 - 2R_1$ gives $(0, 0, 1, 3)$, and the matrix $\left[\begin{smallmatrix} 1 & 2 & 0 & -1 \\ 0 & 0 & 1 & 3 \end{smallmatrix}\right]$ is already reduced. The rank is 2, the free variables are $x_2$ and $x_4$, and $\mathbf{s}_2 = (-2, 1, 0, 0)$, $\mathbf{s}_4 = (1, 0, -3, 1)$. Check: $A\mathbf{s}_2 = -2(1, 2) + (2, 4) = \mathbf{0}$ and $A\mathbf{s}_4 = (1, 2) - 3(0, 1) + (-1, 1) = \mathbf{0}$.
:::

::: solution exr:parameter-two
$R_2 \to R_2 - 4R_1$ gives $(8 - 4h)y = k - 8$. If $h \ne 2$, $y = (k - 8)/(8 - 4h)$ and there is exactly one solution: the lines have different slopes. If $h = 2$ and $k = 8$, the second equation is 4 times the first, the two lines are the same, and there are infinitely many solutions. If $h = 2$ and $k \ne 8$, the last row says $0 = k - 8 \ne 0$: the lines are parallel and different, and there is no solution.
:::

::: solution exr:parameter-three
$R_2 \to R_2 - R_1$ gives $(a - 1)y + (1 - a)z = 0$, and $R_3 \to R_3 - aR_1$ gives $(1 - a)y + (1 - a^2)z = 1 - a$.

If $a = 1$, all three equations are $x + y + z = 1$: one plane, and infinitely many solutions.

If $a \ne 1$, divide the new second row by $a - 1$ and the third by $1 - a$: $y - z = 0$ and $y + (1 + a)z = 1$. Subtracting gives $(2 + a)z = 1$. If $a = -2$ this says $0 = 1$, and there is no solution. Otherwise $z = 1/(a + 2)$, $y = z$, and $x = 1 - y - az = 1 - (1 + a)/(a + 2) = 1/(a + 2)$. So for $a \ne 1$ and $a \ne -2$ the one solution is $x = y = z = 1/(a + 2)$; check the first equation: $(2 + a)/(a + 2) = 1$.
:::

::: solution exr:balance
(a) Iron: $x_1 = 2x_3$. Oxygen: $2x_2 = 3x_3$. The free variable is $x_3$; with $x_3 = 2$ we get $x_1 = 4$ and $x_2 = 3$: $4\,\mathrm{Fe} + 3\,\mathrm{O_2} \to 2\,\mathrm{Fe_2O_3}$.

(b) Carbon: $2x_1 = x_3$. Hydrogen: $6x_1 = 2x_4$. Oxygen: $2x_2 = 2x_3 + x_4$. With $x_1 = t$: $x_3 = 2t$, $x_4 = 3t$ and $x_2 = \frac{7}{2}t$. The smallest whole numbers come from $t = 2$: $2\,\mathrm{C_2H_6} + 7\,\mathrm{O_2} \to 4\,\mathrm{CO_2} + 6\,\mathrm{H_2O}$. Check oxygen: $14 = 8 + 6$.
:::

::: solution exr:interpolation
(a) The conditions are $a + b + c = 2$, $a + 2b + 4c = 3$, $a + 3b + 9c = 6$. $R_2 \to R_2 - R_1$ gives $(0, 1, 3 \mid 1)$, $R_3 \to R_3 - R_1$ gives $(0, 2, 8 \mid 4)$, and $R_3 \to R_3 - 2R_2$ gives $(0, 0, 2 \mid 2)$. So $c = 1$, $b = 1 - 3c = -2$, $a = 2 - b - c = 3$, and the parabola is $y = 3 - 2x + x^2$.

(b) A solution $(a, b, c)$ of the homogeneous system makes $p(x) = a + bx + cx^2$ zero at the three different numbers $x_1$, $x_2$, $x_3$. If $c \ne 0$, $p$ has degree 2 and at most two zeros; if $c = 0$ and $b \ne 0$, $p$ has one zero; if $b = c = 0$, then $p = a$ and $a = 0$. So $c = 0$, then $b = 0$, then $a = 0$: only the trivial solution. By @thm:rank-nullity the $3 \times 3$ matrix of the system has no free variable, so it has rank 3. By the end of @sec:homogeneous the system then has exactly one solution for every right side, that is, for every choice of the three heights.

(c) The test of the Go package contains this system and checks the reduced form with $(3, -2, 1)$ in the last column.
:::

::: solution exr:consistency-condition
$R_2 \to R_2 - 2R_1$ and $R_3 \to R_3 - 3R_1$ give the rows $(0, 1 \mid b_2 - 2b_1)$ and $(0, 1 \mid b_3 - 3b_1)$, and $R_3 \to R_3 - R_2$ gives $(0, 0 \mid b_3 - b_2 - b_1)$. The system has a solution exactly when $b_3 = b_1 + b_2$. For $(1, 1, 2)$ it does: $y = b_2 - 2b_1 = -1$ and $x = b_1 - 2y = 3$. For $(1, 1, 1)$ it does not. In the column picture, the two columns $(1, 2, 3)$ and $(2, 5, 7)$ both satisfy "third entry = first + second", so all their combinations lie in the plane $b_3 = b_1 + b_2$, and the right side must lie in that plane.
:::

::: solution exr:roundabout
Junction $A$: $300 + x_3 = x_1$. Junction $B$: $x_1 = x_2 + 100$. Junction $C$: $x_2 = x_3 + 200$. The augmented matrix of $x_1 - x_3 = 300$, $x_1 - x_2 = 100$, $x_2 - x_3 = 200$ reduces, by $R_2 \to R_2 - R_1$, $R_2 \to -R_2$ and $R_3 \to R_3 - R_2$, to

$$ \left[\begin{array}{rrr|r} 1 & 0 & -1 & 300 \\ 0 & 1 & -1 & 200 \\ 0 & 0 & 0 & 0 \end{array}\right]. $$

With $x_3 = t$, the flows are $(300 + t, 200 + t, t)$. The flows cannot be negative, so $t \ge 0$, and the smallest flows are 300, 200 and 0 cars per hour, all at $t = 0$. The special solution $(1, 1, 1)$ is traffic that goes round the triangle.
:::

::: hint exr:reversible
(a) Treat the three kinds one at a time. For $R_i \to R_i + cR_j$, row $j$ does not change, so $R_i \to R_i - cR_j$ subtracts what was added. (b) Reflexive: the empty sequence. Symmetric: undo the steps in the opposite order, by (a). Transitive: one sequence after the other. (c) Try $c = -1$ on the system $x = 1$, $y = 2$.
:::

::: hint exr:more-unknowns-induction
Start at $m = 0$: with no equations, any nonzero vector is a solution. In the step, if no equation contains $x_1$, the vector $(1, 0, \dots, 0)$ is a solution. Otherwise swap an equation with $a_{11} \ne 0$ to the top and subtract $a_{i1}/a_{11}$ times it from equation $i$. The last $m - 1$ equations no longer contain $x_1$: they form a homogeneous system in the $n - 1$ unknowns $x_2, \dots, x_n$, with $n - 1 > m - 1$. Take its nonzero solution from the induction hypothesis and solve the first equation for $x_1$. Check that the result solves the original system.
:::

::: hint exr:all-rref-2x3
The pivot columns form a set of at most two of the columns 1, 2, 3. There is one set with no column, three with one column, and three with two columns, so seven shapes in all. For each shape, the entries that are not forced to be 0 or 1 lie to the right of a pivot, in a column without a pivot.
:::

::: hint exr:one-for-all
By @thm:solution-structure, exactly one solution for $\mathbf{b}$ means that $A\mathbf{x} = \mathbf{0}$ has only $\mathbf{0}$. Use @thm:rank-nullity to find the rank, then @cor:consistency for $\mathbf{c}$. For a $3 \times 2$ matrix, try $\mathbf{b} = \mathbf{0}$ and a matrix whose last row is zero.
:::

::: hint exr:lights-out
(a) Each press adds 1, modulo 2, to the lights it touches, and addition does not depend on the order. (b) Column $j$ of $A$ has a 1 at light $j$ and at each of its neighbours; $A$ is symmetric. (c) Adapt `RREFRat` to numbers modulo 2, where a pivot is any entry 1 and subtracting a row is the same as adding it. You should find rank 23 and two special solutions. A board $\mathbf{b}$ can be switched off exactly when $[A \mid \mathbf{b}]$ also has rank 23. Because $A$ is symmetric, this happens exactly when $\mathbf{b}$ has an even number of lights on each of the two special solutions. (d) Count the boards that pass both tests.
:::

::: hint exr:gauss-jordan-count
For the pivot of column $k$, let $j = n - k + 1$ be the number of columns from the pivot's right neighbour to the right side, inclusive. Scaling the pivot row costs $j$ divisions, and clearing each of the other $n - 1$ rows costs $2j$. Sum $j(2n - 1)$ over $j = 1, \dots, n$, and compare the leading term with that of @prop:elimination-count. The counting functions in `count.go` of the examples give the exact numbers to compare with.
:::
