---
title: Marks and the two Coxeter numbers
---

Each affine matrix has a positive vector in its kernel, and the figures of @sec:gcmx-classification print it. This section names these numbers and their sums, and shows where the untwisted diagrams come from: the highest root of a finite root system.

## Marks

Let $A$ be an indecomposable matrix of affine type, with the indices $0, 1, \dots, \ell$. By @def:gcmx-types, the kernel of $A$ is a line that contains a vector $\delta > 0$. The matrix $A$ has integer entries and rank $\ell$, so its kernel is spanned by a vector with integer entries. Divide it by the greatest common divisor of its entries, and change its sign if needed. Then exactly one vector of the line has positive integer entries with greatest common divisor $1$.

::: definition def:gcmx-marks (Marks and the Coxeter numbers) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $A$ be an indecomposable matrix of affine type with the indices $0, \dots, \ell$.

1. The *marks* $a_0, \dots, a_\ell$ are the positive integers with greatest common divisor $1$ such that $\sum_j a_{ij} a_j = 0$ for each $i$.
2. The *comarks* $a_0^\vee, \dots, a_\ell^\vee$ are the marks of $A^T$, which is of affine type by @thm:gcmx-trichotomy.
3. The *Coxeter number* of $A$ is $h = a_0 + \dots + a_\ell$, and the **dual Coxeter number** is $h^\vee = a_0^\vee + \dots + a_\ell^\vee$.

Together, these numbers are the **marks and comarks** of $A$.
:::

The letter $a_i$ with one index is a mark, and $a_{ij}$ with two indices is an entry; [@kac1990, Chapter 6] uses the same letters. The comarks come from the marks when $A$ is symmetrizable. Let $A = DB$ with $D$ positive and $B$ symmetric, as in @def:gcmx-symmetrizable. Then $A^T = BD$, so $A^T u = 0$ exactly when $Du$ is in the kernel of $B$, which is the kernel of $A$ (@thm:gcmx-form). So $Du$ is a multiple of $\delta$, and

$$ a_i^\vee \text{ is proportional to } a_i / d_i . $$ {#eq:gcmx-comarks}

For $P_3 = A_2^{(2)}$ we found $d = (1, \frac{1}{4})$ and $\delta = (2, 1)$ in @sec:gcmx-forms. So @eq:gcmx-comarks gives the vector $(2, 4)$, the comarks are $(1, 2)$, $h = 3$ and $h^\vee = 3$.

## The highest root

For the untwisted diagrams, the marks are the coefficients of a highest root (@def:dynk-highest-root). By @thm:gcmx-classification, the diagram of a matrix $A$ of finite type is in the finite list. By @thm:dynk-root-systems and $A = C^T$, it is the diagram of a root system, with the inner product $(\alpha_j, \alpha_k) = \frac{1}{2} a_{jk} (\alpha_j, \alpha_j)$.

::: proposition prop:gcmx-highest-root (Untwisted diagrams from the highest root) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $A$ be the matrix of size $\ell$ of a diagram $X$ of the finite list, and let $\theta = \theta_1 \alpha_1 + \dots + \theta_\ell \alpha_\ell$ be the highest root of its root system. Let $\hat A$ be the matrix with the indices $0, \dots, \ell$, with $\hat a_{jk} = a_{jk}$ for $j, k \ge 1$, $\hat a_{00} = 2$, and

$$ \hat a_{j0} = -\langle \alpha_j^\vee, \theta \rangle = -\sum_{k} a_{jk} \theta_k , \qquad \hat a_{0j} = -\frac{2 (\theta, \alpha_j)}{(\theta, \theta)} \qquad (j \ge 1) . $$ {#eq:gcmx-extend}

1. $\hat A$ is the matrix of the diagram $X^{(1)}$ of @fig:gcmx-untwisted.
2. The marks of $\hat A$ are $a_0 = 1$ and $a_j = \theta_j$ for $j \ge 1$.
3. The Coxeter number of $\hat A$ is $h = 1 + \operatorname{ht} \theta$. It equals the Coxeter number of the root system of type $X$.
:::

::: proof
Write $c_j = \sum_k a_{jk} \theta_k$, so that $c = A\theta$. Since $(\theta, \alpha_j) = \frac{1}{2} (\alpha_j, \alpha_j) c_j$, we get

$$ (\theta, \theta) = \sum_j \theta_j (\theta, \alpha_j) = \frac{1}{2} \sum_j \theta_j (\alpha_j, \alpha_j) c_j , \qquad \hat a_{0j} = -\frac{(\alpha_j, \alpha_j) \, c_j}{(\theta, \theta)} . $$

The coefficients of $\theta$ are in the table of A9 after @prop:dynk-highest, in our numbering. We compute $c = A\theta$ from them.

| $X$ | $\theta$ | $c = A\theta$ |
| --- | --- | --- |
| $A_1$ | $1$ | $2$ |
| $A_\ell$, $\ell \ge 2$ | $1, 1, \dots, 1$ | $1, 0, \dots, 0, 1$ |
| $B_\ell$, $\ell \ge 3$ | $1, 2, \dots, 2$ | $0, 1, 0, \dots, 0$ |
| $C_\ell$, $\ell \ge 2$ | $2, \dots, 2, 1$ | $2, 0, \dots, 0$ |
| $D_\ell$ | $1, 2, \dots, 2, 1, 1$ | $0, 1, 0, \dots, 0$ |
| $E_6$ | $1, 2, 2, 3, 2, 1$ | $0, 1, 0, 0, 0, 0$ |
| $E_7$ | $2, 2, 3, 4, 3, 2, 1$ | $1, 0, \dots, 0$ |
| $E_8$ | $2, 3, 4, 6, 5, 4, 3, 2$ | $0, \dots, 0, 1$ |
| $F_4$ | $2, 3, 4, 2$ | $1, 0, 0, 0$ |
| $G_2$ | $3, 2$ | $0, 1$ |

Here $C_2$ means $B_2$ with its two vertices exchanged.

So vertex $0$ is joined exactly to the vertices $j$ with $c_j \ne 0$.

- For $A_1$, $(\theta, \theta) = (\alpha_1, \alpha_1)$ and $\hat a_{01} = \hat a_{10} = -2$, so $\hat A = P_2$.
- For $A_\ell$ with $\ell \ge 2$, all roots have the same length, $(\theta, \theta) = (\alpha_1, \alpha_1)$, and vertex $0$ is joined to $1$ and to $\ell$ by single edges.
- For $C_\ell$, only $c_1 = 2$ is not $0$, and $\theta_1 = 2$. So $(\theta, \theta) = 2 (\alpha_1, \alpha_1)$, $\hat a_{10} = -2$ and $\hat a_{01} = -1$: a double edge with the arrow at $1$.
- In the other rows, exactly one $c_j$ is not $0$, with $c_j = 1$ and $\theta_j = 2$. So $(\theta, \theta) = (\alpha_j, \alpha_j)$ and $\hat a_{0j} = \hat a_{j0} = -1$.

Compare with @sec:gcmx-classification. In $B_\ell$ and $D_\ell$, vertex $0$ is joined to $2$; in $C_\ell$, both arrows point inward; in $F_4$ and $G_2$, vertex $0$ is joined to the end with the long root. In $E_6$, $E_7$ and $E_8$, vertex $0$ is joined to the end of an arm, and the arms become $3, 3, 3$, then $2, 4, 4$, then $2, 3, 6$. This proves part 1.

For part 2, row $j \ge 1$ of $\hat A (1, \theta_1, \dots, \theta_\ell)$ is $\hat a_{j0} + c_j = 0$. Row $0$ is $2 - 2(\theta, \sum_j \theta_j \alpha_j)/(\theta, \theta) = 0$. The vector has integer entries and $a_0 = 1$, so its entries have greatest common divisor $1$.

For part 3, $h = 1 + \sum_j \theta_j = 1 + \operatorname{ht} \theta$. The heights in the table of A9 are $\ell$, $2\ell - 1$, $2\ell - 1$, $2\ell - 3$, $11$, $17$, $29$, $11$ and $5$. Adding $1$ gives the Coxeter numbers of @prop:wgrp-coxeter-table.
:::

The function `Untwisted` of our programs builds $\hat A$ by @eq:gcmx-extend, with the inner products from the symmetrization of @sec:gcmx-symmetrizable.

## The table

The table lists the marks and comarks in the order of the vertices $0, 1, \dots, \ell$, with the numbering of @sec:gcmx-classification. For the families, the dots stand for entries equal to the entries next to them. The comarks of $A$ are the marks of $A^T$, so @eq:gcmx-transposes pairs the rows.

| Type | marks | comarks | $h$ | $h^\vee$ |
| --- | --- | --- | --- | --- |
| $A_\ell^{(1)}$ | $1, 1, \dots, 1$ | $1, 1, \dots, 1$ | $\ell + 1$ | $\ell + 1$ |
| $B_\ell^{(1)}$ | $1, 1, 2, \dots, 2$ | $1, 1, 2, \dots, 2, 1$ | $2\ell$ | $2\ell - 1$ |
| $C_\ell^{(1)}$ | $1, 2, \dots, 2, 1$ | $1, 1, \dots, 1$ | $2\ell$ | $\ell + 1$ |
| $D_\ell^{(1)}$ | $1, 1, 2, \dots, 2, 1, 1$ | the marks | $2\ell - 2$ | $2\ell - 2$ |
| $E_6^{(1)}$ | $1, 1, 2, 2, 3, 2, 1$ | the marks | $12$ | $12$ |
| $E_7^{(1)}$ | $1, 2, 2, 3, 4, 3, 2, 1$ | the marks | $18$ | $18$ |
| $E_8^{(1)}$ | $1, 2, 3, 4, 6, 5, 4, 3, 2$ | the marks | $30$ | $30$ |
| $F_4^{(1)}$ | $1, 2, 3, 4, 2$ | $1, 2, 3, 2, 1$ | $12$ | $9$ |
| $G_2^{(1)}$ | $1, 3, 2$ | $1, 1, 2$ | $6$ | $4$ |
| $A_2^{(2)}$ | $2, 1$ | $1, 2$ | $3$ | $3$ |
| $A_{2\ell}^{(2)}$ | $2, \dots, 2, 1$ | $1, 2, \dots, 2$ | $2\ell + 1$ | $2\ell + 1$ |
| $A_{2\ell-1}^{(2)}$ | $1, 1, 2, \dots, 2, 1$ | $1, 1, 2, \dots, 2$ | $2\ell - 1$ | $2\ell$ |
| $D_{\ell+1}^{(2)}$ | $1, 1, \dots, 1$ | $1, 2, \dots, 2, 1$ | $\ell + 1$ | $2\ell$ |
| $E_6^{(2)}$ | $1, 2, 3, 2, 1$ | $1, 2, 3, 4, 2$ | $9$ | $12$ |
| $D_4^{(3)}$ | $1, 2, 1$ | $1, 2, 3$ | $4$ | $6$ |

In each row $a_0^\vee = 1$, and $a_0 = 1$ except for $A_2^{(2)}$ and $A_{2\ell}^{(2)}$, where $a_0 = 2$. `TestMarks` computes the kernels of all diagrams of the lists with at most $9$ vertices and compares them with the table.

```go file=examples/A20/cartan/cartan.go region=marks
marks, ok1 := Kernel(a)
comarks, ok2 := Kernel(Transpose(a))
```

::: example ex:gcmx-e8-marks (The marks of $E_8^{(1)}$ by the harmonic rule)
In $E_8^{(1)}$, vertex $0$ ends the long arm $0, 8, 7, 6, 5, 4$; the arm $4, 3, 1$ and the vertex $2$ meet it at $4$. Start with $a_0 = 1$ and apply @eq:gcmx-harmonic along the arm. At $0$: $2 \cdot 1 = a_8$, so $a_8 = 2$. At $8$: $4 = 1 + a_7$, so $a_7 = 3$. In the same way $a_6 = 4$, $a_5 = 5$ and $a_4 = 6$. At the leaf $2$: $2a_2 = a_4 = 6$, so $a_2 = 3$. At $4$: $12 = a_5 + a_3 + a_2 = 5 + a_3 + 3$, so $a_3 = 4$. At $3$: $8 = a_4 + a_1 = 6 + a_1$, so $a_1 = 2$. The rule at $1$, $2 \cdot 2 = a_3$, checks the result. So $h = 30$, and $a_1, \dots, a_8$ are the coefficients of the highest root of $E_8$, as @prop:gcmx-highest-root says.
:::

::: check chk:gcmx-marks

1. Compute the marks and comarks of $C_2^{(1)} = \begin{pmatrix} 2 & -1 & 0 \\ -2 & 2 & -2 \\ 0 & -1 & 2 \end{pmatrix}$, and $h$ and $h^\vee$.
2. Use @eq:gcmx-extend to build $\hat A$ from $G_2 = \begin{pmatrix} 2 & -3 \\ -1 & 2 \end{pmatrix}$ and $\theta = 3\alpha_1 + 2\alpha_2$.
3. Check that $h^\vee$ is the sum of the marks of $A^T$ in the rows $B_\ell^{(1)}$ and $A_{2\ell-1}^{(2)}$ of the table.
:::
