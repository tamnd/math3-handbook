---
title: Elimination
---

Go back to the two equations of @eq:two-by-two, $x - 2y = 1$ and $3x + 2y = 11$. Take 3 times the first equation away from the second. The $x$ terms cancel, $3x - 3x = 0$, and what is left is

$$ (3x + 2y) - 3(x - 2y) = 11 - 3, \quad\text{that is,}\quad 8y = 8. $$

So $y = 1$, and the first equation gives $x = 1 + 2y = 3$. This is the whole idea of elimination: combine the equations so that one unknown drops out, solve the smaller problem, then go back for the unknown you set aside.

Why is the answer right? The new pair of equations, $x - 2y = 1$ and $8y = 8$, is a different system, and @fig:row-op-pencil shows that its second line is a different line. But the new line passes through the same point $(3, 1)$. That is no accident. If a point satisfies both old equations, it satisfies their combination. And if a point satisfies $x - 2y = 1$ and $8y = 8$, then adding back 3 times the first equation gives $3x + 2y = 11$ again. So the old and the new system have the same solutions.

::: figure fig:row-op-pencil {fig=a1-row-op-pencil width=0.55}
One step of elimination in the row picture. The operation $R_2 \to R_2 - 3R_1$ replaces the line $3x + 2y = 11$ by the line $8y = 8$. The new line is easier to read, and it passes through the same point $(3, 1)$.
:::

This section turns the idea into a method for any number of equations. It needs three things: a compact way to write a system, a list of moves that never change the solutions, and a way to finish once the system is triangular.

## The augmented matrix

When we eliminate, the names $x$, $y$, $z$ only ride along; the numbers do the work. So we drop the names and keep the numbers.

::: definition def:augmented-matrix (Augmented matrix)
The **augmented matrix** of the linear system $A\mathbf{x} = \mathbf{b}$ with $m$ equations and $n$ unknowns is the $m \times (n + 1)$ matrix $[A \mid \mathbf{b}]$ whose first $n$ columns are the columns of $A$ and whose last column is $\mathbf{b}$.
:::

::: lean def:augmented-matrix
:::

Row $i$ of $[A \mid \mathbf{b}]$ is equation $i$ of the system, written as a list of $n + 1$ numbers. The augmented matrix of @eq:three-by-three is

$$ [A \mid \mathbf{b}] = \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 2 & 1 & -1 & 1 \\ 1 & -1 & 2 & 5 \end{array}\right]. $$

The bar is a reminder that the last column holds the right sides. It is not part of the matrix.

## Row operations

Three moves on equations never change the solutions: write the equations in another order, multiply an equation by a number that is not zero, and add a multiple of one equation to another. On the augmented matrix they act on rows.

::: definition def:row-operation (Row operation)
A **row operation** on a matrix is one of three moves: swap two rows; multiply a row by a number that is not zero; add a multiple of one row to another row.
:::

::: lean def:row-operation
:::

We write $R_i$ for row $i$. The three kinds are then $R_i \leftrightarrow R_j$ (swap rows $i$ and $j$), $R_i \to cR_i$ with $c \neq 0$ (multiply row $i$ by $c$), and $R_i \to R_i + cR_j$ with $i \neq j$ (add $c$ times row $j$ to row $i$). In the last kind only row $i$ changes; row $j$ stays as it was. When $c$ is negative we write $R_i \to R_i - 3R_j$ for $R_i \to R_i + (-3)R_j$.

Each row operation can be undone by a row operation of the same kind. A swap is undone by the same swap. Multiplying row $i$ by $c$ is undone by multiplying it by $1/c$, which exists because $c \neq 0$. Adding $c$ times row $j$ to row $i$ is undone by adding $-c$ times row $j$ to row $i$, because row $j$ did not change. This is why each of the three moves is allowed and why "multiply a row by 0" is not one of them: it cannot be undone.

::: definition def:row-equivalent (Row-equivalent matrices)
Two matrices $A$ and $B$ of the same size are **row-equivalent** if a finite sequence of row operations turns $A$ into $B$. We write $A \sim B$.
:::

::: lean def:row-equivalent
:::

Since each step can be undone, $A \sim B$ implies $B \sim A$: run the inverse steps in the opposite order. Also $A \sim A$ (the empty sequence), and $A \sim B$ with $B \sim C$ gives $A \sim C$. We can now state the fact that makes elimination correct.

::: theorem thm:row-operations-preserve (Row operations keep the solutions)
A row operation on the augmented matrix $[A \mid \mathbf{b}]$ does not change the solution set of $A\mathbf{x} = \mathbf{b}$. So row-equivalent augmented matrices give systems with the same solutions.
:::

::: proof
Let $[A' \mid \mathbf{b}']$ be the result of one row operation on $[A \mid \mathbf{b}]$. Write $E_i$ for equation $i$ of the old system and $E'_i$ for equation $i$ of the new one. We show first that every solution $\mathbf{x}$ of the old system solves the new one.

A swap of rows $i$ and $j$ lists the same equations in another order, so $\mathbf{x}$ satisfies all of them. Multiplying row $i$ by $c$ turns $E_i$, which reads $a_{i1}x_1 + \dots + a_{in}x_n = b_i$, into $ca_{i1}x_1 + \dots + ca_{in}x_n = cb_i$; if $\mathbf{x}$ satisfies $E_i$, multiplying both sides by $c$ shows that it satisfies $E'_i$. Adding $c$ times row $j$ to row $i$ turns $E_i$ into the equation $\sum_k (a_{ik} + ca_{jk})x_k = b_i + cb_j$; if $\mathbf{x}$ satisfies $E_i$ and $E_j$, the left side is $\sum_k a_{ik}x_k + c\sum_k a_{jk}x_k = b_i + cb_j$. The other equations do not change. So in each case $\mathbf{x}$ solves the new system.

For the other direction, the new system turns back into the old one by one row operation, the inverse step described above. The argument of the first paragraph, applied to that step, shows that every solution of the new system solves the old one. So the two solution sets are equal.

For row-equivalent augmented matrices, apply this to each step of the sequence that joins them. The solution set is the same after the first step, the same after the second, and so on to the last.
:::

## Elimination and back substitution

With row operations we can turn a system into a form that we solve from the bottom up. **Elimination** uses row operations to clear the entries below the diagonal, one column at a time, from left to right. In each column, the entry on the diagonal clears the entries below it. If it is $p$ and an entry below it in row $i$ is $q$, the step $R_i \to R_i - (q/p)R_k$ makes that entry zero. The number $q/p$ is the multiplier.

::: example ex:elimination-three (Elimination on the running example)
Start with the augmented matrix of @eq:three-by-three. In column 1 the diagonal entry is 1. The steps $R_2 \to R_2 - 2R_1$ and $R_3 \to R_3 - R_1$ clear the entries below it:

$$ \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 2 & 1 & -1 & 1 \\ 1 & -1 & 2 & 5 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & -1 & -3 & -11 \\ 0 & -2 & 1 & -1 \end{array}\right]. $$

For the second row: $2 - 2 \cdot 1 = 0$, $1 - 2 \cdot 1 = -1$, $-1 - 2 \cdot 1 = -3$ and $1 - 2 \cdot 6 = -11$. In column 2 the diagonal entry is now $-1$, and the entry below it is $-2$, so the multiplier is $(-2)/(-1) = 2$ and the step is $R_3 \to R_3 - 2R_2$:

$$ \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & -1 & -3 & -11 \\ 0 & -2 & 1 & -1 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & -1 & -3 & -11 \\ 0 & 0 & 7 & 21 \end{array}\right]. $$

The last row is $(-2 + 2, \; 1 + 6, \; -1 + 22) = (0, 7, 21)$ in its last three entries. The system is now triangular:

$$ \begin{aligned} x + y + z &= 6 \\ -y - 3z &= -11 \\ 7z &= 21 \end{aligned} $$

Read it from the bottom. The last equation gives $z = 3$. The middle one gives $-y = -11 + 3z = -2$, so $y = 2$. The first gives $x = 6 - y - z = 1$. The solution is $(1, 2, 3)$, the point of @fig:systems-opening.
:::

The numbers 1, $-1$ and 7 on the diagonal of the triangular system did the work: each one cleared its column. @sec:row-reduction calls them pivots. @fig:elimination-steps shows what the three steps do in the row picture. Each step replaces a plane by another plane through the same point, and the last planes are simpler. After the first two steps the second and third planes no longer depend on $x$, and after the third step the last plane is $z = 3$.

::: figure fig:elimination-steps {fig=a1-elimination-steps width=0.85}
The planes of @eq:three-by-three during elimination. (a) The system. (b) After $R_2 \to R_2 - 2R_1$ and $R_3 \to R_3 - R_1$, the second and third planes contain the direction of the $x$ axis. (c) After $R_3 \to R_3 - 2R_2$, the third plane is $z = 3$. The solution $(1, 2, 3)$ does not move.
:::

The second half of the method solves a triangular system from the bottom up. This is **back substitution**: the last equation has one unknown; solve it, substitute the value into the equation above, which then has one unknown left, and go on to the top. Let $U$ be an $n \times n$ matrix with zeros below the diagonal and no zero on the diagonal, and let $\mathbf{c}$ be in $\mathbb{R}^n$. The algorithm solves $U\mathbf{x} = \mathbf{c}$.

::: algorithm alg:back-substitution (Back substitution)
1. for $i = n, n - 1, \dots, 1$
2. | set $s = c_i - (u_{i,i+1}x_{i+1} + \dots + u_{in}x_n)$
3. | set $x_i = s / u_{ii}$
4. return $\mathbf{x}$
:::

The Go function `BackSubstitute` of the examples does the same, with the rows and columns counted from 0 as Go counts them. The function `Solve` of the same package runs elimination and then `BackSubstitute`, and its test solves @eq:three-by-three and gets $(1, 2, 3)$.

```go file=examples/A1/rref/backsub.go region=backsub
n := len(u)
x := make([]float64, n)
for i := n - 1; i >= 0; i-- { // from the last equation up
    if u[i][i] == 0 {
        return nil, ErrSingular
    }
    s := c[i]
    for j := i + 1; j < n; j++ {
        s -= u[i][j] * x[j] // move the known terms to the right
    }
    x[i] = s / u[i][i]
}
return x, nil
```

## When a diagonal entry is zero

Elimination needs a nonzero entry on the diagonal to clear the column below it. Sometimes the entry is zero. In the system $y + z = 3$, $x + y = 2$, $x + z = 3$ the first equation has no $x$ at all. The cure is a swap. Exchange the first two rows, $R_1 \leftrightarrow R_2$, so that an equation with $x$ comes first, and go on. In general, if the diagonal entry of column $k$ is zero, look below it for a row with a nonzero entry in column $k$ and swap it up. If every entry below is zero too, the column has nothing to clear, and @sec:row-reduction explains what that means for the solutions.

::: example ex:nine-chapters (The Nine Chapters problem)
Return to the grain problem of the chapter opening, with $x$, $y$, $z$ the yields of one bundle of the good, middling and poor crop. The counting board method of the *Nine Chapters* avoids fractions until the end: to clear an entry it first multiplies the row by the pivot and then subtracts a multiple of the pivot row [@hart2011, Chapter 1]. That is two row operations at once, a multiplication by a nonzero number and an addition. We follow it:

$$ \left[\begin{array}{rrr|r} 3 & 2 & 1 & 39 \\ 2 & 3 & 1 & 34 \\ 1 & 2 & 3 & 26 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 3 & 2 & 1 & 39 \\ 0 & 5 & 1 & 24 \\ 0 & 4 & 8 & 39 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 3 & 2 & 1 & 39 \\ 0 & 5 & 1 & 24 \\ 0 & 0 & 36 & 99 \end{array}\right]. $$

The first arrow is $R_2 \to 3R_2 - 2R_1$ and $R_3 \to 3R_3 - R_1$; for example $3 \cdot (2, 3, 1, 34) - 2 \cdot (3, 2, 1, 39) = (0, 5, 1, 24)$. The second arrow is $R_3 \to 5R_3 - 4R_2$, and $5 \cdot (0, 4, 8, 39) - 4 \cdot (0, 5, 1, 24) = (0, 0, 36, 99)$. Back substitution gives $z = 99/36 = 11/4$, then $5y = 24 - 11/4 = 85/4$, so $y = 17/4$, then $3x = 39 - 2 \cdot 17/4 - 11/4 = 111/4$, so $x = 37/4$. A bundle of the good crop yields $9\frac{1}{4}$ measures, the middling $4\frac{1}{4}$ and the poor $2\frac{3}{4}$, the answer that the *Nine Chapters* gives.
:::

::: lean thm:row-operations-preserve
:::

This is the first formal statement of the volume. The box shows the theorem as it is stated and proved in math3-lean, the Lean library that goes with this book; the appendix "How to read Lean" explains how to read it. You can skip every Lean box: the text never depends on one.

::: pitfall pit:right-side
A row operation acts on the whole row, the right side included. From $x - 2y = 1$ and $3x + 2y = 11$, the step $R_2 \to R_2 - 3R_1$ gives $8y = 8$. If you forget the last column you get $8y = 11$ and the wrong answer $y = 11/8$.
:::

::: pitfall pit:one-at-a-time
Do the operations one at a time, each on the current rows. For $x + y = 2$, $x - y = 0$, the two steps "$R_1 \to R_1 - R_2$ and $R_2 \to R_2 - R_1$", both computed from the old rows, give $2y = 2$ and $-2y = -2$. That pair has lost $x$: every point $(x, 1)$ solves it. Done in order, the second step uses the new $R_1$ and gives $R_2 = (x - y) - 2y$, that is $x - 3y = -2$, and the system still has the one solution $(1, 1)$.
:::

::: check chk:elimination
1. Solve $2x + y = 5$, $4x - y = 7$ by elimination and back substitution.
2. Which row operation undoes $R_3 \to R_3 - 4R_1$?
3. Is $R_1 \to 2R_1 + R_2$ a row operation? Does it change the solution set?
4. Elimination has turned a system into $x + y + z = 2$, $y - z = 1$, $2z = 4$. Find $x$, $y$ and $z$.
:::
