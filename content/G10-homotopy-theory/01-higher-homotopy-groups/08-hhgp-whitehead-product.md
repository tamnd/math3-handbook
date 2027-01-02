---
title: Smash products and the Whitehead product
---

The torus $S^1 \times S^1$ is the wedge $S^1 \vee S^1$ with one $2$-cell attached along the loop $a b a^{-1} b^{-1}$. In the same way $S^k \times S^l$ is $S^k \vee S^l$ with one $(k + l)$-cell attached. Its attaching map, composed with two maps of spheres, gives a product of homotopy classes, the Whitehead product. This section defines it and uses the Hopf invariant to show that $[\iota_n, \iota_n] \ne 0$ for even $n$.

## Smash products

::: definition def:hhgp-smash (Smash product) {lean="none: math3-lean has no tie to this label yet"}
Let $X$ and $Y$ be spaces with points $x_0$ and $y_0$, and let $X \vee Y = X \times \{ y_0 \} \cup \{ x_0 \} \times Y$. The **smash product** $X \wedge Y$ is the quotient $(X \times Y) / (X \vee Y)$, with the image of $X \vee Y$ as its base point. We write $x \wedge y$ for the image of $(x, y)$.
:::

::: proposition prop:hhgp-smash-spheres (Smash products of spheres) {lean="none: math3-lean has no tie to this label yet"}
Let $k, l \ge 1$. There is a homeomorphism $S^k \wedge S^l \to S^{k+l}$ with $\varphi_k(a) \wedge \varphi_l(b) \mapsto \varphi_{k+l}(a, b)$ for $a \in I^k$ and $b \in I^l$.
:::

::: proof
The map $\varphi_k \times \varphi_l \colon I^k \times I^l \to S^k \times S^l$ is continuous and onto, from a compact space to a Hausdorff space. So it is a closed map (@thm:tcpt-homeomorphism) and a quotient map (@prop:spq-closed-surjection). Follow it by the quotient map onto $S^k \wedge S^l$. The composite is a quotient map, and it collapses exactly $\partial I^k \times I^l \cup I^k \times \partial I^l = \partial I^{k+l}$ to one point. By @lem:hhgp-cube-sphere, $\varphi_{k+l}$ is a quotient map that does the same. So @thm:spq-quotient-universal, applied in both directions, gives the homeomorphism.
:::

For $k = 0$ let $S^0 = \{ s_0, s_1 \}$. Then $S^0 \wedge Y$ is $\{ s_1 \} \times Y$ with $(s_1, y_0)$ as base point, a copy of $Y$. With $X = S^1 = I / \partial I$, the proof above shows in the same way that $S^1 \wedge S^l \cong \Sigma S^l$. So the reduced suspension of a sphere is a smash product with $S^1$.

## The Whitehead product

We fix one convention for the attaching map. Let $m \ge 2$. The proof of @lem:hhgp-cube-sphere gives a homeomorphism $\kappa_m \colon I^m \to D^m$, $\kappa_m(s) = (\| u \|_\infty / |u|) \, u$ with $u = 2 s - \mathbb{1}$, which maps $\partial I^m$ onto $S^{m-1}$. Let $R_m$ be the rotation of $\mathbb{R}^m$ that moves $e_1$ to $\mathbb{1} / \sqrt{m}$ in the plane of these two vectors and fixes the vectors orthogonal to this plane. Put
$$ \chi_m = \kappa_m^{-1} \circ R_m \colon S^{m-1} \to \partial I^m . $$ {#eq:hhgp-chi}
It is a homeomorphism with $\chi_m(s_0) = \mathbb{1}$, the corner $(1, \ldots, 1)$.

Let $k, l \ge 1$, and let $f \colon (I^k, \partial I^k) \to (X, x_0)$ and $g \colon (I^l, \partial I^l) \to (X, x_0)$. Define $W_{f, g} \colon \partial I^{k+l} \to X$ by
$$ W_{f, g}(a, b) = \begin{cases} g(b) & \text{if } a \in \partial I^k , \\ f(a) & \text{if } b \in \partial I^l . \end{cases} $$
If both hold, both lines give $x_0$. So $W_{f, g}$ is continuous by @thm:tmap-pasting, and $W_{f, g}(\mathbb{1}) = x_0$.

::: definition def:hhgp-whitehead-product (Whitehead product) {lean="none: math3-lean has no tie to this label yet"}
Let $\alpha = [f] \in \pi_k(X, x_0)$ and $\beta = [g] \in \pi_l(X, x_0)$ with $k, l \ge 1$. The **Whitehead product** $[\alpha, \beta] \in \pi_{k+l-1}(X, x_0)$ is the class of the based map $W_{f, g} \circ \chi_{k+l} \colon S^{k+l-1} \to X$, read in $\pi_{k+l-1}$ by @lem:hhgp-cube-sphere.
:::

Homotopies of $f$ and $g$ give a homotopy of $W_{f, g}$ that keeps $\mathbb{1}$ at $x_0$. So $[\alpha, \beta]$ depends only on $\alpha$ and $\beta$.

For $k = l = 1$ let a point run once round $S^1$ from $s_0$. Then $\chi_2$ runs round the square from the corner $(1, 1)$ to $(0, 1)$, $(0, 0)$, $(1, 0)$ and back. On these four edges $W_{f, g}$ is $\bar{f}$, $\bar{g}$, $f$ and $g$. So $W_{f, g} \circ \chi_2$ is a reparametrization of $\bar{f} \cdot \bar{g} \cdot f \cdot g$, and $[\alpha, \beta] = \alpha^{-1} \beta^{-1} \alpha \beta$ is a commutator.

We now compare the definition with the attaching map of the top cell of $S^k \times S^l$. Let $f' \colon S^k \to X$ and $g' \colon S^l \to X$ be the based maps with $f = f' \circ \varphi_k$ and $g = g' \circ \varphi_l$. The map $\Phi = (\varphi_k \times \varphi_l) \circ \kappa_{k+l}^{-1} \colon D^{k+l} \to S^k \times S^l$ is a characteristic map of the top cell of $S^k \times S^l$, and it sends $S^{k+l-1}$ to $S^k \vee S^l$. For $a \in \partial I^k$ we have $(\varphi_k \times \varphi_l)(a, b) = (s_0, \varphi_l(b))$, so $W_{f, g} = (f' \vee g') \circ (\varphi_k \times \varphi_l)$ on $\partial I^{k+l}$. Hence $[\alpha, \beta]$ is the class of $(f' \vee g') \circ \Phi \circ R_{k+l}$: the attaching map of the top cell, with our convention, composed with $f' \vee g'$.

## Spaces with one top cell

The Hopf invariant needs the cohomology of spaces made by attaching cells. One lemma serves all cases of this section. Let $m \ge 2$, let $A$ be a space, let $r \ge 1$, and let $\psi_1, \ldots, \psi_r \colon \partial I^m \to A$ be maps. Let $X$ be the quotient of $A \sqcup I^m \sqcup \cdots \sqcup I^m$, with $r$ cubes, that identifies each point $s \in \partial I^m$ of the $j$-th cube with $\psi_j(s)$. Write $\Phi_j \colon I^m \to X$ for the map of the $j$-th cube, $i \colon A \to X$ for the inclusion and $\pi \colon X \to X / A$ for the quotient map. A closed set $F \subseteq A$ has the closed preimage $F \sqcup \psi_1^{-1}(F) \sqcup \cdots \sqcup \psi_r^{-1}(F)$, so $i$ is a homeomorphism onto a closed subspace. The space $X / A$ is the wedge of $r$ copies of $I^m / \partial I^m \cong S^m$. Let $\varrho_j \colon X / A \to I^m / \partial I^m$ collapse the other copies, and let $z$ generate $H^m(I^m / \partial I^m)$.

::: lemma lem:hhgp-top-cell (Attaching top cells) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
In this situation, suppose that $H_m(A) = H_{m-1}(A) = 0$.

1. The map $\pi^* \colon H^m(X / A) \to H^m(X)$ is an isomorphism, and $\varrho_1^* z, \ldots, \varrho_r^* z$ is a basis of $H^m(X / A) \cong \mathbb{Z}^r$.
2. If $k \le m - 2$ and $H_{k-1}(A)$ is free, then $i^* \colon H^k(X) \to H^k(A)$ is an isomorphism.
:::

::: proof
First, $(X, A)$ is a good pair. Let $c$ be the center of $I^m$, let $m(s) = 2 \| s - c \|_\infty$, and let $\rho_t(s) = c + \min(1 + t, 1 / m(s)) (s - c)$, with $\rho_t(c) = c$. Then $\rho_t$ fixes $\partial I^m$, it maps the shell $\{ m(s) \ge \frac12 \}$ into itself, and $\rho_1$ maps the shell onto $\partial I^m$. Let $G_t$ be the identity on $A$ and $G_t(\Phi_j(s)) = \Phi_j(\rho_t(s))$. This is a homotopy of $X$ by @cor:htpy-quotient-homotopy. Let $V$ be the union of $A$ and the images of the shells, a closed set. The homotopy $G_t$ maps $V$ into $V$ and fixes $A$, and $G_1(V) = A$. So $A$ is a deformation retract of $V$. The interior of $V$ contains the union of $A$ and the images of $\{ m(s) > \frac12 \}$, which is open and contains $A$.

By @prop:exc-good-pair-quotient, $\pi$ induces isomorphisms $H_k(X, A) \to \tilde{H}_k(X / A)$. By @eq:exc-wedge and @thm:exc-spheres, $\tilde{H}_k(X / A)$ is $\mathbb{Z}^r$ for $k = m$, with the images of the $r$ summands as basis, and $0$ for $k \ne m$. Now read the long exact sequence of the pair $(X, A)$.

1. From $H_m(A) = H_{m-1}(A) = 0$ we get that $H_m(X) \to H_m(X, A)$ is an isomorphism and $H_{m-1}(X) = 0$. So $\pi_* \colon H_m(X) \to \tilde{H}_m(X / A)$ is an isomorphism, and $H_{m-1}(X) = H_{m-1}(X / A) = 0$. By @thm:coh-uct and part 1 of @prop:coh-ext-cyclic, the evaluation $H^m(Z) \to \operatorname{Hom}(H_m(Z), \mathbb{Z})$ is a natural isomorphism for $Z = X$ and $Z = X / A$. So $\pi^*$ is an isomorphism. The class $\varrho_j^* z$ takes the value $\pm 1$ on the generator of the $j$-th summand and $0$ on the others, since $\varrho_j$ is constant on the other copies. So these classes form a basis.
2. For $k \le m - 2$ the groups $H_{k+1}(X, A)$, $H_k(X, A)$ and $H_{k-1}(X, A)$ are $0$. So $i_*$ is an isomorphism on $H_k$ and on $H_{k-1}$, and $H_{k-1}(X)$ is free. The natural isomorphisms $H^k(Z) \cong \operatorname{Hom}(H_k(Z), \mathbb{Z})$ for $Z = A, X$ now show that $i^*$ is an isomorphism.
:::

## The Hopf invariant with a sign

G5 defines the Hopf invariant up to sign (@def:cup-hopf-invariant). A sum formula needs the sign, so we fix it. Let $n \ge 2$, let $W = I^{2n-1} / \partial I^{2n-1}$ with base point $*$, so that $W \cong S^{2n-1}$ by @lem:hhgp-cube-sphere, and let $F \colon W \to S^n$ be a based map. The reduced mapping cone $C_F$ is the quotient of $S^n \sqcup (I \times W)$ that identifies $(0, w)$ with $F(w)$ and collapses $\{ 1 \} \times W \cup I \times \{ * \}$ to $s_0$. Then $C_F / S^n = \Sigma W$. We write $[t, w]$ for the points of the cone, $i \colon S^n \to C_F$ for the inclusion and $\pi \colon C_F \to \Sigma W$ for the quotient map.

The map $I \times I^{2n-1} \to I \times W$ is a quotient map by @lem:htpy-quotient-product. So $C_F$ is a space as in @lem:hhgp-top-cell with $A = S^n$, $m = 2n$ and $r = 1$. The map $\psi$ is $F$ on the face $t = 0$ and $s_0$ on the rest of the boundary. Since $n \ge 2$, the groups $H_{2n}(S^n)$, $H_{2n-1}(S^n)$ and $H_{n-1}(S^n)$ are $0$. So $i^*$ is an isomorphism on $H^n$, and $\pi^*$ is an isomorphism on $H^{2n}$. Fix a generator $z$ of $H^{2n}(\Sigma W)$ once and for all.

::: definition def:hhgp-hopf-invariant (The Hopf invariant with a sign) {lean="none: the definition uses singular cohomology, which Mathlib does not have"}
Let $a \in H^n(C_F)$ restrict to a generator of $H^n(S^n)$, and let $b = \pi^* z$. The integer $H(F)$ with $a \smile a = H(F) \, b$ is the Hopf invariant of $F$. For $f \colon (I^{2n-1}, \partial I^{2n-1}) \to (S^n, s_0)$ we put $H(f) = H(\hat{f})$, where $\hat{f} \colon W \to S^n$ is the induced map.
:::

The other choice of $a$ is $-a$, which has the same square, so $H(F)$ depends only on $F$ and $z$.

This $H$ is the Hopf invariant of G5 up to sign. Let $h = F \circ \bar{\varphi}_{2n-1}^{-1} \colon S^{2n-1} \to S^n$, and let $C'_h = S^n \cup_h D^{2n}$ be the space of G5. Write the points of $D^{2n}$ as $(1 - t) y$ with $y \in S^{2n-1}$. The rule $(1 - t) y \mapsto [t, \bar{\varphi}_{2n-1}^{-1}(y)]$ and the identity of $S^n$ give a map $Q \colon C'_h \to C_F$. On the quotients, $Q$ induces the map $p \colon S W \to \Sigma W$ of @prop:hhgp-reduced-unreduced, after the homeomorphism $D^{2n} / S^{2n-1} \cong S W$ given by $u = 2t - 1$. Here $W$ is a CW complex with the cells $*$ and $e^{2n-1}$, so $p$ is a homotopy equivalence. By @lem:hhgp-top-cell for $C'_h$, with the cube $\kappa_{2n}$, the class $Q^* b$ generates $H^{2n}(C'_h)$, and $Q^* a$ restricts to a generator of $H^n(S^n)$. So $Q^*(a \smile a) = H(F) \, Q^* b$ shows $H(F) = \pm H(h)$ in the sense of G5. In particular, $H(F) \ne 0$ implies that $F$ is not nullhomotopic, by @prop:cup-hopf-basic.

For $n = 2$ identify $\mathbb{C}P^1$ with $S^2$ by a homeomorphism that sends $[1 : 0]$ to $s_0$, so that the Hopf map $\eta$ of @eq:hhgp-hopf-map is based. By @thm:cup-hopf-map, $H(\eta) = \pm 1$, and we choose $z$ for $n = 2$ so that $H(\eta) = 1$. A map $S^{2n-1} \to S^n$ that is not based has a Hopf invariant too. Its free class holds a based map, and since $S^n$ is simply connected, @prop:hhgp-free-classes says that this free class is one based class. By the invariance in @prop:hhgp-hopf-homomorphism below, all maps of that class have the same $H$.

## The Hopf invariant of a Whitehead product

::: proposition prop:hhgp-whitehead-hopf (The Whitehead square of the identity) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $n \ge 2$ be even. Then $H([\iota_n, \iota_n]) = \pm 2$.
:::

The text proves $\pm 2$ only. The sign depends on the choices of $\chi_{2n}$ and of $z$, and we do not compute it.

::: proof
Let $w = W_{\varphi_n, \varphi_n} \circ \chi_{2n}$ and let $C'_w = S^n \cup_w D^{2n}$, with the inclusion $i$ and the quotient map $\pi_C$. Let $P = S^n \times S^n$ with $A = S^n \vee S^n$, and let $\nabla \colon S^n \vee S^n \to S^n$ be the identity on each copy. By the proof of @prop:hhgp-smash-spheres, $P$ is the quotient of $A \sqcup I^{2n}$ by the map $\varphi_n \times \varphi_n$. Define $\Psi \colon P \to C'_w$ as $i \circ \nabla$ on $A$ and as $s \mapsto R_{2n}^{-1} \kappa_{2n}(s) \in D^{2n}$ on the cube. For $s \in \partial I^{2n}$ the point $y = R_{2n}^{-1} \kappa_{2n}(s)$ has $\chi_{2n}(y) = s$, so it is glued to $w(y) = \nabla((\varphi_n \times \varphi_n)(s))$. The two rules agree, and $\Psi$ is continuous by @thm:spq-quotient-universal.

Both $P$ and $C'_w$ are spaces as in @lem:hhgp-top-cell with $m = 2n$ and $r = 1$. Here $H_k(S^n \vee S^n) = 0$ for $k = 2n, 2n - 1$ by @eq:exc-wedge, since $n \ge 2$. The map $\Psi$ induces a homeomorphism $\bar{\Psi} \colon P / A \to C'_w / S^n$, since both are $I^{2n} / \partial I^{2n}$. Let $b = \pi_C^* z'$ for a generator $z'$. Then $\Psi^* b = \pi_P^* \bar{\Psi}^* z'$ generates $H^{2n}(P)$ by part 1 of the lemma.

Let $u$ generate $H^n(S^n)$, let $x = p_1^* u$ and $y = p_2^* u$ for the projections $p_1, p_2$, and let $j_1, j_2 \colon S^n \to P$ be the inclusions as $S^n \times \{ s_0 \}$ and $\{ s_0 \} \times S^n$. By @thm:cup-kunneth, $x$ and $y$ form a basis of $H^n(P)$, the class $x y = u \times u$ generates $H^{2n}(P)$, and $x^2 = p_1^*(u^2) = 0$, $y^2 = 0$. The map $(j_1^*, j_2^*)$ sends $x$ to $(u, 0)$ and $y$ to $(0, u)$. Let $a$ restrict to $u$ on $S^n$. Since $\Psi j_1 = \Psi j_2 = i$, we get $j_1^* \Psi^* a = j_2^* \Psi^* a = u$, so $\Psi^* a = x + y$. As $n$ is even, $y x = (-1)^{n^2} x y = x y$ by @thm:cup-commutative. So
$$ \Psi^*(a \smile a) = (x + y)^2 = 2 x y . $$
With $a \smile a = H b$ and $\Psi^* b = \pm x y$ this gives $H = \pm 2$ for the invariant of G5. By the comparison above, $H(w) = \pm 2$.
:::

After Chapters 2 and 3: the Hopf bundle gives $\pi_3(S^2) \cong \pi_3(S^3)$, and Section 3.5 gives $\pi_3(S^3) \cong \mathbb{Z}$. Since $H(\eta) = 1$, $H$ is then an isomorphism, and the proposition gives $[\iota_2, \iota_2] = \pm 2 \eta$.

## The Hopf invariant is a homomorphism

Let $F, F' \colon W \to S^n$ be based maps and $\Theta \colon C_F \to C_{F'}$ a map with $\Theta \circ i = i$. Then $\Theta$ maps $S^n$ to $S^n$, so it induces $\bar{\Theta} \colon \Sigma W \to \Sigma W$ with $\bar{\Theta} \pi = \pi \Theta$.

::: lemma lem:hhgp-cone-map (Maps of mapping cones) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
In this situation, if $\bar{\Theta}^* z = d z$, then $H(F) = d \, H(F')$.
:::

::: proof
Let $a'$ and $b' = \pi^* z$ be the classes of $C_{F'}$. Then $i^* \Theta^* a' = i^* a'$ generates $H^n(S^n)$, so $\Theta^* a' = \pm a$, because $i^*$ is an isomorphism. Also $\Theta^* b' = \Theta^* \pi^* z = \pi^* \bar{\Theta}^* z = d b$. So $a \smile a = \Theta^*(a' \smile a') = H(F') \, \Theta^* b' = d \, H(F') \, b$.
:::

::: proposition prop:hhgp-hopf-homomorphism (The Hopf invariant is a homomorphism) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $n \ge 2$. Then $H(f)$ depends only on the class of $f$ in $\pi_{2n-1}(S^n, s_0)$, and $H \colon \pi_{2n-1}(S^n, s_0) \to \mathbb{Z}$ is a homomorphism.
:::

::: proof
*Invariance.* Let $K \colon W \times I \to S^n$ be a based homotopy from $F$ to $F'$. Define $\Theta \colon C_F \to C_{F'}$ as the identity on $S^n$, as $[t, w] \mapsto K(w, 2t)$ for $t \le \frac12$, and as $[t, w] \mapsto [2t - 1, w]$ for $t \ge \frac12$. At $t = 0$ the first rule gives $F(w)$, at $t = \frac12$ both give $F'(w) = [0, w]$, and the collapsed set goes to $s_0$. So $\Theta$ is well defined and continuous. It induces $\bar{\Theta}(t \wedge w) = \max(2t - 1, 0) \wedge w$, which is homotopic to the identity by $t \wedge w \mapsto \max(\frac{t - \lambda / 2}{1 - \lambda / 2}, 0) \wedge w$. So $\bar{\Theta}^* z = z$, and $H(F) = H(F')$ by @lem:hhgp-cone-map.

*Sum.* Let $f$ and $g$ represent two classes, with $F = \hat{f}$ and $G = \hat{g}$. By the proof of @prop:hhgp-spheres, $\widehat{f + g} = (F \vee G) \circ p$ for the pinch map $p \colon W \to W \vee W$, and $r_j \circ p$ is based homotopic to the identity for $j = 1, 2$. Let $Y$ be $S^n$ with two reduced cones on $W$ attached by $F$ and by $G$. It is a space as in @lem:hhgp-top-cell with $r = 2$, and $Y / S^n = \Sigma W \vee \Sigma W$. Let $b_j = \pi_Y^* \varrho_j^* z$, a basis of $H^{2n}(Y)$, and let $a_Y$ restrict to a generator $u$ of $H^n(S^n)$. Write $a_Y \smile a_Y = x b_1 + y b_2$.

Let $k_F \colon C_F \to Y$ be the inclusion of the first cone. Then $\pi_Y k_F = \iota_1 \pi$ for the inclusion $\iota_1$ of the first copy of $\Sigma W$. So $k_F^* b_1 = \pi^* (\varrho_1 \iota_1)^* z = b$ and $k_F^* b_2 = 0$, since $\varrho_2 \iota_1$ is constant. Also $k_F^* a_Y$ restricts to $u$. So applying $k_F^*$ to the square gives $x = H(F)$, and in the same way $y = H(G)$.

Let $\Theta \colon C_{(F \vee G) \circ p} \to Y$ be the identity on $S^n$ and $[t, w] \mapsto [t, w']$ in the $j$-th cone when $p(w) = w'$ lies in the $j$-th copy. It induces $\bar{\Theta}(t \wedge w) = t \wedge p(w)$, so $\varrho_j \bar{\Theta}$ is $t \wedge w \mapsto t \wedge r_j p(w)$, which is homotopic to the identity. So $\Theta^* b_j = b$ for $j = 1, 2$, and $\Theta^* a_Y$ restricts to $u$. Applying $\Theta^*$ to the square gives $H(f + g) \, b = (x + y) \, b$. So $H(f + g) = H(f) + H(g)$.
:::

The proof follows the idea of [@hatcher2002, Proposition 4B.1], with the reduced cones in place of cells.

::: corollary cor:hhgp-z-summand (A summand Z) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $n \ge 2$ be even. Then $\pi_{2n-1}(S^n)$ has a direct summand isomorphic to $\mathbb{Z}$.
:::

::: proof
The image of $H$ is a subgroup $d \mathbb{Z}$ of $\mathbb{Z}$, and it contains $\pm 2$ by @prop:hhgp-whitehead-hopf. So $d = 1$ or $d = 2$, and $H / d$ is a homomorphism onto $\mathbb{Z}$. Choose $\gamma$ with $H(\gamma) = d$. Then each $\alpha$ is $(\alpha - k \gamma) + k \gamma$ with $k = H(\alpha) / d$, and $\pi_{2n-1}(S^n) = \ker H \oplus \mathbb{Z} \gamma$ with $\mathbb{Z} \gamma \cong \mathbb{Z}$.
:::

This is [@hatcher2002, Corollary 4B.2].

## Composites

::: lemma lem:hhgp-hopf-composite (Composing with a map of degree d) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $n \ge 2$, let $F \colon W \to S^n$ be a based map, and let $G \colon W \to W$ be a based map of degree $d$. Then $H(F \circ G) = d \, H(F)$.
:::

::: proof
The identity of $S^n$ and $[t, w] \mapsto [t, G(w)]$ give a map $\Theta \colon C_{F \circ G} \to C_F$. It is well defined, since $[0, w] \sim F(G(w))$ goes to $[0, G(w)] \sim F(G(w))$, and $G(*) = *$. It induces $\bar{\Theta} = \Sigma G$. Let $S G[w, u] = [G(w), u]$ on $S W$. Then $p \circ S G = \Sigma G \circ p$ for the homotopy equivalence $p$ of @prop:hhgp-reduced-unreduced, and $S G$ has degree $d$ by part 5 of @thm:cell-degree-properties. By @thm:coh-uct it multiplies $H^{2n}(S W)$ by $d$. So $p^* (\Sigma G)^* z = d \, p^* z$, and $(\Sigma G)^* z = d z$, since $p^*$ is an isomorphism. Now apply @lem:hhgp-cone-map.
:::

Since every class $b$ in this text comes from the one generator $z$, the lemma gives an equality. With independent choices of $b$ for the two cones, as in G5, it gives $H(F \circ G) = \pm d \, H(F)$. The lemma is [@hatcher2002, Section 4.B, Exercise 1].

::: example ex:hhgp-hopf-ab (The maps [z^a : w^b])
Let $a, b \ge 1$ and $g_{a,b}(z, w) = [z^a : w^b]$ on $S^3 \subseteq \mathbb{C}^2$. Then $g_{a,b} = \eta \circ k_{a,b}$ with $k_{a,b}(z, w) = (z^a, w^b) / |(z^a, w^b)|$, and $k_{a,b}(s_0) = s_0$. We show $\deg k_{a,b} = a b$, so that $H(g_{a,b}) = a b \, H(\eta) = a b$ by @lem:hhgp-hopf-composite.

One rule gives the homotopies. Let $P_0, P_1 \colon S^m \to \mathbb{R}^{m+1} \setminus 0$ be maps, and split the coordinates into blocks. Suppose that for each point, each block of $P_1$ is a positive multiple of the same block of $P_0$, or both blocks are $0$. Then $(1 - \lambda) P_0 + \lambda P_1$ is never $0$, so $P_0 / |P_0|$ and $P_1 / |P_1|$ are homotopic.

Let $e_a(z) = z^a$ on $S^1$, of degree $a$ by the example after @lem:cell-local-sum. On $S^2 \subseteq \mathbb{C} \times \mathbb{R}$ the suspension of G5 is $S e_a(z, x) = (|z|^{1-a} z^a, x)$, with the value $(0, x)$ at $z = 0$. The rule with the blocks $z$ and $x$ shows that $m_a(z, x) = (z^a, x) / |(z^a, x)|$ is homotopic to $S e_a$, so $\deg m_a = a$ by part 5 of @thm:cell-degree-properties. On $S^3 \subseteq \mathbb{C} \times \mathbb{R} \times \mathbb{R}$, with $w = x + i y$, the suspension $S m_a$ has blocks that are positive multiples of $z^a$, $x$ and $y$. The rule shows $k_{a,1} \simeq S m_a$, so $\deg k_{a,1} = a$. With $\tau(z, w) = (w, z)$ we have $k_{1,b} = \tau k_{b,1} \tau$, so $\deg k_{1,b} = (\deg \tau)^2 \, b = b$. Finally $k_{a,1} \circ k_{1,b}$ has the blocks $z$ and $w$ equal to positive multiples of $z^a$ and $w^b$. So $k_{a,b} \simeq k_{a,1} \circ k_{1,b}$, and $\deg k_{a,b} = a b$.
:::

::: check chk:hhgp-whitehead-product
1. Show that $S^1 \wedge S^1$ is a sphere, and describe the image of $S^1 \vee S^1$.
2. Use @prop:hhgp-hopf-homomorphism and @ex:hhgp-hopf-ab to find $H(g_{2,3} + \eta)$.
3. Why does the proof of @prop:hhgp-whitehead-hopf need $n$ even? What does @prop:cup-hopf-basic say for odd $n$?
:::
