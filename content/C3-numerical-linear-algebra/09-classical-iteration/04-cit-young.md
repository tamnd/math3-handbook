---
title: Young's theory of SOR
---

C1 gave the best SOR parameter for the model problem (@prop:itm-optimal-omega). Young's thesis of 1950 proved the formula for a whole class of matrices. The class is defined by the graph of the matrix and by the order of the unknowns.

## Property A and consistent ordering

::: definition def:cit-property-a (Property A)
A square matrix $A$ has **property A** if its indices split into two sets $S_1$ and $S_2$ such that $a_{ij} \ne 0$ with $i \ne j$ implies that $i$ and $j$ lie in different sets.
:::

::: lean def:cit-property-a
:::

So $A$ has property A when the graph of $A$ is bipartite (@def:bipartite-graph). For the grid, colour the point $(i, j)$ red when $i + j$ is even and black when $i + j$ is odd, as on a chessboard. Each neighbour of a red point is black, so the 5-point matrix has property A. The **red-black ordering** numbers all the red points first and then all the black points.

::: definition def:cit-consistently-ordered (Consistent ordering)
Let $A = D - L - U$ with $D$ invertible. For every complex $\alpha \ne 0$ let
$$ J(\alpha) = \alpha D^{-1} L + \alpha^{-1} D^{-1} U . $$
The matrix $A$ is **consistently ordered** if the eigenvalues of $J(\alpha)$, with their multiplicities, do not depend on $\alpha$.
:::

::: lean def:cit-consistently-ordered
:::

Here $J(1) = G_J$. With $\alpha = -1$ we get $J(-1) = -G_J$, so the eigenvalues of $G_J$ come in pairs $\pm \mu$ for a consistently ordered matrix. That is the symmetry of @fig:cit-jacobi-spectrum. Unlike property A, consistent ordering depends on the order of the unknowns.

::: proposition prop:cit-red-black (Red-black order)
Let $A$ have property A and a nonzero diagonal, and number the indices of $S_1$ first. Then
$$ A = \begin{pmatrix} D_1 & -C \\ -E & D_2 \end{pmatrix} $$
with $D_1$ and $D_2$ diagonal, and $A$ is consistently ordered.
:::

::: proof
An entry $a_{ij} \ne 0$ with $i \ne j$ joins $S_1$ and $S_2$, so the two diagonal blocks are diagonal. Then $D^{-1} L$ is the block $D_2^{-1} E$ below the diagonal and $D^{-1} U$ is the block $D_1^{-1} C$ above it. With $P = \operatorname{diag}(I, \alpha I)$,
$$ P \, G_J \, P^{-1} = \begin{pmatrix} 0 & \alpha^{-1} D_1^{-1} C \\ \alpha D_2^{-1} E & 0 \end{pmatrix} = J(\alpha) , $$
so $J(\alpha)$ is similar to $G_J$.
:::

::: lean prop:cit-red-black
:::

@fig:cit-red-black shows the red-black order of the $7 \times 7$ grid.

::: figure fig:cit-red-black {fig=c3-cit-red-black width=0.85}
The red-black order on the $7 \times 7$ grid. (a) The 25 red points, where $i + j$ is even (filled), and the 24 black points (hollow); each edge joins a red point to a black point. (b) The 5-point matrix in the red-black order, with the red points first. The two diagonal blocks, of sizes 25 and 24, are diagonal.
:::

The natural row-by-row order of the grid is also consistently ordered. Give the point $(i, j)$ the level $t = i + j$. The lower neighbours $(i - 1, j)$ and $(i, j - 1)$ have the level $t - 1$, and the upper neighbours have the level $t + 1$. With $P$ the diagonal matrix of the numbers $\alpha^{i + j}$, the entries of $P G_J P^{-1}$ below the diagonal are multiplied by $\alpha$ and the entries above it by $\alpha^{-1}$. So again $J(\alpha) = P G_J P^{-1}$. @exr:cit-tridiagonal applies the same idea to tridiagonal matrices.

## Young's relation

::: theorem thm:cit-young (Young) {lean="none: the proof compares the characteristic polynomials of the SOR and Jacobi matrices through the scaling of def:cit-consistently-ordered, a long determinant computation that is not done here"}
Let $A$ be consistently ordered and $\omega \ne 0$. A number $\lambda \ne 0$ is an eigenvalue of $G_\omega$ if and only if
$$ (\lambda + \omega - 1)^{2} = \lambda \, \omega^{2} \mu^{2} $$ {#eq:cit-young}
for some eigenvalue $\mu$ of $G_J$.
:::

::: proof
Let $L_B = D^{-1} L$ and $U_B = D^{-1} U$. Then $G_\omega = (I - \omega L_B)^{-1} \bigl( (1 - \omega) I + \omega U_B \bigr)$, and $\det(I - \omega L_B) = 1$, since $L_B$ is strictly lower triangular. So
$$ \det(\lambda I - G_\omega) = \det\bigl( \lambda (I - \omega L_B) - (1 - \omega) I - \omega U_B \bigr) = \det\bigl( (\lambda + \omega - 1) I - \omega (\lambda L_B + U_B) \bigr) . $$
Let $s$ be a square root of $\lambda$. Then $\lambda L_B + U_B = s J(s)$, and $J(s)$ has the eigenvalues $\mu_1, \dots, \mu_n$ of $G_J$. So
$$ \det(\lambda I - G_\omega) = \prod_{i=1}^{n} (\lambda + \omega - 1 - \omega s \mu_i) . $$
Thus $\lambda$ is an eigenvalue of $G_\omega$ if and only if $\lambda + \omega - 1 = \omega s \mu$ for an eigenvalue $\mu$ of $G_J$. Since $-\mu$ is an eigenvalue whenever $\mu$ is, this is the same as @eq:cit-young.
:::

::: proposition prop:cit-gs-jacobi-square (Gauss-Seidel and Jacobi) {lean="none: it is the case omega = 1 of the theorem of Young, thm:cit-young, which is also not stated"}
If $A$ is consistently ordered, then $\rho(G_{GS}) = \rho(G_J)^{2}$.
:::

::: proof
For $\omega = 1$, @eq:cit-young is $\lambda^{2} = \lambda \mu^{2}$, so the eigenvalues $\lambda \ne 0$ of $G_{GS}$ are the numbers $\mu^{2}$.
:::

So for a consistently ordered matrix Gauss-Seidel needs half as many steps as Jacobi. This is sharper than @thm:cit-stein-rosenberg, which gives only $\rho(G_{GS}) \le \rho(G_J)$.

## The best parameter

::: theorem thm:cit-best-omega (The best SOR parameter) {lean="none: it rests on the theorem of Young, thm:cit-young, which is also not stated, and on a study of the roots of a quadratic for each eigenvalue of the Jacobi matrix"}
Let $A$ be consistently ordered, let the eigenvalues of $G_J$ be real, and let $\rho_J = \rho(G_J) < 1$. Let
$$ \omega_{\mathrm{opt}} = \frac{2}{1 + \sqrt{1 - \rho_J^{2}}} . $$ {#eq:cit-omega-opt}
For $0 < \omega < 2$,
$$ \rho(G_\omega) = \begin{cases} \frac{1}{4} \Bigl( \omega \rho_J + \sqrt{\omega^{2} \rho_J^{2} - 4(\omega - 1)} \Bigr)^{2} , & 0 < \omega \le \omega_{\mathrm{opt}} , \\ \omega - 1 , & \omega_{\mathrm{opt}} \le \omega < 2 . \end{cases} $$
The radius decreases on $(0, \omega_{\mathrm{opt}}]$ and increases on $[\omega_{\mathrm{opt}}, 2)$, and its least value is $\omega_{\mathrm{opt}} - 1$.
:::

::: proof
By the proof of @thm:cit-young, the eigenvalues $\lambda \ne 0$ are $\lambda = s^{2}$, where $s$ is a root of
$$ s^{2} - \omega \mu s + (\omega - 1) = 0 $$
for an eigenvalue $\mu \ge 0$ of $G_J$. If $\omega^{2} \mu^{2} < 4(\omega - 1)$, the two roots are complex conjugates with the product $\omega - 1$, so $|\lambda| = |s|^{2} = \omega - 1$. Otherwise the roots are real, and the larger one is $s = \frac{1}{2} \bigl( \omega \mu + \sqrt{\omega^{2} \mu^{2} - 4(\omega - 1)} \bigr)$. It increases with $\mu$, and $s^{2} \ge |\omega - 1|$, since the product of the two roots is $\omega - 1$. So the largest $|\lambda|$ comes from $\mu = \rho_J$.

The equation $\omega^{2} \rho_J^{2} = 4(\omega - 1)$ has the smaller root $\omega_{\mathrm{opt}}$. For $\omega \ge \omega_{\mathrm{opt}}$ the roots for every $\mu$ are complex or double, so $\rho(G_\omega) = \omega - 1$. For $\omega \le \omega_{\mathrm{opt}}$ the radius is $s^{2}$ with $\mu = \rho_J$, which is the formula.

For the monotonicity, let $f(s) = s^{2} - \omega \rho_J s + \omega - 1$. Then $f(1) = \omega (1 - \rho_J) > 0$ and the vertex of $f$ is at $\omega \rho_J / 2 < 1$, so the larger root has $s < 1$. Differentiate the equation $f(s) = 0$ with respect to $\omega$:
$$ s' \, (2s - \omega \rho_J) = \rho_J s - 1 < 0 . $$
For $\omega < \omega_{\mathrm{opt}}$ we have $2s - \omega \rho_J > 0$, so $s' < 0$. At $\omega_{\mathrm{opt}}$ the double root is $s = \omega_{\mathrm{opt}} \rho_J / 2$, and $s^{2} = \omega_{\mathrm{opt}} - 1$.
:::

For $\omega \ge 2$, Kahan's bound $\rho(G_\omega) \ge |\omega - 1|$ (@prop:itm-kahan-bound) shows that SOR does not converge. @fig:cit-young-map shows the two cases of the proof for the $7 \times 7$ grid, where $\rho_J = \cos(\pi/8)$ and $\omega_{\mathrm{opt}} = 1.446$.

::: figure fig:cit-young-map {fig=c3-cit-young-map width=0.85}
The 49 eigenvalues of $G_\omega$ for the 5-point matrix of the $7 \times 7$ grid in the complex plane, with the unit circle. (a) For $\omega = 1.2$, below $\omega_{\mathrm{opt}} = 1.446$, the complex eigenvalues lie on the circle of radius $\omega - 1 = 0.2$ and 13 are real, the largest at 0.778. (b) For $\omega = 1.7$ all 49 lie on the circle of radius 0.7.
:::

The curve of @thm:cit-best-omega has a steep left side and a slope of 1 on the right side, as @fig:cit-omega shows. A guess of $\omega$ a little too large costs less than a guess a little too small. For the model problem, $\rho_J = \cos \pi h$ gives $\sqrt{1 - \rho_J^{2}} = \sin \pi h$, so
$$ \omega_{\mathrm{opt}} = \frac{2}{1 + \sin \pi h} , \qquad \omega_{\mathrm{opt}} - 1 = \frac{1 - \sin \pi h}{1 + \sin \pi h} \approx 1 - 2\pi h . $$

::: figure fig:cit-omega {fig=c3-cit-omega width=0.8}
The spectral radius of $G_\omega$ against $\omega$ for the 5-point matrix with $m = 15$, 31 and 63, from @thm:cit-best-omega with $\rho_J = \cos \pi h$. The dots on the curve of $m = 15$ are computed eigenvalues. The minima are at $\omega = 1.67$, 1.82 and 1.91, on the line $\omega - 1$.
:::

## The program

One SOR sweep visits the unknowns in a given order and updates each one in place.

::: algorithm alg:cit-sor (One SOR sweep)
1. for each index $i$ in the order
2. | $s \leftarrow b_i - \sum_{j \ne i} a_{ij} x_j$
3. | $x_i \leftarrow x_i + \omega (s / a_{ii} - x_i)$
:::

```go file=examples/C3/classical/classical.go region=sor
for _, i := range order {
    s, d := b[i], 0.0
    for p := A.RowPtr[i]; p < A.RowPtr[i+1]; p++ {
        if j := A.Col[p]; j == i {
            d = A.Val[p]
        } else {
            s -= A.Val[p] * x[j]
        }
    }
    x[i] += omega * (s/d - x[i])
}
```

With $\omega = 1$ the sweep is Gauss-Seidel. In the red-black order the red unknowns do not depend on each other, so they can be updated in parallel, and then the black ones. On the $31 \times 31$ grid with the tolerance of @fig:cit-opening, red-black SOR with $\omega_{\mathrm{opt}}$ needs 100 steps and red-black Gauss-Seidel needs 1,449, against 94 and 1,414 in the natural order. Both orders are consistently ordered with a similar $G_J$ (the same eigenvalues), so the rates are the same.

::: check chk:cit-young
1. If $\rho_J = 0.6$ for a consistently ordered matrix, what are $\omega_{\mathrm{opt}}$ and $\rho(G_{\omega_{\mathrm{opt}}})$?
2. Does the 5-point matrix with the points in a random order have property A? Is it consistently ordered?
3. What is $\rho(G_\omega)$ for $\omega = 1.9$ when $\rho_J = \cos(\pi/8)$?
:::
