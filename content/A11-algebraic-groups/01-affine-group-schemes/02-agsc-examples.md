---
title: Hopf algebras of the classical groups
---

F14 lists six affine group schemes with their comultiplications (@ex:tnag-groups). In this section we add the counits and the antipodes, and the symplectic and orthogonal groups. Most of the groups are subgroups of $\mathrm{GL}_n$ that equations cut out. So we first prove that such a subgroup is an affine group scheme whose Hopf algebra is a quotient.

## Reading the Hopf algebra from the group law

Let $G$ be an affine group scheme with $A = \mathcal{O}(G)$. The proof of @thm:tnag-hopf finds $\Delta$, $\varepsilon$ and $S$ from three points. In $G(A \otimes A)$ there are the points $i_1(f) = f \otimes 1$ and $i_2(f) = 1 \otimes f$, and $\Delta = i_1 i_2$. In $G(k)$ there is $e = \varepsilon$. In $G(A)$ there is the point $1_A$, and $S = 1_A^{-1}$. This gives a practical rule.

- If $f \in A$ and there are $a_j, b_j \in A$ with $f(gh) = \sum_j a_j(g)b_j(h)$ for all $R$ and all $g, h \in G(R)$, then $\Delta(f) = \sum_j a_j \otimes b_j$. Take $g = i_1$ and $h = i_2$.
- $\varepsilon(f) = f(e)$ is the value of $f$ at the neutral element.
- If there is $s \in A$ with $f(g^{-1}) = s(g)$ for all $R$ and all $g \in G(R)$, then $S(f) = s$. Take $g = 1_A$.

For $\mathrm{GL}_n$ the entry $(i, j)$ of a product is $x_{ij}(gh) = \sum_l x_{il}(g)x_{lj}(h)$. So $\Delta(x_{ij}) = \sum_l x_{il} \otimes x_{lj}$, as F14 says.

## Closed subgroup schemes

::: definition def:agsc-closed-subgroup (Closed subgroup scheme) {lean="none: Mathlib has Hopf ideals only as kernels of maps of bialgebras, and no subfunctor of a group scheme cut out by an ideal"}
Let $G$ be an affine group scheme, $A = \mathcal{O}(G)$ and $J$ an ideal of $A$. For each $R$ let $V(J)(R)$ be the set of the $g \in G(R)$ with $f(g) = 0$ for all $f \in J$. If $V(J)(R)$ is a subgroup of $G(R)$ for every $R$, then $V(J)$ is a *closed subgroup scheme* of $G$ with the ideal $J$.
:::

::: lemma lem:agsc-closed-subgroup (Closed subgroups have quotient Hopf algebras) {lean="none: Mathlib has no subgroup functors of a group scheme, so this statement is not there"}
Let $H = V(J)$ be a closed subgroup scheme of $G$. Then $J$ is a Hopf ideal, $H$ is an affine group scheme with $\mathcal{O}(H) = A/J$, and the maps $\Delta$, $\varepsilon$ and $S$ of $A/J$ are induced by those of $A$.
:::

::: proof
A point $g \colon A \to R$ vanishes on $J$ exactly when it factors through the quotient map $\pi \colon A \to A/J$. So $H(R) = \operatorname{Hom}(A/J, R)$, and these bijections are natural in $R$. Each $H(R)$ is a group, and a map $u \colon R \to R'$ gives a homomorphism $H(R) \to H(R')$, because it does so for $G$. So $H$ is an affine group scheme. By part 2 of @thm:tnag-hopf the algebra $A/J$ carries a Hopf algebra structure for which @eq:tnag-group-law is the group law of $H$.

The inclusions $H(R) \subseteq G(R)$ are homomorphisms, and they send $g \colon A/J \to R$ to $g \circ \pi$. By part 3 of @thm:tnag-hopf the map $\pi$ is a homomorphism of Hopf algebras. It is surjective, so its kernel $J$ is a Hopf ideal by @prop:tnag-closed. That $\pi$ respects $\Delta$, $\varepsilon$ and $S$ says that the maps of $A/J$ are induced by those of $A$.
:::

@prop:tnag-closed gives the converse: each Hopf ideal $J$ defines a closed subgroup scheme $V(J)$. So the closed subgroup schemes of $G$ correspond to the Hopf ideals of $\mathcal{O}(G)$.

## The list

For a square matrix $x$ we write $\operatorname{adj}(x)$ for its adjugate, the transpose of the matrix of cofactors, so that $x \operatorname{adj}(x) = \operatorname{adj}(x) x = \det(x) \cdot 1$. For $n \geq 1$ let $J_n = \begin{bmatrix} 0 & 1_n \\ -1_n & 0 \end{bmatrix}$, as in A9. A formula with a matrix $x$ of generators, such as $S(x) = \operatorname{adj}(x)$, means the formula for each entry.

::: proposition prop:agsc-examples (Hopf algebras of the classical groups) {lean="none: Mathlib has the Hopf algebra of a group algebra and of Laurent polynomials, not the Hopf algebras of GL_n, SL_n, Sp_2n or O(q)"}
Each of the following functors is an affine group scheme with the Hopf algebra shown.

1. $\mathbb{G}_a(R) = R$: $\mathcal{O} = k[x]$ with $\Delta(x) = x \otimes 1 + 1 \otimes x$, $\varepsilon(x) = 0$ and $S(x) = -x$.
2. $\mathbb{G}_m(R) = R^\times$: $\mathcal{O} = k[x, x^{-1}]$ with $\Delta(x) = x \otimes x$, $\varepsilon(x) = 1$ and $S(x) = x^{-1}$.
3. $\mathrm{GL}_n(R)$: $\mathcal{O} = k[x_{ij}, t]/(t\det(x) - 1)$ with $\Delta(x_{ij}) = \sum_l x_{il} \otimes x_{lj}$, $\Delta(t) = t \otimes t$, $\varepsilon(x_{ij}) = \delta_{ij}$, $\varepsilon(t) = 1$, $S(x) = t\operatorname{adj}(x)$ and $S(t) = \det(x)$.
4. $\mu_n(R) = \{ r \in R : r^n = 1 \}$: $\mathcal{O} = k[x]/(x^n - 1)$ with $\Delta(x) = x \otimes x$, $\varepsilon(x) = 1$ and $S(x) = x^{n-1}$.
5. $\mathrm{SL}_n(R) = \{ g \in \mathrm{GL}_n(R) : \det g = 1 \}$: $\mathcal{O} = k[x_{ij}]/(\det(x) - 1)$ with $\Delta$ and $\varepsilon$ as in item 3 and $S(x) = \operatorname{adj}(x)$.
6. $\mathrm{Sp}_{2n}(R) = \{ g \in \mathrm{GL}_{2n}(R) : g^{\mathsf T}J_ng = J_n \}$: $\mathcal{O}$ is the quotient of $\mathcal{O}(\mathrm{GL}_{2n})$ by the ideal of the entries of $x^{\mathsf T}J_nx - J_n$, with $\Delta$ and $\varepsilon$ as in item 3 and $S(x) = -J_nx^{\mathsf T}J_n$.
7. Let $\operatorname{char} k \neq 2$, and let $q(v) = v^{\mathsf T}Qv$ be a nondegenerate quadratic form on $k^n$ with a symmetric matrix $Q$. Then $\mathrm{O}(q)(R) = \{ g \in \mathrm{GL}_n(R) : g^{\mathsf T}Qg = Q \}$ has the quotient of $\mathcal{O}(\mathrm{GL}_n)$ by the entries of $x^{\mathsf T}Qx - Q$, and $S(x) = Q^{-1}x^{\mathsf T}Q$. The group $\mathrm{SO}(q) = \mathrm{O}(q) \cap \mathrm{SL}_n$ has the same formulas, with $\det(x) - 1$ added to the ideal.
8. Let $\operatorname{char} k = p > 0$. Then $\alpha_p(R) = \{ r \in R : r^p = 0 \}$ has $\mathcal{O} = k[x]/(x^p)$, with $\Delta$, $\varepsilon$ and $S$ as in item 1.
9. Let $\Gamma$ be a finite group. The constant group has $\mathcal{O} = k^\Gamma$ with the basis $(e_\gamma)_{\gamma \in \Gamma}$ of the indicator functions. Here $e_\gamma e_\delta = \delta_{\gamma\delta}e_\gamma$, $\Delta(e_\gamma) = \sum_{\alpha\beta = \gamma} e_\alpha \otimes e_\beta$, $\varepsilon(e_\gamma) = \delta_{\gamma 1}$ and $S(e_\gamma) = e_{\gamma^{-1}}$.
:::

::: proof
*Items 1 to 3.* In each case F14 shows that the functor is an affine group scheme with the algebra shown (@ex:tnag-groups). For $\mathrm{GL}_n$ the generator $t$ is $1/\det(x)$. We read $\Delta$, $\varepsilon$ and $S$ from the group law by the rule above. For $\mathbb{G}_a$ we have $x(g + h) = x(g) + x(h)$, $x(0) = 0$ and $x(-g) = -x(g)$. For $\mathbb{G}_m$ we have $x(gh) = x(g)x(h)$, $x(1) = 1$ and $x(g^{-1}) = x^{-1}(g)$. For $\mathrm{GL}_n$ the entries of the identity matrix give $\varepsilon(x_{ij}) = \delta_{ij}$, and $\det(gh) = \det(g)\det(h)$ gives $\Delta(t) = t \otimes t$. By Cramer's rule $g^{-1} = \det(g)^{-1}\operatorname{adj}(g)$, so $S(x) = t\operatorname{adj}(x)$, and $\det(g^{-1}) = \det(g)^{-1}$ gives $S(t) = \det(x)$.

*Items 4 to 8.* Each functor is $V(J)$ for an ideal $J$ of $\mathcal{O}(\mathbb{G}_m)$, $\mathcal{O}(\mathbb{G}_a)$ or $\mathcal{O}(\mathrm{GL}_m)$. For $\mu_n$ take $J = (x^n - 1)$ in $k[x, x^{-1}]$. The quotient is $k[x]/(x^n - 1)$, since $x^{-1} = x^{n-1}$ in it. For $\mathrm{SL}_n$ take $J = (\det(x) - 1)$. In the quotient $t = 1$, so it is $k[x_{ij}]/(\det(x) - 1)$. For $\alpha_p$ take $J = (x^p)$ in $k[x]$. For $\mathrm{Sp}_{2n}$, $\mathrm{O}(q)$ and $\mathrm{SO}(q)$ take the ideals named in the statement. By @lem:agsc-closed-subgroup it suffices to check that each $V(J)(R)$ is a subgroup. The formulas for $\Delta$, $\varepsilon$ and $S$ then pass to the quotient.

The sets $\mu_n(R)$ and $\mathrm{SL}_n(R)$ are subgroups, since $(rs)^n = r^ns^n$ and $\det(gh) = \det(g)\det(h)$. The set $\alpha_p(R)$ is a subgroup, since $(r + s)^p = r^p + s^p$ and $(-r)^p = \pm r^p$ in characteristic $p$. Let $B$ be $J_n$ or $Q$, an invertible matrix, and let $g, h$ satisfy $g^{\mathsf T}Bg = B$ and $h^{\mathsf T}Bh = B$. Then
$$ (gh)^{\mathsf T}B(gh) = h^{\mathsf T}(g^{\mathsf T}Bg)h = h^{\mathsf T}Bh = B . $$
From $g^{\mathsf T}Bg = B$ we get $g^{-1} = B^{-1}g^{\mathsf T}B$, and then $(g^{-1})^{\mathsf T}Bg^{-1} = B$ follows from $g^{\mathsf T}Bg = B$ by multiplying with $(g^{-1})^{\mathsf T}$ on the left and $g^{-1}$ on the right. So these sets are subgroups, and the formula for $g^{-1}$ gives $S(x) = B^{-1}x^{\mathsf T}B$. For $B = J_n$ we have $J_n^{-1} = -J_n$. The intersection of two subgroups is a subgroup, which covers $\mathrm{SO}(q)$.

*Item 9.* The group algebra $k[\Gamma]$ is a Hopf algebra with $\Delta(\gamma) = \gamma \otimes \gamma$, $\varepsilon(\gamma) = 1$ and $S(\gamma) = \gamma^{-1}$ (@prop:hpfm-monoid-algebra). It is finite-dimensional and cocommutative. By @thm:hpfm-dual its dual is a commutative Hopf algebra, and $k[\Gamma]^* = k^\Gamma$ with the dual basis $e_\gamma$. The product of $k^\Gamma$ is the transpose of $\Delta$: $(e_\gamma e_\delta)(\beta) = e_\gamma(\beta)e_\delta(\beta)$, which is the product of functions. The comultiplication is the transpose of the product: $\Delta(e_\gamma)(\alpha \otimes \beta) = e_\gamma(\alpha\beta)$, which is the formula of item 9. The unit of $k^\Gamma$ is $\varepsilon$, the function $1$, and its counit is $f \mapsto f(1)$. Finally $S(e_\gamma) = e_\gamma \circ S$ is the indicator function of $\gamma^{-1}$. By part 1 of @thm:tnag-hopf, $k^\Gamma$ is the algebra of an affine group scheme, the constant group of F14.
:::

Five of these groups have names. The functor $\mathbb{G}_a$ of item 1 is the **additive group**, and $\mathbb{G}_m$ of item 2 is the **multiplicative group**. The functor $\mathrm{GL}_n$ of item 3 is the **general linear group scheme**, and $\mu_n$ of item 4 is the **group of $n$-th roots of unity**. Item 8 is the **group scheme $\alpha_p$**.

The restriction $\operatorname{char} k \neq 2$ in item 7 is about the meaning of $\mathrm{O}(q)$, not about the proof. In characteristic $2$ the symmetric matrix $Q$ does not determine $q$, and the equations $g^{\mathsf T}g = 1$ over $\mathbb{F}_2$ define a group scheme whose Lie algebra has dimension $3$ while its algebra has Krull dimension $1$. Section 1.6 shows that such a group is not smooth.

::: example ex:agsc-sl2-hopf (The Hopf algebra of $\mathrm{SL}_2$)
Write the generators of $\mathcal{O}(\mathrm{SL}_2) = k[a, b, c, d]/(ad - bc - 1)$ as a matrix $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$. The product of two matrices gives
$$ \begin{aligned} \Delta(a) &= a \otimes a + b \otimes c , & \Delta(b) &= a \otimes b + b \otimes d , \\ \Delta(c) &= c \otimes a + d \otimes c , & \Delta(d) &= c \otimes b + d \otimes d . \end{aligned} $$
The counit sends $a, d$ to $1$ and $b, c$ to $0$. The adjugate gives $S(a) = d$, $S(b) = -b$, $S(c) = -c$ and $S(d) = a$. Test the antipode on $a$: $\sum S(a_1)a_2 = S(a)a + S(b)c = da - bc = 1 = \varepsilon(a)$. On $b$ we get $S(a)b + S(b)d = db - bd = 0 = \varepsilon(b)$.
:::

@fig:agsc-hopf shows the three maps for $\mathbb{G}_m$, where each one is a single formula.

::: figure fig:agsc-hopf {fig=a11-agsc-hopf width=0.95}
The three maps of $\mathcal{O}(\mathbb{G}_m) = k[x, x^{-1}]$ and the group laws they encode. Top: $\Delta(x) = x \otimes x$ encodes the product $(s, t) \mapsto st$. Middle: $\varepsilon(x) = 1$ encodes the neutral element $1$. Bottom: $S(x) = x^{-1}$ encodes the inverse $t \mapsto t^{-1}$.
:::

## Checking the axioms by machine

The package `examples/A11/hopf` stores a Hopf algebra by generators, relations, and the images of the generators under $\Delta$, $\varepsilon$ and $S$. For $\mathbb{G}_m$ it uses the generators $x$ and $t = x^{-1}$ with the relation $xt - 1$. The variables $0$ to $3$ of the tensor square stand for $x \otimes 1$, $t \otimes 1$, $1 \otimes x$ and $1 \otimes t$.

```go file=examples/A11/hopf/groups.go region=gm
R, R2 := Ring[E]{F, 2}, Ring[E]{F, 4}
rel := R.Sub(R.Mul(R.Var(0), R.Var(1)), R.Int(1))
delta := []Poly[E]{R2.Mul(R2.Var(0), R2.Var(2)), R2.Mul(R2.Var(1), R2.Var(3))}
return New("G_m", R, []Poly[E]{rel}, delta, []E{F.One(), F.One()}, []Poly[E]{R.Var(1), R.Var(0)})
```

The method `Check` reduces with a Gröbner basis of the relations. It tests that $\Delta$, $\varepsilon$ and $S$ send the relations into the ideal, and that the axioms hold on the generators. This is enough: both sides of each axiom are homomorphisms of algebras, or anti-homomorphisms for the antipode (@lem:hpfm-generators). The tests pass for all groups of @prop:agsc-examples over $\mathbb{Q}$, $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$, with $\mathrm{SL}_3$, $\mathrm{Sp}_4$ and orthogonal groups in $2$ and $3$ variables. They also fail, as they should, for wrong data such as $S(x) = x$ on $\mathbb{G}_a$.

::: check chk:agsc-examples
1. Write $\Delta$, $\varepsilon$ and $S$ of $\mathcal{O}(\mathrm{GL}_1) = k[x, t]/(xt - 1)$, and compare with $\mathbb{G}_m$.
2. Find $S(x)$ for $\mathrm{O}(q)$ with $q(v) = 2v_1v_2$, that is $Q = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$.
3. For $\Gamma = \mathbb{Z}/2 = \{1, \gamma\}$ write $\Delta(e_\gamma)$ in $k^\Gamma$.
:::
