---
title: Solutions
---

## Check yourself

::: answer chk:csa-quaternions
1. $(i + j)^2 = i^2 + ij + ji + j^2 = 2 + 3 = 5$, since $ji = -ij$. By @eq:csa-norm, $N(1 + i + j) = 1 - 2 - 3 = -4$.
2. $N(2 + ij) = 4 + 1 = 5$, so $(2 + ij)^{-1} = \frac{1}{5}(2 - ij)$.
3. No. The norm is $x_0^2 + x_1^2 - x_2^2 - x_3^2$, and $N(1 + j) = 0$. So $(-1, 1)_{\mathbb{Q}} \cong M_2(\mathbb{Q})$ by @prop:csa-quaternion-simple.
:::

::: answer chk:csa-central-simple
1. No. Its center is $k$, but the strictly upper triangular matrices form an ideal, so it is not simple.
2. The dimension is $4 \cdot 4 = 16$. It is central simple by @thm:csa-tensor.
3. $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{H} \cong \mathbb{H} \otimes_{\mathbb{R}} \mathbb{C}$, and @thm:csa-tensor with $A = \mathbb{H}$ and the simple algebra $B = \mathbb{C}$ makes it simple.
:::

::: answer chk:csa-skolem-noether
1. $u = 1 + ij$. Here $ui = i + (ij)i = i + j$ and $ju = j + j(ij) = j + i$, so $ui = ju$ and $uiu^{-1} = j$. It is the rotation by $\pi/2$ about $ij$.
2. No. It reverses products: $(E_{12}E_{21})^{\mathsf{T}} = E_{11}$, but $E_{12}^{\mathsf{T}}E_{21}^{\mathsf{T}} = E_{21}E_{12} = E_{22}$. It is an isomorphism $M_2(k) \to M_2(k)^{\mathrm{op}}$.
3. $j = \cos(\pi/2) + \sin(\pi/2)\, j$, so $c_j$ is the rotation by $\pi$ about $j$. It maps $i \mapsto -i$, $j \mapsto j$ and $ij \mapsto -ij$.
:::

::: answer chk:csa-centralizer
1. A matrix that commutes with $E_{11}$, $E_{22}$ and $E_{33}$ is diagonal, so the centralizer is the algebra itself. It is $\mathbb{Q}^3$, which is not simple. Here $3 \cdot 3 = 9$ holds, though the theorem does not apply.
2. Degree $3$, by @prop:csa-maximal-subfield.
3. By the proof of @prop:csa-quaternion-simple, $jx - xj = -2x_1\, ij + 2x_3\, i$ for $a = b = -1$. So $C_{\mathbb{H}}(j) = \mathbb{R} + \mathbb{R}j$.
:::

::: answer chk:csa-brauer
1. $[\mathbb{H}]^3 = [\mathbb{H}]$. The algebra is $M_4(\mathbb{R}) \otimes \mathbb{H} \cong M_4(\mathbb{H})$, of dimension $64$.
2. The center of $\mathbb{C}$ is $\mathbb{C}$, so $\mathbb{C}$ is not central simple over $\mathbb{R}$.
3. No. Both have dimension $16$, but $M_2(\mathbb{H})$ has the division algebra $\mathbb{H}$ and $M_4(\mathbb{R})$ has $\mathbb{R}$, and these are unique by @thm:artw-wedderburn.
:::

::: answer chk:csa-little-wedderburn
1. $\Phi_4(t) = t^2 + 1$, since its roots are $\pm\mathrm{i}$. So $\Phi_4(3) = 10$.
2. Here $q = 3$ and $n = 4$, so each $d_i = 2$ and the equation reads $80 = 2 + 10m$. But $78$ is not a multiple of $10$.
3. $x = 0$, $y = 1$: $0 - 2 = -2 = 3$ in $\mathbb{F}_5$.
:::

::: answer chk:csa-splitting
1. $\mathbb{Q}(\sqrt{-1})$. It is the subfield $\mathbb{Q} + \mathbb{Q}i$ of degree $2$, so it splits $(-1, -1)_{\mathbb{Q}}$ by @prop:csa-subfield-splits.
2. Yes. $(2, 3)_{\mathbb{Q}} \otimes \mathbb{R} \cong (2, 3)_{\mathbb{R}}$, and $(\sqrt 2 + i)(\sqrt 2 - i) = 2 - 2 = 0$ there, so it is $M_2(\mathbb{R})$.
3. $1 + I + J + IJ = \begin{bmatrix} 1 + \mathrm{i} & 1 + \mathrm{i} \\ -1 + \mathrm{i} & 1 - \mathrm{i} \end{bmatrix}$.
:::

## Exercises

::: solution exr:csa-arith
1. With $a = 2$ and $b = -3$: $(1 + i)(j + ij) = j + ij + ij + i(ij) = j + 2ij + 2j = 3j + 2ij$. And $(j + ij)(1 + i) = j + ji + ij + (ij)i = j - ij + ij - 2j = -j$.
2. $N(1 + i) = 1 - 2 = -1$ and $N(j + ij) = 3 - 6 = -3$, with product $3$. Also $N(3j + 2ij) = 27 - 24 = 3$ and $N(-j) = 3$.
3. $N(1 + j) = 1 + 3 = 4$, so $(1 + j)^{-1} = \frac{1}{4}(1 - j)$. Check: $(1 + j)(1 - j) = 1 - j^2 = 4$.
:::

::: solution exr:csa-square-minus-one
1. Write $x = x_0 + v$ with $v$ pure. Then $x^2 = x_0^2 - N(v) + 2x_0v$. So $x^2 = -1$ forces $x_0v = 0$ and $x_0^2 - N(v) = -1$. If $v = 0$, then $x_0^2 = -1$, which is impossible. So $x_0 = 0$ and $N(v) = 1$: the roots are the pure quaternions of length $1$, a whole sphere.
2. The bound on roots uses $t^2 + 1 = (t - x)(t + x)$, which needs $x$ to commute with $t$. In $\mathbb{H}$ the product of two polynomials does not evaluate as a product.
:::

::: solution exr:csa-which-division
By @prop:csa-quaternion-norm and @eq:csa-norm. For $(-1, 2)_{\mathbb{Q}}$, $N = x_0^2 + x_1^2 - 2x_2^2 - 2x_3^2$, and $N(1 + i + j) = 0$, so it is not a division ring. For $(-1, -3)_{\mathbb{Q}}$, $N = x_0^2 + x_1^2 + 3x_2^2 + 3x_3^2 > 0$ for $x \neq 0$, so it is a division ring. For $(3, -3)_{\mathbb{Q}}$, $N = x_0^2 - 3x_1^2 + 3x_2^2 - 9x_3^2$, and $N(i + j) = 0$.
:::

::: solution exr:csa-compose-rotations
By @prop:csa-rotations, $r_1 = c_{u_1}$ and $r_2 = c_{u_2}$ with $u_1 = \frac{1}{\sqrt 2}(1 + i)$ and $u_2 = \frac{1}{\sqrt 2}(1 + j)$. Then $r_2 \circ r_1 = c_{u_2u_1}$ and
$$ u_2u_1 = \tfrac{1}{2}(1 + i + j + ji) = \tfrac{1}{2}(1 + i + j - ij) . $$
So $\cos(\theta/2) = \frac{1}{2}$, $\theta = 2\pi/3$, and the axis is $\frac{1}{\sqrt 3}(i + j - ij)$. Check: $r_1$ maps $i, j, ij$ to $i, ij, -j$, and $r_2$ maps them to $-ij, j, i$. So $r_2 r_1$ maps $i \mapsto -ij$, $j \mapsto i$ and $ij \mapsto -j$. It fixes $i + j - ij$, and its trace is $0 = 1 + 2\cos\theta$.
:::

::: solution exr:csa-iso-rules
In each case two elements $u$, $w$ of $(a, b)_k$ satisfy the rules of the other algebra, so @lem:csa-quaternion-maps gives a homomorphism into $(a, b)_k$. It is injective since its domain is simple (@prop:csa-quaternion-simple), and both sides have dimension $4$.

1. $u = j$, $w = i$: $u^2 = b$, $w^2 = a$, $wu = -uw$.
2. $u = i$, $w = ij$: $w^2 = -ab$ and $i(ij) = aj = -(ij)i$.
3. $u = ci$, $w = j$: $u^2 = ac^2$.
4. $N(1 + i + j) = 1 - a - (1 - a) = 0$, so $(a, 1 - a)_k \cong M_2(k)$ by @prop:csa-quaternion-simple.
:::

::: solution exr:csa-det-norm
1. With $I$, $J$, $IJ$ of @eq:csa-fp-matrices, $\varphi(x)$ is
$$ \begin{bmatrix} x_0 + (x_2x - x_3y) & -x_1 + (x_2y + x_3x) \\ x_1 + (x_2y + x_3x) & x_0 - (x_2x - x_3y) \end{bmatrix} . $$
Its determinant is $x_0^2 + x_1^2 - (x_2x - x_3y)^2 - (x_2y + x_3x)^2 = x_0^2 + x_1^2 - (x_2^2 + x_3^2)(x^2 + y^2)$. Since $x^2 + y^2 = -1$, this is $N(x)$.
2. So the elements of norm $0$ match the singular matrices. $M_2(\mathbb{F}_3)$ has $81$ matrices, and $|\mathrm{GL}_2(\mathbb{F}_3)| = (9 - 1)(9 - 3) = 48$. So $81 - 48 = 33$ elements have norm $0$, counting $0$.
:::

::: solution exr:csa-real-quaternions
If $a > 0$, then $a = c^2$ and $(a, b)_{\mathbb{R}} \cong (1, b)_{\mathbb{R}} \cong M_2(\mathbb{R})$ by @exr:csa-iso-rules and @ex:csa-one-b. If $b > 0$, swap $a$ and $b$ first. If $a, b < 0$, then $u = i/\sqrt{-a}$ and $w = j/\sqrt{-b}$ satisfy $u^2 = w^2 = -1$ and $wu = -uw$. So $(-1, -1)_{\mathbb{R}} \cong (a, b)_{\mathbb{R}}$, and this is $\mathbb{H}$.
:::

::: solution exr:csa-conjugate-fields
The matrix $U$ must map $e_1 \mapsto e_1$ and $Ae_1 = e_2 \mapsto Be_1 = e_1 + e_2$. So $U = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$. Check: $UA = \begin{bmatrix} 1 & 2 \\ 1 & 0 \end{bmatrix} = BU$. The reason: $UA^re_1 = B^rUe_1$ for $r = 0, 1$, and $e_1, Ae_1$ is a basis.
:::

::: solution exr:csa-no-embedding
1. A block matrix $\begin{bmatrix} P & Q \\ R & S \end{bmatrix}$ commutes with $\operatorname{diag}(X, X)$ for each $X$ exactly when $P, Q, R, S$ commute with each $X$, that is, are scalar. So $C(B) = \{ \begin{bmatrix} pI & qI \\ rI & sI \end{bmatrix} \} \cong M_2(k)$, and $4 \cdot 4 = 16$. By part 3 of the theorem, $M_4(k) \cong M_2(k) \otimes M_2(k)$.
2. $M_2(k)$ is simple of dimension $4$. By @thm:csa-double-centralizer, $4$ would divide $9$.
3. In $M_2(\mathbb{R})$ the centralizer would have dimension $1$, so it would be $\mathbb{R}$, and part 2 would give $\mathbb{H} = C(\mathbb{R}) = M_2(\mathbb{R})$. This is false, since $\mathbb{H}$ is a division ring. In $M_4(\mathbb{R}) = \operatorname{End}_{\mathbb{R}}(\mathbb{H})$, the maps $x \mapsto px$ form a copy of $\mathbb{H}$.
:::

::: solution exr:csa-simple-needed
1. Both maps preserve sums, products and $1$. If $g = ufu^{-1}$, then $1 = g(1, 0) = uE_{11}u^{-1}$, but the right side has rank $1$. The algebra $k \times k$ is not simple.
2. A matrix commutes with each $\operatorname{diag}(x, x, y)$ exactly when it commutes with $E_{33}$, that is, when it is block diagonal with blocks of sizes $2$ and $1$. So $C(B) \cong M_2(k) \times k$ has dimension $5$, and $2 \cdot 5 = 10 \neq 9$.
:::

::: solution exr:csa-quadratic-subfields
1. $C_c = \begin{bmatrix} 0 & c \\ 1 & 0 \end{bmatrix}$ has $C_c^2 = c$, so $K = \mathbb{Q} + \mathbb{Q}C_c \cong \mathbb{Q}(\sqrt c)$. It has degree $2$, so $C(K) = K$ by @prop:csa-maximal-subfield. The fields $\mathbb{Q}(\sqrt 2)$ and $\mathbb{Q}(\sqrt 3)$ are not isomorphic, since $3$ is not a square in $\mathbb{Q}(\sqrt 2)$.
2. The image of $\sqrt c$ is some $x$ with $x^2 = c$ and $x \notin \mathbb{Q}$. As in @exr:csa-square-minus-one, $x$ is pure and $c = x^2 = -N(x) < 0$. For $c = -1, -2, -3$ take $x = i$, $i + j$ and $i + j + ij$.
:::

::: solution exr:csa-count-zeros
Let $p \equiv 1 \pmod 4$, so $-1 = s^2$ for some $s$. The map $(x, y) \mapsto (u, v) = (x + sy, x - sy)$ is a bijection of $\mathbb{F}_p^2$, since $2s \neq 0$. The equation becomes $uv = -1$, with the $p - 1$ solutions $(u, -u^{-1})$.

Let $p \equiv 3 \pmod 4$. Then $-1$ is not a square. Take a solution $(x_0, y_0)$, which exists by @sec:csa-little-wedderburn; $y_0 \neq 0$, since $x_0^2 = -1$ has no solution. The line $(x_0 + \lambda, y_0 + t\lambda)$ meets the curve where $\lambda\bigl((1 + t^2)\lambda + 2(x_0 + ty_0)\bigr) = 0$. As $1 + t^2 \neq 0$, each of the $p$ slopes $t$ gives one more point, which is $(x_0, y_0)$ again only for the one tangent slope with $x_0 + ty_0 = 0$. The line $x = x_0$ adds $(x_0, -y_0)$. Each other point lies on exactly one of these lines, so there are $1 + (p - 1) + 1 = p + 1$ points.
:::

::: solution exr:csa-degree-two
If $A$ is not a division ring, then $A \cong M_2(k) \cong (1, 1)_k$ by @eq:csa-dim-mnd and @ex:csa-one-b. Let $A$ be a division ring and $x \notin k$. Then $k[x]$ is a field, of degree $2$ by @prop:csa-maximal-subfield. Its minimal polynomial is $t^2 + \beta t + \gamma$, and $i = x + \beta/2$ has $i^2 = a = \beta^2/4 - \gamma \in k$.

The map $i \mapsto -i$ is an automorphism of $K = k(i)$. By @thm:csa-skolem-noether there is a unit $j$ with $jij^{-1} = -i$. Then $j^2$ commutes with $i$, so $j^2 \in C(K) = K$, say $j^2 = \alpha + \beta' i$. Also $j^2$ commutes with $j$, while $j(\alpha + \beta' i)j^{-1} = \alpha - \beta' i$. So $\beta' = 0$, and $b = j^2 \in k$ is nonzero. Now @lem:csa-quaternion-maps gives $(a, b)_k \to A$. It is injective since $(a, b)_k$ is simple, and both sides have dimension $4$.
:::

::: solution exr:csa-tensor-quaternions
1. $(i \otimes 1)^2 = a$, $(j \otimes j')^2 = bb'$, and $(j \otimes j')(i \otimes 1) = ji \otimes j' = -(i \otimes 1)(j \otimes j')$. So @lem:csa-quaternion-maps gives $(a, bb')_k \to A \otimes A'$, injective since its domain is simple.
2. $(1 \otimes j')^2 = b'$ and $(i \otimes i')^2 = a^2$, and they anticommute. So $B' \cong (b', a^2)_k \cong (b', 1)_k \cong M_2(k)$ by @exr:csa-iso-rules and @ex:csa-one-b. Both generators commute with $i \otimes 1$. With $j \otimes j'$: $(1 \otimes j')(j \otimes j') = j \otimes b' = (j \otimes j')(1 \otimes j')$, and $(i \otimes i')(j \otimes j') = ij \otimes i'j' = ji \otimes j'i' = (j \otimes j')(i \otimes i')$.
3. $A \otimes A'$ is central simple of dimension $16$. By @thm:csa-double-centralizer, $C(B)$ has dimension $4$. It contains $B'$, which has dimension $4$, so $C(B) = B'$. Part 3 of the theorem gives $A \otimes A' \cong B \otimes B'$.
:::

::: solution exr:csa-brauer1929
1. Each module over a division ring is free, as a vector space is. Here $\dim_k V = nm$ and $\dim_k D = n^2$, so $V \cong D^r$ with $nm = rn^2$. Thus $n \mid m$.
2. Now $r = 1$, so $V \cong D$. The action of $D$ on $V$ is $K$-linear, so $c \in K$ acts on $V$ by a $D$-linear map, and $c \mapsto (v \mapsto cv)$ is an injective homomorphism $K \to \operatorname{End}_D(V) \cong \operatorname{End}_D(D) \cong D^{\mathrm{op}}$. Its image is a commutative subring, so it is also a subfield of $D$. It has degree $n$, so it is maximal by @prop:csa-maximal-subfield.
:::

::: solution exr:csa-cartan-brauer-hua
1. The elements $a_1$ and $a_2$ lie in $K$. From $(1 + b)a = a_2(1 + b)$ and $ba = a_1b$ we get $a + a_1b = a_2 + a_2b$, so $a - a_2 = (a_2 - a_1)b$. If $a_2 \neq a_1$, then $b = (a_2 - a_1)^{-1}(a - a_2) \in K$, which is false. So $a_1 = a_2$, and then $a = a_2 = a_1 = bab^{-1}$.
2. Let $K \neq D$, take $c \notin K$, and let $a, b \in K$. Then $c \notin K$ and $c + b \notin K$, so $a$ commutes with both by part 1, and so with $b$. Each element of $D$ is in $K$ or outside it, so $a$ is central.
3. By part 2, they are $\mathbb{H}$ and the subfields of the center $\mathbb{R}$, such as $\mathbb{Q}$ and $\mathbb{R}$. For example, $\mathbb{R} + \mathbb{R}w$ is not stable, since a rotation moves $w$ off its line.
:::

::: solution exr:csa-compute-split
The run of `Split` gives, with $I = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ and $J = \begin{bmatrix} x & y \\ y & -x \end{bmatrix}$:

| $p$ | $3$ | $5$ | $7$ | $11$ | $13$ | $17$ | $19$ | $23$ | $29$ | $31$ | $37$ | $41$ | $43$ | $47$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $x$ | $1$ | $0$ | $2$ | $1$ | $0$ | $0$ | $1$ | $2$ | $0$ | $4$ | $0$ | $0$ | $1$ | $2$ |
| $y$ | $1$ | $2$ | $3$ | $3$ | $5$ | $4$ | $6$ | $8$ | $12$ | $13$ | $6$ | $9$ | $16$ | $18$ |

The check passes for each $p$. The value $x = 0$ occurs exactly for $p \equiv 1 \pmod 4$: then $y^2 = -1$ has a solution, and for $p \equiv 3 \pmod 4$ the number $-1$ is not a square.
:::

::: solution exr:csa-lean
The instance `littleWedderburn` makes `D` a field, and `mul_comm` applies.

```lean
example (D : Type*) [DivisionRing D] [Finite D] (a b : D) : a * b = b * a :=
  mul_comm a b
```
:::
