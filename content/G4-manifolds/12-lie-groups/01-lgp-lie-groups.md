---
title: Lie groups
---

The unit circle $S^1 = \{ z \in \mathbb{C} : |z| = 1 \}$ is a manifold and a group. Two points multiply as complex numbers, $(e^{is}, e^{it}) \mapsto e^{i(s + t)}$, and the inverse of $z$ is $\bar{z}$. In real coordinates $z = x + iy$, $w = u + iv$ the product is $(xu - yv, xv + yu)$, a polynomial map, and the inverse is $(x, y) \mapsto (x, -y)$. Both are smooth. The group structure and the smooth structure fit together, and this section makes the idea into a definition.

::: definition def:lgp-lie-group (Lie group)
A **Lie group** is a group $G$ with the structure of a smooth manifold such that the multiplication $m \colon G \times G \to G$, $m(g, h) = gh$, and the inversion $i \colon G \to G$, $i(g) = g^{-1}$, are smooth maps.
:::

::: lean def:lgp-lie-group
:::

A Lie group is a topological group in the sense of @def:spq-topological-group, since smooth maps are continuous. We write $e$ for the identity. The two conditions can be checked at once. If $(g, h) \mapsto gh^{-1}$ is smooth, then $g \mapsto g^{-1}$ is smooth as its restriction to $\{ e \} \times G$, and $gh = g (h^{-1})^{-1}$ is a composite of smooth maps.

## Examples

The examples below come back in every section of the chapter.

1. The space $\mathbb{R}^n$ with addition is a Lie group, since $(x, y) \mapsto x - y$ is linear.
2. The circle $S^1$, by the computation above. The product of $S^1 \subset \mathbb{R}^2$ is the restriction of a polynomial map $\mathbb{R}^2 \times \mathbb{R}^2 \to \mathbb{R}^2$, and a smooth map into $\mathbb{R}^2$ with values in the embedded submanifold $S^1$ is smooth into $S^1$ (@thm:sie-immersed-smooth).
3. The product of two Lie groups is a Lie group, with the product structure of @prop:smf-product and the product in each factor. So the torus $T^n = S^1 \times \dots \times S^1$ of @ex:smf-torus is a Lie group, abelian like $S^1$.
4. The invertible matrices $\mathrm{GL}_n(\mathbb{R})$ form an open subset of $M(n, \mathbb{R}) = \mathbb{R}^{n^2}$ (@ex:smf-gl). The entries of $AB$ are polynomials in the entries of $A$ and $B$. By Cramer's rule the entries of $A^{-1}$ are polynomials divided by $\det A$, which has no zero on $\mathrm{GL}_n(\mathbb{R})$. So $\mathrm{GL}_n(\mathbb{R})$ is a Lie group of dimension $n^2$, and in the same way $\mathrm{GL}_n(\mathbb{C})$ is one of dimension $2n^2$.
5. The affine group $\mathrm{Aff}^+(\mathbb{R})$ of the line consists of the maps $x \mapsto ax + b$ of the line with $a > 0$. We write the map as the pair $(a, b)$ in the open half-plane $a > 0$. Composition gives
$$ (a, b)(c, d) = (ac, ad + b) , \qquad (a, b)^{-1} = (1/a, -b/a) , $$ {#eq:lgp-affine}
both smooth. The identity is $(1, 0)$. The group is not abelian: $(2, 0)(1, 1) = (2, 2)$, while $(1, 1)(2, 0) = (2, 1)$. As a matrix group it is the set of the matrices $\begin{pmatrix} a & b \\ 0 & 1 \end{pmatrix}$ with $a > 0$, since this matrix sends $(x, 1)$ to $(ax + b, 1)$.

The last example of this list needs Hamilton's quaternions [@hamilton1844]. A quaternion is a vector $q = a + bi + cj + dk$ of $\mathbb{R}^4$, multiplied with the rules
$$ i^2 = j^2 = k^2 = ijk = -1 , $$ {#eq:lgp-hamilton}
which give $ij = k = -ji$, $jk = i = -kj$ and $ki = j = -ik$. The product is bilinear and associative but not commutative, and we write $\mathbb{H}$ for $\mathbb{R}^4$ with it. The conjugate of $q$ is $\bar{q} = a - bi - cj - dk$, and $q \bar{q} = \bar{q} q = a^2 + b^2 + c^2 + d^2 = |q|^2$. A direct check on the units gives $\overline{pq} = \bar{q} \bar{p}$. Then
$$ |pq|^2 = pq \, \overline{pq} = p q \bar{q} \bar{p} = |q|^2 p \bar{p} = |p|^2 |q|^2 , $$
so the length of a product is the product of the lengths.

6. The unit quaternions form the sphere $S^3 \subset \mathbb{R}^4$. By $|pq| = |p||q|$ the product of two of them is again one, and the inverse of $q \in S^3$ is $\bar{q}$. The product is the restriction of a bilinear map of $\mathbb{R}^4$, so $S^3$ is a Lie group of dimension $3$, the **group of unit quaternions**. It is not abelian, since $ij = -ji$.

Not every manifold is a Lie group. @prop:lgp-orientable below shows that the tangent bundle of a Lie group is trivial. So $S^2$, which has no vector field without zeros (@prop:drc-hairy-ball), carries no Lie group structure. Nor does $\mathbb{R}P^2$, which is not orientable. Among the spheres, only $S^0$, $S^1$ and $S^3$ are Lie groups, a theorem that G12 explains.

@fig:lgp-opening shows three Lie groups of the chapter: the circle, the sphere $S^3$ of unit quaternions, and the rotation group $SO(3)$ as the ball of @prop:smf-so3-ball.

## Translations

In a Lie group, each element moves the whole group around by multiplication.

::: definition def:lgp-left-translation (Left translation)
For $g \in G$, the left translation by $g$ is the map $L_g \colon G \to G$, $L_g(h) = gh$, and the right translation is $R_g(h) = hg$.
:::

::: lean def:lgp-left-translation
:::

The map $L_g$ is smooth, as the composite of $h \mapsto (g, h)$ and $m$. It has the smooth inverse $L_{g^{-1}}$, so it is a diffeomorphism, and $L_g \circ L_h = L_{gh}$. It sends $e$ to $g$, so its differential $d(L_g)_e \colon T_eG \to T_gG$ is a linear isomorphism. Translations make a Lie group look the same near each of its points.

On $S^1$, the map $L_{e^{is}}$ is the rotation by the angle $s$. On $\mathrm{GL}_n(\mathbb{R})$, the map $L_A(B) = AB$ is the restriction of a linear map of $M(n, \mathbb{R})$, so its differential is the same linear map: $d(L_A)_B(X) = AX$. On the affine group @eq:lgp-affine gives $L_{(c, d)}(a, b) = (ca, cb + d)$, with the Jacobian matrix $c I$.

The translations give a frame of the tangent bundle. Choose a basis $v_1, \dots, v_n$ of $T_eG$ and put $E_k(g) = d(L_g)_e v_k$. On the affine group, with $v_1 = \partial/\partial a$ and $v_2 = \partial/\partial b$ at $(1, 0)$, this gives $E_1 = a \, \partial/\partial a$ and $E_2 = a \, \partial/\partial b$.

::: proposition prop:lgp-orientable (Lie groups are parallelizable) {lean="none: this library has not stated it yet"}
Let $G$ be a Lie group with a basis $v_1, \dots, v_n$ of $T_eG$. The fields $E_k(g) = d(L_g)_e v_k$ are smooth, and they are a basis of $T_gG$ at each point $g$. So $G$ is parallelizable, and in particular orientable.
:::

::: proof
For a fixed $v \in T_eG$, the differential of $m$ at $(g, e)$ in the direction $(0, v)$ is $d(L_g)_e v$, since $m(g, \cdot) = L_g$. So $E_k(g) = dm\big( (g, 0), (e, v_k) \big)$, where $dm \colon TG \times TG \to TG$ is the global differential of $m$ (@prop:tgt-global-differential). The map $g \mapsto \big( (g, 0), (e, v_k) \big)$ is smooth, so $E_k$ is smooth. At each $g$, the vectors $E_k(g)$ are the images of a basis under the isomorphism $d(L_g)_e$. So $E_1, \dots, E_n$ is a global frame, $TG$ is trivial by @thm:vbd-frame-trivial, and the dual coframe $\theta^1, \dots, \theta^n$ of $E_1, \dots, E_n$ gives the volume form $\theta^1 \wedge \dots \wedge \theta^n$, so $G$ is orientable by @thm:stk-volume-form-orientable.
:::

On $S^3$ with $v_1 = i$, $v_2 = j$, $v_3 = k$ the frame is $qi$, $qj$, $qk$. The frame $iq$, $jq$, $kq$ of @prop:vbd-ts3-trivial comes from the right translations in the same way. On a commutative group such as $T^n$ the two frames agree.

::: check chk:lgp-lie-groups
1. Show that the group of the matrices $\begin{pmatrix} 1 & x & z \\ 0 & 1 & y \\ 0 & 0 & 1 \end{pmatrix}$, with $(x, y, z) \in \mathbb{R}^3$, is a Lie group, and find the product and the inverse in the coordinates $(x, y, z)$.
2. Compute $(1 + i)(1 + j)$ and $(1 + j)(1 + i)$ in $\mathbb{H}$, and check $|pq| = |p||q|$ for them.
3. Find the frame $E_1$, $E_2$ of @prop:lgp-orientable on the multiplicative group $\mathbb{R}_{>0} \times \mathbb{R}_{>0}$, with the basis $\partial/\partial x$, $\partial/\partial y$ at $(1, 1)$.
:::
