---
title: Grassmannians and flags
---

This section computes three rings of integral cohomology. The ring of the infinite Grassmannian $\operatorname{Gr}_k(\mathbb{C}^\infty)$ is the polynomial ring in the Chern classes of $\gamma_k$. So each class that is natural for complex bundles of rank $k$ is a polynomial in $c_1, \dots, c_k$. The ring of the flag space $\operatorname{Fl}_n$ is a quotient of a polynomial ring in $n$ classes of degree $2$, and the staircase monomials form a basis. The ring of the finite Grassmannian $\operatorname{Gr}_k(\mathbb{C}^n)$ is a finite quotient, and its products count the solutions of problems in geometry. The last part gives $\operatorname{Gr}_k(\mathbb{C}^n)$ complex charts, and it computes the value of one product on the fundamental class.

Chapter 2 found the rings of the real Grassmannians with coefficients in $\mathbb{Z}/2$. Here the coefficients are $\mathbb{Z}$, and the same rings have no torsion. In this section a polynomial in classes of degree $2$ has the degree of its cohomology class. We write $e_i$ for the elementary symmetric polynomials of @lem:swhc-symmetric.

## The infinite Grassmannian

Let $k \geq 1$. As in the proof of part 3 of @prop:chcl-splitting, let $\mathrm{pr}_i \colon (\mathbb{C}P^\infty)^k \to \mathbb{C}P^\infty$ be the projections, let $h_i = \mathrm{pr}_i^* h$, and let
$$ g \colon (\mathbb{C}P^\infty)^k \to \operatorname{Gr}_k(\mathbb{C}^\infty) $$
classify $\mathrm{pr}_1^* \gamma^* \oplus \cdots \oplus \mathrm{pr}_k^* \gamma^*$. By @eq:chcl-cp-products, $H^*((\mathbb{C}P^\infty)^k) = \mathbb{Z}[h_1, \dots, h_k]$. By the Whitney formula and the normalization, $g^* c(\gamma_k) = \prod_i (1 + h_i)$, so
$$ g^* c_i(\gamma_k) = e_i(h_1, \dots, h_k) . $$ {#eq:chcl-g-elementary}

::: theorem thm:chcl-grassmannian (The cohomology of the infinite Grassmannian) {lean="none: Mathlib has no singular cohomology and no Grassmannian with its tautological bundle"}
Let $k \geq 1$, and give the variable $c_i$ the degree $2i$.

1. The map $g^*$ is injective, and its image is the ring of the symmetric polynomials in $h_1, \dots, h_k$.
2. The ring map $\Phi \colon \mathbb{Z}[c_1, \dots, c_k] \to H^*(\operatorname{Gr}_k(\mathbb{C}^\infty))$ with $\Phi(c_i) = c_i(\gamma_k)$ is an isomorphism. In particular the groups of odd degree are $0$.
:::

::: proof
*Part 1.* The proof of part 3 of @prop:chcl-splitting shows that $g^*$ is injective. Let $\sigma$ be a permutation of $\{1, \dots, k\}$, and let $\hat\sigma(p_1, \dots, p_k) = (p_{\sigma(1)}, \dots, p_{\sigma(k)})$ on $(\mathbb{C}P^\infty)^k$. Then $\mathrm{pr}_i \hat\sigma = \mathrm{pr}_{\sigma(i)}$, so $\hat\sigma^* h_i = h_{\sigma(i)}$. Thus $\hat\sigma^*$ is the ring map that permutes the variables by $\sigma$.

The map $g \hat\sigma$ classifies $\hat\sigma^* \bigoplus_i \mathrm{pr}_i^* \gamma^* = \bigoplus_i \mathrm{pr}_{\sigma(i)}^* \gamma^*$. A change of the order of the summands makes this bundle isomorphic to $\bigoplus_i \mathrm{pr}_i^* \gamma^*$. The product is a CW complex, so it is paracompact and Hausdorff by @prop:clsp-cw-paracompact. So $g \hat\sigma \simeq g$ by @thm:clsp-classification, and $\hat\sigma^* g^* = g^*$. Hence each element of the image of $g^*$ is fixed by each permutation of the variables, that is, it is symmetric. Conversely, @lem:swhc-symmetric with $A = \mathbb{Z}$ writes each symmetric polynomial as $P(e_1, \dots, e_k)$. By @eq:chcl-g-elementary this is $g^* P(c_1(\gamma_k), \dots, c_k(\gamma_k))$, which lies in the image.

*Part 2.* The map $\Phi$ keeps the degrees, since $c_i(\gamma_k)$ has the degree $2i$. By @eq:chcl-g-elementary, $g^* \Phi(P) = P(e_1, \dots, e_k)$. This map $P \mapsto P(e_1, \dots, e_k)$ is injective by the uniqueness in @lem:swhc-symmetric, so $\Phi$ is injective. Let $a \in H^*(\operatorname{Gr}_k(\mathbb{C}^\infty))$. By part 1, $g^* a$ is symmetric, so $g^* a = P(e_1, \dots, e_k) = g^* \Phi(P)$ for some $P$. Since $g^*$ is injective, $a = \Phi(P)$. So $\Phi$ is onto. The ring $\mathbb{Z}[c_1, \dots, c_k]$ has no elements of odd degree.
:::

Milnor and Stasheff prove part 2 by induction on $k$, with the Gysin sequence of $\gamma_k$ [@milnorstasheff1974, Theorem 14.5, p. 161]. Hatcher states the complex case together with the real case. His proof uses the same permutation argument as part 1, and it gets the injectivity from a count of cells [@hatcher2017, Theorem 3.9, p. 84]. Here the injectivity comes from the flag bundle, through @prop:chcl-splitting.

The theorem says that the Chern classes are all the characteristic classes of complex bundles. Suppose that each bundle $E$ of rank $k$ over a paracompact Hausdorff space $X$ has a class $\theta(E) \in H^*(X)$, with $\theta(f^* E) = f^* \theta(E)$ for each map $f$. Let $f$ classify $E$. By part 2, $\theta(\gamma_k) = P(c_1(\gamma_k), \dots, c_k(\gamma_k))$ for a polynomial $P$. So $\theta(E) = f^* \theta(\gamma_k) = P(c_1(E), \dots, c_k(E))$ for each $E$, with the same $P$.

## The flag space

Let $n \geq 1$, and let $x_i = c_1(\ell_i)$ on $\operatorname{Fl}_n$, as in Section 5.2. Let $\mathcal{S}_n$ be the set of the staircase monomials $x_1^{a_1} \cdots x_n^{a_n}$, with $a_i \leq n - i$ for each $i$. So $a_n = 0$, and there are $n - i + 1$ choices for $a_i$. Thus $\mathcal{S}_n$ has $n \cdot (n - 1) \cdots 1 = n!$ elements. We use the same name for these monomials in the polynomial ring $\mathbb{Z}[x_1, \dots, x_n]$. @fig:chcl-staircase draws them for $n = 3$ and $n = 4$.

::: figure fig:chcl-staircase {fig=g11-chcl-staircase width=0.9}
The staircase for $n = 3$ and for $n = 4$. Column $i$ has $n - i + 1$ boxes, for the exponents $a_i = 0, \dots, n - i$. A staircase monomial marks one box in each column. The marked boxes show $x_1^2 x_2$ for $n = 3$ and $x_1 x_2^2 x_3$ for $n = 4$. There are $3 \cdot 2 \cdot 1 = 6$ and $4 \cdot 3 \cdot 2 \cdot 1 = 24$ such monomials.
:::

Step 2 of the proof of @prop:chcl-splitting built $\operatorname{Fl}_n$ as a tower. The map $(L_1, \dots, L_n) \mapsto L_1$ is a bundle over $\mathbb{C}P^{n-1}$, and its fibre over $L_1$ is the flag space of $L_1^\perp \cong \mathbb{C}^{n-1}$. This fibre is a bundle over $P(L_1^\perp) \cong \mathbb{C}P^{n-2}$ in the same way, and the tower ends with $\operatorname{Fl}_1$, a point. @fig:chcl-flag shows the tower for $n = 3$. Each stage adds one class $x_i$, with the powers $1, x_i, \dots, x_i^{n-i}$ on its fibre $\mathbb{C}P^{n-i}$. Hatcher builds the flag bundle by the same tower of projective bundles [@hatcher2017, Section 3.1, pp. 80 to 81].

::: figure fig:chcl-flag {fig=g11-chcl-flag width=0.9}
The tower for $\operatorname{Fl}_3$. A point is a list $(L_1, L_2, L_3)$ of orthogonal lines in $\mathbb{C}^3$. The first map forgets $L_2$ and $L_3$, with the fibre $\mathbb{C}P^1$ of the lines $L_2$ in the plane $L_1^\perp$. Then $L_3 = (L_1 \oplus L_2)^\perp$ is determined. The stages give the classes $1, x_1, x_1^2$ and $1, x_2$, and their products form the basis $\mathcal{S}_3$.
:::

The proof of the ring needs a second family of symmetric polynomials. For $m \geq 0$ and $i \geq 1$, let $u_m(x_1, \dots, x_i)$ be the sum of all monomials of degree $m$ in $x_1, \dots, x_i$, the *complete symmetric polynomial*. So $u_0 = 1$, and $u_m(x_1) = x_1^m$. In the ring $\mathbb{Z}[x_1, \dots, x_n][[t]]$ of formal power series in $t$, the product of the geometric series $(1 - x_j t)^{-1} = \sum_m x_j^m t^m$ for $j \leq i$ is $\sum_m u_m(x_1, \dots, x_i) \, t^m$. We multiply it by $\prod_{j=1}^n (1 - x_j t) = \sum_l (-1)^l e_l t^l$, with $e_l = e_l(x_1, \dots, x_n)$. This gives
$$ \prod_{j=i+1}^n (1 - x_j t) = \Big( \sum_{m \geq 0} u_m(x_1, \dots, x_i) \, t^m \Big) \Big( \sum_{l=0}^n (-1)^l e_l t^l \Big) . $$ {#eq:chcl-complete}
The left side has degree $n - i$ in $t$. So for each $m > n - i$ the coefficient of $t^m$ on the right is $0$:
$$ u_m(x_1, \dots, x_i) = - \sum_{l=1}^{m} (-1)^l e_l \, u_{m-l}(x_1, \dots, x_i) \qquad (m > n - i) . $$ {#eq:chcl-complete-relation}

::: lemma lem:chcl-staircase (Reduction under the staircase) {lean="none: the chapter keeps no Lean box for this basis of staircase monomials"}
Each polynomial $F \in \mathbb{Z}[x_1, \dots, x_n]$ is a sum $F = \sum_{s \in \mathcal{S}_n} p_s(e_1, \dots, e_n) \, s$, with polynomials $p_s \in \mathbb{Z}[c_1, \dots, c_n]$.
:::

::: proof
Let $M$ be the set of the sums of this form. It is closed under sums, and under products with polynomials in $e_1, \dots, e_n$. It suffices to show that each monomial lies in $M$. Fix $d \geq 0$, and suppose that all polynomials of degree less than $d$ lie in $M$. On the monomials of degree $d$ we use this order: $x^a$ comes after $x^b$ if $a_j > b_j$ at the largest index $j$ with $a_j \neq b_j$. There are finitely many monomials of degree $d$, so we may use induction along this order.

Let $x^a$ have degree $d$. If $x^a \in \mathcal{S}_n$, it lies in $M$. If not, then $a_i \geq n - i + 1$ for some $i$. Put $m = n - i + 1$ and $x^a = x^b x_i^m$. The polynomial $u_m(x_1, \dots, x_i)$ is $x_i^m$ plus a sum $r$ of monomials of degree $m$ in $x_1, \dots, x_i$ with exponents of $x_i$ less than $m$. By @eq:chcl-complete-relation,
$$ x^a = - \sum_{l=1}^m (-1)^l e_l \, x^b u_{m-l}(x_1, \dots, x_i) - x^b r . $$
The polynomials $x^b u_{m-l}$ have degree $d - l < d$, so the first sum lies in $M$. Each monomial of $x^b r$ has degree $d$, the same exponents as $x^a$ at the indices above $i$, and a smaller exponent at $i$. So it comes before $x^a$, and it lies in $M$ by induction. Hence $x^a \in M$.
:::

::: theorem thm:chcl-flag (The cohomology of the flag space) {lean="none: Mathlib has no singular cohomology and no flag spaces"}
Let $n \geq 1$, and let $e_i = e_i(x_1, \dots, x_n)$.

1. The ring map $\Psi \colon \mathbb{Z}[x_1, \dots, x_n] \to H^*(\operatorname{Fl}_n)$ with $\Psi(x_i) = c_1(\ell_i)$ is onto, and its kernel is the ideal $(e_1, \dots, e_n)$. The staircase monomials form a basis of $\mathbb{Z}[x_1, \dots, x_n] / (e_1, \dots, e_n)$ and of $H^*(\operatorname{Fl}_n)$.
2. The polynomials $p_s$ of @lem:chcl-staircase are unique. So $\mathbb{Z}[x_1, \dots, x_n]$ is a free module over its subring $\mathbb{Z}[e_1, \dots, e_n]$, with the basis $\mathcal{S}_n$.

In particular $H^*(\operatorname{Fl}_n)$ is a free abelian group of rank $n!$, and its groups of odd degree are $0$.
:::

::: proof
The plan of the proof is as follows.

1. The sum of the bundles $\ell_i$ is trivial, so $\Psi$ maps each $e_i$ to $0$.
2. By @lem:chcl-staircase, the staircase monomials span the quotient ring.
3. Their images form a basis of $H^*(\operatorname{Fl}_n)$, so the map from the quotient is an isomorphism.
4. For part 2, the flag bundle of $\gamma_n$ and @thm:chcl-grassmannian give the uniqueness.

*Step 1.* The space $\operatorname{Fl}_n$ is the flag bundle of $\mathbb{C}^n$ over a point. So @eq:chcl-split gives $\ell_1 \oplus \cdots \oplus \ell_n \cong \varepsilon^n$ over $\operatorname{Fl}_n$. The space $\operatorname{Fl}_n$ is compact and Hausdorff, so it is paracompact. By @thm:chcl-axioms, $\prod_i (1 + x_i) = c(\varepsilon^n) = 1$, and the part of degree $2i$ is $\Psi(e_i) = 0$. So $\Psi$ induces a ring map $\bar\Psi$ from $\mathbb{Z}[x] / (e_1, \dots, e_n)$ to $H^*(\operatorname{Fl}_n)$.

*Step 2.* Let $F \in \mathbb{Z}[x_1, \dots, x_n]$, and write $F = \sum_s p_s(e_1, \dots, e_n) \, s$ by @lem:chcl-staircase. The difference $p_s(e_1, \dots, e_n) - p_s(0, \dots, 0)$ lies in the ideal $(e_1, \dots, e_n)$. So modulo this ideal, $F$ is the sum of the monomials $s$ with the integer coefficients $p_s(0, \dots, 0)$.

*Step 3.* By Step 2 of the proof of @prop:chcl-splitting, with $r = 1$, $n_1 = n$ and $R = \mathbb{Z}$, the classes $\Psi(s)$ with $s \in \mathcal{S}_n$ form a basis of $H^*(\operatorname{Fl}_n)$. Let $a$ be an element of the quotient with $\bar\Psi(a) = 0$. By Step 2, $a$ is a sum of the classes of the $s$ with integer coefficients $m_s$. Then $\sum_s m_s \Psi(s) = 0$, so each $m_s$ is $0$, and $a = 0$. So $\bar\Psi$ is injective. Its image contains a basis, so it is onto. Hence the kernel of $\Psi$ is $(e_1, \dots, e_n)$, and the classes of the $s$ form a basis of the quotient.

*Step 4.* By the difference of two sums, it suffices to show: if $\sum_s p_s(e_1, \dots, e_n) \, s = 0$, then each $p_s$ is $0$. Let $q \colon \operatorname{Fl}(\gamma_n) \to \operatorname{Gr}_n(\mathbb{C}^\infty)$ be the flag bundle, let $f_i$ classify $\ell_i^*$, and let $f = (f_1, \dots, f_n)$. Let $g$ be the map above with $k = n$. The proof of part 3 of @prop:chcl-splitting shows that $q \simeq g f$. Also $f_i^* \gamma^* \cong (f_i^* \gamma)^* \cong \ell_i^{**} \cong \ell_i$, so $f^* h_i = c_1(f_i^* \gamma^*) = x_i$, the class of $\ell_i$ on $\operatorname{Fl}(\gamma_n)$.

The identity holds in each polynomial ring. In $H^*((\mathbb{C}P^\infty)^n) = \mathbb{Z}[h_1, \dots, h_n]$ it reads $\sum_s p_s(e_1(h), \dots, e_n(h)) \, s(h) = 0$. By @eq:chcl-g-elementary, $p_s(e_1(h), \dots, e_n(h)) = g^* a_s$ with $a_s = p_s(c_1(\gamma_n), \dots, c_n(\gamma_n))$. Apply $f^*$. Since $f^* g^* = q^*$, this gives
$$ \sum_{s \in \mathcal{S}_n} q^*(a_s) \, s(x_1, \dots, x_n) = 0 \quad \text{in } H^*(\operatorname{Fl}(\gamma_n)) . $$
By part 2 of @prop:chcl-splitting, the staircase monomials form a basis of $H^*(\operatorname{Fl}(\gamma_n))$ over $H^*(\operatorname{Gr}_n(\mathbb{C}^\infty))$. So each $a_s$ is $0$, and each $p_s$ is $0$ by part 2 of @thm:chcl-grassmannian. The ring $\mathbb{Z}[e_1, \dots, e_n]$ is a polynomial ring in the $e_i$, by the uniqueness in @lem:swhc-symmetric. So part 2 says that $\mathcal{S}_n$ is a basis over it.
:::

*Examples.* For $n = 2$ the relations are $x_1 + x_2 = 0$ and $x_1 x_2 = 0$, so the ring is $\mathbb{Z}[x_1] / (x_1^2)$. This is the ring of $\mathbb{C}P^1$, and $\operatorname{Fl}_2 \cong \mathbb{C}P^1$ by $(L_1, L_2) \mapsto L_1$. For $n = 3$ the basis is $1, x_1, x_2, x_1^2, x_1 x_2, x_1^2 x_2$, with the ranks $1, 2, 2, 1$ in the degrees $0, 2, 4, 6$. The relations of @eq:chcl-complete-relation are $x_3 = -x_1 - x_2$, $x_2^2 = -x_1^2 - x_1 x_2$ and $x_1^3 = 0$.

## The finite Grassmannian

Let $0 < k < n$, and write $G = \operatorname{Gr}_k(\mathbb{C}^n)$, with the tautological bundle $\gamma$ of rank $k$. Let $\gamma^\perp$ be its complement in $\varepsilon^n = G \times \mathbb{C}^n$, a bundle of rank $n - k$ by part 3 of @prop:clsp-metric. By part 2 of @thm:clsp-schubert, $G$ is a finite CW complex, so it is a base. Since $\gamma \oplus \gamma^\perp \cong \varepsilon^n$, the Whitney formula gives
$$ c(\gamma) \, c(\gamma^\perp) = 1 . $$ {#eq:chcl-complement}

Let $D = \mathbb{Z}[c_1, \dots, c_k, c'_1, \dots, c'_{n-k}]$, with $c_i$ and $c'_i$ of degree $2i$, and put $c_0 = c'_0 = 1$. Let $\mathfrak{a} \subseteq D$ be the ideal generated by the parts of degree $2m$ of $(\sum_i c_i)(\sum_j c'_j) - 1$, that is, by
$$ r_m = \sum_{i + j = m} c_i c'_j \qquad (m = 1, \dots, n) . $$
In $\mathbb{Z}[c_1, \dots, c_k]$ define $q_0 = 1$ and $q_j = - \sum_{i=1}^{\min(j, k)} c_i \, q_{j-i}$ for $j \geq 1$. So $(1 + c_1 + \cdots + c_k)(q_0 + q_1 + q_2 + \cdots) = 1$, and $q_j$ is the part of degree $2j$ of the inverse of $1 + c_1 + \cdots + c_k$.

::: proposition prop:chcl-finite-grassmannian (The cohomology of a finite Grassmannian) {lean="none: Mathlib has no singular cohomology and no Grassmannian with its tautological bundle"}
Let $0 < k < n$.

1. The ring map $\rho \colon D \to H^*(G)$ with $\rho(c_i) = c_i(\gamma)$ and $\rho(c'_j) = c_j(\gamma^\perp)$ is onto, and its kernel is $\mathfrak{a}$.
2. The ring map $\mathbb{Z}[c_1, \dots, c_k] \to H^*(G)$ with $c_i \mapsto c_i(\gamma)$ is onto, with the kernel $(q_{n-k+1}, \dots, q_n)$. Also $c_j(\gamma^\perp) = q_j(c_1(\gamma), \dots, c_k(\gamma))$ for $j \leq n - k$.
3. $H^*(G)$ is a free abelian group of rank $\binom{n}{k}$, and its groups of odd degree are $0$.
:::

::: proof
*Step 1: a basis over $D$.* Write $x' = (x_1, \dots, x_k)$ and $x'' = (x_{k+1}, \dots, x_n)$. The ring map $D \to \mathbb{Z}[x_1, \dots, x_n]$ with $c_i \mapsto e_i(x')$ and $c'_j \mapsto e_j(x'')$ maps $r_m$ to $e_m(x_1, \dots, x_n)$, since $\prod_{i \leq n} (1 + x_i) = \prod_{i \leq k} (1 + x_i) \prod_{i > k} (1 + x_i)$. Let $\mathcal{B}$ be the set of the products $s' s''$, where $s'$ is a staircase monomial in $x'$ and $s''$ is one in $x''$, that is, $s'' = x_{k+1}^{b_1} \cdots x_n^{b_{n-k}}$ with $b_j \leq n - k - j$. We claim: each polynomial $F$ is $\sum_{b \in \mathcal{B}} p_b \, b$ for exactly one family of $p_b \in D$, where $p_b$ acts by its image.

By part 2 of @thm:chcl-flag, the products $\mu(e(x')) \, s'$, with a monomial $\mu$ in $c_1, \dots, c_k$ and a staircase monomial $s'$, form a basis of the group $\mathbb{Z}[x']$. In the same way we get a basis $(\beta_\lambda)$ of $\mathbb{Z}[x'']$. The products $\alpha_\kappa \beta_\lambda$ of two such bases $(\alpha_\kappa)$ and $(\beta_\lambda)$ span $\mathbb{Z}[x]$, since the products of the monomials do. They are independent. Indeed, let $\sum_{\kappa, \lambda} n_{\kappa \lambda} \alpha_\kappa \beta_\lambda = 0$. For each monomial $m'$ in $x'$, the coefficient of $m'$ gives $\sum_\lambda (\sum_\kappa n_{\kappa \lambda} [m' \text{ in } \alpha_\kappa]) \beta_\lambda = 0$. So each $\sum_\kappa n_{\kappa \lambda} \alpha_\kappa$ has all coefficients $0$, and each $n_{\kappa \lambda}$ is $0$. The product of $\mu(e(x')) s'$ and $\mu'(e(x'')) s''$ is the image of the monomial $\mu(c) \mu'(c')$ of $D$ times $s' s''$. This proves the claim.

*Step 2: the quotient.* Let $A = \mathbb{Z}[x] / (e_1, \dots, e_n)$ and $R = D / \mathfrak{a}$. The ideal $(e_1, \dots, e_n)$ is generated by the images of the $r_m$. So by Step 1 it consists of the sums $\sum_b p_b \, b$ with all $p_b \in \mathfrak{a}$. Hence each element of $A$ is $\sum_b \bar p_b \, b$ for exactly one family of $\bar p_b \in R$. So $A$ is a free module over $R$ with the basis $\mathcal{B}$.

*Step 3: the flags over $G$.* Let $\pi \colon \operatorname{Fl}_n \to G$ be the map $\pi(L_1, \dots, L_n) = L_1 \oplus \cdots \oplus L_k$. The map $(L_1, \dots, L_n) \mapsto ((L_1, \dots, L_k), (L_{k+1}, \dots, L_n))$ is a bijection from $\operatorname{Fl}_n$ onto the fibre product $\operatorname{Fl}(\gamma, \gamma^\perp)$ over $G$. It is continuous, since the projection onto $L_1 \oplus \cdots \oplus L_k$ is the sum of the projections onto the $L_i$, and its inverse forgets the plane. The space $\operatorname{Fl}_n$ is compact, and the fibre product is Hausdorff by part 2 of @prop:chcl-splitting, so the map is a homeomorphism. It carries the bundles $\ell_{1,i}$ to $\ell_i$ and $\ell_{2,j}$ to $\ell_{k+j}$. So by parts 1 and 2 of @prop:chcl-splitting, with the base $G$,
$$ \pi^* c(\gamma) = \prod_{i \leq k} (1 + x_i) , \qquad \pi^* c(\gamma^\perp) = \prod_{i > k} (1 + x_i) , $$
and $H^*(\operatorname{Fl}_n)$ is a free module over $H^*(G)$, through $\pi^*$, with the basis $\mathcal{B}$.

*Step 4: part 1.* By @eq:chcl-complement, $\rho(r_m) = 0$, so $\rho$ induces $\bar\rho \colon R \to H^*(G)$. Let $\bar\Psi \colon A \to H^*(\operatorname{Fl}_n)$ be the isomorphism of @thm:chcl-flag. By Step 3, $\Psi$ and $\pi^* \rho$ agree on the image of each generator of $D$, so $\bar\Psi(\bar p \, b) = \pi^* \bar\rho(\bar p) \, b$ for $\bar p \in R$ and $b \in \mathcal{B}$.

Let $\bar\rho(\bar p) = 0$. Then $\bar\Psi(\bar p \cdot 1) = 0$, so $\bar p \cdot 1 = 0$ in $A$. The basis $\mathcal{B}$ contains $1$, so $\bar p = 0$ by Step 2. Thus $\bar\rho$ is injective. Let $t \in H^*(G)$. Then $\pi^* t = \bar\Psi(a)$ for some $a = \sum_b \bar p_b \, b$, so $\pi^* t \cdot 1 = \sum_b \pi^* \bar\rho(\bar p_b) \, b$. The coordinates in the basis $\mathcal{B}$ of Step 3 are unique, so $t = \bar\rho(\bar p_1)$. Thus $\bar\rho$ is onto, and it is an isomorphism.

*Part 2.* Put $c_i = 0$ for $i > k$. By the definition of the $q_j$, $\sum_{i + j = m} c_i q_j = 0$ in $\mathbb{Z}[c_1, \dots, c_k]$ for each $m \geq 1$. For $m > n - k$ this gives
$$ \sum_{i + j = m, \ j \leq n - k} c_i q_j = - \sum_{i + j = m, \ j > n - k} c_i q_j = - q_m - \sum_{i \geq 1, \ n - k < j < m} c_i q_j . $$ {#eq:chcl-q-relations}
Let $\alpha \colon D \to \mathbb{Z}[c_1, \dots, c_k] / (q_{n-k+1}, \dots, q_n)$ be the ring map with $\alpha(c_i) = c_i$ and $\alpha(c'_j) = q_j$. For $m \leq n - k$, $\alpha(r_m) = \sum_{i + j = m} c_i q_j = 0$. For $n - k < m \leq n$, $\alpha(r_m)$ is the left side of @eq:chcl-q-relations, and the right side lies in the ideal. So $\alpha$ induces a map $\bar\alpha$ on $R$.

Let $\beta \colon \mathbb{Z}[c_1, \dots, c_k] \to R$ be the map with $\beta(c_i) = c_i$. In $R$, the relations $r_m = 0$ for $m \leq n - k$ give $c'_m = - \sum_{i \geq 1} c_i c'_{m-i}$. So $c'_m = q_m$ in $R$, by induction on $m$. Then for $m > n - k$ the relation $r_m = 0$ in $R$ makes the left side of @eq:chcl-q-relations $0$. By induction on $m$, $q_m = 0$ in $R$ for $n - k < m \leq n$. So $\beta$ induces a map $\bar\beta$ on the quotient. The maps $\bar\alpha$ and $\bar\beta$ are inverse to each other, since $\bar\beta \bar\alpha(c'_j) = q_j = c'_j$ in $R$, and both fix the $c_i$. With part 1, this proves part 2, and $c_j(\gamma^\perp) = \rho(c'_j) = q_j(c(\gamma))$.

*Part 3.* By Step 2, $A$ is isomorphic to a sum of $k! \, (n - k)!$ copies of $R$. By @thm:chcl-flag, $A$ is free of rank $n!$. So $R$ is isomorphic to a subgroup of $\mathbb{Z}^{n!}$. Each such subgroup is free of finite rank, and the ranks give $n! = k! \, (n - k)! \operatorname{rank} R$. The map $\pi^*$ is injective, since $\mathcal{B}$ contains $1$, and $H^*(\operatorname{Fl}_n)$ is $0$ in odd degrees.
:::

The rank agrees with the cells. By @thm:clsp-schubert, $G$ has one cell for each set of $k$ numbers in $\{1, \dots, n\}$, and all cells have even dimension. So by @prop:coh-cellular, $H^{2m}(G)$ is free, with one generator for each cell of dimension $2m$. For $k = 1$ we get $G = \mathbb{C}P^{n-1}$, with $q_j = (-c_1)^j$. So part 2 gives $\mathbb{Z}[c_1] / (c_1^n)$, with $c_1 = c_1(\gamma) = -h$.

::: example ex:chcl-gr24 (The ring of $\operatorname{Gr}_2(\mathbb{C}^4)$) {lean="none: Mathlib has no singular cohomology and no Grassmannian with its tautological bundle"}
Let $G = \operatorname{Gr}_2(\mathbb{C}^4)$, $a = c_1(\gamma)$ and $b = c_2(\gamma)$. Then
$$ q_1 = -a , \quad q_2 = a^2 - b , \quad q_3 = -a^3 + 2 a b , \quad q_4 = a^4 - 3 a^2 b + b^2 . $$
By part 2 of @prop:chcl-finite-grassmannian, $H^*(G) = \mathbb{Z}[a, b] / (q_3, q_4)$. So $a^3 = 2 a b$. Then $a^4 = 2 a^2 b$, and $q_4 = 0$ gives $a^2 b = b^2$ and $a^4 = 2 b^2$. Also $c(\gamma^\perp) = 1 - a + (a^2 - b)$.

The cells of $G$ belong to the sets $\{1, 2\}, \{1, 3\}, \{1, 4\}, \{2, 3\}, \{2, 4\}, \{3, 4\}$, with the dimensions $0, 2, 4, 4, 6, 8$. So the ranks of $H^0, H^2, H^4, H^6, H^8$ are $1, 1, 2, 1, 1$. The monomials of each degree generate that group. In degree $4$ these are $a^2$ and $b$, two generators of a group $\mathbb{Z}^2$, so they form a basis. In degree $6$, $a^3 = 2 a b$, so $a b$ generates. In degree $8$, $a^4$ and $a^2 b$ are multiples of $b^2$, so $b^2$ generates. The basis is
$$ 1 , \quad a , \quad a^2 , \ b , \quad a b , \quad b^2 , $$
and @fig:chcl-grassmannian shows the products with $a$. The products in degree $8$ are $a^2 \cdot a^2 = 2 b^2$, $a^2 \cdot b = b^2$ and $b \cdot b = b^2$, and $a \cdot a b = b^2$. Part 3 of @prop:chcl-charts below gives $\langle b^2, [G] \rangle = 1$, since $c_2(\gamma^*) = b$ by part 3 of @prop:chcl-real. So
$$ \langle a^4, [G] \rangle = 2 , \qquad \langle a^2 b, [G] \rangle = 1 , \qquad \langle b^2, [G] \rangle = 1 . $$ {#eq:chcl-gr24-values}
The matrix of the products of $a^2$ and $b$ in degree $8$ is $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, with determinant $1$. This agrees with Poincaré duality.
:::

::: figure fig:chcl-grassmannian {fig=g11-chcl-grassmannian width=0.9}
The six basis classes of $H^*(\operatorname{Gr}_2(\mathbb{C}^4))$, by degree from left to right, with $a = c_1(\gamma)$ and $b = c_2(\gamma)$. An arrow is the product with $a$, and its label is the coefficient: $a \cdot a^2 = 2 a b$, $a \cdot b = a b$ and $a \cdot a b = b^2$. The class $b^2$ has the value $1$ on the fundamental class.
:::

## Complex charts

A smooth map $F$ between open sets of $\mathbb{C}^m$ is *holomorphic* if its derivative $dF_x$ is complex linear at each point $x$. Sums, products and compositions of holomorphic maps are holomorphic, by the chain rule. So are the polynomials in the complex coordinates, and matrix inversion, with the derivative $\dot X \mapsto - X^{-1} \dot X X^{-1}$. A *complex atlas* on a smooth manifold of dimension $2m$ is an atlas of charts with values in open sets of $\mathbb{C}^m$, with holomorphic transition maps.

A complex atlas orients the manifold. The derivative of a transition map is complex linear, so its real determinant is positive, as in Section 3.2. So the complex orientations of $\mathbb{C}^m$ in all charts agree. It also makes $TM$ a complex bundle. In a chart $\psi$ the map $(x, X) \mapsto (x, d\psi_x X)$ is a local trivialization, and its transition maps are the derivatives of the transition maps of the atlas, which are complex linear. The complex orientation of $TM$ is the orientation of $M$.

Part 1 of @prop:clsp-smooth views $G = \operatorname{Gr}_k(\mathbb{C}^n)$ as a submanifold $\mathcal{P}$ of the self-adjoint matrices $H$. Its chart at $P_0$, with the plane $Q_0$, is $\varphi \colon \mathcal{P} \cap O \to V = \operatorname{Hom}(Q_0, Q_0^\perp)$, with the inverse $j(L) = A (A^* A)^{-1} A^*$ for $A = \iota + L$. The plane of $j(L)$ is the graph of $L$. The complex vector space $V$ is $\mathbb{C}^{k(n-k)}$ by complex bases of $Q_0$ and $Q_0^\perp$.

::: proposition prop:chcl-charts (Complex charts of a Grassmannian) {lean="none: Mathlib has no Grassmannian with its tautological bundle"}
Let $0 < k < n$ and $G = \operatorname{Gr}_k(\mathbb{C}^n)$.

1. The charts $\varphi$ form a complex atlas. So $G$ is a closed manifold of dimension $2k(n-k)$, and we orient it by this atlas.
2. For $P \in G$ with the plane $Q$, and $X \in T_P G \subseteq H$, put $\Theta(P, X) = (I - P) X |_Q \colon Q \to Q^\perp$. Then $\Theta$ is an isomorphism of complex bundles $TG \to \operatorname{Hom}(\gamma, \gamma^\perp)$.
3. $\langle c_k(\gamma^*)^{n-k}, [G] \rangle = 1$.
:::

::: proof
*Part 1.* Let $\varphi'$ be a second chart, at $P'_0$ with the plane $Q'_0$. Let $L$ lie in the domain of $\varphi' \circ j$, and let $Q$ be the graph of $L$, the image of $A = \iota + L \colon Q_0 \to \mathbb{C}^n$. Since $j(L)$ lies in the domain of $\varphi'$, the map $P'_0 j(L) \iota'$ is invertible, so $P'_0$ maps $Q$ onto $Q'_0$. Then $P'_0 A \colon Q_0 \to Q'_0$ is invertible, and we claim
$$ \varphi'(j(L)) = (I - P'_0) \, A \, (P'_0 A)^{-1} . $$
Let $L'$ be the right side. For $u \in Q'_0$ put $w = A (P'_0 A)^{-1} u \in Q$. Then $P'_0 w = u$, so $w = u + L' u$. So the graph of $L'$ lies in $Q$, and both have dimension $k$, so they are equal. The proof of @prop:clsp-smooth shows that $\varphi'(j(L))$ is the map whose graph is $Q$. A graph determines its map, so the claim holds. The map $A$ is $\iota$ plus a complex linear function of $L$. By Cramer's rule, the right side is holomorphic in $L$. The space $G$ is compact by part 1 of @prop:clsp-tautological, and it has no boundary.

*Part 2.* First we compute $dj_0$. Since $A^* A = I + L^* L$, the map $t \mapsto j(t \dot L)$ is $(\iota + t \dot L)(I + t^2 \dot L^* \dot L)^{-1} (\iota^* + t \dot L^*)$. Its derivative at $t = 0$ is
$$ dj_0(\dot L) = \dot L \iota^* + \iota \dot L^* . $$
Here $\iota^*$ is the orthogonal projection onto $Q_0$, so $\iota^* u = u$ for $u \in Q_0$. Also $(I - P_0) \dot L = \dot L$ and $(I - P_0) \iota = 0$. So $\Theta(P_0, dj_0(\dot L)) = \dot L$.

Now take the chart $\varphi$ at $P_0 = P$. Then $\varphi \circ j = \mathrm{id}_V$, so $d\varphi_P \circ dj_0 = \mathrm{id}$, and $dj_0$ is an isomorphism onto $T_P G$. Hence $\Theta(P, \cdot) = d\varphi_P$ on $T_P G$. This map is complex linear for the complex structure of $TG$, and it is bijective. On the domain of $\varphi$, with $L = \varphi(P)$, the maps $u \mapsto u + L u$ from $Q_0$ and $w \mapsto w - L^* w$ from $Q_0^\perp$ are smooth frames of $\gamma$ and $\gamma^\perp$. Indeed, $\langle v + L v, w - L^* w \rangle = 0$ for $v \in Q_0$ and $w \in Q_0^\perp$. A vector $y$ of the fibre of $\gamma^\perp$ is $w - L^* w$ with $w = (I - P_0) y$. So in these frames $\Theta(P, X)$ is the map $u \mapsto (I - P_0)(I - P) X (u + L u)$, which is smooth in $(P, X)$. By @lem:vbd-fibrewise-iso, $\Theta$ is an isomorphism of bundles, and it is complex linear on each fibre.

*Part 3.* Let $E = \operatorname{Hom}(\gamma, \varepsilon^{n-k})$, with $\varepsilon^{n-k} = G \times \mathbb{C}^{n-k}$. By @prop:clsp-functors, $E \cong \gamma^* \oplus \cdots \oplus \gamma^*$, with $n - k$ summands. So $c(E) = c(\gamma^*)^{n-k}$, and the top class is $c_{k(n-k)}(E) = c_k(\gamma^*)^{n-k}$. By part 1 of @prop:chcl-real, this is the Euler class of $E$ with its complex orientation. We compute it by @thm:thsm-zeros. The rank of $E$ is $2k(n-k) = \dim G$.

Let $\mathrm{pr} \colon \mathbb{C}^n \to \mathbb{C}^{n-k}$ be the map to the last $n - k$ coordinates, and let $s(P) = \mathrm{pr}|_Q$, a section of $E$. It is $0$ exactly if $Q \subseteq \mathbb{C}^k \times 0$, that is, at the one point $P_0$ with $Q_0 = \mathbb{C}^k \times 0$. Then $Q_0^\perp = 0 \times \mathbb{C}^{n-k}$, and $\mathrm{pr}$ identifies it with $\mathbb{C}^{n-k}$. Use the chart $\varphi$ at $P_0$, and the frame $u \mapsto u + L u$ of $\gamma$. In the induced frame of $E$, the section has the value $u \mapsto \mathrm{pr}(u + L u) = L u$. So it is $\sigma(L) = L$. The bundle $E$ is smooth in these frames, and the frame is complex linear on the fibres. The derivative $d\sigma_0$ is the identity of $V$. So $ds_{P_0}$ is a complex linear isomorphism from $T_{P_0} G$ onto $E_{P_0}$. It preserves the complex orientations, so its sign is $+1$, and @eq:thsm-zeros gives the value $1$.
:::

For $k = 1$, $G$ is $\mathbb{C}P^{n-1}$. The chart at the line $\mathbb{C} \mathbf{e}_j$ maps the line through $\mathbf{e}_j + \sum_{l \neq j} z_l \mathbf{e}_l$ to $(z_l)_{l \neq j}$. These are the holomorphic charts of Section 3.6, so the orientation is the one used there. By the normalization, $c_1(\gamma^*) = h$, and part 3 reads $\langle h^{n-1}, [\mathbb{C}P^{n-1}] \rangle = 1$. So $h^{n-1}$ is the generator of $H^{2n-2}(\mathbb{C}P^{n-1})$ that is dual to the fundamental class. @prop:pdual-cpn gives the ring; part 3 fixes the sign of the top power.

For $k = 2$ and $n = 4$, part 3 is the value $\langle b^2, [G] \rangle = 1$ of @eq:chcl-gr24-values. The section $s$ has a meaning in geometry. Two general linear forms on $\mathbb{C}^4$ vanish together on one plane, and here the forms are the two last coordinates.

::: check chk:chcl-grassmannians

1. In $H^*(\operatorname{Fl}_3)$, write $x_3$, $x_2^2$ and $x_1 x_2^2$ in the basis $\mathcal{S}_3$.
2. Let $k = 1$. Show that the image of $g^*$ in @thm:chcl-grassmannian is $\mathbb{Z}[h_1]$, and that $\Phi$ is the isomorphism of @eq:chcl-cp-infinity.
3. For $G = \operatorname{Gr}_2(\mathbb{C}^4)$, compute $c(\gamma^\perp)$ and $c((\gamma^\perp)^*)$ in terms of $a$ and $b$, and check that $c_2(\gamma^\perp)^2 = b^2$.
4. For $G = \operatorname{Gr}_2(\mathbb{C}^5)$, how many generators has $H^{2m}(G)$ for $m = 0, \dots, 6$?
:::
