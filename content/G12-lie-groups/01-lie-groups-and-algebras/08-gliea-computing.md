---
title: Computing a Lie algebra
---

A9 computes with a Lie algebra that is given by a basis (@alg:lalg-structure-constants). New here is the step before it: a program finds the basis from the equations of the group.

Let $S_1, \dots, S_r$ be real $n \times n$ matrices, and let $G$ be the group of all $A \in GL(n, \mathbb{R})$ with $A^{\mathsf{T}} S_i A = S_i$ for all $i$. No $S_i$ has to be invertible. $G$ is a closed subgroup, so it is a matrix Lie group (@thm:lgp-closed-subgroup).

::: proposition prop:gliea-null-space (The Lie algebra is a null space) {lean="none: the statement uses the Lie algebra of a matrix group, which this library has not defined yet"}
The Lie algebra of $G$ is $\mathfrak{g} = \{ X \in M(n, \mathbb{R}) : X^{\mathsf{T}} S_i + S_i X = 0 \text{ for } i = 1, \dots, r \}$.
:::

::: proof
By @thm:lgp-closed-subgroup, $X \in \mathfrak{g}$ exactly if $e^{tX^{\mathsf{T}}} S_i \, e^{tX} = S_i$ for all $i$ and $t$. The derivative at $t = 0$ is $X^{\mathsf{T}} S_i + S_i X = 0$. Conversely, let $X^{\mathsf{T}} S_i = -S_i X$. Then $(X^{\mathsf{T}})^k S_i = S_i(-X)^k$ for all $k$, so $e^{tX^{\mathsf{T}}} S_i = S_i e^{-tX}$, and $X \in \mathfrak{g}$.
:::

These are linear equations for the $n^2$ entries of $X$, with rational coefficients if the $S_i$ are rational.

::: algorithm alg:gliea-lie-algebra (The Lie algebra of the group of given forms)
Input: rational $n \times n$ matrices $S_1, \dots, S_r$. Output: a basis of $\mathfrak{g}$, its structure constants, its center, and its Killing form with the signature.

1. For each $i$ and each place $(j, l)$ write down the equation $\sum_k (S_i)_{kl} X_{kj} + \sum_k (S_i)_{jk} X_{kl} = 0$.
2. Find a basis $B_1, \dots, B_d$ of the null space by row reduction over $\mathbb{Q}$.
3. Compute the structure constants $c_{ij}^k$ by @alg:lalg-structure-constants.
4. The center consists of the $\sum_i x_iB_i$ with $\sum_i x_i c_{ij}^k = 0$ for all $j$ and $k$. Find it as a null space.
5. Compute the matrix of the Killing form by @alg:kill-gram, and its signature by @alg:kill-signature.
:::

Step 3 always succeeds, since $\mathfrak{g}$ is closed under the bracket. The work is in step 2: a row reduction with $n^2$ unknowns takes on the order of $n^6$ operations. The package builds the equations and passes them to the null space.

```go file=examples/G12/liealgebra/liealgebra.go region=algebra
func Algebra(n int, equations ...Matrix) []Matrix {
    all := Matrix{}
    for _, e := range equations {
        all = append(all, e...)
    }
    basis := []Matrix{}
    for _, v := range NullSpace(all, n*n) {
        x := New(n, n)
        for i := range v {
            x[i/n][i%n].Set(v[i])
        }
        basis = append(basis, x)
    }
    return basis
}
```

Further linear equations are allowed, for example $\operatorname{tr} X = 0$ for $SL$. A complex form on $\mathbb{C}^n = \mathbb{R}^{2n}$ is a pair of real ones, its real and its imaginary part. The two together force $A$ to be complex linear, if the form is nondegenerate. For instance, $h(Av, Aw) = h(v, w)$ for a Hermitian form $h$ gives $h(iAv - A(iv), Aw) = 0$ for all $w$. So $U(n)$, $O(n, \mathbb{C})$ and $Sp(2n, \mathbb{C})$ are groups of two real forms, and $Sp(n)$ of four. The tests confirm the dimensions of @prop:gliea-classical-dimensions for all sizes up to $5$. The table shows more output. In the last four rows a basis of matrices is given, and the program starts at step 3.

| group | dimension | dimension of the center | signature of $\kappa$ |
| --- | --- | --- | --- |
| $SU(2)$, $SO(3)$ | $3$ | $0$ | $(0, 3)$ |
| $SL(2, \mathbb{R})$ | $3$ | $0$ | $(2, 1)$ |
| $U(2)$ | $4$ | $1$ | $(0, 3)$ |
| $SO(1, 3)$ | $6$ | $0$ | $(3, 3)$ |
| $ax + b$ | $2$ | $0$ | $(1, 0)$ |
| $\mathrm{Heis}$ | $3$ | $1$ | $(0, 0)$ |
| $E(2)$ | $3$ | $0$ | $(0, 1)$ |
| Poincaré group | $10$ | $0$ | $(3, 3)$ |

The algebra of $E(2)$ and that of $SO(3)$ have the same dimension, and the signature tells them apart. The output says nothing about the components of $G$ or about its shape.

::: check chk:gliea-computing
1. Which group does the form $S = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ on $\mathbb{R}^2$ have, and what is the dimension of its Lie algebra?
2. How many unknowns and how many equations does step 1 have for $Sp(5)$ as a group of real matrices?
3. Two groups have the same row in such a table. Must their Lie algebras be isomorphic?
:::
