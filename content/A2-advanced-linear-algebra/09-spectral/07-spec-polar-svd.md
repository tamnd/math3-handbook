---
title: The polar decomposition and the SVD of an operator
---

Every complex number has the polar form $z = e^{i\theta}|z|$, with $|z| = \sqrt{\overline{z}z}$. The first factor has modulus 1 and the second is at least 0. For operators, unitary operators play the part of the unit circle and positive operators that of the numbers at least 0. So we expect $T = U\sqrt{T^*T}$, and this holds.

## The polar decomposition

::: definition def:spec-polar (Polar decomposition)
A **polar decomposition** of an operator $T$ on a finite-dimensional inner product space is a factorization $T = UP$ with $U$ unitary and $P$ positive.
:::

::: lean def:spec-polar
:::

::: theorem thm:spec-polar (Polar decomposition) {lean="none: Mathlib has no polar decomposition of an operator"}
Every operator $T$ on a finite-dimensional complex inner product space $V$ has a polar decomposition $T = U\sqrt{T^*T}$. In every polar decomposition $T = UP$ the factor $P$ is $\sqrt{T^*T}$. If $T$ is invertible, then $U$ is unique as well.
:::

::: proof
The operator $T^*T$ is positive by @thm:spec-square-root, so $P = \sqrt{T^*T}$ exists. For every $v$,
$$ \lVert Pv \rVert^2 = \langle v, P^2v \rangle = \langle v, T^*Tv \rangle = \lVert Tv \rVert^2 . $$ {#eq:spec-polar-norm}
Define $S$ from $\operatorname{range} P$ to $\operatorname{range} T$ by $S(Pv) = Tv$. If $Pv = Pw$, then $\lVert T(v - w) \rVert = \lVert P(v - w) \rVert = 0$ by @eq:spec-polar-norm, so $Tv = Tw$, and $S$ is well defined. It is linear, onto, and it keeps lengths by @eq:spec-polar-norm. So the two ranges have the same dimension, and so do their orthogonal complements. Let $S'$ send an orthonormal basis of $(\operatorname{range} P)^\perp$ to one of $(\operatorname{range} T)^\perp$. Put $U = S$ on $\operatorname{range} P$ and $U = S'$ on its complement. Then $U$ keeps the length of each of the two orthogonal parts of a vector, and it sends them to orthogonal vectors. So $U$ keeps lengths, and it is unitary by @thm:cip-unitary-equivalent. Also $UPv = S(Pv) = Tv$ for every $v$.

If $T = UP$ with $U$ unitary and $P$ positive, then $T^*T = PU^*UP = P^2$. So $P$ is the positive square root of $T^*T$, which is unique by @thm:spec-square-root. If $T$ is invertible, then $P$ is invertible by @eq:spec-polar-norm, and $U = TP^{-1}$.
:::

The same proof works over $\mathbb{R}$, with an orthogonal $U$. When $T$ is not invertible, the factor $U$ is free on $(\operatorname{range} P)^\perp$, so it is not unique (@exr:spec-polar-unique).

::: example ex:spec-polar-shear (The polar decomposition of a shear)
Let $T = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$. Then $T^{\mathsf T}T = \begin{pmatrix} 1 & 2 \\ 2 & 5 \end{pmatrix}$, and you can check that $P = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ 1 & 3 \end{pmatrix}$ is positive with $P^2 = T^{\mathsf T}T$. So $P = \sqrt{T^{\mathsf T}T}$, and
$$ U = TP^{-1} = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}\frac{1}{\sqrt2}\begin{pmatrix} 3 & -1 \\ -1 & 1 \end{pmatrix} = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix} . $$
The shear is a stretch $P$ along two orthogonal lines, followed by a turn $U$ by $-45$ degrees. The eigenvalues of $P$ are $\sqrt2 + 1$ and $\sqrt2 - 1$.
:::

@fig:spec-polar shows the two steps.

::: figure fig:spec-polar {fig=a2-spec-polar width=0.95}
The polar decomposition $T = UP$ of the shear $T = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$. Left: the unit circle with the orthonormal eigenvectors $e_1$ and $e_2$ of $P$. Middle: $P$ stretches $e_1$ by $\sqrt2 + 1$ and shrinks $e_2$ by the factor $\sqrt2 - 1$. Right: $U$ turns the ellipse by $-45$ degrees, and the result is the image of the circle under $T$.
:::

## The singular value decomposition

The polar decomposition and the spectral theorem for $P$ together give the singular value decomposition, in a form without coordinates.

::: corollary cor:spec-svd (Singular value decomposition of an operator) {lean="none: Mathlib has no singular value decomposition of an operator"}
Let $T$ be an operator on a complex inner product space $V$ of dimension $n$. There are orthonormal bases $e_1, \dots, e_n$ and $f_1, \dots, f_n$ of $V$ and numbers $\sigma_1 \ge \dots \ge \sigma_n \ge 0$ with
$$ Tv = \sigma_1\langle e_1, v \rangle f_1 + \dots + \sigma_n\langle e_n, v \rangle f_n \quad \text{for every } v \text{ in } V . $$
The numbers $\sigma_k$ are the eigenvalues of $\sqrt{T^*T}$, the [[singular-value|singular values]] of $T$.
:::

::: proof
Let $T = UP$ with $P = \sqrt{T^*T}$. By @thm:spec-complex, $P$ has an orthonormal basis $e_1, \dots, e_n$ of eigenvectors, $Pe_k = \sigma_ke_k$, with $\sigma_k \ge 0$ by @thm:spec-square-root. Order them so that $\sigma_1 \ge \dots \ge \sigma_n$. Put $f_k = Ue_k$, an orthonormal basis because $U$ is unitary. Then $v = \sum_k \langle e_k, v \rangle e_k$, and $Tv = UPv = \sum_k \sigma_k\langle e_k, v \rangle f_k$.
:::

In matrices: let $V$ have the columns $e_k$, let $W$ have the columns $f_k$, and let $\Sigma = \operatorname{diag}(\sigma_1, \dots, \sigma_n)$. Then $A = W\Sigma V^*$, the complex form of @thm:svd. Conversely, the SVD gives the polar factors $U = WV^*$ and $P = V\Sigma V^*$. In @ex:spec-polar-shear the singular values of the shear are $\sqrt2 + 1$ and $\sqrt2 - 1$.

## Computing the unitary factor

Higham found a fast method for $U$ when $T$ is invertible [@higham1986]. Start with $X_0 = T$ and repeat
$$ X_{k+1} = \tfrac12\left(X_k + X_k^{-*}\right) , $$ {#eq:spec-newton}
where $X^{-*}$ is the inverse of $X^*$. To see why it works, write $T = W\Sigma V^*$. If $X_k = W\Sigma_kV^*$ with $\Sigma_k$ diagonal and positive, then $X_k^{-*} = W\Sigma_k^{-1}V^*$, so $X_{k+1} = W\Sigma_{k+1}V^*$ again. Each singular value follows the rule $s \mapsto \frac12(s + 1/s)$. This is Newton's method for the equation $s^2 = 1$, and it converges to 1 from every $s > 0$. So $X_k$ converges to $WV^* = U$. Near the limit, the number of correct digits about doubles at each step.

::: algorithm alg:spec-polar-newton (Newton iteration for the polar decomposition)
1. input: an invertible $n \times n$ matrix $T$ and a tolerance $\varepsilon$
2. $X \leftarrow T$
3. repeat:
4. | $Y \leftarrow \frac12(X + (X^{-1})^*)$
5. | stop when $\lVert Y - X \rVert_F \le \varepsilon\lVert Y \rVert_F$
6. | $X \leftarrow Y$
7. $U \leftarrow Y$ and $P \leftarrow U^*T$
8. return $U$ and $P$
:::

The Go package `polar` inverts $X$ by Gauss-Jordan elimination with partial pivoting.

```go file=examples/A2/polar/polar.go region=newton
for done := false; !done; {
    if steps == maxSteps {
        return nil, nil, steps, ErrNoConvergence
    }
    y, err := Inverse(x)
    if err != nil {
        return nil, nil, steps, err
    }
    yh := cmat.ConjTranspose(y) // X^{-*}
    next := cmat.Zero(n, n)
    for i := range next {
        for j := range next[i] {
            next[i][j] = (x[i][j] + yh[i][j]) / 2
        }
    }
    done = cmat.Dist(next, x) <= tol*frobenius(next)
    x = next
    steps++
}
```

The tests check @ex:spec-polar-shear, random matrices up to order 20, and the error for a singular matrix. @fig:spec-newton shows the error at each step.

::: figure fig:spec-newton {fig=a2-spec-newton width=0.95}
The error $\lVert X_k - U \rVert_F$ of the Newton iteration @eq:spec-newton, on a logarithmic scale. Coloured: the shear of @ex:spec-polar-shear. Black, dashed: a random complex matrix of order 6. Grey: a matrix of order 6 with singular values from 1 down to $10^{-4}$. Its first step makes the large singular value $10^4/2$, and the next steps only halve it, until the fast phase starts.
:::

The slow start of the grey curve has a cure. Higham multiplies $X_k$ by a scalar before each step, so that its largest and smallest singular values move toward 1 together. With this scaling, the slow start almost disappears.

::: check chk:spec-polar
Find the polar decomposition of $T = \begin{pmatrix} -2 & 0 \\ 0 & 3i \end{pmatrix}$.
:::
