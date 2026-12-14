---
title: Solutions
---

## Check yourself

::: answer chk:linear-maps
1. $(x, y) \mapsto (y, x)$ and $(x, y) \mapsto (2x - y, 0)$ are linear. The map $(x, y) \mapsto (x + 1, y)$ is not, since it sends $\mathbf{0}$ to $(1, 0)$. The map $(x, y) \mapsto (|x|, y)$ is not, since it sends $(-1, 0)$ to $(1, 0)$, not to $-T(1, 0) = (-1, 0)$.
2. $(2, 0) = (1, 1) + (1, -1)$, so $T(2, 0) = (3, 1) + (1, -1) = (4, 0)$. And $(0, 1) = \tfrac12(1, 1) - \tfrac12(1, -1)$, so $T(0, 1) = \tfrac12(3, 1) - \tfrac12(1, -1) = (1, 1)$.
3. $x(p + q) = xp + xq$ and $x(cp) = c(xp)$. Multiplication by $x$ raises the degree by one, so it sends $\mathcal{P}_2$ into $\mathcal{P}_3$.
:::

::: answer chk:kernel-and-image
1. $(x - y, y - z) = \mathbf{0}$ exactly when $x = y = z$, so the kernel is the line through $(1, 1, 1)$. The image contains $T(1, 0, 0) = (1, 0)$ and $T(0, 0, -1) = (0, 1)$, so it is $\mathbb{R}^2$.
2. It is not injective: $x(x - 1)$ goes to $(0, 0)$. It is surjective: the constant $c$ goes to $(c, c)$ and $x$ goes to $(0, 1)$, and these vectors span $\mathbb{R}^2$.
3. One solution is the constant $2$. The kernel of evaluation at 0 is the set of the polynomials $bx + cx^2$. So the solutions are $2 + bx + cx^2$ for all numbers $b$, $c$.
:::

::: answer chk:rank-nullity
1. The image is $\mathbb{R}^3$, so the kernel has the dimension $5 - 3 = 2$.
2. No. $\dim \mathcal{P}_4 = 5 > 4 = \dim \mathbb{R}^{2 \times 2}$, so by @cor:dimension-bounds the map is not injective.
3. The constant $c$ goes to $c$, so the map is surjective and the rank is 1. The nullity is $4 - 1 = 3$.
:::

::: answer chk:matrix-of-a-map
1. $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, and $\begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \end{bmatrix}$, since $\mathbf{e}_1 \mapsto (0, 1)$, $\mathbf{e}_2 \mapsto (0, 0)$ and $\mathbf{e}_3 \mapsto (1, 0)$.
2. $T1 = (1, 0)$, $Tx = (1, 1)$ and $Tx^2 = (0, 2)$, so the matrix is $\begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 2 \end{bmatrix}$.
3. $\begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{bmatrix}$. It sends $(4, -2, 5)$ to $(-2, 10, 0)$, so $D(4 - 2x + 5x^2) = -2 + 10x$.
:::

::: answer chk:change-of-basis
1. $P = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ and $P^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$. The new coordinates of $(3, 4)$ are $P^{-1}(3, 4) = (-1, 5)$, and indeed $-(2, 1) + 5(1, 1) = (3, 4)$.
2. $P = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, $AP = \begin{bmatrix} 1 & 3 \\ 0 & 3 \end{bmatrix}$ and $P^{-1}AP = \begin{bmatrix} 1 & 0 \\ 0 & 3 \end{bmatrix}$. The vector $(1, 1)$ is stretched by 3.
3. No. Their traces are 3 and 4, and by @prop:similar-trace similar matrices have the same trace.
:::

::: answer chk:isomorphisms
1. $\mathbb{R}^6$, $\mathcal{P}_5$ and $\mathbb{R}^{2 \times 3}$ have dimension 6, so they are isomorphic to each other. $\mathcal{P}_6$ has dimension 7 and $\mathbb{R}^{3 \times 3}$ has dimension 9, so each of these two is isomorphic to none of the others.
2. The map has the matrix $\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, so it is linear. If $x + y = 0$ and $x - y = 0$, then $x = y = 0$, so it is injective, and by @cor:injective-iff-surjective it is an isomorphism. The inverse is $(u, v) \mapsto \bigl(\tfrac12(u + v),\ \tfrac12(u - v)\bigr)$.
3. No. The second column is twice the first, so the columns are dependent, statement 3 fails, and so statement 4 fails too.
:::

::: answer chk:graphics
1. $\begin{bmatrix} 1 & 0 & -1 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{bmatrix}$. It sends $(2, 2, 1)$ to $(1, 5, 1)$, the point $(1, 5)$.
2. The rotation by $180^\circ$ about $\mathbf{c} = (1, 1)$ is $\mathbf{v} \mapsto -(\mathbf{v} - \mathbf{c}) + \mathbf{c} = -\mathbf{v} + (2, 2)$, with the matrix $\begin{bmatrix} -1 & 0 & 2 \\ 0 & -1 & 2 \\ 0 & 0 & 1 \end{bmatrix}$.
3. By @eq:perspective, $(3, 0, -6)$ appears at $(3/6, 0) = (0.5, 0)$, and $(3, 0, -12)$ at $(0.25, 0)$: twice as far, half as far from the center.
:::

## Exercises

::: solution exr:which-linear
1. Not linear: $T(2(1, 1)) = (4, 4)$, but $2T(1, 1) = (4, 2)$.
2. Linear: it is the map of the matrix $\begin{bmatrix} 2 & 0 & -1 \\ 0 & 0 & 0 \end{bmatrix}$.
3. Linear: it is the sum of two evaluations.
4. Not linear: $(2 \cdot 1)^2 = 4$, but $2 \cdot 1^2 = 2$.
5. Linear: $B(A + C) = BA + BC$ and $B(cA) = c(BA)$.
6. Not linear: $(2I)^{\mathsf T}(2I) = 4I$, but $2(I^{\mathsf T}I) = 2I$.
:::

::: solution exr:standard-matrices
1. $\mathbf{e}_1 \mapsto (\cos\theta, \sin\theta)$ and $\mathbf{e}_2 \mapsto (-\sin\theta, \cos\theta)$, so the matrix is $\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$.
2. The nearest point to $\mathbf{e}_1$ on the line is $(\tfrac12, \tfrac12)$, and the same holds for $\mathbf{e}_2$. The matrix is $\frac12\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$.
3. $\begin{bmatrix} 1 & -1 & 0 \\ 0 & 0 & 2 \end{bmatrix}$.
4. $\mathbf{e}_1 \mapsto \mathbf{e}_2$, $\mathbf{e}_2 \mapsto \mathbf{e}_3$ and $\mathbf{e}_3 \mapsto \mathbf{e}_1$, so the matrix is $\begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$. Three steps move each coordinate back to its place, so the cube is $I$.
:::

::: solution exr:matrix-in-bases
1. $T1 = (1, 1)$, $Tx = (0, 1)$ and $Tx^2 = (0, 1)$, so the matrix is $\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 1 \end{bmatrix}$.
2. $T\bigl(x(x - 1)\bigr) = (0, 0)$, so the matrix is $\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \end{bmatrix}$.
3. The first two columns are independent, so the rank is 2, and the third column shows that $x(x - 1)$ lies in the kernel. By @thm:rank-nullity-maps the nullity is $3 - 2 = 1$, so the kernel is the set of the multiples of $x(x - 1)$.
:::

::: solution exr:kernels-images
1. $D^2p = 0$ exactly when $p$ has degree at most 1, so $\ker D^2 = \mathcal{P}_1$, of dimension 2. The image is $\mathcal{P}_2$, of dimension 3, and $5 = 2 + 3$.
2. The kernel is the set of the matrices with trace 0, of dimension 8. The image is $\mathbb{R}$, and $9 = 8 + 1$.
3. The kernel is the set of the symmetric matrices, of dimension $n(n + 1)/2$: the entries on and above the diagonal are free. Each $B = A - A^{\mathsf T}$ has $B^{\mathsf T} = -B$, and the space of such matrices has dimension $n(n - 1)/2$. By the theorem the image has dimension $n^2 - n(n + 1)/2 = n(n - 1)/2$, so it is that whole space.
4. $MX = 0$ exactly when each column of $X$ lies in $N(M)$, the multiples of $(2, -1)$. So the kernel has dimension 2. The columns of $MX$ lie in $C(M)$, the multiples of $(1, 2)$, and each such matrix is a value: so the image has dimension 2, and $4 = 2 + 2$.
:::

::: solution exr:shift-polynomial
1. $(p + q)(x + 1) = p(x + 1) + q(x + 1)$ and $(cp)(x + 1) = c\,p(x + 1)$. Since $S1 = 1$, $Sx = 1 + x$ and $Sx^2 = 1 + 2x + x^2$, the matrix is $\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{bmatrix}$.
2. The map $p(x) \mapsto p(x - 1)$ undoes $S$. Its matrix is $\begin{bmatrix} 1 & -1 & 1 \\ 0 & 1 & -2 \\ 0 & 0 & 1 \end{bmatrix}$, and the product of the two matrices is $I$.
3. $D1 = 0$, $D(x + 1) = 1$ and $D(x + 1)^2 = 2(x + 1)$, so the matrix is $\begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{bmatrix}$, the same as in the basis $1, x, x^2$. The change of basis matrix $P$ has the columns $[1]$, $[x + 1]$, $[(x + 1)^2]$, so $P = [S]$. By @thm:change-of-basis and @thm:composition-matrix the new matrix is $[S]^{-1}[D][S] = [S^{-1}DS]$. The derivative of $p(x + 1)$ is $p'(x + 1)$, so $DS = SD$ and $S^{-1}DS = D$.
:::

::: solution exr:x-derivative
1. $T x^k = x \cdot kx^{k-1} = kx^k$, so the matrix is diagonal with the entries $0, 1, 2, 3$.
2. The kernel is the set of the constants. The image is spanned by $x$, $x^2$, $x^3$: it is the set of the polynomials with $p(0) = 0$.
3. $T - cI$ has the diagonal matrix with the entries $-c, 1 - c, 2 - c, 3 - c$. It is an isomorphism exactly when no entry is 0, that is, when $c$ is not 0, 1, 2 or 3.
:::

::: solution exr:projection-change
1. $T(1, 2) = (1, 2)$ and $T(-2, 1) = \mathbf{0}$, so the matrix is $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$.
2. With $P = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$, $A = P\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}P^{-1} = \begin{bmatrix} 1 & 0 \\ 2 & 0 \end{bmatrix} \cdot \frac15\begin{bmatrix} 1 & 2 \\ -2 & 1 \end{bmatrix} = \frac15\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$.
3. $A^2 = \frac1{25}\begin{bmatrix} 5 & 10 \\ 10 & 20 \end{bmatrix} = A$. A point that is already on the line does not move, so a second projection changes nothing.
:::

::: solution exr:sequence-shifts
1. $LR(a_1, a_2, \dots) = L(0, a_1, a_2, \dots) = (a_1, a_2, \dots)$. But $RL(a_1, a_2, \dots) = (0, a_2, a_3, \dots)$, which differs from the sequence when $a_1 \neq 0$.
2. $\ker L$ is the set of the sequences $(c, 0, 0, \dots)$, and $L$ is surjective. $\ker R = \{\mathbf{0}\}$, and $\operatorname{im} R$ is the set of the sequences with $a_1 = 0$. Since $R$ is injective, $\ker RL = \ker L$, and $\operatorname{im} RL = \operatorname{im} R$.
3. In a basis, $S$ and $T$ become square matrices with $[S][T] = I$ by @thm:composition-matrix. By @thm:one-sided-inverse also $[T][S] = I$, so $TS = I$.
:::

::: solution exr:isomorphism-basis
1. If $\sum c_i\,T\mathbf{v}_i = \mathbf{0}$, then $T(\sum c_i\mathbf{v}_i) = \mathbf{0}$, and since $T$ is injective, $\sum c_i\mathbf{v}_i = \mathbf{0}$. Independence gives $c_i = 0$ for each $i$.
2. Each $\mathbf{w}$ in $W$ is $T\mathbf{v}$ for some $\mathbf{v}$, and $\mathbf{v} = \sum c_i\mathbf{v}_i$. So $\mathbf{w} = \sum c_i\,T\mathbf{v}_i$.
3. $T(U)$ is the image of $T$ restricted to $U$, a linear map of $U$ to $W$, so it is a subspace by @prop:kernel-image-subspaces. The restriction is injective, so by @thm:rank-nullity-maps $\dim T(U) = \dim U - 0$.
:::

::: solution exr:affine-moves
1. The reflection sends $(x, y)$ to $(x, 2 - y)$, with the matrix $\begin{bmatrix} 1 & 0 & 0 \\ 0 & -1 & 2 \\ 0 & 0 & 1 \end{bmatrix}$.
2. With $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ and $\mathbf{c} = (1, 2)$, $R\mathbf{c} = (-2, 1)$ and $\mathbf{c} - R\mathbf{c} = (3, 1)$. The matrix is $\begin{bmatrix} 0 & -1 & 3 \\ 1 & 0 & 1 \\ 0 & 0 & 1 \end{bmatrix}$, and it keeps $(1, 2)$.
3. The rotation by $\theta$ about $\mathbf{c}$ has the matrix with the blocks $R_\theta$ and $\mathbf{c} - R_\theta\mathbf{c}$, and the rotation by $-\theta$ about $\mathbf{d}$ has the blocks $R_{-\theta}$ and $\mathbf{d} - R_{-\theta}\mathbf{d}$. By @prop:affine-matrix the composition has the upper left block $R_{-\theta}R_\theta = I$, so it is a translation.
:::

::: hint exr:rank-nullity-second-proof
For independence, apply $T$ to $\sum a_i\mathbf{u}_i + \sum b_j\mathbf{k}_j = \mathbf{0}$: this gives $\sum a_i\mathbf{w}_i = \mathbf{0}$. For spanning, write $T\mathbf{v} = \sum a_i\mathbf{w}_i$ and show that $\mathbf{v} - \sum a_i\mathbf{u}_i$ lies in the kernel. The image has finite dimension because $T$ sends a basis of $V$ to a finite list that spans $\operatorname{im} T$.
:::

::: hint exr:kernel-equals-image
1. Equal dimensions $k$ would give $3 = k + k$.
2. Try $T(x_1, x_2, x_3, x_4) = (x_3, x_4, 0, 0)$.
3. Each $T\mathbf{v}$ lies in the image, so in the kernel, and $T(T\mathbf{v}) = \mathbf{0}$. Conversely, $T(T\mathbf{v}) = \mathbf{0}$ says that $T\mathbf{v}$ lies in the kernel.
:::

::: hint exr:product-rank
1. Each $ST\mathbf{v}$ is a value of $S$. The image of $ST$ is the image of $S$ restricted to $\operatorname{im} T$, so its dimension is at most $\dim \operatorname{im} T$ by @thm:rank-nullity-maps.
2. Use @thm:composition-matrix with the standard bases.
3. Try $A = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ and $B = \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$.
:::

::: hint exr:st-and-ts
1. If $T\mathbf{v} = \mathbf{0}$, then $\lambda\mathbf{v} = S(T\mathbf{v}) = \mathbf{0}$, which is impossible. Then $TS(T\mathbf{v}) = T(ST\mathbf{v}) = T(\lambda\mathbf{v}) = \lambda\,T\mathbf{v}$.
2. Try $T(x, y) = x$ and $S(x) = (x, 0)$, with $\mathbf{v} = (0, 1)$.
:::

::: hint exr:space-of-maps
1. Coordinates respect sums and multiples, so $[S + T] = [S] + [T]$ and $[cT] = c[T]$ column by column. By @prop:map-from-basis each matrix is the matrix of exactly one linear map.
2. Use @thm:isomorphic-iff-dimension.
3. The matrix with the entry 1 at the place $(i, j)$ belongs to the map that sends $\mathbf{v}_j$ to $\mathbf{w}_i$ and the other basis vectors of $\mathcal{B}$ to $\mathbf{0}$.
:::

::: hint exr:rank-normal-form
1. Take $\mathcal{B} = (\mathbf{v}_1, \dots, \mathbf{v}_r, \mathbf{k}_1, \dots, \mathbf{k}_q)$ from the proof, and extend $T\mathbf{v}_1, \dots, T\mathbf{v}_r$ to a basis $\mathcal{C}$ of $W$.
2. Both matrices are equal to the same matrix $N_r$ after a change of the bases of $\mathbb{R}^n$ and $\mathbb{R}^m$. For the converse, invertible factors do not change the rank, as in the proof of @prop:similar-trace.
:::

::: hint exr:hermite-interpolation
1. $p(0) = p'(0) = 0$ gives $p = x^2(a + bx)$. Then $p(1) = a + b = 0$ and $p'(1) = 2a + 3b = 0$ give $a = b = 0$. Both spaces have dimension 4, so use @cor:injective-iff-surjective.
2. $p = 1 + cx^2 + dx^3$ with $1 + c + d = 0$ and $2c + 3d = 0$, so $p = 1 - 3x^2 + 2x^3$.
3. The four polynomials $H^{-1}\mathbf{e}_i$ are a basis of $\mathcal{P}_3$. Each piece of a curve with given end points and end slopes is one combination of them, and neighbouring pieces join without a corner.
:::

::: hint exr:sylvester-rank
The map of $A$ on $C(B)$ has the image $C(AB)$ and the kernel $N(A) \cap C(B)$. So $\operatorname{rank}(AB) = \operatorname{rank} B - \dim(N(A) \cap C(B)) \ge \operatorname{rank} B - \dim N(A)$, and $\dim N(A) = n - \operatorname{rank} A$. For equality with $AB = 0$, take the $n \times n$ diagonal matrices $A$ with $r$ ones and then zeros, and $B$ with $r$ zeros and then ones.
:::

::: hint exr:rodrigues-rotation
1. The rotation keeps $(\mathbf{k} \cdot \mathbf{v})\mathbf{k}$. In the plane orthogonal to $\mathbf{k}$, the vector $\mathbf{k} \times \mathbf{v}_\perp$ is $\mathbf{v}_\perp$ turned by $90^\circ$, with the same length, so the rotation sends $\mathbf{v}_\perp$ to $(\cos t)\mathbf{v}_\perp + (\sin t)\,\mathbf{k} \times \mathbf{v}_\perp$. Use $\mathbf{k} \times \mathbf{v}_\perp = \mathbf{k} \times \mathbf{v}$.
2. $(\mathbf{k} \cdot \mathbf{v})\mathbf{k} = \mathbf{k}\mathbf{k}^{\mathsf T}\mathbf{v}$ and $\mathbf{k} \times \mathbf{v} = K\mathbf{v}$.
3. With $\cos t = -\tfrac12$, $\sin t = \tfrac{\sqrt3}{2}$ and $\mathbf{k}\mathbf{k}^{\mathsf T}$ the matrix with all entries $\tfrac13$, the result is $R = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$.
4. Move $\mathbf{c}$ to the origin, rotate, and move it back, as in @ex:rotation-about-point. The function `RotateAxis` in `examples/A1/graphics/transform.go` builds the rotation about a line through the origin.
:::
