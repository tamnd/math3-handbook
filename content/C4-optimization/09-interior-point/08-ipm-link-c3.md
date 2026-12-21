---
title: "Link: the linear algebra of an interior point step"
---

Each step of the methods of @sec:ipm-path-following and @sec:ipm-primal-dual solves the system @eq:ipm-newton-system of order $2n + m$, and this solve is almost all of the work. C3 solves such systems. This section shows which matrices arise and how their structure is used. The later chapters do not depend on it.

## The Newton system and its solution {#sec:ipm-link-newton-system link=C3}

### Three forms of the Newton system

The matrix of @eq:ipm-newton-system is not symmetric, and it is mostly zeros. Two eliminations shrink it. The third row gives $\Delta s = X^{-1}(r_c - S \Delta x)$, and with $D = X S^{-1}$ the second row becomes the augmented system
$$ \begin{bmatrix} -D^{-1} & A^{\mathsf T} \\ A & 0 \end{bmatrix} \begin{bmatrix} \Delta x \\ \Delta y \end{bmatrix} = \begin{bmatrix} r_d - X^{-1} r_c \\ r_p \end{bmatrix} . $$
Its matrix is minus a saddle point system @eq:pcd-saddle of C3, with the positive definite block $D^{-1}$ and $B = -A$. It has $n$ negative and $m$ positive eigenvalues, so it needs an $LDL^{\mathsf T}$ factorization with symmetric pivoting (@def:luc-ldlt, @thm:luc-bunch-kaufman-growth) or an iterative method for indefinite matrices. The first row gives $\Delta x = D(A^{\mathsf T} \Delta y - r_d + X^{-1} r_c)$. Put this into $A \Delta x = r_p$ to get the normal equations
$$ A D A^{\mathsf T} \Delta y = r_p - A S^{-1} (r_c - X r_d) . $$ {#eq:ipm-normal-equations}
The matrix $A D A^{\mathsf T}$ is the Schur complement of the saddle point system, and it is positive definite when $A$ has rank $m$ (@thm:luc-schur-spd). The code of this chapter factors it by Cholesky (@def:cholesky-factorization) and then finds $\Delta s$ and $\Delta x$:

```go file=examples/C4/interior/primaldual.go region=normal-equations
u := make([]float64, n) // S⁻¹ (rc − X rd)
for j := range u {
    u[j] = (rc[j] - x[j]*rd[j]) / s[j]
}
r := mulVec(A, u)
for i := range r {
    r[i] = rp[i] - r[i]
}
dy = newton.CholSolve(L, r) // A D Aᵀ Δy = r
ds = mulTVec(A, dy)
dx = make([]float64, n)
for j := range ds {
    ds[j] = rd[j] - ds[j]               // Δs = rd − Aᵀ Δy
    dx[j] = (rc[j] - x[j]*ds[j]) / s[j] // Δx = S⁻¹ (rc − X Δs)
}
```

### Conditioning

Near a solution of a linear program, $x_j \to 0$ or $s_j \to 0$ for each $j$, so the entries $x_j / s_j$ of $D$ go to $0$ or to $\infty$. At the last step on the diet problem they run from about $10^{-12}$ to $10^{12}$. Still, the condition number of $A D A^{\mathsf T}$ there is only $416$ (`TestDiet`). The solution $(1, 2)$ is a nondegenerate vertex, and exactly $m = 3$ entries of $D$ are large, those of the basic columns. So $A D A^{\mathsf T}$ is close to $A_B D_B A_B^{\mathsf T}$ with the nonsingular basis matrix $A_B$ of Chapter 5, and only the ratios of the large entries enter its condition. On degenerate problems the matrix does become ill-conditioned. The errors of the computed $\Delta y$ then lie mostly in directions that do no harm, and the methods still converge in practice [@wright1997].

### Sparsity and cost

The pattern of zeros of $A D A^{\mathsf T}$ is that of $A A^{\mathsf T}$ for every positive $D$. So the fill-reducing ordering and the symbolic factorization of C3 (@thm:spm-fill-path, @thm:spm-nested-dissection-grid) are computed once, and each step repeats only the numerical factorization with the same pattern. One dense column of $A$ makes $A A^{\mathsf T}$ dense, and codes treat such columns apart.

A pivot of the simplex method updates a factorization of the basis matrix, which costs far less than a new factorization. A step of an interior point method needs a new factorization of $A D A^{\mathsf T}$. The simplex method takes many cheap pivots, often a small multiple of $m$ of them, and an interior point method takes few expensive steps, between $10$ and $50$ on most problems. Which one is faster depends on the fill of the Cholesky factor.

::: check chk:ipm-link-c3
For the problem of @fig:ipm-short-step at $x = (\frac12, \frac12)$, $y = -1$, $s = (2, 3)$, take $\sigma = 1$. Compute $D$, the number $A D A^{\mathsf T}$, and the step from @eq:ipm-normal-equations. Find the new products $x_j s_j$.
:::
