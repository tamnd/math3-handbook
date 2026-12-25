---
title: Invariant inner products
---

Over $\mathbb{C}$ and $\mathbb{R}$ there is a second proof of Maschke's theorem. It averages an inner product instead of a projection, and it gives more: every representation of a finite group has an **invariant inner product**.

::: theorem thm:msk-invariant-inner-product (Invariant inner product)
Let $V$ be a finite-dimensional representation of a finite group $G$ over $\mathbb{C}$, and let $\langle \cdot , \cdot \rangle$ be any inner product on $V$ (A2, @def:cip-hermitian-inner-product). Then
$$ \langle u, v \rangle_G = \frac{1}{|G|}\sum_{g \in G} \langle \rho(g)u, \rho(g)v \rangle $$ {#eq:msk-invariant-inner-product}
is an inner product on $V$, and $\langle \rho(h)u, \rho(h)v \rangle_G = \langle u, v \rangle_G$ for all $h \in G$ and $u, v \in V$.
:::

::: proof
Each term is linear in $v$ and conjugate symmetric, so the average is too. For $v \neq 0$ each $\rho(g)v$ is not $0$, so each term $\langle \rho(g)v, \rho(g)v \rangle$ is positive, and $\langle v, v \rangle_G > 0$. For $h \in G$,
$$ \langle \rho(h)u, \rho(h)v \rangle_G = \frac{1}{|G|}\sum_{g \in G} \langle \rho(gh)u, \rho(gh)v \rangle = \langle u, v \rangle_G , $$
since $gh$ runs over $G$ when $g$ does.
:::

::: lean thm:msk-invariant-inner-product
:::

The same proof over $\mathbb{R}$ gives an invariant real inner product.

::: definition def:msk-unitary (Unitary representation)
A **unitary representation** of $G$ is a representation $\rho$ on a complex inner product space $V$ such that each $\rho(g)$ is a unitary operator (A2, @def:cip-unitary), so that $\langle \rho(g)u, \rho(g)v \rangle = \langle u, v \rangle$. A matrix representation is unitary when $\rho(g)^*\rho(g) = I$ for every $g$.
:::

::: lean def:msk-unitary
:::

By @thm:msk-invariant-inner-product every representation over $\mathbb{C}$ is unitary for $\langle \cdot , \cdot \rangle_G$. In a basis that is orthonormal for $\langle \cdot , \cdot \rangle_G$ the matrices are unitary, by A2, @thm:cip-unitary-equivalent. Gram-Schmidt (A2, @alg:cip-gram-schmidt) finds such a basis. So every matrix representation of a finite group over $\mathbb{C}$ is equivalent to a unitary one.

::: corollary cor:msk-unitary-complement (Orthogonal complements)
Let $V$ be a unitary representation and $W$ a subrepresentation. Then the orthogonal complement $W^{\perp}$ is a subrepresentation, and $V = W \oplus W^{\perp}$.
:::

::: proof
Let $u \in W^{\perp}$, $w \in W$ and $g \in G$. Then $\rho(g)^{-1}w \in W$, so $\langle w, \rho(g)u \rangle = \langle \rho(g)^{-1}w, u \rangle = 0$, using that $\rho(g)^{-1}$ is unitary. So $\rho(g)u \in W^{\perp}$. The sum $V = W \oplus W^{\perp}$ holds in every inner product space.
:::

::: lean cor:msk-unitary-complement
:::

## The triangle made unitary

The integer matrices of the triangle in the basis $v_1, v_2$ are not orthogonal. The matrix $\rho(r) = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}$ sends $(0, 1)$ to $(-1, -1)$, a longer vector. Averaging $\rho(g)^{\mathsf{T}}\rho(g)$ over the six matrices gives the matrix of $\langle \cdot , \cdot \rangle_G$ for the standard inner product $u^*v$:
$$ H = \frac{1}{6}\sum_{g} \rho(g)^{\mathsf{T}}\rho(g) = \begin{pmatrix} 4/3 & -2/3 \\ -2/3 & 4/3 \end{pmatrix}, \qquad \langle u, v \rangle_G = u^* H v . $$
@fig:msk-ellipse shows the unit circle, which $\rho(r)$ moves, and the ellipse $x^{\mathsf{T}}Hx = 4/3$, which all six matrices keep.

::: figure fig:msk-ellipse {fig=a8-msk-ellipse width=0.95}
The plane of the triangle in the coordinates of $v_1, v_2$. Left: the unit circle and, dashed, its image under $\rho(r)$. Right: the ellipse $x^{\mathsf{T}}Hx = 4/3$, kept by all six matrices.
:::

To get unitary matrices, write $H = LL^*$ with $L$ lower triangular, $L = \begin{pmatrix} 2/\sqrt{3} & 0 \\ -1/\sqrt{3} & 1 \end{pmatrix}$, and put $P = L^*$. Then $u^*Hv = (Pu)^*(Pv)$, so $P$ carries $\langle \cdot , \cdot \rangle_G$ to the standard inner product, and $U(g) = P\rho(g)P^{-1}$ is unitary. For the rotation $r$ this gives
$$ U(r) = \begin{pmatrix} -1/2 & -\sqrt{3}/2 \\ \sqrt{3}/2 & -1/2 \end{pmatrix} , $$
the rotation by $120^\circ$.

## Eigenvalues

::: proposition prop:msk-diagonalizable (Diagonalizable with roots of unity)
Let $\rho$ be a representation of $G$ over $\mathbb{C}$, and let $g \in G$ have order $n$. Then $\rho(g)$ is diagonalizable, and its eigenvalues are $n$-th roots of unity.
:::

::: proof
Since $\rho(g)^n = \rho(g^n) = I$, the minimal polynomial of $\rho(g)$ divides $x^n - 1$. This polynomial has the $n$ distinct roots $e^{2\pi i j/n}$ in $\mathbb{C}$. So the minimal polynomial splits with distinct roots, and $\rho(g)$ is diagonalizable by A2, @thm:minp-diagonalizable. Each eigenvalue is a root of the minimal polynomial, so it is an $n$-th root of unity.
:::

::: lean prop:msk-diagonalizable
:::

@fig:msk-eigen shows the eigenvalues of the $24$ permutation matrices of $S_4$ on $\mathbb{C}^4$, one panel for each cycle type. Each trace is the number of fixed points: for a $3$-cycle, $1 + 1 + \omega + \omega^2 = 1$. The shear $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ is not diagonalizable, so over $\mathbb{C}$ it is not $\rho(g)$ for any finite group.

::: figure fig:msk-eigen {fig=a8-msk-eigen width=0.95}
The eigenvalues of the permutation matrices of $S_4$ on the unit circle, for the identity, a transposition, a double transposition, a $3$-cycle and a $4$-cycle. The small numbers are multiplicities. All eigenvalues are roots of unity.
:::

## Unitary trick

The proof of @thm:msk-invariant-inner-product needs only a way to average over $G$ that does not change when we shift by $h$. For a compact group such as the circle or $SU(2)$, an invariant integral plays this part, and Weyl used it in 1925 to show that the continuous representations of such groups are completely reducible. He then passed to $SL_2(\mathbb{C})$ and other complex groups, whose holomorphic representations are determined by their restrictions to a compact subgroup. This passage is the **unitary trick**. @exr:msk-weyl-compact treats the circle group.

## Computing a unitary form

::: algorithm alg:msk-unitarize (Unitary form)
Input: the matrices $\rho(g)$ over $\mathbb{C}$ for all $g \in G$. Output: $H$, an invertible $P$ and the unitary matrices $U(g) = P\rho(g)P^{-1}$.

1. Put $H = \frac{1}{|G|}\sum_g \rho(g)^*\rho(g)$.
2. Factor $H = LL^*$ with $L$ lower triangular and a positive diagonal.
3. Put $P = L^*$, and return $H$, $P$ and $U(g) = P\rho(g)P^{-1}$.
:::

The matrix $H$ is Hermitian and positive definite by @thm:msk-invariant-inner-product, so step 2 is the Cholesky factorization of A1, @thm:cholesky. The proof there is for real symmetric matrices, and it works for Hermitian ones with conjugates added. Invariance says $\rho(g)^*H\rho(g) = H$, and then $U(g)^*U(g) = P^{-*}\rho(g)^*H\rho(g)P^{-1} = P^{-*}HP^{-1} = I$. The cost is $|G|$ matrix products, one factorization and $2|G|$ more products.

```go file=examples/A8/maschke/maschke.go region=unitarize
H = make(CMat, n)
for i := range H {
    H[i] = make([]complex128, n)
}
for _, M := range mats {
    MM := cmul(Adjoint(M), M)
    for i := range H {
        for j := range H[i] {
            H[i][j] += MM[i][j] / complex(float64(len(mats)), 0)
        }
    }
}
L := make(CMat, n) // Cholesky: H = L L*, L lower triangular
for i := range L {
    L[i] = make([]complex128, n)
}
for j := 0; j < n; j++ {
    s := H[j][j]
    for k := 0; k < j; k++ {
        s -= L[j][k] * cmplx.Conj(L[j][k])
    }
    L[j][j] = complex(math.Sqrt(real(s)), 0)
    for i := j + 1; i < n; i++ {
        t := H[i][j]
        for k := 0; k < j; k++ {
            t -= L[i][k] * cmplx.Conj(L[j][k])
        }
        L[i][j] = t / L[j][j]
    }
}
P = Adjoint(L)
Pinv := upperInverse(P)
for _, M := range mats {
    U = append(U, cmul(cmul(P, M), Pinv))
}
```

The test runs this on the six matrices of the triangle. It finds $H$ as above to $10^{-12}$, checks $U(g)^*U(g) = I$ to $10^{-12}$, and checks that $U(r)$ is the rotation by $120^\circ$.

::: check chk:msk-unitary
1. Let $C_2 = \{1, g\}$ act on $\mathbb{C}^2$ by $\rho(g) = \begin{pmatrix} 1 & 1 \\ 0 & -1 \end{pmatrix}$. Find $H = \frac{1}{2}(I + \rho(g)^*\rho(g))$.
2. Which eigenvalues can $\rho(g)$ have if $g$ has order $6$?
3. Over $\mathbb{R}$, why is the shear $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ not $\rho(g)$ for an orthogonal representation?
:::
