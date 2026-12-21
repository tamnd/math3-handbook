---
title: Eigenvalues are not enough
---

For a matrix $A$, the numbers $z$ where $z - A$ fails to be invertible are the eigenvalues. For operators the eigenvalues can miss these numbers, so a larger set is needed.

## Matrices

Let $A$ be a complex $n \times n$ matrix. By the invertible matrix theorem (@thm:invertible-matrix), $z - A$ is invertible exactly when $(z - A) x = 0$ only for $x = 0$, that is, when $z$ is not an [[eigenvalue]] of $A$. So $z - A$ fails to be invertible only at the eigenvalues, a finite set. Away from them the entries of $(z - A)^{-1}$ are rational functions of $z$, and the norm of $(z - A)^{-1}$ grows without bound near each eigenvalue.

@fig:sptr-matrix shows this for the matrix
$$ A = \begin{pmatrix} 0 & 1 & 0 \\ -1 & 0 & 1 \\ 0 & 0 & -1 \end{pmatrix} . $$
It is block upper triangular, so its eigenvalues are those of the block $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, which are $\pm i$, and the last diagonal entry $-1$.

::: figure fig:sptr-matrix {fig=n7-sptr-matrix width=0.6}
The eigenvalues $i$, $-i$ and $-1$ of the matrix $A$ (dots), and the level curves of the norm $\lVert (z - A)^{-1} \rVert$ for the levels $1$, $2$, $4$ and $8$. Each curve encloses the points where the norm is larger, and these regions shrink to the eigenvalues as the level grows.
:::

The norm in the figure is the operator norm for the Euclidean norm on $\mathbb{C}^3$, the largest singular value. The next algorithm computes it on a grid of points $z$.

::: algorithm alg:sptr-resolvent (The norm of the resolvent of a matrix)
1. given a complex $n \times n$ matrix $A$ and points $z_1, \dots, z_m$
2. for $k = 1, \dots, m$: invert $z_k - A$ by Gauss-Jordan elimination with partial pivoting
3. if a pivot has modulus below $10^{-14}$, return $r_k = \infty$
4. otherwise return $r_k = \lVert (z_k - A)^{-1} \rVert$, the largest singular value, from the power method on $B^* B$, where $B$ is $(z_k - A)^{-1}$ divided by its largest entry modulus, which is multiplied back at the end
:::

```go file=examples/N7/spectrum/spectrum.go region=resolvent
r := make([]float64, len(zs))
for k, z := range zs {
    inv, ok := Inverse(shift(a, z))
    if !ok {
        r[k] = math.Inf(1)
        continue
    }
    r[k] = Norm(inv)
}
```

## Operators with no eigenvalues

Three of the four operators of Chapter 3 have no eigenvalues at all. Still, for some $z$ the operator $z - T$ has no bounded inverse.

::: example ex:sptr-volterra-no-eigenvalue (The Volterra operator)
Let $V f = \lambda f$ with $f \in L^2[0, 1]$. If $\lambda = 0$, then $V f = 0$, and $f = 0$ since $V$ is one to one (@prop:bop-volterra-range). If $\lambda \ne 0$, then $f = V f / \lambda$ is continuous, so $V f$ has the derivative $f$, and $f$ has the derivative $f/\lambda$. Also $f(0) = V f(0)/\lambda = 0$. So $(e^{-x/\lambda} f)' = 0$ and $f = 0$. Thus $V$ has no eigenvalue.

But $0 - V = -V$ has no bounded inverse. Each $V f$ is continuous with $V f(0) = 0$, and the constant $1$ is not of this form.
:::

::: example ex:sptr-shift-no-eigenvalue (The right shift)
Let $S x = z x$ with $x \in \ell^2$. The first terms give $0 = z x_1$, and the later terms give $x_k = z x_{k+1}$ for $k \ge 1$. If $z = 0$, then $S x = 0$ and $x = 0$, since $S$ keeps the norm. If $z \ne 0$, then $x_1 = 0$, then $x_2 = x_1/z = 0$, and so on, so $x = 0$. Thus $S$ has no eigenvalue. But $S$ is not onto, since each $S x$ has the first term $0$ (@prop:bop-shift-isometry). So $0 - S$ has no inverse.
:::

::: example ex:sptr-multiplication-no-eigenvalue (The multiplication by $x$)
Let $M f = z f$, so $(x - z) f(x) = 0$ for almost every $x$. The factor $x - z$ is $0$ at one point at most, so $f = 0$ almost everywhere, and $M$ has no eigenvalue. Now let $z \in [0, 1]$. If $(z - M) f = 1$, then $f(x) = 1/(z - x)$ for almost every $x$. But $\int_0^1 |z - x|^{-2} \, dx = \infty$, so $f \notin L^2[0, 1]$. So $z - M$ is not onto for each $z \in [0, 1]$.
:::

For the three operators, the numbers $z$ found here lie in the sets of @fig:sptr-opening. Section 8.3 proves that these sets are exactly the numbers $z$ for which $z - T$ has no bounded inverse.

## Real scalars are not enough

The rotation of $\mathbb{R}^2$ by a right angle has the matrix $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. For real $t$ the matrix $t I$ minus it has the determinant $t^2 + 1 > 0$, so it is invertible. With real scalars no number would be in the spectrum of this rotation. Over $\mathbb{C}$ it has the eigenvalues $\pm i$. Section 8.4 proves that over $\mathbb{C}$ the spectrum of a bounded operator is never empty. So the scalars are complex in this chapter.

## The plan of the chapter

Section 8.2 builds the adjoint $T^*$ of a bounded operator on a Hilbert space, and the dual map $T'$ on a Banach space. Section 8.3 defines the spectrum $\sigma(T)$, splits it into three parts, and computes it for the shifts and for $M$. Section 8.4 proves that $\sigma(T)$ is not empty, and Section 8.5 finds its largest modulus. Section 8.6 locates the spectrum of a self-adjoint operator. Section 8.7 views the shift as the multiplication by $z$ on a space of holomorphic functions.

::: check chk:sptr-examples
1. Find $\lVert (z - A)^{-1} \rVert$ for the diagonal matrix $A$ with the entries $1$ and $-1$, at $z = 0$ and at $z = 2i$.
2. Show that $z - M$ is one to one for each $z \in \mathbb{C}$. Find the inverse of $2 - M$ and its norm.
3. Find a vector of $\ell^2$ that is not in the range of $S$, and show that it has the distance $1$ from that range.
:::
