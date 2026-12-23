---
title: Where the eigenvalues are
---

The eigenvalues of a large matrix are expensive to find, but a region that holds them costs only a pass over the entries. A1 met this region in @exr:eig-gershgorin. Here we prove it with its second half, which counts the eigenvalues in each part of the region, and then ask how far the eigenvalues move when the matrix moves.

::: definition def:man-gershgorin-disc (Gershgorin disc)
Let $A$ be an $n \times n$ complex matrix and $R_i = \sum_{j \ne i} |a_{ij}|$. The **Gershgorin disc** number $i$ of $A$ is the closed disc $D_i = \{ z \in \mathbb{C} : |z - a_{ii}| \le R_i \}$.
:::

::: lean def:man-gershgorin-disc
:::

::: theorem thm:man-gershgorin (Gershgorin)
Let $A$ be an $n \times n$ complex matrix.

1. Every eigenvalue of $A$ lies in the union $D_1 \cup \dots \cup D_n$.
2. If the union of $k$ of the discs meets none of the other $n - k$ discs, then it holds exactly $k$ eigenvalues of $A$, counted with algebraic multiplicity.
:::

::: proof
1. Let $Ax = \lambda x$ with $x \ne 0$, and let $|x_i|$ be the largest $|x_j|$. Row $i$ gives $(\lambda - a_{ii}) x_i = \sum_{j \ne i} a_{ij} x_j$, so $|\lambda - a_{ii}| \, |x_i| \le R_i |x_i|$ and $\lambda \in D_i$.
2. Let $D$ be the diagonal of $A$ and $A(t) = D + t(A - D)$ for $0 \le t \le 1$. The discs of $A(t)$ have the centres $a_{ii}$ and the radii $t R_i$, so they lie in the discs of $A$. Let $G$ be the union of the $k$ discs and $H$ the union of the others. By part 1 the eigenvalues of every $A(t)$ lie in $G \cup H$, and $G$ and $H$ are closed and disjoint. The roots of a polynomial depend continuously on its coefficients [@hornjohnson2013, Appendix D], so the eigenvalues of $A(t)$ move along continuous paths, and no path can jump from $G$ to $H$. At $t = 0$ the eigenvalues are the centres, and $k$ of them lie in $G$. So $G$ holds $k$ eigenvalues for every $t$, also for $t = 1$.
:::

::: lean thm:man-gershgorin
:::

@fig:man-eigenvalue-paths draws the paths of the proof for a matrix of order 4. @fig:man-opening at the start of the chapter shows the count for a matrix of order 6. A group of discs that overlap can hold its eigenvalues anywhere in its union, even all in one disc, but it cannot give one away.

::: figure fig:man-eigenvalue-paths {fig=a2-man-eigenvalue-paths width=0.95}
The eigenvalues of $A(t) = D + t(A - D)$ for $0 \le t \le 1$, with $D = \operatorname{diag}(0, 1.8, 4.5 + 1.2i, 1.5 - 2.5i)$. The paths start at the centres (hollow dots) and end at the eigenvalues of $A$ (filled dots). The discs 1 and 2 overlap, and their two paths come close near $t = 0.95$, but both stay in the union of the two discs. The single discs keep one eigenvalue each.
:::

Since $A^{\mathsf T}$ has the eigenvalues of $A$, the theorem holds for the column discs too, with the radii $\sum_{i \ne j} |a_{ij}|$. A similarity $S^{-1} A S$ with $S = \operatorname{diag}(s_1, \dots, s_n)$ and all $s_i > 0$ keeps the eigenvalues and the centres, and changes the radii to $\sum_{j \ne i} |a_{ij}| s_j / s_i$. A good choice of $S$ can make one disc small and so isolate one eigenvalue, as @exr:man-gershgorin-compute shows.

::: corollary cor:man-diagonally-dominant (Diagonally dominant matrices)
If $|a_{ii}| > R_i$ for every $i$, then $A$ is invertible.
:::

::: proof
No disc holds $0$, so $0$ is not an eigenvalue.
:::

::: lean cor:man-diagonally-dominant
:::

A matrix with $|a_{ii}| > R_i$ for every $i$ is called strictly diagonally dominant. Such matrices come from many discrete models, and the Jacobi iteration of @exr:man-iteration converges for them. The discs of `examples/A2/gershgorin` come from one pass over the rows:

```go file=examples/A2/gershgorin/gershgorin.go region=discs
discs := make([]Disc, n)
for i := 0; i < n; i++ {
    r := 0.0
    for j := 0; j < n; j++ {
        if j != i {
            r += cmplx.Abs(a[i][j])
        }
    }
    discs[i] = Disc{Center: a[i][i], Radius: r}
}
```

The function `Groups` then joins the discs that overlap, directly or through other discs, and gives the count of each group.

## The theorem of Bauer and Fike

The discs say where the eigenvalues of $A$ are. A second question is how far they move when $A$ becomes $A + E$. If $A$ is diagonal, the discs of $A + E$ give an answer at once. For a diagonalizable $A$ we change the basis first.

::: proposition prop:man-bauer-fike (Bauer and Fike) {lean="none: the statement uses the condition number in the p-norms for p equal to 1, 2 and infinity, which this library does not have"}
Let $A = V \Lambda V^{-1}$ with $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$, and let $p$ be $1$, $2$ or $\infty$. Every eigenvalue $\mu$ of $A + E$ has
$$ \min_i |\mu - \lambda_i| \le \kappa_p(V) \, \lVert E \rVert_p . $$
:::

::: proof
If $\mu$ is an eigenvalue of $A$ there is nothing to prove. If not, $\Lambda - \mu I$ is invertible, and
$$ A + E - \mu I = V (\Lambda - \mu I) \left( I + K \right) V^{-1}, \qquad K = (\Lambda - \mu I)^{-1} V^{-1} E V . $$
This matrix is singular, so $I + K$ is singular and $-1$ is an eigenvalue of $K$. By @prop:man-rho-norm, $1 \le \rho(K) \le \lVert K \rVert_p$. A diagonal matrix has the $p$-norm $\max_i |d_i|$ by @eq:man-norm-formulas, so $\lVert (\Lambda - \mu I)^{-1} \rVert_p = 1 / \min_i |\mu - \lambda_i|$. Then $1 \le \kappa_p(V) \, \lVert E \rVert_p / \min_i |\mu - \lambda_i|$.
:::

For a normal matrix $V$ can be unitary, so $\kappa_2(V) = 1$: each eigenvalue moves by at most $\lVert E \rVert_2$. For a matrix that is far from normal, $\kappa(V)$ is large, and a matrix that is not diagonalizable has no $V$ at all. The Jordan block of @prop:jor-perturbation moves its eigenvalue $0$ by $|\varepsilon|^{1/n}$ for a change of size $|\varepsilon|$. @fig:man-bauer-fike compares the two cases.

::: figure fig:man-bauer-fike {fig=a2-man-bauer-fike width=0.95}
The eigenvalues of $A + E$ for 60 random complex $E$ with $\lVert E \rVert_2 = 10^{-4}$, for two matrices of order 8. (a) $A = 0.3 C$, with $C$ the cyclic shift, is normal, and the eigenvalues of $A + E$ sit on the eight eigenvalues of $A$. (b) $A = J_8(0)$: the eigenvalue $0$ splits into eight values near the circle of radius $(10^{-4})^{1/8} \approx 0.32$ (dashed).
:::

::: check chk:man-gershgorin
1. Draw the Gershgorin discs of $\begin{bmatrix} 4 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & -4 \end{bmatrix}$. How many eigenvalues does each disc hold?
2. Is $\begin{bmatrix} 3 & 1 & 1 \\ 1 & -4 & 2 \\ 0 & 1 & 2 \end{bmatrix}$ invertible?
3. A normal matrix has the eigenvalues 1, 2 and 3, and $\lVert E \rVert_2 = 0.1$. Where are the eigenvalues of $A + E$?
:::
