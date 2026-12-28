---
title: Products
---

## The cup product

A form of degree $a$ times a missing form of degree $m$ gives a missing form of degree $a + m$, or $0$. This is a product of a section with a class of degree $1$. We now multiply classes of all degrees.

::: definition def:cech-cup (Cup product) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $\mathfrak{U} = (U_i)_{i \in I}$ be an open cover of a scheme $X$, and let $\mathcal{F}$ and $\mathcal{G}$ be $\mathcal{O}_X$-modules. For $c \in \check{C}_{\mathrm{full}}^p(\mathfrak{U}, \mathcal{F})$ and $c' \in \check{C}_{\mathrm{full}}^q(\mathfrak{U}, \mathcal{G})$ let $c \cup c' \in \check{C}_{\mathrm{full}}^{p+q}(\mathfrak{U}, \mathcal{F} \otimes \mathcal{G})$ be the cochain
$$ (c \cup c')_{i_0 \dots i_{p+q}} = c_{i_0 \dots i_p} \otimes c'_{i_p \dots i_{p+q}} , $$ {#eq:cech-cup}
restricted to $U_{i_0 \dots i_{p+q}}$. Let $X$ be separated, $\mathcal{F}$ and $\mathcal{G}$ quasi-coherent and $\mathfrak{U}$ affine. The **cup product in sheaf cohomology**
$$ \cup : H^p(X, \mathcal{F}) \times H^q(X, \mathcal{G}) \to H^{p+q}(X, \mathcal{F} \otimes \mathcal{G}) $$ {#eq:cech-cup-classes}
is the product of the classes under the comparison maps $\kappa$.
:::

The index $i_p$ occurs in both factors. The definition makes sense since
$$ d(c \cup c') = dc \cup c' + (-1)^p \, c \cup dc' . $$ {#eq:cech-leibniz}
In fact the terms of $dc \cup c'$ and of $(-1)^p c \cup dc'$ are the terms of $d(c \cup c')$ and two more. One is the last term of the first product, $(-1)^{p+1}c_{i_0 \dots i_p} \otimes c'_{i_{p+1} \dots i_{p+q+1}}$. The other is the first term of the second product, which is its negative. So the product of cocycles is a cocycle, and it is a coboundary if one factor is a coboundary.

The parts of an increasing sequence are increasing. So @eq:cech-cup is also a formula for ordered cochains, and the restriction from the full complex to the ordered one keeps products. For the cover by $U_0$ and $U_1$ of $\mathbb{P}^1$ a section $s = (s_0, s_1)$ and a cochain $c_{01}$ have the products $(s \cup c)_{01} = s_0 \otimes c_{01}$ and $(c \cup s)_{01} = c_{01} \otimes s_1$.

::: proposition prop:cech-cup (Rules for the cup product) {lean="none: the statement uses the cup product of sheaf cohomology, which Mathlib does not have"}
Let $X$ be a separated scheme, let $\mathcal{F}, \mathcal{G}, \mathcal{H}$ be quasi-coherent sheaves on $X$, $\alpha \in H^p(X, \mathcal{F})$ and $\beta \in H^q(X, \mathcal{G})$.

1. The product does not depend on the affine cover. It is bilinear over $\Gamma(X, \mathcal{O}_X)$, natural in $\mathcal{F}$ and $\mathcal{G}$, and associative. For a morphism $h : X' \to X$ of separated schemes $h^\ast(\alpha \cup \beta) = h^\ast\alpha \cup h^\ast\beta$.
2. Let $\tau : \mathcal{F} \otimes \mathcal{G} \to \mathcal{G} \otimes \mathcal{F}$ exchange the factors. Then $\tau(\alpha \cup \beta) = (-1)^{pq} \, \beta \cup \alpha$.
3. Let $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ be an exact sequence of quasi-coherent sheaves that stays exact after $\otimes \, \mathcal{G}$. For $\alpha \in H^p(X, \mathcal{F}'')$ we have $\delta(\alpha \cup \beta) = \delta(\alpha) \cup \beta$ and $\delta(\beta \cup \alpha) = (-1)^q \, \beta \cup \delta(\alpha)$.
:::

::: proof
*Part 1.* The formula @eq:cech-cup commutes with the maps $\lambda^\ast$ of @eq:cech-refine. Two affine covers $(U_i)$ and $(V_j)$ have the common refinement $(U_i \cap V_j)$, which is affine since $X$ is separated. By @prop:cech-map $\kappa$ commutes with refinement, and $\kappa$ is an isomorphism for all three covers. So the products agree. The next three rules hold for cochains. For $h$ take an affine cover of $X'$ that is a refinement of $h^{-1}(\mathfrak{U})$, and use that $h^\ast$ commutes with $\kappa$ and with refinements.

*Part 2.* Let $s_p = (-1)^{p(p+1)/2}$, and define $\rho : L_p(I) \to L_p(I)$ by $\rho(i_0, \dots, i_p) = s_p \, (i_p, \dots, i_0)$. If we reverse a sequence and leave out one entry, the sign $(-1)^k$ becomes $(-1)^{p-k}$. Since $s_p(-1)^p = s_{p-1}$, we get $\partial\rho = \rho\partial$. The map $\rho$ is carried by $S(i) = \{i\}$, and $\varepsilon\rho = \varepsilon$. By @lem:cech-carried $\rho^\ast$ is homotopic to the identity, so it is the identity on cohomology. For cochains $c$ and $c'$ of degree $p$ and $q$, and $n = p + q$, we have
$$ \tau\big((\rho^\ast(c \cup c'))_{i_0 \dots i_n}\big) = s_n \, c'_{i_q \dots i_0} \otimes c_{i_n \dots i_q} = s_n s_p s_q \, (\rho^\ast c' \cup \rho^\ast c)_{i_0 \dots i_n} . $$ {#eq:cech-reverse}
Finally $\frac{n(n+1)}{2} = \frac{p(p+1)}{2} + \frac{q(q+1)}{2} + pq$, so $s_ns_ps_q = (-1)^{pq}$.

*Part 3.* Let $c''$ be a cocycle for $\alpha$ and $b$ one for $\beta$. Since sections over affine schemes are exact, $c''$ is the image of a cochain $c$ with values in $\mathcal{F}$, and $dc$ has values in $\mathcal{F}'$ and represents $\delta(\alpha)$. Then $c \cup b$ is a lift of $c'' \cup b$, and $d(c \cup b) = dc \cup b$ since $db = 0$. In the same way $d(b \cup c) = (-1)^q \, b \cup dc$.
:::

::: example ex:cech-pairing (Forms and missing forms)
On $\mathbb{P}^1_k$ let $a \geq 0$. The product
$$ H^0(\mathbb{P}^1_k, \mathcal{O}(a)) \times H^1(\mathbb{P}^1_k, \mathcal{O}(-2-a)) \to H^1(\mathbb{P}^1_k, \mathcal{O}(-2)) $$ {#eq:cech-pairing}
goes to a space with the basis $\frac{1}{xy}$. The first space has the basis $x^iy^j$ with $i + j = a$, and the second one has the basis $x^{-i-1}y^{-j-1}$ with $i + j = a$. The product of $x^iy^j$ and $x^{-i'-1}y^{-j'-1}$ is $\frac{1}{xy}$ for $i = i'$. For $i \neq i'$ one exponent of the product is at least $0$, so the product is $0$. The two bases are dual to each other. So each of the two spaces is the dual space of the other one. This is the first case of a duality that holds on all projective spaces.
:::

## Products of schemes

Let $k$ be a field, let $X$ and $Y$ be schemes over $k$, and let $\mathrm{pr}_1$ and $\mathrm{pr}_2$ be the projections of $X \times_k Y$. For $\mathcal{F}$ on $X$ and $\mathcal{G}$ on $Y$ we write $\mathcal{F} \boxtimes \mathcal{G} = \mathrm{pr}_1^\ast\mathcal{F} \otimes \mathrm{pr}_2^\ast\mathcal{G}$. If $U = \operatorname{Spec} R$ and $V = \operatorname{Spec} S$ are affine, and $\mathcal{F}$, $\mathcal{G}$ belong to the modules $M$, $N$, then $\mathcal{F} \boxtimes \mathcal{G}$ belongs to
$$ (M \otimes_k S) \otimes_{R \otimes_k S} (R \otimes_k N) = M \otimes_k N . $$ {#eq:cech-box}

If $X$ and $Y$ are separated, then so is $X \times_k Y$ (@prop:vlc-separated-rules).

::: theorem thm:cech-kunneth (Künneth formula) {lean="none: the statement uses the cup product of sheaf cohomology, which Mathlib does not have"}
Let $X$ and $Y$ be quasi-compact and separated schemes over a field $k$, and let $\mathcal{F}$ and $\mathcal{G}$ be quasi-coherent sheaves on $X$ and $Y$. For every $n \geq 0$ the map
$$ \bigoplus_{a+b=n} H^a(X, \mathcal{F}) \otimes_k H^b(Y, \mathcal{G}) \to H^n(X \times_k Y, \mathcal{F} \boxtimes \mathcal{G}) , \qquad \alpha \otimes \beta \mapsto \mathrm{pr}_1^\ast\alpha \cup \mathrm{pr}_2^\ast\beta , $$ {#eq:cech-kunneth}
is an isomorphism.
:::

The products $U_i \times V_j$ of affine sets are an affine cover of $X \times_k Y$. But the Čech complex of this cover is not the tensor product of the two Čech complexes: in degree $1$ it has a term for two pairs $(i_0, j_0)$, $(i_1, j_1)$ where both indices change. The plan is to take a double complex in which $I$ and $J$ have separate sequences. We compare it with the Čech complex of the product cover, and we use the Künneth theorem for complexes.

::: proof
*The double complex.* Let $\mathfrak{U} = (U_i)_{i \in I}$ and $\mathfrak{V} = (V_j)_{j \in J}$ be finite affine covers of $X$ and $Y$. Put $Z = X \times_k Y$, and let $\mathfrak{W}$ be the cover of $Z$ by the sets $U_i \times V_j$. For a sheaf $\mathcal{H}$ of abelian groups on $Z$ let
$$ L^{a,b}(\mathcal{H}) = \prod \mathcal{H}(U_{i_0 \dots i_a} \times V_{j_0 \dots j_b}) , $$ {#eq:cech-double-cover-complex}
over all sequences in $I^{a+1}$ and $J^{b+1}$, with the Čech differentials $d_I$ and $d_J$. The total complex has the differential $d_I + (-1)^a d_J$. For $l \in L^{a,b}(\mathcal{H})$ and $n = a + b$ define $\Phi(l) \in \check{C}_{\mathrm{full}}^n(\mathfrak{W}, \mathcal{H})$ by
$$ \Phi(l)_{(i_0, j_0) \dots (i_n, j_n)} = l_{i_0 \dots i_a ; \, j_a \dots j_n} . $$ {#eq:cech-front-back}
The calculation for @eq:cech-leibniz shows $d\Phi(l) = \Phi(d_Il) + (-1)^a\Phi(d_Jl)$. So $\Phi : \operatorname{Tot} L(\mathcal{H}) \to \check{C}_{\mathrm{full}}^\bullet(\mathfrak{W}, \mathcal{H})$ is a map of complexes.

*$\Phi$ is a quasi-isomorphism for $\mathcal{H}$ flasque.* For fixed $i_0, \dots, i_a$ the complex $L^{a,\bullet}$ is a product of full Čech complexes for the covers of $U_{i_0 \dots i_a} \times Y$ by the sets $U_{i_0 \dots i_a} \times V_j$. By part 1 of @thm:grss-cech and @prop:cech-alternating it has only the cohomology $\prod \mathcal{H}(U_{i_0 \dots i_a} \times Y)$, in degree $0$. These groups form the full Čech complex for the cover of $Z$ by the sets $U_i \times Y$, which has only the cohomology $\mathcal{H}(Z)$, in degree $0$. So $\mathcal{H}(Z) \to \operatorname{Tot} L(\mathcal{H})$ is a quasi-isomorphism by @cor:chcx-rows-qis. So is $\mathcal{H}(Z) \to \check{C}_{\mathrm{full}}^\bullet(\mathfrak{W}, \mathcal{H})$, and $\Phi$ commutes with these two maps.

*$\Phi$ is a quasi-isomorphism for $\mathcal{H}$ quasi-coherent.* All sets in the two complexes are affine. So for $\mathcal{H} \to \mathcal{C}^\bullet(\mathcal{H})$ the sections over each of them form an exact sequence, by @thm:cech-affine. Hence $L(\mathcal{H})$ and $\check{C}_{\mathrm{full}}(\mathfrak{W}, \mathcal{H})$ are quasi-isomorphic to the total complexes with values in $\mathcal{C}^\bullet(\mathcal{H})$. On these $\Phi$ is a quasi-isomorphism by the last step and @cor:chcx-rows-qis.

*The tensor product.* Let $\mathcal{H} = \mathcal{F} \boxtimes \mathcal{G}$. By @eq:cech-box, and since $I$ and $J$ are finite, $L^{a,b}(\mathcal{H}) = \check{C}_{\mathrm{full}}^a(\mathfrak{U}, \mathcal{F}) \otimes_k \check{C}_{\mathrm{full}}^b(\mathfrak{V}, \mathcal{G})$. With the signs above $\operatorname{Tot} L(\mathcal{H})$ is the tensor product of the two complexes (@def:chcx-tensor-complex). All modules over $k$ are flat, and $\operatorname{Tor}_1$ is $0$. So by @thm:exto-kunneth its cohomology is $\bigoplus_{a+b=n} H^a(X, \mathcal{F}) \otimes_k H^b(Y, \mathcal{G})$. For cocycles $c$ and $c'$ the cochain $\Phi(c \otimes c')$ has the values $c_{i_0 \dots i_a} \otimes c'_{j_a \dots j_n}$. This is $\mathrm{pr}_1^\ast c \cup \mathrm{pr}_2^\ast c'$ on the cover $\mathfrak{W}$. So the isomorphism is the map @eq:cech-kunneth.
:::

::: example ex:cech-quadric (The quadric $\mathbb{P}^1 \times \mathbb{P}^1$)
Let $\mathcal{O}(a, b) = \mathcal{O}(a) \boxtimes \mathcal{O}(b)$ on $\mathbb{P}^1_k \times \mathbb{P}^1_k$. The numbers of @ex:cech-line give the table in @fig:cech-kunneth. For each $(a, b)$ at most one of the numbers $h^0, h^1, h^2$ is not $0$, and all three are $0$ if $a = -1$ or $b = -1$. For example $h^1(\mathcal{O}(-2, 3)) = h^1(\mathcal{O}(-2)) \cdot h^0(\mathcal{O}(3)) = 1 \cdot 4 = 4$. In all cases $h^0 - h^1 + h^2 = (a + 1)(b + 1)$.
:::

::: figure fig:cech-kunneth {fig=g14-cech-kunneth width=0.95}
The dimensions $h^n(\mathcal{O}(a, b))$ on $\mathbb{P}^1 \times \mathbb{P}^1$. The lines $a = -1$ and $b = -1$ have only zeros. They cut the plane of the pairs $(a, b)$ into four parts. In the upper right part only $h^0$ is not $0$, in the lower left part only $h^2$, and in the other two parts only $h^1$.
:::

For two curves $C_1$ and $C_2$ over $k$ with $h^0(\mathcal{O}) = 1$ and $h^1(\mathcal{O}) = g_1$ and $g_2$, the surface $C_1 \times C_2$ has $h^1(\mathcal{O}) = g_1 + g_2$ and $h^2(\mathcal{O}) = g_1g_2$.

::: check chk:cech-products

1. Let $\alpha \in H^1(X, \mathcal{L})$ with $\mathcal{L}$ a line bundle on a separated scheme $X$ over a field with $2 \neq 0$. Show that $\alpha \cup \alpha = 0$ in $H^2(X, \mathcal{L}^{\otimes 2})$. Which map is $\tau$ here?
2. Compute $h^0, h^1, h^2$ of $\mathcal{O}(2, -4)$, $\mathcal{O}(-3, -3)$ and $\mathcal{O}(-1, 7)$ on $\mathbb{P}^1 \times \mathbb{P}^1$.
3. Let $\mathbb{P}^1 \times \mathbb{P}^1 \times \mathbb{P}^1$ carry $\mathcal{O}(-2) \boxtimes \mathcal{O}(-2) \boxtimes \mathcal{O}(1)$. In which degree is the cohomology not $0$, and what is its dimension?
:::
