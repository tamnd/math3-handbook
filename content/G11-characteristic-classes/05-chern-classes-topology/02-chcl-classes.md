---
title: The classes
---

The Chern classes of a complex bundle come from the same construction as the Stiefel-Whitney classes of Section 2.3. The bundle $P(E)$ of the lines in the fibres carries a class $x_E$, now of degree $2$. Its powers restrict to a basis on each fibre, and the theorem of Leray and Hirsch writes $x_E^n$ in terms of the powers below it. The coefficients are the Chern classes. This is the route of Hatcher [@hatcher2017, Section 3.1, pp. 78 to 79]. There are two changes. The coefficients are the integers, so signs matter. And the class $x_E$ must be the first class of a line bundle, so we define that class first, from the Euler class of Chapter 3.

In this chapter cohomology has integer coefficients unless the text says otherwise. All bundles are complex unless the text says otherwise. We write $\gamma_k$ for the tautological bundle over $\operatorname{Gr}_k(\mathbb{C}^\infty)$, and $\gamma = \gamma_1$ for the tautological line bundle over $\mathbb{C}P^\infty = \operatorname{Gr}_1(\mathbb{C}^\infty)$ or over any $\mathbb{C}P^m$.

## The cohomology of the infinite projective space

By @thm:clsp-schubert, $\mathbb{C}P^\infty$ is a CW complex with one cell in each even dimension, and its skeleta of the dimensions $2m$ and $2m + 1$ are $\mathbb{C}P^m$. By part 3 of @lem:cell-skeleta, the inclusion gives an isomorphism $H_i(\mathbb{C}P^m) \to H_i(\mathbb{C}P^\infty)$ for $i \leq 2m$. By @thm:coh-uct and the five lemma, the restriction $H^i(\mathbb{C}P^\infty) \to H^i(\mathbb{C}P^m)$ is an isomorphism for $i \leq 2m$. Let $h \in H^2(\mathbb{C}P^m)$ be the generator with $\langle h, [\mathbb{C}P^1] \rangle = 1$, as in Section 3.4. By @thm:cup-projective, $H^*(\mathbb{C}P^m) = \mathbb{Z}[h] / (h^{m+1})$, and the restriction to $\mathbb{C}P^{m-1}$ maps $h$ to $h$. So there is one class $h \in H^2(\mathbb{C}P^\infty)$ that restricts to $h$ on each $\mathbb{C}P^m$, and
$$ H^*(\mathbb{C}P^\infty) = \mathbb{Z}[h] . $$ {#eq:chcl-cp-infinity}

We also need other coefficients. Let $R$ be a commutative ring with $1$. The cup product of cochains has the same formula for each ring, so the map $H^*(X) \to H^*(X; R)$ of the coefficients preserves cup products. We use the same letter for a class and for its image in $H^*(X; R)$. By @prop:cell-cpn, $H_i(\mathbb{C}P^m)$ is $\mathbb{Z}$ for the even $i \leq 2m$ and $0$ for the other $i$. So by @thm:coh-uct the evaluation $H^{2j}(\mathbb{C}P^m; R) \to \operatorname{Hom}(H_{2j}(\mathbb{C}P^m), R) \cong R$ is an isomorphism, and the odd groups are $0$. The class $h^j$ generates $H^{2j}(\mathbb{C}P^m) \cong \operatorname{Hom}(H_{2j}(\mathbb{C}P^m), \mathbb{Z})$, so its value on a generator of $H_{2j}(\mathbb{C}P^m)$ is $\pm 1$. The evaluation commutes with the map of the coefficients. Hence
$$ H^*(\mathbb{C}P^m; R) \text{ is a free } R\text{-module with the basis } 1, h, \dots, h^m . $$ {#eq:chcl-cpn-ring}

## The first class of a line bundle

The space $\mathbb{C}P^\infty$ is a CW complex, and it is paracompact and Hausdorff by part 3 of @thm:clsp-schubert. So it is a base, and the Euler class $e(\gamma)$ of @def:thsm-euler is defined, with the complex orientation of Section 3.2. By part 1 of @prop:thsm-euler it restricts to the class $e(\gamma)$ of each $\mathbb{C}P^m$, which is $-h$ by @eq:thsm-gamma. The restriction is an isomorphism in degree $2$, so $e(\gamma) = -h$ in $H^2(\mathbb{C}P^\infty)$.

Let $L$ be a complex line bundle over a paracompact Hausdorff space $X$, and let $f \colon X \to \mathbb{C}P^\infty$ be a classifying map, so that $L \cong f^* \gamma$ by @thm:clsp-classification. The *first Chern class* of $L$ is
$$ c_1(L) = f^* e(\gamma) = - f^* h \in H^2(X) . $$ {#eq:chcl-first}
Two classifying maps are homotopic, so $c_1(L)$ does not depend on $f$, and isomorphic line bundles have the same class. The class has these properties.

1. *Naturality.* For a map $g \colon Y \to X$ of paracompact Hausdorff spaces, $c_1(g^* L) = g^* c_1(L)$. Indeed, $f g$ classifies $g^* L$.
2. *The Euler class.* If $X$ is a base, then $c_1(L) = e(L)$. Indeed, $L \cong f^* \gamma$ is an isomorphism of complex bundles, so it preserves the complex orientations, and $e(L) = f^* e(\gamma)$ by part 1 of @prop:thsm-euler.
3. *Other classifying data.* Let $N$ be a line bundle over a base $Y$, and let $g \colon X \to Y$ be a map with $L \cong g^* N$. Then $c_1(L) = g^* e(N)$, by the two parts above.
4. *Trivial bundles.* $c_1(\varepsilon^1) = 0$, since $\varepsilon^1$ is pulled back from a point.

The dual bundle needs an argument. Let $L$ be a complex line bundle over a base $X$. By part 1 of @prop:clsp-metric, $L$ has a Hermitian metric $\langle \cdot, \cdot \rangle$, which is complex linear in the first entry. Let $\Phi(v) = \langle \cdot, v \rangle \in L_b^*$ for $v \in L_b$. In a local trivialization that is an isometry on each fibre, by part 2 of @prop:clsp-metric, the map $\Phi$ is $(b, z) \mapsto (b, \bar z)$ in the dual frame. So $\Phi \colon L \to L^*$ is a homeomorphism that is real linear on each fibre, and it is an isomorphism of the real bundles. It is conjugate linear: $\Phi(i v) = -i \, \Phi(v)$. Let $v \neq 0$ in $L_b$. Then $v, i v$ is a positive basis of $L_b$, and $\Phi$ maps it to $\varphi, -i \varphi$ with $\varphi = \Phi(v)$. This basis of $L_b^*$ is negative for the complex orientation, since it differs from $\varphi, i \varphi$ by a matrix with the determinant $-1$. So $\Phi$ is an isomorphism from $L$ onto $L^*$ with the other orientation, and by parts 1 and 2 of @prop:thsm-euler,
$$ e(L^*) = - e(L) . $$
For the bundle $\gamma$ over $\mathbb{C}P^\infty$ this gives $e(\gamma^*) = h$. This agrees with the value $\langle e(\gamma^*), [\mathbb{C}P^1] \rangle = 1$ of Section 3.6. Now let $L$ lie over a paracompact Hausdorff space $X$, with a classifying map $f$. Then $L^* \cong f^* \gamma^*$ by @prop:clsp-functors, and by property 3,
$$ c_1(L^*) = f^* e(\gamma^*) = f^* h = - c_1(L) , \qquad c_1(\gamma^*) = h . $$ {#eq:chcl-dual-line}

## The space of lines

Let $E$ be a complex bundle of rank $n \geq 1$ over $B$, and let $E_0$ be the complement of the zero section. Let $P(E) = E_0 / \sim$, where $v \sim \lambda v$ for complex $\lambda \neq 0$, with the map $\pi \colon P(E) \to B$. A point of $P(E)$ over $b$ is a complex line $L \subseteq E_b$. Let $\ell_E = \{ (L, v) \in P(E) \times E : v \in L \}$. The three parts of @prop:swhc-projective-bundle hold for $P(E)$ with the same proofs, with $\mathbb{C}$ in place of $\mathbb{R}$. So $\pi$ is a fibre bundle with the fibre $\mathbb{C}P^{n-1}$, and $\ell_E$ is a complex line bundle over $P(E)$. If $B$ is paracompact and Hausdorff, then so is $P(E)$, and $P(g^* E) = g^* P(E)$ with $\ell_{g^* E} = \tilde{g}^* \ell_E$ for each map $g$.

Let $B$ be paracompact and Hausdorff. Put
$$ x_E = c_1(\ell_E^*) \in H^2(P(E)) . $$ {#eq:chcl-x}
By @eq:chcl-dual-line, $c_1(\ell_E) = -x_E$. For a map $g$ the dual commutes with the pullback, by @prop:clsp-functors, so $x_{g^* E} = \tilde{g}^* x_E$ by naturality. Over a point $b$, a complex linear isomorphism $E_b \cong \mathbb{C}^n$ turns $P(E_b)$ into $\mathbb{C}P^{n-1}$ and $\ell_E$ into $\gamma$. So $x_E$ restricts to $c_1(\gamma^*) = h$ on $\mathbb{C}P^{n-1}$, by naturality and @eq:chcl-dual-line. By @eq:chcl-cpn-ring, for each ring $R$ the classes
$$ 1, \ x_E, \ x_E^2, \ \dots, \ x_E^{n-1} $$
restrict to a basis of $H^*(P(E_b); R)$ for each $b$. For $n = 1$ the fibre is a point and the basis is $1$.

## The definition

The space $\operatorname{Gr}_n(\mathbb{C}^\infty)$ is a CW complex, and it is paracompact and Hausdorff, by @thm:clsp-schubert. So it is a base. Apply @thm:swhc-leray-hirsch to $\pi \colon P(\gamma_n) \to \operatorname{Gr}_n(\mathbb{C}^\infty)$ with $R = \mathbb{Z}$ and the classes $1, x, \dots, x^{n-1}$, where $x = x_{\gamma_n}$. The class $-x^n$ has degree $2n$. So there are unique classes $c_i(\gamma_n) \in H^{2i}(\operatorname{Gr}_n(\mathbb{C}^\infty))$ with
$$ x^n + \pi^* c_1(\gamma_n) \, x^{n-1} + \cdots + \pi^* c_{n-1}(\gamma_n) \, x + \pi^* c_n(\gamma_n) = 0 . $$ {#eq:chcl-relation}
Only even degrees occur, so the order of the factors in each product does not matter, by @thm:cup-commutative.

::: definition def:chcl-classes (Chern classes) {lean="none: Mathlib has no singular cohomology and no Grassmannian with its tautological bundle"}
Let $E$ be a complex bundle of rank $n$ over a paracompact Hausdorff space $X$, and let $f \colon X \to \operatorname{Gr}_n(\mathbb{C}^\infty)$ be a classifying map. The $i$-th **Chern class** of $E$ is $c_i(E) = f^* c_i(\gamma_n) \in H^{2i}(X)$ for $1 \leq i \leq n$. Put $c_0(E) = 1$ and $c_i(E) = 0$ for $i > n$. The *total Chern class* is $c(E) = 1 + c_1(E) + \cdots + c_n(E)$. For $n = 0$ it is $c(E) = 1$.
:::

The classes are well defined, since two classifying maps are homotopic by @thm:clsp-classification, and isomorphic bundles have the same classes. If the rank changes from one open and closed part of $X$ to another, we take the classes on each part, as after @def:swhc-classes. The total class is a unit in the ring $\prod_i H^{2i}(X)$, since $1 + c$ with $c$ of positive degree has the inverse $1 - c + c^2 - \cdots$, and each degree of this sum has finitely many terms.

The relation holds for each bundle. Let $E$ have rank $n \geq 1$ over a paracompact Hausdorff space $X$. Then
$$ x_E^n + \pi^* c_1(E) \, x_E^{n-1} + \cdots + \pi^* c_n(E) = 0 \quad \text{in } H^{2n}(P(E)) , $$ {#eq:chcl-relation-general}
and if $X$ is a base, then $c_1(E), \dots, c_n(E)$ are the only classes with this property. The proof is the proof of @prop:swhc-relation. We may take $E = f^* \gamma_n$, and we apply $\tilde{f}^*$ to @eq:chcl-relation, with $\tilde{f}^* x = x_E$ and $\tilde{f}^* \pi^* = \pi^* f^*$. Over a base, the uniqueness in @thm:swhc-leray-hirsch gives the last claim.

*Rank one.* Let $L$ be a line bundle over $X$. Then $\pi \colon P(L) \to X$ is a homeomorphism, and under it $\ell_L$ is $L$. So $x_L = c_1(L^*)$, where $c_1$ is the class of @eq:chcl-first, and @eq:chcl-relation-general reads $c_1(L^*) + c_1(L) = 0$ with the new class $c_1(L)$ of @def:chcl-classes. By @eq:chcl-dual-line the class of @eq:chcl-first satisfies the same equation. Over $\mathbb{C}P^\infty$ the solution is unique, so the two definitions agree on $\gamma$, and then on each $L$ by naturality. The sign convention of $x_E$ was chosen for this agreement.

## The four properties

::: theorem thm:chcl-axioms (Properties of the Chern classes) {lean="none: Mathlib has no singular cohomology and no Chern classes"}
Let $E$ and $F$ be complex bundles over a paracompact Hausdorff space $X$.

1. *Rank.* $c_0(E) = 1$, and $c_i(E) = 0$ for $i > \operatorname{rank} E$.
2. *Naturality.* $c_i(g^* E) = g^* c_i(E)$ for each map $g \colon Y \to X$ of paracompact Hausdorff spaces, and isomorphic bundles have the same classes.
3. *Whitney formula.* $c(E \oplus F) = c(E) \, c(F)$, that is, $c_m(E \oplus F) = \sum_{i + j = m} c_i(E) \, c_j(F)$.
4. *Normalization.* $c_1(\gamma^*) = h$ for the tautological line bundle $\gamma$ over $\mathbb{C}P^\infty$. Equivalently, $c_1(\gamma) = -h$.
:::

::: proof
*Part 1* is the definition. *Part 2.* If $f$ classifies $E$, then $f g$ classifies $g^* E$, so $c_i(g^* E) = g^* f^* c_i(\gamma_n)$. *Part 4* is @eq:chcl-dual-line, with the rank one case above.

*Part 3.* The plan of the proof is as follows.

1. We reduce to a product of two Grassmannians, which is a base.
2. We split $P(E \oplus F)$ into two open sets, one that deforms onto $P(E)$ and one that deforms onto $P(F)$.
3. The relation of $E$ comes from the first set and the relation of $F$ from the second, so their product is $0$.
4. The product is a relation for $E \oplus F$, and uniqueness in Leray-Hirsch gives the formula.

*Step 1.* Let $k$ and $l$ be the ranks. If $l = 0$, then $c(F) = 1$ and $E \oplus F \cong E$, so the formula holds, and the case $k = 0$ is the same. So let $k, l \geq 1$. Let $f$ and $g$ classify $E$ and $F$. Over $W = \operatorname{Gr}_k(\mathbb{C}^\infty) \times \operatorname{Gr}_l(\mathbb{C}^\infty)$ let $E_u = \mathrm{pr}_1^* \gamma_k$ and $F_u = \mathrm{pr}_2^* \gamma_l$. Then $E \oplus F \cong (f, g)^* (E_u \oplus F_u)$ by @prop:clsp-functors. By part 2 it suffices to prove the formula for $E_u$ and $F_u$ over $W$. The Grassmannians have countably many cells, so $W$ is a CW complex [@hatcher2002, Theorem A.6, p. 524], and it is a base.

*Step 2.* Let $E$ and $F$ lie over a base $W$, let $G = E \oplus F$ and $P = P(G)$, with $x = x_G$. The sets $P(E)$ and $P(F)$ of the lines in $E$ and in $F$ are closed in $P$. Let $U_1 = P \setminus P(F)$ and $U_2 = P \setminus P(E)$. No line lies in both $E$ and $F$, since $E_b \cap F_b = 0$. So $U_1 \cup U_2 = P$. The map $([e, f], t) \mapsto [e, (1 - t) f]$ is defined on $U_1 \times I$, since $e \neq 0$ there. It is continuous by @lem:htpy-quotient-product, and it deforms $U_1$ onto $P(E)$ inside $U_1$. In the same way $U_2$ deforms onto $P(F)$.

*Step 3.* Let
$$ \omega_E = x^k + \sum_{i \geq 1} \pi^* c_i(E) \, x^{k-i} , \qquad \omega_F = x^l + \sum_{j \geq 1} \pi^* c_j(F) \, x^{l-j} . $$
On $P(E)$ the bundle $\ell_G$ restricts to $\ell_E$, so $\ell_G^*$ restricts to $\ell_E^*$, and $x$ restricts to $x_E$ by naturality. So $\omega_E$ restricts to $0$ on $P(E)$, by @eq:chcl-relation-general. The inclusion $P(E) \to U_1$ is a homotopy equivalence, so $\omega_E$ restricts to $0$ on $U_1$. By the exact sequence of the pair $(P, U_1)$, it comes from a class $\bar\omega_1 \in H^{2k}(P, U_1)$. In the same way $\omega_F$ comes from a class $\bar\omega_2 \in H^{2l}(P, U_2)$. The relative product $\bar\omega_1 \cup \bar\omega_2$ of @eq:cup-relative lies in $H^{2k+2l}(P, U_1 \cup U_2) = H^{2k+2l}(P, P) = 0$, and it maps to $\omega_E \cup \omega_F$.

*Step 4.* All classes have even degrees, so they commute, and
$$ 0 = \omega_E \, \omega_F = x^{k+l} + \sum_{m \geq 1} \pi^* \Big( \sum_{i + j = m} c_i(E) \, c_j(F) \Big) \, x^{k+l-m} . $$
This is a relation of the form @eq:chcl-relation-general for $G$, which has the rank $k + l$. By uniqueness over the base $W$, its coefficients are the classes $c_m(G)$.
:::

The trivial bundle $\varepsilon^n$ is pulled back from a point, so $c(\varepsilon^n) = 1$ and $c(E \oplus \varepsilon^n) = c(E)$. So stably isomorphic bundles have the same total Chern class. Hatcher states the four properties as the axioms of the Chern classes [@hatcher2017, Theorem 3.2, p. 78], and he proves the Whitney formula with the same two open sets [@hatcher2017, Section 3.1, pp. 79 to 80]. He takes the class of the line $\ell_E$ itself in place of $x_E$, so his relation has alternating signs [@hatcher2017, Section 3.1, p. 81]. The last part of this section explains the signs.

::: example ex:chcl-gamma-sum (A bundle with the first class zero) {lean="none: Mathlib has no Chern classes"}
Over $\mathbb{C}P^2$ let $E = \gamma \oplus \gamma^*$, of rank $2$. By naturality, $c_1(\gamma) = -h$ and $c_1(\gamma^*) = h$ in $H^2(\mathbb{C}P^2)$. By the Whitney formula,
$$ c(E) = (1 - h)(1 + h) = 1 - h^2 . $$
So $c_1(E) = 0$, but $c_2(E) = -h^2 \neq 0$ in $H^4(\mathbb{C}P^2) \cong \mathbb{Z}$. Hence $E$ is not trivial, and it is not stably trivial. Over $\mathbb{C}P^1$ the same bundle has $c(E) = 1$, since $h^2 = 0$ there.
:::

## The signs of the roots

Let $E = L_1 \oplus \cdots \oplus L_n$ be a sum of line bundles, with $y_i = c_1(L_i)$. By the Whitney formula, $c(E) = \prod_i (1 + y_i)$, so $c_i(E) = e_i(y_1, \dots, y_n)$, where $e_i$ is the $i$-th elementary symmetric polynomial. So the polynomial of @eq:chcl-relation-general is
$$ t^n + c_1(E) \, t^{n-1} + \cdots + c_n(E) = \prod_{i=1}^n (t + y_i) . $$
The classes $y_i$ are the roots of $\sum_i c_i(E) \, s^i = \prod_i (1 + y_i s)$, and the class $x_E$ satisfies $\prod_i (x_E + y_i) = 0$. This is the reason for the dual in @eq:chcl-x. The line $\ell_E$ has the class $c_1(\ell_E) = -x_E$. If we put $x = c_1(\ell_E)$ instead, the relation becomes $x^n - c_1(E) x^{n-1} + c_2(E) x^{n-2} - \cdots = 0$, with alternating signs. This is the form of Hatcher [@hatcher2017, Section 3.1, p. 81]. Section 5.6 proves $\prod_i (x_E + y_i) = 0$ in another way, from a section of $\ell_E^* \otimes \pi^* E$ without zeros.

## The splitting principle

Let $E$ be a complex bundle of rank $n$ over a paracompact Hausdorff space $X$, with a Hermitian metric. Its *flag bundle* $\operatorname{Fl}(E)$ is the space of the lists $(L_1, \dots, L_n)$ of pairwise orthogonal complex lines in one fibre $E_b$, with the map $q(L_1, \dots, L_n) = b$. It is defined as in Section 2.4, with complex lines. Let $\ell_i$ be the pullback of $\ell_E$ by the $i$-th projection $\operatorname{Fl}(E) \to P(E)$, and let $x_i = c_1(\ell_i)$. We write $\operatorname{Fl}_n = \operatorname{Fl}(\mathbb{C}^n)$ for the flags of $\mathbb{C}^n$, a compact space, and $\operatorname{Fl}_0$ is a point. The arguments of Section 2.4 hold over $\mathbb{C}$ with the same words. So $q$ is a fibre bundle with the fibre $\operatorname{Fl}_n$, the space $\operatorname{Fl}(E)$ is paracompact and Hausdorff, and the sum map is an isomorphism
$$ q^* E \cong \ell_1 \oplus \cdots \oplus \ell_n . $$ {#eq:chcl-split}

An identity between the classes of two bundles $E$ and $F$ needs one space on which both split. This section does not show that $\operatorname{Fl}(E)$ is a base, so we cannot apply Leray-Hirsch to $\operatorname{Fl}(q^* F) \to \operatorname{Fl}(E)$. Instead we take the flags of all bundles at once. Let $E_1, \dots, E_r$ be bundles over $X$ with Hermitian metrics, of ranks $n_1, \dots, n_r$. Their *fibre product* is
$$ \operatorname{Fl}(E_1, \dots, E_r) = \{ (\phi_1, \dots, \phi_r) \in \operatorname{Fl}(E_1) \times \cdots \times \operatorname{Fl}(E_r) : q(\phi_1) = \cdots = q(\phi_r) \} , $$
with the common map $q$ to $X$. Let $\ell_{s,i}$ be the pullback of the bundle $\ell_i$ of $\operatorname{Fl}(E_s)$, and let $x_{s,i} = c_1(\ell_{s,i})$. A *staircase monomial* for $E_s$ is a monomial $x_{s,1}^{a_1} \cdots x_{s,n_s}^{a_{n_s}}$ with $a_i \leq n_s - i$ for each $i$.

::: proposition prop:chcl-splitting (Splitting principle) {lean="none: Mathlib has no singular cohomology and no flag bundles"}
Let $E_1, \dots, E_r$ be complex bundles over a base $X$, with Hermitian metrics, and let $q \colon F \to X$ be their fibre product of flags. Let $R$ be a commutative ring with $1$.

1. $q^* E_s \cong \ell_{s,1} \oplus \cdots \oplus \ell_{s,n_s}$, and $q^* c_i(E_s) = e_i(x_{s,1}, \dots, x_{s,n_s})$ for each $s$ and $i$.
2. $H^*(F; R)$ is a free module over $H^*(X; R)$, with the basis of the products $m_1 m_2 \cdots m_r$, where each $m_s$ is a staircase monomial for $E_s$. In particular $q^* \colon H^*(X; R) \to H^*(F; R)$ is injective.
3. *Uniqueness.* Suppose that each complex bundle $E$ over a base has classes $c'_i(E) \in H^{2i}$ of the base that satisfy the four parts of @thm:chcl-axioms, for bundles over bases and maps of bases. Then $c'_i(E) = c_i(E)$ for all such $E$.
:::

::: proof
*Step 1: products of projective spaces.* Let $Y = \mathbb{C}P^{a_1} \times \cdots \times \mathbb{C}P^{a_r}$, with $\mathbb{C}P^0$ a point, and let $h_s$ be the pullback of $h$ from the $s$-th factor. We claim that the monomials $h_1^{j_1} \cdots h_r^{j_r}$ with $j_s \leq a_s$ form a basis of $H^*(Y; R)$. A finite product of finite CW complexes is a finite CW complex [@hatcher2002, Theorem A.6, p. 524], so $Y$ is a base. For $r = 1$ the claim is @eq:chcl-cpn-ring. For $r \geq 2$ apply @cor:swhc-kunneth to $Y = Y' \times \mathbb{C}P^{a_r}$, where the base $Y'$ is the product of the first $r - 1$ factors, with the basis $1, \dots, h^{a_r}$ of the last factor. With the claim for $Y'$, this gives the claim for $Y$.

*Step 2: products of flag spaces.* We claim that the products $m_1 \cdots m_r$ of staircase monomials form a basis of $H^*(\operatorname{Fl}_{n_1} \times \cdots \times \operatorname{Fl}_{n_r}; R)$, where $x_{s,i}$ is $c_1$ of the pullback of $\ell_i$ from the $s$-th factor. We use induction over $N = n_1 + \cdots + n_r$. We may drop the factors with $n_s = 0$, which are points. If all $n_s$ are $1$, the space is a point, and the basis is $1$. In general, let $V_s = \gamma^\perp$ be the complement of $\gamma$ in $\mathbb{C}P^{n_s - 1} \times \mathbb{C}^{n_s}$, of rank $n_s - 1$. As in the proof of @lem:swhc-flags, the map $(L_1, (L_2, \dots, L_{n_s})) \mapsto (L_1, \dots, L_{n_s})$ is a homeomorphism from $\operatorname{Fl}(V_s)$ onto $\operatorname{Fl}_{n_s}$. It maps the bundles $\ell_1, \dots, \ell_{n_s - 1}$ of $\operatorname{Fl}(V_s)$ to the bundles $\ell_2, \dots, \ell_{n_s}$ of $\operatorname{Fl}_{n_s}$, and $\ell_1$ of $\operatorname{Fl}_{n_s}$ is the pullback of $\gamma$.

So the space is a fibre bundle over $Y = \prod_s \mathbb{C}P^{n_s - 1}$, the product of the maps $\operatorname{Fl}(V_s) \to \mathbb{C}P^{n_s - 1}$. Its fibre at $(L_{1,1}, \dots, L_{r,1})$ is $\prod_s \operatorname{Fl}(L_{s,1}^\perp) \cong \prod_s \operatorname{Fl}_{n_s - 1}$, with the sum $N - r < N$. On this fibre the classes $x_{s,i}$ with $i \geq 2$ are the classes $x_{s,i-1}$ of $\operatorname{Fl}_{n_s - 1}$, and the bound $a_i \leq n_s - i$ is the bound $a_{i-1} \leq (n_s - 1) - (i - 1)$ there. By induction, the products of the monomials in the $x_{s,i}$ with $i \geq 2$ and these bounds restrict to a basis of each fibre. The base $Y$ is a base by Step 1. By @thm:swhc-leray-hirsch, the cohomology is a free module over $H^*(Y; R)$ with this basis. The class $x_{s,1}$ is the pullback of $c_1(\gamma) = -h_s$, by naturality. So by Step 1 the products $x_{1,1}^{j_1} \cdots x_{r,1}^{j_r}$ with $j_s \leq n_s - 1$ give a basis of $H^*(Y; R)$, up to signs. The products of the two bases form the basis of the claim.

*Part 2.* Take isometric trivializations of all $E_s$ over one open set $U$, by part 2 of @prop:clsp-metric. They give a homeomorphism $F_U \cong U \times \prod_s \operatorname{Fl}_{n_s}$, as in Section 2.4. So $q$ is a fibre bundle with the fibre $\prod_s \operatorname{Fl}_{n_s}$. The fibre is compact, so the proof of part 2 of @prop:swhc-projective-bundle shows that $F$ is paracompact and Hausdorff. On the fibre over $b$, each $\ell_{s,i}$ restricts to the bundle $\ell_i$ of the $s$-th factor, so $x_{s,i}$ restricts to the class of Step 2, by naturality. The base $X$ is a base. By Step 2 and @thm:swhc-leray-hirsch, $H^*(F; R)$ is free over $H^*(X; R)$ with the given basis. The basis contains $1$, so $q^*$ is injective.

*Part 1.* The isomorphism is @eq:chcl-split, pulled back to $F$. By @thm:chcl-axioms, $q^* c(E_s) = c(q^* E_s) = \prod_i (1 + x_{s,i})$, and the part of degree $2i$ is $e_i(x_{s,1}, \dots, x_{s,n_s})$.

*Part 3.* Let $\mathrm{pr}_i \colon (\mathbb{C}P^\infty)^k \to \mathbb{C}P^\infty$ be the projections, and let $g \colon (\mathbb{C}P^\infty)^k \to \operatorname{Gr}_k(\mathbb{C}^\infty)$ classify $\mathrm{pr}_1^* \gamma^* \oplus \cdots \oplus \mathrm{pr}_k^* \gamma^*$. The product has countably many cells, so it is a CW complex [@hatcher2002, Theorem A.6, p. 524], and it is a base.

First, $g^*$ is injective. Let $q \colon \operatorname{Fl}(\gamma_k) \to \operatorname{Gr}_k(\mathbb{C}^\infty)$ be the flag bundle, for the metric of $\mathbb{C}^\infty$. Let $f_i \colon \operatorname{Fl}(\gamma_k) \to \mathbb{C}P^\infty$ classify $\ell_i^*$, and let $f = (f_1, \dots, f_k)$. Then $f_i^* \gamma^* \cong \ell_i^{**} \cong \ell_i$ by @prop:clsp-functors. So $g f$ classifies $\bigoplus_i \ell_i \cong q^* \gamma_k$, and $q$ also classifies $q^* \gamma_k$. The space $\operatorname{Fl}(\gamma_k)$ is paracompact and Hausdorff, so $q \simeq g f$ by @thm:clsp-classification. Hence $q^* = f^* g^*$, and $q^*$ is injective by part 2 with $r = 1$ and $R = \mathbb{Z}$.

Next, the rank property and the normalization give $c'(\mathrm{pr}_i^* \gamma^*) = \mathrm{pr}_i^* c'(\gamma^*) = 1 + h_i$, where $h_i = \mathrm{pr}_i^* h$. The same holds for $c$. By the Whitney formula,
$$ g^* c'(\gamma_k) = \prod_{i=1}^k (1 + h_i) = g^* c(\gamma_k) . $$
So $c'(\gamma_k) = c(\gamma_k)$. For a bundle $E$ of rank $k$ over a base, with a classifying map $f_E$, naturality gives $c'(E) = f_E^* c'(\gamma_k) = f_E^* c(\gamma_k) = c(E)$.
:::

The *splitting principle* is the method
 that this proposition gives. To prove an identity between the Chern classes of bundles $E_1, \dots, E_r$ over a base, pull it back to their fibre product of flags. There each bundle is a sum of line bundles, and $q^*$ loses nothing. Hatcher proves the splitting principle for one bundle in the same way [@hatcher2017, Proposition 3.3, pp. 80 to 81]. Step 2 of the proof with $r = 1$ gives a basis of $H^*(\operatorname{Fl}_n)$, and Section 5.4 finds the ring. For identities of bundles over a paracompact Hausdorff space that is not a base, we prove the identity in the universal case, over a product of Grassmannians, and then pull it back. The proof of @prop:swhc-tensor uses this method.

::: check chk:chcl-classes

1. Let $L$ be a line bundle and $F$ a bundle of rank $2$ over $X$. Write $c_1$, $c_2$ and $c_3$ of $L \oplus F$ in terms of the classes of $L$ and $F$.
2. Over $\mathbb{C}P^2$, compute $c(\gamma^* \oplus \gamma^* \oplus \gamma^*)$ and $c(\gamma \oplus \gamma \oplus \gamma^*)$.
3. Why is the relation of a line bundle $L$ the equation $c_1(L^*) + c_1(L) = 0$, and why does this need the dual in @eq:chcl-x?
4. For $r = 2$ and $n_1 = n_2 = 2$, list the basis of Step 2 of the proof of @prop:chcl-splitting.
:::
