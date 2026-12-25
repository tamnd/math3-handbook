---
title: Complements and projections
---

A direct sum $V = U \oplus W$ cuts each vector into a part in $U$ and a part in $W$. This section starts from one subspace $U$ and asks for a $W$ that completes it. Then it studies the maps that keep the part in $U$ and drop the part in $W$.

::: definition def:inv-complement (Complement)
Let $U$ be a subspace of $V$. A subspace $W$ of $V$ is a **complement** of $U$ when $V = U \oplus W$.
:::

::: lean def:inv-complement
:::

::: theorem thm:inv-complement-exists (Complements exist)
Let $V$ be finite-dimensional. Each subspace $U$ of $V$ has a complement, and each complement of $U$ has dimension $\dim V - \dim U$.
:::

::: proof
Take a basis $u_1, \dots, u_m$ of $U$. It is linearly independent in $V$, so it extends to a basis $u_1, \dots, u_m, w_1, \dots, w_{n-m}$ of $V$ (A1, @thm:basis-exists). Let $W = \operatorname{span}(w_1, \dots, w_{n-m})$. The joined bases of $U$ and $W$ are a basis of $V$, so $V = U \oplus W$ by test 5 of @thm:inv-direct-sum-many. For any complement $W$, test 4 gives $\dim U + \dim W = \dim V$.
:::

::: lean thm:inv-complement-exists
:::

The theorem also holds when $V$ has infinite dimension. The proof is the same, with the basis of $U$ extended to a basis of $V$ by the method of Chapter 1.

A subspace has many complements. In $\mathbb{R}^2$, each line through $0$ other than $U$ is a complement of the line $U$, and @fig:inv-many-complements shows three of them. The part of a vector in $U$ changes when the complement changes. So "the part of $v$ in $U$" has no meaning until we say which complement we use.

::: figure fig:inv-many-complements {fig=a2-inv-many-complements width=0.6}
Three complements $W_1$, $W_2$ and $W_3$ of the line $U$ in $\mathbb{R}^2$. The vector $v = (2, 2)$ has three different parts in $U$: $(2, 0)$, $(1, 0)$ and $(4, 0)$, one for each complement.
:::

Let $V = U \oplus W$. Each vector splits in one way as $v = u + w$, with $u$ in $U$ and $w$ in $W$. The map $v \mapsto u$ is the projection onto $U$ along $W$. It is linear: if $v = u + w$ and $v' = u' + w'$, then $cv + v' = (cu + u') + (cw + w')$, and by uniqueness this is the splitting of $cv + v'$. The projection maps each $u$ of $U$ to itself, so applying it twice gives the same result as applying it once. This property is the definition.

::: definition def:inv-projection (Projection)
A linear map $P \colon V \to V$ is a **projection** when $P^2 = P$.
:::

::: lean def:inv-projection
:::

::: theorem thm:inv-projection-correspondence (Projections and complements)
1. Let $V = U \oplus W$, and let $P$ be the projection onto $U$ along $W$. Then $P$ is a projection, with image $U$ and kernel $W$.
2. Let $P$ be a projection on $V$. Then $V = \operatorname{im} P \oplus \ker P$, and $P$ is the projection onto $\operatorname{im} P$ along $\ker P$.
3. The map $I - P$ is also a projection, with image $\ker P$ and kernel $\operatorname{im} P$.

So the projections on $V$ match the pairs $(U, W)$ with $V = U \oplus W$.
:::

::: proof
1. We saw that $P$ is linear. For $u$ in $U$ the splitting is $u = u + 0$, so $Pu = u$. Each $Pv$ is in $U$, so $P^2 v = Pv$, and the image of $P$ is $U$. The vector $Pv$ is $0$ exactly when the part of $v$ in $U$ is $0$, that is, when $v$ is in $W$.

2. Write $v = Pv + (v - Pv)$. The first term is in $\operatorname{im} P$. The second is in $\ker P$, because $P(v - Pv) = Pv - P^2 v = 0$. So $V = \operatorname{im} P + \ker P$. If $v$ is in both, then $v = Px$ for some $x$ and $Pv = 0$. So $v = Px = P^2 x = Pv = 0$, and the sum is direct. The splitting of $v$ is $Pv + (v - Pv)$, so the part of $v$ in $\operatorname{im} P$ is $Pv$.

3. $(I - P)^2 = I - 2P + P^2 = I - P$. Next, $(I - P)v = v$ for $v$ in $\ker P$, and $(I - P)v = v - Pv$ is in $\ker P$ by part 2, so the image of $I - P$ is $\ker P$. Finally, $(I - P)v = 0$ exactly when $Pv = v$, and this holds exactly when $v$ is in $\operatorname{im} P$.

Parts 1 and 2 build a projection from a pair and a pair from a projection. Each construction undoes the other, so the match is one to one.
:::

::: lean thm:inv-projection-correspondence
:::

@fig:inv-projection-pair shows the two projections: $v = Pv + (I - P)v$ is the splitting of $v$ along $U \oplus W$.

::: figure fig:inv-projection-pair {fig=a2-inv-projection-pair width=0.6}
The projection $P$ onto $U$ along $W$ and the projection $I - P$ onto $W$ along $U$. The two parts $Pv$ and $(I - P)v$ add up to $v$.
:::

In $F^n$ there is a formula. Let the columns of the $n \times m$ matrix $B$ be a basis of $U$, and let the columns of the $n \times (n - m)$ matrix $C$ be a basis of $W$. Then $M = [\,B \; C\,]$ is invertible, by test 5. Each $v$ is $Mx$ for one $x$, namely $x = M^{-1}v$, and the part of $v$ in $U$ is $B$ times the first $m$ entries of $x$. So
$$ P = M \begin{bmatrix} I_m & 0 \\ 0 & 0 \end{bmatrix} M^{-1} . $$ {#eq:inv-oblique}
This is also a diagonalization: the columns of $B$ are eigenvectors of $P$ with eigenvalue $1$, and the columns of $C$ are eigenvectors with eigenvalue $0$.

::: example ex:inv-oblique-plane (A projection in the plane)
Let $U$ be the line through $(1, 0)$ and $W$ the line through $(2, 1)$ in $\mathbb{R}^2$. Then
$$ M = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}, \quad M^{-1} = \begin{bmatrix} 1 & -2 \\ 0 & 1 \end{bmatrix}, \quad P = \begin{bmatrix} 1 & -2 \\ 0 & 0 \end{bmatrix} . $$
Check: $P(1, 0) = (1, 0)$, $P(2, 1) = (0, 0)$, and $P^2 = P$. The orthogonal projection onto $U$ is $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$, the projection along $U^\perp$ (@fig:inv-oblique-projection).
:::

The method is @alg:inv-oblique-projection. It needs one inverse of an $n \times n$ matrix, about $n^3$ operations, and then $mn^2$ operations for the product.

::: algorithm alg:inv-oblique-projection (Projection onto U along W)
1. put the basis of $U$ and then the basis of $W$ as the columns of $M$
2. compute $M^{-1}$
3. if $M$ is singular, stop: $U$ and $W$ are not complements
4. for $i, j = 1, \dots, n$
5. | set $p_{ij}$ to the sum of $m_{il} (M^{-1})_{lj}$ over $l = 1, \dots, m$
6. return $P$
:::

```go file=examples/A2/proj/oblique.go region=oblique
p := make(Matrix, n)
for i := 0; i < n; i++ {
    p[i] = make([]float64, n)
    for j := 0; j < n; j++ {
        s := 0.0
        for l := 0; l < k; l++ { // only the coordinates along U survive
            s += m[i][l] * inv[l][j]
        }
        p[i][j] = s
    }
}
return p, nil
```

When $W = U^\perp$ in $\mathbb{R}^n$, the projection is the orthogonal projection of A1 (@def:orthogonal-projection). Its matrix $P$ satisfies $P^2 = P$ and $P^{\mathsf T} = P$ (A1, @prop:orth-projection-matrix). The second equation tells the orthogonal projections apart from the others.

::: proposition prop:inv-orthogonal-case (Orthogonal projections) {lean="none: this library has no matrix form of an orthogonal projection on R to the n yet, and the proof needs the orthogonal decomposition of R to the n"}
A projection matrix $P$ on $\mathbb{R}^n$, with $P^2 = P$, is the orthogonal projection onto its image exactly when $P^{\mathsf T} = P$.
:::

::: proof
Let $U = \operatorname{im} P$ and $W = \ker P$. Suppose $P^{\mathsf T} = P$. For $x = Pa$ in $U$ and $y$ in $W$, $x \cdot y = Pa \cdot y = a \cdot P^{\mathsf T} y = a \cdot Py = 0$. So $W \subseteq U^\perp$. Both have dimension $n - \dim U$, so $W = U^\perp$. Now suppose $W = U^\perp$. For any $x$ and $y$, the vector $y - Py$ is in $W$, so it is orthogonal to $Px$. Thus $Px \cdot y = Px \cdot Py$. The right side does not change when we exchange $x$ and $y$, so $Px \cdot y = x \cdot Py$ for all $x, y$, and $P^{\mathsf T} = P$.
:::

::: pitfall pit:inv-longer (A projection can make a vector longer)
An orthogonal projection never makes a vector longer: $\|v\|^2 = \|Pv\|^2 + \|v - Pv\|^2$. An oblique projection can. With $P$ from @ex:inv-oblique-plane, $v = (0, 1)$ has length $1$, but $Pv = (-2, 0)$ has length $2$. When $W$ comes close to $U$, the entries of $P$ grow without bound.
:::

::: figure fig:inv-oblique-projection {fig=a2-inv-oblique-projection width=0.95}
(a) The projection onto $U$ along $W$ moves $v$ parallel to $W$. (b) The orthogonal projection moves $v$ at a right angle to $U$. The two images of the same $v$ differ.
:::

A direct sum of many subspaces gives many projections in the same way.

::: proposition prop:inv-projection-family (A family of projections) {lean="none: Mathlib has internal direct sums, but not the family of projections of a direct sum with these three properties"}
Let $V = V_1 \oplus \dots \oplus V_k$, and let $P_j$ map each vector to its part in $V_j$. Then each $P_j$ is a projection with image $V_j$, $P_i P_j = 0$ for $i \neq j$, and $P_1 + \dots + P_k = I$.
:::

::: proof
$P_j$ is the projection onto $V_j$ along the sum $W_j$ of the other subspaces, and $V = V_j \oplus W_j$ by test 2. So $P_j$ is a projection with image $V_j$ by @thm:inv-projection-correspondence. For $i \neq j$, $P_j v$ is in $V_j \subseteq W_i$, so $P_i P_j v = 0$. Finally $v = P_1 v + \dots + P_k v$ is the splitting of $v$.
:::

The converse also holds: projections with $P_i P_j = 0$ for $i \neq j$ and with sum $I$ give a direct sum of their images (@exr:inv-projection-family).

::: check chk:inv-projections
Is $P = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$ a projection? If it is, onto which line does it project, and along which line? Is it an orthogonal projection?
:::
