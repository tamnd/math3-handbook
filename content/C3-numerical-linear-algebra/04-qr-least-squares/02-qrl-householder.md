---
title: Householder reflections
---

A1 defined the [[householder-reflection|Householder reflection]] $H = I - 2 v v^{\mathsf T}/(v^{\mathsf T} v)$ with the normal $v$ (@def:householder-reflection). It is symmetric and orthogonal (@prop:orth-householder), and with $v = x - \alpha e_1$ and $\alpha = \pm \lVert x \rVert_2$ it sends $x$ to $\alpha e_1$. A1 also gave Householder QR (@alg:householder-qr). This section adds what a library needs: the scaling of $v$, the cost, and a form of a product of reflections that runs as matrix products.

## The sign and the scaling

The first entry of $v = x - \alpha e_1$ is $x_1 - \alpha$. If $\alpha$ has the sign of $x_1$ and $x$ is close to the direction of $e_1$, this difference cancels. So $\alpha = -\operatorname{sign}(x_1) \lVert x \rVert_2$, and $v_1 = x_1 - \alpha$ is a sum of two numbers of the same sign. @fig:qrl-reflection shows the two choices.

::: figure fig:qrl-reflection {fig=c3-qrl-reflection width=0.9}
The two reflections that send $x = (3, 1)$ to the first axis. The mirror for $+\lVert x \rVert e_1$ (grey) has the normal $x - \lVert x \rVert e_1 = (3 - \sqrt{10}, 1)$, whose first entry is a difference of nearly equal numbers. The mirror for $-\lVert x \rVert e_1$ (accent) has the normal $x + \lVert x \rVert e_1 = (3 + \sqrt{10}, 1)$, formed by an addition. The dashed lines are the mirrors, and the arc of radius $\lVert x \rVert = \sqrt{10}$ joins $x$ to its two images.
:::

Only the direction of $v$ matters, so a library scales it to $v_1 = 1$. Then the vector fits below the diagonal in the place of the entries it makes zero, and only the number
$$ \beta = \frac{2}{v^{\mathsf T} v} = \frac{x_1 - \alpha}{-\alpha} $$ {#eq:qrl-beta}
is stored apart. To see the second form of $\beta$, write $\tilde v = x - \alpha e_1$ before scaling. Then $\tilde v^{\mathsf T} \tilde v = \lVert x \rVert^{2} - 2 \alpha x_1 + \alpha^{2} = 2 \alpha (\alpha - x_1)$, and $v = \tilde v/(x_1 - \alpha)$ gives $v^{\mathsf T} v = 2 \alpha (\alpha - x_1)/(x_1 - \alpha)^{2} = -2 \alpha/(x_1 - \alpha)$. Since $\alpha$ has the sign opposite to $x_1$, $\beta = 1 - x_1/\alpha = 1 + \lvert x_1 \rvert / \lVert x \rVert_2$, so $1 \le \beta \le 2$. The function `House` computes $v$, $\beta$ and $\alpha$:

```go file=examples/C3/qr/qr.go region=house
norm := mat.Norm2(x)
v = append([]float64(nil), x...)
if norm == 0 {
    v[0] = 1
    return v, 0, 0
}
alpha = -norm
if x[0] < 0 {
    alpha = norm
}
v0 := x[0] - alpha // |x[0]| + ||x||, a sum of two numbers of the same sign
for i := range v {
    v[i] /= v0
}
v[0] = 1
beta = -v0 / alpha // = 2 / (vᵀv)
```

For $x = (3, 4)$ it returns $\alpha = -5$, $v = (1, \tfrac12)$ and $\beta = \tfrac85$. The norm is computed by `mat.Norm2` with a scaling by the largest entry, so it overflows only if the norm itself does.

A reflection is applied without forming it. For a vector $y$,
$$ H y = y - \beta v (v^{\mathsf T} y) , $$
an inner product and an update, $4m$ flops for vectors of length $m$. For a matrix $C$ with $p$ columns, $H C = C - \beta v (v^{\mathsf T} C)$ costs $4mp$ flops.

## Householder QR and its cost

::: algorithm alg:qrl-householder-qr (Householder QR)
1. for $k = 1, \dots, n$:
2. | $(v_k, \beta_k, \alpha_k) \leftarrow \operatorname{House}(A(k{:}m, k))$
3. | $A(k{:}m, k{+}1{:}n) \leftarrow A(k{:}m, k{+}1{:}n) - \beta_k v_k (v_k^{\mathsf T} A(k{:}m, k{+}1{:}n))$
4. | $a_{kk} \leftarrow \alpha_k$, and $A(k{+}1{:}m, k) \leftarrow$ the entries $2, \dots, m - k + 1$ of $v_k$
:::

After the loop the upper triangle of $A$ holds $R$, and the part below the diagonal holds the vectors $v_k$ without their leading 1. The matrix $Q = H_1 H_2 \cdots H_n$ is not formed. The product $Q^{\mathsf T} b = H_n \cdots H_1 b$ applies the reflections in the order of the factorization, and $Q y$ applies them in the reverse order. The function `HouseholderQR` keeps the vectors in a list:

```go file=examples/C3/qr/qr.go region=householder-qr
for k := 0; k < n; k++ {
    x := make([]float64, m-k)
    for i := k; i < m; i++ {
        x[i-k] = W.At(i, k)
    }
    v, beta, alpha := House(x)
    h.V[k], h.Beta[k] = v, beta
    W.Set(k, k, alpha)
    for i := k + 1; i < m; i++ {
        W.Set(i, k, 0)
    }
    for j := k + 1; j < n; j++ { // apply I - beta v vᵀ to column j without forming it
        s := 0.0
        for i := k; i < m; i++ {
            s += v[i-k] * W.At(i, j)
        }
        s *= beta
        for i := k; i < m; i++ {
            W.Set(i, j, W.At(i, j)-s*v[i-k])
        }
    }
}
```

@fig:qrl-householder-steps shows the entries that each reflection changes.

::: figure fig:qrl-householder-steps {fig=c3-qrl-householder-steps width=0.95}
Householder QR of a $6 \times 4$ matrix. Each panel shows the matrix after one more reflection. The entries that the reflection changed are shaded (accent), the zeros it made are open and marked 0, the zeros made earlier are open, and the entries it did not touch are grey. Reflection $k$ changes rows $k$ to 6 of columns $k$ to 4.
:::

::: proposition prop:qrl-householder-cost (Cost of Householder QR)
Householder QR of an $m \times n$ matrix, $m \ge n$, takes $2 m n^{2} - \tfrac{2}{3} n^{3}$ flops to leading order. Forming the first $n$ columns of $Q$ from the stored vectors takes another $2 m n^{2} - \tfrac{2}{3} n^{3}$ flops.
:::

::: proof
Step $k$ applies a reflection of length $m - k + 1$ to $n - k$ columns, at $4 (m - k + 1)$ flops per column. The vector itself costs $O(m)$ flops. Put $j = k - 1$; to leading order the sum is
$$ \sum_{j = 0}^{n - 1} 4 (m - j)(n - j) = 4 \sum_{j = 0}^{n - 1} \bigl( m n - (m + n) j + j^{2} \bigr) \approx 4 \Bigl( m n^{2} - (m + n) \frac{n^{2}}{2} + \frac{n^{3}}{3} \Bigr) = 2 m n^{2} - \frac{2}{3} n^{3} . $$
To form $Q(:, 1{:}n)$, start from the first $n$ columns of $I_m$ and apply $H_n, \dots, H_1$ in this order. When $H_k$ is applied, the columns $1, \dots, k - 1$ are still those of $I_m$ in the rows $k, \dots, m$, where they are 0, and $H_k$ leaves them alone. So $H_k$ acts on $n - k + 1$ columns of length $m - k + 1$, and the same sum results.
:::

For a square matrix, $R$ costs $\tfrac43 n^{3}$ flops, twice the cost of LU. Gram-Schmidt costs $2 m n^{2}$ flops for $Q$ and $R$ together. When $m \gg n$, Householder QR costs about as much for $R$ alone.

## The WY form

Each reflection is a level 2 operation: it reads the whole active block once and does 4 flops per entry. Chapter 3 explained why such operations run far below the peak speed of a computer (@prop:luc-blas-ratio). The remedy is the same as for LU: collect $b$ reflections and apply them together as matrix products.

::: definition def:qrl-wy (WY form)
Let $Q = H_1 H_2 \cdots H_b$ be a product of Householder reflections $H_k = I - \beta_k v_k v_k^{\mathsf T}$ of order $m$. A **WY representation** of $Q$ is a pair of $m \times b$ matrices $W$ and $Y$ with $Q = I - W Y^{\mathsf T}$. The **compact WY form** is $Q = I - Y T Y^{\mathsf T}$ with $Y = [v_1 \; \cdots \; v_b]$ and $T$ upper triangular of order $b$.
:::

::: proposition prop:qrl-wy (The compact WY form)
Let $Y_1 = [v_1]$ and $T_1 = [\beta_1]$. For $k = 2, \dots, b$ let $Y_k = [Y_{k - 1} \; v_k]$ and
$$ T_k = \begin{pmatrix} T_{k - 1} & -\beta_k T_{k - 1} Y_{k - 1}^{\mathsf T} v_k \\ 0 & \beta_k \end{pmatrix} . $$ {#eq:qrl-wy}
Then $H_1 \cdots H_k = I - Y_k T_k Y_k^{\mathsf T}$ for every $k$. If $v_k$ has zeros in its first $k - 1$ entries and a 1 in entry $k$, as in Householder QR, then $Y_b$ is unit lower trapezoidal.
:::

::: proof
For $k = 1$, $I - Y_1 T_1 Y_1^{\mathsf T} = I - \beta_1 v_1 v_1^{\mathsf T} = H_1$. Assume the claim for $k - 1$, and write $Q_{k - 1} = I - Y T Y^{\mathsf T}$ with $Y = Y_{k - 1}$ and $T = T_{k - 1}$. Then
$$ Q_{k - 1} H_k = (I - Y T Y^{\mathsf T})(I - \beta_k v_k v_k^{\mathsf T}) = I - Y T Y^{\mathsf T} - \beta_k v_k v_k^{\mathsf T} + \beta_k Y T Y^{\mathsf T} v_k v_k^{\mathsf T} . $$
Put $z = -\beta_k T Y^{\mathsf T} v_k$. The block product
$$ \begin{pmatrix} Y & v_k \end{pmatrix} \begin{pmatrix} T & z \\ 0 & \beta_k \end{pmatrix} \begin{pmatrix} Y^{\mathsf T} \\ v_k^{\mathsf T} \end{pmatrix} = Y T Y^{\mathsf T} + Y z v_k^{\mathsf T} + \beta_k v_k v_k^{\mathsf T} $$
has $Y z v_k^{\mathsf T} = -\beta_k Y T Y^{\mathsf T} v_k v_k^{\mathsf T}$. So $I$ minus this product is $Q_{k - 1} H_k$. The zero pattern of $Y_b$ is that of its columns.
:::

To apply $Q^{\mathsf T} = I - Y T^{\mathsf T} Y^{\mathsf T}$ to the trailing block $C$ of size $m \times p$, compute $Y^{\mathsf T} C$, then $T^{\mathsf T}$ times the result, then $C - Y(\cdot)$. These are three matrix products, with about $4 m b p$ flops in all, the same count as $b$ separate reflections. Blocked QR in LAPACK factors a panel of $b$ columns by reflections, builds $T$ by @eq:qrl-wy, and updates the rest of the matrix by these products. @fig:qrl-wy shows the shapes.

::: figure fig:qrl-wy {fig=c3-qrl-wy width=0.95}
The compact WY form of a product of $b = 4$ reflections of order 12. The matrix $Y$ (left) is unit lower trapezoidal: the diagonal 1s are dark, the stored entries below are accent, and the zeros above are open. $T$ (middle) is upper triangular of order 4. Their product $Y T Y^{\mathsf T}$ (right) fills the whole $12 \times 12$ matrix, so $Q = I - Y T Y^{\mathsf T}$ is stored in the 38 entries of $Y$ below its diagonal and the 10 entries of $T$, 48 numbers instead of 144.
:::

The function `WY` builds $Y$ and $T$ by @eq:qrl-wy:

```go file=examples/C3/qr/qr.go region=compact-wy
for k := 0; k < n; k++ {
    // T_k = [T_{k-1}, -beta_k T_{k-1} Y_{k-1}ᵀ v_k; 0, beta_k]
    z := make([]float64, k) // Y_{k-1}ᵀ v_k
    for j := 0; j < k; j++ {
        s := 0.0
        for i := k; i < m; i++ {
            s += Y.At(i, j) * Y.At(i, k)
        }
        z[j] = s
    }
    for i := 0; i < k; i++ {
        s := 0.0
        for j := i; j < k; j++ {
            s += T.At(i, j) * z[j]
        }
        T.Set(i, k, -h.Beta[k]*s)
    }
    T.Set(k, k, h.Beta[k])
}
```

The inner product $Y_{k - 1}^{\mathsf T} v_k$ starts at row $k$, because $v_k$ is 0 above. The test `TestWY` factors a random $12 \times 4$ matrix and compares $I - Y T Y^{\mathsf T}$ with $Q$ formed from the reflections. The largest difference is $1.5 \cdot 10^{-16}$.

::: check chk:qrl-householder
1. Compute $v$, $\beta$ and $\alpha$ of `House` for $x = (-3, 4)$.
2. Why is $1 \le \beta \le 2$?
3. How many flops does Householder QR of a $1000 \times 1000$ matrix take, and how many does LU take?
:::
