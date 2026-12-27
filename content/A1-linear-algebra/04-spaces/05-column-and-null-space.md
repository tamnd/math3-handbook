---
title: Column space and null space
---

Each matrix carries two subspaces. One lives in the space of the right sides $\mathbf{b}$ and says which systems $A\mathbf{x} = \mathbf{b}$ have a solution. The other lives in the space of the unknowns $\mathbf{x}$ and says how many solutions there are. Chapter 2 met both without names. This section names them and computes them by elimination.

::: definition def:column-space (Column space)
Let $A$ be an $m \times n$ matrix with columns $\mathbf{a}_1, \dots, \mathbf{a}_n$. The **column space** of $A$ is the span of its columns,
$$ C(A) = \operatorname{span}(\mathbf{a}_1, \dots, \mathbf{a}_n), $$
a subset of $\mathbb{R}^m$.
:::

::: lean def:column-space
:::

::: definition def:null-space (Null space)
Let $A$ be an $m \times n$ matrix. The **null space** of $A$ is the set of the solutions of $A\mathbf{x} = \mathbf{0}$,
$$ N(A) = \{\, \mathbf{x} \in \mathbb{R}^n : A\mathbf{x} = \mathbf{0} \,\}, $$
a subset of $\mathbb{R}^n$.
:::

::: lean def:null-space
:::

By @eq:matrix-vector, $A\mathbf{x} = x_1\mathbf{a}_1 + \dots + x_n\mathbf{a}_n$ is the linear combination of the columns with the entries of $\mathbf{x}$ as weights. As $\mathbf{x}$ runs over $\mathbb{R}^n$, the weights run over all lists of $n$ numbers, so
$$ C(A) = \{\, A\mathbf{x} : \mathbf{x} \in \mathbb{R}^n \,\}. $$ {#eq:column-space-image}
In words, the column space is the set of all outputs of $A$. A system $A\mathbf{x} = \mathbf{b}$ has a solution exactly when $\mathbf{b}$ is one of these outputs:
$$ A\mathbf{x} = \mathbf{b} \text{ has a solution} \iff \mathbf{b} \in C(A). $$ {#eq:solvable-column-space}

::: theorem thm:null-space-subspace (Two subspaces of a matrix)
Let $A$ be an $m \times n$ matrix. The null space $N(A)$ is a subspace of $\mathbb{R}^n$, and the column space $C(A) = \{A\mathbf{x} : \mathbf{x} \in \mathbb{R}^n\}$ is a subspace of $\mathbb{R}^m$.
:::

::: proof
The null space contains $\mathbf{0}$, since $A\mathbf{0} = \mathbf{0}$, and it is closed under sums and multiples by @prop:homogeneous-closed. So it is a subspace by @thm:subspace-test. The column space is a span, so it is a subspace by @thm:span-smallest. Directly: $\mathbf{0} = A\mathbf{0}$ is in it, and $A\mathbf{x} + A\mathbf{y} = A(\mathbf{x} + \mathbf{y})$ and $c(A\mathbf{x}) = A(c\mathbf{x})$ by @prop:mulvec-linear.
:::

The two subspaces answer the two questions about a system. By @eq:solvable-column-space, $C(A)$ tells which right sides $\mathbf{b}$ give a solution. By @thm:solution-structure, if $\mathbf{x}_p$ is one solution of $A\mathbf{x} = \mathbf{b}$, then all solutions are $\mathbf{x}_p + \mathbf{x}_h$ with $\mathbf{x}_h$ in $N(A)$. So $N(A)$ tells how far a solution is from unique: the solution is unique exactly when $N(A) = \{\mathbf{0}\}$.

## Computing the two subspaces

Elimination finds both subspaces at the same time. Take again the matrix $A$ of @eq:free-example,
$$ A = \begin{bmatrix} 1 & 3 & 0 & 2 \\ 2 & 6 & 1 & 7 \\ 1 & 3 & 2 & 8 \end{bmatrix}. $$

::: example ex:four-columns (The two subspaces of a 3 by 4 matrix)
The null space is a subspace of $\mathbb{R}^4$. @sec:row-reduction found the special solutions $\mathbf{s}_1 = (-3, 1, 0, 0)$ and $\mathbf{s}_2 = (-2, 0, -3, 1)$, and by @thm:rank-nullity each solution of $A\mathbf{x} = \mathbf{0}$ is a combination of them. So
$$ N(A) = \operatorname{span}(\mathbf{s}_1, \mathbf{s}_2). $$
The column space is a subspace of $\mathbb{R}^3$. @sec:homogeneous read the special solutions as $\mathbf{a}_2 = 3\mathbf{a}_1$ and $\mathbf{a}_4 = 2\mathbf{a}_1 + 3\mathbf{a}_3$. By @eq:span-extra, used twice, we may drop $\mathbf{a}_2$ and $\mathbf{a}_4$ from the list:
$$ C(A) = \operatorname{span}(\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3, \mathbf{a}_4) = \operatorname{span}(\mathbf{a}_1, \mathbf{a}_3), \qquad \mathbf{a}_1 = (1, 2, 1), \ \mathbf{a}_3 = (0, 1, 2). $$
To find an equation for this plane, row reduce $[A \mid \mathbf{b}]$ with a general $\mathbf{b} = (b_1, b_2, b_3)$. The steps $R_2 \to R_2 - 2R_1$, $R_3 \to R_3 - R_1$ and $R_3 \to R_3 - 2R_2$ give
$$ \left[\begin{array}{rrrr|c} 1 & 3 & 0 & 2 & b_1 \\ 0 & 0 & 1 & 3 & b_2 - 2b_1 \\ 0 & 0 & 0 & 0 & 3b_1 - 2b_2 + b_3 \end{array}\right]. $$
The last row reads $0 = 3b_1 - 2b_2 + b_3$. So $\mathbf{b}$ is in $C(A)$ exactly when $3b_1 - 2b_2 + b_3 = 0$. The vector $(1, 4, 5)$ passes, with $3 - 8 + 5 = 0$, and $(1, 4, 6)$ fails, with $3 - 8 + 6 = 1$. These are the two right sides of @sec:general-solution.
:::

The example gives two descriptions of each subspace. The null space is a set of solutions of equations, and the special solutions span it. The column space is a span, and the zero rows of the eliminated $[A \mid \mathbf{b}]$ give equations for it. Chapter 5 shows that the special solutions and the pivot columns are the shortest possible spanning lists. To decide whether one given $\mathbf{b}$ is in $C(A)$, there is no need to carry a general $\mathbf{b}$ through elimination.

::: algorithm alg:column-space-test (Membership in the column space)
1. form the augmented matrix $[A \mid \mathbf{b}]$ with $n + 1$ columns
2. compute $R = \operatorname{rref}([A \mid \mathbf{b}])$ and its pivot columns $p_1, \dots, p_r$ by @alg:gauss-jordan
3. if column $n + 1$ is a pivot column
4. | return "$\mathbf{b}$ is not in $C(A)$"
5. set $\mathbf{x} = \mathbf{0}$ in $\mathbb{R}^n$
6. for $i = 1, \dots, r$, set $x_{p_i} = r_{i, n+1}$
7. return "$\mathbf{b}$ is in $C(A)$" and $\mathbf{x}$
:::

A pivot in the last column is a row $0 = 1$, as in @cor:consistency. Otherwise steps 5 and 6 give the solution with all free variables 0, and $A\mathbf{x} = \mathbf{b}$ writes $\mathbf{b}$ as a combination of the columns with the weights $x_1, \dots, x_n$. The Go function `InColumnSpace` does the same with the function `RREF` of @sec:row-reduction. A tolerance decides which entries count as 0, as in Chapter 2. Its test runs the matrix of @ex:four-columns with both right sides.

```go file=examples/A1/rref/colspace.go region=member
aug := make(Matrix, m) // the m by (n+1) matrix [a | b]
for i := range a {
    aug[i] = append(append([]float64(nil), a[i]...), b[i])
}
r, pivots := RREF(aug, tol)
if len(pivots) > 0 && pivots[len(pivots)-1] == n {
    return false, nil // a pivot in the last column: 0 = 1
}
x := make([]float64, n) // free variables 0
for i, p := range pivots {
    x[p] = r[i][n] // row i reads x_p + (free terms) = r[i][n]
}
return true, x
```

@fig:column-space shows a column space that is a plane in $\mathbb{R}^3$. The matrix has the two columns $\mathbf{a}_1 = (1, 1, 0)$ and $\mathbf{a}_2 = (0, 1, 1)$, and the plane they span is $x - y + z = 0$. The vector $\mathbf{b} = (1, 2, 1)$ is $\mathbf{a}_1 + \mathbf{a}_2$, so $A\mathbf{x} = \mathbf{b}$ has the solution $\mathbf{x} = (1, 1)$. The vector $\mathbf{c} = (1, 0, 0)$ has $1 - 0 + 0 = 1$, so it is off the plane and $A\mathbf{x} = \mathbf{c}$ has no solution. Chapter 11 finds the $\mathbf{x}$ that comes closest.

::: figure fig:column-space {fig=a1-column-space width=0.7}
The column space of $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix}$ is the plane $x - y + z = 0$ spanned by its columns. The point $\mathbf{b} = \mathbf{a}_1 + \mathbf{a}_2$ lies in it. The point $\mathbf{c}$, the hollow dot, lies above it, and the dashed segment joins $\mathbf{c}$ to the closest point of the plane.
:::

## The null space and the rows

The null space has a picture of its own. The entry $i$ of $A\mathbf{x}$ is the dot product of row $i$ of $A$ with $\mathbf{x}$. So $A\mathbf{x} = \mathbf{0}$ says that $\mathbf{x}$ is orthogonal (@def:orthogonal) to each row of $A$:
$$ N(A) = \{\, \mathbf{x} \in \mathbb{R}^n : \mathbf{x} \text{ is orthogonal to each row of } A \,\}. $$
For the $1 \times 3$ matrix $A = \begin{bmatrix} 1 & 2 & -1 \end{bmatrix}$ the null space is the plane $x + 2y - z = 0$ of @fig:null-plane, and the row $\mathbf{r} = (1, 2, -1)$ is a normal vector of the plane. @fig:null-space-plane draws the plane with the row standing on it.

::: figure fig:null-space-plane {fig=a1-null-space-plane width=0.6}
The null space of $A = \begin{bmatrix} 1 & 2 & -1 \end{bmatrix}$ is the plane through the origin orthogonal to the row $\mathbf{r} = (1, 2, -1)$. The special solutions $\mathbf{s}_1 = (-2, 1, 0)$ and $\mathbf{s}_2 = (1, 0, 1)$ span it.
:::

::: example ex:rank-one-spaces (A matrix of rank one)
Let $A = \begin{bmatrix} 1 & 2 & -1 \\ 2 & 4 & -2 \end{bmatrix}$. Its second row is twice the first, so a vector orthogonal to the first row is orthogonal to the second, and $N(A)$ is the same plane $x + 2y - z = 0$ as above. The columns $(1, 2)$, $(2, 4)$ and $(-1, -2)$ are all multiples of $(1, 2)$, so $C(A)$ is the line through $(1, 2)$ in $\mathbb{R}^2$. The null space is a plane in $\mathbb{R}^3$ and the column space is a line in $\mathbb{R}^2$. The two subspaces live in different spaces, and here they have different sizes.
:::

::: pitfall pit:row-ops-column-space
Row operations do not change the null space, but they change the column space. By @thm:row-operations-preserve, $A$ and $\operatorname{rref}(A)$ have the same solutions of $A\mathbf{x} = \mathbf{0}$, so $N(A) = N(\operatorname{rref}(A))$. The column spaces differ in general. For $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$, the matrix of @fig:singular-collapse, the step $R_2 \to R_2 - 2R_1$ gives $R = \begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix}$. Here $C(A)$ is the line through $(1, 2)$ and $C(R)$ is the line through $(1, 0)$. The pivot columns of $R$ tell which columns of $A$ span $C(A)$, but the columns of $R$ are not in $C(A)$ in general.
:::

The Lean library of this book defines $C(A)$ as the Mathlib span of the columns of `A`, and $N(A)$ as the set of the `x` with `A *ᵥ x = 0`. It proves @eq:column-space-image and @eq:solvable-column-space as untagged theorems, and the tied theorem below.

::: lean thm:null-space-subspace
:::

::: check chk:column-null
1. Find $N(A)$ and $C(A)$ for $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$. Draw both in the plane.
2. For an invertible $n \times n$ matrix $A$, what are $N(A)$ and $C(A)$?
3. Is $(2, 3, 4)$ in the column space of the matrix of @fig:column-space? Use the equation of the plane.
:::
