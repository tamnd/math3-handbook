---
title: The theorem of Deligne and Illusie
---

From here on $k$ is a perfect field of characteristic $p$: the map $a \mapsto a^p$ of $k$ is bijective (@def:sepn-perfect). We need a ring that is to $k$ as $\mathbb{Z}/p^2$ is to $\mathbb{F}_p$.

## Numbers modulo the square of p

A number modulo $p^2$ has a residue $a$ modulo $p$ and a second digit. For integers $a$ and $c$ the number $a^p + c^p$ differs from $(a + c)^p$ by $p\,P(a, c)$, with the polynomial $P$ of @eq:dgen-sum-polynomial. This correction makes a ring out of pairs.

::: definition def:dgen-witt (Witt vectors of length two) {lean="none: Mathlib has the truncated Witt vectors of every length as TruncatedWittVector"}
The ring $W_2(k)$ of **Witt vectors of length two** is the set of all pairs $(a, b)$ with $a, b \in k$ and
$$ (a, b) + (c, d) = \bigl(a + c,\ b + d - P(a, c)\bigr) , \qquad (a, b)(c, d) = (ac,\ a^pd + c^pb) . $$ {#eq:dgen-witt}
:::

::: lemma lem:dgen-witt (The ring of pairs) {lean="none: Mathlib has the ring structure for every length, and we did not look for these formulas in length two"}

1. $W_2(k)$ is a commutative ring with $0 = (0, 0)$ and $1 = (1, 0)$.
2. We have $p \cdot (a, b) = (0, a^p)$. The ideal $p\,W_2(k)$ is the kernel of the homomorphism $W_2(k) \to k$, $(a, b) \mapsto a$. It is also the set of all $x$ with $px = 0$, and $p^2 = 0$ in $W_2(k)$.
3. The map $\sigma(a, b) = (a^p, b^p)$ is an automorphism of the ring $W_2(k)$, and $\sigma(x) - x^p \in p\,W_2(k)$.
4. $W_2(\mathbb{F}_p) \cong \mathbb{Z}/p^2$.
:::

::: proof
*Part 1.* For a commutative ring $S$ consider pairs with the sum of @eq:dgen-witt and the product $(ac,\ a^pd + c^pb + p\,bd)$. The map
$$ w : (a, b) \mapsto (a,\ a^p + pb) \in S \times S $$ {#eq:dgen-ghost}
respects both operations. For sums, $(a + c)^p + p(b + d) - pP(a, c) = (a^p + pb) + (c^p + pd)$. For products, $(a^p + pb)(c^p + pd) = (ac)^p + p(a^pd + c^pb + p\,bd)$. Let $S$ be a ring of polynomials over $\mathbb{Z}$. Then $w$ is injective, so the pairs satisfy the laws of a commutative ring that hold in $S \times S$. For the variables of $S$ these laws are identities between polynomials with integer coefficients. So they hold for pairs over every commutative ring. In $k$ the term $p\,bd$ is $0$. The negative of $(a, b)$ is $(-a, -b)$ for odd $p$, and $(-a, -b - a^2)$ for $p = 2$.

*Part 2.* Over $\mathbb{Z}[a, b]$ the first entry of $p \cdot (a, b)$ is $pa$. By $w$ the second entry $e$ satisfies $(pa)^p + pe = p(a^p + pb)$. So $e = a^p + pb - p^{p-1}a^p$, which is $a^p$ in $k$. Since $k$ is perfect, the pairs $(0, a^p)$ are all pairs $(0, b)$. The rest follows.

*Part 3.* The polynomials in @eq:dgen-witt have coefficients in $\mathbb{F}_p$, so $\sigma$ is a homomorphism. It is bijective because $k$ is perfect. Both $\sigma(x)$ and $x^p$ have the first entry $a^p$.

*Part 4.* The ring has $p^2$ elements, and $p \cdot 1 = (0, 1) \neq 0$. So $1$ generates the additive group.
:::

::: example ex:dgen-witt (The numbers modulo 4 and 9)
For $p = 2$ we have $P(a, c) = ac$. So $1 + 1 = (1, 0) + (1, 0) = (0, -1) = (0, 1)$, and the numbers $0, 1, 2, 3$ modulo $4$ are the pairs $(0, 0), (1, 0), (0, 1), (1, 1)$.

For $p = 3$ we have $P(a, c) = a^2c + ac^2$. So $2 = (1, 0) + (1, 0) = (2, -2) = (2, 1)$ and $3 = (2, 1) + (1, 0) = (0, 1 - 6) = (0, 1)$. The program of this chapter gives $(0, 0)$, $(1, 0)$, $(2, 1)$, $(0, 1)$, $(1, 1)$, $(2, 2)$, $(0, 2)$, $(1, 2)$, $(2, 0)$ for the numbers $0, 1, \dots, 8$ modulo $9$. The pair $(2, 0)$ is $8 = 2^3$. In general $(a, 0)$ is the $p$th power of any lift of $a$ to $\mathbb{Z}/p^2$.
:::

## Lifts of schemes and of the Frobenius morphism

::: definition def:dgen-lift (Lifts modulo the square of p) {lean="none: Mathlib has smooth morphisms, but we did not find lifts of schemes over a thickening"}
Let $X$ be smooth over $k$. A lift of $X$ to $W_2(k)$ is a smooth scheme $\tilde{X}$ over $W_2(k)$ with an isomorphism $\tilde{X} \times_{W_2(k)} \operatorname{Spec} k \cong X$ over $k$. If there is one, $X$ is a **scheme liftable to $W_2$**.
:::

A flat scheme $\tilde{X}$ of finite type with this property is smooth, since its fibre is smooth (@thm:flm-smooth). If $X = Y \times \mathbb{F}_p$ for a smooth scheme $Y$ over $\mathbb{Z}$, then $Y \times \mathbb{Z}/p^2$ is a lift. So $\mathbb{A}^n$, $\mathbb{P}^n$ and products of them have lifts over every $k$. Smooth affine schemes and smooth curves have lifts too (@exr:dgen-lift-affine).

Fix a lift $\tilde{X}$. The ideal $p\,\mathcal{O}_{\tilde{X}}$ has the square $0$. So $\tilde{X}$ and $X$ have the same open sets, and the same affine ones (@cor:cech-reduced). We write $\tilde{\mathcal{O}}$ for $\mathcal{O}_{\tilde{X}}$, a sheaf on the space $X$ with $\tilde{\mathcal{O}}/p\tilde{\mathcal{O}} = \mathcal{O}_X$. By part 2 of @lem:dgen-witt the sequence $W_2(k) \to W_2(k) \to W_2(k)$ of two multiplications by $p$ is exact. Since $\tilde{\mathcal{O}}$ is flat, it stays exact after the tensor product. So $p\tilde{v} = 0$ if and only if $\tilde{v} \in p\tilde{\mathcal{O}}$, and we get an isomorphism
$$ \mathcal{O}_X \to p\,\tilde{\mathcal{O}} , \qquad v \mapsto p\,\tilde{v} , \quad \tilde{v} \text{ any lift of } v . $$ {#eq:dgen-divide}
We write $pv$ for $p\tilde{v}$. This isomorphism is the exact form of "division by $p$".

A *lift of Frobenius* on an open set $U \subset X$ is a homomorphism $G : \tilde{\mathcal{O}}|_U \to \tilde{\mathcal{O}}|_U$ of sheaves of rings with $G = \sigma$ on $W_2(k)$ and $G(\tilde{y}) \equiv \tilde{y}^p$ modulo $p$. By @eq:dgen-divide there is a function $u(\tilde{y}) \in \mathcal{O}_X$ with
$$ G(\tilde{y}) = \tilde{y}^p + p\,u(\tilde{y}) . $$ {#eq:dgen-lift-frobenius}
So $dG(\tilde{y}) = p\,(\tilde{y}^{p-1}\,d\tilde{y} + du(\tilde{y}))$. The differential of $G$ is divisible by $p$. The quotient is a map of forms on $X$ that refines the map $C^{-1}$.

::: lemma lem:dgen-frobenius-lift (Lifts of Frobenius) {lean="none: the statement uses lifts of schemes over a thickening and the sheaf of forms, and Mathlib does not have both"}
Let $\tilde{X}$ be a lift of $X$ to $W_2(k)$.

1. Each point of $X$ has an affine open neighbourhood with a lift of Frobenius.
2. Let $G$ be a lift of Frobenius on $U$. There is exactly one $\mathcal{O}_{U'}$-linear map $f : \Omega^1_{U'} \to F_\ast\Omega^1_U$ with
   $$ f(dy') = y^{p-1}\,dy + du(\tilde{y}) \qquad \text{for each lift } \tilde{y} \text{ of } y . $$ {#eq:dgen-divided}
   The forms $f(\omega)$ are closed, and the class of $f(\omega)$ is $C^{-1}(\omega)$.
3. Let $G_1$, $G_2$, $G_3$ be lifts of Frobenius on $U$, with $u_1$, $u_2$, $u_3$ and $f_1$, $f_2$, $f_3$. There is exactly one $\mathcal{O}_{U'}$-linear map $h_{12} : \Omega^1_{U'} \to F_\ast\mathcal{O}_U$ with $h_{12}(dy') = u_2(\tilde{y}) - u_1(\tilde{y})$. We have
   $$ f_2 - f_1 = d \circ h_{12} , \qquad h_{12} + h_{23} = h_{13} . $$ {#eq:dgen-difference}
:::

::: proof
*Part 1.* By @thm:smo-etale-local a point has an affine open neighbourhood $\operatorname{Spec}\tilde{B}$ in $\tilde{X}$ with an étale homomorphism $g : W_2(k)[z_1, \dots, z_n] \to \tilde{B}$. Let $G_0$ be the endomorphism of the ring of polynomials with $G_0 = \sigma$ on $W_2(k)$ and $G_0(z_\nu) = z_\nu^p$. The homomorphism $\tilde{B} \to B = \tilde{B}/p\tilde{B}$, $\tilde{y} \mapsto y^p$, extends $g \circ G_0$ modulo $p$. By part 3 of @thm:smo-lifting there is exactly one lift $G : \tilde{B} \to \tilde{B}$ of it that extends $g \circ G_0$. Let $s \in \tilde{B}$. Then $G(s) \equiv s^p$ modulo $p$ is a unit in $\tilde{B}_s$, because $p$ is nilpotent. So $G$ extends to all localizations, and it is a map of sheaves.

*Part 2.* From @eq:dgen-lift-frobenius and $p^2 = 0$ we get the rules
$$ \begin{aligned} u(\tilde{y} + p\tilde{v}) &= u(\tilde{y}) + v^p , \\ u(\tilde{x} + \tilde{y}) &= u(\tilde{x}) + u(\tilde{y}) - P(x, y) , \\ u(\tilde{x}\tilde{y}) &= x^pu(\tilde{y}) + y^pu(\tilde{x}) , \end{aligned} $$ {#eq:dgen-u-rules}
and $u(c) \in k$ for $c \in W_2(k)$ by part 3 of @lem:dgen-witt. In the first rule $G(p\tilde{v}) = p\,G(\tilde{v}) = pv^p$ and $(\tilde{y} + p\tilde{v})^p = \tilde{y}^p$. The second one uses $\tilde{x}^p + \tilde{y}^p = (\tilde{x} + \tilde{y})^p - pP(x, y)$. For the third multiply the two formulas.

Put $\delta(y) = y^{p-1}\,dy + du(\tilde{y})$. By the first rule it does not depend on the lift, since $d(v^p) = 0$. We check @eq:dgen-derivation. In a sum, $y^{p-1}\,dy$ contributes the extra term $dP(x, y)$ by @eq:dgen-sum-exact, and $du(\tilde{y})$ the extra term $-dP(x, y)$. The product rule holds for both parts, and $\delta(c) = 0$ for $c \in k$. So $\delta$ gives a linear map $f$. The forms $f(dy')$ are closed with the class $C^{-1}(dy')$. Since $f$, $d$ and $C^{-1}$ are linear over $\mathcal{O}_{U'}$, the same holds for all $\omega$.

*Part 3.* Put $\delta(y) = u_2(\tilde{y}) - u_1(\tilde{y})$. In the difference of the rules @eq:dgen-u-rules the terms $v^p$ and $P(x, y)$ cancel. On $W_2(k)$ both lifts are $\sigma$. So $\delta$ satisfies @eq:dgen-derivation and gives $h_{12}$. The formulas @eq:dgen-difference hold on the forms $dy'$, and both sides are linear.
:::

::: example ex:dgen-lifts (Lifts on the line and its parts)

1. On $\mathbb{A}^1$ or $\mathbb{G}_m$ take $G_1(z) = z^p$. Then $u_1(z) = 0$ and $f_1(dz') = z^{p-1}\,dz$. On $\mathbb{G}_m$ this says $f_1\bigl(\frac{dz'}{z'}\bigr) = \frac{dz}{z}$.
2. Take $G_2(z) = z^p + p\,g(z)$ with any function $g$. Then $f_2(dz') = z^{p-1}\,dz + dg$ and $h_{12}(dz') = g$. The closed form changes, and its class does not.
3. Let $p = 3$ and $X = \mathbb{P}^1$ with the coordinates $z$ on $U_0$ and $w = z^{-1}$ on $U_1$. Take $G_0(z) = z^3$ on $U_0$ and $G_1(w) = w^3 + 3w$ on $U_1$. In the coordinate $z$ we have $G_1(z) = (w^3 + 3w)^{-1} = z^3(1 + 3z^2)^{-1} = z^3 - 3z^5$, since $9 = 0$. So $h_{01}(dz') = -z^5$, and
   $$ f_1(dz') - f_0(dz') = d(-z^5) = -5z^4\,dz = z^4\,dz . $$ {#eq:dgen-line-difference}
   For a check use @eq:dgen-divided for $w$: $f_1(dw') = (w^2 + 1)\,dw$. From $dw' = -z'^{-2}\,dz'$ and $dw = -z^{-2}\,dz$ we get $f_1(dz') = z^6(z^{-2} + 1)z^{-2}\,dz = (z^2 + z^4)\,dz$.
:::

## The complex is a sum

::: theorem thm:dgen-deligne-illusie (Deligne and Illusie) {lean="none: the statement uses the complex of the sheaves of forms on a scheme, which Mathlib does not have"}
Let $k$ be a perfect field of characteristic $p$, and let $X$ be a smooth scheme over $k$ of dimension less than $p$ that has a lift to $W_2(k)$. Then in the derived category of $\mathcal{O}_{X'}$-modules there is an isomorphism
$$ \bigoplus_{i \geq 0} \Omega^i_{X'}[-i] \cong F_\ast\Omega^\bullet_X $$ {#eq:dgen-decomposition}
that induces the maps $C^{-1}$ on the cohomology sheaves.
:::

On the left stands the complex with the terms $\Omega^i_{X'}$ in the degrees $i$ and with the differential $0$. If $X$ has a lift of Frobenius $G$ on all of $X$, the exterior powers $\omega_1 \wedge \dots \wedge \omega_i \mapsto f(\omega_1) \wedge \dots \wedge f(\omega_i)$ of its map $f$ give a map of complexes from the left to the right.

The plan for general $X$: (1) The maps $f_\lambda$ on the pieces of a cover differ by the exact terms $d \circ h_{\lambda\mu}$ (@fig:dgen-lifts). Together they are a cocycle in a Čech complex. (2) For the forms of degree $i$ we multiply $i$ such cocycles and make the result alternating. For this we divide by $i!$, and so we need $i < p$. (3) On each piece the result differs from the powers of $f_\lambda$ by a coboundary, so it induces $C^{-1}$. (4) The theorem of Cartier makes it a quasi-isomorphism. A first reading can take one set $U_\lambda = X$ and skip step 3.

::: figure fig:dgen-lifts {fig=g14-dgen-lifts width=0.95}
Three affine pieces of $X$, each with its lift of Frobenius and its map $f_\lambda$. On the intersection of two pieces the maps differ by $d \circ h_{\lambda\mu}$. On the intersection of all three the sum rule $h_{12} + h_{23} = h_{13}$ holds.
:::

::: proof {of=thm:dgen-deligne-illusie}
Let $\mathfrak{U} = (U_\lambda)$ be a finite cover of $X$ by affine open sets, with an order on the indices, and let $G_\lambda$ be a lift of Frobenius on $U_\lambda$. The products of the direct images from the intersections of $j + 1$ sets are the sheaves $\mathcal{C}^{i,j} = \check{\mathcal{C}}^j(\mathfrak{U}, \Omega^i_X)$ of @lem:cech-resolution. On the total complex $\mathcal{C}^\bullet$ we have $\partial = d + (-1)^i\check{d}$, as in @eq:adrc-total. The formulas @eq:adrc-product and @eq:adrc-leibniz hold for sections over every open set. The product is associative: both ways to multiply $c \in \mathcal{C}^{i,j}$, $c' \in \mathcal{C}^{i',j'}$ and $c'' \in \mathcal{C}^{i'',j''}$ have the sign $(-1)^{ji' + ji'' + j'i''}$. We read all sheaves as modules over $\mathcal{O}_{X'}$ by $F$. Then $\partial$ is linear and the product is bilinear. For a form $\alpha$ on an open set let $\varepsilon(\alpha) \in \mathcal{C}^{i,0}$ be the family of its restrictions. By @lem:cech-resolution and part 1 of @prop:dbcx-resolution-each the map $\varepsilon : F_\ast\Omega^\bullet_X \to \mathcal{C}^\bullet$ is a quasi-isomorphism.

*Step 1: degree one.* Let $f_\lambda$ and $h_{\lambda\mu}$ be the maps of @lem:dgen-frobenius-lift, for all pairs of indices. For a section $\omega$ of $\Omega^1_{X'}$ put
$$ \varphi(\omega) = \bigl((f_\lambda(\omega))_\lambda,\ (h_{\lambda\mu}(\omega))_{\lambda < \mu}\bigr) \in \mathcal{C}^{1,0} \oplus \mathcal{C}^{0,1} . $$ {#eq:dgen-phi}
Then $\partial\varphi(\omega) = 0$. Its three components are $df_\lambda(\omega) = 0$, then
$$ -\bigl(f_\mu(\omega) - f_\lambda(\omega)\bigr) + d\,h_{\lambda\mu}(\omega) = 0 , \qquad h_{\mu\nu}(\omega) - h_{\lambda\nu}(\omega) + h_{\lambda\mu}(\omega) = 0 . $$

*Step 2: higher degrees.* Let $\Phi^0 : \mathcal{O}_{X'} \to \mathcal{C}^{0,0}$ be $\varepsilon \circ F^\ast$. For $1 \leq i < p$ put
$$ \Phi^i(\omega_1 \wedge \dots \wedge \omega_i) = \frac{1}{i!}\sum_{s \in S_i} \operatorname{sgn}(s)\,\varphi(\omega_{s(1)}) \cdot \ldots \cdot \varphi(\omega_{s(i)}) \in \mathcal{C}^i . $$ {#eq:dgen-higher}
The right side is linear in each $\omega_\nu$. If $\omega_\nu = \omega_\mu$ for some $\nu \neq \mu$, let $\tau$ be the transposition of $\nu$ and $\mu$. Then $s$ and $\tau s$ give the same product with opposite signs, so the sum is $0$. Hence $\Phi^i$ is a well-defined $\mathcal{O}_{X'}$-linear map on $\Omega^i_{X'} = \Lambda^i\Omega^1_{X'}$. By @eq:adrc-leibniz a product of cocycles is a cocycle. So $\Phi^i$ is a map of complexes $\Omega^i_{X'}[-i] \to \mathcal{C}^\bullet$.

*Step 3: the classes.* We work on one $U_\lambda$. There let $H(\omega) \in \mathcal{C}^{0,0}$ be the family $(h_{\lambda\mu}(\omega))_\mu$. Then $d\,h_{\lambda\mu}(\omega) = f_\mu(\omega) - f_\lambda(\omega)$, and the component of $\check{d}H(\omega)$ for $\mu < \nu$ is $h_{\lambda\nu}(\omega) - h_{\lambda\mu}(\omega) = h_{\mu\nu}(\omega)$. So
$$ \varphi(\omega) = \varepsilon(f_\lambda(\omega)) + \partial H(\omega) \qquad \text{on } U_\lambda . $$ {#eq:dgen-local-form}
If one factor in a product of cocycles is a coboundary, then the product is one, by @eq:adrc-leibniz. So up to coboundaries we can replace each $\varphi(\omega)$ in @eq:dgen-higher by $\varepsilon(f_\lambda(\omega))$. For cochains of Čech degree $0$ the product is the product of forms. The forms $f_\lambda(\omega_\nu)$ anticommute, so all $i!$ terms are equal, and $\Phi^i(\omega_1 \wedge \dots \wedge \omega_i)$ has the same class as $\varepsilon\bigl(f_\lambda(\omega_1) \wedge \dots \wedge f_\lambda(\omega_i)\bigr)$. By part 2 of @lem:dgen-frobenius-lift this is the class of $C^{-1}(\omega_1 \wedge \dots \wedge \omega_i)$. For $i = 0$ the class of $y^p$ is $C^{-1}(y')$.

*Step 4: conclusion.* Since $\dim X < p$, all $i$ with $\Omega^i_{X'} \neq 0$ are less than $p$. The sum
$$ \Phi : \bigoplus_{i \geq 0} \Omega^i_{X'}[-i] \to \mathcal{C}^\bullet $$ {#eq:dgen-sum-map}
of the $\Phi^i$ induces $C^{-1}$ on each cohomology sheaf. By @thm:dgen-cartier it is a quasi-isomorphism. With $\varepsilon$ we have quasi-isomorphisms $\bigoplus\Omega^i_{X'}[-i] \to \mathcal{C}^\bullet \leftarrow F_\ast\Omega^\bullet_X$, and they are an isomorphism in the derived category (@prop:dcat-roofs).
:::

The construction is that of the paper [@deligneillusie1987, Theorem 2.1]. There a lift of $X'$ is used instead of a lift of $X$. Over a perfect field the two are the same, because $\sigma$ is an automorphism of $W_2(k)$.

::: corollary cor:dgen-degeneration-p (Degeneration in characteristic p) {lean="none: the statement uses the complex of the sheaves of forms on a scheme, which Mathlib does not have"}
Let $X$ be as in @thm:dgen-deligne-illusie, and proper over $k$. Then
$$ \dim_k H^m_{\mathrm{dR}}(X/k) = \sum_{i+j=m} h^{i,j}(X) \qquad \text{for all } m , $$ {#eq:dgen-equality}
and the Hodge-to-de Rham spectral sequence of $X$ degenerates at $E_1$.
:::

::: proof
The morphism $F$ is a homeomorphism. So the hypercohomology of $F_\ast\Omega^\bullet_X$ on $X'$ is that of $\Omega^\bullet_X$ on $X$, which is $H^m_{\mathrm{dR}}(X/k)$. The map $F^\ast$ is linear over $k$, so the two structures of a vector space agree. By @eq:dgen-decomposition this group is $\bigoplus_i H^{m-i}(X', \Omega^i_{X'})$. Its dimension is the sum of the numbers $h^{i,m-i}(X)$ by part 3 of @lem:dgen-twist. All are finite, since $X$ is proper. The rest is part 2 of @thm:adrc-spectral.
:::

::: remark rem:dgen-any-dimension (Larger dimensions)
Let $X$ be smooth and proper with a lift, of any dimension. The maps $\Phi^i$ with $i < p$ still exist. The cone of their sum has no cohomology sheaves in the degrees less than $p$, so @eq:dgen-equality holds for all $m < p$. Deligne and Illusie also show degeneration for $\dim X = p$ [@deligneillusie1987, Corollary 2.4]. In dimension $p + 1$ it can fail, even with a lift: Petrov found smooth projective examples [@petrov2023, abstract]. We do not prove these two results.
:::

::: example ex:dgen-surfaces (Curves and surfaces)

1. A smooth proper curve has dimension $1 < p$ and a lift (@exr:dgen-lift-affine). So its sequence degenerates in every characteristic. For projective, geometrically connected curves we knew this from @prop:adrc-curves, by duality and residues.
2. Let $X \subset \mathbb{P}^3$ be a smooth surface with an equation $g$ of degree $s$. Lift the coefficients of $g$ to $W_2(k)$. The result defines a lift of $X$, because a partial derivative that is a unit modulo $p$ is a unit modulo $p^2$ (@def:smo-smooth). For $p \geq 3$ the corollary gives $\dim_k H^2_{\mathrm{dR}}(X/k) = h^{0,2} + h^{1,1} + h^{2,0}$, for example $1 + 20 + 1 = 22$ for $s = 4$. This is the number of @ex:adrc-surfaces, where we found it from zeros in the diamond.
:::

::: check chk:dgen-deligne-illusie

1. Compute $(1, 1) + (2, 2)$ and $(1, 1) \cdot (2, 2)$ in $W_2(\mathbb{F}_3)$, and check the results in $\mathbb{Z}/9$.
2. Why is $\frac{1}{p}(G(\tilde{y}) - \tilde{y}^p)$ well defined in $\mathcal{O}_X$, but not in $\tilde{\mathcal{O}}$?
3. Let $G_2(z) = z^p + pz$ on $\mathbb{A}^1$. Find $f_2(dz')$ and $u_2(\tilde{y})$ for $\tilde{y} = z^2$.
4. In which steps of the proof is $\dim X < p$ used?
:::
