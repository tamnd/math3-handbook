---
title: Row reduction
---

Elimination as @sec:elimination describes it needs a nonzero entry on the diagonal of every column. Here is a system where that fails for good, with no swap to save it:

$$ \begin{aligned} x_1 + 3x_2 \phantom{{}+ x_3} + 2x_4 &= 1 \\ 2x_1 + 6x_2 + x_3 + 7x_4 &= 4 \\ x_1 + 3x_2 + 2x_3 + 8x_4 &= 5 \end{aligned} $$ {#eq:free-example}

Clear column 1 with $R_2 \to R_2 - 2R_1$ and $R_3 \to R_3 - R_1$:

$$ \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 2 & 6 & 1 & 7 & 4 \\ 1 & 3 & 2 & 8 & 5 \end{array}\right] \longrightarrow \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & 3 & 2 \\ 0 & 0 & 2 & 6 & 4 \end{array}\right]. $$

The second row came out as $2 - 2 \cdot 1 = 0$, $6 - 2 \cdot 3 = 0$, $1 - 0 = 1$, $7 - 4 = 3$ and $4 - 2 = 2$. Now column 2 has zeros in rows 2 and 3, and no swap brings a nonzero entry up: the second unknown $x_2$ has dropped out of every equation below the first. The way forward is to stop insisting on the diagonal. Move on to column 3, use its entry 1 in row 2, and clear below it with $R_3 \to R_3 - 2R_2$:

$$ \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & 3 & 2 \\ 0 & 0 & 2 & 6 & 4 \end{array}\right] \longrightarrow \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & 3 & 2 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right]. $$

The last row says $0 = 0$, which every choice of unknowns satisfies. The first two rows say $x_1 + 3x_2 + 2x_4 = 1$ and $x_3 + 3x_4 = 2$. Each of them starts with an unknown that the other does not contain, so we can solve them for $x_1$ and $x_3$ and leave $x_2$ and $x_4$ as they are. The result is not a triangle but a staircase.

## Echelon form

The first nonzero entry of a nonzero row, counted from the left, is the *leading entry* of the row.

::: definition def:echelon-form (Echelon form)
A matrix is in **echelon form** if two things hold. Every zero row lies below every nonzero row. The leading entry of each nonzero row lies to the right of the leading entry of the row above it.
:::

::: lean def:echelon-form
:::

::: definition def:pivot (Pivot)
A **pivot** of a matrix in echelon form is the leading entry of one of its nonzero rows. A column that contains a pivot is a pivot column.
:::

::: lean def:pivot
:::

The leading entries step down one row at a time and to the right by one column or more, as in @fig:echelon-staircase. Below the staircase every entry is zero. The matrix at the end of the computation above is in echelon form, with pivots 1 and 1 in columns 1 and 3. The triangular matrix of @ex:elimination-three is in echelon form too, with pivots 1, $-1$ and 7 on the diagonal.

::: figure fig:echelon-staircase {fig=a1-staircase width=0.75}
The staircase of an echelon form. (a) The pivots, drawn as squares, step down and to the right; the stars are any numbers, and the entries below the staircase are zero. (b) In the reduced echelon form each pivot is 1 and the rest of its column is zero. The columns without a pivot belong to free variables.
:::

An echelon form is good enough for back substitution. If we go on and clean the pivot columns, we can read the solutions without any substitution at all.

::: definition def:reduced-echelon-form (Reduced echelon form)
A matrix is in **reduced echelon form** if it is in echelon form, each pivot is 1, and each pivot is the only nonzero entry of its column.
:::

::: lean def:reduced-echelon-form
:::

Of the three matrices

$$ \begin{bmatrix} 1 & 2 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad \begin{bmatrix} 1 & 2 & 3 \\ 0 & 0 & 1 \end{bmatrix}, \qquad \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}, $$

the first is in reduced echelon form. The second is in echelon form but not reduced, because the pivot 1 in column 3 has the entry 3 above it. The third is not in echelon form at all: the leading entry of row 2 lies to the left of the leading entry of row 1. A swap of the two rows puts it in reduced echelon form.

## The Gauss-Jordan algorithm

**Row reduction** is the use of row operations to bring a matrix to reduced echelon form. The algorithm below does it column by column. It keeps a counter $r$, the row where the next pivot goes. In each column it looks for a nonzero entry at or below row $r$. If there is none, the column gets no pivot and the algorithm moves on. If there is one, it swaps that row up to row $r$, divides the row by its entry so that the pivot becomes 1, and clears the column above and below the pivot. Throughout, $a_{ik}$ stands for the entry of the current matrix, after the steps made so far.

::: algorithm alg:gauss-jordan (Gauss-Jordan row reduction)
1. set $r = 1$
2. for $k = 1, 2, \dots, n$
3. | if some row $i \ge r$ has $a_{ik} \neq 0$
4. | | swap rows $i$ and $r$
5. | | multiply row $r$ by $1 / a_{rk}$
6. | | for each row $i \neq r$, set $R_i \to R_i - a_{ik} R_r$
7. | | record $k$ as a pivot column and set $r = r + 1$
8. return the matrix and its pivot columns
:::

::: example ex:gauss-jordan (Row reduction with free variables)
Run @alg:gauss-jordan on the augmented matrix of @eq:free-example, with $n = 5$ columns. In column 1 the entry in row 1 is already 1, so steps 4 and 5 change nothing, and step 6 is the pair $R_2 \to R_2 - 2R_1$, $R_3 \to R_3 - R_1$ from the start of this section. Now $r = 2$. Column 2 has zeros in rows 2 and 3, so it gets no pivot. In column 3 the entry in row 2 is 1; step 6 is $R_3 \to R_3 - 2R_2$, and the entry above the pivot is already 0. Now $r = 3$. Columns 4 and 5 have a zero in row 3, so they get no pivot. The result is the last matrix we computed, and its pivot columns are 1 and 3:

$$ \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & 3 & 2 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right]. $$ {#eq:free-example-rref}
:::

By hand it is often easier to work in two passes. First do elimination down to an echelon form. Then pass from the bottom pivot up, scale each pivot to 1 and clear the entries above it. For the running example, start from the echelon form of @ex:elimination-three. The steps $R_2 \to -R_2$ and $R_3 \to \frac{1}{7}R_3$ make the pivots 1; then $R_2 \to R_2 - 3R_3$ and $R_1 \to R_1 - R_3$ clear column 3, and $R_1 \to R_1 - R_2$ clears column 2:

$$ \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & -1 & -3 & -11 \\ 0 & 0 & 7 & 21 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & 1 & 3 & 11 \\ 0 & 0 & 1 & 3 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 1 & 0 & 3 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right]. $$

The last column is the solution $(1, 2, 3)$: the reduced form says $x = 1$, $y = 2$, $z = 3$ in so many words. The two passes do the same row operations as the algorithm in a different order, and @thm:rref-unique below shows that the order cannot change the result.

The Go function `RREF` of the examples is the algorithm for matrices of `float64` numbers. The first part chooses the pivot row. It differs from step 3 in two ways. Among the rows at or below $r$ it takes the one whose entry has the largest absolute value, and it counts an entry as zero when its absolute value is below a small tolerance `tol`. @sec:cost explains both choices.

```go file=examples/A1/rref/rref.go region=pivot
p := row // the row with the largest entry in this column
for i := row + 1; i < m; i++ {
    if math.Abs(r[i][col]) > math.Abs(r[p][col]) {
        p = i
    }
}
if math.Abs(r[p][col]) <= tol {
    for i := row; i < m; i++ {
        r[i][col] = 0 // treat round-off as an exact zero
    }
    continue // no pivot: this column has a free variable
}
r[row], r[p] = r[p], r[row] // swap rows
```

The second part is steps 5 to 7. Rows and columns are counted from 0, and the counter $r$ is the variable `row`.

```go file=examples/A1/rref/rref.go region=eliminate
pv := r[row][col]
for j := col; j < n; j++ {
    r[row][j] /= pv // scale the pivot row: the pivot becomes 1
}
for i := 0; i < m; i++ {
    if i == row || r[i][col] == 0 {
        continue
    }
    f := r[i][col]
    for j := col; j < n; j++ {
        r[i][j] -= f * r[row][j] // row i minus f times the pivot row
    }
    r[i][col] = 0
}
pivots = append(pivots, col)
row++
```

The test of the package runs `RREF` on the worked examples of this chapter. On @eq:free-example the float version starts differently: the largest entry of column 1 is the 2 in row 2, so it swaps rows 1 and 2 first. It ends at @eq:free-example-rref all the same.

::: theorem thm:rref-exists (Existence of the reduced echelon form)
Every matrix is row-equivalent to a matrix in reduced echelon form.
:::

::: proof
Let $A$ be an $m \times n$ matrix and run @alg:gauss-jordan on it. It stops after $n$ passes of the loop and uses only row operations, so its result is row-equivalent to $A$. We show that the result is in reduced echelon form by checking a claim after each pass. The claim after the pass for column $k$, with $r$ the value of the counter at that moment, has two parts. The first $k$ columns of the current matrix form a matrix in reduced echelon form, and rows $r$ to $m$ are zero in these columns. Before the first pass $k = 0$ and $r = 1$, and the claim says nothing.

Suppose the claim holds after column $k$, and look at the pass for column $k + 1$. If the rows from $r$ down are zero in column $k + 1$, nothing changes. Then rows $r$ to $m$ are zero in columns $1$ to $k + 1$, and column $k + 1$ has no leading entry, so the first $k + 1$ columns are still in reduced echelon form. Otherwise the pass swaps two rows at or below $r$, scales row $r$, and subtracts multiples of row $r$ from the other rows. Rows $r$ to $m$ are zero in columns $1$ to $k$, so none of these steps changes the first $k$ columns. Afterwards row $r$ has its leading entry 1 in column $k + 1$, to the right of every earlier pivot. Column $k + 1$ is zero except for this 1, and rows $r + 1$ to $m$ are zero in columns $1$ to $k + 1$. So the claim holds after column $k + 1$, with $r + 1$ in place of $r$. After the pass for column $n$ the claim says that the whole matrix is in reduced echelon form.
:::

::: lean thm:rref-exists
:::

## One reduced form for each matrix

The order of the row operations is ours to choose, and different orders pass through different intermediate matrices. Even the echelon form depends on the order: the matrices $\left[\begin{smallmatrix} 1 & 1 \\ 0 & 1 \end{smallmatrix}\right]$ and $\left[\begin{smallmatrix} 1 & 2 \\ 0 & 1 \end{smallmatrix}\right]$ are both in echelon form, and $R_1 \to R_1 + R_2$ turns the first into the second. The reduced form is different. Whatever route we take, we arrive at the same matrix. The proof below is the hardest of the chapter; on a first reading you can take the theorem on trust, read on, and come back to the proof after @sec:homogeneous.

::: theorem thm:rref-unique (Uniqueness of the reduced echelon form)
A matrix is row-equivalent to exactly one matrix in reduced echelon form.
:::

::: proof
We know from @thm:rref-exists that there is at least one. Let $A$ be $m \times n$, and suppose $A \sim B$ and $A \sim C$ with $B$ and $C$ in reduced echelon form. Then $B \sim C$, and we show $B = C$ by induction on the number of columns $n$. The proof follows Yuster (1984) [@yuster1984]. The plan: remove the last column and use induction for the rest, then show that the last columns agree by looking at the solutions of $B\mathbf{x} = \mathbf{0}$.

A row operation never turns a zero column into a nonzero one, and its inverse is a row operation, so row operations keep a column zero or nonzero. For $n = 1$ the only reduced echelon matrices are the zero column and the column $(1, 0, \dots, 0)$. One of them is zero and the other is not, so $B \sim C$ forces $B = C$.

Let $n \ge 2$, and let $B'$ and $C'$ be $B$ and $C$ with the last column removed. A row operation acts on each column separately, so the same row operations that turn $B$ into $C$ turn $B'$ into $C'$, and $B' \sim C'$. Removing the last column of a matrix in reduced echelon form leaves a matrix in reduced echelon form. By the induction hypothesis $B' = C'$. So $B$ and $C$ can differ only in the last column.

Suppose they do, say in row $i$. The homogeneous systems $B\mathbf{x} = \mathbf{0}$ and $C\mathbf{x} = \mathbf{0}$ have the same solutions, by @thm:row-operations-preserve applied to $[B \mid \mathbf{0}] \sim [C \mid \mathbf{0}]$. If $\mathbf{x}$ is a common solution, then row $i$ of $B\mathbf{x} - C\mathbf{x} = \mathbf{0}$ reads $(b_{in} - c_{in})x_n = 0$, because the first $n - 1$ entries of row $i$ are the same in $B$ and in $C$. So every solution has $x_n = 0$.

Now suppose column $n$ of $B$ had no pivot. Let the pivots of $B$ be in rows $1, \dots, r$ and columns $p_1, \dots, p_r$. Set $x_n = 1$, $x_{p_i} = -b_{in}$ for $i = 1, \dots, r$, and every other entry of $\mathbf{x}$ to 0. Row $i \le r$ of $B\mathbf{x}$ is then $x_{p_i} + b_{in}x_n = 0$. This holds because the pivot 1 is the only nonzero entry of column $p_i$ and the other entries of $\mathbf{x}$ outside the pivot columns are zero. The rows below $r$ are zero. This $\mathbf{x}$ solves $B\mathbf{x} = \mathbf{0}$ with $x_n = 1$, which we have ruled out. So column $n$ of $B$ has a pivot, and in the same way column $n$ of $C$ has a pivot.

Let $s$ be the number of nonzero rows of $B' = C'$. In $B$ the pivot of column $n$ is the leading entry of a row that is zero in $B'$, and it lies directly below the pivots of $B'$, so it is in row $s + 1$. Being a pivot of a reduced echelon form, it is a 1 and the rest of column $n$ is zero. The same holds for $C$. So the last columns of $B$ and $C$ are both the column with 1 in row $s + 1$ and zeros elsewhere, and $B = C$, against our assumption.
:::

::: lean thm:rref-unique
:::

The matrix in reduced echelon form that is row-equivalent to $A$ is the reduced echelon form of $A$, written $\operatorname{rref}(A)$. The pivots of $A$ and its pivot columns are those of $\operatorname{rref}(A)$. An echelon form of $A$ has its pivots in the same places, because the upward pass that turns it into $\operatorname{rref}(A)$ scales and clears entries without moving any leading entry.

## Pivot variables and free variables

Back to @eq:free-example-rref. Its two nonzero rows are the equations

$$ x_1 + 3x_2 + 2x_4 = 1, \qquad x_3 + 3x_4 = 2. $$

Each pivot unknown, $x_1$ or $x_3$, appears in exactly one equation, because its column has a single 1. The other unknowns, $x_2$ and $x_4$, are not pinned down by anything. Choose any numbers for them, and the equations give $x_1 = 1 - 3x_2 - 2x_4$ and $x_3 = 2 - 3x_4$. Every solution arises this way. For instance $x_2 = 0$, $x_4 = 0$ gives $(1, 0, 2, 0)$, and $x_2 = 1$, $x_4 = 1$ gives $(-4, 1, -1, 1)$; you can check both in @eq:free-example.

::: definition def:free-variable (Pivot and free variables)
Let $A\mathbf{x} = \mathbf{b}$ be a linear system with $n$ unknowns. The unknown $x_j$ is a **pivot variable** if column $j$ of $A$ is a pivot column, and a **free variable** if it is not.
:::

::: lean def:free-variable
:::

In @eq:free-example the pivot variables are $x_1$ and $x_3$, and the free variables are $x_2$ and $x_4$. The pivots are those of $A$, not of $[A \mid \mathbf{b}]$; @sec:general-solution shows what a pivot in the last column of $[A \mid \mathbf{b}]$ means.

The homogeneous system $A\mathbf{x} = \mathbf{0}$ has the same pivot and free variables. Its reduced form is @eq:free-example-rref with a zero last column, so its solutions are $x_1 = -3x_2 - 2x_4$ and $x_3 = -3x_4$. Two of them are worth naming. Set one free variable to 1 and the other to 0:

$$ x_2 = 1,\ x_4 = 0: \quad \mathbf{s}_1 = \begin{bmatrix} -3 \\ 1 \\ 0 \\ 0 \end{bmatrix}, \qquad x_2 = 0,\ x_4 = 1: \quad \mathbf{s}_2 = \begin{bmatrix} -2 \\ 0 \\ -3 \\ 1 \end{bmatrix}. $$

For each free variable $x_f$, the **special solution** $\mathbf{s}_f$ is the solution of $A\mathbf{x} = \mathbf{0}$ with $x_f = 1$ and all other free variables 0. Its pivot entries are the entries of column $f$ of $\operatorname{rref}(A)$ with the sign changed, as @fig:special-solutions shows. In row $i$ of $\operatorname{rref}(A)$ the equation reads $x_{p} + (\text{entry in column } f) \cdot 1 = 0$, where $p$ is the pivot column of that row. Every solution of $A\mathbf{x} = \mathbf{0}$ above is $x_2\mathbf{s}_1 + x_4\mathbf{s}_2$; check the entries: $-3x_2 - 2x_4$, then $x_2$, then $-3x_4$, then $x_4$.

::: figure fig:special-solutions {fig=a1-special-solutions width=0.65}
Reading the special solutions from $R = \operatorname{rref}(A)$ for the matrix of @eq:free-example. Each free column gives one special solution. It has a 1 in its own place, 0 in the place of the other free variable, and in the pivot places the entries of the free column with the sign changed.
:::

::: algorithm alg:special-solutions (Special solutions)
1. compute $R = \operatorname{rref}(A)$ and its pivot columns $p_1, \dots, p_r$
2. for each column $f$ that is not a pivot column
3. | set $\mathbf{s} = \mathbf{0}$ in $\mathbb{R}^n$ and $s_f = 1$
4. | for $i = 1, \dots, r$, set $s_{p_i} = -r_{if}$
5. | output $\mathbf{s}$
:::

The Go function `SpecialSolutions` takes $R$ and its pivot columns from `RREF` and does the same. Its test multiplies $A$ by each special solution of the examples and checks that the product is $\mathbf{0}$.

```go file=examples/A1/rref/nullspace.go region=special
isPivot := make([]bool, n)
for _, p := range pivots {
    isPivot[p] = true
}
var out [][]float64
for f := 0; f < n; f++ {
    if isPivot[f] {
        continue
    }
    s := make([]float64, n)
    s[f] = 1
    for i, p := range pivots {
        s[p] = -r[i][f] // row i reads x_p + r[i][f] x_f = 0
    }
    out = append(out, s)
}
return out
```

## Rank

By @thm:rref-unique the number of pivots depends only on $A$, not on the route to $\operatorname{rref}(A)$. That number is the most used number of the subject.

::: definition def:rank (Rank)
The **rank** of a matrix $A$ is the number of pivots of its reduced echelon form.
:::

::: lean def:rank
:::

We write it $\operatorname{rank} A$. The matrix of @eq:free-example has rank 2, the matrix of the running example has rank 3, and the zero matrix has rank 0. An $m \times n$ matrix has at most one pivot in each row and at most one in each column, so its rank is at most $m$ and at most $n$. The rank counts the pivot variables, and $n$ minus the rank counts the free variables. The next theorem says that the free variables, through their special solutions, describe all solutions of the homogeneous system.

::: theorem thm:rank-nullity (Rank and special solutions)
Let $A$ be an $m \times n$ matrix of rank $r$. Then $A\mathbf{x} = \mathbf{0}$ has $n - r$ special solutions, and each solution of $A\mathbf{x} = \mathbf{0}$ is a combination of the special solutions in exactly one way.
:::

::: proof
Let $R = \operatorname{rref}(A)$. It has $r$ pivot columns, so $n - r$ columns are free, and each free column $f$ gives one special solution $\mathbf{s}_f$. By @thm:row-operations-preserve, $A\mathbf{x} = \mathbf{0}$ and $R\mathbf{x} = \mathbf{0}$ have the same solutions, so we work with $R$.

Let $\mathbf{x}$ be a solution, and set $\mathbf{y} = \mathbf{x} - \sum_f x_f \mathbf{s}_f$, the sum over the free columns $f$. By @prop:mulvec-linear, $R\mathbf{y} = R\mathbf{x} - \sum_f x_f R\mathbf{s}_f = \mathbf{0}$. For a free column $g$, entry $g$ of $\mathbf{s}_f$ is 1 when $f = g$ and 0 otherwise, so entry $g$ of $\mathbf{y}$ is $x_g - x_g = 0$. So $\mathbf{y}$ is zero at every free place. Row $i$ of $R\mathbf{y} = \mathbf{0}$, for $i \le r$, reads $y_{p_i} + \sum_f r_{if}\,y_f = 0$, where $p_i$ is the pivot column of row $i$; the free entries are zero, so $y_{p_i} = 0$. So $\mathbf{y} = \mathbf{0}$, that is, $\mathbf{x} = \sum_f x_f \mathbf{s}_f$.

For the uniqueness, suppose $\mathbf{x} = \sum_f c_f \mathbf{s}_f$ for some numbers $c_f$. Entry $g$ of the right side, for a free column $g$, is $c_g$. So $c_g = x_g$, and the numbers are forced.
:::

The proof gives more than the count: the weights of the combination are the free entries of $\mathbf{x}$ itself. In the example, the solution of $A\mathbf{x} = \mathbf{0}$ with $x_2 = 5$ and $x_4 = -1$ is $5\mathbf{s}_1 - \mathbf{s}_2 = (-15 + 2, 5, 3, -1) = (-13, 5, 3, -1)$, with no further elimination. In the language of Chapter 5, the special solutions form a basis of the solutions of $A\mathbf{x} = \mathbf{0}$, and the theorem says that this space has dimension $n - r$. That form of the statement, $\operatorname{rank} A + \dim \{\mathbf{x} : A\mathbf{x} = \mathbf{0}\} = n$, is the rank-nullity theorem of Chapter 6.

::: lean thm:rank-nullity
:::

::: pitfall pit:echelon-not-unique
An echelon form of a matrix is not unique, so two people who reduce the same matrix to echelon form can both be right and still get different matrices. Compare reduced echelon forms, or compare the pivot columns, which agree.
:::

::: pitfall pit:rank-of-what
The rank of a system's coefficient matrix $A$ and the rank of its augmented matrix $[A \mid \mathbf{b}]$ can differ. The number of free variables is $n$ minus the rank of $A$. Counting the pivots of $[A \mid \mathbf{b}]$ instead gives a wrong count whenever the last column has a pivot.
:::

::: check chk:row-reduction
1. Is $\begin{bmatrix} 1 & 2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$ in reduced echelon form? Which are its pivot columns?
2. Bring $\begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 7 \end{bmatrix}$ to reduced echelon form and give its rank.
3. Write the special solutions of $x_1 + 2x_2 - x_3 = 0$, a system of one equation in three unknowns.
4. A $3 \times 5$ matrix has rank 3. How many special solutions does $A\mathbf{x} = \mathbf{0}$ have?
:::
