---
title: "Link: the cost of a pivot"
---

The tableau of @sec:lpsx-simplex is good for small problems and for proofs. Codes for large problems never store it. This section reads a pivot as a few solves with the basis matrix, done with the LU factorizations of C1 and the sparse elimination of C3. The later chapters do not depend on it.

## The revised simplex method {#sec:lpsx-link-revised link=C3,C1}

A step of @alg:lpsx-tableau uses only a small part of the tableau: the row of reduced costs, the column $d$ of the entering variable, and the last column $x_B$. Each of them is the solution of a system with the basis matrix $A_B$:
$$ A_B x_B = b , \qquad A_B^{\mathsf T} y = c_B , \qquad \bar c_j = c_j - \langle y, A_j \rangle , \qquad A_B d = A_s . $$ {#eq:lpsx-revised}
The revised simplex method keeps the basis $B$ and a factorization of $A_B$, and it computes these vectors when they are needed. It never forms $A_B^{-1} A$.

::: algorithm alg:lpsx-revised (The revised simplex method) {lean="none: the routine works with floating point factors and a tolerance, and Mathlib has no specification for its output"}
Input: $A$, $b$, $c$, a feasible basis $B$, a pivot rule and a tolerance $\tau > 0$.
1. factor $A_B = LU$ with partial pivoting
2. solve $A_B x_B = b$ and $A_B^{\mathsf T} y = c_B$ with the factors
3. compute $\bar c_j = c_j - \langle y, A_j \rangle$ for the columns $j \notin B$
4. if $\bar c_j \ge -\tau$ for all $j$: stop, $x$ is optimal and $y$ is dual optimal
5. choose $s$ with $\bar c_s < -\tau$ by the pivot rule, and solve $A_B d = A_s$
6. if $d_i \le \tau$ for all $i$: stop, $p^* = -\infty$
7. choose $r$ by the ratio test over the rows with $d_i > \tau$, set $B(r) \leftarrow s$, and go to step 1
:::

The program builds $A_B$ and factors it with the [[lu-factorization|LU factorization]] of the package `linsys` of C1, which pivots by rows. That package solves only with $A_B$, so the program also factors $A_B^{\mathsf T}$. A code reuses one factorization, since $A_B^{\mathsf T} y = c_B$ is $U^{\mathsf T} L^{\mathsf T} y = c_B$ with the permutation of the rows. The step from the factorization to the choice of $s$:

```go file=examples/C4/simplex/simplex.go region=revised-step
AB := make([][]float64, m)  // the basis matrix
ABt := make([][]float64, m) // and its transpose
cB := make([]float64, m)
for i := range AB {
    AB[i], ABt[i] = make([]float64, m), make([]float64, m)
}
for k, j := range basis {
    for i := 0; i < m; i++ {
        AB[i][k], ABt[k][i] = A[i][j], A[i][j]
    }
    cB[k] = c[j]
}
lu, e1 := linsys.Factor(AB, true)
lut, e2 := linsys.Factor(ABt, true)
if e1 != nil || e2 != nil {
    return nil, nil, Limit, pivots, ErrBasis
}
xB, y := lu.Solve(b), lut.Solve(cB)
s, best := -1, -tol
for j := 0; j < n; j++ { // price the columns: c_j − ⟨y, A_j⟩
    d := c[j]
    for i := 0; i < m; i++ {
        d -= y[i] * A[i][j]
    }
    if d < best {
        s, best = j, d
        if rule == Bland {
            break
        }
    }
}
```

The test `TestDualityAndRevised` solves 100 random problems twice, by the tableau in exact arithmetic and by the revised method in floating point with $\tau = 10^{-11}$. The optimal values agree to a relative error of $10^{-9}$. The same test checks the duality theorem in exact arithmetic: $\langle b, y \rangle = \langle c, x \rangle$, $A^{\mathsf T} y \le c$, and complementary slackness.

Compare the costs. A pivot on the tableau updates all $(m + 1)(n + 1)$ entries. A step of @alg:lpsx-revised as written factors $A_B$ anew, at the cost of about $\frac23 m^3$ operations, and the pricing of step 3 costs one inner product for each column. That is worse for a dense $A$ with $n$ close to $m$. But it opens two savings that the tableau cannot use.

### Updating the factors

The bases $B$ and $B'$ of a pivot differ in one column, and
$$ A_{B'} = A_B E , \qquad E = I + (d - e_r) e_r^{\mathsf T} , $$ {#eq:lpsx-eta}
since $A_B E e_r = A_B d = A_s$ and the other columns of $E$ are unit vectors. The matrix $E$ is the identity with the column $r$ replaced by $d$, an eta matrix. Its inverse is again an eta matrix, $E^{-1} = I - (d - e_r) e_r^{\mathsf T} / d_r$, and it has $d_r \ne 0$ in its denominator, the pivot of the tableau. After $k$ pivots,
$$ A_{B_k}^{-1} = E_k^{-1} \cdots E_2^{-1} E_1^{-1} A_{B_0}^{-1} , $$
so a solve with $A_{B_k}$ is a solve with the first factors and then $k$ cheap steps, each with $O(m)$ operations for the nonzero entries of one column. This product form of the inverse is due to Dantzig and W. Orchard-Hays, and it was the method of the first codes [@dantzig1963].

The eta factors can grow when $d_r$ is small, and the solves lose accuracy. R. Bartels and G. Golub update the factors $L$ and $U$ themselves [@bartels1969]. The column of the leaving variable is removed from $U$, the new column $L^{-1} A_s$ is put at the end, and the matrix becomes upper Hessenberg. Eliminations of the entries below the diagonal, with row exchanges where they are needed, restore the triangle. This is the partial pivoting of A1 applied to the update, and it keeps the solves stable. Later variants keep the sparsity better. All codes also factor $A_B$ anew after a fixed number of updates, such as $50$ or $100$, to clear the error and the growth of the factors.

### Sparsity

Problems from practice are sparse. A column of the transportation problem has $2$ nonzero entries, whatever the number of plants and markets, and a column of a problem with thousands of rows often has fewer than $10$. The matrix $A$ is then stored as a [[sparse-matrix|sparse matrix]], for example in the compressed format of @def:spm-csr, and the pricing of step 3 costs one operation for each nonzero entry of $A$.

The tableau loses this. Its columns $A_B^{-1} A_j$ are dense in general, even when $A$ and $A_B$ are sparse, since the inverse of a sparse matrix is usually dense. A tableau with $10^4$ rows and $10^5$ columns has $10^9$ entries, while $A$ may have $5 \cdot 10^5$. This is why codes never store the tableau.

The factors $L$ and $U$ of $A_B$ can stay sparse, if the order of elimination is chosen well. Elimination creates [[fill-in|fill-in]], and the order decides how much. For the unsymmetric matrices of the simplex method the classic choice is the rule of H. Markowitz [@markowitz1957], treated in @sec:spm-min-degree. At each step it takes the pivot that minimizes $(r_i - 1)(c_j - 1)$, where $r_i$ and $c_j$ are the numbers of nonzero entries in its row and column. That bounds the fill of the step. Markowitz introduced it for this purpose, for the basis matrices of linear programs. A pivot is accepted only if it is not much smaller than the largest entry of its column, by a factor such as $0.1$. This is [[threshold-pivoting|threshold pivoting]], a compromise between sparsity and stability.

Some problems need no ordering at all. For the transportation problem, a basis corresponds to a spanning tree of the network of plants and markets, and its matrix can be permuted to triangular form. The LU factorization then has no fill-in, and each solve is a pass along the tree. This is the method of the transportation tableau of the textbooks.

::: check chk:lpsx-link-c3
For the diet tableau of @sec:lpsx-simplex, take $B = (x_1, s_1, s_2)$ and $s = x_2$. Write the eta matrix $E$ of the pivot, with $d = (3, 5, 2)$ and $r = 3$, and check that $A_B E$ has the columns of $x_1$, $s_1$ and $x_2$.
:::
