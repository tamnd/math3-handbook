---
title: Line bundles, and the real form
---

For real line bundles, @prop:swhc-line-bundles says that $w_1$ classifies them. The complex analogue is that $c_1$ classifies the complex line bundles, with values in $H^2(X; \mathbb{Z})$. This section proves it with cells, in the style of Chapter 4: we build sections and maps one skeleton at a time. Then we compare the Chern classes of $E$ with the Euler class and the Stiefel-Whitney classes of the real bundle $E_{\mathbb{R}}$, and we compute the classes of the conjugate bundle.

## Products of projective spaces

Let $\mathrm{pr}_i \colon (\mathbb{C}P^\infty)^k \to \mathbb{C}P^\infty$ be the projections, and put $h_i = \mathrm{pr}_i^* h$. The product has countably many cells, so it is a CW complex [@hatcher2002, Theorem A.6, p. 524], and it is a base by @prop:clsp-cw-paracompact. Then
$$ H^*((\mathbb{C}P^\infty)^k) = \mathbb{Z}[h_1, \dots, h_k] , $$ {#eq:chcl-cp-products}
a polynomial ring in $k$ variables of degree $2$. The proof of @lem:swhc-rp-products holds with $\mathbb{Z}$ in place of $\mathbb{Z}/2$. Take $Z = X \times \mathbb{C}P^N$ in place of $X \times \mathbb{R}P^N$, where $X = (\mathbb{C}P^\infty)^{k-1}$. The cells of $X \times \mathbb{C}P^\infty$ of dimension at most $2N + 1$ lie in $Z$. By part 3 of @lem:cell-skeleta, @thm:coh-uct and the five lemma, the restriction $H^i(X \times \mathbb{C}P^\infty) \to H^i(Z)$ is an isomorphism for $i < 2N$. Then @cor:swhc-kunneth and @eq:chcl-cpn-ring give the basis of the monomials in degrees $i < 2N$.

## The group of line bundles

::: theorem thm:chcl-line-bundles (Line bundles are classified by $c_1$) {lean="none: Mathlib has no singular cohomology and no Chern classes"}
Let $X$ be a base. Then $L \mapsto c_1(L)$ is a bijection from the complex line bundles over $X$, up to isomorphism, onto $H^2(X)$. For line bundles $L$ and $L'$ over a paracompact Hausdorff space,
$$ c_1(L \otimes L') = c_1(L) + c_1(L') . $$ {#eq:chcl-tensor-lines}
So $\otimes$ makes the classes of complex line bundles over $X$ a group, isomorphic to $H^2(X)$, and $L^*$ is the inverse of $L$.
:::

The plan of the proof is as follows.

1. The formula @eq:chcl-tensor-lines holds over $(\mathbb{C}P^\infty)^2$, and so everywhere.
2. Over a CW complex, $c_1(L) = 0$ gives a section without zeros, first over the $2$-skeleton by @thm:thsm-obstruction and then over each cell. So $c_1$ is injective.
3. Over a CW complex, a map to $\mathbb{C}P^1$ on the $2$-skeleton realizes each class, and it extends over the higher cells. So $c_1$ is onto.
4. A homotopy equivalence gives the case of a base.

::: proof
*Step 1.* Let $T = \mathrm{pr}_1^* \gamma \otimes \mathrm{pr}_2^* \gamma$ over $(\mathbb{C}P^\infty)^2$. By @eq:chcl-cp-products, $c_1(T) = \lambda h_1 + \mu h_2$ with integers $\lambda$ and $\mu$. Restrict to $\mathbb{C}P^\infty \times \{ \mathrm{pt} \}$. There $T$ is $\gamma \otimes \varepsilon^1 \cong \gamma$, the class $h_1$ restricts to $h$ and $h_2$ to $0$. So $\lambda h = c_1(\gamma) = -h$, and $\lambda = -1$. In the same way $\mu = -1$. So $c_1(T) = -h_1 - h_2 = c_1(\mathrm{pr}_1^* \gamma) + c_1(\mathrm{pr}_2^* \gamma)$. For line bundles $L$ and $L'$ over a paracompact Hausdorff space, with classifying maps $f$ and $f'$, we have $L \otimes L' \cong (f, f')^* T$ by @prop:clsp-functors. Naturality gives @eq:chcl-tensor-lines. The bundle $L \otimes L^* \cong \operatorname{Hom}(L, L)$ has the section $x \mapsto \mathrm{id}$ without zeros. A line bundle with such a section $s$ is trivial, by the map $(x, z) \mapsto z \, s(x)$. So $c_1(L) + c_1(L^*) = 0$, as in @eq:chcl-dual-line.

*Step 2.* Let $X$ be a CW complex, and let $L$ be a line bundle over $X$ with $c_1(L) = 0$. Give $L$ a Hermitian metric by @prop:clsp-metric. The real bundle $L_{\mathbb{R}}$ has rank $2$ and the complex orientation, and $e(L_{\mathbb{R}}) = c_1(L) = 0$. The restriction to $X^2$ has the Euler class $0$ by naturality. So by @thm:thsm-obstruction, $L$ has a section without zeros over $X^2$. Divide it by its norm to get a unit section $s_2$.

Let $m \geq 3$, and let $s_{m-1}$ be a unit section over $X^{m-1}$. For an $m$-cell $\alpha$, take the trivialization $h_\alpha$ of Chapter 4 as a complex trivialization $\Phi_\alpha^* L \cong D^m \times \mathbb{C}$ that is an isometry on each fibre. This is possible, since the bundle over the disc is trivial, and a unit section of it gives such a map. The coordinate map is $f_\alpha \colon S^{m-1} \to S^1 \subseteq \mathbb{C}$. The sphere $S^{m-1}$ is path-connected and locally path-connected, and it is simply connected by @cor:cell-spheres-homotopy. So by @thm:covr-lifting-criterion, $f_\alpha$ lifts through the covering map $\mathbb{R} \to S^1$, $t \mapsto e^{i t}$. This gives a map $\theta \colon S^{m-1} \to \mathbb{R}$ with $f_\alpha = e^{i \theta}$. Put
$$ g_\alpha(t x) = e^{i t \theta(x)} , \qquad x \in S^{m-1} , \ t \in [0, 1] . $$
At $t = 0$ the value is $1$ for each $x$. The map $(x, t) \mapsto t x$ from $S^{m-1} \times [0, 1]$ onto $D^m$ is closed, since its domain is compact and $D^m$ is Hausdorff. So it is a quotient map, and $g_\alpha$ is continuous. It agrees with $f_\alpha$ on $S^{m-1}$, and it has values in $S^1$. The statement and the proof of @lem:thsm-cells do not use the bound on the dimension of $X$ that Chapter 4 assumes. So the lemma gives a unit section $s_m$ over $X^m$ that extends $s_{m-1}$.

The sections $s_m$ fit together to a unit section $s$ over $X$, and $s$ is continuous by part 3 of @lem:cw-topology, since $s \Phi_\alpha = s_m \Phi_\alpha$ for each $m$-cell. Then $(x, z) \mapsto z \, s(x)$ is an isomorphism $\varepsilon^1 \to L$, with the continuous inverse $v \mapsto (p(v), \langle v, s(p(v)) \rangle)$. So $L$ is trivial.

Now let $c_1(L) = c_1(L')$. By Step 1 and @prop:clsp-functors, $\operatorname{Hom}(L, L') \cong L^* \otimes L'$ has the class $c_1(L') - c_1(L) = 0$. So it has a section $A$ without zeros, and $v \mapsto A(p(v)) \, v$ is an isomorphism $L \to L'$.

*Step 3, the maps $\psi_n$.* Let $p = [1 : 0] \in \mathbb{C}P^1$. For $n \geq 1$ let $\psi_n[z_0 : z_1] = [z_0^n : z_1^n]$. It is well defined and continuous, and $\psi_n(p) = p$. At a line $L = \mathbb{C} v$, the map $v \mapsto (v_0^n, v_1^n)$ is homogeneous of degree $n$, so $v^{\otimes n} \mapsto (v_0^n, v_1^n)$ is a linear isomorphism $L^{\otimes n} \to \psi_n(L)$. In the charts with $v = (1, z)$ and $v = (z, 1)$, this map is $1$ in the frames $v^{\otimes n}$ and $(v_0^n, v_1^n)$. So $\psi_n^* \gamma \cong \gamma^{\otimes n}$. By Step 1, $c_1(\psi_n^* \gamma) = n \, c_1(\gamma)$, so $\psi_n^* h = n h$. Let $\kappa[z_0 : z_1] = [\bar z_0 : \bar z_1]$, with $\kappa(p) = p$. The fibre of $\kappa^* \gamma$ at $L$ is the line $\bar L$, and $v \mapsto \bar v$ is a complex linear isomorphism from the conjugate bundle $\bar \gamma$ onto $\kappa^* \gamma$. The map $v \mapsto \langle \cdot, v \rangle$ is a complex linear isomorphism $\bar \gamma \to \gamma^*$. So $\kappa^* \gamma \cong \gamma^*$, and $\kappa^* (-h) = h$ by @eq:chcl-dual-line. For $n < 0$ put $\psi_n = \kappa \psi_{-n}$, and let $\psi_0$ be the constant map with the value $p$. Then $\psi_n^* h = n h$ for each integer $n$.

*Step 3, the $2$-skeleton.* Let $X$ be a CW complex and $c \in H^2(X)$. Let $h' \in H^2(\mathbb{C}P^1, p)$ be the class that maps to $h$. It exists and is unique, since $H^1(p) = H^2(p) = 0$. The space $\mathbb{C}P^1 = \operatorname{Gr}_1(\mathbb{C}^2)$ has one $0$-cell $p$ and one $2$-cell, by @thm:clsp-schubert. Let $g_0 \colon (D^2, S^1) \to (\mathbb{C}P^1, p)$ be the characteristic map of the $2$-cell. By part 1 of @lem:cell-skeleta, $g_{0*} \iota_2$ generates $H_2(\mathbb{C}P^1, p) \cong \mathbb{Z}$, so $\langle g_0^* h', \iota_2 \rangle = \pm 1$, where $\iota_2$ generates $H_2(D^2, S^1)$. Let $g = g_0$ if the sign is $+1$, and $g = \kappa g_0$ if it is $-1$. Then $\langle g^* h', \iota_2 \rangle = 1$, since $\kappa^* h' = -h'$.

The group $H^2(X^1)$ is $0$. Indeed, $H_1(X^1)$ injects into $H_1(X^1, X^0)$, which is free by part 1 of @lem:cell-skeleta, so $H_1(X^1)$ is free, and $H_2(X^1) = 0$ by part 2. So $H^2(X^1) = 0$ by @thm:coh-uct. By the exact sequence of the pair, the restriction $c_2$ of $c$ to $X^2$ is $j^* u$ for a class $u \in H^2(X^2, X^1)$, where $j^*$ is the map of the pair. By part 1 of @lem:cell-skeleta, $H_2(X^2, X^1)$ is free with the basis $e_\alpha = \Phi_{\alpha *} \iota_2$, and $H_1(X^2, X^1) = 0$. So by @thm:coh-uct, $u$ is determined by the integers $n_\alpha = \langle u, e_\alpha \rangle$. Define $f_2 \colon X^2 \to \mathbb{C}P^1$ by
$$ f_2(X^1) = p , \qquad f_2(\Phi_\alpha(x)) = \psi_{n_\alpha}(g(x)) \quad \text{for each } 2\text{-cell } \alpha \text{ and } x \in D^2 . $$
This is well defined, since $\Phi_\alpha(S^1) \subseteq X^1$ and $\psi_n(g(S^1)) = p$. It is continuous by part 3 of @lem:cw-topology. As a map of pairs $(X^2, X^1) \to (\mathbb{C}P^1, p)$ it gives
$$ \langle f_2^* h', e_\alpha \rangle = \langle g^* \psi_{n_\alpha}^* h', \iota_2 \rangle = n_\alpha \langle g^* h', \iota_2 \rangle = n_\alpha . $$
Here $\psi_n^* h' = n h'$, since $H^2(\mathbb{C}P^1, p) \to H^2(\mathbb{C}P^1)$ is an isomorphism that commutes with $\psi_n^*$. So $f_2^* h' = u$, and $f_2^* h = j^* u = c_2$.

*Step 3, the higher cells.* We view $f_2$ as a map to $\mathbb{C}P^\infty$. Let $m \geq 3$, and let $f_{m-1} \colon X^{m-1} \to \mathbb{C}P^\infty$ extend $f_2$. Let $\alpha$ be an $m$-cell, with the attaching map $\varphi_\alpha = \Phi_\alpha|_{S^{m-1}}$. The bundle $N = (f_{m-1} \varphi_\alpha)^* \gamma$ over $S^{m-1}$ has $c_1(N) = 0$. For $m \geq 4$ this holds since $H^2(S^{m-1}) = 0$. For $m = 3$, $c_1(N) = -\varphi_\alpha^* c_2$, and this is the restriction of $-\Phi_\alpha^* c \in H^2(D^3) = 0$. The sphere is a CW complex, so $N$ is trivial by Step 2. The trivial bundle is classified by a constant map, so by @thm:clsp-classification there is a homotopy $H \colon S^{m-1} \times [0, 1] \to \mathbb{C}P^\infty$ from a constant map to $f_{m-1} \varphi_\alpha$. Put $F_\alpha(t x) = H(x, t)$. It is continuous on $D^m$, by the quotient map of Step 2, and it agrees with $f_{m-1} \varphi_\alpha$ on $S^{m-1}$. Let $f_m = f_{m-1}$ on $X^{m-1}$ and $f_m \Phi_\alpha = F_\alpha$ on each $m$-cell. This is well defined by part 2 of @lem:cw-topology, and continuous by part 3. The maps $f_m$ fit together to a continuous map $f \colon X \to \mathbb{C}P^\infty$ with $f^* h = c_2$ on $X^2$.

The restriction $H^2(X) \to H^2(X^2)$ is injective. Indeed, $H^2(X) \to H^2(X^3)$ is an isomorphism by part 3 of @lem:cell-skeleta, @thm:coh-uct and the five lemma. And $H^2(X^3, X^2) = 0$ by part 1 of @lem:cell-skeleta and @thm:coh-uct, so $H^2(X^3) \to H^2(X^2)$ is injective. Hence $f^* h = c$, and $L = f^* \gamma^*$ has $c_1(L) = f^* h = c$.

*Step 4.* Steps 2 and 3 prove the bijection over a CW complex. A base $X$ is homotopy equivalent to a CW complex $K$, which is paracompact and Hausdorff by @prop:clsp-cw-paracompact. A homotopy equivalence $K \to X$ gives a bijection of the line bundles by part 3 of @cor:clsp-homotopy-equivalence, and an isomorphism of $H^2$ by the homotopy axiom. Since $c_1$ is natural, it is a bijection over $X$. By Step 1 the bijection carries $\otimes$ to $+$, so the classes of line bundles form a group under $\otimes$, with the unit $\varepsilon^1$ and the inverse $L^*$.
:::

Hatcher proves the same result with the fact that $\mathbb{C}P^\infty$ is an Eilenberg-MacLane space $K(\mathbb{Z}, 2)$ [@hatcher2017, Proposition 3.10, p. 86]. The proof above replaces this fact by the two constructions over cells. In particular a complex line bundle $L$ over a base is trivial exactly if $c_1(L) = 0$.

## The real form

Each complex bundle $E$ has an underlying real bundle $E_{\mathbb{R}}$ of twice the rank, with the complex orientation of Section 3.2. So $E$ has an Euler class and Stiefel-Whitney classes. Let $\rho \colon H^*(X; \mathbb{Z}) \to H^*(X; \mathbb{Z}/2)$ be the map of the coefficients. The conjugate bundle $\bar E$ has the same real bundle, with the new scalar product $\lambda \cdot v = \bar \lambda v$, by @prop:clsp-functors.

::: proposition prop:chcl-real (Chern classes and real classes) {lean="none: Mathlib has no singular cohomology and no Chern classes"}
Let $E$ be a complex bundle of rank $n$ over a base $X$.

1. *The top class.* $c_n(E) = e(E_{\mathbb{R}})$.
2. *Modulo 2.* $w_{2i}(E_{\mathbb{R}}) = \rho \, c_i(E)$ and $w_{2i+1}(E_{\mathbb{R}}) = 0$ for each $i$.
3. *The conjugate and the dual.* $c_i(\bar E) = (-1)^i c_i(E)$. A Hermitian metric gives an isomorphism $\bar E \cong E^*$, so $c_i(E^*) = (-1)^i c_i(E)$.

Part 3 holds over each paracompact Hausdorff space.
:::

::: proof
Let $g \colon (\mathbb{C}P^\infty)^n \to \operatorname{Gr}_n(\mathbb{C}^\infty)$ classify $\bigoplus_i \mathrm{pr}_i^* \gamma^*$, as in the proof of part 3 of @prop:chcl-splitting. That proof shows $q^* = f^* g^*$, where $q^*$ is injective with each ring of coefficients by part 2 of @prop:chcl-splitting. So $g^*$ is injective on $H^*(\cdot\,; \mathbb{Z})$ and on $H^*(\cdot\,; \mathbb{Z}/2)$. Both spaces are bases. All classes in the statement are natural for maps of bases, so it suffices to prove each identity for $\gamma_n$. By the injectivity it suffices to prove it after $g^*$, that is, for $\bigoplus_i \mathrm{pr}_i^* \gamma^*$. We write $M_i = \mathrm{pr}_i^* \gamma^*$, so that $c(M_i) = 1 + h_i$.

*Part 1.* For a complex line bundle over a base, $c_1 = e$ by property 2 after @eq:chcl-first. Let $w_1, \dots, w_n$ be a complex basis of the fibres of $M_1, \dots, M_n$ at one point. The complex orientation of the sum comes from the real basis $w_1, i w_1, \dots, w_n, i w_n$, and this is also the orientation of the sum of the oriented real bundles $(M_i)_{\mathbb{R}}$. So by part 4 of @prop:thsm-euler,
$$ e \Big( \bigoplus_i M_i \Big) = \prod_i e(M_i) = h_1 h_2 \cdots h_n = c_n \Big( \bigoplus_i M_i \Big) , $$
where the last equality is the Whitney formula.

*Part 2.* Let $M$ be a complex line bundle over a base. Then $M_{\mathbb{R}}$ is oriented, so $w_1(M_{\mathbb{R}}) = 0$ by @prop:swhc-orientable, and $w_2(M_{\mathbb{R}}) = \rho \, e(M_{\mathbb{R}}) = \rho \, c_1(M)$ by @prop:thsm-top-class. So $w(M_{\mathbb{R}}) = 1 + \rho \, c_1(M)$. By the Whitney formula of @thm:swhc-axioms,
$$ w \Big( \bigoplus_i (M_i)_{\mathbb{R}} \Big) = \prod_i (1 + \rho h_i) = \rho \prod_i (1 + h_i) = \rho \, c \Big( \bigoplus_i M_i \Big) . $$
The part of degree $2i$ gives $w_{2i} = \rho \, c_i$, and the odd parts are $0$.

*Part 3.* First let $L$ be a line bundle over a base. The identity map $L_{\mathbb{R}} \to \bar L_{\mathbb{R}}$ is an isomorphism of real bundles. For $w \neq 0$ in $L_b$, the complex orientation of $\bar L_b$ comes from the basis $w, i \cdot w = w, -i w$, and this basis is negative for $L_b$. So $e(\bar L) = -e(L)$ by part 2 of @prop:thsm-euler, and $c_1(\bar L) = -c_1(L)$. The conjugate of a sum is the sum of the conjugates, so
$$ c \Big( \overline{\textstyle\bigoplus_i M_i} \Big) = \prod_i (1 - h_i) , $$
and its part of degree $2i$ is $(-1)^i e_i(h_1, \dots, h_n)$. For a bundle $E$ over a paracompact Hausdorff space with a classifying map $f_E$, we have $\bar E \cong f_E^* \bar\gamma_n$ by @prop:clsp-functors, so the formula follows by naturality. For the dual, let $\langle \cdot, \cdot \rangle$ be a Hermitian metric. The map $v \mapsto \langle \cdot, v \rangle$ is complex linear from $\bar E$ to $E^*$, since $\lambda \cdot v = \bar \lambda v$ maps to $\lambda \langle \cdot, v \rangle$. It is an isomorphism on each fibre. In a local trivialization that is an isometry on each fibre, it maps the frame $\mathbf{e}_j$ to the dual frame $\mathbf{e}_j^*$, so it is continuous with a continuous inverse. So $\bar E \cong E^*$.
:::

Milnor and Stasheff define $c_n(E)$ as the Euler class $e(E_{\mathbb{R}})$ and the lower classes by induction [@milnorstasheff1974, Section 14]. They prove part 3 as Lemma 14.9 and the isomorphism $E^* \cong \bar E$ after it [@milnorstasheff1974, pp. 168 to 169]. Hatcher proves part 2 with the real and the complex projective bundles of $E$ [@hatcher2017, Proposition 3.8, p. 83].

*An example.* The line bundle $\gamma$ over $\mathbb{C}P^1 = S^2$ has $w_2(\gamma_{\mathbb{R}}) = \rho(-h) \neq 0$ by part 2. So the real plane bundle $\gamma_{\mathbb{R}}$ over $S^2$ is not stably trivial. Hatcher gives the same example after his Proposition 3.8 [@hatcher2017, p. 83].

*Bundles that are not complex.* Part 2 is a test. A real bundle of odd rank is not the real form of a complex bundle, since a real form has even rank. A real bundle
 of even rank with $w_1 \neq 0$ or $w_3 \neq 0$ is not the real form of a complex bundle. For example $T\mathbb{R}P^2 \oplus \varepsilon^2$ over $\mathbb{R}P^2$ has $w_1 \neq 0$, since Section 2.5 computes $w(T\mathbb{R}P^2) = 1 + a + a^2$ and the Whitney formula gives the same total class for the sum with $\varepsilon^2$.


::: check chk:chcl-line-bundles

1. Over $\mathbb{C}P^n$, which line bundle has the class $c_1 = 3h$? Which has $c_1 = -2h$?
2. Let $L$ be a line bundle with $c_1(L) = a$. Compute $c_1(L^{\otimes 3} \otimes L^*)$ and $c(L \oplus \bar L)$.
3. Why does Step 2 of the proof of @thm:chcl-line-bundles need $m \geq 3$, and where does it use that $S^{m-1}$ is simply connected?
4. Let $E$ have rank $2$. Use part 3 of @prop:chcl-real to compute $c(E^*)$ and $c(E \oplus E^*)$.
:::
