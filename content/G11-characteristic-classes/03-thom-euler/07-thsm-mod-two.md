---
title: The top Stiefel-Whitney class
---

Each bundle has a Thom class with coefficients $\mathbb{Z}/2$, also without an orientation, and so an Euler class $e_2$ modulo $2$. Chapter 2 gives each bundle of rank $k$ a top class $w_k$. This section shows that the two classes agree. So the top Stiefel-Whitney class is an obstruction to a section without zeros, and for a tangent bundle it counts the Euler characteristic modulo $2$. The orientation is then no longer needed. In this section $H^*(X; \mathbb{Z}/2)$ and $H_*(X; \mathbb{Z}/2)$ carry the coefficients in their names, and $\rho$ is the reduction from $\mathbb{Z}$ to $\mathbb{Z}/2$.

## The top class

::: proposition prop:thsm-top-class (The top Stiefel-Whitney class is the Euler class modulo 2) {lean="none: Mathlib has no singular cohomology and no Stiefel-Whitney classes"}
Let $E$ be a bundle of rank $k$ over a base $X$. Then
$$ e_2(E) = w_k(E) \in H^k(X; \mathbb{Z}/2) . $$ {#eq:thsm-top-class}
If $E$ is oriented, then $\rho \, e(E) = w_k(E)$.
:::

::: proof
For $k = 0$ both sides are $1$. Let $k \geq 1$. The last claim follows from the first, since $\rho \, e(E) = e_2(E)$ for an oriented bundle, as Section 3.4 remarks. We use three steps: line bundles over the projective spaces, the universal bundle, and then all bundles.

*Step 1: the tautological line bundle.* Let $n \geq 1$, and let $\gamma^1_n$ be the tautological line bundle over $\mathbb{R}P^n$. Its sphere bundle is $S(\gamma^1_n) = \{ (L, v) : v \in L, \ |v| = 1 \}$. The map $(L, v) \mapsto v$ is a continuous bijection onto $S^n$, with the continuous inverse $v \mapsto (\mathbb{R} v, v)$, so $S(\gamma^1_n) \cong S^n$. This space is connected, since $n \geq 1$. The base $\mathbb{R}P^n$ is a CW complex by @prop:cw-projective, so it is a base. The Gysin sequence of @thm:thsm-gysin with $\mathbb{Z}/2$ and $k = 1$ contains the part
$$ H^0(\mathbb{R}P^n; \mathbb{Z}/2) \xrightarrow{p^*} H^0(S^n; \mathbb{Z}/2) \xrightarrow{p_!} H^0(\mathbb{R}P^n; \mathbb{Z}/2) \xrightarrow{\cup e_2} H^1(\mathbb{R}P^n; \mathbb{Z}/2) . $$
Both spaces are connected, so both groups $H^0$ are $\mathbb{Z}/2$, spanned by the constant function $1$, and $p^* 1 = 1$. So $p^*$ is onto, $p_! = 0$ by exactness, and $\cup e_2$ is injective. Hence $e_2(\gamma^1_n) = 1 \cup e_2(\gamma^1_n) \neq 0$. By @thm:cup-projective, $H^1(\mathbb{R}P^n; \mathbb{Z}/2)$ has only one element other than $0$, the class $\alpha$. So $e_2(\gamma^1_n) = \alpha = w_1(\gamma^1_n)$.

Now let $\gamma$ be the tautological line bundle over $\mathbb{R}P^\infty$. Its restriction to $\mathbb{R}P^2$ is $\gamma^1_2$. By the text before @eq:swhc-rp-infinity, the restriction $H^1(\mathbb{R}P^\infty; \mathbb{Z}/2) \to H^1(\mathbb{R}P^2; \mathbb{Z}/2)$ is an isomorphism, and it sends $a$ to $\alpha$. By part 1 of @prop:thsm-euler for $e_2$, the class $e_2(\gamma)$ restricts to $e_2(\gamma^1_2) = \alpha$. So $e_2(\gamma) = a = w_1(\gamma)$, by part 4 of @thm:swhc-axioms.

*Step 2: the universal bundle.* Let $\operatorname{Gr}_k = \operatorname{Gr}_k(\mathbb{R}^\infty)$ with the universal bundle $\gamma_k$. Let $P = (\mathbb{R}P^\infty)^k$, let $a_i = \mathrm{pr}_i^* a$, and let $g \colon P \to \operatorname{Gr}_k$ classify $E' = \mathrm{pr}_1^* \gamma \oplus \cdots \oplus \mathrm{pr}_k^* \gamma$. Both spaces are bases, as in the proof of @prop:swhc-unique. By parts 1 and 4 of @prop:thsm-euler for $e_2$, and Step 1,
$$ g^* e_2(\gamma_k) = e_2(E') = \mathrm{pr}_1^* e_2(\gamma) \cup \cdots \cup \mathrm{pr}_k^* e_2(\gamma) = a_1 \cdots a_k . $$
By @thm:swhc-axioms, $g^* w(\gamma_k) = w(E') = (1 + a_1) \cdots (1 + a_k)$, and the part of degree $k$ is $a_1 \cdots a_k$. So $g^* e_2(\gamma_k) = g^* w_k(\gamma_k)$. The first step of the proof of @prop:swhc-unique shows that $g^*$ is injective. Hence $e_2(\gamma_k) = w_k(\gamma_k)$.

*Step 3: all bundles.* The base $X$ is paracompact and Hausdorff. So by part 1 of @thm:clsp-classification there is a map $f \colon X \to \operatorname{Gr}_k$ with $E \cong f^* \gamma_k$. Naturality of both classes gives $e_2(E) = f^* e_2(\gamma_k) = f^* w_k(\gamma_k) = w_k(E)$.
:::

The proof does not use the splitting principle in its full form. It needs only the injectivity of $g^*$, which Chapter 2 proves with the flag bundle of $\gamma_k$. The flag bundle of an arbitrary $E$ is paracompact and Hausdorff, but Chapter 2 does not show that it is a base, and the Thom class of this chapter needs a base. So we pull back from the universal bundle in the place of the flag bundle.

The proposition has two kinds of consequences. First, $w_k(E)$ is an obstruction. If $w_k(E) \neq 0$, then $e_2(E) \neq 0$, and part 5 of @prop:thsm-euler for $e_2$ shows that $E$ has no section without zeros. Chapter 2 gets this fact from the splitting $E \cong E' \oplus \varepsilon^1$ and the Whitney formula. Here it comes from the Thom class. Second, for an oriented bundle the top class $w_k(E)$ is the shadow of an integral class. If $w_k(E) \neq 0$, then $e(E) \neq 0$.

*A plane bundle with an Euler class of order 2.* Let $n \geq 2$, and let $E = \gamma^1_n \oplus \gamma^1_n$ over $\mathbb{R}P^n$. The Whitney formula gives $w(E) = (1 + \alpha)^2 = 1 + \alpha^2$. So $w_1(E) = 0$, and $E$ is orientable by @prop:swhc-orientable. Choose an orientation. Then $\rho \, e(E) = w_2(E) = \alpha^2 \neq 0$, so $e(E) \neq 0$. By @prop:coh-rpn the group $H^2(\mathbb{R}P^n; \mathbb{Z})$ is $\mathbb{Z}/2$, so $e(E)$ is its element of order $2$. The rank is even, so part 3 of @prop:thsm-euler does not force this order. It comes from the base. For odd rank, part 3 forces $2 e(E) = 0$, and @exr:thsm-odd-rank gives such a bundle with $e(E) \neq 0$.

## Counting zeros modulo 2

A closed manifold need not be orientable. It still has a fundamental class $[M] \in H_n(M; \mathbb{Z}/2)$, by part 2 of @thm:pdual-fundamental-class. This class belongs to the unique $\mathbb{Z}/2$ orientation of @prop:pdual-z2-orientable. So its image $[M]_x$ in $H_n(M, M \setminus x; \mathbb{Z}/2) \cong \mathbb{Z}/2$ is the nonzero element for each point $x$. The results of Section 3.6 have a form modulo $2$ that needs no orientations at all.

::: lemma lem:thsm-mod-two-zeros (Zeros modulo 2) {lean="none: Mathlib has no singular cohomology and no transversality of sections"}
Let $M$ be a closed smooth manifold of dimension $n$, and let $E$ be a smooth bundle of rank $k$ over $M$. Let $s$ be a smooth section that is transverse to the zero section, let $Z = s^{-1}(0)$, and let $i \colon Z \to M$ be the inclusion. Then
$$ e_2(E) \frown [M] = i_* [Z] \in H_{n-k}(M; \mathbb{Z}/2) . $$ {#eq:thsm-mod-two-zeros}
If $k = n$, then $\langle e_2(E), [M] \rangle$ is the number of zeros of $s$, modulo $2$.
:::

::: proof
The proofs of parts 1 and 2 of @thm:thsm-zeros use no orientation. So transverse sections exist, $Z$ is a compact submanifold of codimension $k$, and $ds$ gives an isomorphism $\nu \cong E|_Z$. Define $\tau'_Z \in H^k(M, M \setminus Z; \mathbb{Z}/2)$ and $\tau_Z = j^* \tau'_Z$ as in Section 3.6, with the Thom class $u_\nu$ of part 3 of @thm:thsm-thom. We run the proofs of @prop:thsm-dual-class and of part 3 of @thm:thsm-zeros again, with $\mathbb{Z}/2$ in the place of $\mathbb{Z}$. The homotopies, the excisions and the naturality of the cap product need no change. Orientations enter in three places, and each has a replacement.

1. *Local values of fundamental classes.* The group $H_n(\mathbb{R}^n, \mathbb{R}^n \setminus 0; \mathbb{Z}/2)$ is $\mathbb{Z}/2$, spanned by $\rho \, g_n$. A chart at $x$ carries $\rho \, g_n$ to the nonzero element, so to $[M]_x$. The same holds for $Z$. So in Step 3 of the proof of @prop:thsm-dual-class, $\Phi_* x_z = \rho \, g_n$ and $\psi_* [Z]_z = \rho \, g_{n-k}$, and the sign $\epsilon$ is not needed.
2. *Thom classes.* By part 3 of @thm:thsm-thom the class modulo $2$ is fixed by its restrictions to the fibres, and each of them is the nonzero element. So in the same Step 3, $\Phi^* p_1^* \rho \, a_k$ is the Thom class of $\nu_O$ for each frame $f_1, \dots, f_k$, positive or not.
3. *The derivative at a zero.* A linear isomorphism $\nu_z \to E_z$ carries the nonzero element of $H^k(E_z, E_z \setminus 0; \mathbb{Z}/2)$ to the nonzero element of the group of $\nu_z$. So the last line of the proof of part 3 of @thm:thsm-zeros gives $(ds_z|_{\nu_z})^* u_{E_z} = u_{\nu_z}$ without a condition.

The reduction $\rho$ is a map of chain complexes, and it commutes with the cap product and with $q_*$. So @lem:thsm-local-cap gives $q_*(p_1^* \rho \, a_k \frown \rho \, g_n) = \rho \, g_{n-k}$. With these changes the two proofs give $e_2(E) = \tau_Z$ and $\tau_Z \frown [M] = i_*[Z]$. If $k = n$, then $Z$ is finite, and $[Z]$ is the sum of the classes of its points. By part 2 of @prop:pdual-cap-cup, $\langle e_2(E), [M] \rangle = \langle 1, i_*[Z] \rangle$, the number of points of $Z$ modulo $2$.
:::

::: corollary cor:thsm-top-number (The top class counts the Euler characteristic) {lean="none: Mathlib has no singular cohomology and no Stiefel-Whitney classes"}
Let $M$ be a closed smooth manifold of dimension $n$, orientable or not. Then
$$ \langle w_n(TM), [M] \rangle = \chi(M) \bmod 2 . $$ {#eq:thsm-top-number}
:::

::: proof
For $n = 0$ both sides are the number of points of $M$ modulo $2$. Let $n \geq 1$. By @prop:clsp-bases, $M$ is a base, and @prop:thsm-top-class gives $w_n(TM) = e_2(TM)$. By part 1 of @thm:thsm-zeros, which needs no orientation, there is a vector field $V$ transverse to the zero section. At a zero $p$ the derivative $dV_p \colon T_pM \to T_pM$ is onto, so it is invertible. In a chart at $p$ the field is a map $v$ to $\mathbb{R}^n$ with $\det dv_p \neq 0$. By part 1 of @lem:oint-index-diffeo its index is $\pm 1$, and by part 2 the index does not depend on the chart. So the number of zeros is congruent to $\sum_p \operatorname{ind}_p(V)$ modulo $2$. This sum is $\chi(M)$ by @thm:oint-poincare-hopf, which holds for each compact manifold without boundary. Now @lem:thsm-mod-two-zeros gives the claim.
:::

For an orientable $M$ the corollary is the reduction of @thm:thsm-tangent modulo $2$. The new cases are the manifolds without orientation. Milnor and Stasheff prove both statements from a formula for the diagonal class [@milnorstasheff1974, Corollary 11.12].

*Projective spaces.* By part 3 of @prop:swhc-projective, $w(T\mathbb{R}P^n) = (1 + \alpha)^{n+1}$, so $w_n(T\mathbb{R}P^n) = (n + 1) \, \alpha^n$. The space $\mathbb{R}P^n$ is connected, so $\langle \alpha^n, [\mathbb{R}P^n] \rangle = 1$ by @thm:coh-uct over the field $\mathbb{Z}/2$. For $n = 2m$ the corollary gives $\chi(\mathbb{R}P^{2m}) \equiv 2m + 1 \equiv 1$, and for odd $n$ it gives $\chi(\mathbb{R}P^n) \equiv 0$. This agrees with the cells: $\mathbb{R}P^n$ has one cell in each dimension up to $n$ (@prop:cell-rpn), so $\chi(\mathbb{R}P^n) = \sum_{i=0}^n (-1)^i$, which is $1$ for even $n$ and $0$ for odd $n$. In particular $w_{2m}(T\mathbb{R}P^{2m}) = \alpha^{2m} \neq 0$, and each vector field on $\mathbb{R}P^{2m}$ has a zero.

*Surfaces.* Let $N_g$ be the connected sum of $g$ projective planes, with $\chi(N_g) = 2 - g$. Then $\langle w_2(TN_g), [N_g] \rangle = g \bmod 2$. The group $H^2(N_g; \mathbb{Z}/2)$ is $\mathbb{Z}/2$, and its nonzero element has the value $1$ on $[N_g]$. So $w_2(TN_g)$ is $0$ exactly if $g$ is even. For the Klein bottle $N_2$ we get $w_2 = 0$, and for $\mathbb{R}P^2 = N_1$ we get $w_2 = \alpha^2$, as above.

## Two formulas with Steenrod squares

There are cohomology operations $\operatorname{Sq}^i \colon H^j(X, Y; \mathbb{Z}/2) \to H^{i+j}(X, Y; \mathbb{Z}/2)$, the *Steenrod squares*. They are natural, and $\operatorname{Sq}^j x = x \cup x$ for $x$ of degree $j$. The volume G10 on homotopy theory will define them. Here we only state two results with them, in order to place @prop:thsm-top-class.

Milnor and Stasheff use the Thom isomorphism $\varphi$ modulo $2$ to define the Stiefel-Whitney classes [@milnorstasheff1974, §8]. Their definition is *Thom's identity*
$$ \varphi(w_i(E)) = \operatorname{Sq}^i(u_E) , $$
for the Thom class $u_E \in H^k(E, E_0; \mathbb{Z}/2)$. For $i = k$ the right side is $u_E \cup u_E$. By part 6 of @prop:thsm-euler, in its form modulo $2$, this is $\varphi(e_2(E))$. So Thom's identity for $i = k$ is @prop:thsm-top-class. Milnor and Stasheff prove the reduction of $e(E)$ modulo $2$ in this way [@milnorstasheff1974, Property 9.5]. Our proof avoids the squares and uses the uniqueness of Chapter 2 in their place.

*Wu's formula* computes the classes of a closed manifold $M$ of dimension $n$ from its cohomology ring and its squares. For each $j$ there is exactly one class $v_j \in H^j(M; \mathbb{Z}/2)$ with $\langle v_j \cup x, [M] \rangle = \langle \operatorname{Sq}^j x, [M] \rangle$ for all $x \in H^{n-j}(M; \mathbb{Z}/2)$. Wu's theorem states [@milnorstasheff1974, Theorem 11.14, p. 132]
$$ w_m(TM) = \sum_{i + j = m} \operatorname{Sq}^i(v_j) . $$
The squares are natural, and a homotopy equivalence $h \colon M \to N$ of closed connected manifolds has $h_*[M] = [N]$, since both groups $H_n$ are $\mathbb{Z}/2$. So two closed connected manifolds that are homotopy equivalent have the same values $\langle w_{i_1}(TM) \cdots w_{i_r}(TM), [M] \rangle$, although their tangent bundles can differ. For $m = n$ only $i = j = n/2$ can contribute, since $v_j = 0$ for $j > n - j$. Then $w_n = v_{n/2} \cup v_{n/2}$, and the value on $[M]$ is $\langle \operatorname{Sq}^{n/2} v_{n/2}, [M] \rangle$. For odd $n$ we get $w_n(TM) = 0$, so $\chi(M)$ is even by @cor:thsm-top-number.

::: check chk:thsm-mod-two

1. Let $E$ have rank $k$ and $w_k(E) \neq 0$. Why has $E$ no section without zeros? Which part of which result do you use?
2. Let $M$ be closed, orientable and of odd dimension $n$. Poincaré duality gives $H^n(M; \mathbb{Z}) \cong H_0(M; \mathbb{Z})$, which has no torsion. Show that $w_n(TM) = 0$ without Wu's formula.
3. In Step 1 of the proof of @prop:thsm-top-class, where is $n \geq 1$ used? What goes wrong for $\gamma^1_0$?
:::
