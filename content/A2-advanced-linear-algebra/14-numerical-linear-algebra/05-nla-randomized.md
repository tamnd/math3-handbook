---
title: Randomized methods
---

By the theorem of Eckart and Young (@thm:eckart-young) the best approximation of rank $k$ of an $m \times n$ matrix $A$ comes from its SVD and has the error $\sigma_{k + 1}$ in the 2-norm. A full SVD costs about $mn^2$ operations, too many when $A$ has millions of rows and we want only $k = 20$ terms. A1 met a faster way in @exr:svd-randomized. Here we see why it works.

The idea is to sample the range of $A$. Draw an $n \times \ell$ matrix $\Omega$ with independent standard normal entries, $\ell = k + p$ with a small oversampling $p$, and form $Y = A \Omega$. Its columns are random combinations of the columns of $A$, and they lean toward the directions where $A$ stretches most. Let $Q$ be an $m \times \ell$ matrix with orthonormal columns and the same column space as $Y$. Then $A \approx Q Q^{\mathsf T} A$, and the SVD of the small $\ell \times n$ matrix $B = Q^{\mathsf T} A = \tilde{U} \Sigma V^{\mathsf T}$ gives $A \approx (Q \tilde{U}) \Sigma V^{\mathsf T}$. The cost is two products with $A$ and $O((m + n) \ell^2)$ more.

```go file=examples/A2/rsvd/rsvd.go region=range
n := len(a[0])
omega := make(svd.Matrix, n) // n x l, independent N(0, 1) entries
for i := range omega {
    omega[i] = make([]float64, l)
    for j := range omega[i] {
        omega[i][j] = rng.NormFloat64()
    }
}
y := orth(mul(a, omega)) // l samples of the range of a
at := svd.Transpose(a)
for step := 0; step < q; step++ { // y = orth(a a^T y)
    y = orth(mul(a, orth(mul(at, y))))
}
```

::: proposition prop:nla-range-exact (Exact rank) {lean="none: the statement uses a random matrix with independent standard normal entries, and Mathlib has no theorem on the rank of such a matrix"}
If $A$ has rank $k$ and $\Omega$ is $n \times k$ with independent standard normal entries, then with probability 1 the column space of $A \Omega$ is the column space of $A$, and $Q Q^{\mathsf T} A = A$.
:::

::: proof
Write the reduced SVD $A = U_k \Sigma_k V_k^{\mathsf T}$ with $U_k$ of size $m \times k$ and $V_k$ of size $n \times k$. Then $A \Omega = U_k \Sigma_k (V_k^{\mathsf T} \Omega)$. The entries of the $k \times k$ matrix $V_k^{\mathsf T} \Omega$ are again independent standard normal, since $V_k$ has orthonormal columns. Its determinant is a nonzero polynomial in these entries, so it vanishes with probability 0. So $V_k^{\mathsf T} \Omega$ is invertible, and $A \Omega$ has the column space of $U_k$, which is that of $A$. Then $QQ^{\mathsf T}$ is the orthogonal projection onto it, and it fixes every column of $A$.
:::

A matrix of full rank whose singular values fall fast is near a matrix of rank $k$, and the same sampling then nearly works. N. Halko, P.-G. Martinsson and J. Tropp proved [@halko2011], Theorem 10.6, that for $p \ge 2$ the mean error over the random $\Omega$ satisfies
$$ \mathbb{E} \, \lVert A - Q Q^{\mathsf T} A \rVert_2 \le \left( 1 + \sqrt{\frac{k}{p - 1}} \right) \sigma_{k + 1} + \frac{e \sqrt{k + p}}{p} \left( \sum_{j > k} \sigma_j^2 \right)^{1/2} . $$ {#eq:nla-halko}
So a few extra samples bring the error within a modest factor of the best possible $\sigma_{k + 1}$, unless the tail $\sum_{j > k} \sigma_j^2$ is large. When the singular values fall slowly, $q$ power steps help: sample $(A A^{\mathsf T})^q A$ instead of $A$. Its singular values are $\sigma_j^{2q + 1}$, so the tail shrinks much faster. Each power step costs two more products, and the code orthonormalizes between them to keep the small singular values from being lost to rounding. @fig:nla-rsvd-error shows the error for $k = 10$ as $p$ grows.

::: figure fig:nla-rsvd-error {fig=a2-nla-rsvd-error width=0.95}
The error $\lVert A - QQ^{\mathsf T} A \rVert_2$ divided by $\sigma_{11}$ for a $200 \times 150$ matrix with $\sigma_j = 0.85^{j - 1}$, target rank $k = 10$ and oversampling $p$, as the mean over 20 draws of $\Omega$. Dots: no power step. Circles: one power step. Dashed: the bound @eq:nla-halko. Solid: $\sigma_{k + p + 1} / \sigma_{11}$, the least error of any $k + p$ columns.
:::

The methods of this section give an answer that is right with high probability, not with certainty. The error can be estimated cheaply after the fact, from the norms of $(I - QQ^{\mathsf T}) A \omega$ for a few more random vectors $\omega$, so a program can check its own answer and draw more samples if needed.

::: check chk:nla-randomized
1. A $10^6 \times 10^4$ matrix has rank 30. How many random samples does @prop:nla-range-exact need?
2. Why can no choice of $Q$ with $\ell$ columns make $\lVert A - QQ^{\mathsf T} A \rVert_2$ smaller than $\sigma_{\ell + 1}$?
3. What are the singular values of $(A A^{\mathsf T})^2 A$ if those of $A$ are $1, 0.9, 0.8$?
:::
