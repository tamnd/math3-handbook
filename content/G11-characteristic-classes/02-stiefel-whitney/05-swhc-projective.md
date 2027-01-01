---
title: Projective spaces
---

The tangent bundle of $\mathbb{R}P^n$ is a sum of copies of the tautological line bundle, up to one trivial line. So its classes are binomial coefficients modulo $2$. This section uses them to answer three questions: when $\mathbb{R}P^n$ is parallelizable, when $\mathbb{R}^n$ has a product with division, and in which $\mathbb{R}^N$ the space $\mathbb{R}P^n$ immerses. In this section $\gamma = \gamma^1_n$ is the tautological bundle over $\mathbb{R}P^n$, and $a = w_1(\gamma)$ is the generator of $H^1(\mathbb{R}P^n)$, so $H^*(\mathbb{R}P^n) = \mathbb{Z}/2[a] / (a^{n+1})$ by @thm:cup-projective.

## The tangent bundle

Let $q \colon S^n \to \mathbb{R}P^n$ be the quotient map. It is a local diffeomorphism. @prop:tgt-double-cover shows this for $n = 2$, and the argument holds for each $n$. On the open hemisphere $\{ x_i > 0 \}$, the map $q$ followed by the affine chart of @thm:smf-projective sends $x$ to the quotients $x_j / x_i$ for $j \neq i$. This is a diffeomorphism onto $\mathbb{R}^n$, with the inverse $y \mapsto \hat y / |\hat y|$, where $\hat y$ has the entry $1$ at the place $i$ and the entries of $y$ at the other places. Also $q(-x) = q(x)$, so $dq_{-x}(-v) = dq_x(v)$ for each tangent vector $v$ at $x$, since the differential of $x \mapsto -x$ is $v \mapsto -v$. The tangent space $T_x S^n$ is the hyperplane $x^\perp$.

Let $\gamma^\perp$ be the complement of $\gamma$ in the trivial bundle $\mathbb{R}P^n \times \mathbb{R}^{n+1}$ (@prop:clsp-metric). Its fibre at $L$ is $L^\perp$.

::: proposition prop:swhc-projective (The tangent bundle of a projective space) {lean="none: Mathlib has no tangent bundle of the real projective space and no Stiefel-Whitney classes"}
Let $n \geq 1$.

1. $T\mathbb{R}P^n \cong \operatorname{Hom}(\gamma, \gamma^\perp)$.
2. $T\mathbb{R}P^n \oplus \varepsilon^1 \cong (n + 1) \gamma$, the sum of $n + 1$ copies of $\gamma$.
3. $w(T\mathbb{R}P^n) = (1 + a)^{n+1} = \sum_{i=0}^n \binom{n+1}{i} a^i$.
:::

::: proof
*Part 1.* For a line $L$ and a linear map $\varphi \colon L \to L^\perp$, take a unit vector $x \in L$ and put $\Theta(\varphi) = dq_x(\varphi(x))$. The vector $-x$ gives $dq_{-x}(\varphi(-x)) = dq_{-x}(-\varphi(x)) = dq_x(\varphi(x))$, so $\Theta(\varphi)$ depends only on $\varphi$. The map $\varphi \mapsto \varphi(x)$ is an isomorphism $\operatorname{Hom}(L, L^\perp) \to x^\perp = T_x S^n$, and $dq_x$ is an isomorphism. So $\Theta$ is an isomorphism on each fibre. Near a point the unit vector $x$ can be chosen as a continuous function of $L$, on the image of a hemisphere. There $\Theta$ is continuous. So $\Theta$ is an isomorphism of bundles, as in the proof of @lem:clsp-injections.

*Part 2.* The section $L \mapsto \mathrm{id}_L$ of $\operatorname{Hom}(\gamma, \gamma)$ has no zero, so this line bundle is trivial by @thm:vbd-frame-trivial. The natural isomorphisms of vector spaces $\operatorname{Hom}(V, W) \oplus \operatorname{Hom}(V, W') \cong \operatorname{Hom}(V, W \oplus W')$ give isomorphisms of bundles, by @prop:clsp-functors. With part 1 and $\gamma^\perp \oplus \gamma = \varepsilon^{n+1}$ this gives
$$ T\mathbb{R}P^n \oplus \varepsilon^1 \cong \operatorname{Hom}(\gamma, \gamma^\perp \oplus \gamma) \cong \operatorname{Hom}(\gamma, \varepsilon^{n+1}) \cong (n+1) \gamma^* . $$
The metric gives the isomorphism $\gamma \to \gamma^*$, $v \mapsto \langle v, \cdot \rangle$.

*Part 3.* By @thm:swhc-axioms, $w(T\mathbb{R}P^n) = w(T\mathbb{R}P^n \oplus \varepsilon^1) = w(\gamma)^{n+1} = (1 + a)^{n+1}$, and $a^{n+1} = 0$.
:::

::: example ex:swhc-small-rp (Small projective spaces) {lean="none: Mathlib has no Stiefel-Whitney classes"}
For $n = 2$, $w(T\mathbb{R}P^2) = (1 + a)^3 = 1 + a + a^2$. So $w_2(T\mathbb{R}P^2) \neq 0$, and by @cor:swhc-sections each vector field on $\mathbb{R}P^2$ has a zero. Modulo $2$ we have $(1 + a)^2 = 1 + a^2$, and so $(1 + a)^{2^r} = 1 + a^{2^r}$ by induction over $r$. For $n = 3$ and $n = 7$ this gives $(1 + a)^4 = 1 + a^4 = 1$ and $(1 + a)^8 = 1 + a^8 = 1$, so $w(T\mathbb{R}P^3) = w(T\mathbb{R}P^7) = 1$. For $n = 5$, $(1 + a)^6 = (1 + a^2)^3 = 1 + a^2 + a^4 + a^6$, and $a^6 = 0$, so $w(T\mathbb{R}P^5) = 1 + a^2 + a^4$.
:::

## Parallelizable projective spaces

::: proposition prop:swhc-parallelizable (Parallelizable projective spaces) {lean="none: Mathlib has no tangent bundle of the real projective space and no Stiefel-Whitney classes"}
If $\mathbb{R}P^n$ is parallelizable, with $n \geq 1$, then $n + 1$ is a power of $2$. More precisely, $w(T\mathbb{R}P^n) = 1$ exactly when $n + 1$ is a power of $2$.
:::

::: proof
If $T\mathbb{R}P^n$ is trivial, then $w(T\mathbb{R}P^n) = 1$. Write $n + 1 = 2^r m$ with $m$ odd. Then
$$ (1 + a)^{n+1} = (1 + a^{2^r})^m = 1 + m \, a^{2^r} + \text{terms of higher degree} . $$
If $m = 1$, this is $1 + a^{n+1} = 1$. If $m \geq 3$, then $2^r < n + 1$, so $a^{2^r} \neq 0$ and its coefficient $m$ is odd. Then $w_{2^r}(T\mathbb{R}P^n) \neq 0$.
:::

The proposition says nothing about the converse. For $n = 1$ the space $\mathbb{R}P^1$ is a circle, which is parallelizable.

::: proposition prop:swhc-division (Stiefel's theorem on division algebras) {lean="none: Mathlib has no tangent bundle of the real projective space and no Stiefel-Whitney classes"}
Let $n \geq 1$, and let $\mu \colon \mathbb{R}^n \times \mathbb{R}^n \to \mathbb{R}^n$ be bilinear, with $\mu(x, y) \neq 0$ for $x \neq 0$ and $y \neq 0$. Then $n$ is a power of $2$.
:::

The product need not be associative or commutative, and it need not have a unit. The real numbers, the complex numbers, the quaternions and the octonions give such products for $n = 1, 2, 4, 8$.

::: proof
For $n = 1$ there is nothing to prove, so let $n \geq 2$. Let $e_1, \dots, e_n$ be the standard basis. The linear map $R(z) = \mu(z, e_1)$ is injective, so it is invertible. Put $v_i(x) = \mu(R^{-1}(x), e_i)$. Then $v_1(x) = x$, each $v_i$ is linear, and for $x \neq 0$ the vectors $v_1(x), \dots, v_n(x)$ are independent: a relation $\sum_i c_i v_i(x) = \mu(R^{-1}(x), \sum_i c_i e_i) = 0$ forces $\sum_i c_i e_i = 0$.

For $x \in S^{n-1}$ and $i \geq 2$ let $u_i(x) = v_i(x) - \langle v_i(x), x \rangle x$, a vector of $T_x S^{n-1} = x^\perp$. The vectors $x, u_2(x), \dots, u_n(x)$ are independent, since they come from $v_1(x), \dots, v_n(x)$ by adding multiples of $x = v_1(x)$. So $u_2(x), \dots, u_n(x)$ are independent. They are continuous in $x$, and $u_i(-x) = -u_i(x)$. As in part 1 of @prop:swhc-projective, $s_i(q(x)) = dq_x(u_i(x))$ is a well defined continuous vector field on $\mathbb{R}P^{n-1}$. The $n - 1$ fields $s_i$ are independent at each point, since $dq_x$ is an isomorphism. By @cor:swhc-sections, $w(T\mathbb{R}P^{n-1}) = 1$. So $n$ is a power of $2$ by @prop:swhc-parallelizable.
:::

## Immersions

Let $M$ be a smooth $n$-manifold, possibly not compact. The classes of $M$ lie in the ring $\prod_i H^i(M)$ of the formal sums of classes of all degrees. In this ring each element $w = 1 + u$, with $u$ in degrees at least $1$, has the inverse $\bar w = \sum_{j \geq 0} u^j$. The sum makes sense, since $u^j$ has no part in degree less than $j$. The *dual classes* of $M$ are the parts $\bar w_i(M)$ of $\bar w(M) = w(TM)^{-1}$.

::: proposition prop:swhc-dual-classes (The dual classes and immersions) {lean="none: Mathlib has no Stiefel-Whitney classes"}
Let $M$ be a smooth $n$-manifold, possibly not compact, and let $f \colon M \to \mathbb{R}^{n+k}$ be an immersion, with $k \geq 0$. Let $\nu$ be the orthogonal complement of $df(TM)$ in $M \times \mathbb{R}^{n+k}$. Then $\nu$ is a bundle of rank $k$ with $TM \oplus \nu \cong \varepsilon^{n+k}$, and $w(\nu) = \bar w(M)$. So $\bar w_i(M) = 0$ for $i > k$.
:::

The bundle $\nu$ is isomorphic to the quotient of $M \times \mathbb{R}^{n+k}$ by $df(TM)$. For $k = 0$ it is the zero bundle, and then $\bar w(M) = 1$.

::: proof
By @def:sie-immersion, $df_x$ is injective for each $x$. So $df \colon TM \to M \times \mathbb{R}^{n+k}$ is injective on the fibres, and as in the proof of @cor:swhc-sections its image is a subbundle of rank $n$. By @prop:clsp-metric its complement $\nu$ is a bundle of rank $k$, and $TM \oplus \nu \cong \varepsilon^{n+k}$. The manifold $M$ is paracompact and Hausdorff by @prop:clsp-bases. The Whitney formula gives $w(TM) \, w(\nu) = 1$, so $w(\nu) = w(TM)^{-1}$. Since $\nu$ has rank $k$, its classes vanish above degree $k$.
:::

::: proposition prop:swhc-immersion (Projective spaces that do not immerse) {lean="none: Mathlib has no Stiefel-Whitney classes"}
Let $n = 2^r$ with $r \geq 1$. Then $\mathbb{R}P^n$ does not immerse in $\mathbb{R}^{2n-2}$.
:::

::: proof
In $H^*(\mathbb{R}P^n)$ we have $(1 + a)^{2n} = 1 + a^{2n} = 1$, since $2n$ is a power of $2$ and $a^{n+1} = 0$. So
$$ \bar w(\mathbb{R}P^n) = (1 + a)^{-(n+1)} = (1 + a)^{n-1} . $$
Also $(1 + a)(1 + a + \cdots + a^{n-1}) = 1 + a^n = (1 + a)^n$, and $1 + a$ is invertible, so $(1 + a)^{n-1} = 1 + a + \cdots + a^{n-1}$. Hence $\bar w_{n-1}(\mathbb{R}P^n) = a^{n-1} \neq 0$. By @prop:swhc-dual-classes an immersion in $\mathbb{R}^{n+k}$ needs $k \geq n - 1$. The dimension $2n - 2$ is $n + (n - 2)$.
:::

We state without proof a theorem of Whitney: each compact smooth $n$-manifold with $n \geq 2$ immerses in $\mathbb{R}^{2n-1}$ [@milnorstasheff1974, Section 4, p. 50]. So for $n = 2^r$ the bound of the theorem is sharp. For example, $\mathbb{R}P^4$ does not immerse in $\mathbb{R}^6$, and it immerses in $\mathbb{R}^7$.

::: example ex:swhc-rp9 (The space of dimension nine) {lean="none: Mathlib has no Stiefel-Whitney classes"}
Let $n = 9$. In $H^*(\mathbb{R}P^9)$ we have $(1 + a)^{16} = 1 + a^{16} = 1$. So $\bar w(\mathbb{R}P^9) = (1 + a)^{-10} = (1 + a)^6 = (1 + a^2)^3 = 1 + a^2 + a^4 + a^6$. Since $\bar w_6 \neq 0$, the space $\mathbb{R}P^9$ does not immerse in $\mathbb{R}^{9 + 5} = \mathbb{R}^{14}$. Section 2.9 lists these bounds for $n \leq 16$.
:::

::: check chk:swhc-projective

1. Compute $w(T\mathbb{R}P^4)$ and $\bar w(\mathbb{R}P^4)$.
2. Why does @prop:swhc-division not say that a product exists for $n = 4$?
3. The sphere $S^n$ embeds in $\mathbb{R}^{n+1}$. What does @prop:swhc-dual-classes say about $w(TS^n)$?
:::
