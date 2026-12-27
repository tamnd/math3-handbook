---
title: A matrix with three diagonals
---

Take the matrix of size $n$ with the number $\frac52$ on the diagonal, $-1$ on the two neighboring diagonals, and $0$ everywhere else:
$$ T_4 = \begin{pmatrix} \frac52 & -1 & 0 & 0 \\ -1 & \frac52 & -1 & 0 \\ 0 & -1 & \frac52 & -1 \\ 0 & 0 & -1 & \frac52 \end{pmatrix} . $$
Let $D_n$ be its determinant. How does $D_n$ grow with $n$?

For this matrix we can compute everything. Put $D_0 = 1$, and note that $D_1 = \frac52$. The expansion along the first row, and then along the first column of the second minor, gives
$$ D_n = \tfrac52 D_{n-1} - D_{n-2} , \qquad n \ge 2 . $$ {#eq:tplz-recursion}
The solutions of this recursion are the combinations of $\lambda^n$ for the two roots of $\lambda^2 - \frac52 \lambda + 1 = 0$. These are $\lambda = 2$ and $\lambda = \frac12$. The two starting values give
$$ D_n = \tfrac43 \, 2^n - \tfrac13 \, 2^{-n} = \tfrac43 \, 2^n \big( 1 - 2^{-2n-2} \big) . $$ {#eq:tplz-opening-formula}

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $D_n$ | 2.5 | 5.25 | 10.625 | 21.3125 | 42.65625 | 85.328125 |
| $D_n / D_{n-1}$ | 2.5 | 2.1 | 2.0238 | 2.0059 | 2.0015 | 2.0004 |
| $D_n / 2^n$ | 1.25 | 1.3125 | 1.3281 | 1.3320 | 1.3330 | 1.3333 |

So the determinants grow like $\frac43 \cdot 2^n$ (@fig:tplz-ratios). The quotient of two consecutive determinants tends to 2, and $D_n / 2^n$ tends to $\frac43$.

::: figure fig:tplz-ratios {fig=n24-tplz-ratios width=0.8}
The numbers $D_n / 2^n$ for $n = 1, \dots, 8$. The dashed line is at the height $\frac43$.
:::

Where do the numbers 2 and $\frac43$ come from? The matrix does not show them, and for a matrix with five diagonals the recursion is much longer. The answer of this chapter reads both numbers from one function on the circle.

## The symbol

The circle is $\mathbb{T} = \{ z \in \mathbb{C} : |z| = 1 \}$ with the normalized measure $dm = \frac{d\theta}{2\pi}$, where $z = e^{i\theta}$. The whole circle has the measure 1, and the integral $\int f \, dm$ is the mean of $f$. For $a \in L^1(\mathbb{T})$ the numbers
$$ a_k = \int a(z) \, z^{-k} \, dm = \frac{1}{2\pi} \int_0^{2\pi} a(e^{i\theta}) \, e^{-ik\theta} \, d\theta , \qquad k \in \mathbb{Z} , $$ {#eq:tplz-coefficients}
are its Fourier coefficients. We write $a_k$ in place of $\hat a(k)$ in this chapter.

::: definition def:tplz-determinant (Toeplitz determinant)
Let $a \in L^1(\mathbb{T})$ and $n \ge 1$. The matrix $T_n(a) = (a_{j-k})_{0 \le j, k \le n-1}$ is the Toeplitz matrix of size $n$ with the symbol $a$. The number $D_n(a) = \det T_n(a)$ is a **Toeplitz determinant** of $a$. We put $D_0(a) = 1$.
:::

The entry in row $j$ and column $k$ depends only on $j - k$, so the entries are constant along each parallel to the diagonal. The matrix of the opening has $a_0 = \frac52$ and $a_1 = a_{-1} = -1$. Its symbol is
$$ a(z) = \tfrac52 - z - \tfrac1z , \qquad a(e^{i\theta}) = \tfrac52 - 2\cos\theta . $$ {#eq:tplz-opening-symbol}
It is positive, with the smallest value $\frac12$ and the largest value $\frac92$.

Two limit theorems of Gábor Szegő answer our question for a large class of symbols. The first one is from 1915 [@szego1915]. For $a \ge 0$ the quotient $D_n / D_{n-1}$ tends to the geometric mean of $a$,
$$ G(a) = \exp\Big( \int \log a \, dm \Big) . $$ {#eq:tplz-geometric-mean}
The second one is from 1952 [@szego1952]. If $a = e^b$ with a function $b$ whose Fourier coefficients decrease fast enough, then
$$ \frac{D_n(a)}{G(a)^n} \longrightarrow \exp\Big( \sum_{k=1}^{\infty} k \, b_k b_{-k} \Big) . $$ {#eq:tplz-strong-preview}

We test both on @eq:tplz-opening-symbol. The symbol is a product,
$$ \tfrac52 - z - \tfrac1z = 2 \Big( 1 - \frac z2 \Big) \Big( 1 - \frac{1}{2z} \Big) , $$ {#eq:tplz-opening-factors}
since the right side is $2 \big( 1 + \frac14 - \frac z2 - \frac{1}{2z} \big)$. The logarithm $b = \log a$ is the sum of $\log 2$ and of two power series. From $\log(1 - w) = -\sum_{k \ge 1} \frac{w^k}{k}$ we read off
$$ b_0 = \log 2 , \qquad b_k = - \frac{2^{-|k|}}{|k|} \quad (k \ne 0) . $$
The mean of $b$ is $b_0 = \log 2$. So $G(a) = 2$. The sum in @eq:tplz-strong-preview is $\sum_{k \ge 1} \frac{4^{-k}}{k} = - \log \frac34 = \log \frac43$, so the limit is $\frac43$. Both numbers of the table come out of the symbol.

For other symbols we compute the determinants by a program.

::: algorithm alg:tplz-determinant (A Toeplitz determinant)
Input: a function `a` that returns the Fourier coefficient $a_k$, and the size $n$. Output: $D_n(a)$. The program builds the matrix and eliminates below the diagonal. In each column it takes the entry with the largest modulus as pivot. It is the function `Det` of the package `examples/N24/toeplitz`.

```go file=examples/N24/toeplitz/toeplitz.go region=det
m, det := Matrix(a, n), complex(1, 0)
for c := 0; c < n; c++ {
    p := c
    for j := c + 1; j < n; j++ {
        if cmplx.Abs(m[j][c]) > cmplx.Abs(m[p][c]) {
            p = j
        }
    }
    if m[p][c] == 0 {
        return 0
    }
    if p != c {
        m[p], m[c] = m[c], m[p]
        det = -det
    }
    det *= m[c][c]
    for j := c + 1; j < n; j++ {
        f := m[j][c] / m[c][c]
        for k := c; k < n; k++ {
            m[j][k] -= f * m[c][k]
        }
    }
}
return det
```
:::

The program needs about $\frac{n^3}{3}$ multiplications. Faster methods use the constant diagonals, but for the sizes of this chapter elimination is good enough.

::: pitfall pit:tplz-index (Rows, columns and signs)
The entry of $T_n(a)$ in row $j$ and column $k$ is $a_{j-k}$, not $a_{k-j}$. So a positive power of $z$ in the symbol gives entries below the diagonal. Some books use the other convention. This replaces $a(z)$ by $a(1/z)$ and the matrix by its transpose. The determinants are the same, but products of operators change their order.
:::

The rest of the chapter explains the two theorems. The matrix $T_n(a)$ is a finite section of an operator on a space of functions, the Hardy space, and this operator is the subject of the next three sections.

::: check chk:tplz-opening
1. Write down $T_3(a)$ for $a(z) = z + 3 z^{-2}$.
2. Use @eq:tplz-strong-preview for the constant symbol $a = c > 0$. Is the result right for each $n$?
3. What is $D_n$ for the matrix with 2 on the diagonal and $-1$ on the two neighboring diagonals? Compute it for $n = 1, 2, 3$ and compare with the limits of the opening matrix.
:::
