---
title: Solutions
---

## Check yourself

::: answer chk:inner-products
1. No. The product is $(u_1 + u_2)(v_1 + v_2)$, and for $\mathbf{u} = \mathbf{v} = (1, -1)$ it gives $1 - 1 - 1 + 1 = 0$ with $\mathbf{u} \neq \mathbf{0}$. Positivity fails.
2. $\lVert x^2 \rVert^2 = \int_0^1 x^4 \, dx = \tfrac15$, so $\lVert x^2 \rVert = 1/\sqrt5$.
3. $(3, -2)$, since $2 \cdot 1 \cdot 3 + 3 \cdot 1 \cdot (-2) = 0$. Each nonzero multiple of it works too.
:::

::: answer chk:orthonormal-bases
1. Each vector has length $\sqrt{1 + 4 + 4}/3 = 1$, and the dot products are $(2 + 2 - 4)/9$, $(2 - 4 + 2)/9$ and $(4 - 2 - 2)/9$, all 0. By @thm:orthogonal-independent three orthonormal vectors in $\mathbb{R}^3$ form a basis. The coordinates of $(3, 0, 3)$ are $(3 + 0 + 6)/3 = 3$, $(6 + 0 - 6)/3 = 0$ and $(6 + 0 + 3)/3 = 3$.
2. $(a, b) = (\tfrac45, -\tfrac35)$ or $(a, b) = (-\tfrac45, \tfrac35)$.
3. $\lVert Q\mathbf{x} \rVert^2 = \mathbf{x}^{\mathsf T}Q^{\mathsf T}Q\mathbf{x} = \lVert \mathbf{x} \rVert^2$, so $\lVert Q\mathbf{x} \rVert = 5$.
:::

::: answer chk:complements
1. $W^{\perp}$ is the line of the vectors orthogonal to $(1, 0, 1)$ and $(0, 1, 1)$, that is, the solutions of $x + z = 0$ and $y + z = 0$. It is the line through $(1, 1, -1)$.
2. $C(A^{\mathsf T})^{\perp} = N(A)$ has dimension $5 - 2 = 3$, and $C(A)^{\perp} = N(A^{\mathsf T})$ has dimension $3 - 2 = 1$.
3. No. The complement of a line in $\mathbb{R}^3$ is a plane, by @thm:complement. The vector $(1, 1, 1)$ lies in the complement of the line through $(1, -1, 0)$, but so does $(0, 0, 1)$, which is not on the line through $(1, 1, 1)$.
:::

::: answer chk:projections
1. $\mathbf{a} \cdot \mathbf{b} = 6$ and $\mathbf{a} \cdot \mathbf{a} = 3$, so $\mathbf{p} = 2\mathbf{a} = (2, 2, 2)$ and $\mathbf{e} = (-1, 0, 1)$, with $\mathbf{e} \cdot \mathbf{a} = 0$.
2. $P = \tfrac15\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$, and $P^2 = \tfrac{1}{25}\begin{bmatrix} 5 & 10 \\ 10 & 20 \end{bmatrix} = P$.
3. $\mathbf{0}$. The vector $\mathbf{p} = \mathbf{0}$ lies in $W$, and $\mathbf{b} - \mathbf{0} = \mathbf{b}$ lies in $W^{\perp}$.
:::

::: answer chk:gram-schmidt
1. $\mathbf{q}_1 = (\tfrac35, \tfrac45)$. Then $(1, 0) \cdot \mathbf{q}_1 = \tfrac35$ and $\mathbf{v}_2 = (1, 0) - \tfrac35\mathbf{q}_1 = (\tfrac{16}{25}, -\tfrac{12}{25})$, of length $\tfrac45$, so $\mathbf{q}_2 = (\tfrac45, -\tfrac35)$.
2. $\lVert 1 \rVert = 1$, so $q_1 = 1$. Then $\langle x, 1 \rangle = \tfrac12$ and $v_2 = x - \tfrac12$, with $\lVert v_2 \rVert^2 = \int_0^1 (x - \tfrac12)^2 \, dx = \tfrac{1}{12}$. So $q_2 = 2\sqrt3\,(x - \tfrac12)$.
3. $Q = A$ and $R = I$. This is a factorization of the kind in @thm:qr, and there is only one.
:::

::: answer chk:orthogonal-matrices
1. The first row must be a unit vector orthogonal to $(\tfrac35, \tfrac45)$, so $(a, b) = (\tfrac45, -\tfrac35)$ or $(-\tfrac45, \tfrac35)$. Then the rows are orthonormal, so $QQ^{\mathsf T} = I$, and $Q$ is orthogonal by @prop:orthogonal-matrix.
2. All three are equal to $\det Q$, which is $1$ or $-1$: $\det Q^{\mathsf T} = \det Q$, $\det Q^{-1} = 1/\det Q = \det Q$, and $\det Q^3 = (\det Q)^3 = \det Q$.
3. $\lVert \mathbf{x} \rVert = \lVert Q\mathbf{x} \rVert = \sqrt{9 + 16 + 144} = 13$.
:::

::: answer chk:householder
1. By @prop:orth-householder-target, $\mathbf{v} = (0, 1) - (1, 0) = (-1, 1)$ and $H = I - \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. The mirror is the line $y = x$.
2. Since $x_1 = -3 < 0$, $\alpha = 5$ and $\mathbf{v} = (-3 - 5, 4) = (-8, 4)$. The reflection sends $\mathbf{x}$ to $(5, 0)$.
3. The normal of the second reflection has 0 in place 1. So $H_2$ keeps row 1, and on each column it changes only the entries $2, \dots, m$, by a linear map. In column 1 these entries are 0, and a linear map sends $\mathbf{0}$ to $\mathbf{0}$.
:::

## Exercises

::: solution exr:orth-check-inner
1. Yes. It is the weighted product @eq:orth-weighted with the weights 2 and 1.
2. No. It is not linear: $\langle \mathbf{0}, \mathbf{0} \rangle = 1$, while linearity gives $\langle 0\mathbf{x}, \mathbf{y} \rangle = 0$. Positivity fails too.
3. No. $\langle \mathbf{e}_1, \mathbf{e}_1 \rangle = 0$, and $\langle (1, -1), (1, -1) \rangle = -2$.
4. Yes. Symmetry and linearity hold because each term is a product of one entry of $\mathbf{x}$ and one of $\mathbf{y}$, and the two middle terms are symmetric. For positivity, $\langle \mathbf{x}, \mathbf{x} \rangle = x_1^2 + 2x_1x_2 + 2x_2^2 = (x_1 + x_2)^2 + x_2^2$, which is 0 only when $x_2 = 0$ and $x_1 + x_2 = 0$, that is, when $\mathbf{x} = \mathbf{0}$.
:::

::: solution exr:orth-project-lines
1. $\mathbf{a} \cdot \mathbf{b} = 7$ and $\mathbf{a} \cdot \mathbf{a} = 25$, so $\mathbf{p} = \tfrac{7}{25}(3, 4) = (\tfrac{21}{25}, \tfrac{28}{25})$ and $\mathbf{e} = (\tfrac{4}{25}, -\tfrac{3}{25})$. Check: $\tfrac{12 - 12}{25} = 0$.
2. $\mathbf{a} \cdot \mathbf{b} = 3$ and $\mathbf{a} \cdot \mathbf{a} = 2$, so $\mathbf{p} = (\tfrac32, 0, \tfrac32)$ and $\mathbf{e} = (-\tfrac12, 2, \tfrac12)$. Check: $-\tfrac12 + \tfrac12 = 0$.
3. $\mathbf{a} \cdot \mathbf{b} = 1$ and $\mathbf{a} \cdot \mathbf{a} = 4$, so $\mathbf{p} = (\tfrac14, \tfrac14, \tfrac14, \tfrac14)$ and $\mathbf{e} = (\tfrac34, -\tfrac14, -\tfrac14, -\tfrac14)$. Check: $\tfrac34 - \tfrac34 = 0$.
:::

::: solution exr:orth-check-orthonormal
1. Each vector has four entries $\pm\tfrac12$, so its length is $\sqrt{4/4} = 1$. Two different vectors agree in sign in exactly two places and differ in two, so their dot product is $\tfrac14(1 + 1 - 1 - 1) = 0$. Four orthonormal vectors in $\mathbb{R}^4$ form a basis by @thm:orthogonal-independent.
2. $\mathbf{v} \cdot \mathbf{q}_1 = \tfrac{10}{2} = 5$, $\mathbf{v} \cdot \mathbf{q}_2 = \tfrac{1 + 2 - 3 - 4}{2} = -2$, $\mathbf{v} \cdot \mathbf{q}_3 = \tfrac{1 - 2 + 3 - 4}{2} = -1$ and $\mathbf{v} \cdot \mathbf{q}_4 = \tfrac{1 - 2 - 3 + 4}{2} = 0$. So $\mathbf{v} = 5\mathbf{q}_1 - 2\mathbf{q}_2 - \mathbf{q}_3$, and $25 + 4 + 1 + 0 = 30 = 1 + 4 + 9 + 16$.
:::

::: solution exr:orth-gs-hand
$r_{11} = \lVert \mathbf{a}_1 \rVert = 2$ and $\mathbf{q}_1 = \tfrac12(1, 1, 1, 1)$. Then $r_{12} = \mathbf{a}_2 \cdot \mathbf{q}_1 = 5$ and $\mathbf{v}_2 = (1, 2, 3, 4) - \tfrac52(1, 1, 1, 1) = (-\tfrac32, -\tfrac12, \tfrac12, \tfrac32)$, with $r_{22} = \lVert \mathbf{v}_2 \rVert = \sqrt{5}$. So $\mathbf{q}_2 = (-3, -1, 1, 3)/(2\sqrt5)$, and
$$ \begin{bmatrix} 1 & 1 \\ 1 & 2 \\ 1 & 3 \\ 1 & 4 \end{bmatrix} = \begin{bmatrix} 1/2 & -3/(2\sqrt5) \\ 1/2 & -1/(2\sqrt5) \\ 1/2 & 1/(2\sqrt5) \\ 1/2 & 3/(2\sqrt5) \end{bmatrix} \begin{bmatrix} 2 & 5 \\ 0 & \sqrt5 \end{bmatrix} . $$
:::

::: solution exr:orth-angle-functions
1. $\lVert x \rVert^2 = \tfrac13$, $\lVert x^2 \rVert^2 = \tfrac15$ and $\langle x, x^2 \rangle = \int_0^1 x^3 \, dx = \tfrac14$. So $\lVert x \rVert = 1/\sqrt3$, $\lVert x^2 \rVert = 1/\sqrt5$, and $\cos\theta = \tfrac14\sqrt{15} \approx 0.968$, so $\theta \approx 14.5^\circ$. The two functions point almost the same way.
2. $\langle x^2 - cx, x \rangle = \tfrac14 - \tfrac{c}{3} = 0$ gives $c = \tfrac34$.
:::

::: solution exr:orth-complement-compute
1. The solutions of $x + 2y + 3z = 0$, with the basis $(-2, 1, 0)$, $(-3, 0, 1)$.
2. The solutions of $x_1 + x_3 = 0$ and $x_2 + x_4 = 0$, with the basis $(-1, 0, 1, 0)$, $(0, -1, 0, 1)$.
3. The plane is $\{(1, 1, 1)\}^{\perp}$, its line is $L$ through $(1, 1, 1)$, and $W = L^{\perp}$. By @thm:complement, $W^{\perp} = (L^{\perp})^{\perp} = L$, with the basis $(1, 1, 1)$.
:::

::: solution exr:orth-projection-matrix
1. With $A$ the matrix with the columns $(1, 0, 1)$ and $(1, 1, 0)$, $A^{\mathsf T}A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ and $(A^{\mathsf T}A)^{-1} = \tfrac13\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$. Then
$$ P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T} = \frac13\begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & -1 \\ 1 & -1 & 2 \end{bmatrix} . $$
It is symmetric, and a direct product gives $P^2 = \tfrac19\begin{bmatrix} 6 & 3 & 3 \\ 3 & 6 & -3 \\ 3 & -3 & 6 \end{bmatrix} = P$.
2. $\mathbf{n} = (1, -1, -1)$ is orthogonal to both columns. Then $I - P = \tfrac13\begin{bmatrix} 1 & -1 & -1 \\ -1 & 1 & 1 \\ -1 & 1 & 1 \end{bmatrix} = \mathbf{n}\mathbf{n}^{\mathsf T}/3$.
3. $P\mathbf{b}$ lies in $C(P)$. For each vector $P\mathbf{y}$ of $C(P)$, $(\mathbf{b} - P\mathbf{b}) \cdot P\mathbf{y} = (P^{\mathsf T}(\mathbf{b} - P\mathbf{b})) \cdot \mathbf{y} = (P\mathbf{b} - P^2\mathbf{b}) \cdot \mathbf{y} = 0$ by @eq:transpose-dot. So $P\mathbf{b}$ is the orthogonal projection of $\mathbf{b}$ on $C(P)$.
:::

::: solution exr:orth-qr-small
$\mathbf{q}_1 = \tfrac12(1, 1, 1, 1)$ with $r_{11} = 2$, $r_{12} = (3 + 1 + 1 + 3)/2 = 4$, $\mathbf{v}_2 = (3, 1, 1, 3) - 2(1, 1, 1, 1) = (1, -1, -1, 1)$, $r_{22} = 2$ and $\mathbf{q}_2 = \tfrac12(1, -1, -1, 1)$. So
$$ Q = \frac12\begin{bmatrix} 1 & 1 \\ 1 & -1 \\ 1 & -1 \\ 1 & 1 \end{bmatrix}, \qquad R = \begin{bmatrix} 2 & 4 \\ 0 & 2 \end{bmatrix} . $$
Then $Q^{\mathsf T}\mathbf{b} = (5, 0)$, and $R\hat{\mathbf{x}} = (5, 0)$ gives $\hat x_2 = 0$ and $\hat x_1 = \tfrac52$. The projection is $A\hat{\mathbf{x}} = (\tfrac52, \tfrac52, \tfrac52, \tfrac52)$, and the error $(-\tfrac32, -\tfrac12, \tfrac12, \tfrac32)$ is orthogonal to both columns.
:::

::: solution exr:orth-four-subspaces
The row operation $R_2 \to R_2 - 2R_1$ gives the rows $(1, 2, 0)$ and $(0, 0, 1)$, so $\operatorname{rank} A = 2$. The row space has the basis $(1, 2, 0)$, $(0, 0, 1)$, and the null space has the basis $(-2, 1, 0)$; both rows are orthogonal to $(-2, 1, 0)$, and $2 + 1 = 3$. The column space is all of $\mathbb{R}^2$, with the basis $(1, 2)$, $(0, 1)$, and the left null space is $\{\mathbf{0}\}$, with the empty basis; $2 + 0 = 2$. For the splitting, $\mathbf{x}_n$ is the projection of $\mathbf{x}$ on the null space, $\tfrac{-2 + 1}{5}(-2, 1, 0) = (\tfrac25, -\tfrac15, 0)$, and $\mathbf{x}_r = \mathbf{x} - \mathbf{x}_n = (\tfrac35, \tfrac65, 1) = \tfrac35(1, 2, 0) + (0, 0, 1)$. Then $A\mathbf{x} = (3, 7)$ and $A\mathbf{x}_r = (\tfrac35 + \tfrac{12}{5}, \tfrac65 + \tfrac{24}{5} + 1) = (3, 7)$.
:::

::: solution exr:orth-parallelogram
1. By @prop:orth-pythagoras, $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + 2\langle \mathbf{u}, \mathbf{v} \rangle + \lVert \mathbf{v} \rVert^2$, and with $-\mathbf{v}$ in place of $\mathbf{v}$, $\lVert \mathbf{u} - \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 - 2\langle \mathbf{u}, \mathbf{v} \rangle + \lVert \mathbf{v} \rVert^2$. Add. In a parallelogram with the sides $\mathbf{u}$ and $\mathbf{v}$, the sum of the squares of the two diagonals is the sum of the squares of the four sides.
2. For $\mathbf{u} = (1, 0)$ and $\mathbf{v} = (0, 1)$, $\lVert \mathbf{u} + \mathbf{v} \rVert_{\max} = \lVert \mathbf{u} - \mathbf{v} \rVert_{\max} = 1$, so the left side of the law is 2, while the right side is $2 + 2 = 4$. Since the law holds for each inner product, no inner product gives these lengths.
:::

::: solution exr:orth-reflector-three
1. $\lVert \mathbf{x} \rVert = 3$ and $x_1 > 0$, so $\alpha = -3$ and $\mathbf{v} = (1 + 3, 2, 2) = (4, 2, 2)$, with $\mathbf{v}^{\mathsf T}\mathbf{v} = 24$. Then
$$ H = I - \frac{1}{12}\begin{bmatrix} 16 & 8 & 8 \\ 8 & 4 & 4 \\ 8 & 4 & 4 \end{bmatrix} = \frac13\begin{bmatrix} -1 & -2 & -2 \\ -2 & 2 & -1 \\ -2 & -1 & 2 \end{bmatrix} . $$
2. $H\mathbf{x} = \tfrac13(-1 - 4 - 4, -2 + 4 - 2, -2 - 2 + 4) = (-3, 0, 0)$. $H$ is symmetric by its form. The columns of $H$ have length $\sqrt{1 + 4 + 4}/3 = 1$ and their dot products are $(2 - 4 + 2)/9 = 0$, $(2 + 2 - 4)/9 = 0$ and $(4 - 2 - 2)/9 = 0$, so $H^{\mathsf T}H = H^2 = I$.
3. $H(0, 3, 0) = (-2, 2, -1)$, the second column of $H$ times 3, and its length is $\sqrt{4 + 4 + 1} = 3$.
:::

::: solution exr:orth-nearest-line
The normal equations are $\langle 1, 1 \rangle a + \langle x, 1 \rangle b = \langle x^2, 1 \rangle$ and $\langle 1, x \rangle a + \langle x, x \rangle b = \langle x^2, x \rangle$, that is, $a + \tfrac12 b = \tfrac13$ and $\tfrac12 a + \tfrac13 b = \tfrac14$. They give $b = 1$ and $a = -\tfrac16$, so the nearest polynomial is $x - \tfrac16$. The error $e = x^2 - x + \tfrac16$ has $\langle e, 1 \rangle = \tfrac13 - \tfrac12 + \tfrac16 = 0$ and $\langle e, x \rangle = \tfrac14 - \tfrac13 + \tfrac{1}{12} = 0$. Since $e$ is orthogonal to $x - \tfrac16$, $\lVert e \rVert^2 = \langle e, x^2 \rangle = \tfrac15 - \tfrac14 + \tfrac{1}{18} = \tfrac{1}{180}$, and the distance is $1/\sqrt{180} = 1/(6\sqrt5) \approx 0.075$.
:::

::: hint exr:orth-complement-proof
1. Write $\mathbf{v} = \sum_i \langle \mathbf{v}, \mathbf{q}_i \rangle \mathbf{q}_i$ by @eq:orth-coordinates. The vector $\mathbf{v}$ lies in $W^{\perp}$ exactly when $\langle \mathbf{v}, \mathbf{q}_i \rangle = 0$ for $i \le k$. Then $\dim W^{\perp} = n - k$, and the same argument with the roles of the two parts of the basis exchanged gives $(W^{\perp})^{\perp} = W$.
2. For the first, a vector is orthogonal to each $\mathbf{u} + \mathbf{w}$ exactly when it is orthogonal to each $\mathbf{u}$ and each $\mathbf{w}$. For the second, apply the first to $U^{\perp}$ and $W^{\perp}$ and take complements, with $(X^{\perp})^{\perp} = X$.
:::

::: hint exr:orth-group
1. Follow @prop:orth-matrix-group.
2. If $Q$ is upper triangular, so is $Q^{-1}$: back substitution solves $Q\mathbf{x} = \mathbf{e}_j$ with $x_i = 0$ for $i > j$, and this $\mathbf{x}$ is column $j$ of $Q^{-1}$. But $Q^{-1} = Q^{\mathsf T}$ is lower triangular. A matrix that is both is diagonal, and its diagonal entries $d$ satisfy $d^2 = 1$.
3. $Q_2^{\mathsf T}Q_1$ is orthogonal and $R_2R_1^{-1}$ is upper triangular with a positive diagonal, so both are $I$.
:::

::: hint exr:orth-legendre
1. $\langle x^k, x^l \rangle = \int_{-1}^1 x^{k+l} \, dx$ is $2/(k + l + 1)$ when $k + l$ is even and 0 when it is odd. For $x^3$ you need only its projection on $x$, and $\langle x^3, x \rangle / \langle x, x \rangle = \tfrac{2/5}{2/3} = \tfrac35$.
2. $P_0 = 1$, $P_1 = x$, $P_2 = \tfrac12(3x^2 - 1)$, $P_3 = \tfrac12(5x^3 - 3x)$.
3. The product of an odd and an even power is an odd function.
:::

::: hint exr:orth-reorthogonalize
The second pass removes the part along $\mathbf{q}_1, \dots, \mathbf{q}_{j-1}$ that round-off put back in the first pass. In double precision the loss with two passes stays near $10^{-15}$ for all four orders, while the classical process with one pass reaches about 1 from the order 8 on. The second pass costs twice as many operations.
:::

::: hint exr:orth-householder-count
1. At stage $k$ the block has $m - k + 1$ rows and $n - k + 1$ columns. Each column needs a dot product with $\mathbf{v}$ and an update, about $4(m - k + 1)$ operations. Sum $4(m - k + 1)(n - k + 1)$ over $k = 1, \dots, n$ with $\sum j \approx n^2/2$ and $\sum j^2 \approx n^3/3$.
2. Step $j$ of @alg:gram-schmidt computes $j - 1$ dot products and $j - 1$ updates of length $m$, about $4m(j - 1)$ operations, so about $2mn^2$ in all.
3. Count each multiplication and each addition by one, inside the innermost loops.
:::

::: hint exr:orth-cartan-dieudonne
Use induction on $n$. For $n = 1$, $Q = \pm 1$, and $-1$ is a reflection. For $n > 1$, if $Q\mathbf{e}_1 \neq \mathbf{e}_1$, let $H$ be the reflection of @prop:orth-householder-target that sends $Q\mathbf{e}_1$ to $\mathbf{e}_1$; otherwise let $H = I$. Then $HQ$ is orthogonal and fixes $\mathbf{e}_1$, so it maps $\mathbf{e}_1^{\perp}$ to itself, and $HQ = \begin{bmatrix} 1 & 0 \\ 0 & Q' \end{bmatrix}$ with an orthogonal $Q'$ of size $n - 1$. A reflection of $\mathbb{R}^{n-1}$ with the normal $\mathbf{v}'$ is the block of the reflection of $\mathbb{R}^n$ with the normal $(0, \mathbf{v}')$. For the determinant, each reflection has $\det H = -1$, by @prop:orth-householder and a basis of $\mathbf{v}$ and $\mathbf{v}^{\perp}$.
:::
