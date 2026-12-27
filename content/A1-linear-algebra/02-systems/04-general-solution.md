---
title: Solution sets
---

Two planes in space that are not parallel meet in a line. Take the planes $x + y + z = 3$ and $x - y + 3z = 1$, and row reduce their augmented matrix. The step $R_2 \to R_2 - R_1$ gives the row $(0, -2, 2, -2)$, the step $R_2 \to -\frac{1}{2}R_2$ makes it $(0, 1, -1, 1)$, and $R_1 \to R_1 - R_2$ clears column 2:

$$ \left[\begin{array}{rrr|r} 1 & 1 & 1 & 3 \\ 1 & -1 & 3 & 1 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 1 & 1 & 3 \\ 0 & -2 & 2 & -2 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 0 & 2 & 2 \\ 0 & 1 & -1 & 1 \end{array}\right]. $$

The pivot variables are $x$ and $y$, and $z$ is free. The rows say $x = 2 - 2z$ and $y = 1 + z$, so the solutions are the points

$$ \begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 2 - 2z \\ 1 + z \\ z \end{bmatrix} = \begin{bmatrix} 2 \\ 1 \\ 0 \end{bmatrix} + z \begin{bmatrix} -2 \\ 1 \\ 1 \end{bmatrix}, \qquad z \in \mathbb{R}. $$ {#eq:line-of-solutions}

This is the parametric form of a line, with the free variable as the parameter. @fig:free-variable-line draws the two planes and marks a few points of the line. The point $(2, 1, 0)$ comes from $z = 0$, and the vector $(-2, 1, 1)$ points along the line. That vector is the special solution of the homogeneous system $x + y + z = 0$, $x - y + 3z = 0$. This section shows that every solution set has the shape of @eq:line-of-solutions: one solution, plus all the solutions of the homogeneous system.

::: figure fig:free-variable-line {fig=a1-free-variable-line width=0.5}
The planes $x + y + z = 3$ and $x - y + 3z = 1$ meet in the line of points $(2 - 2z, 1 + z, z)$. Each value of the free variable $z$ gives one point of the line.
:::

## When there is a solution

A linear system is **consistent** if it has at least one solution, and inconsistent if it has none. Row reduction tells which. Change the last right side of @eq:free-example from 5 to 6 and repeat the steps of @ex:gauss-jordan:

$$ \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 2 & 6 & 1 & 7 & 4 \\ 1 & 3 & 2 & 8 & 6 \end{array}\right] \longrightarrow \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & 3 & 2 \\ 0 & 0 & 2 & 6 & 5 \end{array}\right] \longrightarrow \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & 3 & 2 \\ 0 & 0 & 0 & 0 & 1 \end{array}\right]. $$

The last row is the equation $0x_1 + 0x_2 + 0x_3 + 0x_4 = 1$, that is $0 = 1$. No choice of the unknowns satisfies it, so the last system has no solution, and by @thm:row-operations-preserve neither does the first. In the row picture, the third plane misses the line where the first two meet. Gauss-Jordan would go on and use this row to clear the last column above it, but the verdict is already in: the last column of the augmented matrix has a pivot.

A row $(0, \dots, 0 \mid c)$ with $c \neq 0$ is the only way a system can fail. A zero row $(0, \dots, 0 \mid 0)$ is harmless; it is the equation $0 = 0$.

::: corollary cor:consistency (Consistency)
The system $A\mathbf{x} = \mathbf{b}$ has a solution if and only if $\operatorname{rank} [A \mid \mathbf{b}] = \operatorname{rank} A$.
:::

::: proof
Let $A$ be $m \times n$, and let $[R \mid \mathbf{c}] = \operatorname{rref}([A \mid \mathbf{b}])$. Removing the last column of a matrix in reduced echelon form leaves one in reduced echelon form, and the row operations that take $[A \mid \mathbf{b}]$ to $[R \mid \mathbf{c}]$ take $A$ to $R$. By @thm:rref-unique, $R = \operatorname{rref}(A)$. So the pivots of $[A \mid \mathbf{b}]$ are the pivots of $A$, plus one more if the last column is a pivot column.

If the last column is a pivot column, its pivot is the leading entry of a row $(0, \dots, 0 \mid 1)$, the system $R\mathbf{x} = \mathbf{c}$ contains the equation $0 = 1$ and has no solution, and $\operatorname{rank} [A \mid \mathbf{b}] = \operatorname{rank} A + 1$. If it is not, the two ranks are equal. Then $R$ has pivots in rows $1$ to $r$ and columns $p_1, \dots, p_r$. Also $c_{r+1}, \dots, c_m$ are zero, since a nonzero one would be a pivot in the last column. Set every free variable to 0 and $x_{p_i} = c_i$ for $i = 1, \dots, r$. Row $i \le r$ of $R\mathbf{x}$ is then $x_{p_i} = c_i$, and the other rows read $0 = 0$, so $\mathbf{x}$ solves $R\mathbf{x} = \mathbf{c}$. In both cases @thm:row-operations-preserve carries the answer back to $A\mathbf{x} = \mathbf{b}$.
:::

::: lean cor:consistency
:::

The column picture says the same thing in another voice. $A\mathbf{x}$ is a combination of the columns of $A$, so the system has a solution exactly when $\mathbf{b}$ is a combination of the columns. Take $A = \left[\begin{smallmatrix} 1 & 2 \\ 2 & 4 \end{smallmatrix}\right]$. Its columns $\mathbf{a}_1 = (1, 2)$ and $\mathbf{a}_2 = (2, 4)$ lie on one line through the origin, and every combination of them stays on that line, as @fig:consistency-column shows. The right side $\mathbf{b} = (3, 6)$ is on the line, and $[A \mid \mathbf{b}]$ reduces to $\left[\begin{smallmatrix} 1 & 2 & 3 \\ 0 & 0 & 0 \end{smallmatrix}\right]$, of rank 1, the rank of $A$. The right side $\mathbf{b}' = (4, 3)$ is off the line, and $R_2 \to R_2 - 2R_1$ turns $[A \mid \mathbf{b}']$ into $\left[\begin{smallmatrix} 1 & 2 & 4 \\ 0 & 0 & -5 \end{smallmatrix}\right]$, of rank 2.

::: figure fig:consistency-column {fig=a1-consistency-column width=0.5}
The column picture of a consistent and an inconsistent system with the same matrix. The columns $\mathbf{a}_1 = (1, 2)$ and $\mathbf{a}_2 = (2, 4)$ lie on one line, and so do all their combinations. $A\mathbf{x} = \mathbf{b}$ has solutions for $\mathbf{b} = (3, 6)$, which is on the line, and none for $\mathbf{b}' = (4, 3)$, which is not.
:::

## One solution plus the homogeneous solutions

Once a system is known to be consistent, any one of its solutions is a **particular solution**, usually written $\mathbf{x}_p$. The proof of @cor:consistency builds one: set the free variables to 0 and read the pivot variables from the last column. For the line of @eq:line-of-solutions that gives $\mathbf{x}_p = (2, 1, 0)$. But nothing makes it better than the others; $(0, 2, 1)$ is a particular solution of the same system, as you can check in both equations.

::: theorem thm:solution-structure (Structure of the solution set)
Let $\mathbf{x}_p$ be one solution of $A\mathbf{x} = \mathbf{b}$. Then the solutions of $A\mathbf{x} = \mathbf{b}$ are exactly the vectors $\mathbf{x}_p + \mathbf{x}_h$, where $\mathbf{x}_h$ is a solution of $A\mathbf{x} = \mathbf{0}$.
:::

::: proof
If $A\mathbf{x}_h = \mathbf{0}$, then $A(\mathbf{x}_p + \mathbf{x}_h) = A\mathbf{x}_p + A\mathbf{x}_h = \mathbf{b} + \mathbf{0} = \mathbf{b}$ by @prop:mulvec-linear, so $\mathbf{x}_p + \mathbf{x}_h$ is a solution. Conversely, if $A\mathbf{x} = \mathbf{b}$, put $\mathbf{x}_h = \mathbf{x} - \mathbf{x}_p$. Then $A\mathbf{x}_h = A\mathbf{x} - A\mathbf{x}_p = \mathbf{b} - \mathbf{b} = \mathbf{0}$, and $\mathbf{x} = \mathbf{x}_p + \mathbf{x}_h$.
:::

Together with @thm:rank-nullity this gives the **general solution** of a consistent system: a particular solution plus every combination of the special solutions,

$$ \mathbf{x} = \mathbf{x}_p + c_1\mathbf{s}_1 + \dots + c_k\mathbf{s}_k, \qquad c_1, \dots, c_k \in \mathbb{R}, $$ {#eq:general-solution}

with $k = n - \operatorname{rank} A$. For @eq:free-example the particular solution with free variables 0 is $\mathbf{x}_p = (1, 0, 2, 0)$, and the special solutions were found in @sec:row-reduction:

$$ \mathbf{x} = \begin{bmatrix} 1 \\ 0 \\ 2 \\ 0 \end{bmatrix} + x_2 \begin{bmatrix} -3 \\ 1 \\ 0 \\ 0 \end{bmatrix} + x_4 \begin{bmatrix} -2 \\ 0 \\ -3 \\ 1 \end{bmatrix}. $$

Read it entry by entry and you get back $x_1 = 1 - 3x_2 - 2x_4$ and $x_3 = 2 - 3x_4$. The general solution is the same information as the reduced form, arranged so that its shape shows: the solution set is the set of solutions of the homogeneous system, moved by $\mathbf{x}_p$.

@fig:particular-plus-null shows the smallest case, one equation in two unknowns. The solutions of $x + 2y = 0$ form a line through the origin, the combinations of $\mathbf{s} = (-2, 1)$. The solutions of $x + 2y = 4$ form the parallel line through $\mathbf{x}_p = (4, 0)$. Each point of it is $\mathbf{x}_p + c\mathbf{s}$; the point $(0, 2)$ is $\mathbf{x}_p + 2\mathbf{s}$.

::: figure fig:particular-plus-null {fig=a1-particular-plus-null width=0.5}
The solutions of $x + 2y = 4$ are the solutions of $x + 2y = 0$ moved by the particular solution $\mathbf{x}_p = (4, 0)$. Every solution is $\mathbf{x}_p + c\mathbf{s}$ with $\mathbf{s} = (-2, 1)$; the point $(0, 2)$ has $c = 2$.
:::

## Three cases

The lines of @fig:lines-three-cases and the planes of @fig:planes-meet suggested that a system has no solution, one solution, or infinitely many, and never two or five. Now we can prove it.

::: corollary cor:three-cases (No, one or infinitely many)
Over the real numbers, a linear system has no solution, exactly one solution, or infinitely many solutions.
:::

::: proof
Let the system be $A\mathbf{x} = \mathbf{b}$ with $n$ unknowns, and suppose it has a solution $\mathbf{x}_p$. If $A$ has rank $n$, there are no free variables and no special solutions, so by @thm:rank-nullity the only solution of $A\mathbf{x} = \mathbf{0}$ is $\mathbf{0}$, and by @thm:solution-structure the only solution of $A\mathbf{x} = \mathbf{b}$ is $\mathbf{x}_p$. If the rank is less than $n$, there is a special solution $\mathbf{s}$, and $\mathbf{x}_p + c\mathbf{s}$ is a solution for every real number $c$. Two different numbers $c$ give different vectors, because $\mathbf{s}$ has an entry 1 and so $c\mathbf{s} \ne c'\mathbf{s}$ when $c \ne c'$. There are infinitely many real numbers, so there are infinitely many solutions.
:::

::: lean cor:three-cases
:::

The proof also says which case we are in. For a system with $n$ unknowns there is no solution when $\operatorname{rank}[A \mid \mathbf{b}] > \operatorname{rank} A$; there is one when both ranks equal $n$; and there are infinitely many when both ranks are equal and less than $n$. A square system whose matrix has rank $n$ therefore has exactly one solution for every right side $\mathbf{b}$, which is the situation of @sec:elimination.

The words "over the real numbers" matter. The method of this chapter works for any numbers that can be added, subtracted, multiplied and divided by anything but 0, what algebra calls a field. In the field with the two elements 0 and 1, where $1 + 1 = 0$, a free variable has two values and not infinitely many, and a system with $k$ free variables has exactly $2^k$ solutions. @exr:lights-out solves a puzzle that way.

::: lean thm:solution-structure
:::

::: pitfall pit:zero-row
A zero row at the end of the reduction does not mean that the system has no solution or that it has many. The row $(0, \dots, 0 \mid 0)$ says $0 = 0$; the warning sign is $(0, \dots, 0 \mid c)$ with $c \ne 0$. Count the free variables to decide between one solution and infinitely many.
:::

::: check chk:solution-sets
1. Row reduction of a system ends in $\left[\begin{smallmatrix} 1 & 0 & 4 & 2 \\ 0 & 1 & -1 & 3 \\ 0 & 0 & 0 & 0 \end{smallmatrix}\right]$. Write the general solution.
2. For which $h$ is the system $x + 2y = 3$, $2x + 4y = h$ consistent?
3. Is $(4, 0, -1)$ a particular solution of the system of @eq:line-of-solutions? If it is, which value of $z$ gives it?
4. A system of 4 equations in 6 unknowns is consistent and its matrix has rank 4. How many solutions does it have, and how many special solutions does its homogeneous system have?
:::
