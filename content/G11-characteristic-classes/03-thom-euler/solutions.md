---
title: Solutions
---

## Check yourself

::: answer chk:thsm-opening

1. Near $N$ the field $-v$ is $y$ plus terms of order $2$, and near $S$ it is $-y$ plus such terms. The derivatives are $I$ and $-I$, and in dimension $2$ both have the determinant $1$. So both indices are $1$ again, and the sum is $2$.
2. No. By @prop:thsm-index, which allows continuous sections, the indices of a field with finitely many zeros add up to $\langle e(TS^2), [S^2] \rangle = 2$. One zero of index $1$ gives the sum $1$.
3. The inner product of $\mathbb{H} = \mathbb{R}^4$ is $\langle a, b \rangle = \operatorname{Re}(a \bar{b})$. So $\langle x i, x j \rangle = \operatorname{Re}(x i \bar{j} \bar{x}) = \operatorname{Re}(x (-k) \bar{x})$, since $i \bar{j} = -i j = -k$. The quaternion $-k$ has the real part $0$, so $x(-k)\bar{x}$ has the real part $0$ too, as the text shows.
:::

::: answer chk:thsm-orientation

1. We have $\tau = N \circ \sigma$ with $N(v) = -v$. So $\langle a, [\tau] \rangle = \langle N^* a, [\sigma] \rangle = -\langle a, [\sigma] \rangle = -1$, by @lem:thsm-linear with $\det N = -1$.
2. The complex basis $w_1 = 1$ gives the positive real basis $(1, i)$, and the complex basis $w_1 = i$ gives $(i, i \cdot i) = (i, -1)$, which is positive too. The basis $(i, 1)$ is $(1, i)$ with its two vectors exchanged, so it is negative.
3. First, $w_1(E \oplus E) = 2 w_1(E) = 0$ by the Whitney formula, and @prop:swhc-orientable applies. Second, a local trivialization $h$ of $E$ gives the trivialization $h \oplus h$ of $E \oplus E$, whose transition functions are $g \oplus g$ with the determinant $(\det g)^2 > 0$. Item 3 of @prop:thsm-orientation-forms applies.
:::

::: answer chk:thsm-thom

1. It is $\mathrm{pr}_2^* a_k$, for the map $\mathrm{pr}_2 \colon (B \times \mathbb{R}^k, B \times (\mathbb{R}^k \setminus 0)) \to (\mathbb{R}^k, \mathbb{R}^k \setminus 0)$ and the standard orientation. On each fibre this class restricts to $a_k = u_b$, so the uniqueness in @thm:thsm-thom gives the claim.
2. By @thm:thsm-thom, $H^i(E, E_0) \cong H^{i-2}(S^2)$. This is $\mathbb{Z}$ for $i = 2$ and $i = 4$, and $0$ otherwise.
3. The space $M$ deformation retracts onto the zero section $S^1$. The space $M_0$ deformation retracts onto the vectors of length $1$, which form one circle that runs twice round the zero section. So $H^0(M) \to H^0(M_0)$ is an isomorphism, and $H^1(M) \to H^1(M_0)$ is the multiplication by $2$ on $\mathbb{Z}$, which is injective. The exact sequence of the pair gives $H^1(M, M_0) = 0$. The theorem gives a Thom class with coefficients in $\mathbb{Z}$ only for an oriented bundle, and $M$ is not orientable. Part 3 of the theorem uses $\mathbb{Z}/2$ only.
:::

::: answer chk:thsm-euler

1. $e(E \oplus E) = e(E) \cup e(E)$ by part 4. The bundle $\varepsilon^2$ has a section without zeros, so $e(\varepsilon^2) = 0$ by part 5, and $e(E \oplus \varepsilon^2) = e(E) \cup 0 = 0$.
2. Part 5 gives $e(E) = 0$, and part 6 gives $u_E \cup u_E = \varphi(e(E)) = \varphi(0) = 0$.
3. It uses that $s$ maps $B$ into $E_0$. So $j s$ factors through the pair $(E_0, E_0)$, whose cohomology is $0$.
:::

::: answer chk:thsm-gysin

1. The bundle has a section without zeros, so $e(E) = 0$, and each map $\cup e(E)$ is $0$. The sequence breaks into the short exact sequences $0 \to H^i(B) \to H^i(B \times S^{k-1}) \to H^{i-k+1}(B) \to 0$. This agrees with the product formula for $B \times S^{k-1}$.
2. Write $e(E) = m \sigma$, with $\langle \sigma, [S^2] \rangle = 1$. In @eq:thsm-sphere-split, $C^1 = 0$ and $K^1$ is the kernel of the multiplication by $m$ from $H^0(S^2)$ to $H^2(S^2)$, which is $0$. So $H^1(S(E)) = 0$. Also $C^3 = H^3(S^2) = 0$ and $K^3 = \ker \bigl( H^2(S^2) \to H^4(S^2) \bigr) = \mathbb{Z}$, so $H^3(S(E)) \cong \mathbb{Z}$.
3. The part of the sequence is $H^{2n+1}(S^{2n+1}) \to H^{2n}(\mathbb{C}P^n) \to H^{2n+2}(\mathbb{C}P^n) \to H^{2n+2}(S^{2n+1}) = 0$. The first group is $\mathbb{Z}$, so the map $\cup e$ need not be injective, and the sequence shows only that $H^{2n+2}$ is a quotient of $H^{2n}$. The cells fill the gap: $\mathbb{C}P^n$ has no cells above the dimension $2n$, so @prop:cell-cpn and @thm:coh-uct give $H^j(\mathbb{C}P^n) = 0$ for $j > 2n$.
:::

::: answer chk:thsm-zeros

1. Then $Z$ is empty, and $e(E) = \tau_Z = 0$ by part 3 and @prop:thsm-dual-class. Part 5 of @prop:thsm-euler gives the same result for every continuous section without zeros, over every base.
2. The isomorphism $\nu \cong E|_Z$ is the same, so the orientation of $\nu$ changes. By @eq:thsm-normal-first the orientation of $Z$ changes too. Both sides of part 3 change their signs: $e(E)$ by part 2 of @prop:thsm-euler, and $i_*[Z]$ by the new orientation.
3. The derivative of $-s$ at $z$ is $-ds_z$, and $\det(-L) = (-1)^n \det L$ for a linear map $L$ of spaces of dimension $n$. The section $-s$ is transverse too. So part 4 for $s$ and for $-s$ gives $\langle e(E), [M] \rangle = (-1)^n \langle e(E), [M] \rangle$. For odd $n$ this gives $2 \langle e(E), [M] \rangle = 0$, so the number is $0$.
:::

::: answer chk:thsm-mod-two

1. A section without zeros gives $e_2(E) = 0$, by part 5 of @prop:thsm-euler, which holds for $e_2$. But $e_2(E) = w_k(E) \neq 0$ by @prop:thsm-top-class.
2. Orient $M$ and $TM$. Part 3 of @prop:thsm-euler gives $2 e(TM) = 0$, since $n$ is odd. The group $H^n(M; \mathbb{Z})$ has no torsion, so $e(TM) = 0$. Then $w_n(TM) = \rho \, e(TM) = 0$ by @prop:thsm-top-class.
3. It is used to show that $S^n$ is connected, so that $H^0(S^n; \mathbb{Z}/2) = \mathbb{Z}/2$ and $p^*$ is onto. The space $\mathbb{R}P^0$ is a point, and $\gamma^1_0$ is the line $\mathbb{R}$ over it. Then $S(\gamma^1_0) = S^0$ has two points, $p^*$ is not onto, and $e_2(\gamma^1_0) = 0$, since the bundle has a section without zeros. Then $e_2 = \alpha$ is false, but $\alpha = 0$ in $H^1(\mathrm{pt})$, so the formula $e_2 = w_1$ still holds.
:::

::: answer chk:thsm-obstruction

1. The proof uses $n \geq 2$ in four places. First, $[S^{n-1}] = \partial \iota_n$ generates $H_{n-1}(S^{n-1})$. Second, in @lem:thsm-local-degree the boundary map of $(\mathbb{R}^n, \mathbb{R}^n \setminus 0)$ is injective in degree $n$. Third, the proof of @lem:thsm-difference shows that the class $\mu$ generates $H_{n-1}(\partial W)$, and it uses that $S^{n-1}$ is path connected. Fourth, in Step 4 the Hopf degree theorem needs $n - 1 \geq 1$. For $n = 1$ the theorem is true for a simple reason. An oriented line bundle has a continuous choice of a positive unit vector in each fibre. So it has a section without zeros, and then $e(E) = 0$ by part 5 of @prop:thsm-euler. So both conditions always hold.
2. If $n = 1$, then $X$ is a discrete set, and we choose a nonzero vector in each fibre. If $n \geq 2$, then $X = X^{n-1}$. Give $E$ a metric, by @prop:clsp-cw-paracompact and @prop:clsp-metric. The construction of sections over $Q$ after @lem:thsm-cells gives a unit section over $X^{n-1} = X$. That construction does not use the orientation.
3. The sphere $S^2$ is a CW complex of dimension $2$, so @thm:thsm-obstruction gives a section without zeros. As in the example of plane bundles that are trivial in Section 3.8, the unit section $s$ and the vector $s^\perp$ form a frame, so $E$ is trivial.
:::

::: answer chk:thsm-computing

1. By @prop:thsm-index the Euler number is $-3$. So $E \cong E_f$ for a map $f$ of degree $-3$, with the orientation of $E$, by part 2 of @prop:clsp-over-s2 and @eq:thsm-clutching. Without orientations, $E$ is also isomorphic to the bundle with the number $3$.
2. Here $\cup e = 0$, so $C^i = H^i(\mathbb{C}P^2)$ and $K^i = H^{i-1}(\mathbb{C}P^2)$. This gives $\mathbb{Z}$ in each of the degrees $0$ to $5$. The product $\mathbb{C}P^2 \times S^1$ has the same groups.
3. It is used in two places. First, @thm:coh-uct gives $H^2(M_g) \cong \operatorname{Hom}(H_2(M_g), \mathbb{Z})$ because $H_1(M_g)$ is free, so that $\sigma$ exists and $e(TM_g) = (2 - 2g) \sigma$. Second, the short exact sequences @eq:thsm-sphere-split split because the groups $K^i$ are free, as subgroups of free groups of finite rank.
:::

## Exercises

::: solution exr:thsm-torus
(a) The translations of $\mathbb{R}^2$ by $\mathbb{Z}^2$ have the derivative $I$. So the constant field $\mathbf{e}_1$ on $\mathbb{R}^2$ gives a smooth field on $T^2$, and it has no zeros. The translations also preserve the standard orientation, so $T^2$ is oriented. By part 5 of @prop:thsm-euler, $e(TT^2) = 0$.

The second way. The torus is the surface $M_1$, and by @prop:cell-surfaces it has $H_*(T^2) = (\mathbb{Z}, \mathbb{Z}^2, \mathbb{Z})$, so $\chi(T^2) = 1 - 2 + 1 = 0$. By @thm:thsm-tangent, $\langle e(TT^2), [T^2] \rangle = 0$. The group $H_1(T^2)$ is free, so @thm:coh-uct shows that evaluation on $[T^2]$ is an isomorphism $H^2(T^2) \to \mathbb{Z}$. Hence $e(TT^2) = 0$.

(b) On $S^1 \subseteq \mathbb{C}$ the field $x \mapsto i x$ is tangent and has the length $1$. So it is a frame, and $TS^1 \cong S^1 \times \mathbb{R}$. The tangent bundle of a product is the sum of the pullbacks of the tangent bundles of the factors. So $TT^n \cong \mathrm{pr}_1^* TS^1 \oplus \cdots \oplus \mathrm{pr}_n^* TS^1$, and each summand is trivial. The frame is $V_l(x_1, \dots, x_n) = (0, \dots, i x_l, \dots, 0)$ for $l = 1, \dots, n$.

(c) The field $V(x, y) = (i x, 0)$ on $S^1 \times M$ is tangent and has no zeros. So $e(T(S^1 \times M)) = 0$ by part 5 of @prop:thsm-euler. The product $S^1 \times M$ is closed and oriented, and @thm:thsm-tangent gives $\chi(S^1 \times M) = \langle 0, [S^1 \times M] \rangle = 0$.
:::

::: solution exr:thsm-dual-line
(a) Multiplication by $i$ is an isometry of $g'$: $g'(i v, i w) = g(i v, i w) + g(-v, -w) = g'(v, w)$. So $g'(i v, w) = g'(i i v, i w) = -g'(v, i w)$. With this,
$$ h(i v, w) = g'(i v, w) + i \, g'(i v, i w) = -g'(v, i w) + i \, g'(v, w) = i \, h(v, w) , $$
$$ h(v, i w) = g'(v, i w) - i \, g'(v, w) = -i \, h(v, w) . $$
The function $h$ is real bilinear, so it is complex linear in $v$ and conjugate linear in $w$. With $v = w$ the identity $g'(i w, w) = -g'(w, i w)$ and the symmetry of $g'$ give $g'(w, i w) = 0$. So $h(w, w) = g'(w, w) > 0$ for $w \neq 0$. The formulas are continuous on $E \oplus E$.

(b) Let $f$ be a local complex frame of $E$, and let $f^*$ be the dual frame of $E^*$, with $f^*(f) = 1$. Then $h(\cdot, f) = |f|^2 f^*$ with $|f|^2 = h(f, f) > 0$, and by (a)
$$ \Phi(c f) = h(\cdot, c f) = \bar{c} \, |f|^2 f^* \qquad (c \in \mathbb{C}) . $$
In these frames $\Phi$ is $c \mapsto |f|^2 \bar{c}$. This map is a real linear isomorphism, and its inverse is continuous too. So $\Phi$ is an isomorphism of real bundles. It maps the positive basis $f, i f$ of $E_b$ to $|f|^2 f^*, -i |f|^2 f^*$. The basis $f^*, -i f^*$ of $E^*_b$ is negative, since the basis $f^*, i f^*$ is positive, and the factor $|f|^2 > 0$ does not change this. So $\Phi$ reverses the orientations. Let $\overline{E^*}$ be $E^*$ with the other orientation. Then $\Phi \colon E \to \overline{E^*}$ preserves the orientations, and parts 1 and 2 of @prop:thsm-euler give $e(E) = e(\overline{E^*}) = -e(E^*)$.

(c) Section 3.6 gives $e(\gamma) = -h$ over $\mathbb{C}P^1$, and $\langle e(\gamma^*), [\mathbb{C}P^1] \rangle = 1$, so $e(\gamma^*) = h = -e(\gamma)$. The remark after @eq:thsm-gamma uses the same map $\Phi$ for the standard Hermitian product.
:::

::: solution exr:thsm-rank-three
By part 3 of @prop:thsm-euler, $2 e(E) = 0$. So $e(E)$ is $0$ or an element of order $2$ of $H^k(B; \mathbb{Z})$, and the second case does not occur. For the examples, $k = 3$. The group $H^3(S^3) = \mathbb{Z}$ has no torsion. By @prop:cell-rpn, $H_3(\mathbb{R}P^3) = \mathbb{Z}$ and $H_2(\mathbb{R}P^3) = 0$, so @thm:coh-uct gives $H^3(\mathbb{R}P^3; \mathbb{Z}) \cong \mathbb{Z}$. By @thm:cup-projective, $H^3(\mathbb{C}P^n) = 0$. In all three cases $e(E) = 0$.
:::

::: solution exr:thsm-product
(a) The space $S(\varepsilon^3)$ over $S^3$ is $S^3 \times S^2$, and $p$ is the first projection. The bundle has a section without zeros, so $e = 0$, and as in the first question of @chk:thsm-gysin the sequence breaks into short exact sequences
$$ 0 \to H^i(S^3) \xrightarrow{\ p^*\ } H^i(S^3 \times S^2) \xrightarrow{\ p_!\ } H^{i-2}(S^3) \to 0 . $$
The groups on the right are free, so the sequences split. This gives $\mathbb{Z}$ in the degrees $0, 2, 3, 5$ and $0$ in the other degrees. Here $p^*$ gives the generators in the degrees $0$ and $3$. The generators in the degrees $2$ and $5$ map to the generators of $H^0(S^3)$ and $H^3(S^3)$ under $p_!$.

(b) Now $k = 4$, $S(\varepsilon^4) = S^2 \times S^3$, and the sequences are $0 \to H^i(S^2) \to H^i(S^2 \times S^3) \to H^{i-3}(S^2) \to 0$. They give $\mathbb{Z}$ in the degrees $0, 2, 3, 5$ again. Here $p^*$ gives the generators in the degrees $0$ and $2$, and $p_!$ detects those in the degrees $3$ and $5$. So the groups agree, but the roles of the generators in degree $2$ and degree $3$ are exchanged.
:::

::: solution exr:thsm-stable
(a) Let $\Psi \colon F \oplus \varepsilon^1 \to E$ be an isomorphism. The section $b \mapsto (0, 1)$ of $F \oplus \varepsilon^1$ has no zeros, so $\Psi$ of it is a section of $E$ without zeros. By part 5 of @prop:thsm-euler, $e(E) = 0$.

(b) Take $E = TS^2$ and $F = \varepsilon^2$. By part 4 of @prop:clsp-over-s2, $TS^2 \oplus \varepsilon^1 \cong \varepsilon^3 = \varepsilon^2 \oplus \varepsilon^1$. But $\langle e(TS^2), [S^2] \rangle = 2$ by @thm:thsm-tangent, and $e(\varepsilon^2) = 0$. In contrast, $w(E \oplus \varepsilon^1) = w(E)$ by the Whitney formula.

(c) By @thm:thsm-tangent, $\langle e(TS^n), [S^n] \rangle = \chi(S^n) = 1 + (-1)^n$. This is $2$ for even $n$, and then (a) shows that $TS^n$ does not split off a trivial line. For odd $n$ the class is $0$, and (a) gives nothing. In fact the field $x \mapsto i x$ on $S^n \subseteq \mathbb{C}^{(n+1)/2}$ splits off a trivial line.
:::

::: solution exr:thsm-unit-sphere
Let $\sigma$ generate $H^n(S^n)$ with $\langle \sigma, [S^n] \rangle = 1$. By @thm:thsm-tangent, $e(TS^n) = \chi(S^n) \sigma = (1 + (-1)^n) \sigma$. The groups of $S^n$ are free, so @eq:thsm-sphere-split with $k = n$ gives $H^i(S) \cong C^i \oplus K^i$. The only map $\cup e$ that can be nonzero is the multiplication by $\chi = 1 + (-1)^n$ from $H^0(S^n)$ to $H^n(S^n)$.

The groups $C^i$ are the cokernels of the maps into $H^i(S^n)$. So $C^0 = \mathbb{Z}$, $C^n = \mathbb{Z}/\chi$, and $C^i = 0$ otherwise. Here $\mathbb{Z}/0 = \mathbb{Z}$. The groups $K^i$ are the kernels of the maps out of $H^{i-n+1}(S^n)$. So $K^{n-1} = \ker(\chi)$ on $\mathbb{Z}$, $K^{2n-1} = H^n(S^n) = \mathbb{Z}$, and $K^i = 0$ otherwise. Since $n \geq 2$, the degrees $0$, $n - 1$, $n$ and $2n - 1$ are different.

For even $n$, $\chi = 2$. Then $H^{n-1}(S) = 0$ and $H^n(S) = \mathbb{Z}/2$, with $\mathbb{Z}$ in the degrees $0$ and $2n - 1$. For odd $n$, $\chi = 0$. Then $H^{n-1}(S) = \mathbb{Z}$ and $H^n(S) = \mathbb{Z}$, with $\mathbb{Z}$ in the degrees $0$ and $2n - 1$ again. For $n = 2$ we get $(\mathbb{Z}, 0, \mathbb{Z}/2, \mathbb{Z})$. These are the groups of $S(TS^2) \cong \mathbb{R}P^3$ in Section 3.5.
:::

::: solution exr:thsm-top-sum
(a) By the Whitney formula, $w_{k+l}(E \oplus F) = \sum_{i + j = k + l} w_i(E) \, w_j(F)$. Since $w_i(E) = 0$ for $i > k$ and $w_j(F) = 0$ for $j > l$, only the term $i = k$, $j = l$ remains. The second way: by @prop:thsm-top-class and part 4 of @prop:thsm-euler for $e_2$, $w_{k+l}(E \oplus F) = e_2(E \oplus F) = e_2(E) \cup e_2(F) = w_k(E) \, w_l(F)$.

(b) By (a) and $w_1(\gamma^1_n) = \alpha$, induction gives $w_m(m \gamma) = \alpha^m$. For $m \leq n$ this class is not $0$, by @thm:cup-projective. So $e_2(m \gamma) \neq 0$, and by part 5 of @prop:thsm-euler for $e_2$ there is no section without zeros. Let $m > n$. For $L \in \mathbb{R}P^n$ with a unit vector $v$, the vectors $v_l \, v$ for $l = 0, \dots, n$ do not depend on the sign of $v$, and they are not all $0$. So $L \mapsto (v_0 v, \dots, v_n v, 0, \dots, 0)$ is a section of $m \gamma$ without zeros.

(c) By @prop:thsm-top-class, $w_n(E) = \rho \, e(E)$. The class $\rho [M]$ restricts to the nonzero element of $H_n(M, M \setminus x; \mathbb{Z}/2)$ at each point, so it is the fundamental class modulo $2$ of part 2 of @thm:pdual-fundamental-class. Reduction modulo $2$ commutes with evaluation, already on cochains. So $\langle w_n(E), [M] \rangle = \langle \rho \, e(E), \rho [M] \rangle = \rho \langle e(E), [M] \rangle$. Over $S^2$ the bundle $E_m$ of Section 3.9 has $w_2(E_m) = 0$ exactly if $m$ is even. An example is $TS^2$, with $m = 2$, in agreement with $w(TS^2) = 1$.
:::

::: solution exr:thsm-antiholomorphic
(a) By the computation before @eq:thsm-riemann, a field that is $p(z)$ in the chart $z$ is $q(w) = -w^2 \, p(1/w)$ in the chart $w$, for $w \neq 0$. With $p(z) = \bar{z}$,
$$ q(w) = -\frac{w^2}{\bar{w}} = -\frac{w^3}{|w|^2} . $$
Since $|q(w)| = |w|$, the field extends continuously by $q(0) = 0$. So $V$ is a continuous field with the two zeros $z = 0$ and $w = 0$. Both charts are positive, and their coordinate frames give oriented trivializations. On a circle round $0$ the map $z \mapsto \bar{z}$ has the degree $-1$, as in Section 3.9 for $\bar{\zeta}^{|m|}$. The map $-w^3/|w|^2$ has the degree $3$: the positive factor $1/|w|^2$ does not change $F/|F|$, and the factor $-1$ is a rotation, which is homotopic to the identity. So the indices are $-1$ and $3$. Their sum is $2 = \langle e(TS^2), [S^2] \rangle$, as @prop:thsm-index requires.

(b) The function $p(z) = \bar{z}^m / (1 + |z|^2)^{m-1}$ is continuous on $\mathbb{C}$. For $w \neq 0$, with $1/\bar{w}^m = w^m / |w|^{2m}$,
$$ q(w) = -w^2 \frac{\bar{w}^{-m}}{(1 + |w|^{-2})^{m-1}} = -w^2 \cdot \frac{w^m}{|w|^{2m}} \cdot \frac{|w|^{2m-2}}{(1 + |w|^2)^{m-1}} = -\frac{w^{m+2}}{|w|^2 (1 + |w|^2)^{m-1}} . $$
So $|q(w)| = |w|^m / (1 + |w|^2)^{m-1}$, which goes to $0$ as $w \to 0$, since $m \geq 1$. So $V_m$ is continuous on $S^2$. Its zeros are $z = 0$ and $w = 0$. As in (a), the positive factors do not change the degrees, so the indices are $-m$ and $m + 2$. Their sum is $2$, as @prop:thsm-index requires. For each $m$ these fields show that one zero can have each negative index, if the other zero takes the rest.
:::

::: solution exr:thsm-rpn
(a) This is Step 1 of the proof of @prop:thsm-top-class. The map $(L, v) \mapsto v$ is a continuous bijection onto $S^n$ with the continuous inverse $v \mapsto (\mathbb{R} v, v)$, and $p$ becomes $v \mapsto \mathbb{R} v$.

(b) All groups have the coefficients $\mathbb{Z}/2$. With $k = 1$ the sequence of @thm:thsm-gysin reads
$$ \cdots \to H^j(S^n) \xrightarrow{p_!} H^j(\mathbb{R}P^n) \xrightarrow{\cup e_2} H^{j+1}(\mathbb{R}P^n) \xrightarrow{p^*} H^{j+1}(S^n) \to \cdots . $$
For $j = 0$: both spaces are connected, so $p^* \colon H^0(\mathbb{R}P^n) \to H^0(S^n)$ is onto. Exactness gives $p_! = 0$ on $H^0(S^n)$, so $\cup e_2$ is injective on $H^0$. It is onto $H^1$, since $H^1(S^n) = 0$ for $n \geq 2$. For $1 \leq j \leq n - 2$ the outer groups $H^j(S^n)$ and $H^{j+1}(S^n)$ are $0$. So $\cup e_2 \colon H^j \to H^{j+1}$ is an isomorphism for $0 \leq j \leq n - 2$. Induction gives $H^j(\mathbb{R}P^n) = \mathbb{Z}/2 \cdot e_2^j$ for $0 \leq j \leq n - 1$.

For $j = n - 1$ the sequence has $H^{n-1}(S^n) = 0$ on the left, so $\cup e_2 \colon H^{n-1} \to H^n$ is injective, and $e_2^n \neq 0$. The sequence does not decide $H^n$ and the higher groups. By @prop:cell-rpn, $H_j(\mathbb{R}P^n; \mathbb{Z}) = 0$ for $j > n$. Also $H_n$ is $\mathbb{Z}$ for odd $n$ and $0$ for even $n$, and $H_{n-1}$ is $0$ for odd $n$ and $\mathbb{Z}/2$ for even $n$. So @thm:coh-uct with $\mathbb{Z}/2$ gives $H^n(\mathbb{R}P^n; \mathbb{Z}/2) \cong \mathbb{Z}/2$ in both cases, from $\operatorname{Hom}(\mathbb{Z}, \mathbb{Z}/2)$ or from $\operatorname{Ext}(\mathbb{Z}/2, \mathbb{Z}/2)$, and $H^j = 0$ for $j > n$. So $e_2^n$ spans $H^n$, and $e_2^{n+1} = 0$. The ring homomorphism $\mathbb{Z}/2[t] \to H^*(\mathbb{R}P^n)$ with $t \mapsto e_2$ is onto, with the kernel $(t^{n+1})$. This proves $H^*(\mathbb{R}P^n; \mathbb{Z}/2) \cong \mathbb{Z}/2[e_2]/(e_2^{n+1})$.

(c) The class $e_2$ spans $H^1(\mathbb{R}P^n; \mathbb{Z}/2) = \{ 0, \alpha \}$, so $e_2 = \alpha$. By part 4 of @prop:thsm-euler for $e_2$, the sum of $m$ copies of $\gamma$ has $e_2 = \alpha^m$, and this is not $0$ for $m \leq n$. By part 5, this sum has no section without zeros.
:::

::: solution exr:thsm-thom-space
(a) Let $D_> = \{ v \in D(E) : |v| > \tfrac12 \}$ and $N = q(D_>)$. The set $D_>$ is open and contains $S(E)$, so $N$ is an open neighbourhood of $\infty$. The maps $r_t(v) = ((1 - t) + t / |v|) \, v$ for $t \in I$ deform $D_>$ onto $S(E)$ and keep $S(E)$ fixed. They pass to $N$, since $q \times \mathrm{id}_I$ is a quotient map on $D_> \times I$, by the compactness of $I$. So $N$ deformation retracts onto $\infty$. The exact sequences of the triples $(D(E), D_>, S(E))$ and $(\operatorname{Th}(E), N, \infty)$ then show that the maps
$$ H^*(D(E), D_>) \to H^*(D(E), S(E)) , \qquad H^*(\operatorname{Th}(E), N) \to H^*(\operatorname{Th}(E), \infty) $$
are isomorphisms. Let $A = \{ |v| \geq \tfrac34 \}$. It is closed in $D(E)$ and lies in the open set $D_>$, and $q(A)$ is closed in $\operatorname{Th}(E)$ and lies in $N$. Excision, part 3 of @thm:coh-cohomology-axioms, removes $A$ and $q(A)$. The map $q$ is a homeomorphism from $D(E) \setminus A$ onto $\operatorname{Th}(E) \setminus q(A)$, since this set is open and saturated and $q$ is injective on it. In the commutative square of the four maps, three are isomorphisms, so $q^*$ is an isomorphism too.

(b) Let $v = t u$. Another choice of $u$ is $\lambda u$ with $|\lambda| = 1$, and then $t$ becomes $t \bar{\lambda}$. The point $[(1 - |t|) \lambda u : \lambda \bar{t}]$ is the same as $[(1 - |t|) u : \bar{t}]$. If $t = 0$, then $G(L, 0) = [u : 0]$ is the line $L$ in $\mathbb{C}P^n \subseteq \mathbb{C}P^{n+1}$. The vector $((1 - |t|) u, \bar{t})$ is never $0$, so $G$ is well defined.

The map $(u, t) \mapsto (\mathbb{C} u, t u)$ from $S^{2n+1} \times D^2$ onto $D(\gamma)$ is continuous, and it goes from a compact space to a Hausdorff space, so it is a quotient map. The map $(u, t) \mapsto [(1 - |t|) u : \bar{t}]$ is continuous and constant on its fibres, so $G$ is continuous. It maps $S(\gamma)$, where $|t| = 1$, to the point $[0 : \cdots : 0 : 1]$. So $G$ induces a continuous map $\bar{G} \colon \operatorname{Th}(\gamma) \to \mathbb{C}P^{n+1}$ with $\bar{G}(\infty) = [0 : \cdots : 0 : 1]$.

$\bar{G}$ is bijective. A point $[x : y]$ with $x = 0$ is the image of $\infty$ only. Let $x \neq 0$. A preimage $(L, t u)$ with $|t| < 1$ must have $L = \mathbb{C} x$, since $1 - |t| > 0$. Take $u = x / |x|$ and $t = \bar{y} / (|x| + |y|)$. Then $|t| < 1$, and $((1 - |t|) u, \bar{t}) = (x, y) / (|x| + |y|)$. This is one preimage. For a fixed unit vector $u$ of $L$, let $[(1 - |t|) u : \bar{t}] = [(1 - |s|) u : \bar{s}]$. The factor $\mu$ between the two vectors is real and positive, by the first part, and $1 - |t| = \mu (1 - |s|)$, $\bar{t} = \mu \bar{s}$. So $|t| = \mu |s|$, then $\mu = 1$ and $t = s$. The space $\operatorname{Th}(\gamma)$ is compact, as a quotient of $D(\gamma)$, and $\mathbb{C}P^{n+1}$ is Hausdorff. So $\bar{G}$ is a homeomorphism.

(c) By (a), (b), @lem:thsm-disc and @thm:thsm-thom, for $j \geq 1$
$$ H^j(\mathbb{C}P^{n+1}) \cong H^j(\mathbb{C}P^{n+1}, \mathrm{pt}) \cong H^j(D(\gamma), S(\gamma)) \cong H^j(\gamma, \gamma_0) \cong H^{j-2}(\mathbb{C}P^n) . $$
So the groups of $\mathbb{C}P^{n+1}$ are $\mathbb{Z}$ in the degrees $0, 2, \dots, 2n + 2$ and $0$ otherwise, if those of $\mathbb{C}P^n$ are $\mathbb{Z}$ in the degrees $0, 2, \dots, 2n$. Induction from $\mathbb{C}P^0 = \mathrm{pt}$ gives the groups of @thm:cup-projective. The class $u_\gamma$ becomes a generator of $H^2(\mathbb{C}P^{n+1})$. The ring structure needs more, for example part 6 of @prop:thsm-euler, which gives $u_\gamma \cup u_\gamma = \varphi(e(\gamma))$.
:::

::: solution exr:thsm-lean
(a) A proof that Lean accepts:

```lean
import Mathlib

open Module

theorem alternating_sum_four {K U V W X : Type*} [Field K]
    [AddCommGroup U] [Module K U] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [AddCommGroup X] [Module K X]
    [FiniteDimensional K U] [FiniteDimensional K V]
    [FiniteDimensional K W] [FiniteDimensional K X]
    (f : U →ₗ[K] V) (g : V →ₗ[K] W) (h : W →ₗ[K] X)
    (hf : Function.Injective f) (hfg : LinearMap.range f = LinearMap.ker g)
    (hgh : LinearMap.range g = LinearMap.ker h) (hh : Function.Surjective h) :
    (finrank K U : ℤ) - finrank K V + finrank K W - finrank K X = 0 := by
  have h1 := LinearMap.finrank_range_add_finrank_ker g
  have h2 := LinearMap.finrank_range_add_finrank_ker h
  have h3 := LinearMap.finrank_range_of_inj hf
  rw [← hfg, h3] at h1
  rw [← hgh, LinearMap.range_eq_top.mpr hh, finrank_top] at h2
  omega
```

The lemma `LinearMap.finrank_range_add_finrank_ker` is the rank theorem: the dimension of the range plus the dimension of the kernel is the dimension of the domain. We use it for $g$ and for $h$. The lemma `LinearMap.finrank_range_of_inj` says that an injective map has a range of the dimension of its domain. The first `rw` replaces $\ker g$ by the range of $f$ and then by $\dim U$. So `h1` says $\dim \operatorname{im} g + \dim U = \dim V$. The second `rw` replaces $\ker h$ by the range of $g$, and the range of $h$ by the whole space, whose dimension is $\dim X$. So `h2` says $\dim X + \dim \operatorname{im} g = \dim W$. The tactic `omega` solves the linear arithmetic over the natural numbers and the integers. Lean 4 with Mathlib accepts the proof.

(b) Write $\dim$ for the dimension over $\mathbb{Q}$, and $e_j \colon H^j(B) \to H^{j+k}(B)$ for the map $\cup e(E)$. The space $B$ is a finite CW complex, so each group $H^j(B; \mathbb{Q})$ has finite dimension and is $0$ for large $j$, by cellular homology and @thm:coh-uct. The exact sequence $0 \to \ker e_j \to H^j(B) \to H^{j+k}(B) \to \operatorname{coker} e_j \to 0$ and (a) give
$$ \dim \operatorname{coker} e_j - \dim \ker e_j = \dim H^{j+k}(B) - \dim H^j(B) . $$
By @eq:thsm-sphere-split with $\mathbb{Q}$, $\dim H^i(S(E)) = \dim \operatorname{coker} e_{i-k} + \dim \ker e_{i-k+1}$. So
$$ \chi(S(E)) = \sum_j \bigl( (-1)^{j+k} \dim \operatorname{coker} e_j + (-1)^{j+k-1} \dim \ker e_j \bigr) . $$
By the first display, this is
$$ \chi(S(E)) = (-1)^k \sum_j (-1)^j \bigl( \dim H^{j+k}(B) - \dim H^j(B) \bigr) . $$
The sum of the terms $(-1)^j \dim H^{j+k}(B)$ is $(-1)^k \chi(B)$. So $\chi(S(E)) = (-1)^k \bigl( (-1)^k \chi(B) - \chi(B) \bigr) = (1 - (-1)^k) \chi(B)$.

Checks. For $S(TS^2) \cong \mathbb{R}P^3$, $k = 2$, and the rational groups are $\mathbb{Q}, 0, 0, \mathbb{Q}$, so $\chi = 0$. For $S^{2n+1}$ over $\mathbb{C}P^n$, $k = 2$ and $\chi(S^{2n+1}) = 0$. For the trivial line bundle, $k = 1$ and $S(E) = B \times S^0$ is two copies of $B$, so $\chi(S(E)) = 2 \chi(B)$.
:::

::: solution exr:thsm-circle-cpn
(a) For $l \geq 1$ the map $g_l[z_0 : \cdots : z_n] = [z_0^l : \cdots : z_n^l]$ is well defined and continuous. It maps $\mathbb{C}P^1 = \{ z_2 = \cdots = z_n = 0 \}$ to itself, and there it is the map of Section 3.9, of degree $l$. The class $h = e(\gamma^*)$ of $\mathbb{C}P^n$ restricts to the class $h$ of $\mathbb{C}P^1$, by part 1 of @prop:thsm-euler. The restriction $H^2(\mathbb{C}P^n) \to H^2(\mathbb{C}P^1)$ is an isomorphism, by @thm:cup-projective. So, as in Section 3.9, $g_l^* h = l h$. For $k \geq 1$ take $E = g_k^* \gamma^*$, for $k \leq -1$ take $E = g_{|k|}^* \gamma$, since $e(\gamma) = -h$ by @eq:thsm-gamma, and for $k = 0$ take $\varepsilon^2$. Part 1 of @prop:thsm-euler gives $e(E) = k h$.

(b) The group $H^{2j}(\mathbb{C}P^n)$ is $\mathbb{Z}$ with the generator $h^j$ for $0 \leq j \leq n$, and the odd groups are $0$. So $\cup e$ is the multiplication by $k$ from $H^{2j}$ to $H^{2j+2}$ for $0 \leq j \leq n - 1$, and it is $0$ in all other degrees. In @eq:thsm-sphere-split:

- $C^0 = \mathbb{Z}$, $C^{2j} = \mathbb{Z}/k$ for $1 \leq j \leq n$, and $C^i = 0$ for odd $i$ and for $i > 2n$;
- $K^{2j+1} = \ker(k \colon H^{2j} \to H^{2j+2}) = 0$ for $0 \leq j \leq n - 1$, $K^{2n+1} = H^{2n}(\mathbb{C}P^n) = \mathbb{Z}$, and $K^i = 0$ for even $i$.

The groups $H^j(\mathbb{C}P^n)$ are free, so $H^i(S(E)) \cong C^i \oplus K^i$. This gives the groups of (b). For $k = 0$ all maps are $0$, $C^{2j} = \mathbb{Z}$ for $0 \leq j \leq n$ and $K^{2j+1} = \mathbb{Z}$ for $0 \leq j \leq n$. So each group $H^i(S(E))$ with $0 \leq i \leq 2n + 1$ is $\mathbb{Z}$, as for $\mathbb{C}P^n \times S^1$.

(c) Since $K^{2j} = 0$, the map $p^* \colon H^{2j}(\mathbb{C}P^n) \to H^{2j}(S(E))$ is onto. So $p^*(h^j) = x^j$ generates $H^{2j}(S(E))$. By exactness of the Gysin sequence, $p^*$ is $0$ on the image of $\cup e$, so $k x = p^*(k h) = p^*(e(E)) = 0$. Also $x^{n+1} = p^*(h^{n+1}) = 0$, since $H^{2n+2}(\mathbb{C}P^n) = 0$.

(d) The program builds the ranks $1, 0, 1, 0, 1, 0, 1$ of $H^*(\mathbb{C}P^3)$ and the $1 \times 1$ matrices $k$ of $\cup e$. Its second loop is used in @exr:thsm-s2xs2.

```go file=examples/G11/gysin/cmd/circles/main.go region=table
func main() {
    fmt.Println("over CP^3, e = k h; H^0 to H^7")
    for _, k := range []int{0, 1, 2, 6} {
        b := gysin.Bundle{Ranks: []int{1, 0, 1, 0, 1, 0, 1}, K: 2,
            Cup: map[int][][]int{0: {{k}}, 2: {{k}}, 4: {{k}}}}
        fmt.Printf("k = %d:         %s\n", k, row(b.SphereBundle()))
    }
    fmt.Println("over S^2 x S^2, e = a x + b y; H^0 to H^5")
    for _, ab := range [][2]int{{0, 0}, {1, 0}, {2, 0}, {1, 1}, {2, 4}, {6, 9}, {0, 5}} {
        a, b := ab[0], ab[1]
        bd := gysin.Bundle{Ranks: []int{1, 0, 2, 0, 1}, K: 2,
            Cup: map[int][][]int{0: {{a}, {b}}, 2: {{b, a}}}}
        fmt.Printf("a = %d, b = %d:  %s\n", a, b, row(bd.SphereBundle()))
    }
}
```

The command `go run ./G11/gysin/cmd/circles`, in the folder `examples`, prints:

```text
over CP^3, e = k h; H^0 to H^7
k = 0:         Z         Z         Z         Z         Z         Z         Z         Z
k = 1:         Z         0         0         0         0         0         0         Z
k = 2:         Z         0         Z/2       0         Z/2       0         Z/2       Z
k = 6:         Z         0         Z/6       0         Z/6       0         Z/6       Z
over S^2 x S^2, e = a x + b y; H^0 to H^5
a = 0, b = 0:  Z         Z         Z^2       Z^2       Z         Z
a = 1, b = 0:  Z         0         Z         Z         0         Z
a = 2, b = 0:  Z         0         Z + Z/2   Z         Z/2       Z
a = 1, b = 1:  Z         0         Z         Z         0         Z
a = 2, b = 4:  Z         0         Z + Z/2   Z         Z/2       Z
a = 6, b = 9:  Z         0         Z + Z/3   Z         Z/3       Z
a = 0, b = 5:  Z         0         Z + Z/5   Z         Z/5       Z
```

The first four rows agree with (b). For $k = \pm 1$ we get the groups of $S^7$. For $\gamma$, with $k = -1$, the space $S(\gamma)$ is $S^7$, by Section 3.5.
:::

::: solution exr:thsm-circle-surface
(a) The groups of $M_g$ are $\mathbb{Z}$, $\mathbb{Z}^{2g}$ and $\mathbb{Z}$, and $e(E) = m \sigma$. The map $\cup e$ is the multiplication by $m$ from $H^0$ to $H^2$, and $0$ in all other degrees. In @eq:thsm-sphere-split, $C^0 = \mathbb{Z}$, $C^1 = \mathbb{Z}^{2g}$, $C^2 = \mathbb{Z}/m$ and $C^3 = 0$. Also $K^0 = 0$, $K^1 = \ker(m \colon \mathbb{Z} \to \mathbb{Z})$, $K^2 = H^1(M_g) = \mathbb{Z}^{2g}$ and $K^3 = H^2(M_g) = \mathbb{Z}$. The groups of $M_g$ are free, so $H^i(S(E)) \cong C^i \oplus K^i$. For $m \neq 0$, $K^1 = 0$, and we get $\mathbb{Z}$, $\mathbb{Z}^{2g}$, $\mathbb{Z}^{2g} \oplus \mathbb{Z}/m$, $\mathbb{Z}$. For $m = 0$, $K^1 = \mathbb{Z}$ and $C^2 = \mathbb{Z}$, and we get $\mathbb{Z}$, $\mathbb{Z}^{2g+1}$, $\mathbb{Z}^{2g+1}$, $\mathbb{Z}$.

(b) If $m = 0$, then $e(E) = 0$, and $M_g$ is a CW complex of dimension $2$, by @prop:cell-surfaces. By @thm:thsm-obstruction, $E$ has a section $s$ without zeros. With a metric, $s / |s|$ and the unit vector orthogonal to it on the positive side form a frame. This is the example of plane bundles that are trivial in Section 3.8. So $E \cong \varepsilon^2$ and $S(E) \cong M_g \times S^1$, whose groups are those of (a) for $m = 0$. For $m \neq 0$ the group $H^1(S(E)) = \mathbb{Z}^{2g}$ has the rank $2g$, and not $2g + 1$. So $S(E)$ has the groups of $M_g \times S^1$ exactly if $m = 0$. For $m = 2 - 2g$ and $g \neq 1$ the groups of (a) are those of $S(TM_g)$ in Section 3.9. For $g = 1$ both give the torus of dimension $3$.

(c) Since $K^1 = 0$ and $C^1 = H^1(M_g)$, the map $p^*$ in @eq:thsm-sphere-split is an isomorphism $H^1(M_g) \to H^1(S(E))$. In degree $2$, $p^*$ maps $C^2 = \mathbb{Z}/m$ injectively into $H^2(S(E))$, and the class of $\sigma$ generates $C^2$. So $p^* \sigma$ has the order $|m|$.
:::

::: solution exr:thsm-degree-two
(a) The fibre of $E$ over $[x]$ is the dual of the line $M = \mathbb{C}(x_0^2, x_1^2)$. Let $s_F([x])$ be the linear form on $M$ that maps $(x_0^2, x_1^2)$ to $F(x)$. If we replace $x$ by $\lambda x$, both the vector and the value are multiplied by $\lambda^2$. So $s_F$ is well defined. In the chart $z$ take $x = (z, 1)$. The dual frame of $(z^2, 1)$ is a smooth complex frame of $E$ there, and in it $s_F$ has the coordinate $\sigma(z) = F(z, 1)$. In the same way, in the chart $w$ with $x = (1, w)$, $\sigma'(w) = F(1, w)$. Both expressions are smooth, so $s_F$ is smooth. The charts are holomorphic and the frames are complex, so both preserve the orientations.

For $F = x_0^2 - x_1^2$ we get $\sigma(z) = z^2 - 1$ and $\sigma'(w) = 1 - w^2$. The points $z = \pm 1$ and $w = \pm 1$ are the same two points of $\mathbb{C}P^1$. The derivative of $\sigma$ at $z = \pm 1$ is the multiplication by $2z = \pm 2$. A complex linear map $v \mapsto a v$ has the real determinant $|a|^2$, so both signs are $+1$. By part 4 of @thm:thsm-zeros, $\langle e(E), [\mathbb{C}P^1] \rangle = 2$. This agrees with @eq:thsm-pullback-number: the map $g$ has the degree $2$, and $\langle e(\gamma^*), [\mathbb{C}P^1] \rangle = 1$.

(b) In the two charts,
$$ \sigma_t(z) = z^2 - 1 + \frac{t \, z^3}{1 + |z|^2} , \qquad \sigma'_t(w) = 1 - w^2 + \frac{t \, \bar{w}}{1 + |w|^2} . $$
By (a) the charts are positive and the frames preserve the orientations. So the sign of a nondegenerate zero is the sign of the determinant of the derivative of $\sigma$ there. This derivative is the real linear map $v \mapsto a v + b \bar{v}$ with $a = \partial \sigma$ and $b = \bar\partial \sigma$. Write $a = a_1 + i a_2$ and $b = b_1 + i b_2$. In the basis $1, i$ the matrix of the map is
$$ \begin{pmatrix} a_1 + b_1 & b_2 - a_2 \\ a_2 + b_2 & a_1 - b_1 \end{pmatrix} , \qquad \det = a_1^2 - b_1^2 + a_2^2 - b_2^2 = |a|^2 - |b|^2 . $$
So the zero is nondegenerate if $|a| \neq |b|$, and then its sign is the sign of $|a|^2 - |b|^2$.

(c) On the real points $w = -r$ with $r \geq 0$ the value $\sigma'_t(-r) = 1 - r^2 - t r / (1 + r^2)$ is real. It is $1$ at $r = 0$. At $r = 2/t \leq 0.2$ it is at most $1 - 2/(1 + r^2) \leq 1 - 2/1.04 < 0$. So there is a zero $w_0 = -r_0$ with $0 < r_0 < 2/t$. The complex derivatives are
$$ \partial \sigma'_t = -2 w - \frac{t \, \bar{w}^2}{(1 + |w|^2)^2} , \qquad \bar\partial \sigma'_t = \frac{t}{(1 + |w|^2)^2} . $$
At $w_0$, $|\partial \sigma'_t| \leq 2 r_0 + t r_0^2 < 4/t + 4/t \leq 0.8$, and $|\bar\partial \sigma'_t| \geq t / 1.04^2 > 9$. By (b), $w_0$ is nondegenerate with the sign $-1$. If $s_{F_t}$ is transverse, then by part 4 of @thm:thsm-zeros its signs add up to $2$. With one sign $-1$, at least three zeros have the sign $+1$, so there are at least four zeros.

The conjugate linear term wins at $w_0$, as for the section $\bar{z}$ of $\gamma$ in Section 3.6. A numerical search by Newton's method, from a grid of starting points in both charts, finds two zeros with the sign $+1$ for $t = 0$ and $t = 1$. For $t = 3$ and $t = 10$ it finds four zeros, three with the sign $+1$ and one with the sign $-1$. For $t = 10$ the last one is at $w \approx -0.09999$.
:::

::: solution exr:thsm-odd-dim
(a) Orient $M$ and $TM$. By part 3 of @prop:thsm-euler, $2 e(TM) = 0$, so $2 \langle e(TM), [M] \rangle = 0$ in $\mathbb{Z}$. By @thm:thsm-tangent, $\chi(M) = \langle e(TM), [M] \rangle = 0$.

(b) The proof of part 1 of @thm:thsm-zeros uses no orientation, as the proof of @lem:thsm-mod-two-zeros says. So there is a field $V$ with nondegenerate zeros. The field $-V$ has the same zeros. In a chart at a zero $p$, $V$ is a map $v$ with an invertible derivative $dv_p$, and $-V$ is $-v$. By part 1 of @lem:oint-index-diffeo, $\operatorname{ind}_p(V) = \operatorname{sign} \det dv_p$ and $\operatorname{ind}_p(-V) = \operatorname{sign} \det(-dv_p) = (-1)^n \operatorname{ind}_p(V) = -\operatorname{ind}_p(V)$. By @thm:oint-poincare-hopf, which holds for each closed manifold, $\chi(M) = \sum_p \operatorname{ind}_p(V)$ and $\chi(M) = \sum_p \operatorname{ind}_p(-V) = -\chi(M)$. So $\chi(M) = 0$.
:::

::: solution exr:thsm-stable-mod-two
(a) Both maps have the derivatives $\operatorname{diag}(1, -1)$ and $I$, and both fix the vector $\mathbf{e}_1$. The group acts freely and properly discontinuously, so $K$ is a smooth surface, and the constant field $\mathbf{e}_1$ gives a smooth field on $K$ without zeros. It has no zeros, so the sum of its indices is $0$, and $\chi(K) = 0$ by @thm:oint-poincare-hopf. The space $K$ is the Klein bottle, and the field shows that $e_2(TK) = 0$ and $w_2(TK) = 0$.

(b) By @prop:cell-rpn, $\mathbb{R}P^n$ has one cell in each dimension from $0$ to $n$, so $\chi(\mathbb{R}P^n) = \sum_{j=0}^n (-1)^j = 1$ for even $n$. By @cor:thsm-top-number, $\langle w_n(T\mathbb{R}P^n), [\mathbb{R}P^n] \rangle = 1$, so $e_2(T\mathbb{R}P^n) = w_n(T\mathbb{R}P^n) \neq 0$. By part 5 of @prop:thsm-euler for $e_2$, each tangent field has a zero. By @lem:thsm-mod-two-zeros, a transverse field has $\langle e_2, [\mathbb{R}P^n] \rangle = 1$ zeros modulo $2$, that is, an odd number. This agrees with @prop:swhc-projective: $w_n(T\mathbb{R}P^n) = \binom{n+1}{n} \alpha^n = (n + 1) \alpha^n = \alpha^n$.

(c) The Whitney formula and $w(\varepsilon^1) = 1$ give $w(E) = w(E \oplus \varepsilon^1) = w(TM \oplus \varepsilon^1) = w(TM)$. So $w_n(E) = w_n(TM)$, and $\langle w_n(TM), [M] \rangle = \chi(M) \bmod 2 = 1$ by @cor:thsm-top-number. So $e_2(E) = w_n(E) \neq 0$, and $E$ has no section without zeros. The Euler class gives nothing here. We have $e(E \oplus \varepsilon^1) = 0$ for every $E$, and @exr:thsm-stable shows that $E \oplus \varepsilon^1$ does not determine $e(E)$.
:::

::: solution exr:thsm-odd-rank
(a) The space $X$ is a closed manifold, so it is a base. Let $L_1 = \mathrm{pr}_1^* \gamma$ and $L_2 = \mathrm{pr}_2^* \gamma$. By naturality, $w_1(L_1) = a$ and $w_1(L_2) = b$. By @prop:swhc-line-bundles, $w_1(L_1 \otimes L_2) = a + b$. The Whitney formula gives $w_1(E) = a + b + (a + b) = 0$. By @prop:swhc-orientable, $E$ is orientable.

(b) The Whitney formula gives $w(E) = (1 + a)(1 + b)(1 + a + b)$. Its part of degree $3$ is $a b (a + b) = a^2 b + a b^2$. By @cor:swhc-kunneth with the field $\mathbb{Z}/2$ and $F = \mathbb{R}P^2$, and the basis $1, \alpha, \alpha^2$ of $H^*(\mathbb{R}P^2)$ from @thm:cup-projective, the classes $a^i b^j$ with $0 \leq i, j \leq 2$ form a basis of $H^*(X; \mathbb{Z}/2)$. So $a^2 b + a b^2 \neq 0$.

(c) By @prop:thsm-top-class, $\rho \, e(E) = w_3(E) \neq 0$, so $e(E) \neq 0$. The rank $3$ is odd, so $2 e(E) = 0$ by part 3 of @prop:thsm-euler. By part 5, $E$ has no section without zeros. So $H^3(X; \mathbb{Z})$ has an element of order $2$, and the Euler class can be such an element.
:::

::: solution exr:thsm-low-dim
(a) Give $E$ a metric, by @prop:clsp-cw-paracompact and @prop:clsp-metric. If $r = 1$, then $d = 0$, $X$ is discrete, and a nonzero vector in each fibre is a section without zeros. If $r \geq 2$, then $X = X^{r-1}$, and the construction of sections over $Q$ after @lem:thsm-cells, with $n = r$, gives a unit section $s$ over $X$. It does not use an orientation. The orthogonal complement of $s$ is a bundle $E_1$ of rank $r - 1$ with $E \cong E_1 \oplus \varepsilon^1$, by part 3 of @prop:clsp-metric. If $r - 1 > d$, apply the same argument to $E_1$. After $r - d$ steps we get $E \cong E' \oplus \varepsilon^{r-d}$ with $E'$ of rank $d$.

(b) The sphere $S^2$ is a CW complex of dimension $2 < k$. By (a), $E \cong E' \oplus \varepsilon^{k-2}$ with $E'$ of rank $2$. By part 2 of @prop:clsp-over-s2, $E'$ is orientable. With an orientation, $E' \cong E_f$ for a clutching map $f$ of some degree $m$, as Section 3.9 explains, and $E_f = E_m$ has the Euler number $m$ by @eq:thsm-clutching.

(c) The Whitney formula and $w(\varepsilon^{k-2}) = 1$ give $w_2(E_m \oplus \varepsilon^{k-2}) = w_2(E_m)$. By @prop:thsm-top-class, $w_2(E_m) = \rho \, e(E_m) = m \, \rho \sigma$, where $\rho \sigma$ is the nonzero element of $H^2(S^2; \mathbb{Z}/2)$. So if $m - m'$ is odd, the two bundles have different classes $w_2$, and they are not isomorphic. Now let $m - m'$ be even. By @thm:swhc-w2, an oriented bundle of rank $k \geq 3$ over $S^2 = (S^2)^2$ is trivial exactly if $w_2 = 0$. So for even $m$, $E_m \oplus \varepsilon^{k-2}$ is trivial. By part 2 of @prop:clsp-over-s2 there are only two oriented bundles of rank $k$. All $E_m \oplus \varepsilon^{k-2}$ with odd $m$ are not trivial, so they are all the other one. So the bundles are isomorphic exactly if $m - m'$ is even. For $TS^2 \oplus \varepsilon^1 = E_2 \oplus \varepsilon^1$ this gives the trivial bundle, as part 4 of @prop:clsp-over-s2 says.
:::

::: solution exr:thsm-linear-forms
(a) The vector $\ell(v) v$ does not change if we replace $v$ by $-v$, so $s_\ell$ is well defined. Let $L_0 = \mathbb{R} v_0$, and use the chart $u \mapsto \mathbb{R}(v_0 + u)$ on $v_0^\perp$, with the frame $f(u) = v_0 + u$ of $\gamma$. Since $u \perp v_0$, $|f(u)|^2 = 1 + |u|^2$, and the unit vector is $f / |f|$. So
$$ s_\ell(\mathbb{R}(v_0 + u)) = \frac{\ell(v_0 + u)}{1 + |u|^2} \, f(u) , $$
and the coordinate of $s_\ell$ is smooth. The section $s$ is $0$ at $L$ exactly if $\ell_i(v) = 0$ for $i = 1, \dots, m$, that is, if $v_{n-m+1} = \cdots = v_n = 0$. These lines form the subspace $\mathbb{R}P^{n-m}$.

(b) Let $L_0 = \mathbb{R} v_0$ be a zero. Then $\ell_i(v_0) = 0$, and in the chart and the frame of (a), repeated $m$ times, the section is
$$ \sigma(u) = \frac{1}{1 + |u|^2} \bigl( \ell_1(u), \dots, \ell_m(u) \bigr) . $$
Its derivative at $u = 0$ is $u \mapsto (\ell_1(u), \dots, \ell_m(u))$ on $v_0^\perp$. The vectors $\mathbf{e}_{n-m+1}, \dots, \mathbf{e}_n$ lie in $v_0^\perp$, and $\ell_i(\mathbf{e}_{n-m+j})$ is $1$ for $i = j$ and $0$ otherwise. So the derivative is onto, and $s$ is transverse to the zero section.

(c) By @lem:thsm-mod-two-zeros, $e_2(m \gamma) \frown [\mathbb{R}P^n] = i_* [\mathbb{R}P^{n-m}]$ in $H_{n-m}(\mathbb{R}P^n; \mathbb{Z}/2)$. This class is not $0$. Indeed, let $\beta$ be the generator of $H^1(\mathbb{R}P^{n-m}; \mathbb{Z}/2)$ and $\alpha$ that of $\mathbb{R}P^n$. Then $i^* \alpha = \beta$, since $\gamma$ restricts to the tautological bundle of $\mathbb{R}P^{n-m}$. By part 1 of @prop:pdual-cap-cup,
$$ \langle \alpha^{n-m}, i_* [\mathbb{R}P^{n-m}] \rangle = \langle \beta^{n-m}, [\mathbb{R}P^{n-m}] \rangle = 1 , $$
because $\beta^{n-m}$ is the nonzero element of $H^{n-m}(\mathbb{R}P^{n-m}; \mathbb{Z}/2)$ by @thm:cup-projective. Evaluation on the nonzero class of part 2 of @thm:pdual-fundamental-class is an isomorphism $H^{n-m} \to \mathbb{Z}/2$, by @thm:coh-uct over the field $\mathbb{Z}/2$. So $w_m(m \gamma) = e_2(m \gamma) \neq 0$, by @prop:thsm-top-class. For $m = n$ the zero set is $\mathbb{R}P^0$, one point $\mathbb{R} \mathbf{e}_0$, so $\langle w_n(n \gamma), [\mathbb{R}P^n] \rangle = 1$. The Whitney formula gives $w(m \gamma) = (1 + \alpha)^m$, with the top class $\alpha^m$, which agrees.
:::

::: solution exr:thsm-s2xs2
(a) By @cor:swhc-kunneth with $R = \mathbb{Z}$ and $F = S^2$, the group $H^*(S^2 \times S^2)$ is free with the basis $1, x, y, x y$, in the degrees $0, 2, 2, 4$. Also $x^2 = \mathrm{pr}_1^*(\sigma^2) = 0$ and $y^2 = 0$. The map $\cup e$ is $1 \mapsto a x + b y$ from $H^0$ to $H^2$, with the matrix $\binom{a}{b}$, and $x \mapsto b \, x y$, $y \mapsto a \, x y$ from $H^2$ to $H^4$, with the matrix $(b \ \ a)$. Both matrices have the Smith normal form $d$, if $(a, b) \neq (0, 0)$. By @eq:thsm-sphere-split, $H^i(S(E)) \cong C^i \oplus K^i$:

| $i$ | $C^i$ | $K^i$ | $H^i(S(E))$ |
| --- | --- | --- | --- |
| $0$ | $\mathbb{Z}$ | $0$ | $\mathbb{Z}$ |
| $1$ | $0$ | $\ker \binom{a}{b} = 0$ | $0$ |
| $2$ | $\mathbb{Z}^2 / \mathbb{Z}(a, b) \cong \mathbb{Z} \oplus \mathbb{Z}/d$ | $0$ | $\mathbb{Z} \oplus \mathbb{Z}/d$ |
| $3$ | $0$ | $\ker (b \ \ a) \cong \mathbb{Z}$ | $\mathbb{Z}$ |
| $4$ | $\mathbb{Z} / d \mathbb{Z}$ | $0$ | $\mathbb{Z}/d$ |
| $5$ | $0$ | $H^4 = \mathbb{Z}$ | $\mathbb{Z}$ |

For $(a, b) = (0, 0)$ all maps are $0$, and the groups are $\mathbb{Z}, \mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}^2, \mathbb{Z}, \mathbb{Z}$, as for $S^2 \times S^2 \times S^1$.

(b) By exactness, $p^* \circ (\cup e) = 0$, so $p^*(a x + b y) = a x' + b y' = 0$. The map $p^*$ is a ring homomorphism, so $x'^2 = p^*(x^2) = 0$ and $y'^2 = 0$. In degree $4$, $K^4 = 0$, so $p^* \colon H^4(S^2 \times S^2) \to H^4(S(E))$ is onto, and $x' y' = p^*(x y)$ generates $H^4(S(E)) \cong \mathbb{Z}/d$.

(c) Let $E = \mathrm{pr}_1^* E_f$, with the bundle $E_f$ of Section 3.9 for $m = a$. By part 1 of @prop:thsm-euler and @eq:thsm-clutching, $e(E) = \mathrm{pr}_1^*(a \sigma) = a x$. The same with $\mathrm{pr}_2$ gives $b y$. The formula of (a) holds for each bundle with $e(E) = a x + b y$.

The second part of the output of the program in the solution of @exr:thsm-circle-cpn lists the groups for seven pairs $(a, b)$. Each row agrees with (a), with $d = \gcd(a, b)$, and the test `TestS2xS2` of the package checks three of the rows. For $d = 1$ the space $S(E)$ has the groups of $S^2 \times S^3$.
:::

::: solution exr:thsm-hyperplane
(a) The value $s(L)$ is $0$ exactly if $v_n = 0$ for all $v \in L$, that is, if $L \in H$. Let $L_0 \in H$. Some coordinate $j < n$ is not $0$ on $L_0$. Let $f(z)$ have the coordinate $1$ at the place $j$ and the coordinates $z_l$ at the other places. In the holomorphic chart of the lines $L = \mathbb{C} f(z)$, the map $f$ is a complex frame of $\gamma$. In the dual frame, $s$ has the coordinate $\sigma(z) = s(L)(f(z)) = z_n$. Its derivative is the projection onto the coordinate $z_n$, which is onto. So $s$ is transverse to the zero section, and in the chart $H$ is the set $z_n = 0$.

(b) Let $z \in H$. In the chart, $T_z \mathbb{C}P^n = \mathbb{C}^{n-1} \oplus \mathbb{C}$, with $T_z H = \mathbb{C}^{n-1} \oplus 0$, and $ds_z$ is the projection $P$ onto the last factor, followed by the frame. The orientation of $\nu_z$ in part 2 of @thm:thsm-zeros makes $ds_z|_{\nu_z}$ preserve the orientations. So vectors $n_1, n_2 \in \nu_z$ with $P n_1 = 1$ and $P n_2 = i$ form a positive basis of $\nu_z$. Let $b$ be a positive basis of $T_z H$ for its complex orientation, made from a complex basis. The vectors $n_1$ and $n_2$ differ from $(0, 1)$ and $(0, i)$ by vectors of $T_z H$. So the basis $n_1, n_2, b$ differs from $(0, 1), (0, i), b$ by a triangular matrix with $1$ on the diagonal. The basis $b, (0, 1), (0, i)$ is positive for the complex orientation of $\mathbb{C}P^n$. To move the pair $(0, 1), (0, i)$ to the front, each of its two vectors moves past the $2n - 2$ vectors of $b$. This is a permutation with the sign $(-1)^{2(2n-2)} = 1$. So $n_1, n_2, b$ is positive, and @eq:thsm-normal-first gives $H$ its complex orientation.

(c) By Sections 3.6 and 3.9, $e(\gamma^*) = h$. Part 3 of @thm:thsm-zeros gives $h \frown [\mathbb{C}P^n] = i_*[\mathbb{C}P^{n-1}]$. The bundle $\gamma^*$ over $\mathbb{C}P^n$ restricts to $\gamma^*$ over $\mathbb{C}P^{n-1}$, so $i^* h$ is the class $h$ of $\mathbb{C}P^{n-1}$, by part 1 of @prop:thsm-euler. With part 2 of @prop:pdual-cap-cup and part 1 of the same proposition,
$$ \langle h^n, [\mathbb{C}P^n] \rangle = \langle h^{n-1}, h \frown [\mathbb{C}P^n] \rangle = \langle h^{n-1}, i_* [\mathbb{C}P^{n-1}] \rangle = \langle (i^* h)^{n-1}, [\mathbb{C}P^{n-1}] \rangle . $$
For $n = 1$ the right side is $\langle 1, [\mathrm{pt}] \rangle = 1$. Induction on $n$ gives $\langle h^n, [\mathbb{C}P^n] \rangle = 1$.
:::

::: solution exr:thsm-self-intersection
(a) Let $\pi \colon E \to M$ be the projection, and identify $M$ with the zero section. At a point $0_b$ the tangent space of $E$ is $E_b \oplus T_bM$. Here $E_b$ is the tangent space of the fibre, that is, the vertical vectors, and $T_bM$ is the tangent space of the zero section. So the vertical vectors form a normal bundle $\nu$ of $M$ in $E$, and the identity map $\nu_{0_b} = E_b$ is an isomorphism $\nu \cong E$ of bundles over $M$. Orient $\nu$ by this isomorphism. By the choice of the orientation of the total space, a positive basis of $\nu_{0_b}$ followed by a positive basis of $T_bM$ is positive. So the rule @eq:thsm-normal-first gives $M$ its own orientation, and $M \cdot M = \langle e(\nu), [M] \rangle = \langle e(E), [M] \rangle$. For $\gamma$ over $\mathbb{C}P^1$, with the complex orientations, the two orders of the factors give the same orientation, since both factors have an even dimension. So @eq:thsm-gamma gives $M \cdot M = -1$, as in Section 3.6.

(b) Let $z^{(d)} = (z_0^d, z_1^d, z_2^d)$. The fibre of $L_d$ at $[z]$ is the dual of the line $\mathbb{C} z^{(d)}$. If we replace $z$ by $\lambda z$, both $z^{(d)}$ and $F(z)$ are multiplied by $\lambda^d$, so $s_F$ is well defined. In the chart $z_2 = 1$ the map $(z_0, z_1) \mapsto (z_0^d, z_1^d, 1)$ is a smooth complex frame of $g_d^* \gamma$. In the dual frame, $s_F$ has the coordinate
$$ \sigma(z_0, z_1) = z_0^d + z_1^d + 1 . $$
This is holomorphic, with the complex derivative $(u, v) \mapsto d z_0^{d-1} u + d z_1^{d-1} v$. This linear map is onto $\mathbb{C}$ unless $z_0 = z_1 = 0$, and there $\sigma = 1 \neq 0$. So $s_F$ is transverse to the zero section in this chart. The polynomial $F$ is symmetric in $z_0, z_1, z_2$, so the same holds in the charts $z_0 = 1$ and $z_1 = 1$.

(c) Let $i$ be the inclusion of $C$. By part 2 of @thm:thsm-zeros, $ds$ is an isomorphism $\nu_C \to L_d|_C$ that preserves the orientations. So $e(\nu_C) = i^* e(L_d)$ by parts 1 and 2 of @prop:thsm-euler. By Section 3.9, $g_d^* h = d h$, so $e(L_d) = d h$ by part 1 of @prop:thsm-euler. By part 3 of @thm:thsm-zeros, $i_*[C] = e(L_d) \frown [\mathbb{C}P^2]$. With part 2 of @prop:pdual-cap-cup and (c) of @exr:thsm-hyperplane,
$$ C \cdot C = \langle i^* e(L_d), [C] \rangle = \langle e(L_d), e(L_d) \frown [\mathbb{C}P^2] \rangle = \langle (d h)^2, [\mathbb{C}P^2] \rangle = d^2 . $$
For $d = 1$, $C$ is the line $z_0 + z_1 + z_2 = 0$. A linear change of the coordinates maps it to the line $S$ of Section 3.6, and $C \cdot C = 1 = S \cdot S$.
:::

::: solution exr:thsm-diagonal
(a) Let $e \colon \nu \to U$ be the tube and $s_0$ the zero section of $\nu$. Then $i = e \circ s_0$, as maps into $U \subseteq M$. Write $j$ for the maps of pairs that forget the relative parts. Then
$$ i^* \tau_Z = s_0^* e^* j^* (\tau'_Z|_U) = s_0^* j^* e^* (\tau'_Z|_U) = s_0^* j^* u_\nu = e(\nu) . $$

(b) At $(x, x)$ the tangent space of $M \times M$ is $T_xM \times T_xM$, and that of $\Delta$ is $\{ (w, w) \}$. A vector $(a, b)$ is orthogonal to all vectors $(w, w)$ exactly if $a + b$ is orthogonal to $T_xM$. Since $a + b \in T_xM$, this means $b = -a$. So $\nu_{(x, x)} = \{ (-w, w) \}$, and $w \mapsto (-w, w)$ is an isomorphism $TM \cong \nu$ over $x \mapsto (x, x)$. Let $w_1, \dots, w_n$ be a positive basis of $T_xM$. The basis $(w_1, 0), \dots, (w_n, 0), (0, w_1), \dots, (0, w_n)$ of $T_{(x,x)}(M \times M)$ is positive. In it, the basis $(-w_l, w_l)_l$ of $\nu$ followed by the basis $(w_l, w_l)_l$ of $T \Delta$ has the matrix
$$ \begin{pmatrix} -I & I \\ I & I \end{pmatrix} , \qquad \det = \det(-I \cdot I - I \cdot I) = (-2)^n , $$
since the blocks commute. So the rule @eq:thsm-normal-first makes $(w_l, w_l)_l$ positive exactly if $n$ is even. This means that $\Delta$ has $(-1)^n$ times the orientation of $M$.

(c) Let $d \colon M \to \Delta$ be the diagonal map. By (b), $[\Delta] = (-1)^n d_*[M]$, and $d^* \nu \cong TM$ preserves the orientations. By @prop:thsm-dual-class, parts 1 and 2 of @prop:pdual-cap-cup, and (a),
$$ \langle \tau_\Delta \cup \tau_\Delta, [M \times M] \rangle = \langle \tau_\Delta, \tau_\Delta \frown [M \times M] \rangle = \langle i^* \tau_\Delta, [\Delta] \rangle = \langle e(\nu), [\Delta] \rangle = (-1)^n \langle e(TM), [M] \rangle . $$
By @thm:thsm-tangent this is $(-1)^n \chi(M)$. For odd $n$, $\chi(M) = 0$ by @exr:thsm-odd-dim. So the value is $\chi(M)$ for each $n$.
:::

::: solution exr:thsm-hopf
(a) Let $C_f$ be the quotient of $S^k \sqcup D^{2k}$ by $y \sim f(y)$ for $y \in S^{2k-1}$. Define $\Psi \colon C_f \to \operatorname{Th}(E)$ by $q(0_b)$ on $b \in S^k$, and on the disc by
$$ \Psi(y) = q \bigl( (1 - |y|) \, \psi(y / |y|) \bigr) \ \ (y \neq 0) , \qquad \Psi(0) = \infty . $$
For $|y| = 1$ the vector is the zero vector over $p(\psi(y)) = f(y)$, so $\Psi$ respects the relation. Near $y = 0$ the vectors have a length more than $\tfrac12$, so their images lie in the neighbourhood $q(D_>)$ of $\infty$. The neighbourhoods $q(\{ |v| > 1 - r \})$ show that $\Psi$ is continuous at $0$. So $\Psi$ is continuous. It is bijective: $\infty$ comes from $y = 0$, the zero vectors come from $S^k$, and a vector $r u$ with $u \in S(E)$ and $0 < r < 1$ comes from exactly one point $y = (1 - r) \psi^{-1}(u)$. The space $C_f$ is compact. The space $\operatorname{Th}(E)$ is the one-point compactification of $E$, by the remark after @def:cobd-thom-space, since the base $S^k$ is compact. The space $E$ is locally compact and Hausdorff, so $\operatorname{Th}(E)$ is Hausdorff. Hence $\Psi$ is a homeomorphism.

(b) By (a), (a) of @exr:thsm-thom-space, @lem:thsm-disc and @thm:thsm-thom, we have isomorphisms
$$ H^j(C_f) \cong H^j(\operatorname{Th}(E), \infty) \cong H^j(E, E_0) \cong H^{j-k}(S^k) \qquad (j \geq 1) , $$
and they respect cup products, since the maps are induced by maps of pairs. So $a$ corresponds to $\pm u_E$, and $b$ to $\pm \varphi(\sigma)$, where $\sigma$ generates $H^k(S^k)$ with $\langle \sigma, [S^k] \rangle = 1$. Let $m = \langle e(E), [S^k] \rangle$, so that $e(E) = m \sigma$. By part 6 of @prop:thsm-euler, $u_E \cup u_E = \varphi(e(E)) = m \, \varphi(\sigma)$. So $a \cup a = \pm m \, b$, and $H(f) = \pm m$.

(c) In @thm:thsm-gysin take the part $H^{k-1}(S(E)) \to H^0(S^k) \to H^k(S^k) \to H^k(S(E))$, where the middle map is $\cup e(E)$. Here $S(E) \cong S^{2k-1}$, and $0 < k - 1 < k < 2k - 1$ because $k \geq 2$. So the outer groups are $0$, and $\cup e(E)$ is an isomorphism $\mathbb{Z} \to \mathbb{Z}$. It maps $1$ to $e(E)$, so $e(E)$ generates $H^k(S^k)$, and $m = \pm 1$. By (b), $H(f) = \pm 1$.

(d) For $\gamma$ over $\mathbb{C}P^1 \cong S^2$, $k = 2$, and Section 3.5 gives $S(\gamma) \cong S^3$, with $p$ as the quotient map. So $f$ is the map $S^3 \to \mathbb{C}P^1$ of Hopf, and $H(f) = \pm 1$, as in @thm:cup-hopf-map. For $\gamma_{\mathbb{H}}$ over $\mathbb{H}P^1 \cong S^4$, $k = 4$ and $S(\gamma_{\mathbb{H}}) \cong S^7$, by Section 3.5. So the quotient map $S^7 \to \mathbb{H}P^1 \cong S^4$ has the Hopf invariant $\pm 1$. Both cases have $k \geq 2$, as @def:cup-hopf-invariant needs.
:::

::: solution exr:thsm-one-zero
(a) Let $Q = M^{n-1}$. Give $E$ a metric. The construction of sections over $Q$ after @lem:thsm-cells gives a unit section $s$ over $Q$. On the one $n$-cell $\alpha$ take the cone $g_\alpha(x) = |x| \, f_\alpha(x/|x|)$ for $x \neq 0$ and $g_\alpha(0) = 0$. @lem:thsm-cells with $A = Q$ and $Y = M$ gives a section $\bar{s}$ over $M$. On $Q$ it has no zeros. On the open cell, $\bar{s}(\Phi_\alpha(x))$ corresponds to $g_\alpha(x)$ under a linear isomorphism of the fibre, so its only zero is at $x = 0$.

(b) The section $\bar{s}$ is continuous with one zero, at $z = \Phi_\alpha(0)$. By @prop:thsm-index, $\operatorname{ind}_z(\bar{s}) = \langle e(E), [M] \rangle = m$.

(c) Write $j_* \colon H_n(M) \to H_n(M, Q)$. By @lem:cell-skeleta, $H_n(M, Q)$ is free with the basis $e_\alpha$, and $H_n(Q) = 0$. So $j_*$ is injective, by the exact sequence of the pair. By part 1 of @thm:pdual-fundamental-class, $H_n(M) \cong \mathbb{Z}$ with the generator $[M]$. So $j_*[M] = c \, e_\alpha$ with $c \neq 0$. Then $c \, \partial e_\alpha = \partial j_* [M] = 0$ in $H_{n-1}(Q)$. This group is a subgroup of the free group $H_{n-1}(Q, M^{n-2})$, by @lem:cell-skeleta, so it has no torsion, and $\partial e_\alpha = 0$. So $e_\alpha$ lies in the image of $j_*$, and $c = \pm 1$. Now @eq:thsm-obstruction-euler and @eq:thsm-obstruction-cells give
$$ m = \langle e(E), [M] \rangle = \langle j^* o(s), [M] \rangle = \langle o(s), j_*[M] \rangle = \pm \langle o(s), e_\alpha \rangle = \pm \epsilon_n \deg f_\alpha . $$
So $|\deg f_\alpha| = |m|$. The index of the one zero and the degree of the section on the boundary of the cell agree up to sign. For $TM_g$ the number is $|2 - 2g|$.
:::

::: solution exr:thsm-cp2-split
Give $T\mathbb{C}P^2$ a metric. A subbundle $A$ then has the orthogonal complement $B$, and $T\mathbb{C}P^2 \cong A \oplus B$. Orient $\mathbb{C}P^2$ as a complex manifold. By @thm:thsm-tangent, $\langle e(T\mathbb{C}P^2), [\mathbb{C}P^2] \rangle = \chi(\mathbb{C}P^2) = 3$, since the groups of $\mathbb{C}P^2$ are $\mathbb{Z}, 0, \mathbb{Z}, 0, \mathbb{Z}$.

*Rank $1$ or $3$.* Then $A$ or $B$ is a line bundle. By @thm:cup-projective, $H^1(\mathbb{C}P^2; \mathbb{Z}/2) = 0$, so the line bundle is trivial by @prop:swhc-line-bundles. So $T\mathbb{C}P^2$ has a section without zeros, and $e(T\mathbb{C}P^2) = 0$ by part 5 of @prop:thsm-euler. This contradicts the number $3$.

*Rank $2$.* Then $A$ and $B$ have the rank $2$. Their classes $w_1$ lie in $H^1(\mathbb{C}P^2; \mathbb{Z}/2) = 0$, so both are orientable, by @prop:swhc-orientable. Orient $A$, and orient $B$ so that the isomorphism $A \oplus B \cong T\mathbb{C}P^2$ preserves the orientations. Write $e(A) = a h$ and $e(B) = b h$, with integers $a$ and $b$. By parts 1 and 4 of @prop:thsm-euler, $e(T\mathbb{C}P^2) = a b \, h^2$. By @exr:thsm-hyperplane, $\langle h^2, [\mathbb{C}P^2] \rangle = 1$, so $a b = 3$. Hence $a$ and $b$ are odd.

Now restrict to the line $S = \{ z_2 = 0 \} \cong \mathbb{C}P^1$, with the inclusion $i$. Then $T\mathbb{C}P^2|_S \cong TS \oplus \nu_S$. The classes $w_1$ over $S \cong S^2$ are $0$. By the Whitney formula and @prop:thsm-top-class,
$$ w_2(T\mathbb{C}P^2|_S) = w_2(TS) + w_2(\nu_S) = \rho \, e(TS) + \rho \, e(\nu_S) . $$
Here $\langle e(TS), [S] \rangle = 2$ and $\langle e(\nu_S), [S] \rangle = 1$, by Section 3.6. So $w_2(T\mathbb{C}P^2|_S)$ is the nonzero element of $H^2(S; \mathbb{Z}/2)$. On the other side,
$$ w_2(A|_S \oplus B|_S) = \rho \, i^* e(A) + \rho \, i^* e(B) = (a + b) \, \rho \, i^* h = 0 , $$
since $a + b$ is even. This is a contradiction. So $T\mathbb{C}P^2$ has no subbundle of rank $1$, $2$ or $3$. @cor:thsm-indecomposable proves the same for $TS^{2m}$.
:::

::: solution exr:thsm-complexified
(a) On each fibre, $V \otimes_{\mathbb{R}} \mathbb{C} \to V \oplus V$, $v \otimes (a + i b) \mapsto (a v, b v)$, is a real linear isomorphism. It is defined without choices, so in local trivializations it is a constant matrix. So it gives an isomorphism of real bundles $E \cong TS^2 \oplus TS^2$.

(b) By @exr:swhc-sphere, $w(TS^2) = 1$. The Whitney formula gives $w(E) = w(TS^2)^2 = 1$, so $w_1(E) = 0$ and $w_2(E) = 0$. By @prop:swhc-orientable, $E$ is orientable. Orient it. The sphere $S^2$ is a CW complex that equals its $2$-skeleton, and $E$ has the rank $4 \geq 3$. So @thm:swhc-w2 shows that $E$ is trivial.

(c) The class $e(E)$ lies in $H^4(S^2) = 0$. So it is $0$ for every bundle of rank $4$ over $S^2$, trivial or not.
:::
