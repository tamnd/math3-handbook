---
title: Totally unimodular matrices
---

In @ex:tuni-by-hand the corner was whole because the determinant was $-1$. The rule of Cramer explains it: for a system $Bz = d$ with integer data, each entry of the solution is an integer divided by $\det B$ (@cor:cramer). If $\det B = \pm 1$, all entries are integers. Which rows hold with equality in the best corner depends on the costs. So we ask for more: *every* square submatrix must behave well.

## The definition

::: definition def:tuni-tu (Totally unimodular matrix)
A **totally unimodular matrix** is a matrix for which the determinant of each square submatrix is $0$, $1$ or $-1$.
:::

A square submatrix is given by some rows and as many columns, which need not be next to each other. The submatrices with one row are the entries. So all entries of a totally unimodular matrix are $0$, $1$ or $-1$. In other books, an integer matrix is called *unimodular* if it is square with determinant $\pm 1$. That is a condition on one determinant only.

::: figure fig:tuni-minors {fig=c7-tuni-minors width=0.95}
Three submatrices of the same matrix. On the left, the rows and columns 1, 2, 3 have the determinant $-2$, so the matrix is not totally unimodular. In the middle and on the right there are submatrices with the determinants $1$ and $0$.
:::

::: example ex:tuni-triangle-matrix (The triangle)
Let a triangle have the vertices 1, 2, 3 and the edges 12, 13, 23. The matrix with a row for each vertex and a column for each edge is
$$ B = \begin{pmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix}, \qquad \det B = 1 \cdot (0 - 1) - 1 \cdot (1 - 0) + 0 = -2 . $$
All entries are 0 or 1, and all submatrices with two rows have determinants $0, 1, -1$. The whole matrix is the smallest obstacle. It is the submatrix on the left of @fig:tuni-minors. The equations $Bz = (1, 1, 1)$ have the solution $(\frac12, \frac12, \frac12)$.
:::

A test by the definition is a loop over all square submatrices:

```go file=examples/C7/integer/matrix.go region=determinants
for k := 1; k <= min(m, n); k++ {
    for r := uint(1); r < 1<<m; r++ {
        for c := uint(1); c < 1<<n; c++ {
            if bits.OnesCount(r) != k || bits.OnesCount(c) != k {
                continue
            }
            if d := Det(Submatrix(a, members(r), members(c))); d < -1 || d > 1 {
                return false, members(r), members(c)
            }
        }
    }
}
return true, nil, nil
```

An $m \times n$ matrix with $m \le n$ can have more than $2^m$ of them, so this is only for small matrices. For the same reason we want rules that make new totally unimodular matrices from known ones.

::: lemma lem:tuni-operations (Operations that keep the property) {lean="none: Mathlib has these facts as Matrix.IsTotallyUnimodular.transpose, .submatrix, .reindex and Matrix.fromRows_one_isTotallyUnimodular_iff"}
Let $A$ be totally unimodular. Then each of the following matrices is totally unimodular too:

1. the transpose of $A$, and $A$ after a permutation of its rows or its columns;
2. $A$ after a row or a column is deleted, or repeated, or multiplied by $-1$;
3. $A$ with a new row or column that is 0, or that has a single entry $1$ or $-1$ and otherwise zeros.
:::

::: proof
Let $C$ be a square submatrix of the new matrix. We compare it with a submatrix of $A$.

*Part 1.* The transpose of a square matrix has the same determinant, and a permutation of rows or columns changes at most the sign.

*Part 2.* If we delete a row, $C$ is a submatrix of $A$. If $C$ contains two copies of a row, then $\det C = 0$. If it contains one copy, it is, up to the order of the rows, a submatrix of $A$. The factor $-1$ changes at most the sign of $\det C$. Columns are the same by part 1.

*Part 3.* If $C$ does not meet the new row, it is a submatrix of $A$. If it meets the new row in zeros only, then $\det C = 0$. Otherwise $C$ contains the entry $\pm 1$ of this row. We expand along the row (@prop:cofactor-expansion): $\det C$ is $\pm \det C'$, where $C'$ is a submatrix of $A$, or $\pm 1$ if $C$ has only one row. For columns use part 1.
:::

So if $A$ is totally unimodular, then so are $(A, I)$, the matrix $\binom{A}{-I}$ and the matrix $\binom{A}{-A}$. For the last one we repeat all rows and multiply the copies by $-1$. These stacks are what linear programs need: signs of the unknowns, bounds and equations are more rows.

## All corners are whole

::: lemma lem:tuni-integral (Totally unimodular systems) {lean="none: Mathlib has no faces of a system of inequalities"}
Let $M$ be a totally unimodular $m \times n$ matrix and $d \in \mathbb{Z}^m$. Then the polyhedron $\{x \in \mathbb{R}^n : Mx \le d\}$ is integral.
:::

::: proof
Let $F$ be a minimal face. By @thm:pldy-faces there is a set $I$ of rows with $F = \{x : M_I x = d_I\}$. We must find an integer point in $F$. Let $r$ be the rank of $M_I$. If $r = 0$, then $M_I$ has only zero rows, or $I$ is empty. Since $F$ is not empty, all entries of $d_I$ are 0, and $x = 0$ is in $F$.

Let $r \ge 1$. Choose $r$ linearly independent rows $R \subseteq I$. The other equations of $M_I x = d_I$ follow from the equations of $R$, because $F$ is not empty. The matrix $M_R$ has rank $r$, so it has $r$ linearly independent columns $J$. Let $B$ be the square submatrix with the rows $R$ and the columns $J$. Then $\det B \neq 0$, so $\det B = \pm 1$. By @cor:cramer the system $Bz = d_R$ has a solution $z$ with integer entries, since the numerators are determinants of integer matrices. Put $x_j = z_j$ for $j \in J$ and $x_j = 0$ otherwise. Then $M_R x = d_R$, so $x$ is an integer point of $F$.
:::

The proof needs no corners. It also works for the polyhedron $x_1 + x_2 \le 1$ in the plane, whose only minimal face is a line.

The converse is false for a single right side: a polyhedron can be integral by luck. But if the system is integral for *all* integer right sides, the matrix must be totally unimodular. This is the theorem of Hoffman and Kruskal [@hoffmankruskal1956].

::: theorem thm:tuni-hoffman-kruskal (Hoffman and Kruskal) {lean="none: Mathlib has the definition of totally unimodular, but no polyhedra of a system of inequalities"}
Let $A$ be an integer $m \times n$ matrix. Then $A$ is totally unimodular if and only if the polyhedron $\{x \in \mathbb{R}^n : Ax \le b, \ x \ge 0\}$ is integral for each $b \in \mathbb{Z}^m$.
:::

::: proof
Let $A$ be totally unimodular. The polyhedron has the system $Mx \le d$ with $M = \binom{A}{-I}$ and $d = \binom{b}{0}$. The matrix $M$ is totally unimodular by @lem:tuni-operations. So the polyhedron is integral by @lem:tuni-integral.

Now let $A$ not be totally unimodular. We look for a right side with a corner that is not whole. There is a square submatrix $B$ with the rows $R$ and the columns $J$ and with $\lvert \det B \rvert \ge 2$. Let $k$ be its number of rows. If $B^{-1}$ had only integer entries, then $\det B \cdot \det B^{-1} = 1$ would be a product of two integers, and $\det B$ would be $\pm 1$. So some column $B^{-1}e_i$ is not whole. Choose an integer $t \ge 0$ that is so large that
$$ z = B^{-1}e_i + (t, t, \dots, t) $$
has no negative entry. The vector $z$ is not whole, but $Bz = e_i + B(t, \dots, t)$ is.

Define $\bar x$ by $\bar x_j = z_j$ for $j \in J$ and $\bar x_j = 0$ for the other columns. Define $b$ by $b_l = a_l \bar x$ for the rows $l \in R$ and $b_l = \lceil a_l \bar x \rceil$ for the other rows. For $l \in R$ the number $a_l \bar x$ is an entry of $Bz$. So $b$ is an integer vector, and $\bar x$ is a point of $P = \{x : Ax \le b, \ x \ge 0\}$.

The point $\bar x$ is a corner. It satisfies with equality the $k$ rows $a_l x \le b_l$ with $l \in R$ and the $n - k$ rows $x_j \ge 0$ with $j \notin J$. These $n$ rows are linearly independent: if $a_l x = 0$ for $l \in R$ and $x_j = 0$ for $j \notin J$, then $B x_J = 0$ and so $x = 0$. By @prop:cvxs-extreme-active the point $\bar x$ is a corner. By @thm:pldy-faces the set $\{\bar x\}$ is a minimal face. It contains no integer point, so $P$ is not integral.
:::

::: example ex:tuni-bad-side (The proof for the triangle)
Let $A = B$ be the matrix of @ex:tuni-triangle-matrix. The first column of $B^{-1}$ is $(\frac12, \frac12, -\frac12)$, as you can check by a product. With $t = 1$ we get $z = (\frac32, \frac32, \frac12)$, and $b = Bz = (3, 2, 2)$. So the program with the conditions $x_1 + x_2 \le 3$, $x_1 + x_3 \le 2$, $x_2 + x_3 \le 2$ and $x \ge 0$ has the corner $(\frac32, \frac32, \frac12)$. Half of the sum of the three rows gives $x_1 + x_2 + x_3 \le \frac72$. This is the value of the corner, and whole points reach only 3.
:::

## Whole answers in both programs

The costs do not occur in the theorem. The next corollary is the form that we use most often.

::: corollary cor:tuni-both-integer (Integer solutions on both sides) {lean="none: needs the duality theorem and the faces of a polyhedron"}
Let $A$ be totally unimodular, and let the program
$$ \max cx \quad \text{subject to} \quad Ax \le b, \quad x \ge 0 $$ {#eq:tuni-primal}
have a finite optimum. If $b$ has integer entries, then the program has an optimal solution with integer entries. If $c$ has integer entries, then its dual program $\min yb$ subject to $yA \ge c$, $y \ge 0$ has an optimal solution with integer entries. The same holds if some rows are equations or have $\ge$, if some unknowns are free, and if there are bounds $l_j \le x_j \le u_j$. The bounds belong to the right side, so they must be integers for the first claim.
:::

::: proof
Rewrite the first program as $\max cx$ subject to $Mx \le d$: a row with $\ge$ is multiplied by $-1$, an equation gives two rows $a_i$ and $-a_i$, and the sign of an unknown or a bound gives a row $\pm e_j$. By @lem:tuni-operations the matrix $M$ is totally unimodular, and $d$ is an integer vector if $b$ and the bounds are. The optimal points contain a minimal face (@cor:pldy-optimal-face), and it contains an integer point by @lem:tuni-integral. This is the claim for the primal program.

By @prop:pldy-duality the dual program has a finite optimum too. Its rows are the columns of $A$, its right side is $c$, and it has conditions of the same kinds. If there are bounds, it has more unknowns, one for each bound, and their columns are $\pm e_j$. So its matrix is the transpose of a matrix that is totally unimodular, and the first part of the proof applies to it.
:::

So for these matrices the best whole point is as good as the best point, and the good characterization of @prop:gopt-lp-certificate holds with whole certificates on both sides. This is how the min-max theorems of Section 7.5 arise.

::: pitfall pit:tuni-right-side (The right side must be whole)
A totally unimodular matrix does not help if $b$ is not an integer vector. The program $\max x$ with $x \le \frac12$ has the matrix $(1)$. In the same way, one extra row, such as a limit on the total pay, usually destroys the property.
:::

How do we see that a matrix is totally unimodular without all its determinants? The next two sections give two answers: a coloring of the rows, and a tree behind the matrix.

::: check chk:tuni-unimodular
1. Is the matrix $\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}$ totally unimodular? Is $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$?
2. Find $b \in \mathbb{Z}^2$ such that $\{x \ge 0 : x_1 + x_2 \le b_1, \ -x_1 + x_2 \le b_2\}$ has a corner that is not whole.
3. Let $A$ be totally unimodular. Why is the polyhedron $\{x : Ax = b, \ 0 \le x \le u\}$ integral for all integer vectors $b$ and $u$?
4. Where does the proof of @lem:tuni-integral use that $d$ is an integer vector?
:::
