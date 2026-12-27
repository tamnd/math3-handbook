---
title: Componentwise conditioning
---

Multiply the first equation of a system $Ax = b$ by $10^{10}$. The solution does not change, and no sensible method treats the new system worse than the old one. Yet $\kappa_\infty$ can grow by a factor near $10^{10}$, as @fig:cond-scaling shows. The normwise condition number measures changes of $A$ by one number $\lVert \Delta A \rVert$, and a change that is small next to the large first row can be large next to the other rows. Rounding does not make such changes. It changes each entry by a small relative amount: the stored $a_{ij}$ is $a_{ij}(1 + \delta_{ij})$ with $|\delta_{ij}| \le u$. This section measures the condition of $Ax = b$ for changes of this kind.

## Inequalities between matrices

For a matrix $M$ we write $|M|$ for the matrix of the moduli $|m_{ij}|$, as for vectors, and $M \le N$ when $m_{ij} \le n_{ij}$ for all $i$ and $j$. Then $|M + N| \le |M| + |N|$ and $|MN| \le |M| \, |N|$, by the triangle inequality for each entry. If $M \ge 0$ and $|x| \le |y|$, then $M|x| \le M|y|$. The $\infty$-norm is absolute and monotone (@prop:cond-absolute-monotone), so $|x| \le |y|$ gives $\lVert x \rVert_\infty \le \lVert y \rVert_\infty$, and $\lVert\, |M| \,\rVert_\infty = \lVert M \rVert_\infty$. For $M \ge 0$, moreover, $\lVert M \rVert_\infty = \lVert Me \rVert_\infty$, where $e = (1, \dots, 1)$, since $Me$ is the vector of the row sums.

## Skeel's condition number

Let $Ax = b$ and $(A + \Delta A)(x + \Delta x) = b + \Delta b$ with
$$ |\Delta A| \le \varepsilon |A| , \qquad |\Delta b| \le \varepsilon |b| . $$ {#eq:cond-componentwise-change}
As in the proof of @thm:cond-perturbation, $\Delta x = A^{-1}(\Delta b - \Delta A \, x - \Delta A \, \Delta x)$. Now we take moduli entry by entry instead of norms. Since $|b| = |Ax| \le |A| \, |x|$,
$$ |\Delta x| \le \varepsilon |A^{-1}| \big( |A| \, |x| + |A| \, |x| + |A| \, |\Delta x| \big) = \varepsilon \big( 2 |A^{-1}| \, |A| \, |x| + |A^{-1}| \, |A| \, |\Delta x| \big) . $$
Take the $\infty$-norm. This suggests two condition numbers.

::: definition def:cond-skeel (Componentwise condition numbers)
Let $A$ be invertible and $x \ne 0$. The **componentwise condition number** of $Ax = b$ at $x$ is
$$ \operatorname{cond}(A, x) = \frac{\lVert\, |A^{-1}| \, |A| \, |x| \,\rVert_\infty}{\lVert x \rVert_\infty} , $$ {#eq:cond-componentwise}
and **Skeel's condition number** of $A$ is
$$ \operatorname{cond}(A) = \lVert\, |A^{-1}| \, |A| \,\rVert_\infty . $$ {#eq:cond-skeel}
:::

::: lean def:cond-skeel
:::

With these numbers the inequality above gives $\lVert \Delta x \rVert_\infty \le \varepsilon ( 2 \operatorname{cond}(A, x) \lVert x \rVert_\infty + \operatorname{cond}(A) \lVert \Delta x \rVert_\infty )$, so for $\varepsilon \operatorname{cond}(A) < 1$
$$ \frac{\lVert \Delta x \rVert_\infty}{\lVert x \rVert_\infty} \le \frac{2 \varepsilon \operatorname{cond}(A, x)}{1 - \varepsilon \operatorname{cond}(A)} . $$ {#eq:cond-componentwise-bound}
This is the analogue of @eq:cond-perturbation for the changes @eq:cond-componentwise-change, and it is sharp up to the factor 2 [@higham2002, Section 7.2].

The three numbers are ordered:
$$ \operatorname{cond}(A, x) \le \operatorname{cond}(A) \le \kappa_\infty(A) . $$ {#eq:cond-order}
The first inequality holds because $|A^{-1}| \, |A| \, |x| \le \lVert x \rVert_\infty |A^{-1}| \, |A| \, e$, with equality for $x = e$. So $\operatorname{cond}(A)$ is the largest value of $\operatorname{cond}(A, x)$. The second holds because $\lVert\, |A^{-1}| \, |A| \,\rVert_\infty \le \lVert\, |A^{-1}| \,\rVert_\infty \lVert\, |A| \,\rVert_\infty = \lVert A^{-1} \rVert_\infty \lVert A \rVert_\infty$.

Example: for $A$ with the rows $(1, 2)$ and $(3, 4)$,
$$ |A^{-1}| \, |A| = \begin{bmatrix} 2 & 1 \\ 1.5 & 0.5 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} = \begin{bmatrix} 5 & 8 \\ 3 & 5 \end{bmatrix} , $$
so $\operatorname{cond}(A) = 13$, while $\kappa_\infty(A) = 21$. The test `TestSkeelAndScaling` checks this value.

The main property of $\operatorname{cond}(A)$ is that a scaling of the rows does not change it. Let $D$ be an invertible diagonal matrix. Then $|(DA)^{-1}| = |A^{-1}| \, |D^{-1}|$ and $|DA| = |D| \, |A|$, because a diagonal factor only multiplies rows or columns. Since $|D^{-1}| \, |D| = I$,
$$ \operatorname{cond}(DA) = \lVert\, |A^{-1}| \, |D^{-1}| \, |D| \, |A| \,\rVert_\infty = \operatorname{cond}(A) . $$ {#eq:cond-row-scaling}
The changes @eq:cond-componentwise-change do not see the scaling either: if $|\Delta A| \le \varepsilon |A|$, then $|D \Delta A| \le \varepsilon |DA|$. The scaling of columns is a different matter. It changes the unknowns, and it changes $\operatorname{cond}(A)$.

## The best scaling of the rows

The function $\kappa_\infty(DA)$ depends on $D$, and by @eq:cond-order and @eq:cond-row-scaling it is never below $\operatorname{cond}(A)$. Bauer showed that the best $D$ reaches this value [@bauer1963].

::: theorem thm:cond-bauer-scaling (Bauer's theorem on row scaling) {lean="none: the minimum over all diagonal scalings needs the infinity norm of DA as a maximum of row sums, and Mathlib has no row scaling"}
Let $A$ be invertible. For every invertible diagonal matrix $D$, $\kappa_\infty(DA) \ge \operatorname{cond}(A)$. Equality holds for $D = \operatorname{diag}(d_1, \dots, d_n)$ with $d_i = 1/(|A| e)_i$, which scales each row of $A$ to the 1-norm 1. So
$$ \operatorname{cond}(A) = \min_D \kappa_\infty(DA) . $$ {#eq:cond-bauer}
:::

::: proof
By @eq:cond-row-scaling and @eq:cond-order, $\operatorname{cond}(A) = \operatorname{cond}(DA) \le \kappa_\infty(DA)$. Now let $d_i = 1/(|A|e)_i$, the reciprocal of the 1-norm of row $i$ of $A$, which is not zero since $A$ is invertible. Each row of $DA$ has the 1-norm 1, so $\lVert DA \rVert_\infty = 1$. The matrix $|A^{-1} D^{-1}| = |A^{-1}| \, |D^{-1}|$ is nonnegative, and $|D^{-1}| e = |A| e$. So
$$ \lVert A^{-1} D^{-1} \rVert_\infty = \lVert\, |A^{-1}| \, |D^{-1}| e \,\rVert_\infty = \lVert\, |A^{-1}| \, |A| e \,\rVert_\infty = \lVert\, |A^{-1}| \, |A| \,\rVert_\infty = \operatorname{cond}(A) . $$
Hence $\kappa_\infty(DA) = 1 \cdot \operatorname{cond}(A)$.
:::

This scaling is called row **equilibration**: the rows are scaled so that they have the same norm. In practice one scales the rows and often the columns as well, and one rounds the scale factors to powers of 2, so that the scaling itself makes no rounding errors. The LAPACK routine `xGEEQUB` computes scale factors of this kind. The algorithm below computes $\operatorname{cond}(A)$ and the equilibrated matrix.

::: algorithm alg:cond-skeel (Skeel's condition number and row equilibration)
1. compute $X = A^{-1}$ by LU with partial pivoting
2. return $\operatorname{cond}(A) = \lVert\, |X| \, |A| \,\rVert_\infty$
3. for $i = 1, \dots, n$
4. | $d_i \leftarrow 1 / \lVert \text{row } i \text{ of } A \rVert_1$
5. | row $i$ of $DA$ $\leftarrow d_i \cdot$ row $i$ of $A$
6. return $d$ and $DA$
:::

The function `Skeel` of the package `norms` does lines 1 and 2, and `Equilibrate` does lines 3 to 6.

```go file=examples/C3/norms/norms.go region=skeel
X, err := mat.Inverse(A)
if err != nil {
    return math.Inf(1), err
}
return mat.Mul(X.Abs(), A.Abs()).NormInf(), nil
```

```go file=examples/C3/norms/norms.go region=equilibrate
d := make([]float64, A.Rows)
DA := A.Copy()
for i := range d {
    d[i] = 1 / mat.Norm1Vec(A.Row(i))
    for j := range DA.Row(i) {
        DA.Row(i)[j] *= d[i]
    }
}
```

@fig:cond-scaling shows the three numbers for a family of badly scaled matrices. The test `TestSkeelAndScaling` takes a random matrix of order 5. It checks that $\operatorname{cond}$ does not change under row scalings by up to $10^8$. It also checks that $\kappa_\infty$ of the equilibrated matrix equals $\operatorname{cond}(A)$ to ten digits, and that random diagonal scalings never give a smaller $\kappa_\infty$.

::: figure fig:cond-scaling {fig=c3-cond-scaling width=0.8}
The matrices $D_k B$, where $B$ has the rows $(4, 1, 0, 1)$, $(1, 4, 1, 0)$, $(0, 1, 4, 1)$ and $(1, 0, 2, 5)$, and $D_k = \operatorname{diag}(10^k, 1, 1, 1)$ for $k = 0, \dots, 10$. The condition number $\kappa_\infty(D_k B)$ (dots) grows from $4$ to about $2.8 \cdot 10^{10}$. Skeel's number $\operatorname{cond}(D_k B)$ (line) and $\kappa_\infty$ of the equilibrated matrix (circles) stay at $101/29 \approx 3.48$ for every $k$.
:::

::: check chk:cond-componentwise
1. Find $\operatorname{cond}(A)$ for $A = \operatorname{diag}(1, 10^{-8})$, and compare it with $\kappa_\infty(A)$.
2. Find $\operatorname{cond}(A, x)$ for $A$ with the rows $(1, 2)$ and $(3, 4)$ at $x = (1, 0)$.
3. Find the row scaling $D$ of @thm:cond-bauer-scaling for $A$ with the rows $(1, 2)$ and $(3, 4)$, and check that $\kappa_\infty(DA) = 13$.
:::
