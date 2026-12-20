---
title: The Skolem-Noether theorem
---

For a unit $u$ of an algebra $A$, the map $x \mapsto uxu^{-1}$ is an automorphism of $A$, an inner automorphism. In a commutative algebra each inner automorphism is the identity, and $\mathbb{C}$ has the automorphism $z \mapsto \bar z$ over $\mathbb{R}$. In a central simple algebra each automorphism is inner. This section proves it and finds the automorphisms of $M_n(k)$ and of $\mathbb{H}$.

## The theorem

::: theorem thm:csa-skolem-noether (The Skolem-Noether theorem)
Let $A$ be central simple over $k$, let $B$ be a simple algebra over $k$ of finite dimension, and let $f, g : B \to A$ be homomorphisms of algebras. There is a unit $u \in A$ with $g(b) = u f(b) u^{-1}$ for all $b \in B$. In particular, each automorphism of $A$ over $k$ is inner.
:::

Skolem proved it in 1927 [@skolem1927], and Noether gave the proof by modules below in 1933 [@noether1933]. We call it the **Skolem-Noether theorem**.

::: proof
Let $R = B \otimes A^{\mathrm{op}}$. The map $b \otimes a \mapsto a \otimes b$ is an isomorphism $R \cong A^{\mathrm{op}} \otimes B$, so $R$ is simple by @thm:csa-tensor. It has finite dimension.

Let $M_f$ be the space $A$ with the action $(b \otimes a) \cdot x = f(b)\, x\, a$. This is a left $R$-module: the maps $x \mapsto f(b)x$ and $x \mapsto xa$ commute, and @lem:csa-commuting gives a homomorphism $R \to \operatorname{End}_k(A)$, as in the proof of @prop:csa-opposite. Define $M_g$ in the same way with $g$. Both modules have dimension $\dim_k A$, so by @sec:csa-central-simple there is an isomorphism $\varphi : M_f \to M_g$ of $R$-modules.

The action of $1 \otimes a$ gives $\varphi(xa) = \varphi(x)a$, so $\varphi(x) = \varphi(1)x = ux$ with $u = \varphi(1)$. The action of $b \otimes 1$ gives $\varphi(f(b)x) = g(b)\varphi(x)$, and with $x = 1$ this says $uf(b) = g(b)u$. Since $\varphi$ is onto, $ux = 1$ for some $x \in A$. Then $x \mapsto ux$ is a bijection of $A$, and $u(xu) = u = u \cdot 1$ gives $xu = 1$. So $u$ is a unit and $g(b) = uf(b)u^{-1}$. For an automorphism $g$ of $A$, take $B = A$ and $f = \mathrm{id}$.
:::

Both conditions on $A$ are needed. In $A = k \times k$, which is not simple, the swap $(x, y) \mapsto (y, x)$ is not inner. In $A = \mathbb{C}$ over $\mathbb{R}$, the center is too large, and $z \mapsto \bar z$ is not inner.

## Automorphisms of a matrix ring

By @thm:csa-skolem-noether, each automorphism of $M_n(k)$ over $k$ is $X \mapsto UXU^{-1}$ for some $U \in \mathrm{GL}_n(k)$. Two matrices $U$, $U'$ give the same automorphism exactly when $U^{-1}U'$ commutes with each matrix, that is, when $U' = cU$ with $c \in k^\times$. So
$$ \operatorname{Aut}_k M_n(k) \cong \mathrm{GL}_n(k)/k^\times . $$

::: example ex:csa-swap (A swap in $M_2(k)$)
Let $1 + 1 \neq 0$ in $k$, and let
$$ I' = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}, \qquad J' = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} . $$
Then $I'^2 = J'^2 = 1$ and $J'I' = -I'J'$. As in @ex:csa-one-b, @lem:csa-quaternion-maps gives an isomorphism $(1, 1)_k \to M_2(k)$ with $i \mapsto I'$ and $j \mapsto J'$, and another one with $i \mapsto J'$ and $j \mapsto I'$. Composing one with the inverse of the other gives an automorphism $\sigma$ of $M_2(k)$ that swaps $I'$ and $J'$. The theorem says that $\sigma$ is a conjugation. Indeed $U = I' + J'$ works: $UI' = 1 + J'I' = J'U$ and $UJ' = I'J' + 1 = I'U$. Here
$$ U = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}, \qquad \det U = -2 \neq 0 . $$
:::

With $B$ a field, the theorem compares two elements. Let $x, y \in A$ have the same minimal polynomial $m$ over $k$, and let $m$ be irreducible. Then $k[x] \cong k[t]/(m) \cong k[y]$ is a field, and the theorem gives a unit $u$ with $y = uxu^{-1}$. For example, in $(a, b)_k$ the elements $i$ and $-i$ both have minimal polynomial $t^2 - a$, and $jij^{-1} = -i$.

## The automorphisms of the quaternions

Let $P = \{ v \in \mathbb{H} : \bar v = -v \} = \mathbb{R}i + \mathbb{R}j + \mathbb{R}ij$, the space of pure quaternions. We identify $P$ with $\mathbb{R}^3$ by the basis $i, j, ij$. On $P$ the norm $N(v) = x_1^2 + x_2^2 + x_3^2$ is the square of the length. The table of @fig:csa-quaternion-table with $a = b = -1$ gives, for $v, v' \in P$,
$$ vv' = -\langle v, v' \rangle + v \times v' , $$ {#eq:csa-pure-product}
where $\langle\,,\rangle$ is the dot product and $\times$ the cross product of $\mathbb{R}^3$. It is enough to check this on basis vectors: $i \cdot i = -1$, $i \cdot j = ij$, $j \cdot ij = i$ and $ij \cdot i = j$. Let $S^3 = \{ u \in \mathbb{H} : N(u) = 1 \}$, a group under the product, with $u^{-1} = \bar u$.

::: proposition prop:csa-rotations (The automorphisms of the quaternions are rotations)
For $u \in S^3$, the map $c_u(v) = uv\bar u$ maps $P$ to $P$ and is a rotation. Let $w \in P$ with $N(w) = 1$, and let $u = \cos(\theta/2) + \sin(\theta/2)\, w$. Then $c_u$ is the rotation by the angle $\theta$ about the axis $w$. The map $u \mapsto c_u$ is a surjective homomorphism $S^3 \to \mathrm{SO}(3)$ with kernel $\{\pm 1\}$, and
$$ \operatorname{Aut}_{\mathbb{R}} \mathbb{H} \cong S^3/\{\pm 1\} \cong \mathrm{SO}(3) . $$
:::

::: proof
**The formula.** Pick $w' \in P$ with $N(w') = 1$ and $\langle w, w' \rangle = 0$. By @eq:csa-pure-product, $w^2 = -1$, $w'w = -ww'$, and $w, w', ww' = w \times w'$ is a positive orthonormal basis of $P$. Write $c = \cos(\theta/2)$ and $s = \sin(\theta/2)$. Then $u$ commutes with $w$, so $c_u(w) = wu\bar u = w$. Next $w'\bar u = w'(c - sw) = (c + sw)w' = uw'$, so
$$ c_u(w') = u^2 w' = (c^2 - s^2 + 2cs\, w)\, w' = \cos\theta\; w' + \sin\theta\; ww' . $$
The map $c_u$ is an automorphism of $\mathbb{H}$, so $c_u(ww') = c_u(w)c_u(w') = \cos\theta\; ww' - \sin\theta\; w'$. In the basis $w, w', ww'$ the matrix of $c_u$ is the rotation by $\theta$ about $w$.

**The homomorphism.** Each $u \in S^3$ is $u_0 + v$ with $v \in P$ and $u_0^2 + N(v) = 1$. If $v = 0$, then $u = \pm 1$ and $c_u = \mathrm{id}$. Else take $w = v/\sqrt{N(v)}$ and $\theta \in (0, 2\pi)$ with $\cos(\theta/2) = u_0$. So each $c_u$ is a rotation, and $c_{uu'} = c_u c_{u'}$. If $c_u$ is the identity, then $u$ commutes with $i$ and $j$, so $u \in \mathbb{R}$ by @prop:csa-quaternion-simple, and $u = \pm 1$.

**Onto.** Let $R \in \mathrm{SO}(3)$. Then $\det(R - I) = \det(R - RR^{\mathsf{T}}) = \det R \det(I - R^{\mathsf{T}}) = \det(I - R) = -\det(R - I)$. So $R$ has a unit vector $w$ with $Rw = w$. It maps the plane $w^\perp$ to itself with determinant $1$, so it rotates $w^\perp$ by some angle $\theta$. Then $R = c_u$ for $u = \cos(\theta/2) + \sin(\theta/2)w$.

**Automorphisms.** By @thm:csa-skolem-noether, an automorphism of $\mathbb{H}$ is $x \mapsto uxu^{-1}$ for a unit $u$. Replacing $u$ by $u/\sqrt{N(u)}$ does not change it, so $u \in S^3$ and $u^{-1} = \bar u$. An automorphism fixes $1$, so it is fixed by its action on $P$.
:::

::: example ex:csa-rotation (A rotation of order three)
Let $u = \frac{1}{2}(1 + i + j + ij)$. Then $N(u) = 1$, $u_0 = \frac{1}{2} = \cos(\pi/3)$ and $\sqrt{N(v)} = \frac{\sqrt 3}{2}$. So $c_u$ is the rotation by $2\pi/3$ about $w = \frac{1}{\sqrt 3}(i + j + ij)$. It maps $i \mapsto j \mapsto ij \mapsto i$. For instance $ui = \frac{1}{2}(-1 + i + j - ij) = ju$, so $c_u(i) = uiu^{-1} = j$. @fig:csa-rotation shows this rotation. For $u = \frac{1}{\sqrt 2}(1 + i)$ the angle is $\pi/2$ about $i$, and $c_u$ maps $j \mapsto ij$ and $ij \mapsto -j$.
:::

::: figure fig:csa-rotation {fig=a6-csa-rotation width=0.8}
The unit quaternion $u = \frac{1}{2}(1 + i + j + ij)$ acts on the pure quaternions by $v \mapsto uv\bar u$. It is the rotation by $2\pi/3$ about the axis $w = \frac{1}{\sqrt 3}(i + j + ij)$. The arcs show $i \mapsto j \mapsto ij \mapsto i$ on the circle through the three tips.
:::

The method `Conjugation` of `examples/A6/quaternion` gives the $3 \times 3$ matrix of $c_u$ on $i, j, ij$ for each unit $u$. The tests check the two examples above.

::: check chk:csa-skolem-noether
1. Find a unit $u$ in $\mathbb{H}$ with $uiu^{-1} = j$.
2. Is the transpose map $X \mapsto X^{\mathsf{T}}$ an automorphism of $M_2(k)$?
3. Which rotation is $c_u$ for $u = j$?
:::
