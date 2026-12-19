---
title: Orthogonal bases
---

## The theorem

A basis $v_1, \dots, v_n$ is orthogonal for $B$ when $B(v_i, v_j) = 0$ for $i \neq j$. Then the matrix of $B$ is diagonal, and with $x$ and $y$ the coordinates,
$$ B(u, v) = d_1x_1y_1 + \dots + d_nx_ny_n, \qquad d_k = B(v_k, v_k) . $$
Only a symmetric form can have such a basis, because a diagonal matrix is symmetric.

::: theorem thm:form-orthogonal-basis (Orthogonal bases)
Let $F$ be a field with $1 + 1 \neq 0$, and let $B$ be a symmetric bilinear form on a finite-dimensional space $V$ over $F$. Then $V$ has an orthogonal basis for $B$. In matrices: every symmetric matrix over $F$ is congruent to a diagonal matrix.
:::

::: proof
We use induction on $n = \dim V$. For $n = 1$ there is nothing to prove. If $B = 0$, every basis is orthogonal. Otherwise there is a vector $v$ with $B(v, v) \neq 0$. To see this, take $u$ and $w$ with $B(u, w) \neq 0$. If $B(u, u)$ and $B(w, w)$ are both 0, then
$$ B(u + w, u + w) = B(u, u) + 2B(u, w) + B(w, w) = 2B(u, w) \neq 0 , $$
because $2 \neq 0$ in $F$. Put $v_1 = v$ and $d_1 = B(v_1, v_1)$. Each $u$ in $V$ splits as
$$ u = \frac{B(v_1, u)}{d_1}v_1 + \left(u - \frac{B(v_1, u)}{d_1}v_1\right) , $$
and the second part lies in $W = \{ w : B(v_1, w) = 0 \}$. So $V = \operatorname{span}(v_1) \oplus W$, and $\dim W = n - 1$. By induction $W$ has an orthogonal basis $v_2, \dots, v_n$ for $B$ restricted to $W$. Each of them is orthogonal to $v_1$, so $v_1, \dots, v_n$ is an orthogonal basis of $V$.
:::

::: lean thm:form-orthogonal-basis
:::

The condition $1 + 1 \neq 0$ says that the characteristic of $F$ is not 2 (@def:fld-characteristic). It is needed. Over $\mathbb{F}_2$ the form $B(x, y) = x_1y_2 + x_2y_1$ has $B(x, x) = 2x_1x_2 = 0$ for every $x$. An orthogonal basis would give a diagonal matrix with zero diagonal, so $B = 0$, which is false.

Over $\mathbb{C}$ we can go one step further. Replace each $v_k$ with $d_k \neq 0$ by $v_k/\sqrt{d_k}$. Then the matrix becomes $\operatorname{diag}(1, \dots, 1, 0, \dots, 0)$, with $r$ ones for the rank $r$. So two complex symmetric matrices are congruent exactly when they have the same rank. Over $\mathbb{R}$ only positive numbers have square roots, and the best we can reach is entries $1$, $-1$ and $0$. @sec:form-inertia shows that their numbers do not depend on the basis.

## Symmetric elimination

The proof is an algorithm, and in matrices it is Gaussian elimination done on both sides. Suppose $a_{11} \neq 0$. Subtracting $a_{i1}/a_{11}$ times row 1 from row $i$ is the product $E^{\mathsf T}A$ with an elementary matrix $E$. The same operation on the columns gives $E^{\mathsf T}AE$, which is congruent to $A$ and symmetric. After this for each $i > 1$, the first row and column are zero except for $a_{11}$. Then we repeat on the lower right block. A zero pivot needs one of two repairs. If a later diagonal entry is nonzero, we swap the two basis vectors. If all of them are zero but some $a_{kj} \neq 0$, we replace $v_k$ by $v_k + v_j$, as in the proof, and the new pivot is $2a_{kj}$.

::: algorithm alg:form-inertia (Symmetric elimination)
1. input: a symmetric $n \times n$ matrix $A$ over a field with $1 + 1 \neq 0$
2. $P \leftarrow I$
3. for $k = 1, \dots, n$:
4. | if $a_{kk} = 0$ and $a_{jj} \neq 0$ for some $j > k$: swap $v_k$ and $v_j$
5. | else if $a_{kk} = 0$ and $a_{kj} \neq 0$ for some $j > k$: $v_k \leftarrow v_k + v_j$
6. | if $a_{kk} \neq 0$:
7. | | for $i = k + 1, \dots, n$: $v_i \leftarrow v_i - (a_{ik}/a_{kk})v_k$
8. return $d = (a_{11}, \dots, a_{nn})$ and $P$
:::

Each step on a basis vector acts on $A$ by the same row and column operation, and on $P$ by the column operation. At the end $P^{\mathsf T}AP = \operatorname{diag}(d)$. The cost is $O(n^3)$ operations in $F$. When no repair is needed, this is the factorization $A = LDL^{\mathsf T}$ with $L = P^{-1}$ lower triangular. For a positive definite $A$ the pivots are positive, and $LD^{1/2}$ is the Cholesky factor of A1 (@alg:cholesky).

The Go package `forms` works over every field of the package `field` of Chapter 1, so the same code runs over $\mathbb{Q}$ with exact fractions and over $\mathbb{F}_p$.

```go file=examples/A2/forms/forms.go region=inertia
for k := 0; k < n; k++ {
    if f.IsZero(b[k][k]) {
        j := k + 1 // look for a later nonzero diagonal entry
        for j < n && f.IsZero(b[j][j]) {
            j++
        }
        if j < n {
            swap(b, p, k, j)
        } else {
            j = k + 1 // look for a nonzero entry in row k
            for j < n && f.IsZero(b[k][j]) {
                j++
            }
            if j == n {
                continue // v_k is orthogonal to v_k, ..., v_n
            }
            addMultiple(f, b, p, k, j, f.One()) // b_kk becomes 2 b_kj
            if f.IsZero(b[k][k]) {
                return nil, nil, ErrCharTwo
            }
        }
    }
    inv := f.Inv(b[k][k])
    for i := k + 1; i < n; i++ {
        if !f.IsZero(b[i][k]) {
            addMultiple(f, b, p, i, k, f.Neg(f.Mul(b[i][k], inv)))
        }
    }
}
```

In characteristic 2 the step "$v_k \leftarrow v_k + v_j$" gives the pivot $2a_{kj} = 0$, and the function returns `ErrCharTwo`. The tests check $P^{\mathsf T}AP = \operatorname{diag}(d)$ for random matrices over $\mathbb{Q}$, $\mathbb{F}_5$ and $\mathbb{F}_7$, with many zero diagonal entries.

::: example ex:form-elimination (Symmetric elimination by hand)
Let $A = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 5 \\ 3 & 5 & 6 \end{pmatrix}$ over $\mathbb{Q}$. The first pivot is 1. Clearing row and column 1 leaves the block $\begin{pmatrix} 0 & -1 \\ -1 & -3 \end{pmatrix}$. Its first diagonal entry is 0 and the second is $-3$, so we swap $v_2$ and $v_3$. This gives $\begin{pmatrix} -3 & -1 \\ -1 & 0 \end{pmatrix}$, and one more step leaves $0 - (-1)^2/(-3) = \frac13$. So $d = (1, -3, \frac13)$. Check: the product $1 \cdot (-3) \cdot \frac13 = -1$ is $\det A$, as it must be, since $\det P = \pm1$ here. @fig:form-elimination shows the steps.
:::

::: figure fig:form-elimination {fig=a2-form-elimination width=0.95}
Symmetric elimination on the matrix of @ex:form-elimination. Each step does a row operation and the same column operation, so every matrix in the row is symmetric and congruent to $A$. Coloured: the pivot of the step. Grey: the entries that the step makes zero. The diagonal of the last matrix is $(1, -3, \frac13)$.
:::

::: check chk:form-orthogonal-bases
Find an orthogonal basis of $\mathbb{R}^2$ for the form $Q(x) = x_1^2 + 6x_1x_2 + 5x_2^2$, and the diagonal matrix in that basis.
:::
