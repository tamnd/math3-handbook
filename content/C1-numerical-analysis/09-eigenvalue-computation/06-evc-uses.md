---
title: Roots and quadrature nodes as eigenvalues
---

Two earlier chapters left a problem to this one. Chapter 2 finds all the roots of a polynomial as the eigenvalues of a matrix, and Chapter 6 finds the nodes of a Gauss rule in the same way. With the QR algorithm in hand, we can now see why both work and how accurate they are.

## The companion matrix

Let $p(x) = x^{n} + c_{n - 1} x^{n - 1} + \dots + c_1 x + c_0$. Its companion matrix $C$ (@def:rcf-companion) has ones below the diagonal, the entries $-c_0, \dots, -c_{n - 1}$ in its last column, and zeros elsewhere. In Go:

```go file=examples/C1/eigen/eigen.go region=companion
for i := range a {
    a[i] = make([]float64, n)
    if i > 0 {
        a[i][i-1] = 1 // ones below the diagonal
    }
    a[i][n-1] = -c[i] // -c_0, ..., -c_{n-1} in the last column
}
```

::: proposition prop:evc-companion (Roots as eigenvalues)
The characteristic polynomial of $C$ is $p$. For each root $r$ of $p$, the row vector $w_r = (1, r, r^{2}, \dots, r^{n - 1})$ is a left eigenvector: $w_r C = r \, w_r$.
:::

::: proof
The first claim is @thm:rcf-cyclic-companion. For the second, column $j < n$ of $C$ is $e_{j + 1}$, so entry $j$ of $w_r C$ is $r^{j} = r \cdot r^{j - 1}$. Column $n$ is $(-c_0, \dots, -c_{n - 1})^{\mathsf T}$, so entry $n$ of $w_r C$ is $-(c_0 + c_1 r + \dots + c_{n - 1} r^{n - 1}) = r^{n} - p(r) = r \cdot r^{n - 1}$.
:::

::: lean prop:evc-companion
:::

So `Roots` calls `Eig` on $C$. The method needs no starting values and finds the complex roots, at the cost of $O(n^{3})$ flops and $O(n^{2})$ storage for a problem with $n$ numbers. Balancing first (a diagonal similarity that makes the row and column norms close) improves the accuracy when the coefficients vary widely in size.

The QR algorithm is backward stable for $C$: the computed roots are the exact eigenvalues of $C + E$ with $\lVert E \rVert$ of order $u \lVert C \rVert$. A general $E$ destroys the companion form, so this is not yet a statement about $p$. Edelman and Murakami showed that, to first order, the computed roots are the exact roots of a nearby polynomial [@edelmanmurakami1995]. Its coefficients have errors of order $u$ times the size of the coefficients, when $C$ has been balanced. So the method is as accurate as the conditioning of the roots allows. For Wilkinson's polynomial @eq:flp-wilkinson this is poor, as in Chapter 1 (@exr:evc-roots-compute).

For a polynomial given in the Chebyshev basis, $p = \sum_k a_k T_k$, converting to the monomial basis is ill conditioned. The colleague matrix of Good does the same job in the Chebyshev basis: it is the Jacobi matrix of the Chebyshev polynomials, with a rank one change in one row [@good1961]. Its eigenvalues are the roots of $p$, and this is how the real roots of a function on $[-1, 1]$ are found from its Chebyshev interpolant (Chapter 4) [@trefethen2019, Chapter 18].

## Gauss nodes

The Golub-Welsch method (@prop:qdr-golub-welsch) takes the monic orthogonal polynomials with the recurrence @eq:bap-three-term and builds the symmetric tridiagonal matrix $J_n$ with diagonal $\alpha_0, \dots, \alpha_{n - 1}$ and off-diagonal $\sqrt{\beta_1}, \dots, \sqrt{\beta_{n - 1}}$. The Gauss nodes are its eigenvalues, and each weight is $\mu_0 \, v_1^{2}$ for the first component $v_1$ of the unit eigenvector, where $\mu_0$ is the integral of the weight function. For the Legendre polynomials $\alpha_k = 0$ and $\beta_k = k^{2}/(4k^{2} - 1)$:

```go file=examples/C1/eigen/eigen.go region=golub-welsch
for k := 1; k < n; k++ {
    b := float64(k) / math.Sqrt(4*float64(k*k)-1) // sqrt(beta_k) for the Legendre polynomials
    J[k-1][k], J[k][k-1] = b, b
}
lam, V, _ := JacobiEig(J, 1e-15)
for j := range lam {
    x[j] = lam[j]                // the nodes are the eigenvalues
    w[j] = 2 * V[0][j] * V[0][j] // the integral of the weight 1 over [-1, 1] is 2
}
```

The Sturm sequence of $J_n$ explains the link. By @eq:evc-sturm with $a_i = \alpha_{i - 1}$ and $b_i^{2} = \beta_i$, the determinants are $q_i(x) = (-1)^{i} p_i(x)$, which is the recurrence @eq:bap-three-term again. So the leading blocks of $J_n$ have the orthogonal polynomials as their characteristic polynomials, and the zeros of $p_{n - 1}$ and $p_n$ interlace by @cor:man-interlacing. The Sturm count $\nu(x)$ is the number of zeros of $p_n$ below $x$. @fig:evc-gauss-nodes shows the nodes computed in this way.

::: figure fig:evc-gauss-nodes {fig=c1-evc-gauss-nodes width=0.8}
The Gauss-Legendre nodes for $n = 2, \dots, 12$, one row for each $n$, computed as the eigenvalues of $J_n$ by the Jacobi method. The size of a point grows with its weight. The nodes of consecutive rows interlace, and they crowd towards $\pm 1$.
:::

The eigenvalues are well conditioned, since $J_n$ is symmetric. Golub and Welsch used the QR algorithm on the tridiagonal $J_n$, which finds all the nodes in $O(n^{2})$ flops. They updated only the first row of the eigenvector matrix, which gives the weights in $O(n^{2})$ more [@golub1969].

::: check chk:evc-uses
1. Write the companion matrix of $x^{2} - 3x + 2$ and check that $(1, 2)$ is a left eigenvector.
2. Why does a small $\lVert E \rVert$ for $C + E$ not at once give a small change in the coefficients of $p$?
3. The Jacobi matrix for the Legendre rule with $n = 2$ is $\begin{pmatrix} 0 & b \\ b & 0 \end{pmatrix}$ with $b = 1/\sqrt{3}$. Find the nodes and the weights.
:::
