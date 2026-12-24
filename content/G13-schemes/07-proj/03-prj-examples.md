---
title: Weights and closed subschemes
---

## Closed subschemes from homogeneous ideals

Let $I$ be a homogeneous ideal of $S_\bullet$, and let $f$ be homogeneous of degree $d \ge 1$. The quotient $S_\bullet/I$ is graded. Localization keeps exact sequences, and so does the part of degree $0$. Hence
$$ (S_\bullet/I)_{(f)} = S_{(f)}/I_{(f)} , \qquad I_{(f)} = \{ a/f^m : m \ge 0, \ a \in I \cap S_{md} \} . $$ {#eq:prj-ideal-pieces}
These isomorphisms are compatible with fractions. So we get a morphism $\operatorname{Proj} S_\bullet/I \to \operatorname{Proj} S_\bullet$ which is $\operatorname{Spec} S_{(f)}/I_{(f)} \to \operatorname{Spec} S_{(f)}$ over $D_+(f)$. It is a closed immersion with the image $V_+(I)$. We say that $I$ *defines* this closed subscheme.

::: example ex:prj-two-ideals (Two ideals, one subscheme)
In $S_\bullet = k[x, y]$ let $I = (x)$ and $J = (x^2, xy)$. Then $J \subsetneq I$, because $x \notin J$. On $D_+(x)$ both contain $x^2/x^2 = 1$, so both subschemes are empty there. On $D_+(y)$ let $u = x/y$. Then $I_{(y)} = (u)$, and $J_{(y)} = (u^2, u) = (u)$. So $I$ and $J$ define the same subscheme of $\mathbb{P}^1_k$, the reduced point $(0 : 1)$. In the plane $\operatorname{Spec} k[x, y]$ the ideals define different subschemes. The second one has an extra tangent direction at the origin (@fig:prj-saturation), and the origin is what $\operatorname{Proj}$ leaves out.
:::

::: figure fig:prj-saturation {fig=g13-prj-saturation width=0.95}
The ideals $(x)$ and $(x^2, xy)$. Left and middle: the subschemes of the plane differ only at the origin, where the second one has a nilpotent function $x$. Right: in $\mathbb{P}^1$ both give the same reduced point.
:::

## Coordinates with weights

Let $A$ be a ring and let $a_0, \dots, a_n \ge 1$ be integers. The **weighted projective space** $\mathbb{P}_A(a_0, \dots, a_n)$ is $\operatorname{Proj} A[x_0, \dots, x_n]$ with $\deg x_i = a_i$ and the elements of $A$ in degree $0$. The sets $D_+(x_i)$ cover it. Over an algebraically closed field $k$ its points with values in $k$ are the nonzero vectors, where $(x_0, \dots, x_n)$ and $(\lambda^{a_0}x_0, \dots, \lambda^{a_n}x_n)$ with $\lambda \in k^\times$ are the same point. We leave out the proof and do not use this.

To compare such spaces we change the grading. For $d \ge 1$ let $S_\bullet^{(d)}$ be the graded ring with $S_{nd}$ in degree $n$. As a ring it is the part of $S_\bullet$ in the degrees that are multiples of $d$.

::: proposition prop:prj-veronese (Multiples of a degree) {lean="none: the proof is long and is left to a later pass"}
For each graded ring $S_\bullet$ and each $d \ge 1$ the map $\mathfrak{p} \mapsto \mathfrak{p} \cap S_\bullet^{(d)}$ is an isomorphism $\operatorname{Proj} S_\bullet \cong \operatorname{Proj} S_\bullet^{(d)}$ of schemes over $S_0$. It maps $D_+(f)$ to $D_+(f^d)$.
:::

::: proof
Let $f \in S_\bullet$ be homogeneous of degree $e \ge 1$. Then $D_+(f) = D_+(f^d)$ and $S_f = S_{f^d}$, so $S_{(f)} = S_{(f^d)}$. An element of $S_{(f^d)}$ is $a/f^{dm}$ with $a \in S_{dem}$, and $a$ and $f^d$ are in $S_\bullet^{(d)}$. So $S_{(f^d)}$ is also the ring of $D_+(f^d) \subseteq \operatorname{Proj} S_\bullet^{(d)}$. For $\mathfrak{p} \in D_+(f)$ the fraction $a/f^{dm}$ is in $\mathfrak{p}S_f$ exactly when $a \in \mathfrak{p} \cap S_\bullet^{(d)}$, so on points the isomorphism is $\mathfrak{p} \mapsto \mathfrak{p} \cap S_\bullet^{(d)}$. These identities respect fractions, and $f^dg^d = (fg)^d$, so they glue to an isomorphism onto the union of the sets $D_+(f^d)$. This union is all of $\operatorname{Proj} S_\bullet^{(d)}$, because $D_+(g) = D_+(g^d)$ for each homogeneous $g \in S_\bullet^{(d)}$.
:::

::: proposition prop:prj-weighted (A plane with weights is a cone) {lean="none: the proof is long and is left to a later pass"}
Let $A$ be a ring. The weighted projective space $\mathbb{P}_A(1, 1, 2)$ is isomorphic over $A$ to the closed subscheme of $\mathbb{P}^3_A$ that is defined by $xz - y^2$, where $x, y, z, w$ are the coordinates.
:::

::: proof
Let $S_\bullet = A[u, v, w]$ with the degrees $1, 1, 2$. The monomials $u^iv^jw^l$ with $i + j$ even are a basis of $S_\bullet^{(2)}$ over $A$. Such a monomial is a product of the elements $u^2, uv, v^2, w$, which have degree $1$ in $S_\bullet^{(2)}$. So the homomorphism of graded $A$-algebras
$$ \Phi : A[x, y, z, w] \to S_\bullet^{(2)} , \qquad x \mapsto u^2 , \quad y \mapsto uv , \quad z \mapsto v^2 , \quad w \mapsto w $$ {#eq:prj-weighted}
is surjective, and $xz - y^2$ is in its kernel. Modulo $xz - y^2$ each polynomial is a combination of the monomials $x^az^bw^l$ and $x^ayz^bw^l$. Their images are $u^{2a}v^{2b}w^l$ and $u^{2a + 1}v^{2b + 1}w^l$, which are different monomials. So the combination goes to $0$ only if it is $0$, and the kernel is $(xz - y^2)$. The claim follows from @prop:prj-veronese and @eq:prj-ideal-pieces.
:::

The proof needs no hypothesis on $A$. Without $w$ it shows that $\mathbb{P}^1_A$ is isomorphic to the conic $xz = y^2$ in $\mathbb{P}^2_A$. With $w$ we get the cone over this conic (@fig:prj-weighted). Its vertex $u = v = 0$ is a copy of $\operatorname{Spec} A$, and over a field it is one point. The other pieces are planes: $D_+(u) = \operatorname{Spec} A[v/u, w/u^2]$, and $D_+(v)$ is similar. The piece at the vertex is $\operatorname{Spec} A[u^2/w, uv/w, v^2/w]$.

::: figure fig:prj-weighted {fig=g13-prj-weighted width=0.95}
The plane $\mathbb{P}(1, 1, 2)$ as the cone $xz = y^2$. Left: the curves $v = cu$ of the plane with weights all pass through the point $u = v = 0$. Right: they are the lines of the cone through its vertex.
:::

## Which ideals define the same subscheme

From here on let $S_\bullet$ be generated over $S_0$ by finitely many elements $x_0, \dots, x_n$ of degree $1$. The ring $S_0$ is arbitrary. The sets $D_+(x_i)$ cover $\operatorname{Proj} S_\bullet$, and we write $S_{(i)}$ and $I_{(i)}$ for $S_{(x_i)}$ and $I_{(x_i)}$.

::: definition def:prj-saturation (Saturation)
The **saturation of a homogeneous ideal** $I$ of $S_\bullet$ is
$$ I^{\mathrm{sat}} = \{ a \in S_\bullet : S_+^N a \subseteq I \text{ for some } N \ge 0 \} . $$ {#eq:prj-saturation}
The ideal $I$ is *saturated* if $I = I^{\mathrm{sat}}$.
:::

::: lean def:prj-saturation
:::

It is an ideal with $I \subseteq I^{\mathrm{sat}}$. It is homogeneous, because $S_+^N$ is generated by homogeneous elements $b$, and $ba \in I$ implies $ba_m \in I$ for each part $a_m$ of $a$. Elements of degree $0$ are allowed: in $\mathbb{Z}[x_0, \dots, x_n]$ the ideal $(2x_0, \dots, 2x_n)$ has the saturation $(2)$. We have
$$ a \in I^{\mathrm{sat}} \iff \text{for each } i \text{ there is an } N \text{ with } x_i^Na \in I . $$ {#eq:prj-saturation-charts}
From left to right this holds by definition. Conversely take one $N$ for all of the $n + 1$ indices. The ideal $S_+^{(n + 1)N}$ is generated by the monomials of degree $(n + 1)N$ in the $x_i$, and each of them is divisible by some $x_i^N$.

::: theorem thm:prj-saturation (Closed subschemes and saturated ideals) {lean="none: the proof is long and is left to a later pass"}
Let $S_\bullet$ be generated over $S_0$ by finitely many elements $x_0, \dots, x_n$ of degree $1$.

1. Each closed subscheme of $\operatorname{Proj} S_\bullet$ is defined by a homogeneous ideal.
2. Two homogeneous ideals $I$ and $J$ define the same closed subscheme if and only if $I^{\mathrm{sat}} = J^{\mathrm{sat}}$. So the closed subschemes of $\operatorname{Proj} S_\bullet$ correspond to the saturated homogeneous ideals.
3. If $I \cap S_m = J \cap S_m$ for all large $m$, then $I$ and $J$ define the same subscheme. The converse holds if $S_0$ is Noetherian.
:::

::: proof
*Fractions.* Let $a \in S_m$. We show
$$ a/x_i^m \in I_{(i)} \iff x_i^Na \in I \text{ for some } N . $$ {#eq:prj-chart-test}
If $a/x_i^m = b/x_i^l$ with $b \in I \cap S_l$, then $x_i^r(x_i^la - x_i^mb) = 0$ for some $r$, so $x_i^{r + l}a \in I$. Conversely, $a/x_i^m = x_i^Na/x_i^{m + N}$. From @eq:prj-saturation-charts we get, for all homogeneous ideals $I$ and all $a \in S_m$,
$$ a \in I^{\mathrm{sat}} \iff a/x_i^m \in I_{(i)} \text{ for } i = 0, \dots, n . $$ {#eq:prj-sat-test}

*Part 2.* The subscheme determines the ideals $I_{(i)}$ (@thm:fpr-closed-affine), and by @eq:prj-sat-test they determine $I^{\mathrm{sat}}$. Conversely, $I$ and $I^{\mathrm{sat}}$ define the same subscheme. We have $I_{(i)} \subseteq (I^{\mathrm{sat}})_{(i)}$, and @eq:prj-sat-test gives the other inclusion. In particular $(I^{\mathrm{sat}})^{\mathrm{sat}} = I^{\mathrm{sat}}$.

*Part 1.* Let $Z$ be a closed subscheme, and let $\mathfrak{a}_i \subseteq S_{(i)}$ be the ideal of $Z \cap D_+(x_i)$. Let $I$ be the direct sum of the groups
$$ I_m = \{ a \in S_m : a/x_i^m \in \mathfrak{a}_i \text{ for } i = 0, \dots, n \} . $$ {#eq:prj-ideal-of-z}
For $b \in S_l$ we have $ba/x_i^{l + m} = (b/x_i^l)(a/x_i^m)$, so $I$ is a homogeneous ideal. By construction $I_{(i)} \subseteq \mathfrak{a}_i$. We show equality. Let $a/x_i^m \in \mathfrak{a}_i$, and let $j$ be any index. On $D_+(x_ix_j)$ the ideals $\mathfrak{a}_i$ and $\mathfrak{a}_j$ generate the same ideal, the ideal of $Z$. It contains $a/x_j^m = (a/x_i^m)(x_i/x_j)^m$. The ring of $D_+(x_ix_j)$ is $S_{(j)}$ with $x_i/x_j$ inverted (@thm:prj-proj, part 2). So there is an $N_j$ with
$$ (x_i/x_j)^{N_j} \cdot a/x_j^m \in \mathfrak{a}_j . $$ {#eq:prj-extend}
Let $N$ be the largest of the $n + 1$ numbers $N_j$. Then $x_i^Na/x_j^{m + N} \in \mathfrak{a}_j$ for all $j$, so $x_i^Na \in I$ and $a/x_i^m \in I_{(i)}$.

*Part 3.* Let $I$ and $J$ agree in all degrees $m \ge N$. Then $S_+^NI \subseteq J$, because an element of the left side has only parts of degree at least $N$, and they are in $I$. So $I \subseteq J^{\mathrm{sat}}$, and by symmetry $I^{\mathrm{sat}} = J^{\mathrm{sat}}$. For the converse we compare $I$ with $I^{\mathrm{sat}}$. If $S_0$ is Noetherian, then so is $S_\bullet$, and $I^{\mathrm{sat}}$ has finitely many homogeneous generators, of degrees at most $r$. There is one $N$ with $S_+^NI^{\mathrm{sat}} \subseteq I$. For $m \ge r + N$ an element of $I^{\mathrm{sat}}$ of degree $m$ is a sum of products of a generator and an element of $S_+^N$. So it is in $I$.
:::

Finitely many charts give one exponent $N$, and this is where the finiteness is used. Degree $1$ matters too. In $k[x, y]$ with $\deg x = 1$ and $\deg y = 2$ take the ideals $(x)$ and $(x^2)$. On $D_+(x)$ both contain $1$. The ring of $D_+(y)$ is $k[x^2/y]$, and both ideals give $(x^2/y)$ there. So they define the same subscheme. But both are saturated, because $y^Na \in (x^i)$ implies $a \in (x^i)$. The element $x$ has an odd degree, and no fraction with a power of $y$ as denominator can see it.

::: check chk:prj-examples
1. Find the saturation of $(x^2, xy)$ in $k[x, y, z]$, with all variables of degree $1$. Compare with @ex:prj-two-ideals.
2. Which homogeneous ideals of $A[x_0, \dots, x_n]$ define the empty subscheme of $\mathbb{P}^n_A$?
3. Let $\ell_1, \ell_2 \in k[x, y]$ be linear forms that are not multiples of each other. Which saturated ideal defines the reduced subscheme of $\mathbb{P}^1_k$ with their two zeros?
4. Describe $\mathbb{P}_A(d, d, \dots, d)$ for $d \ge 1$.
:::
