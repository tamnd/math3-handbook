---
title: Hopf algebras of the classical groups
---

We add the counits, the antipodes and the symplectic and orthogonal groups to the list of F14 (@ex:tnag-groups). Most of these groups are cut out of $\mathrm{GL}_n$ by equations.

## Reading the Hopf algebra from the group law

The proof of @thm:tnag-hopf finds the maps of $A = \mathcal{O}(G)$ from three points: $\Delta = i_1 i_2$ in $G(A \otimes A)$ with $i_1(f) = f \otimes 1$ and $i_2(f) = 1 \otimes f$, the point $e = \varepsilon$, and $S = 1_A^{-1}$ in $G(A)$. So if $f(gh) = \sum_j a_j(g)b_j(h)$ for all $R$ and all $g, h \in G(R)$, then $\Delta(f) = \sum_j a_j \otimes b_j$; take $g = i_1$ and $h = i_2$. Also $\varepsilon(f) = f(e)$. If $f(g^{-1}) = s(g)$ for all $g$, then $S(f) = s$; take $g = 1_A$. For $\mathrm{GL}_n$ we have $x_{ij}(gh) = \sum_l x_{il}(g)x_{lj}(h)$, so $\Delta(x_{ij}) = \sum_l x_{il} \otimes x_{lj}$.

## Closed subgroup schemes

::: definition def:agsc-closed-subgroup (Closed subgroup scheme) {lean="none: Mathlib has no closed subgroup schemes"}
Let $G$ be an affine group scheme, $A = \mathcal{O}(G)$ and $J$ an ideal of $A$. For each $R$ let $V(J)(R)$ be the set of the $g \in G(R)$ with $f(g) = 0$ for all $f \in J$. If $V(J)(R)$ is a subgroup of $G(R)$ for every $R$, then $V(J)$ is a *closed subgroup scheme* of $G$ with the ideal $J$.
:::

::: lemma lem:agsc-closed-subgroup (Closed subgroups have quotient Hopf algebras) {lean="none: Mathlib has no closed subgroup schemes"}
Let $H = V(J)$ be a closed subgroup scheme of $G$. Then $J$ is a Hopf ideal, $H$ is an affine group scheme with $\mathcal{O}(H) = A/J$, and the maps $\Delta$, $\varepsilon$ and $S$ of $A/J$ are induced by those of $A$.
:::

::: proof
A point $g \colon A \to R$ vanishes on $J$ exactly when it factors through the quotient map $\pi \colon A \to A/J$. So $H(R) = \operatorname{Hom}(A/J, R)$, and these bijections are natural in $R$. Each $H(R)$ is a group, and a map $u \colon R \to R'$ gives a homomorphism $H(R) \to H(R')$, because it does so for $G$. So $H$ is an affine group scheme. By part 2 of @thm:tnag-hopf the algebra $A/J$ carries a Hopf algebra structure for which @eq:tnag-group-law is the group law of $H$.

The inclusions $H(R) \subseteq G(R)$ are homomorphisms, and they send $g \colon A/J \to R$ to $g \circ \pi$. By part 3 of @thm:tnag-hopf the map $\pi$ is a homomorphism of Hopf algebras. It is surjective, so its kernel $J$ is a Hopf ideal by @prop:tnag-closed. That $\pi$ respects $\Delta$, $\varepsilon$ and $S$ says that the maps of $A/J$ are induced by those of $A$.
:::

@prop:tnag-closed gives the converse: each Hopf ideal $J$ defines a closed subgroup scheme $V(J)$. So the closed subgroup schemes of $G$ correspond to the Hopf ideals of $\mathcal{O}(G)$.

## The list

For a square matrix $x$ we write $\operatorname{adj}(x)$ for its adjugate, the transpose of the matrix of cofactors, so that $x \operatorname{adj}(x) = \operatorname{adj}(x) x = \det(x) \cdot 1$. For $n \geq 1$ let $J_n = \begin{bmatrix} 0 & 1_n \\ -1_n & 0 \end{bmatrix}$, as in A9. A formula with a matrix $x$ of generators, such as $S(x) = \operatorname{adj}(x)$, means the formula for each entry.

::: proposition prop:agsc-examples (Hopf algebras of the classical groups) {lean="none: Mathlib has no Hopf algebra of GL_n or SL_n"}
Each of the following functors is an affine group scheme with the Hopf algebra shown.

1. $\mathbb{G}_a(R) = R$: $\mathcal{O} = k[x]$ with $\Delta(x) = x \otimes 1 + 1 \otimes x$, $\varepsilon(x) = 0$ and $S(x) = -x$.
2. $\mathbb{G}_m(R) = R^\times$: $\mathcal{O} = k[x, x^{-1}]$ with $\Delta(x) = x \otimes x$, $\varepsilon(x) = 1$ and $S(x) = x^{-1}$.
3. $\mathrm{GL}_n(R)$: $\mathcal{O} = k[x_{ij}, t]/(t\det(x) - 1)$ with $\Delta(x_{ij}) = \sum_l x_{il} \otimes x_{lj}$, $\Delta(t) = t \otimes t$, $\varepsilon(x_{ij}) = \delta_{ij}$, $\varepsilon(t) = 1$, $S(x) = t\operatorname{adj}(x)$ and $S(t) = \det(x)$.
4. $\mu_n(R) = \{ r \in R : r^n = 1 \}$: $\mathcal{O} = k[x]/(x^n - 1)$ with $\Delta(x) = x \otimes x$, $\varepsilon(x) = 1$ and $S(x) = x^{n-1}$.
5. $\mathrm{SL}_n(R) = \{ g \in \mathrm{GL}_n(R) : \det g = 1 \}$: $\mathcal{O} = k[x_{ij}]/(\det(x) - 1)$ with $\Delta$ and $\varepsilon$ as in item 3 and $S(x) = \operatorname{adj}(x)$.
6. $\mathrm{Sp}_{2n}(R) = \{ g \in \mathrm{GL}_{2n}(R) : g^{\mathsf T}J_ng = J_n \}$: $\mathcal{O}$ is the quotient of $\mathcal{O}(\mathrm{GL}_{2n})$ by the ideal of the entries of $x^{\mathsf T}J_nx - J_n$, with $\Delta$ and $\varepsilon$ as in item 3 and $S(x) = -J_nx^{\mathsf T}J_n$.
7. Let $\operatorname{char} k \neq 2$, and let $q(v) = v^{\mathsf T}Qv$ be a nondegenerate quadratic form on $k^n$ with a symmetric matrix $Q$. Then $\mathrm{O}(q)(R) = \{ g \in \mathrm{GL}_n(R) : g^{\mathsf T}Qg = Q \}$ has the algebra that is the quotient of $\mathcal{O}(\mathrm{GL}_n)$ by the entries of $x^{\mathsf T}Qx - Q$, with $\Delta$ and $\varepsilon$ as in item 3, and $S(x) = Q^{-1}x^{\mathsf T}Q$. The group $\mathrm{SO}(q) = \mathrm{O}(q) \cap \mathrm{SL}_n$ has the same formulas, with $\det(x) - 1$ added to the ideal.
8. Let $\operatorname{char} k = p > 0$. Then $\alpha_p(R) = \{ r \in R : r^p = 0 \}$ has $\mathcal{O} = k[x]/(x^p)$, with $\Delta$, $\varepsilon$ and $S$ as in item 1.
9. Let $\Gamma$ be a finite group. The constant group has $\mathcal{O} = k^\Gamma$ with the basis $(e_\gamma)_{\gamma \in \Gamma}$ of the indicator functions. Here $e_\gamma e_\delta = \delta_{\gamma\delta}e_\gamma$, $\Delta(e_\gamma) = \sum_{\alpha\beta = \gamma} e_\alpha \otimes e_\beta$, $\varepsilon(e_\gamma) = \delta_{\gamma 1}$ and $S(e_\gamma) = e_{\gamma^{-1}}$.
:::

::: proof
*Items 1 to 3.* F14 shows that these functors are affine group schemes with the algebras shown (@ex:tnag-groups), with $t = 1/\det(x)$ for $\mathrm{GL}_n$. We read the maps from the group law by the rule above. For $\mathbb{G}_a$, $x(g + h) = x(g) + x(h)$, $x(0) = 0$ and $x(-g) = -x(g)$. For $\mathbb{G}_m$, $x(gh) = x(g)x(h)$, $x(1) = 1$ and $x(g^{-1}) = x^{-1}(g)$. For $\mathrm{GL}_n$ the identity matrix gives $\varepsilon(x_{ij}) = \delta_{ij}$, and $\det(gh) = \det(g)\det(h)$ gives $\Delta(t) = t \otimes t$. By Cramer's rule $g^{-1} = \det(g)^{-1}\operatorname{adj}(g)$, so $S(x) = t\operatorname{adj}(x)$ and $S(t) = \det(x)$.

*Items 4 to 8.* Each functor is $V(J)$ for an ideal $J$ of $\mathcal{O}(\mathbb{G}_m)$, $\mathcal{O}(\mathbb{G}_a)$ or $\mathcal{O}(\mathrm{GL}_m)$ ($m = n$ or $m = 2n$). These are $(x^n - 1)$ in $k[x, x^{-1}]$, where $x^{-1} = x^{n-1}$ in the quotient; $(\det(x) - 1)$, where $t = 1$ in the quotient; $(x^p)$ in $k[x]$; and the ideals named for $\mathrm{Sp}_{2n}$, $\mathrm{O}(q)$ and $\mathrm{SO}(q)$. By @lem:agsc-closed-subgroup it suffices to check that each $V(J)(R)$ is a subgroup; the formulas for $\Delta$, $\varepsilon$ and $S$ then pass to the quotient.

The sets $\mu_n(R)$ and $\mathrm{SL}_n(R)$ are closed under products, since $(rs)^n = r^ns^n$ and $\det(gh) = \det(g)\det(h)$. They contain $1$, and they contain inverses, since $r^{-1} = r^{n-1}$ and $\det(g^{-1}) = \det(g)^{-1} = 1$. The set $\alpha_p(R)$ is closed under sums and contains $0$ and negatives, since $(r + s)^p = r^p + s^p$ and $(-r)^p = \pm r^p$. Let $B$ be $J_n$ or $Q$, and let $g^{\mathsf T}Bg = B$ and $h^{\mathsf T}Bh = B$. Then $(gh)^{\mathsf T}B(gh) = h^{\mathsf T}Bh = B$. Also $g^{-1} = B^{-1}g^{\mathsf T}B$, and multiplying $g^{\mathsf T}Bg = B$ by $(g^{-1})^{\mathsf T}$ on the left and $g^{-1}$ on the right gives $(g^{-1})^{\mathsf T}Bg^{-1} = B$. So these sets are subgroups, and $S(x) = B^{-1}x^{\mathsf T}B$, with $J_n^{-1} = -J_n$. An intersection of subgroups is a subgroup, which covers $\mathrm{SO}(q)$.

*Item 9.* The group algebra $k[\Gamma]$ is a cocommutative Hopf algebra of finite dimension with $\Delta(\gamma) = \gamma \otimes \gamma$, $\varepsilon(\gamma) = 1$ and $S(\gamma) = \gamma^{-1}$ (@prop:hpfm-monoid-algebra). By @thm:hpfm-dual its dual $k^\Gamma$, with the dual basis $e_\gamma$, is a commutative Hopf algebra. Its product is the transpose of $\Delta$, $(e_\gamma e_\delta)(\beta) = e_\gamma(\beta)e_\delta(\beta)$, the product of functions. Its coproduct is the transpose of the product, $\Delta(e_\gamma)(\alpha \otimes \beta) = e_\gamma(\alpha\beta)$, as in item 9. Its unit is the function $1$, its counit is $f \mapsto f(1)$, and $S(e_\gamma) = e_\gamma \circ S = e_{\gamma^{-1}}$. By part 1 of @thm:tnag-hopf, $k^\Gamma$ is the algebra of a group scheme, the constant group of F14.
:::

We name five of these groups here. The functor $\mathbb{G}_a$ of item 1 is the **additive group**, and $\mathbb{G}_m$ of item 2 is the **multiplicative group**. The functor $\mathrm{GL}_n$ of item 3 is the **general linear group scheme**, and $\mu_n$ of item 4 is the **group of $n$-th roots of unity**. Item 8 is the **group scheme $\alpha_p$**.

Item 7 needs $\operatorname{char} k \neq 2$. In characteristic $2$ a symmetric $Q$ gives $v^{\mathsf T}Qv = \sum_i Q_{ii}v_i^2$, so a form such as $v_1v_2$ has no matrix $Q$, and $\{g : g^{\mathsf T}Qg = Q\}$ is the group of the bilinear form of $Q$, not of $q$.

::: example ex:agsc-sl2-hopf (The Hopf algebra of $\mathrm{SL}_2$)
Write the generators of $\mathcal{O}(\mathrm{SL}_2) = k[a, b, c, d]/(ad - bc - 1)$ as a matrix with the rows $(a, b)$ and $(c, d)$. The product of matrices gives
$$ \begin{aligned} \Delta(a) &= a \otimes a + b \otimes c , & \Delta(b) &= a \otimes b + b \otimes d , \\ \Delta(c) &= c \otimes a + d \otimes c , & \Delta(d) &= c \otimes b + d \otimes d . \end{aligned} $$
The counit sends $a, d$ to $1$ and $b, c$ to $0$. The adjugate gives $S(a) = d$, $S(b) = -b$, $S(c) = -c$ and $S(d) = a$. On $a$ the antipode law reads $S(a)a + S(b)c = da - bc = 1 = \varepsilon(a)$, and on $b$ it reads $S(a)b + S(b)d = 0 = \varepsilon(b)$.
:::

@fig:agsc-hopf shows the three maps for $\mathbb{G}_m$, where each one is a single formula.

::: figure fig:agsc-hopf {fig=a11-agsc-hopf width=0.95}
The three maps of $\mathcal{O}(\mathbb{G}_m) = k[x, x^{-1}]$. From the top: $\Delta(x) = x \otimes x$ encodes the product $(s, t) \mapsto st$, $\varepsilon(x) = 1$ the neutral element $1$, and $S(x) = x^{-1}$ the inverse $t \mapsto t^{-1}$.
:::

## Checking the axioms by machine

The package `examples/A11/hopf` stores a Hopf algebra by generators, relations and the images of the generators. `Check` tests with a Gröbner basis that the maps respect the relations and that the axioms hold on the generators, which is enough by @lem:hpfm-generators. The tests check small cases of each item of @prop:agsc-examples over $\mathbb{Q}$, $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$, wherever the hypotheses of the item hold. The cases are $\mathrm{GL}_1$, $\mathrm{GL}_2$, $\mathrm{SL}_2$, $\mathrm{SL}_3$, $\mathrm{Sp}_2$, $\mathrm{Sp}_4$, $\mu_n$ for $n = 2, 3, 4, 6$, three orthogonal groups, $\alpha_p$, and the constant groups $\mathbb{Z}/p$ and $S_3$.

::: check chk:agsc-examples
1. Write $\Delta$, $\varepsilon$ and $S$ of $\mathcal{O}(\mathrm{GL}_1) = k[x, t]/(xt - 1)$, and compare with $\mathbb{G}_m$.
2. Find $S(x)$ for $\mathrm{O}(q)$ with $q(v) = 2v_1v_2$, that is $Q = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$.
3. For $\Gamma = \mathbb{Z}/2 = \{1, \gamma\}$ write $\Delta(e_\gamma)$ in $k^\Gamma$.
:::
