---
title: Invariant bilinear forms
---

## Forms that the group keeps

A bilinear form $B$ on a representation $V$ (A2, @def:form-bilinear) is *invariant* if $B(gu, gv) = B(u, v)$ for all $g \in G$ and $u, v \in V$. If $B(u, v) = u^{\mathsf T} M v$ in a basis, this means $\rho(g)^{\mathsf T} M \rho(g) = M$ for all $g$.

Here are two examples, and @fig:fsi-forms draws them. Let $D_3$ act on $\mathbb{C}^2$ by the integer matrices
$$ \rho(r) = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}, \qquad \rho(s) = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}. $$
Then $q(x, y) = x^2 - xy + y^2$ satisfies $q(-y, x - y) = q(x, y) = q(y, x)$. So the symmetric form $B$ with $B(u, u) = q(u)$ is invariant, and the group keeps the ellipse $q = 1$. For $Q_8$ with the matrices $\sigma$ of @sec:fsi-opening, take the determinant form $\delta(u, v) = u_1 v_2 - u_2 v_1$. Since $\delta(Au, Av) = \det(A)\,\delta(u, v)$ and each $\sigma(g)$ has determinant $1$, $\delta$ is invariant, and it is alternating.

::: figure fig:fsi-forms {fig=a8-fsi-forms width=0.95}
Left: the matrices of $D_3$ keep the ellipse $x^2 - xy + y^2 = 1$ and permute the six points $\pm(1, 0)$, $\pm(0, 1)$, $\pm(1, 1)$. Right: $\sigma(j)$ keeps the oriented area $u_1 v_2 - u_2 v_1$ of the parallelogram of $u$ and $v$.
:::

## Self-dual representations

A nonzero invariant form links $V$ with its dual $V^*$ (@def:rgal-dual).

::: proposition prop:fsi-self-dual (Real characters and self-duality) {lean="none: the proof needs the decomposition of a representation into irreducible ones and the fact that the character determines the representation, which is left to a later pass"}
Let $V$ be an irreducible representation of $G$ over $\mathbb{C}$ with the character $\chi$. The following are equivalent:

1. $\chi$ is real valued;
2. $V \cong V^*$;
3. $V$ has a nonzero invariant bilinear form.
:::

::: proof
By @prop:chor-constructions, $V^*$ has the character $\overline{\chi}$. If $\chi$ is real, then $V$ and $V^*$ have the same character, so $V \cong V^*$ by @cor:chor-determines. If $V \cong V^*$, then $\chi = \overline{\chi}$. So 1 and 2 are equivalent.

A form $B$ is the same as a linear map $\beta : V \to V^*$, with $\beta(v)(w) = B(v, w)$. By @def:rgal-dual, $(g\beta(v))(w) = B(v, g^{-1}w)$. So $\beta(gv) = g\beta(v)$ for all $g$ exactly when $B(gv, w) = B(v, g^{-1}w)$, which with $w = gw'$ is the invariance of $B$. So the invariant forms correspond to the intertwining maps $V \to V^*$. The character $\overline{\chi}$ of $V^*$ has norm $1$, so $V^*$ is irreducible (@thm:chor-irreducibility). By Schur's lemma (A6, @thm:ssm-schur), a nonzero intertwining map $V \to V^*$ is an equivalence. So 2 and 3 are equivalent.
:::

The proof gives more. The invariant forms on $V$ make up a space isomorphic to $\operatorname{Hom}_G(V, V^*)$.

::: proposition prop:fsi-form-type (The invariant form is symmetric or alternating) {lean="none: the proof needs the invariant bilinear forms on an irreducible representation and Schur's lemma for them, which is long and left to a later pass"}
Let $V$ be an irreducible representation of $G$ over $\mathbb{C}$. The invariant bilinear forms on $V$ make up a space of dimension $0$ or $1$. A nonzero invariant form is nondegenerate, and it is either symmetric or alternating.
:::

::: proof
The space is isomorphic to $\operatorname{Hom}_G(V, V^*)$. By @prop:chor-hom-dim its dimension is $\langle \chi, \overline{\chi} \rangle$. The character $\overline{\chi}$ has norm $1$, so it is irreducible (@thm:chor-irreducibility), and by @thm:chor-orthogonality the dimension is $1$ if $\overline{\chi} = \chi$ and $0$ otherwise. For $B \ne 0$ invariant, the $v$ with $B(v, \cdot) = 0$ form a subrepresentation other than $V$, so $B$ is nondegenerate.

Put $B^{\mathsf t}(u, v) = B(v, u)$. Then $B^{\mathsf t}$ is also invariant, so $B^{\mathsf t} = cB$ for a scalar $c$. Applying this twice gives $B = c^2 B$, so $c = \pm 1$. If $c = 1$, then $B$ is symmetric. If $c = -1$, then $B(v, v) = -B(v, v)$, so $B(v, v) = 0$, and $B$ is alternating (A2, @def:form-alternating).
:::

The next theorem shows that the sign of the form decides the type.

## Symmetric forms give real matrices

By @thm:msk-invariant-inner-product, $V$ has an invariant Hermitian inner product $\langle \cdot , \cdot \rangle$, linear in the second slot. A map $J : V \to V$ is *antilinear* if $J(u + v) = Ju + Jv$ and $J(cv) = \overline{c}\,Jv$.

::: theorem thm:fsi-real-realizable (Real forms and quaternionic structures) {lean="none: the proof needs the invariant bilinear forms on an irreducible representation and Schur's lemma for them, which is long and left to a later pass"}
Let $V$ be an irreducible representation of $G$ over $\mathbb{C}$ with a real valued character, and let $B$ be a nonzero invariant bilinear form on $V$.

1. $V$ has real type exactly when $B$ is symmetric.
2. If $B$ is alternating, there is an antilinear map $J : V \to V$ that commutes with all $\rho(g)$ and has $J^2 = -1$. With $i$, $j$ and $k$ acting as $i$, $J$ and $iJ$, $V$ is a left module over $\mathbb{H}$, and each $\rho(g)$ is $\mathbb{H}$-linear.
:::

::: proof
For $v \in V$, the map $w \mapsto B(v, w)$ is linear. So there is a unique vector $Jv$ with $\langle Jv, w \rangle = B(v, w)$ for all $w$. Since the inner product is conjugate linear in the first slot, $J$ is antilinear. Since both forms are invariant,
$$ \langle J(gv), w \rangle = B(v, g^{-1}w) = \langle Jv, g^{-1}w \rangle = \langle gJv, w \rangle , $$
so $J$ commutes with $G$. Since $B$ is nondegenerate, $J$ is injective. The map $J^2$ is linear and commutes with $G$, so $J^2 = \lambda$ is a scalar by A6, @prop:ssm-schur-closed.

Let $B$ be symmetric. Then $\langle Jv, Jv \rangle = B(v, Jv) = B(Jv, v) = \langle J^2 v, v \rangle = \overline{\lambda}\langle v, v \rangle$, so $\lambda > 0$. Replacing $B$ by $\lambda^{-1/2}B$ gives $J^2 = 1$. The real subspace $W = \{v : Jv = v\}$ is kept by $G$. Each $v$ is $u + iu'$ with $u = \frac{1}{2}(v + Jv)$ and $u' = \frac{1}{2i}(v - Jv)$, and both lie in $W$. If $v \in W \cap iW$, then $Jv = v$ and $Jv = -v$, so $v = 0$. So a real basis of $W$ is a complex basis of $V$, and in it each $\rho(g)$ is a real matrix. So $V$ has real type.

Conversely, let $V$ have real type, with real matrices $\rho(g)$. Then $M = \frac{1}{|G|}\sum_g \rho(g)^{\mathsf T}\rho(g)$ is real, symmetric and positive definite, and $u^{\mathsf T} M v$ is a nonzero invariant symmetric form. By @prop:fsi-form-type it is a multiple of $B$, so $B$ is symmetric. This proves part 1.

Let $B$ be alternating. Now $\langle Jv, Jv \rangle = B(v, Jv) = -B(Jv, v) = -\overline{\lambda}\langle v, v \rangle$, so $\lambda < 0$. After a change of scale $J^2 = -1$. Antilinearity gives $Ji = -iJ$, so $(iJ)^2 = i(Ji)J = -i^2 J^2 = -1$. These are the relations $i^2 = j^2 = k^2 = ijk = -1$ of $\mathbb{H}$. Each $\rho(g)$ commutes with $i$ and with $J$, so it is $\mathbb{H}$-linear.
:::

So $\psi$ of $Q_8$, which has quaternionic type, has an alternating invariant form. It is the form $\delta$ above. For the matrices $\sigma$, the map $J(z_1, z_2) = (-\overline{z_2}, \overline{z_1})$ has $J^2 = -1$ and commutes with $\sigma(i)$, $\sigma(j)$ and $\sigma(k)$.

::: check chk:fsi-forms
1. Show that the identity matrix is the matrix of an invariant form for the representation $\rho$ of $D_4$ in @sec:fsi-opening.
2. Show that a representation of degree $1$ with a real character has the invariant form $B(u, v) = uv$.
3. Why does an irreducible representation of complex type have no nonzero invariant bilinear form?
:::
