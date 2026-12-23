---
title: Orthogonal projection
---

Start in $\mathbb{R}^3$. Let $M$ be the plane $x_1 + x_2 + x_3 = 0$ and $x = (1, 2, 3)$. The normal of $M$ is $n = (1, 1, 1)$, and $x$ minus a multiple of $n$ lies in $M$ when the multiple is the mean $2$ of the coordinates. So $x = Px + (x - Px)$ with $Px = (-1, 0, 1) \in M$ and $x - Px = (2, 2, 2)$, a multiple of $n$. @fig:hilb-decomposition shows this split. The point $Px$ is the point of $M$ nearest to $x$, at the distance $\lVert (2, 2, 2) \rVert = 2 \sqrt3$. This section makes the same split in each Hilbert space, along each closed subspace.

::: figure fig:hilb-decomposition {fig=n7-hilb-decomposition width=0.6}
The plane $M$ given by $x_1 + x_2 + x_3 = 0$ in $\mathbb{R}^3$, the vector $x = (1, 2, 3)$, its projection $Px = (-1, 0, 1)$ in $M$, and the part $x - Px = (2, 2, 2)$ normal to $M$. The three vectors form a right angle at $Px$.
:::

## The decomposition theorem

N6 proved the projection theorem for real Hilbert spaces (@thm:lsp-projection). For a closed subspace $M$ the nearest point $y_0$ is the one point of $M$ with $x - y_0 \in M^\perp$. Here $M^\perp$ is the [[orthogonal-complement|orthogonal complement]] $\{ z \in H : \langle u, z \rangle = 0 \text{ for all } u \in M \}$, as in A1. We now state it as a split of the space, with real or complex scalars.

::: theorem thm:hilb-decomposition (Orthogonal decomposition)
Let $M$ be a closed subspace of a Hilbert space $H$ over $\mathbb{K}$. Then $M^\perp$ is a closed subspace, and each $x \in H$ has exactly one form $x = m + z$ with $m \in M$ and $z \in M^\perp$. The vector $m$ is the point of $M$ nearest to $x$, and $\lVert x \rVert^2 = \lVert m \rVert^2 + \lVert z \rVert^2$.
:::

::: proof
For each $u$, the map $z \mapsto \langle u, z \rangle$ is linear and continuous, by Cauchy-Schwarz. So $M^\perp$ is an intersection of closed subspaces, and it is a closed subspace.

Part 1 of @thm:lsp-projection uses only the parallelogram law and completeness, so its proof gives a nearest point $m \in M$ also for $\mathbb{K} = \mathbb{C}$. Put $z = x - m$. For $u \in M$ and real $t$, the point $m + t u$ lies in $M$, so
$$ \lVert z \rVert^2 \le \lVert z - t u \rVert^2 = \lVert z \rVert^2 - 2 t \operatorname{Re} \langle u, z \rangle + t^2 \lVert u \rVert^2 . $$
This holds for all real $t$, so $\operatorname{Re} \langle u, z \rangle = 0$. Apply this to $i u$ in place of $u$. Since $\langle i u, z \rangle = -i \langle u, z \rangle$, we get $\operatorname{Im} \langle u, z \rangle = 0$. So $z \in M^\perp$.

If $x = m + z = m' + z'$ are two such forms, then $m - m' = z' - z$ lies in $M$ and in $M^\perp$. It is orthogonal to itself, so it is $0$. Last, $\langle m, z \rangle = 0$ gives $\lVert m + z \rVert^2 = \lVert m \rVert^2 + \lVert z \rVert^2$.
:::

::: lean thm:hilb-decomposition
:::

The vector $m$ is the [[orthogonal-projection|orthogonal projection]] $P_M x$ of $x$ on $M$, as in A1. We write $P$ for $P_M$ when $M$ is clear. One says that $H$ is the orthogonal sum $M \oplus M^\perp$.

::: example ex:hilb-half-interval (Functions that vanish on a half)
In $L^2[0, 1]$ let $M$ be the set of the $f$ with $f = 0$ almost everywhere on $[0, \frac12]$. Then $M^\perp$ is the set of the $g$ with $g = 0$ almost everywhere on $(\frac12, 1]$, and
$$ f = \mathbf{1}_{(1/2, 1]} f + \mathbf{1}_{[0, 1/2]} f $$
is the decomposition, so $P f = \mathbf{1}_{(1/2, 1]} f$. For $f(x) = x$ the distance from $f$ to $M$ is $\lVert \mathbf{1}_{[0, 1/2]} f \rVert = \big( \int_0^{1/2} x^2 \, dx \big)^{1/2} = \frac{1}{\sqrt{24}} \approx 0.204$.
:::

## The projection as an operator

In the example of $\mathbb{R}^3$, the map $x \mapsto Px$ is the matrix $I - \frac13 n n^{\mathsf T}$. The next proposition lists the properties of this matrix that hold for each closed subspace.

::: proposition prop:hilb-projection-operator (Properties of the projection)
Let $M \ne \{0\}$ be a closed subspace of a Hilbert space $H$, and $P = P_M$.

1. $P$ is linear, $P^2 = P$, the range of $P$ is $M$ and the kernel of $P$ is $M^\perp$.
2. $\lVert P x \rVert \le \lVert x \rVert$ for all $x$, with equality for $x \in M$. So $P$ is bounded, and its norm is $1$.
3. $\langle P x, y \rangle = \langle x, P y \rangle$ for all $x, y \in H$.
4. $M^{\perp}$ is closed, and $I - P$ is the projection $P_{M^\perp}$.
:::

::: proof
1. Let $x = m + z$ and $x' = m' + z'$ be the two decompositions. Then $a x + b x' = (a m + b m') + (a z + b z')$ is the decomposition of $a x + b x'$, by uniqueness. So $P$ is linear. For $m \in M$ the decomposition is $m = m + 0$, so $P m = m$ and $P^2 = P$. And $P x = 0$ exactly when $x = z \in M^\perp$.
2. By the theorem, $\lVert P x \rVert^2 = \lVert x \rVert^2 - \lVert z \rVert^2 \le \lVert x \rVert^2$. For $x \in M$, $P x = x$.
3. Write $y = m' + z'$. Then $\langle P x, y \rangle = \langle m, m' + z' \rangle = \langle m, m' \rangle$, and $\langle x, P y \rangle = \langle m + z, m' \rangle = \langle m, m' \rangle$.
4. The split $x = z + m$ has $z \in M^\perp$ and $m \in M \subseteq (M^\perp)^\perp$. By the uniqueness in the theorem for the closed subspace $M^\perp$, $P_{M^\perp} x = z = x - P x$.
:::

::: lean prop:hilb-projection-operator
:::

Conversely, a bounded linear map $Q$ with $Q^2 = Q$ and $\langle Q x, y \rangle = \langle x, Q y \rangle$ is the projection on its range. @exr:hilb-projection-char proves this, and shows that $Q^2 = Q$ is not enough.

## The double complement

In $\mathbb{R}^n$ each subspace $M$ has $(M^\perp)^\perp = M$. In infinite dimension a subspace need not be closed, and the double complement sees only its closure.

::: proposition prop:hilb-perp-perp (The double complement)
Let $M$ be a subspace of a Hilbert space $H$, closed or not. Then $(M^\perp)^\perp = \overline{M}$. In particular, $M$ is dense in $H$ if and only if $M^\perp = \{0\}$.
:::

::: lean prop:hilb-perp-perp
:::

@exr:hilb-perp-perp gives the proof. It applies @thm:hilb-decomposition to the closure of $M$.

The test "$M^\perp = \{0\}$" is the usual way to prove that a subspace is dense. Here are two subspaces of $\ell^2$, one closed and one dense.

::: example ex:hilb-l2-hyperplanes (Two hyperplanes in $\ell^2$)
Let $a = (2^{-k})_{k \ge 1}$, so $\lVert a \rVert^2 = \sum 4^{-k} = \frac13$. The set $M = \{ x \in \ell^2 : \langle a, x \rangle = 0 \}$ is a closed subspace, with $M^\perp = \overline{\operatorname{span} \{a\}} = \operatorname{span} \{a\}$ by @prop:hilb-perp-perp. The decomposition of $e_1$ is $e_1 = (e_1 - \frac32 a) + \frac32 a$, since $\langle a, e_1 \rangle / \lVert a \rVert^2 = \frac32$, and the distance from $e_1$ to $M$ is $\frac32 \lVert a \rVert = \frac{\sqrt3}{2} \approx 0.866$.

Now let $D \subseteq c_{00}$ be the set of the finite sequences with $\sum_k x_k = 0$. If $y \perp D$, then $y \perp e_1 - e_k$, so $y_k = y_1$ for all $k$, and $y = 0$ since $y \in \ell^2$. So $D$ is dense in $\ell^2$, although in $\mathbb{R}^n$ the vectors with the sum $0$ form a hyperplane, a closed subspace that is not dense. @exr:hilb-dense-perp finds two more dense subspaces.
:::

## Best approximation from a finite system

Let $u_1, \dots, u_m$ be linearly independent vectors in $H$, and $M$ their span. A subspace of finite dimension is complete (@sec:bsp-finite-dim), so $M$ is closed. Write $P x = \sum_j c_j u_j$. The condition $x - P x \perp u_i$ for each $i$ reads
$$ \sum_{j = 1}^{m} \langle u_i, u_j \rangle c_j = \langle u_i, x \rangle \qquad (i = 1, \dots, m) . $$
These are the [[normal-equations|normal equations]] of A1, in each Hilbert space. The matrix $G = (\langle u_i, u_j \rangle)$ is the Gram matrix of the system. It is invertible, since $\overline{c}^{\mathsf T} G c = \lVert \sum c_j u_j \rVert^2 > 0$ for $c \ne 0$. The error follows from the theorem: $\lVert x - P x \rVert^2 = \lVert x \rVert^2 - \lVert P x \rVert^2$, and $\lVert P x \rVert^2 = \langle P x, x \rangle$.

::: example ex:hilb-best-quadratic (The best quadratic in $L^2$)
Take $f(x) = |x|$ in $L^2[-1, 1]$, and $u_1, u_2, u_3 = 1, x, x^2$. The inner products are $\langle x^i, x^j \rangle = \frac{2}{i + j + 1}$ for $i + j$ even and $0$ for $i + j$ odd, and $\langle x^i, |x| \rangle = \frac{2}{i + 2}$ for $i$ even. So the normal equations are
$$ \begin{pmatrix} 2 & 0 & 2/3 \\ 0 & 2/3 & 0 \\ 2/3 & 0 & 2/5 \end{pmatrix} \begin{pmatrix} c_0 \\ c_1 \\ c_2 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \\ 1/2 \end{pmatrix} . $$
The second row gives $c_1 = 0$. Three times the third row minus the first row gives $\frac{8}{15} c_2 = \frac12$, so $c_2 = \frac{15}{16}$. Then the first row gives $c_0 = \frac{3}{16}$. So $p = \frac{3}{16} + \frac{15}{16} x^2$, as @sec:hilb-examples claimed. With $\lVert f \rVert^2 = \frac23$ and $\langle p, f \rangle = \frac{3}{16} \cdot 1 + \frac{15}{16} \cdot \frac12 = \frac{21}{32}$, the error is
$$ \lVert f - p \rVert^2 = \frac23 - \frac{21}{32} = \frac{1}{96} . $$
:::

The Gram matrix of the monomials is badly conditioned, so the algorithm below works with exact fractions.

::: algorithm alg:hilb-best (Best approximation by the normal equations)
1. given the Gram matrix $G$ of $u_1, \dots, u_m$ and the vector $b$ with $b_i = \langle u_i, x \rangle$
2. for $k = 1, \dots, m$
3. | for $i = k + 1, \dots, m$
4. | | subtract $G_{ik}/G_{kk}$ times row $k$ of $[G \mid b]$ from row $i$
5. for $i = m, \dots, 1$
6. | let $c_i = \big( b_i - \sum_{j > i} G_{ij} c_j \big) / G_{ii}$
7. return $c_1, \dots, c_m$, the coefficients of $P x = \sum c_i u_i$
:::

The pivot $G_{kk}$ in step 4 is a ratio of two leading minors of the positive definite $G$, so it is positive. The Go function works with the fractions of `math/big`.

```go file=examples/N7/hilbert/hilbert.go region=best
for k := 0; k < m; k++ {
    // G is positive definite, so the pivot A[k][k] is positive
    for i := k + 1; i < m; i++ {
        r := new(big.Rat).Quo(A[i][k], A[k][k])
        for j := k; j <= m; j++ {
            A[i][j].Sub(A[i][j], new(big.Rat).Mul(r, A[k][j]))
        }
    }
}
c := make([]*big.Rat, m)
for i := m - 1; i >= 0; i-- {
    s := new(big.Rat).Set(A[i][m])
    for j := i + 1; j < m; j++ {
        s.Sub(s, new(big.Rat).Mul(A[i][j], c[j]))
    }
    c[i] = s.Quo(s, A[i][i])
}
return c
```

::: check chk:hilb-projection
1. Find the projection of $x = (1, 0, 0)$ on the plane $x_1 + x_2 + x_3 = 0$, and the distance from $x$ to the plane.
2. In $L^2[0, 1]$, let $M$ be as in @ex:hilb-half-interval. Find $P f$ and the distance from $f$ to $M$ for $f = 1$.
3. Let $M$ be a subspace of $H$ with $M^\perp = \{0\}$. Must $M$ equal $H$?
:::
