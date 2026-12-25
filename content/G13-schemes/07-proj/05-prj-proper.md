---
title: Projective space is proper
---

## The proof with moving points

::: theorem thm:prj-space-proper (Projective space is proper) {lean="none: Mathlib has no projective space over a scheme"}
Let $S$ be a scheme and $n \ge 0$. The morphism $\mathbb{P}^n_S \to S$ is proper.
:::

::: proof
This is the argument of @ex:vlc-projective-space. As there, we can assume $S = \operatorname{Spec}\mathbb{Z}$, and the morphism is of finite type. It is separated by @prop:prj-separated. By @thm:vlc-proper we have to extend a point $(a_0 : \dots : a_n)$ of $\mathbb{P}^n_{\mathbb{Z}}$ with values in the fraction field of a valuation ring $R$ to exactly one point with values in $R$. There is at most one, because the morphism is separated.

Let $a_i$ be an entry with the least value. Then $a_i \ne 0$, and all $b_j = a_j/a_i$ lie in $R$. Since $b_i = 1$, the vector $b$ is unimodular. The morphism $[b]$ of @lem:schm-vector-map extends the given point.
:::

This is the rule of @sec:prj-opening, now for all valuation rings (@fig:prj-proper). For $\mathbb{A}^n$ the point $(a_1, \dots, a_n)$ is fixed, we may not divide, and an entry with $v(a_i) < 0$ has no limit.

::: figure fig:prj-proper {fig=g13-prj-proper width=0.95}
The lift of the point $(2/3 : 5/7 : 6)$ over $\mathbb{Z}_{(3)}$. The bars show the $3$-adic values $-1$, $0$ and $1$ of the entries. Dividing by the entry of the least value moves all bars up by $1$. Then no value is negative, and one entry is a unit.
:::

## The proof by elimination

The second proof does not use valuation rings. It shows directly that images of closed sets are closed, and it computes them. The idea is that a system of homogeneous equations has no common zero in $\mathbb{P}^n$ over a field exactly when the equations generate all forms of some degree. This is a statement about the rank of a matrix.

Let $A$ be a ring, $S_\bullet = A[x_0, \dots, x_n]$ and $I$ a homogeneous ideal. For $m \ge 0$ let $N_m$ be the number of monomials of degree $m$, so $S_m$ is a free $A$-module of rank $N_m$. Choose homogeneous generators $F_\lambda$ of $I$, finitely or infinitely many. The products $x^\alpha F_\lambda$ of degree $m$ with monomials $x^\alpha$ generate the $A$-module $I \cap S_m$. Their coefficients are the columns of a matrix $M_m$ with $N_m$ rows. Let $J_m \subseteq A$ be the ideal that the minors of $M_m$ of size $N_m$ generate.

::: theorem thm:prj-elimination (The image of a closed set) {lean="none: the proof is long and is left to a later pass"}
Let $\pi : \mathbb{P}^n_A \to \operatorname{Spec} A$ be the projection. The image of $V_+(I)$ is closed, and
$$ \pi(V_+(I)) = V\Big( \sum_m J_m \Big) = V(I^{\mathrm{sat}} \cap A) . $$ {#eq:prj-image}
:::

::: proof
Let $\mathfrak{p}$ be a prime of $A$ and $\kappa = \kappa(\mathfrak{p})$. By @prop:prj-base-change the fibre of $V_+(I)$ over $\mathfrak{p}$ is $\operatorname{Proj} T_\bullet$ with $T_\bullet = (S_\bullet/I) \otimes_A \kappa$. It is empty exactly when each $x_i$ is nilpotent in $T_\bullet$ (@lem:prj-radical with $I = 0$). Since the $x_i$ are finitely many and generate $T_\bullet$, this means $T_m = 0$ for some $m$.

*Minors.* We have $T_m = \kappa^{N_m}/(\text{columns of } M_m)$. So $T_m = 0$ exactly when $M_m$ has the rank $N_m$ over $\kappa$, that is, when some minor of size $N_m$ is not in $\mathfrak{p}$. Hence $\mathfrak{p}$ is in the image exactly when all $J_m$ are contained in $\mathfrak{p}$.

*Annihilators.* Let $Q_m = S_m/(I \cap S_m)$, a finitely generated $A$-module, and let $\mathfrak{c}_m \subseteq A$ be its annihilator. By Nakayama's lemma $T_m = Q_m \otimes_A \kappa$ is $0$ exactly when $(Q_m)_{\mathfrak{p}} = 0$. As $Q_m$ is finitely generated, this holds exactly when some $c \in A \setminus \mathfrak{p}$ kills $Q_m$, that is, when $\mathfrak{c}_m \not\subseteq \mathfrak{p}$. The $x_i$ generate $Q_{m + 1}$ from $Q_m$, so $\mathfrak{c}_m \subseteq \mathfrak{c}_{m + 1}$. The union of these ideals consists of the $c \in A$ with $c\,S_m \subseteq I$ for some $m$. This is $I^{\mathrm{sat}} \cap A$, because $S_m$ generates $S_+^m$. So the image is $V(I^{\mathrm{sat}} \cap A)$.
:::

*The second proof of @thm:prj-space-proper.* The morphism is separated and of finite type, as before. Let $S' \to S$ be a morphism and $Z$ a closed subset of $\mathbb{P}^n_{S'}$. A subset of $S'$ is closed if its intersections with the members $\operatorname{Spec} A$ of an affine open cover are closed. Over $\operatorname{Spec} A$ the set $Z$ is of the form $V_+(I)$, and its image is closed by @thm:prj-elimination. So the morphism is universally closed. $\square$

The ideal $I^{\mathrm{sat}} \cap A$ says more than the set. The element $c \in A$ is $0$ on the closed subscheme $\operatorname{Proj} S_\bullet/I$ exactly when $c/1 \in I_{(i)}$ for all $i$, that is, when $c \in I^{\mathrm{sat}}$ (@eq:prj-sat-test). So it is the ideal of the scheme-theoretic image (@prop:fpr-image). For varieties the proof with matrices is @thm:mrat-complete.

::: example ex:prj-image (Two images)
1. Let $A = k[a, b, c, d]$ and $I = (ax + by, cx + dy)$ in $A[x, y]$. For $m = 1$ the matrix $M_1$ is $2 \times 2$, and $J_1$ is generated by $ad - bc$. If $ad - bc$ is $0$ in a field $\kappa(\mathfrak{p})$, then the two forms have a common zero in $\mathbb{P}^1$. So the image is $V(ad - bc)$, the matrices without inverse.
2. Let $A = \mathbb{Z}$ and $I = (x^2 + y^2, x - 3y)$. In degree $2$ the products are $x^2 + y^2$, $x^2 - 3xy$ and $xy - 3y^2$, and
$$ \det \begin{pmatrix} 1 & 1 & 0 \\ 0 & -3 & 1 \\ 1 & 0 & -3 \end{pmatrix} = 9 + 1 = 10 . $$ {#eq:prj-determinant}
So the image is contained in $\{ (2), (5) \}$. Over both primes $(3 : 1)$ is a zero, since $3^2 + 1 = 10$. In the affine line the closed subscheme $3u = 1$ over $\mathbb{Z}$ has the image $\operatorname{Spec}\mathbb{Z} \setminus \{ (3) \}$, which is not closed. Its closure in $\mathbb{P}^1$ has a point over $3$, at infinity.
:::

::: check chk:prj-proper
1. Lift the point $(4 : 6 : 10)$ over $\mathbb{Z}_{(2)}$ and over $\mathbb{Z}_{(3)}$. Is there one vector for both?
2. Let $I = (tx, y) \subseteq k[t][x, y]$. Find $J_1$, $I^{\mathrm{sat}} \cap k[t]$ and the image of $V_+(I)$.
3. Why is the module $S_m/(I \cap S_m)$ finitely generated even if $I$ is not?
4. Let $I = (ax^2 + bxy + cy^2, 2ax + by, bx + 2cy)$ over $\mathbb{Z}[a, b, c]$. For which points of $\operatorname{Spec}\mathbb{Z}[a, b, c]$ is the fibre of $V_+(I)$ not empty? Look at the residue characteristic $2$ separately.
:::
