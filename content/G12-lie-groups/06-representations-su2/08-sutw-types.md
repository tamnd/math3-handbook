---
title: Real and quaternionic representations
---

The rotations of $\mathbb{R}^3$ are real matrices. Can we choose a basis of $\mathbb{C}^2$ in which all elements of $SU(2)$ are real matrices too? No: a compact group of real $2 \times 2$ matrices is conjugate into $O(2)$, which has the dimension $1$, and $SU(2)$ has the dimension $3$. For other representations we use bilinear forms.

::: definition def:sutw-type (Type)
Let $V$ be an irreducible complex representation of a group $G$ of finite dimension. The **type of a self-dual representation** $V$ is

- *real*, if there is an invariant symmetric bilinear form $b \ne 0$ on $V$;
- *quaternionic*, if there is an invariant alternating bilinear form $b \ne 0$ on $V$.

If there is no invariant bilinear form $b \ne 0$, then $V$ is not self-dual, and it has the *complex* type.
:::

::: lean def:sutw-type
:::

Here $b$ is invariant if $b(gv, gw) = b(v, w)$. An invariant $b$ is the same as a $G$-map $V \to V^*$, $v \mapsto b(v, \cdot)$. The dual $V^*$ is irreducible too. By @prop:sutw-schur a map $b \ne 0$ is bijective, so $V \cong V^*$ is [self-dual]{.idx}, and $b$ is unique up to a factor. The form $b'(v, w) = b(w, v)$ is invariant too, so $b' = cb$, and $b'' = b$ gives $c = \pm1$. Hence each $V$ has exactly one type.

::: proposition prop:sutw-structure (What the types mean) {lean="none: the proof is long and is left to a later pass"}
Let $G$ be a compact Lie group and $V$ irreducible.

1. $V$ has the real type exactly if there is a basis of $V$ in which all $g$ are real matrices.
2. $V$ has the quaternionic type exactly if there is an antilinear map $J \colon V \to V$ (so $J(cv) = \bar cJv$) that commutes with $G$ and has $J^2 = -1$. Then $\dim V$ is even.
:::

::: proof
Let $\langle \, , \rangle$ be an invariant scalar product and $b \ne 0$ an invariant bilinear form. Define $J$ by $b(v, w) = \langle Jv, w \rangle$. As the scalar product is antilinear in the first place, $J(cv) = \bar cJv$. As both forms are invariant, $J$ commutes with $G$. So $J^2$ is a linear $G$-map, and $J^2 = c$ with $c \in \mathbb{C}$. Let $b(w, v) = \varepsilon b(v, w)$ with $\varepsilon = \pm1$. Then
$$ \bar c\,|v|^2 = \langle J(Jv), v \rangle = b(Jv, v) = \varepsilon\,b(v, Jv) = \varepsilon\,|Jv|^2 . $$ {#eq:sutw-structure}
So $c$ is real and has the sign $\varepsilon$. We divide $b$ by $\sqrt{|c|}$ and get $J^2 = \varepsilon$.

If $\varepsilon = 1$, then $V_{\mathbb{R}} = \{v : Jv = v\}$ is a real space that $G$ keeps. Each $v$ is $\frac12(v + Jv) + i\,\frac{1}{2i}(v - Jv)$ with both terms $v + Jv$ and $\frac1i(v - Jv)$ in $V_{\mathbb{R}}$, and $V_{\mathbb{R}} \cap iV_{\mathbb{R}} = 0$. So a basis of $V_{\mathbb{R}}$ is a basis of $V$, and in it the matrices are real. Conversely, real matrices of a compact group keep a real scalar product (@thm:lhaa-averaging), and its complex bilinear extension is symmetric and invariant.

If $\varepsilon = -1$, then $J$ is the map of part 2. Conversely, from $J$ with $J^2 = -1$ we get the invariant form $b(v, w) = \langle Jv, w \rangle \ne 0$. It is symmetric or alternating, and @eq:sutw-structure gives $\varepsilon = -1$. A nondegenerate alternating form exists only in even dimension.
:::

In part 2 $V$ is a vector space over the quaternions, with $J$ as the multiplication by $j$.

::: proposition prop:sutw-types ($SU(2)$ and $SO(3)$) {lean="none: the statement uses the representations V_m of SU(2), which this library has not defined yet"}
$V_m$ has the real type if $m$ is even, and the quaternionic type if $m$ is odd. So all irreducible representations of $SO(3)$ have the real type.
:::

::: proof
By @thm:sutw-clebsch-gordan the form $b(p, q) = \Omega^m\big( p(z)q(w) \big)$ on $V_m$ is invariant and not $0$. The exchange of $z$ and $w$ changes the sign of $\Omega$. So $b(q, p) = (-1)^mb(p, q)$.
:::

For $m = 2l$ the space $V_{2l}$ is $\mathcal{H}_l$, and the real harmonic polynomials are the real form.

## The indicator

::: theorem thm:sutw-indicator (The integral of $\chi(g^2)$) {lean="none: the proof needs the orthogonality of characters for compact groups, which Mathlib does not have"}
Let $G$ be a compact Lie group with the measure $dg$ of total mass $1$, and let $V$ be an irreducible complex representation of finite dimension. Then
$$ \int_G \chi_V(g^2) \, dg = \begin{cases} 1 & \text{for the real type,} \\ 0 & \text{for the complex type,} \\ -1 & \text{for the quaternionic type.} \end{cases} $$ {#eq:sutw-indicator}
:::

::: proof
By @eq:sutw-squares $\chi_V(g^2) = \chi_{\operatorname{Sym}^2 V}(g) - \chi_{\Lambda^2 V}(g)$. By @eq:lhaa-trace the integral of the character of a representation is the dimension of the space of its invariant vectors. So the integral is $s - a$ with $s = \dim(\operatorname{Sym}^2 V)^G$ and $a = \dim(\Lambda^2 V)^G$. This is a real number. As $\chi_{V^*} = \overline{\chi_V}$, the integral for $V^*$ is the same. The elements of $\operatorname{Sym}^2 V^*$ and $\Lambda^2 V^*$ are the symmetric and the alternating bilinear forms on $V$. As $b$ is unique up to a factor, the pair $(s, a)$ for $V^*$ is $(1, 0)$, $(0, 0)$ or $(0, 1)$.
:::

The theorem includes finite groups, for which the integral is a mean value. For $V_m$ we have $\chi_m(d(t)^2) = \sum_j e^{2i(m-2j)t}$, and @eq:sutw-integration with $\sin^2 t = \frac12(1 - \cos 2t)$ gives $(-1)^m$, as it must be.

::: example ex:sutw-types (The value $0$)
All $V_m$ are self-dual, so the value $0$ needs another group. For $G = U(1)$ and $V = \mathbb{C}$ with the action of $e^{it}$ the integral is $\frac{1}{2\pi}\int_0^{2\pi} e^{2it}dt = 0$. For $G = SU(3)$ and $V = \mathbb{C}^3$ the scalar $\omega = e^{2\pi i/3}$ is in $G$. It multiplies each bilinear form by $\omega^2 \ne 1$, so no form $b \ne 0$ is invariant. @fig:sutw-types collects the three cases.
:::

::: figure fig:sutw-types {fig=g12-sutw-types width=1.0}
The three types with their invariant form, the map $J$, the value of the integral and examples.
:::

::: check chk:sutw-types
1. Which type does the representation of $SU(2)$ of dimension $4$ have, and which the one of dimension $5$?
2. Let $V$ have the quaternionic type. Does $V \oplus V$ have a basis in which all $g$ are real matrices?
3. Find the type of the representation $e^{it} \mapsto e^{ikt}$ of $U(1)$ for each $k \in \mathbb{Z}$.
:::
