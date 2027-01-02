---
title: Zeros of sections and the dual class
---

Part 5 of @prop:thsm-euler says that a section without zeros kills the Euler class. This section makes the converse direction precise. A generic section vanishes on a submanifold $Z$, and the Euler class is the class that $Z$ represents. For the tangent bundle the zeros are the zeros of a vector field, and the count gives the Euler characteristic.

In this section $M$ is a closed oriented smooth manifold of dimension $n$, that is, compact and without boundary. It need not be connected. By @prop:clsp-bases it is a base. Its fundamental class $[M] \in H_n(M)$ belongs to the homological orientation that the smooth orientation gives, as in the section of G5 that links Poincaré duality with G4. There a positive chart at $p$ carries a fixed generator of $H_n(\mathbb{R}^n, \mathbb{R}^n \setminus 0)$ to the local orientation at $p$. This generator is the class of the standard simplex, so it is the class $g_n$ of @lem:thsm-standard. We put $g_0 = [\mathrm{pt}] \in H_0(\mathrm{pt})$, so that $\langle a_0, g_0 \rangle = 1$. A point with the orientation $\epsilon = \pm 1$ has the fundamental class $\epsilon [\mathrm{pt}]$.

## A cap product for two subspaces

We need one more form of the cap product of G5. Let $A$ and $B$ be open subsets of a space $X$, and let $\varphi \in C^p(X; R)$ be zero on the simplices of $A$. For a simplex $\sigma$ in $A$ the front face lies in $A$, so $\varphi \frown \sigma = 0$. For a simplex $\sigma$ in $B$ the back face lies in $B$, so $\varphi \frown \sigma$ is a chain of $B$. Thus the cap product with $\varphi$ maps $C_n(A) + C_n(B)$ into $C_{n-p}(B)$. By @eq:pdual-cap-boundary it passes to homology. By @prop:exc-small-chains for the cover $\{A, B\}$ of $A \cup B$ and the five lemma, the quotient of $C_\bullet(X)$ by $C_\bullet(A) + C_\bullet(B)$ has the homology $H_\bullet(X, A \cup B)$. So we get a product
$$ H^p(X, A; R) \times H_n(X, A \cup B; R) \to H_{n-p}(X, B; R) . $$ {#eq:thsm-triad-cap}
For $B = \emptyset$ it is the product @eq:pdual-cap-relative. The proof of @prop:pdual-cap-cup holds word for word. So $f_*(f^* a \frown x) = a \frown f_* x$ for a map $f$ with $f(A) \subseteq A'$ and $f(B) \subseteq B'$. Also $\langle b, a \frown x \rangle = \langle a \cup b, x \rangle$ for $b \in H^{n-p}(X, B; R)$, with the relative cup product @eq:cup-relative.

::: lemma lem:thsm-local-cap (The cap product in a product) {lean="none: Mathlib has no relative singular homology and no cap product"}
Let $0 \leq k \leq n$, let $X = \mathbb{R}^k \times \mathbb{R}^{n-k} = \mathbb{R}^n$, and let $p_1$ and $q$ be the two projections. Let $A = (\mathbb{R}^k \setminus 0) \times \mathbb{R}^{n-k}$ and $B = \mathbb{R}^k \times (\mathbb{R}^{n-k} \setminus 0)$, so that $A \cup B = \mathbb{R}^n \setminus 0$. Then, with the product @eq:thsm-triad-cap,
$$ q_* \bigl( p_1^* a_k \frown g_n \bigr) = g_{n-k} \in H_{n-k}(\mathbb{R}^{n-k}, \mathbb{R}^{n-k} \setminus 0) . $$ {#eq:thsm-local-cap}
:::

::: proof
The group $H_{n-k}(\mathbb{R}^{n-k}, \mathbb{R}^{n-k} \setminus 0)$ is $\mathbb{Z}$, and the group in the degree $n - k - 1$ is $0$. So by @thm:coh-uct, evaluation is an isomorphism from $H^{n-k}$ onto $\mathrm{Hom}(H_{n-k}, \mathbb{Z})$. Since $a_{n-k}$ generates $H^{n-k}$, a class $c$ in $H_{n-k}$ is fixed by the number $\langle a_{n-k}, c \rangle$. For $c = g_{n-k}$ this number is $1$. For the left side of @eq:thsm-local-cap,
$$ \langle a_{n-k}, q_*(p_1^* a_k \frown g_n) \rangle = \langle q^* a_{n-k}, p_1^* a_k \frown g_n \rangle = \langle p_1^* a_k \cup q^* a_{n-k}, g_n \rangle = \langle a_k \times a_{n-k}, g_n \rangle . $$
The cross product is associative, since the cup product is. So the rule $a_m = a_{m-1} \times a$ of @eq:thsm-ak gives $a_k \times a_{n-k} = a_n$, by induction on $n - k$. By @eq:thsm-standard, $\langle a_n, g_n \rangle = 1$.
:::

## The dual class of a submanifold

Let $Z \subseteq M$ be a compact submanifold without boundary, of codimension $k$, with the normal bundle $\nu$. As in G9, $M$ lies in some $\mathbb{R}^K$, and $\nu_z$ is the orthogonal complement of $T_zZ$ in $T_zM$. Let $\nu$ be oriented. We orient $Z$ with the normal space first:
$$ T_zM = \nu_z \oplus T_zZ . $$ {#eq:thsm-normal-first}
So a basis of $T_zZ$ is positive if a positive basis of $\nu_z$, followed by it, is a positive basis of $T_zM$. This is the rule of @def:oint-preimage-orientation. If $k = n$, the point $z$ gets the sign $+1$ exactly if the orientations of $\nu_z$ and $T_zM$ agree.

By @thm:tubn-tubular there is a tube $e \colon \nu \to M$: a diffeomorphism onto an open neighbourhood $U$ of $Z$, with $e(z, 0) = z$, and with the derivative $v$ of $t \mapsto e(z, t v)$ at $t = 0$. It maps $\nu_0$ onto $U \setminus Z$. The closed set $M \setminus U$ lies in the open set $M \setminus Z$. So excision gives an isomorphism $H^k(M, M \setminus Z) \to H^k(U, U \setminus Z)$, by part 3 of @thm:coh-cohomology-axioms. Hence there is exactly one class $\tau'_Z \in H^k(M, M \setminus Z)$ with $e^*(\tau'_Z|_U) = u_\nu$. The *dual class* of $Z$ is its image
$$ \tau_Z = j^* \tau'_Z \in H^k(M) . $$ {#eq:thsm-dual-class}
@fig:thsm-dual shows the construction. The class $\tau'_Z$ lives near $Z$: it is $u_\nu$ on the tube and forgets the rest of $M$.

::: figure fig:thsm-dual {fig=g11-thsm-dual width=0.9}
(a) The torus $M$, drawn as a square whose opposite sides are glued as the arrows show. The vertical line $Z$ is a closed curve in $M$. Its tube $U = e(\nu)$ is drawn with some normal segments. The class $\tau'_Z$ is the Thom class of $\nu$ on the tube, relative to $U \setminus Z$. (b) A closed curve $C$ that crosses $Z$ once. Near the crossing, $C$ runs along one normal segment, where $\tau'_Z$ is the Thom class of one fibre of $\nu$.
:::

::: proposition prop:thsm-dual-class (The dual class) {lean="none: Mathlib has no fundamental class and no cap product"}
Let $Z \subseteq M$ be a compact submanifold without boundary, of codimension $k$, with an oriented normal bundle, and orient $Z$ by @eq:thsm-normal-first. Let $i \colon Z \to M$ be the inclusion. Then
$$ \tau_Z \frown [M] = i_* [Z] \quad \text{in } H_{n-k}(M) . $$ {#eq:thsm-dual}
So $\tau_Z$ does not depend on the tube, by @thm:pdual-closed. If $Z$ is empty, then $\tau_Z = 0$.
:::

::: proof
If $Z$ is empty, then $\nu$ is empty and both sides are $0$. If $k = 0$, then $Z$ is open and closed in $M$, so it is a union of components. The orientation of $\nu$ is a locally constant sign $\epsilon$ on $Z$, and $\tau_Z$ is the function $\epsilon$ on $Z$ and $0$ elsewhere. The rule @eq:thsm-normal-first gives $Z$ the orientation $\epsilon$ times that of $M$. So both sides are the sum of the classes $\epsilon [M_i]$ of the components $M_i$ in $Z$, by part 3 of @thm:pdual-fundamental-class. Now let $k \geq 1$.

*Step 1: from $M$ to $\nu$.* Let $[M]'$ be the image of $[M]$ in $H_n(M, M \setminus Z)$. By excision it is the image of a class $w \in H_n(U, U \setminus Z)$. Let $x = e_*^{-1} w \in H_n(\nu, \nu_0)$. The naturality of the cap product gives
$$ \tau_Z \frown [M] = \tau'_Z \frown [M]' = \iota_* e_* (u_\nu \frown x) , $$
where $\iota \colon U \to M$ is the inclusion. The maps $(v, t) \mapsto e(t v)$ form a homotopy from $i \circ \pi$ to $\iota \circ e$. So $\tau_Z \frown [M] = i_* y$ with $y = \pi_*(u_\nu \frown x) \in H_{n-k}(Z)$. It remains to show $y = [Z]$. By part 2 of @lem:pdual-compact, with the compact set $Z$ of the manifold $Z$, it is enough to compare the images $y_z$ and $[Z]_z$ in $H_{n-k}(Z, Z \setminus z)$ for each $z \in Z$.

*Step 2: the local value.* Fix $z \in Z$. The sets $\nu_0$ and $\nu_{Z \setminus z} = \pi^{-1}(Z \setminus z)$ are open in $\nu$, and their union is $\nu \setminus 0_z$, where $0_z$ is the zero of $\nu_z$. Let $x_z$ be the image of $x$ in $H_n(\nu, \nu \setminus 0_z)$. It is the local orientation of the manifold $\nu$ at $0_z$ that $e$ carries to the local orientation of $M$ at $z$. By the naturality of @eq:thsm-triad-cap, $y_z = \pi_*(u_\nu \frown x_z)$, where now $\pi$ is a map $(\nu, \nu_{Z \setminus z}) \to (Z, Z \setminus z)$.

*Step 3: a chart.* Choose an open ball $O \ni z$ in $Z$ with a chart $\psi \colon O \to \mathbb{R}^{n-k}$ and $\psi(z) = 0$. Make $O$ so small that $\nu$ has a positive smooth frame $f_1, \dots, f_k$ over $O$. Then $\Phi(\sum_i c_i f_i(w)) = (c, \psi(w))$ is a diffeomorphism $\nu_O \to \mathbb{R}^k \times \mathbb{R}^{n-k}$, with $q \Phi = \psi \pi$. The map $\Phi \circ e^{-1}$ is a chart of $M$ at $z$. At $z$ the derivative of $e$ is the identity of $T_zM = \nu_z \oplus T_zZ$. So this chart sends the basis $f_1(z), \dots, f_k(z)$, followed by the coordinate basis of $\psi$, to the standard basis. Let $\epsilon = 1$ if $\psi$ is positive for $Z$ near $z$, and $\epsilon = -1$ if not. For $k = n$ let $\epsilon$ be the sign of the point $z$. By @eq:thsm-normal-first, the chart $\Phi \circ e^{-1}$ has the sign $\epsilon$ near $z$. So $\Phi_* x_z = \epsilon \, g_n$, and $\psi_* [Z]_z = \epsilon \, g_{n-k}$.

Over $O$ the class $\Phi^* p_1^* a_k$ restricts on each fibre to the class of @def:thsm-orientation for the positive basis $f_1(w), \dots, f_k(w)$. By the uniqueness in @thm:thsm-thom, it is the Thom class of $\nu_O$, the restriction of $u_\nu$. Excision identifies the local groups of $\nu_O$ and $\nu$ at $0_z$, and those of $O$ and $Z$ at $z$. So @lem:thsm-local-cap gives
$$ \psi_* y_z = q_* \bigl( p_1^* a_k \frown \epsilon \, g_n \bigr) = \epsilon \, g_{n-k} = \psi_* [Z]_z . $$
Hence $y_z = [Z]_z$ for each $z$, and $y = [Z]$.
:::

## Zeros of a section

Let $E$ be a smooth bundle over $M$ of rank $k$, and let $s$ be a smooth section with $s(z) = 0$. In a local trivialization $h$ near $z$ write $h(s(x)) = (x, \sigma(x))$, with $\sigma$ a smooth map to $\mathbb{R}^k$. The *derivative at the zero* is $ds_z = h_z^{-1} \circ d\sigma_z \colon T_zM \to E_z$. It does not depend on $h$. Another trivialization changes $\sigma$ to $g \sigma$ with a smooth matrix function $g$, and $d(g \sigma)_z = g(z) \, d\sigma_z$, since $\sigma(z) = 0$. We call $s$ *transverse to the zero section* if $ds_z$ is onto at each zero $z$. This is the transversality of $s$, as a map $M \to E$, to the zero section $M_0$. Indeed, $T_{0_z} E$ is $T_z M_0 \oplus E_z$, and the image of $ds$ in the second summand is $ds_z(T_zM)$.

::: theorem thm:thsm-zeros (Zeros of a section) {lean="none: Mathlib has no singular cohomology and no transversality of sections"}
Let $M$ be a closed oriented smooth manifold of dimension $n$, and let $E$ be an oriented smooth bundle of rank $k$ over $M$.

1. $E$ has smooth sections that are transverse to the zero section.
2. Let $s$ be such a section, and $Z = s^{-1}(0)$. Then $Z$ is a compact submanifold of codimension $k$, and $ds_z$ maps $\nu_z$ isomorphically onto $E_z$. These maps form an isomorphism $\nu \cong E|_Z$. Orient $\nu$ by it, and $Z$ by @eq:thsm-normal-first.
3. Then $e(E) = \tau_Z$, and $e(E) \frown [M] = i_*[Z]$ in $H_{n-k}(M)$.
4. If $k = n$, then $Z$ is finite, and
$$ \langle e(E), [M] \rangle = \sum_{z \in Z} \operatorname{sign} \det ds_z , $$ {#eq:thsm-zeros}
with the determinant taken in positive bases of $T_zM$ and $E_z$.
:::

By part 2 of @prop:clsp-smooth each bundle over $M$ is isomorphic to a smooth bundle, and the isomorphism carries the orientation along. So the theorem computes the Euler class of each oriented bundle over $M$. @fig:thsm-zeros shows parts 2 and 4 for a section of a bundle of rank $2$ over a surface.

::: figure fig:thsm-zeros {fig=g11-thsm-zeros width=0.9}
(a) A section of a plane bundle over a surface, drawn as arrows. It has two zeros. Around the left zero the arrows turn once in the positive sense, and around the right zero once in the negative sense. (b) The same zeros as points of $Z$ with the signs $+1$ and $-1$. If they are all the zeros of the section, then $\langle e(E), [M] \rangle = 0$.
:::

::: proof
*Part 1.* Each point of $M$ has a neighbourhood with a smooth frame of $E$. Since $M$ is compact, finitely many compact sets $K_j$ cover $M$, each inside the domain $W_j$ of a frame. Choose smooth functions $\rho_j$ that are $1$ on $K_j$ and $0$ outside a closed subset of $W_j$. The products of the $\rho_j$ with the frame sections, extended by $0$, are finitely many smooth sections $s_1, \dots, s_m$. At each point they span the fibre. Let $F(x, t) = \sum_i t_i s_i(x)$ on $M \times \mathbb{R}^m$. At a point with $F(x, t) = 0_x$, the derivatives in the directions $t_i$ are the vectors $s_i(x)$ of $E_x$, and they span $E_x$. So $F$ is transverse to $M_0$. By @thm:trnv-parametric, for almost all $t$ the section $F(\cdot, t)$ is transverse to $M_0$.

*Part 2.* Near a zero $z$ we have $Z = \sigma^{-1}(0)$, and $0$ is a regular value of $\sigma$. So $Z$ is a submanifold of codimension $k$ with $T_zZ = \ker ds_z$. It is closed in $M$, so compact. The kernel of $ds_z$ meets $\nu_z$ only in $0$, and the dimensions agree. So $ds_z \colon \nu_z \to E_z$ is an isomorphism. In a trivialization it is the matrix $d\sigma_z$, which depends continuously on $z$. So these maps form a bundle map that is an isomorphism on each fibre, and it is an isomorphism by @lem:vbd-fibrewise-iso.

*Part 3.* The maps $t s$ for $t \in I$ form a homotopy from $s_0$ to $s$, so $e(E) = s^* j^* u_E$. The section $s$ maps $M \setminus Z$ into $E_0$, so it is a map of pairs $(M, M \setminus Z) \to (E, E_0)$, and $s^* j^* u_E = j^* s^* u_E$. We show that $s^* u_E = \tau'_Z$. Then $e(E) = \tau_Z$, and @prop:thsm-dual-class gives the rest.

By the definition of $\tau'_Z$ we must show that $c = (s \circ e)^* u_E \in H^k(\nu, \nu_0)$ is $u_\nu$. By the uniqueness in @thm:thsm-thom, it is enough to show $c|_z = u_{\nu_z}$ for each $z \in Z$. This is the pullback of $u_E$ by $f(v) = s(e(z, v))$, a map $(\nu_z, \nu_z \setminus 0) \to (E, E_0)$. Take an oriented trivialization $h$ near $z$, and let $g(v) = \sigma(e(z, v))$. Its derivative at $0$ is $L = d\sigma_z|_{\nu_z}$, by the property of the tube, and $L$ is an isomorphism. By the inverse function theorem there is an $r > 0$ such that $e(z, v)$ lies in the domain of $h$ and $g(v) \neq 0$ for $0 < |v| \leq r$. The restriction to the disc $D_r$ of radius $r$ in $\nu_z$ is an isomorphism $H^k(\nu_z, \nu_z \setminus 0) \to H^k(D_r, D_r \setminus 0)$. On $D_r$ we deform $f$ through maps of pairs $(D_r, D_r \setminus 0) \to (E, E_0)$ in two steps:

1. $f_t(v) = h^{-1}(e(z, t v), g(v))$ for $t \in I$ goes from $v \mapsto h_z^{-1}(g(v))$ to $f$;
2. $g_t(v) = g(t v)/t$ for $t \in (0, 1]$, with $g_0 = L$, goes from $L$ to $g$.

The second homotopy is continuous at $t = 0$ because $g$ is differentiable at $0$ with $g(0) = 0$, and $g_t(v) \neq 0$ for $v \neq 0$. So $c|_z = (h_z^{-1} L)^* u_{E_z} = (ds_z|_{\nu_z})^* u_{E_z}$. The map $ds_z|_{\nu_z}$ preserves the orientations, by the choice of the orientation of $\nu$. So it carries a positive basis to a positive basis, and @def:thsm-orientation gives $(ds_z|_{\nu_z})^* u_{E_z} = u_{\nu_z}$.

*Part 4.* If $k = n$, then $Z$ is a compact manifold of dimension $0$, so it is finite. Here $\nu_z = T_zM$, and the sign $\epsilon_z$ of $z$ is $+1$ exactly if $ds_z \colon T_zM \to E_z$ preserves the orientations. So $[Z] = \sum_z \epsilon_z [z]$ with $\epsilon_z = \operatorname{sign} \det ds_z$. By part 2 of @prop:pdual-cap-cup, $\langle e(E), [M] \rangle = \langle 1, e(E) \frown [M] \rangle$, and by part 3 this is $\sum_z \epsilon_z$.
:::

G9 defines the Euler number of a bundle as the self-intersection of the zero section (@def:oint-euler-number), and @eq:oint-euler-zeros computes it by the same sum of signs. So for $k = n$ the Euler number of G9 is $\langle e(E), [M] \rangle$. If the base came first in the orientation of the total space, the number would change by $(-1)^{k^2}$. Part 3 of @prop:thsm-euler makes this harmless, as G9 also remarks.

::: theorem thm:thsm-tangent (The Euler class of the tangent bundle) {lean="none: Mathlib has no singular cohomology and no index of a zero of a vector field"}
Let $M$ be a closed oriented smooth manifold of dimension $n \geq 1$, and orient $TM$ by the orientation of $M$. Then
$$ \langle e(TM), [M] \rangle = \chi(M) . $$ {#eq:thsm-tangent}
The number does not depend on the orientation of $M$.
:::

::: proof
By part 1 of @thm:thsm-zeros there is a vector field $V$ that is transverse to the zero section, that is, with nondegenerate zeros only. Let $p$ be a zero, and take a positive chart at $p$. Its coordinate basis gives a trivialization of $TM$ that preserves the orientations, as in Section 3.2. In this trivialization $V$ is a map $v$ to $\mathbb{R}^n$, and $dV_p = dv_p$. By part 1 of @lem:oint-index-diffeo, $\operatorname{sign} \det dv_p = \operatorname{ind}_p(V)$. So @eq:thsm-zeros gives $\langle e(TM), [M] \rangle = \sum_p \operatorname{ind}_p(V)$, and this is $\chi(M)$ by @thm:oint-poincare-hopf. The other orientation of $M$ changes the signs of both $e(TM)$ and $[M]$.
:::

The proof uses no connectedness, since @thm:oint-poincare-hopf holds for each closed manifold. For $M = S^2$ we get $\langle e(TS^2), [S^2] \rangle = \chi(S^2) = 2$. The height field of Section 3.1 shows this directly: it has two zeros of index $1$. So in the example of Section 3.5 the sign is $m = 2$, as part 4 of @prop:clsp-over-s2 says.

## Signs and numbers

*The tautological bundle.* Let $\gamma$ be the tautological line bundle over $\mathbb{C}P^1$, with its complex orientation, and orient $\mathbb{C}P^1$ as a complex manifold. For the unit vector $v$ of a line $L$ let $s(L) = \langle \mathbf{e}_0, v \rangle \, v$, the orthogonal projection of $\mathbf{e}_0 = (1, 0)$ onto $L$, where $\langle w, v \rangle = w_0 \bar{v}_0 + w_1 \bar{v}_1$. The value does not depend on the choice of $v$. It is $0$ only for $L = \mathbb{C} \mathbf{e}_1$. Near this point we use the chart $z \mapsto \mathbb{C}(z, 1)$, which is holomorphic and so positive. The section $f(z) = (z, 1)$ is a complex frame of $\gamma$, and
$$ s = \frac{\bar{z}}{1 + |z|^2} \, f(z) . $$
So $\sigma(z) = \bar{z}/(1 + |z|^2)$, and $d\sigma_0$ is $z \mapsto \bar{z}$, with the determinant $-1$ in the basis $1, i$. By @eq:thsm-zeros, $\langle e(\gamma), [\mathbb{C}P^1] \rangle = -1$. The restriction $H^2(\mathbb{C}P^n) \to H^2(\mathbb{C}P^1)$ is an isomorphism by @thm:cup-projective, and the tautological bundle of $\mathbb{C}P^n$ restricts to that of $\mathbb{C}P^1$. So, by part 1 of @prop:thsm-euler,
$$ e(\gamma) = -h \in H^2(\mathbb{C}P^n) . $$ {#eq:thsm-gamma}

The dual bundle $\gamma^*$ has the section $L \mapsto (v \mapsto v_0)$. In the chart and the dual frame it is $\sigma(z) = z$, with the determinant $+1$. So $\langle e(\gamma^*), [\mathbb{C}P^1] \rangle = 1$. This agrees with @eq:thsm-gamma: the map $v \mapsto \langle \cdot, v \rangle$ is an isomorphism from $\gamma$ onto $\gamma^*$ that is conjugate linear, so it reverses the complex orientation of each line.

*Lines in the projective plane.* Let $S = \{ z_2 = 0 \} \cong \mathbb{C}P^1$ in $\mathbb{C}P^2$. The flow $[z_0 : z_1 : z_2] \mapsto [z_0 : z_1 : z_2 + t z_0]$ has a velocity field whose normal part along $S$ is a section of $\nu_S$. In the chart $z_1 = 1$ with the coordinates $(z_0, z_2)$, the section at $(z_0, 0)$ is $z_0 \, \partial_{z_2}$. In the chart $z_0 = 1$ it is $\partial_{z_2}$, with no zero. So the only zero is $[0 : 1 : 0]$, with $\sigma(z_0) = z_0$ and the sign $+1$. Give $\nu_S \cong T\mathbb{C}P^2|_S / TS$ the complex orientation. With the complex orientations of $\nu_S$, $S$ and $\mathbb{C}P^2$, the rule @eq:thsm-normal-first holds, since a permutation of complex coordinates preserves the orientation. So $\langle e(\nu_S), [S] \rangle = 1$. G9 shows that the tube gives $S \cdot S = e(\nu_S)$ (the remark after @def:oint-euler-number). So $S \cdot S = 1$ in $\mathbb{C}P^2$. In the total space of $\gamma$ over $\mathbb{C}P^1$ the normal bundle of the zero section is $\gamma$ itself, and @eq:thsm-gamma gives $S \cdot S = -1$.

*A product.* On $S^2 \times S^2 = \mathbb{C}P^1 \times \mathbb{C}P^1$ let $V$ be the height field @eq:thsm-height in each factor. The field $(V, V)$ has the four zeros $(p, q)$ with $p, q \in \{N, S\}$. At each of them the derivative is the block matrix of two derivatives with positive determinants. So $\langle e(T(S^2 \times S^2)), [S^2 \times S^2] \rangle = 4$, and $\chi(S^2 \times S^2) = 4$ by @thm:thsm-tangent.

*Odd rank.* On $M = S^1$ the section $\theta \mapsto \sin \theta$ of the trivial line bundle has the zeros $0$ and $\pi$, with the derivatives $1$ and $-1$. So the sum in @eq:thsm-zeros is $0$, in agreement with $e(\varepsilon^1) = 0$. If $k = n$ is odd, part 3 of @prop:thsm-euler gives $2 \langle e(E), [M] \rangle = 0$. So the signs of the zeros of each transverse section add up to $0$.

::: check chk:thsm-zeros

1. If a transverse section of $E$ has no zeros, what does @thm:thsm-zeros say about $e(E)$? Compare with part 5 of @prop:thsm-euler.
2. Reverse the orientation of $E$. What happens to the orientation of $Z$ in part 2, and to both sides of part 3?
3. Let $k = n$. The section $-s$ has the same zeros as $s$. Why do the signs in @eq:thsm-zeros change by $(-1)^n$? Why does this give $\langle e(E), [M] \rangle = 0$ for odd $n$?
:::
