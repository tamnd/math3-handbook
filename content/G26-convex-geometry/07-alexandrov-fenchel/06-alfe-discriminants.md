---
title: Determinants and permanents
---

## Rules for mixed discriminants

The method of @sec:alfe-proof also works for the mixed discriminants of @def:mixv-mixed-discriminant. Here the matrices are smaller, and the facets are replaced by the deletion of a row and a column. In this section all matrices are real $k \times k$ matrices, $e_1, \dots, e_k$ are the unit vectors of $\mathbb{R}^k$, and $A^{(i)}$ is the matrix $A$ without row $i$ and column $i$. For two indices $i \ne j$, $A^{(ij)}$ is $A$ without rows and columns $i$ and $j$.

::: lemma lem:alfe-discriminant-rules (Rules for mixed discriminants) {lean="none: Mathlib has no mixed discriminant"}
Let $A_1, \dots, A_k$ be $k \times k$ matrices.

1. $k! \, D(A_1, \dots, A_k) = \sum_\sigma \det\big[ A_{\sigma(1)} e_1 \,|\, \dots \,|\, A_{\sigma(k)} e_k \big]$, the sum over all permutations $\sigma$. So $D$ is linear in each matrix.
2. $D(T^{\mathsf T} A_1 T, \dots, T^{\mathsf T} A_k T) = \det(T)^2 \, D(A_1, \dots, A_k)$ for each $k \times k$ matrix $T$.
3. If $k \ge 2$, then $D(e_i e_i^{\mathsf T}, A_2, \dots, A_k) = \frac1k D(A_2^{(i)}, \dots, A_k^{(i)})$.
4. If $A_1, \dots, A_k$ are positive semidefinite, then $D(A_1, \dots, A_k) \ge 0$. If they are positive definite, then $D(A_1, \dots, A_k) > 0$.
:::

::: proof

1. Column $j$ of $\sum_i \lambda_i A_i$ is $\sum_i \lambda_i A_i e_j$. The determinant is linear in each column (@thm:det-formula), so $\det(\sum_i \lambda_i A_i)$ is the sum of $\lambda_{i_1} \cdots \lambda_{i_k} \det[A_{i_1} e_1 | \dots | A_{i_k} e_k]$ over all $i_1, \dots, i_k$. The coefficient of $\lambda_1 \cdots \lambda_k$ is the sum in part 1. By @def:mixv-mixed-discriminant it is also $k! \, D(A_1, \dots, A_k)$, since $k!$ index lists give this product. Each term is linear in each $A_i$.
2. $\det(\sum_i \lambda_i T^{\mathsf T} A_i T) = \det(T)^2 \det(\sum_i \lambda_i A_i)$. Compare the coefficients.
3. A permutation matrix $T$ with $T e_1 = e_i$ reduces the claim to $i = 1$, by part 2. In $e_1 e_1^{\mathsf T}$ only column $1$ is not zero, and it is $e_1$. So column $1$ of $\lambda_1 e_1 e_1^{\mathsf T} + \sum_{l \ge 2} \lambda_l A_l$ is $\lambda_1 e_1 + \sum_{l \ge 2} \lambda_l A_l e_1$, and the other columns do not contain $\lambda_1$. By linearity in column $1$ and @prop:cofactor-expansion, the determinant is $\lambda_1 \det(\sum_{l \ge 2} \lambda_l A_l^{(1)}) + \det(\sum_{l \ge 2} \lambda_l A_l)$. The coefficient of $\lambda_1 \lambda_2 \cdots \lambda_k$ is $k! \, D(e_1 e_1^{\mathsf T}, A_2, \dots, A_k)$ on the left and $(k - 1)! \, D(A_2^{(1)}, \dots, A_k^{(1)})$ on the right.
4. First let $A_i = v_i v_i^{\mathsf T}$. Then $A_{\sigma(j)} e_j = (v_{\sigma(j)})_j \, v_{\sigma(j)}$, and with $V = [v_1 | \dots | v_k]$ part 1 gives
   $$ k! \, D = \sum_\sigma \operatorname{sgn}(\sigma) \prod_j (v_{\sigma(j)})_j \, \det V = \det(V)^2 \ge 0 . $$
   By @thm:spectral-real, a positive semidefinite matrix is a sum $\sum_l \mu_l q_l q_l^{\mathsf T}$ with $\mu_l \ge 0$, so it is a sum of matrices $v v^{\mathsf T}$. By part 1, $D(A_1, \dots, A_k)$ is a sum of terms $\ge 0$. If all $A_i$ are positive definite, choose $\varepsilon > 0$ below all their eigenvalues. Then $A_i - \varepsilon I$ is positive semidefinite, and the expansion of $D(\varepsilon I + (A_1 - \varepsilon I), \dots)$ gives $D \ge D(\varepsilon I, \dots, \varepsilon I) = \varepsilon^k > 0$.
:::

## Alexandrov's inequality for mixed discriminants

First a numeric case with $k = 2$. Here $2D(A, B) = \det(A + B) - \det A - \det B$. Let
$$ X = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix} , \quad Y = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} , \quad Z = \begin{pmatrix} 3 & 1 \\ 1 & 1 \end{pmatrix} . $$
Then $\det(Z + Y) = 6$, so $D(Z, Y) = (6 - 2 - 1)/2 = 3/2$, and $D(Z, Y)^2 = 9/4 \ge D(Z, Z) D(Y, Y) = 2$. The matrix $X$ is not positive semidefinite. Here $D(X, Y) = (-3 + 3 - 1)/2 = -1/2$, and $1/4 \ge D(X, X) D(Y, Y) = -3$. The program below computes these mixed discriminants with exact fractions, by the alternating sum after @def:mixv-mixed-discriminant.

```go file=examples/G26/alexandrov/alexandrov.go region=discriminant
// MixedDiscriminant returns D(A_1, ..., A_k) for k integer matrices of size
// k x k, exactly, by k! D = sum over nonempty J of (-1)^(k-|J|) det(sum of
// A_j for j in J).
func MixedDiscriminant(As [][][]int64) *big.Rat {
    k := len(As)
    total := new(big.Int)
    for J := 1; J < 1<<k; J++ {
        S := make([][]*big.Int, k)
        for r := 0; r < k; r++ {
            S[r] = make([]*big.Int, k)
            for c := 0; c < k; c++ {
                S[r][c] = new(big.Int)
            }
        }
        size := 0
        for j := 0; j < k; j++ {
            if J>>j&1 == 1 {
                size++
                for r := 0; r < k; r++ {
                    for c := 0; c < k; c++ {
                        S[r][c].Add(S[r][c], big.NewInt(As[j][r][c]))
                    }
                }
            }
        }
        d := detInt(S)
        if (k-size)%2 == 1 {
            d.Neg(d)
        }
        total.Add(total, d)
    }
    fact := big.NewInt(1)
    for i := 2; i <= k; i++ {
        fact.Mul(fact, big.NewInt(int64(i)))
    }
    return new(big.Rat).SetFrac(total, fact)
}
```

::: theorem thm:alfe-mixed-discriminants (Alexandrov's inequality for mixed discriminants) {lean="none: Mathlib has no mixed discriminant"}
Let $k \ge 2$, let $X$ be a symmetric $k \times k$ matrix, and let $Y, C_3, \dots, C_k$ be positive semidefinite. Then
$$ D(X, Y, C_3, \dots, C_k)^2 \ge D(X, X, C_3, \dots, C_k) \, D(Y, Y, C_3, \dots, C_k) . $$
:::

The plan of the proof has four steps.

1. By part 2 of @lem:alfe-discriminant-rules, we may take $C_3 = I$, and we study the form $Q(X_1, X_2) = D(X_1, X_2, I, C_4, \dots, C_k)$.
2. A rotation makes $X$ diagonal. On diagonal matrices $Q$ has a matrix $M$, and the theorem for $k - 1$ gives $\langle Ax, Ax \rangle_p \ge \langle x, Ax \rangle_p$.
3. The entries of $M$ off the diagonal are positive, and @lem:alfe-perron with the eigenvector $(1, \dots, 1)$ gives condition 3 of @lem:alfe-hyperbolic with $w = I$.
4. Condition 4 then gives the inequality, and a limit gives the semidefinite case.

::: proof
We use induction on $k$. By part 1 of @lem:alfe-discriminant-rules both sides are polynomials in the entries. So it is enough to prove the theorem for positive definite $Y, C_3, \dots, C_k$, and to replace each of them by itself plus $\varepsilon I$ in general, with $\varepsilon \to 0$.

*The case $k = 2$.* By @thm:spectral-real, $Y = R \Lambda R^{\mathsf T}$ with $R$ orthogonal and $\Lambda$ diagonal with positive entries. For $T = R \Lambda^{-1/2}$ we get $T^{\mathsf T} Y T = I$. By part 2 both sides of the inequality change by the factor $\det(T)^4$, so we may assume $Y = I$. Then $\det(\lambda_1 X + \lambda_2 I) = \lambda_1^2 \det X + \lambda_1 \lambda_2 \operatorname{tr} X + \lambda_2^2$, so $D(X, I) = \operatorname{tr}(X)/2$ and $D(I, I) = 1$. For $X$ with the rows $(a, b)$ and $(b, c)$,
$$ D(X, I)^2 - D(X, X) D(I, I) = \tfrac14 (a + c)^2 - (ac - b^2) = \tfrac14 (a - c)^2 + b^2 \ge 0 . $$

*Step 1.* Let $k \ge 3$, and assume the theorem for $k - 1$. As in the case $k = 2$, a congruence makes $C_3 = I$, and it keeps the other matrices positive definite. Let $C' = (C_4, \dots, C_k)$ and $Q(X_1, X_2) = D(X_1, X_2, I, C')$ on the space of symmetric matrices. Then $Q(I, I) > 0$ and $Q(Y, Y) > 0$ by part 4. We show condition 3 of @lem:alfe-hyperbolic with $w = I$, that is, $Q(X, I)^2 \ge Q(X, X) Q(I, I)$. Then condition 4 gives the theorem.

*Step 2.* Write $X = R \Lambda R^{\mathsf T}$ with $R$ orthogonal. Part 2 with $T = R$ changes $X$ to $\Lambda$, keeps $I$, and changes $C'$ to positive definite matrices. So we may assume that $X = \operatorname{diag}(x)$ for a vector $x \in \mathbb{R}^k$. Let $E_i = e_i e_i^{\mathsf T}$ and $M_{ij} = D(E_i, E_j, I, C')$. Then $Q(\operatorname{diag}(x), \operatorname{diag}(y)) = x^{\mathsf T} M y$. By part 3 used twice,
$$ M_{ii} = 0 , \qquad M_{ij} = \frac{D(I^{(ij)}, C'^{(ij)})}{k(k - 1)} > 0 \ \text{ for } i \ne j , $$
where $C'^{(ij)}$ is the list of the matrices $C_l^{(ij)}$. These are principal submatrices of positive definite matrices, so they are positive definite, and part 4 applies. Let $\mathbf{1} = (1, \dots, 1)$, so that $\operatorname{diag}(\mathbf 1) = I$. Then $p_i = (M \mathbf 1)_i = D(E_i, I, I, C') > 0$. Let $P$ be diagonal with the entries $p_i$, and $A = P^{-1} M$. Then $A \mathbf 1 = \mathbf 1$. Now
$$ (Mx)_i = D(E_i, \operatorname{diag}(x), I, C') = \tfrac1k D(\operatorname{diag}(x)^{(i)}, I^{(i)}, C'^{(i)}) . $$
The theorem for $k - 1$ and part 3 give
$$ (Mx)_i^2 \ge \tfrac1k D(\operatorname{diag}(x)^{(i)}, \operatorname{diag}(x)^{(i)}, C'^{(i)}) \cdot \tfrac1k D(I^{(i)}, I^{(i)}, C'^{(i)}) = D(E_i, \operatorname{diag}(x), \operatorname{diag}(x), C') \, p_i . $$
Divide by $p_i$ and add over $i$. Since $\sum_i E_i = I$, the sum on the right is $D(I, \operatorname{diag}(x), \operatorname{diag}(x), C') = x^{\mathsf T} M x$. So $\langle Ax, Ax \rangle_p \ge \langle x, Ax \rangle_p$, and each eigenvalue of $A$ is $\ge 1$ or $\le 0$.

*Step 3.* The matrix $S = P^{-1/2} M P^{-1/2}$ is symmetric with positive entries off the diagonal, so it is irreducible, and $P^{1/2} \mathbf 1$ is a positive eigenvector for the eigenvalue $1$. By @lem:alfe-perron, $1$ is the largest eigenvalue, and it is simple. So $S$ has exactly one positive eigenvalue. By condition 5 of @lem:alfe-hyperbolic and the remark on changes of variables after it, the form $x^{\mathsf T} M y$ has one positive direction. Condition 3 with $w = \mathbf 1$ gives $Q(X, I)^2 \ge Q(X, X) Q(I, I)$ for $X = \operatorname{diag}(x)$.

*Step 4.* By Step 1, this proves the theorem for positive definite $Y, C_3, \dots, C_k$, and the limit gives the rest.
:::

## Permanents

For vectors $b_1, \dots, b_k \in \mathbb{R}^k$, write $\operatorname{per}(b_1, \dots, b_k)$ for the permanent of the matrix with the rows $b_i$, as in @prop:mixv-boxes. The determinant of $\sum_i \lambda_i \operatorname{diag}(b_i)$ is $\prod_j (\sum_i \lambda_i b_{ij})$, and its coefficient at $\lambda_1 \cdots \lambda_k$ is the permanent. So
$$ k! \, D(\operatorname{diag}(b_1), \dots, \operatorname{diag}(b_k)) = \operatorname{per}(b_1, \dots, b_k) . $$ {#eq:alfe-per}

::: corollary cor:alfe-permanent (An inequality for permanents) {lean="none: Mathlib has Matrix.permanent but no mixed discriminant"}
Let $b_1, \dots, b_k \in \mathbb{R}^k$, and let the entries of $b_2, \dots, b_k$ be $\ge 0$. Then
$$ \operatorname{per}(b_1, b_2, b_3, \dots, b_k)^2 \ge \operatorname{per}(b_1, b_1, b_3, \dots, b_k) \, \operatorname{per}(b_2, b_2, b_3, \dots, b_k) . $$
:::

::: proof
Apply @thm:alfe-mixed-discriminants to $X = \operatorname{diag}(b_1)$, $Y = \operatorname{diag}(b_2)$ and $C_i = \operatorname{diag}(b_i)$, and use @eq:alfe-per. A diagonal matrix with entries $\ge 0$ is positive semidefinite.
:::

If also the entries of $b_1$ are $\ge 0$, the corollary follows from @thm:alfe-main for the boxes of @prop:mixv-boxes. For the rows $a_1 = (1, 2, 0)$, $a_2 = (3, 1, 1)$ and $a_3 = (2, 0, 5)$ we get $\operatorname{per}(a_1, a_2, a_3) = 39$, $\operatorname{per}(a_1, a_1, a_3) = 20$ and $\operatorname{per}(a_2, a_2, a_3) = 34$, and $39^2 = 1521 \ge 680$. The program finds $39$ and $D(\operatorname{diag}(a_1), \operatorname{diag}(a_2), \operatorname{diag}(a_3)) = 13/2 = 39/3!$.

A matrix with entries $\ge 0$ is doubly stochastic if each row and each column has the sum $1$. Van der Waerden asked whether each doubly stochastic $k \times k$ matrix has a permanent of at least $k!/k^k$, with equality only for the matrix with all entries $1/k$. Falikman proved the bound in 1981 [@falikman1981]. In the same year Egorychev gave a proof of the bound and of the case of equality with Alexandrov's inequality [@egorychev1981]. We take these facts from [@chanpak2024, Section 10.6] and did not open the two papers. @exr:alfe-waerden proves the cases $k = 2$ and $k = 3$.

::: check chk:alfe-discriminants

1. Compute $D(I, I, I)$ for $k = 3$ from part 1 of @lem:alfe-discriminant-rules, and check it with $D(A, \dots, A) = \det A$.
2. Use part 3 to compute $D(E_1, E_2, I)$ for $k = 3$.
3. In @cor:alfe-permanent, why may the entries of $b_1$ have any sign, but those of $b_2$ not?
:::
