---
title: The splitting principle
---

A sum of line bundles $L_1 \oplus \cdots \oplus L_k$ has the total class $\prod_i (1 + w_1(L_i))$ by the Whitney formula. So its classes are the elementary symmetric polynomials in classes of degree $1$. This section shows that each bundle becomes such a sum after a pullback that loses no cohomology. Then a formula for classes needs a proof for sums of line bundles only. The order of the factors in a product of classes does not matter: by @thm:cup-commutative, $u v = (-1)^{p q} \, v u = v u$ in $H^*(X)$, since $-1 = 1$ in $\mathbb{Z}/2$.

## Products of projective spaces

Let $a_i = \mathrm{pr}_i^* a \in H^1((\mathbb{R}P^\infty)^k)$. The product $(\mathbb{R}P^\infty)^k$ is a CW complex, since each factor has countably many cells [@hatcher2002, Theorem A.6, p. 524].

::: lemma lem:swhc-rp-products (The cohomology of a product of projective spaces) {lean="none: Mathlib has no singular cohomology"}
$H^*((\mathbb{R}P^\infty)^k) = \mathbb{Z}/2[a_1, \dots, a_k]$, a polynomial ring in $k$ variables of degree $1$.
:::

::: proof
We use induction over $k$. The case $k = 1$ is @eq:swhc-rp-infinity. Let $X = (\mathbb{R}P^\infty)^{k-1}$, $Y = X \times \mathbb{R}P^\infty$ and $Z = X \times \mathbb{R}P^N$. The cells of $Y$ of dimension at most $N$ lie in the subcomplex $Z$, so $Y^N = Z^N$. By part 3 of @lem:cell-skeleta and @thm:coh-uct, the restrictions $H^i(Y) \to H^i(Y^N)$ and $H^i(Z) \to H^i(Z^N)$ are isomorphisms for $i < N$. So $H^i(Y) \to H^i(Z)$ is an isomorphism for $i < N$. By @cor:swhc-kunneth with $F = \mathbb{R}P^N$ and @thm:cup-projective, $H^*(Z)$ has the basis $\mathrm{pr}_X^*(m) \, a_k^j$, for monomials $m$ in $a_1, \dots, a_{k-1}$ and $j \leq N$. In degree $i < N$ every monomial has $j < N$. So the monomials in $a_1, \dots, a_k$ of degree $i$ form a basis of $H^i(Y)$.
:::

::: proposition prop:swhc-tensor-lines (The class of a tensor product of lines) {lean="none: Mathlib has no singular cohomology and no Stiefel-Whitney classes"}
Let $L$ and $L'$ be line bundles over a paracompact Hausdorff space $X$. Then $w_1(L \otimes L') = w_1(L) + w_1(L')$.
:::

::: proof
Let $f$ and $f'$ classify $L$ and $L'$. Then $L \otimes L' \cong (f, f')^* (\mathrm{pr}_1^* \gamma \otimes \mathrm{pr}_2^* \gamma)$ by @prop:clsp-functors, so by naturality it suffices to treat $\mathrm{pr}_1^* \gamma \otimes \mathrm{pr}_2^* \gamma$ over $(\mathbb{R}P^\infty)^2$. By @lem:swhc-rp-products its class $w_1$ is $\lambda a_1 + \mu a_2$ with $\lambda, \mu \in \mathbb{Z}/2$. Restrict to $\mathbb{R}P^\infty \times \{ \text{pt} \}$. There the bundle is $\gamma \otimes \varepsilon^1 \cong \gamma$, $a_1$ restricts to $a$ and $a_2$ to $0$. So $\lambda = 1$, and in the same way $\mu = 1$. The class $w_1(\mathrm{pr}_1^* \gamma) + w_1(\mathrm{pr}_2^* \gamma)$ is also $a_1 + a_2$.
:::

## Flags

Let $E$ be a bundle of rank $k$ over a paracompact Hausdorff space $X$, with a metric (@prop:clsp-metric). Its *flag bundle* is
$$ \operatorname{Fl}(E) = \{ (L_1, \dots, L_k) : L_i \in P(E_b) \text{ for one } b, \ L_i \perp L_j \text{ for } i \neq j \} , $$
a subspace of the product of $k$ copies of $P(E)$, with the map $q(L_1, \dots, L_k) = b$. Let $\ell_i$ be the pullback of $\ell_E$ by the $i$-th projection $\operatorname{Fl}(E) \to P(E)$, and $x_i = w_1(\ell_i)$. The space $\operatorname{Fl}(\mathbb{R}^k)$ of the bundle over a point is compact, since it is closed in $(\mathbb{R}P^{k-1})^k$.

An isometric trivialization $E_U \cong U \times \mathbb{R}^k$, by part 2 of @prop:clsp-metric, gives a homeomorphism $\operatorname{Fl}(E)_U \cong U \times \operatorname{Fl}(\mathbb{R}^k)$ by part 1 of @prop:swhc-projective-bundle. So $q$ is a fibre bundle with the compact fibre $\operatorname{Fl}(\mathbb{R}^k)$. The proof of part 2 of @prop:swhc-projective-bundle uses only this, so $\operatorname{Fl}(E)$ is paracompact and Hausdorff. The map $(v_1, \dots, v_k) \mapsto v_1 + \cdots + v_k$ from $\ell_1 \oplus \cdots \oplus \ell_k$ to $q^* E$ is continuous and an isomorphism on each fibre, since orthogonal lines span $E_b$. So it is an isomorphism, as in the proof of @lem:clsp-injections:
$$ q^* E \cong \ell_1 \oplus \cdots \oplus \ell_k . $$ {#eq:swhc-split}

::: lemma lem:swhc-flags (The cohomology of the flags) {lean="none: Mathlib has no singular cohomology"}
The monomials $x_1^{m_1} \cdots x_k^{m_k}$ with $m_i \leq k - i$ for each $i$ form a basis of $H^*(\operatorname{Fl}(\mathbb{R}^k))$.
:::

::: proof
We use induction over $k$. For $k = 1$ the space is a point and the basis is $1$. Let $k \geq 2$, and let $V = \gamma^\perp$ be the complement of the tautological bundle in $\mathbb{R}P^{k-1} \times \mathbb{R}^k$, of rank $k - 1$. The fibre of $V$ at $L_1$ is $L_1^\perp$, so $(L_1, (L_2, \dots, L_k)) \mapsto (L_1, \dots, L_k)$ is a bijection from $\operatorname{Fl}(V)$ onto $\operatorname{Fl}(\mathbb{R}^k)$. It is continuous, since the map $P(V) \to \mathbb{R}P^{k-1}$, $(L_1, [v]) \mapsto [v]$, comes from the continuous map $v \mapsto v$ on the nonzero vectors. The space $\operatorname{Fl}(V)$ is compact, since finitely many compact sets $C_j$ in trivializing open sets cover $\mathbb{R}P^{k-1}$ and each piece over $C_j$ is $C_j \times \operatorname{Fl}(\mathbb{R}^{k-1})$. So the bijection is a homeomorphism. Under it the bundles $\ell_2, \dots, \ell_k$ of $\operatorname{Fl}(\mathbb{R}^k)$ are the bundles $\ell_1, \dots, \ell_{k-1}$ of $\operatorname{Fl}(V)$, and $\ell_1$ is the pullback of $\gamma$ from $\mathbb{R}P^{k-1}$.

The fibre of $\operatorname{Fl}(V)$ at $L_1$ is $\operatorname{Fl}(L_1^\perp) \cong \operatorname{Fl}(\mathbb{R}^{k-1})$. By induction the monomials $x_2^{m_2} \cdots x_k^{m_k}$ with $m_i \leq k - i$ restrict to a basis of each fibre. The base $\mathbb{R}P^{k-1}$ is a CW complex. By @thm:swhc-leray-hirsch the cohomology of $\operatorname{Fl}(\mathbb{R}^k)$ is free over $H^*(\mathbb{R}P^{k-1}) = \mathbb{Z}/2[\alpha] / (\alpha^k)$ with this basis. The pullback of $\alpha$ is $x_1$, by naturality. So the products $x_1^{m_1} x_2^{m_2} \cdots x_k^{m_k}$ with $m_1 \leq k - 1$ form a basis.
:::

::: theorem thm:swhc-splitting (Splitting principle) {lean="none: Mathlib has no singular cohomology and no flag bundles"}
Let $E$ be a bundle of rank $k$ over a base $X$, with a metric, and let $q \colon \operatorname{Fl}(E) \to X$ be its flag bundle. Then $q^* E \cong \ell_1 \oplus \cdots \oplus \ell_k$, and $H^*(\operatorname{Fl}(E))$ is a free module over $H^*(X)$ with the basis $x_1^{m_1} \cdots x_k^{m_k}$, $m_i \leq k - i$. In particular $q^* \colon H^*(X) \to H^*(\operatorname{Fl}(E))$ is injective, and
$$ q^* w_i(E) = e_i(x_1, \dots, x_k) , $$ {#eq:swhc-split-classes}
where $e_i$ is the $i$-th elementary symmetric polynomial.
:::

::: proof
The first claim is @eq:swhc-split. The classes $x_i$ restrict to the classes $x_i$ of each fibre $\operatorname{Fl}(E_b) \cong \operatorname{Fl}(\mathbb{R}^k)$, by naturality. So @lem:swhc-flags and @thm:swhc-leray-hirsch give the basis. The basis contains $1$, so $q^*$ is injective. By @thm:swhc-axioms, $q^* w(E) = w(q^* E) = \prod_i (1 + x_i)$, and the part of degree $i$ is $e_i(x_1, \dots, x_k)$.
:::

This section does not show that $\operatorname{Fl}(E)$ is a base. It is paracompact and Hausdorff, and this is all that the classes need. The **splitting principle** is the method that this theorem gives. To prove an identity between the classes of bundles over a base, pull it back by $q$ and prove it for sums of line bundles.

## Uniqueness

::: proposition prop:swhc-unique (The properties determine the classes) {lean="none: Mathlib has no singular cohomology and no Stiefel-Whitney classes"}
Suppose that each bundle $E$ over a base $X$ has classes $w'_i(E) \in H^i(X)$ that satisfy the four parts of @thm:swhc-axioms, for bundles over bases and maps of bases. Then $w'_i(E) = w_i(E)$ for all such $E$.
:::

::: proof
Let $g \colon (\mathbb{R}P^\infty)^k \to \operatorname{Gr}_k$ classify $\mathrm{pr}_1^* \gamma \oplus \cdots \oplus \mathrm{pr}_k^* \gamma$. Both spaces are CW complexes, so they are bases.

First, $g^*$ is injective on cohomology. Let $q \colon \operatorname{Fl}(\gamma_k) \to \operatorname{Gr}_k$ be the flag bundle, and let $h_i \colon \operatorname{Fl}(\gamma_k) \to \mathbb{R}P^\infty$ classify $\ell_i$, with $h = (h_1, \dots, h_k)$. Then $g h$ classifies $\bigoplus_i h_i^* \gamma \cong q^* \gamma_k$, and $q$ classifies $q^* \gamma_k$. The space $\operatorname{Fl}(\gamma_k)$ is paracompact and Hausdorff, so $q \simeq g h$ by @thm:clsp-classification. Hence $q^* = h^* g^*$, and $q^*$ is injective by @thm:swhc-splitting.

Next, the rank property and the normalization give $w'(\mathrm{pr}_i^* \gamma) = \mathrm{pr}_i^* w'(\gamma) = 1 + a_i$. By the Whitney formula,
$$ g^* w'(\gamma_k) = \prod_i (1 + a_i) = g^* w(\gamma_k) . $$
So $w'(\gamma_k) = w(\gamma_k)$. For a bundle $E$ of rank $k$ over a base $X$, with a classifying map $f$, naturality gives $w'(E) = f^* w'(\gamma_k) = f^* w(\gamma_k) = w(E)$.
:::

## Symmetric polynomials

Let $A$ be a commutative ring with $1$. A polynomial $p \in A[t_1, \dots, t_k]$ is *symmetric* if each permutation of the variables leaves it fixed. The *elementary symmetric polynomials* are $e_i = \sum_{j_1 < \cdots < j_i} t_{j_1} \cdots t_{j_i}$, so $\prod_j (1 + t_j) = \sum_i e_i$. Order the monomials $t^\alpha = t_1^{\alpha_1} \cdots t_k^{\alpha_k}$ *lexicographically*: $t^\alpha > t^\beta$ if $\alpha_j > \beta_j$ at the first index $j$ with $\alpha_j \neq \beta_j$. This order is total, and $t^\alpha > t^\beta$ implies $t^\alpha t^\gamma > t^\beta t^\gamma$. The *leading monomial* of $p \neq 0$ is its largest monomial with a nonzero coefficient.

::: lemma lem:swhc-symmetric (Symmetric polynomials) {lean="none: Mathlib states this as MvPolynomial.esymmAlgEquiv, and the chapter keeps no Lean box"}
Each symmetric polynomial $p \in A[t_1, \dots, t_k]$ is $P(e_1, \dots, e_k)$ for exactly one polynomial $P \in A[s_1, \dots, s_k]$.
:::

::: proof
For $\beta \in \mathbb{N}^k$ put $\alpha(\beta) = (\beta_1 + \cdots + \beta_k, \ \beta_2 + \cdots + \beta_k, \ \dots, \ \beta_k)$. The leading monomial of $e_i$ is $t_1 \cdots t_i$, with coefficient $1$. Leading monomials multiply, and the product of the coefficients is $1$. So the leading monomial of $e^\beta = e_1^{\beta_1} \cdots e_k^{\beta_k}$ is $t^{\alpha(\beta)}$, with coefficient $1$.

*Existence.* A permutation keeps the degree, so each homogeneous part of $p$ is symmetric, and we may take $p$ homogeneous of degree $d$. Let $c \, t^\alpha$ be its leading term. Then $\alpha_1 \geq \alpha_2 \geq \cdots \geq \alpha_k$. Indeed, if $\alpha_j < \alpha_{j+1}$, the exchange of $t_j$ and $t_{j+1}$ gives a larger monomial with the same coefficient $c$. Put $\beta_j = \alpha_j - \alpha_{j+1}$, with $\alpha_{k+1} = 0$, so $\alpha(\beta) = \alpha$. Then $p - c \, e^\beta$ is symmetric and homogeneous of degree $d$, and it is $0$ or has a smaller leading monomial. There are finitely many monomials of degree $d$, so after finitely many steps we reach $0$. The sum of the terms $c \, e^\beta$ is $P(e_1, \dots, e_k)$.

*Uniqueness.* The map $\beta \mapsto \alpha(\beta)$ is injective, since $\beta_j = \alpha_j - \alpha_{j+1}$. Let $P = \sum c_\beta s^\beta \neq 0$, and take the $\beta$ with $c_\beta \neq 0$ for which $t^{\alpha(\beta)}$ is largest. Each other $e^{\beta'}$ in $P(e)$ has only monomials at most $t^{\alpha(\beta')} < t^{\alpha(\beta)}$. So the coefficient of $t^{\alpha(\beta)}$ in $P(e_1, \dots, e_k)$ is $c_\beta \neq 0$, and $P(e_1, \dots, e_k) \neq 0$. Two polynomials with the same value have a difference with the value $0$, so they are equal.
:::

::: proposition prop:swhc-tensor (Tensor product with a line bundle) {lean="none: Mathlib has no singular cohomology and no Stiefel-Whitney classes"}
Let $E$ be a bundle of rank $k$ and $L$ a line bundle over a paracompact Hausdorff space $X$. Then
$$ w(E \otimes L) = \sum_{i=0}^{k} w_i(E) \, (1 + w_1(L))^{k-i} . $$
:::

::: proof
As in the proof of @prop:swhc-tensor-lines, it suffices to treat the universal case over $\operatorname{Gr}_k \times \mathbb{R}P^\infty$, which is a CW complex and so a base. Let $q$ be the flag bundle of $E$ and $y = q^* w_1(L)$. Then $q^*(E \otimes L) \cong \bigoplus_i \ell_i \otimes q^* L$, and by @prop:swhc-tensor-lines
$$ q^* w(E \otimes L) = \prod_{j=1}^k ((1 + y) + x_j) = \sum_{i=0}^k e_i(x_1, \dots, x_k) \, (1 + y)^{k-i} . $$
By @eq:swhc-split-classes this is $q^*$ of the right side, and $q^*$ is injective.
:::

::: check chk:swhc-splitting

1. For $k = 2$, list the basis of $H^*(\operatorname{Fl}(\mathbb{R}^2))$ that @lem:swhc-flags gives. Which space is $\operatorname{Fl}(\mathbb{R}^2)$?
2. Write $t_1^2 + t_2^2 + t_3^2$ as a polynomial in $e_1, e_2, e_3$ over $\mathbb{Z}$.
3. Compute $w(\gamma^1_n \otimes \gamma^1_n)$ over $\mathbb{R}P^n$ in two ways.
:::
