---
title: Holomorphic line bundles
---

On a compact surface a function cannot have zeros without poles. A section of a line bundle can. This section turns a divisor into a line bundle, so that the functions in $L(D)$ become sections without poles.

## Line bundles and sections

G4 defined real vector bundles with smooth transition functions. Here the fibres are complex lines and the transition functions are holomorphic.

::: definition def:divl-line-bundle (Holomorphic line bundle)
A **holomorphic line bundle** on a Riemann surface $X$ is a set $L$ with a map $\pi \colon L \to X$ such that each fibre $L_p = \pi^{-1}(p)$ is a complex vector space of dimension $1$, with an open cover $(U_i)$ of $X$ and bijections $\Phi_i \colon \pi^{-1}(U_i) \to U_i \times \mathbb{C}$. Each $\Phi_i$ maps $L_p$ linearly onto $\{ p \} \times \mathbb{C}$, and
$$ \Phi_i \circ \Phi_j^{-1}(p, v) = (p, g_{ij}(p) \, v) , \qquad p \in U_i \cap U_j , $$ {#eq:divl-transition}
with holomorphic functions $g_{ij} \colon U_i \cap U_j \to \mathbb{C} \setminus \{ 0 \}$, the transition functions.
:::

::: lean def:divl-line-bundle
:::

This is the convention of @def:vbd-transition: $g_{ij}$ goes from the coordinate over $U_j$ to the coordinate over $U_i$ (@fig:divl-transition). The transition functions satisfy
$$ g_{ii} = 1 , \qquad g_{ij} \, g_{jk} = g_{ik} \quad \text{on } U_i \cap U_j \cap U_k . $$ {#eq:divl-cocycle}
Conversely, holomorphic functions $g_{ij}$ without zeros and with @eq:divl-cocycle define a line bundle, by gluing the sets $U_i \times \mathbb{C}$ as in the proof of @thm:vbd-cocycle. With $\mathbb{C} = \mathbb{R}^2$ a holomorphic line bundle is also a smooth real vector bundle of rank $2$.

::: figure fig:divl-transition {fig=g6-divl-transition width=0.85}
Two sets $U_i$ and $U_j$ of the cover with their products $U_i \times \mathbb{C}$ and $U_j \times \mathbb{C}$, drawn as strips. Over a point $p$ of the overlap, the same element of $L_p$ has the coordinate $s_j$ in the right strip and the coordinate $s_i = g_{ij}(p) \, s_j$ in the left one.
:::

A section $s$ of $L$ over $X$ picks an element $s(p) \in L_p$ for each $p$. In the coordinates it is a family of functions $s_i$ on $U_i$ with
$$ s_i = g_{ij} \, s_j \quad \text{on } U_i \cap U_j . $$ {#eq:divl-section}
The section is holomorphic if all $s_i$ are holomorphic. A meromorphic section is a family of meromorphic functions $s_i$ with @eq:divl-section. Since $g_{ij}$ has no zeros and no poles, $\operatorname{ord}_p s = \operatorname{ord}_p s_i$ does not depend on $i$. If $X$ is compact and $s$ is not $0$, then @prop:rsurf-identity shows, as for functions, that $s$ has finitely many zeros and poles. So it has a divisor $\operatorname{div} s = \sum_p (\operatorname{ord}_p s) \, p$, and $s$ is holomorphic exactly when $\operatorname{div} s \geq 0$.

Two line bundles are isomorphic if there is a bijection between them that is linear on each fibre and is given by holomorphic functions without zeros in the coordinates. After passing to a common finer cover, this says that there are holomorphic functions $\lambda_i \colon U_i \to \mathbb{C} \setminus \{ 0 \}$ with
$$ g_{ij}' = \lambda_i \, g_{ij} \, \lambda_j^{-1} . $$ {#eq:divl-isomorphic}
Then $s_i' = \lambda_i s_i$ carries sections to sections with the same orders. The tensor product $L \otimes M$ has the transition functions $g_{ij} h_{ij}$ of the two bundles multiplied, and the dual bundle $L^{-1}$ has $1/g_{ij}$. The trivial bundle $X \times \mathbb{C}$ has $g_{ij} = 1$, and its sections are functions. With $\otimes$ the isomorphism classes form an abelian group.

## The bundle of a divisor

Let $D$ be a divisor on the compact surface $X$. A local equation of $D$ on an open set $U$ is a meromorphic function $f_U \neq 0$ on $U$ with $\operatorname{ord}_p f_U = D(p)$ for each $p \in U$. On a chart disc centred at $p$ that contains no other point with $D \neq 0$, $z^{D(p)}$ is one. So $X$ has a cover by open sets $U_i$ with local equations $f_i$.

::: definition def:divl-bundle-of-divisor (The line bundle O(D)) {lean="none: Mathlib has no line bundle of a divisor on a Riemann surface"}
The **line bundle of a divisor** $D$ is the line bundle $O(D)$ with the transition functions
$$ g_{ij} = \frac{f_i}{f_j} $$ {#eq:divl-bundle-of-divisor}
for local equations $f_i$ of $D$ on the sets $U_i$ of a cover.
:::

The quotient $f_i/f_j$ has order $0$ everywhere on $U_i \cap U_j$, so it is holomorphic without zeros, and @eq:divl-cocycle holds. Other local equations on the same cover are $f_i' = \lambda_i f_i$ with holomorphic $\lambda_i$ without zeros, and @eq:divl-isomorphic shows that the bundle is the same up to isomorphism. Two covers have a common finer cover. So the class of $O(D)$ depends only on $D$. Local equations multiply when divisors are added, so $O(D) \otimes O(E) \cong O(D + E)$, and $O(D)^{-1} \cong O(-D)$.

::: theorem thm:divl-bundle-divisor (Divisors and their bundles) {lean="none: the statement uses the line bundle of a divisor, which Mathlib does not have"}
Let $D$ and $E$ be divisors on the compact Riemann surface $X$.

1. The map that sends a meromorphic function $f$ to the section $s_i = f f_i$ is a linear isomorphism from the meromorphic functions on $X$ to the meromorphic sections of $O(D)$. For $f \neq 0$ the section has the divisor $\operatorname{div} f + D$. So the holomorphic sections of $O(D)$ correspond to $L(D)$.
2. If a holomorphic line bundle $L$ on $X$ has a nonzero meromorphic section $s$, then $L \cong O(\operatorname{div} s)$.
3. $O(D) \cong O(E)$ if and only if $D \sim E$.
:::

::: proof
1. We have $f f_i = (f_i/f_j) \, f f_j$, so the $s_i$ form a section. Conversely, let $(s_i)$ be a meromorphic section. Then $s_i/f_i = s_j/f_j$ on $U_i \cap U_j$, so these quotients form one meromorphic function $f$ on $X$. At $p \in U_i$ the order of $s_i$ is $\operatorname{ord}_p f + D(p)$. So $s$ is holomorphic exactly when $\operatorname{div} f + D \geq 0$ or $f = 0$.
2. Let $s$ have the coordinates $s_i$. By definition $s_i$ is a local equation of $\operatorname{div} s$ on $U_i$, and $g_{ij} = s_i/s_j$ by @eq:divl-section. These are the transition functions of $O(\operatorname{div} s)$.
3. Isomorphic bundles have the same divisors of meromorphic sections. By part 1 these are the $\operatorname{div} f + D$ for $O(D)$, that is, the divisors equivalent to $D$. So $O(D) \cong O(E)$ implies $D \sim E$. Conversely, let $D \sim E$. Then $E$ is the divisor of a section of $O(D)$, and $O(D) \cong O(E)$ by part 2.
:::

The function $f = 1$ gives the section with the coordinates $f_i$ and the divisor $D$. So each divisor is the divisor of a section, and each principal divisor is the divisor of a section of the trivial bundle. Every holomorphic line bundle on $X$ arises in this way:

::: theorem thm:divl-meromorphic-section (Meromorphic sections exist) {lean="none: Mathlib has no theorem that each holomorphic line bundle on a compact surface has a meromorphic section"}
Every holomorphic line bundle on a compact Riemann surface has a meromorphic section that is not $0$.
:::

We do not prove this theorem. The proof needs more analysis than this book has set up at this point, and Forster gives it in his Section 29 [@forster1981]. With part 2 of @thm:divl-bundle-divisor it shows that $D \mapsto O(D)$ is an isomorphism from $\operatorname{Cl}(X)$ to the group of the line bundles on $X$ up to isomorphism, with $\otimes$. That group is the Picard group. We mark the few places that need the theorem. Chapters 6 to 8 use only divisors and the bundles $O(D)$, so they do not depend on it.

## The canonical bundle

Let $(U_i, z_i)$ be the charts of an atlas of $X$. A differential $\omega$ of type $(1, 0)$ is $s_i \, dz_i$ on $U_i$, and $s_i = (dz_j/dz_i) \, s_j$ on the overlaps. The **canonical bundle** $K_X$ is the line bundle with the transition functions
$$ g_{ij} = \frac{dz_j}{dz_i} . $$ {#eq:divl-canonical-bundle}
They are holomorphic without zeros, and the chain rule is the rule @eq:divl-cocycle. The fibre of $K_X$ at $p$ is the space of the covectors at $p$ of type $(1, 0)$.

::: proposition prop:divl-canonical-bundle (Sections of the canonical bundle) {lean="none: the statement uses the line bundle of a divisor, which Mathlib does not have"}
The holomorphic sections of $K_X$ are the holomorphic differentials on $X$, and the meromorphic sections are the meromorphic differentials. If $X$ is compact and $K = \operatorname{div} \omega$ for a nonzero meromorphic differential $\omega$, then $K_X \cong O(K)$ and $\dim \Omega(X) = l(K)$.
:::

::: proof
The first sentence is the definition of a holomorphic or meromorphic differential, written with @eq:divl-section. The divisor of the section $\omega$ is $\operatorname{div} \omega = K$, so $K_X \cong O(K)$ by part 2 of @thm:divl-bundle-divisor. By part 1 the holomorphic sections have the dimension $l(K)$. Directly, $f \mapsto f \omega$ is an isomorphism $L(K) \to \Omega(X)$.
:::

On $y^2 = x^5 - 1$ we may take $K = 2 \infty$, and $L(2 \infty)$ has the basis $1, x$. With $\omega = dx/y$ this gives the basis $dx/y$, $x \, dx/y$ of $\Omega(X)$ again.

## The bundles on the sphere

On $\mathbb{P}^1$ let $U_0 = \mathbb{C}$ with the chart $z$, and $U_1 = \mathbb{P}^1 \setminus \{ 0 \}$ with the chart $w = 1/z$. We write $O(n)$ for $O(n \infty)$. By @prop:divl-sphere-classes each $O(D)$ on $\mathbb{P}^1$ is isomorphic to $O(n)$ with $n = \deg D$. The local equations $f_0 = 1$ and $f_1 = w^n$ of $n \infty$ give the transition function
$$ g_{10} = \frac{f_1}{f_0} = z^{-n} , \qquad s_1 = z^{-n} s_0 . $$ {#eq:divl-on}
For $n \geq 0$ the holomorphic sections are the polynomials $s_0(z)$ of degree at most $n$, since $s_1 = w^n s_0(1/w)$ must be holomorphic at $w = 0$. For $n < 0$ there is only the section $0$.

::: example ex:divl-tautological (The tautological bundle is O(-1))
The points of $\mathbb{P}^1$ are the lines through $0$ in $\mathbb{C}^2$, where $(t : 1)$ is the number $t$. The tautological bundle has the line $\ell_p \subset \mathbb{C}^2$ itself as the fibre over the point $p$. It is the complex form of @def:vbd-tautological. On $U_0$ the vector $e_0(z) = (z, 1)$ spans the fibre, and on $U_1$ the vector $e_1 = (1, w)$ does. Since $e_0 = z \, e_1$, an element $s_0 e_0 = s_1 e_1$ has the coordinates $s_1 = z \, s_0$. By @eq:divl-on with $n = -1$ the bundle is $O(-1)$. The section $s_0 = 1$, that is $z \mapsto (z, 1)$, has no zero on $\mathbb{C}$. In the other frame it is $s_1 = z = 1/w$, a simple pole at $\infty$ (@fig:divl-tautological). A holomorphic section would be a holomorphic map $\mathbb{P}^1 \to \mathbb{C}^2$, so constant, and only the vector $0$ lies on all lines.

The coordinates $X$ and $Y$ of $\mathbb{C}^2$ are linear on each line $\ell_p$, so they are sections of the dual bundle $O(1)$. On $e_0$ they take the values $z$ and $1$, and these are the polynomials of degree at most $1$ in $L(\infty)$.
:::

::: figure fig:divl-tautological {fig=g6-divl-tautological width=0.62}
A real picture of the tautological bundle: lines through $0$ in the plane, each the fibre over the ratio $X/Y$ of its points $(X, Y)$. The section $z \mapsto (z, 1)$ marks the point where a line meets the dashed line $Y = 1$. It has no zeros. When the line turns to the horizontal line, the fibre over $\infty$, the point goes to infinity, and this is the pole.
:::

::: example ex:divl-canonical-sphere (The canonical bundle of the sphere is O(-2))
By @eq:sdf-sphere-dz the differential $dz = - dw/w^2$ has a double pole at $\infty$ and no other zeros or poles. So $K_{\mathbb{P}^1} \cong O(-2 \infty) = O(-2)$. In coordinates, $g_{10} = dz/dw = - z^2$, which is @eq:divl-on with $n = -2$ up to the sign. The constants $\lambda_0 = 1$, $\lambda_1 = -1$ in @eq:divl-isomorphic remove the sign.
:::

::: check chk:divl-bundles
1. Write local equations and the transition function of $O([1])$ on $\mathbb{P}^1$, for the cover $U_0 = \mathbb{C}$, $U_1 = \mathbb{P}^1 \setminus \{ 1 \}$. Which function in $L([1])$ gives a section that vanishes only at $\infty$?
2. Show that the canonical bundle of $\mathbb{C}/\Lambda$ is trivial.
3. Let $L$ be a line bundle on a compact surface with two nonzero holomorphic sections $s$ and $t$. Show that $\operatorname{div} s \sim \operatorname{div} t$.
:::
