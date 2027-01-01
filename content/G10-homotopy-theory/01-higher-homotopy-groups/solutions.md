---
title: Solutions
---

## Check yourself

::: answer chk:hhgp-opening
1. The group $H_3(S^2)$ is $0$, so each homomorphism into it is $0$. Homology in degree $3$ cannot see the map, although $\eta$ is onto.
2. The point $(z, w) \in S^3$ lies over $[0 : 1]$ exactly when $z = 0$. Then $|w| = 1$, so the fibre is $\{ (0, \lambda) : |\lambda| = 1 \}$. Over $[1 : 1]$ we need $z = w$, and $|z|^2 + |w|^2 = 1$ gives $|z| = 1/\sqrt{2}$. So the fibre is $\{ (\lambda, \lambda) : |\lambda| = 1/\sqrt{2} \}$.
3. Apply @cor:cell-spheres-homotopy with $k = 2$ and $n = 3$. Since $2 < 3$, each map $S^2 \to S^3$ is nullhomotopic.
:::

::: answer chk:hhgp-groups
1. The map $f + g$ uses $f$ on $[0, \frac12]$ and $g$ on $[\frac12, 1]$. In $(f + g) + h$ the map $f + g$ runs on $[0, \frac12]$ at twice the speed. So $f$ runs on $[0, \frac14]$, $g$ on $[\frac14, \frac12]$ and $h$ on $[\frac12, 1]$.
2. The proof slides the two halves past each other in a second coordinate. For $n = 1$ the cube $I^1$ has no second coordinate, so there is no room for the slide.
3. By part 1 of @prop:hhgp-abelian, $f(1 - s_1, s_2)$ represents the inverse of $[f]$ for $+_1$. The same proof, with the two coordinates exchanged, shows that $f(s_1, 1 - s_2)$ represents the inverse for $+_2$. By part 2 the two sums give the same group, and a group has one inverse for each element. So the two classes are equal.
:::

::: answer chk:hhgp-basepoint
1. Let $F(s, t) = f(s)$. On $\partial I^n$ it is $x_0 = \gamma(1 - t)$. So @lem:hhgp-track gives $[F_1] = [\gamma F_0]$, that is $[f] = [\gamma f]$.
2. The generator acts by $k \mapsto -k$, so the orbits are $\{ 0 \}$ and the sets $\{ k, -k \}$ for $k \ge 1$. By part 2 of @prop:hhgp-free-classes the free classes correspond to the orbits. So there is one free class for each $k \ge 0$, and the free classes are in bijection with $\mathbb{N}$.
3. Part 1 holds for each homotopy, and the base point may move along it. The change of base point $\beta_\gamma$ along the track corrects for this. So the proof never needs a based homotopy inverse.
:::

::: answer chk:hhgp-products-coverings
1. By @prop:hhgp-product, $\pi_n(S^1 \times S^2) \cong \pi_n(S^1) \times \pi_n(S^2)$. By @ex:hhgp-circle-torus-rp, $\pi_n(S^1) = 0$ for $n \ge 2$. So $\pi_n(S^1 \times S^2) \cong \pi_n(S^2)$.
2. By @prop:hhgp-covering, $\pi_n(L(m, r)) \cong \pi_n(S^3)$ for $n \ge 2$. For $n = 2$, @prop:hhgp-spheres gives $\pi_2(S^3) = 0$, so $\pi_2(L(m, r)) = 0$. For $n = 3$ the same proposition gives $\pi_3(L(m, r)) \cong \pi_3(S^3)$.
3. The map $D$ is a homomorphism with $D(e_k) = t^k$. So $D(e_2 - 3 e_{-1}) = t^2 - 3 t^{-1}$, and $a = e_0 + e_1$ has $D(a) = 1 + t$.
:::

::: answer chk:hhgp-relative
1. For $n = 1$ the face $I^0$ is the point $0$, and $J^0$ is the point $1$. So a map of triples is a path $f$ with $f(0) \in A$ and $f(1) = x_0$. A homotopy of triples keeps $f_t(1) = x_0$ and lets $f_t(0)$ move in $A$.
2. Section 1.4 gives $\pi_1(S^1) \cong \mathbb{Z}$ and $\pi_k(S^1) = 0$ for $k \ge 2$, and $\pi_k(D^2) = 0$ for all $k$. The circle is path-connected, so by exactness at $\pi_1(D^2, S^1)$ each class there is $j_*[g]$ with $[g] \in \pi_1(D^2) = 0$. So $\pi_1(D^2, S^1)$ has one element. For $n \ge 2$ the terms $\pi_n(D^2)$ and $\pi_{n-1}(D^2)$ are $0$, so $\partial \colon \pi_n(D^2, S^1) \to \pi_{n-1}(S^1)$ is bijective. So $\pi_2(D^2, S^1) \cong \mathbb{Z}$, and $\pi_n(D^2, S^1) = 0$ for $n \ge 3$.
3. Each map of triples $f \colon (I^n, \partial I^n, J^{n-1}) \to (X, X, x_0)$ is a map into $A = X$. The constant homotopy is a homotopy rel $\partial I^n$ to a map into $A$. So @prop:hhgp-compression-criterion says that $[f]$ is the base point.
:::

::: answer chk:hhgp-loops
1. Let $G(s)$ be the loop $t \mapsto F(t, s)$. Then $[G] \in \pi_1(\Omega X)$ corresponds to $[F]$.
2. The sum on $\pi_n(\Omega X)$ uses the first coordinate $s_1$ of $G$. In $F(t, s)$ this is the second coordinate of $I^{n+1}$, so it gives the sum $+_2$. The group $\pi_{n+1}(X)$ uses $+_1$. Part 2 of @prop:hhgp-abelian, with $n + 1 \ge 2$, says that $+_1$ and $+_2$ give the same group. For $n = 0$ the corollary claims only a bijection, so it needs no sum.
3. In $\Sigma X$ the set $\partial I \times X \cup I \times \{ x_0 \}$ becomes one point. What remains is the segment $I \times \{ x_1 \}$ with its two ends glued to that point, so $\Sigma X$ is a circle. In $S X$ the two segments $\{ x_0 \} \times [-1, 1]$ and $\{ x_1 \} \times [-1, 1]$ are joined at both ends, so $S X$ is a circle too.
:::

::: answer chk:hhgp-h-spaces
1. We get $(f \odot g)(t) = e^{2 \pi i t} e^{-2 \pi i t} = 1$, the constant loop at the base point. So @cor:hhgp-h-space-sum gives $[f] + [g] = 0$, and $[g] = -[f]$. This agrees with $g(t) = f(1 - t)$.
2. The operation $\circ = +$ has the unit $0$. The operation $\max$ has no unit, since no integer $e$ has $\max(a, e) = a$ for every $a \in \mathbb{Z}$. The interchange law fails too: for $a = d = 1$ and $b = c = 0$ the left side of @eq:hhgp-eh-interchange is $\max(1, 0) + \max(0, 1) = 2$, and the right side is $\max(1, 1) = 1$.
3. By @ex:hhgp-rp2-action the space $\mathbb{R}P^2$ is not abelian. By @prop:hhgp-h-space-action a path-connected H-space is abelian. The isomorphism $\pi_n(S^2) \cong \pi_n(\mathbb{R}P^2)$ says nothing about the action of $\pi_1(\mathbb{R}P^2)$, since $S^2$ is simply connected.
:::

::: answer chk:hhgp-whitehead-product
1. The case $k = l = 1$ of @prop:hhgp-smash-spheres gives a homeomorphism $S^1 \wedge S^1 \to S^2$. By @def:hhgp-smash the set $S^1 \vee S^1$ goes to one point, the base point of $S^1 \wedge S^1$.
2. By @ex:hhgp-hopf-ab, $H(g_{2,3}) = 2 \cdot 3 = 6$, and $H(\eta) = 1$. Since $H$ is a homomorphism, $H(g_{2,3} + \eta) = 6 + 1 = 7$.
3. The proof needs $y x = x y$, and @thm:cup-commutative gives $y x = (-1)^{n^2} x y$. This is $x y$ only for even $n$. For odd $n$ we get $(x + y)^2 = x y + y x = 0$, and part 1 of @prop:cup-hopf-basic says that $H(f) = 0$ for every $f$.
:::

::: answer chk:hhgp-computing
1. Order the hexagon edges as $[v, v + 1]$ for $v = 0, \ldots, 4$ and $[0, 5]$. Then the cycles are $c_{\mathcal{K}} = \sum_{v=0}^{4} [v, v + 1] - [0, 5]$ and $c_{\mathcal{L}} = [0, 1] + [1, 2] - [0, 2]$. Over $\tau = [0, 1]$ lie $[0, 1]$ and $[3, 4]$, each with $\varepsilon_\sigma = 1$ and the identity permutation, so the degree is $1 \cdot (1 + 1) = 2$. Over $[1, 2]$ lie $[1, 2]$ and $[4, 5]$, with the same result. Over $\tau = [0, 2]$, with $\varepsilon_\tau = -1$, lie $[2, 3]$ and $[0, 5]$. The edge $[2, 3]$ has $\varepsilon_\sigma = 1$, and $f(2) = w_1$, $f(3) = w_0$, so its sign is $-1$. The edge $[0, 5]$ has $\varepsilon_\sigma = -1$ and the sign $1$. The formula gives $(-1)(-1 - 1) = 2$. So the degree is $2$ at each edge.
2. The fold sends no vertex to $-e_0$. So no top simplex maps onto a simplex $\tau$ that contains $-e_0$, the sum @eq:hhgp-simplicial-degree at such a $\tau$ is empty, and it gives $0$. The formula gives the same number $\deg |f|$ at every $\tau$. So it gives $0$ at every top simplex, and over a simplex with preimages the signs cancel.
3. The point $(z, w)$ lies over $[c : 1]$ exactly when $z^2 = c w^2$, that is $z = \zeta w$ with $\zeta^2 = c$. There are two values of $\zeta$, and each gives a circle $\{ (\zeta \lambda, \lambda) : |\lambda| = s \}$ with $s^2 (1 + |c|) = 1$. These two circles are disjoint, so the fibre has two components. As $\lambda$ goes once round, both $z = \zeta \lambda$ and $w = \lambda$ go once round. So each component winds once in each direction.
:::

## Exercises

::: solution exr:hhgp-contractible
1. The map $X \to \{ x_0 \}$ is a homotopy equivalence. By part 2 of @prop:hhgp-homotopy-invariance it induces a bijection $\pi_n(X, x_0) \to \pi_n(\{ x_0 \}, x_0)$ for each $n \ge 0$. A point has one map $I^n \to \{ x_0 \}$ and one path component. So each $\pi_n(X, x_0)$ has one element.
2. Let $H(s, t) = (1 - t) f(s) + t x_0$. It lies in $C$, since $C$ is convex, and it is continuous. For $s \in \partial I^n$ we have $f(s) = x_0$, so $H(s, t) = x_0$. Also $H_0 = f$, and $H_1$ is the constant map.
3. Let $i \colon S^{m-1} \to \mathbb{R}^m \setminus \{ 0 \}$ be the inclusion and $r(x) = x / |x|$. Then $r \circ i = \mathrm{id}$, and $H(x, t) = (1 - t) x + t x / |x|$ is a homotopy from $\mathrm{id}$ to $i \circ r$. It never takes the value $0$, since it is a positive multiple of $x$. So $i$ is a homotopy equivalence, as in @prop:htpy-punctured-space. By part 2 of @prop:hhgp-homotopy-invariance, $i_*$ is an isomorphism for $n \ge 1$. If $n < m - 1$, part 1 of @prop:hhgp-spheres says that $\pi_n(S^{m-1}, x_0)$ has one element. The proposition uses $s_0$, but the sphere is path-connected, so @prop:hhgp-change-basepoint moves the result to $x_0$.
:::

::: solution exr:hhgp-retract
1. We have $r \circ i = \mathrm{id}_A$, so $r_* \circ i_* = \mathrm{id}$ by part 3 of @prop:hhgp-induced. A map with a left inverse is injective, and a map with a right inverse is onto. So $i_*$ is injective and $r_*$ is onto.
2. For $n \ge 2$ the groups are abelian. Let $\Theta(z) = (r_* z, z - i_* r_* z)$. Since $r_*(z - i_* r_* z) = r_* z - r_* z = 0$, this is a homomorphism $\pi_n(X, x_0) \to \pi_n(A, x_0) \oplus \ker r_*$. Let $\Theta'(a, k) = i_* a + k$. Then $\Theta \Theta'(a, k) = (a + r_* k, i_* a + k - i_* a) = (a, k)$, since $r_* k = 0$. Also $\Theta' \Theta(z) = i_* r_* z + z - i_* r_* z = z$. So $\Theta$ is an isomorphism.
3. Suppose that $r \colon D^{m+1} \to S^m$ is a retraction, and take $x_0 = s_0$. By part 1, $r_* \colon \pi_m(D^{m+1}, s_0) \to \pi_m(S^m, s_0)$ is onto. The disc is convex, so $\pi_m(D^{m+1}, s_0)$ has one element by @exr:hhgp-contractible. But $\deg$ maps $\pi_m(S^m, s_0)$ onto $\mathbb{Z}$ by part 2 of @prop:hhgp-spheres, so this group is infinite. This is a contradiction.
:::

::: solution exr:hhgp-sphere-classes
1. By part 2 of @lem:hhgp-cube-sphere, $[g] = 0$ exactly when $g$ is homotopic rel $s_0$ to the constant map. Suppose that $g$ extends to $D^{n+1}$. By @prop:htpy-nullhomotopic-extends, $g$ is homotopic to a constant map. By @lem:hhgp-based-null, it is then homotopic rel $s_0$ to the constant map with the value $x_0$. So $[g] = 0$. Conversely, if $[g] = 0$, then $g$ is nullhomotopic, and it extends to $D^{n+1}$ by @prop:htpy-nullhomotopic-extends.
2. Recall that $\varphi_n(s) = (-\cos \pi |v|, -\sin(\pi |v|) \, v / |v|)$, with $u = 2 s - \mathbb{1}$ and $v = (\| u \|_\infty / |u|) \, u$. The change $s_1 \mapsto 1 - s_1$ changes $u_1$ to $-u_1$ and leaves $\| u \|_\infty$ and $|u|$ unchanged. So it changes $v_1$ to $-v_1$ and leaves $|v|$ unchanged. In $\varphi_n(s)$ the coordinate $v_1$ appears only in $y_2$. So $\varphi_n(1 - s_1, s_2, \ldots, s_n) = \rho(\varphi_n(s))$. At $u = 0$ both sides are $(-1, 0, \ldots, 0)$. Hence $g \circ \rho \circ \varphi_n$ is the map $\bar{f}$ for $f = g \circ \varphi_n$. Also $\rho(s_0) = s_0$, so $g \circ \rho$ is based. By part 1 of @prop:hhgp-abelian, $[g \circ \rho] = [\bar{f}] = -[f] = -[g]$.
3. The class $\iota_n$ is $[\mathrm{id}]$, and $\deg \iota_n = 1$. Since $\deg$ is a homomorphism (@prop:hhgp-spheres), $\deg(-\iota_n) = -1$. By part 2 with $g = \mathrm{id}$, $-\iota_n = [\rho]$. The map $\rho$ is the reflection in the hyperplane $y_2 = 0$, so it has degree $-1$ by part 6 of @thm:cell-degree-properties. Both ways give $-1$.
:::

::: solution exr:hhgp-disc-sequence
The disc is convex, so $\pi_i(D^n, x_0)$ has one element for each $i \ge 0$ by @exr:hhgp-contractible.

1. For $i \ge 2$ the sequence contains $\pi_i(D^n) \to \pi_i(D^n, S^{n-1}) \xrightarrow{\partial} \pi_{i-1}(S^{n-1}) \to \pi_{i-1}(D^n)$, and the two ends have one element. Exactness at $\pi_{i-1}(S^{n-1})$ says that each element is in the image of $\partial$. Exactness at $\pi_i(D^n, S^{n-1})$ says that only the base point goes to the base point. The map $\partial$ is a homomorphism, since the sum uses $s_1$ and $\partial$ restricts to the face $s_i = 0$. So $\partial$ is an isomorphism.
2. The disc is path-connected and meets $S^{n-1}$. Let $n \ge 2$ and $1 \le i \le n - 1$. For $i = 1$, the sphere $S^{n-1}$ is path-connected, so by exactness at $\pi_1(D^n, S^{n-1})$ each class is $j_*[g]$ with $[g] \in \pi_1(D^n)$. So this set has one element. For $2 \le i \le n - 1$, part 1 gives $\pi_i(D^n, S^{n-1}) \cong \pi_{i-1}(S^{n-1})$. This group has one element by part 1 of @prop:hhgp-spheres, since $i - 1 < n - 1$, and by @prop:hhgp-change-basepoint for the base point $x_0$. For $n = 1$ the condition on $0$-connected pairs asks only that each path component meets $A$. So the pair is $(n-1)$-connected. It is not $n$-connected. For $n \ge 2$, part 1 gives $\pi_n(D^n, S^{n-1}) \cong \pi_{n-1}(S^{n-1})$, and the degree maps this group onto $\mathbb{Z}$. For $n = 1$, part 3 shows that $\pi_1(D^1, S^0, 1)$ has two elements.
3. An element is the class of a path $f$ in $[-1, 1]$ with $f(0) \in \{ -1, 1 \}$ and $f(1) = 1$. The map $\partial [f]$ is the component of $f(0)$. The interval is path-connected, so by exactness at $\pi_0(S^0)$ both points of $S^0$ are of the form $\partial [f]$. So there are at least two classes. Let $f$ and $f'$ start at the same point $p$. The homotopy $(1 - u) f + u f'$ stays in $[-1, 1]$, keeps the start at $p$ and the end at $1$. So $[f] = [f']$, and there are exactly two classes.
:::

::: solution exr:hhgp-wedge-summand
1. Let $\Psi(z) = (r_{X*} z, r_{Y*} z)$. We have $r_X \circ i_X = \mathrm{id}_X$, and $r_X \circ i_Y$ is the constant map at $x_0$, which induces $0$. In the same way for $r_Y$. So $\Psi \Phi(a, b) = (a, b)$. The groups are abelian for $n \ge 2$, so $\Phi$ is a homomorphism, and $\Psi \Phi = \mathrm{id}$ shows that $\Phi$ is injective. Each $z$ is $\Phi \Psi z + (z - \Phi \Psi z)$, and $\Psi(z - \Phi \Psi z) = 0$. If $\Phi(w) \in \ker \Psi$, then $w = \Psi \Phi(w) = 0$. So $\pi_n(X \vee Y) = \operatorname{im} \Phi \oplus \ker \Psi$.
2. For $n = 1$ the proof uses that $i_{X*} a$ and $i_{Y*} b$ commute, and this can fail. By @prop:svk-wedge, $\pi_1(S^1 \vee S^1)$ is the free group on the classes $a$ and $b$ of the two circles. Here $\Phi(k, l) = a^k b^l$. Then $\Phi(1, 1) = a b$, but $\Phi(0, 1) \Phi(1, 0) = b a$, and $a b \ne b a$ by @prop:svk-reduced-words. So $\Phi$ is not a homomorphism. Its image $\{ a^k b^l \}$ is not even a subgroup: it contains $b$ and $a$, but not the reduced word $b a$.
:::

::: solution exr:hhgp-compute-link
*Part 1.* The point $(z, w)$ lies over $[c : 1]$ exactly when $z^2 = c w^3$ with $w \ne 0$. Put $r = |z|$ and $s = |w|$. Then $r^2 = |c| s^3$ and $r^2 + s^2 = 1$. The function $s \mapsto |c| s^3 + s^2$ increases strictly from $0$ to $|c| + 1$ on $[0, 1]$, so there is exactly one $s \in (0, 1)$ with $|c| s^3 = 1 - s^2$. So the fibre lies on one torus $|z| = r$, $|w| = s$. Write $z = r e^{i \alpha}$, $w = s e^{i \beta}$ and $\theta = \arg c$. The condition is $2 \alpha - 3 \beta \equiv \theta \pmod{2 \pi}$. Choose $\alpha_0$ with $2 \alpha_0 = \theta$, and let $\alpha(t) = \alpha_0 + 6 \pi t$ and $\beta(t) = 4 \pi t$ for $t \in [0, 1]$. This curve satisfies the condition, it is closed, and $z$ goes $3$ times round while $w$ goes $2$ times round. It meets each point of the fibre. For a solution $(\alpha, \beta)$, the condition $\beta(t) \equiv \beta$ gives two values of $t$ modulo $1$, which differ by $\frac12$. They give values of $\alpha(t)$ that differ by $3 \pi$. Each of them satisfies $2 \alpha(t) \equiv 2 \alpha$, so one of them gives $\alpha(t) \equiv \alpha \pmod{2 \pi}$. The curve has no double point on $[0, 1)$, since $t - t' \in \frac12 \mathbb{Z}$ and $t - t' \in \frac13 \mathbb{Z}$ give $t = t'$. So the fibre is one closed curve.
*Part 2.* In a test file of the package `degrees`, call `FibreLink` for $c_1 = i$ and $c_2 = -2$:

```go
gauss, crossings, err := FibreLink(2, 3, 1i, -2, 1000)
```

With $1000$ vertices on each curve the program gives `crossings = -6` and the Gauss integral `gauss = -6.000291`, with `err == nil`. The sign of the linking number depends on the orientations of the two curves, and $|\operatorname{lk}| = 6$. By @ex:hhgp-hopf-ab, $H(g_{2,3}) = 2 \cdot 3 = 6$. So the absolute values agree. The text does not prove that the Hopf invariant is a linking number. This computation agrees with that claim for one map.
:::

::: solution exr:hhgp-relative-action
*The drag is a map of triples.* We have $m(s) \le 1$, and $m(s) = 1$ on $J^{n-1}$. On the face $I^{n-1}$ we have $s_n = 0$, so $m(s) = 2 \| s' - c' \|_\infty$. Put $\sigma(s) = (c' + 2(s' - c'), 2 s_n)$. Where $m(s) \le \frac12$ the point $\sigma(s)$ lies in $I^n$. Where $m(s) = \frac12$ it lies in $J^{n-1}$, since either a coordinate of $c' + 2(s' - c')$ is $0$ or $1$, or $2 s_n = 1$. There both lines give $x_0 = \gamma(1)$, so $\gamma f$ is continuous. On $J^{n-1}$ the value is $\gamma(0) = x_0$. On the face, $\sigma$ maps points with $m(s) \le \frac12$ into the face, where $f$ takes values in $A$. The other points of the face go to $\gamma$, which lies in $A$. So $\gamma f$ is a map of triples.

*A relative track lemma.* Let $F \colon I^n \times I \to X$ map $I^{n-1} \times I$ into $A$, with $F(s, t) = \gamma(1 - t)$ for $s \in J^{n-1}$. We claim $[F_1] = [\gamma F_0]$ in $\pi_n(X, A, x_0)$. Copy the proof of @lem:hhgp-track with our $m$, with $\sigma(s)$ in place of $c + 2(s - c)$, and with $\sigma_\mu(s) = (c' + (s' - c')/\mu, s_n / \mu)$ in place of $c + (s - c)/\mu$. The proof uses three facts, and they hold here. First, $m = 1$ on $J^{n-1}$. Second, $\sigma$ and $\sigma_\mu$ send the points with $m(s) = \frac12$, or $m(s) = \mu$, into $J^{n-1}$. Third, they map the face into the face. So $H$ and $K$ are homotopies of triples: on $J^{n-1}$ they take the value $x_0$, and on the face they take values in $A$, since $F$ maps the face into $A$ and $\gamma$ lies in $A$.

*The relative standard drag.* For a path $\lambda$ in $A$ that ends at $x$ and a map of triples $f$ into $(X, A, x)$, let $\Phi^{\lambda, f}(s, t)$ be $f(\sigma_\mu(s))$ where $m(s) \le \mu$, and $\lambda(3 - 2 m(s) - t)$ where $m(s) \ge \mu$, with $\mu = 1 - \frac{t}{2}$. As in Section 1.3, both lines give $x$ at $m(s) = \mu$. The value on $J^{n-1}$ is $\lambda(1 - t)$, the face goes into $A$, and the homotopy runs from $f$ to $\lambda f$.

1. Now the proofs of parts 1 to 4 of @prop:hhgp-change-basepoint carry over, with the relative track lemma in place of @lem:hhgp-track. In part 1 the homotopies of $\gamma$ stay in $A$. In part 2 the sum uses $s_1$, which is one of the coordinates of $s'$ since $n \ge 2$. On the line $s_1 = \frac12$ both parts of $\Phi^{\gamma, f} + \Phi^{\gamma, g}$ take their values on $J^{n-1}$, which are $\gamma(1 - t)$. So $\gamma \cdot [f] = [\gamma f]$ is well defined, it is a homomorphism, and $(\gamma \cdot \delta) \cdot a = \gamma \cdot (\delta \cdot a)$. The constant loop acts as the identity, so each $\gamma$ acts by an automorphism with the inverse $\bar{\gamma}$.
2. On the face $s_n = 0$ we have $m(s) = 2 \| s' - c' \|_\infty$ and $\sigma(s) = (c' + 2(s' - c'), 0)$. So the restriction of $\gamma f$ to the face is the map @eq:hhgp-drag in $I^{n-1}$, built from the restriction of $f$. So $\partial (\gamma \cdot a) = \gamma \cdot \partial a$. Next let $b = [g] \in \pi_n(X, x_0)$, and let $G$ be the absolute standard drag @eq:hhgp-standard-drag for $\gamma$ and $g$. On $\partial I^n$ it takes the value $\gamma(1 - t)$, which lies in $A$. So $G$ satisfies the conditions of the relative track lemma. It gives $[G_1] = [\gamma^{\mathrm{rel}} g]$ in $\pi_n(X, A, x_0)$, where $\gamma^{\mathrm{rel}} g$ is the relative drag. Here $G_1$ is the absolute drag of $g$, which represents $i_* \gamma \cdot b$. So $j_*(i_* \gamma \cdot b) = \gamma \cdot j_* b$.
:::

::: solution exr:hhgp-relative-pi1
1. Since $A$ is path-connected, $\pi_0(A)$ has one element. By exactness at $\pi_1(X, A, x_0)$ each class is $j_*[g]$, so $j_*$ is onto. Let $a$ be a loop in $A$ at $x_0$, and suppose that $\gamma \simeq_p a \cdot \gamma'$. Let $G(t, u) = (a \cdot \gamma')(\frac{u}{2} + (1 - \frac{u}{2}) t)$. Then $G_0 = a \cdot \gamma'$ and $G_1 = \gamma'$. Also $G(0, u) = a(u) \in A$ and $G(1, u) = x_0$. So $G$ is a homotopy of triples, and $j_*[\gamma] = j_*[a \cdot \gamma'] = j_*[\gamma']$. Conversely, let $F \colon I \times I \to X$ be a homotopy of triples from $\gamma$ to $\gamma'$. Put $a(u) = F(0, u)$. It is a loop in $A$, since $a(0) = \gamma(0) = x_0$ and $a(1) = \gamma'(0) = x_0$. In the square, the bottom edge $t \mapsto (t, 0)$ is homotopic rel the ends to the path that goes up the left edge, along the top edge and down the right edge. The straight line homotopy does this, since the square is convex. Compose with $F$. This gives $\gamma \simeq_p a \cdot (\gamma' \cdot c)$, since $F(1, u) = x_0$. By @prop:fgrp-path-laws, $[\gamma] = [a][\gamma'] \in K [\gamma']$.
2. By @prop:svk-wedge, $\pi_1(X)$ is free on the classes $a$ and $b$ of the two circles, and $K$ is the subgroup $\langle a \rangle$ of the powers of $a$. Suppose that a group law makes $j_*$ a homomorphism. Its identity is $j_*(1)$, so its kernel is $j_*^{-1}(j_*(1))$. By part 1 this is $K \cdot 1 = K$. A kernel is a normal subgroup. But $b a b^{-1}$ is a reduced word that is not a power of $a$, so $b a b^{-1} \notin K$ by @prop:svk-reduced-words. This is a contradiction.
:::

::: solution exr:hhgp-group-abelian
1. The map $F(s, t) = \gamma(1 - t) f(s)$ is continuous, since the product of $G$ is continuous. For $s \in \partial I^n$ we have $f(s) = e$, so $F(s, t) = \gamma(1 - t)$. Also $F_0 = \gamma(1) f = f$ and $F_1 = \gamma(0) f = f$. So @lem:hhgp-track gives $[f] = [\gamma f] = \gamma \cdot [f]$.
2. Left translation $L_g(x) = g x$ is a based map $(G, e) \to (G, g)$, and $L_{g^{-1}}$ is its inverse. By part 3 of @prop:hhgp-induced, $(L_{g^{-1}})_* (L_g)_* = \mathrm{id}$ and $(L_g)_* (L_{g^{-1}})_* = \mathrm{id}$. So $(L_g)_*$ is an isomorphism $\pi_n(G, e) \to \pi_n(G, g)$. This needs no path from $e$ to $g$.
3. Let $x, y \in G_0$, with paths $\alpha$ from $e$ to $x$ and $\beta$ from $e$ to $y$. Then $t \mapsto \alpha(t) \beta(t)^{-1}$ is a path from $e$ to $x y^{-1}$, so $G_0$ is a subgroup. For $g \in G$, the path $t \mapsto g \alpha(t) g^{-1}$ runs from $e$ to $g x g^{-1}$, so $G_0$ is normal. The homeomorphism $L_g$ maps path components onto path components, and it maps $G_0$ to the component of $g$. So the path components are the cosets $g G_0$. So $\pi_0(G)$ is the set $G / G_0$, and it is a group since $G_0$ is normal.
:::

::: solution exr:hhgp-lean-product
A cube map into $X \times Y$ is a pair of cube maps. We compose with `ContinuousMap.fst` and `ContinuousMap.snd` in one direction, and pair with `ContinuousMap.prodMk` in the other. Composition respects homotopy rel the boundary by `HomotopicRel.comp_continuousMap`. Pairing respects it by `HomotopyRel.prod`. The two composites are the identity already on representatives, so `GenLoop.ext` proves both inverse laws.

```lean
import Mathlib.Topology.Homotopy.HomotopyGroup
import Mathlib.Topology.Homotopy.Product

open scoped Topology

variable {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] {x : X} {y : Y}

def genLoopFst (n : ℕ) (p : Ω^ (Fin n) (X × Y) (x, y)) : Ω^ (Fin n) X x :=
  ⟨ContinuousMap.fst.comp p.val, fun t ht => by
    show (p.val t).1 = x
    rw [p.2 t ht]⟩

def genLoopSnd (n : ℕ) (p : Ω^ (Fin n) (X × Y) (x, y)) : Ω^ (Fin n) Y y :=
  ⟨ContinuousMap.snd.comp p.val, fun t ht => by
    show (p.val t).2 = y
    rw [p.2 t ht]⟩

def genLoopPair (n : ℕ) (p : Ω^ (Fin n) X x) (q : Ω^ (Fin n) Y y) :
    Ω^ (Fin n) (X × Y) (x, y) :=
  ⟨p.val.prodMk q.val, fun t ht => by
    show (p.val t, q.val t) = (x, y)
    rw [p.2 t ht, q.2 t ht]⟩

def piFst (n : ℕ) : π_ n (X × Y) (x, y) → π_ n X x :=
  Quotient.map (genLoopFst n) fun _ _ h =>
    ContinuousMap.HomotopicRel.comp_continuousMap h ContinuousMap.fst

def piSnd (n : ℕ) : π_ n (X × Y) (x, y) → π_ n Y y :=
  Quotient.map (genLoopSnd n) fun _ _ h =>
    ContinuousMap.HomotopicRel.comp_continuousMap h ContinuousMap.snd

def piPair (n : ℕ) : π_ n X x → π_ n Y y → π_ n (X × Y) (x, y) :=
  Quotient.map₂ (genLoopPair n) fun _ _ h₁ _ _ h₂ => by
    obtain ⟨F⟩ := h₁
    obtain ⟨G⟩ := h₂
    exact Nonempty.intro (F.prod G)

def piProdEquiv (n : ℕ) : π_ n (X × Y) (x, y) ≃ π_ n X x × π_ n Y y where
  toFun a := (piFst n a, piSnd n a)
  invFun b := piPair n b.1 b.2
  left_inv a := by
    induction a using Quotient.inductionOn with
    | h p => exact congrArg (Quotient.mk _) (GenLoop.ext _ _ fun t => rfl)
  right_inv b := by
    obtain ⟨b₁, b₂⟩ := b
    induction b₁ using Quotient.inductionOn with
    | h p =>
      induction b₂ using Quotient.inductionOn with
      | h q =>
        exact Prod.ext (congrArg (Quotient.mk _) (GenLoop.ext _ _ fun t => rfl))
          (congrArg (Quotient.mk _) (GenLoop.ext _ _ fun t => rfl))

example (n : ℕ) : Nonempty (π_ n (X × Y) (x, y) ≃ π_ n X x × π_ n Y y) :=
  ⟨piProdEquiv n⟩
```
:::

::: solution exr:hhgp-wedge-action
1. Give $\tilde{X}$ the cells of @ex:hhgp-wedge-pi2: the integers as $0$-cells, the unit intervals as $1$-cells and one $2$-cell in each $S^2_k$. The line $\mathbb{R}$ is a contractible subcomplex, and $\tilde{X} / \mathbb{R}$ is the wedge $\bigvee_k S^2_k$. By @prop:cw-quotient-contractible the quotient map $Q$ is a homotopy equivalence, so $Q_*$ is an isomorphism on $\pi_2$ by @prop:hhgp-homotopy-invariance. Let $r'_k$ collapse every sphere of the wedge except $S^2_k$. Then $r_k = r'_k \circ Q$. Put $D'(b) = \sum_k \deg[r'_k \circ b] \, t^k$, so that $D = D' \circ Q_*$. By the fact from Section 3.5, $\pi_2(\bigvee_k S^2_k)$ is free abelian on the classes $[j_k]$ of the inclusions. Since $D'[j_k] = t^k$, the map $D'$ sends a basis to a basis, so it is an isomorphism. So $D$ is an isomorphism, and so is $D \circ (p_*)^{-1}$ by @prop:hhgp-covering. In the example, $p_* e_0 = \iota$ and $p_*(T a) = \gamma \cdot p_* a$, so $p_*(T^k e_0) = \gamma^k \cdot \iota$ for all $k \in \mathbb{Z}$. Also $D(T^k e_0) = t^k$. So $D (p_*)^{-1}$ sends $\gamma^k \cdot \iota$ to $t^k$. The powers $t^k$ are a basis of $\mathbb{Z}[t, t^{-1}]$, so the classes $\gamma^k \cdot \iota$ are a basis of $\pi_2(X)$.
2. Let $P = D (p_*)^{-1}(a)$. By part 1, $D (p_*)^{-1}(\gamma^k \cdot a) = t^k P$. Suppose $t^k P = P$ with $P \ne 0$. The lowest power of $t$ in $t^k P$ is $k$ more than the lowest power in $P$. So $k = 0$. For $a = \iota$ we have $P = 1 \ne 0$, so $\gamma \cdot \iota \ne \iota$, and $X$ is not abelian.
3. The example and parts 1 and 2 use only the cells, the degree on $\pi_n(S^n)$ from @prop:hhgp-spheres, the drag and the fact from Section 3.5. All of these hold with $S^n$ in place of $S^2$, for $n \ge 2$. So $\pi_n(S^1 \vee S^n)$ is free abelian on the classes $\gamma^k \cdot \iota$, and the action is free off $0$.
:::

::: solution exr:hhgp-whitehead-action
The plan is to prove the formula for one universal space and to carry it to every $X$ by naturality. In $X_u = S^1 \vee S^n$ we lift the map $W$ to the covering of @exr:hhgp-wedge-action, where the map $D$ counts degrees, and $D$ is injective by that exercise.

*The universal case.* Let $f_u = \varphi_1$ into $S^1$ and $g_u = \varphi_n$ into $S^n$, so $\gamma = [f_u]$ and $\iota = [g_u]$. Let $\tilde{X}$, $p$, $r_k$, $T$, $e_0$ and $D$ be as in @ex:hhgp-wedge-pi2, with $S^n_k$ in place of $S^2_k$ (part 3 of @exr:hhgp-wedge-action). Write the points of $\partial I^{n+1}$ as $(a, b)$ with $a \in I$ and $b \in I^n$. Define $L \colon \partial I^{n+1} \to \tilde{X}$ by three rules:

1. $L(a, b) = a - 1$ in the line, where $b \in \partial I^n$;
2. $L(1, b) = g_u(b)$ in $S^n_0$;
3. $L(0, b) = g_u(b)$ in $S^n_{-1}$.

Where rules meet, $b \in \partial I^n$, and both give the point $0$ or $-1$ of the line. So $L$ is continuous. Also $p \circ L = W_{f_u, g_u}$, since $p(a - 1) = \varphi_1(a)$, and $L(\mathbb{1}) = 0$. So $[\gamma, \iota] = p_*[L \circ \chi_{n+1}]$.

*The degrees.* The map $r_k \circ L$ is constant for $k \ne 0, -1$. Let $\zeta = r_0 \circ L$. It is $\varphi_n(b)$ on the face $a = 1$ and $s_0$ elsewhere. Let $\rho(a, b) = (1 - a, b)$. Then $r_{-1} \circ L = \zeta \circ \rho$. Let $d = \deg(\zeta \circ \chi_{n+1})$. It depends only on $n$. We show $d = \pm 1$. In the coordinates $u = 2 s - \mathbb{1}$, let $C$ be the set of $u \in \partial I^{n+1}$ with $u_1 \le \max_{i \ge 2} |u_i|$. It is $\partial I^{n+1}$ without the open face $a = 1$. It is a union of closed faces, so it is a subcomplex of the cell structure of $\partial I^{n+1}$ by the open faces of the cube. It is contractible: let $N(v) = v / \| v \|_\infty$, and move $u$ by $N((1 - \lambda) u - \lambda e_1)$ for $\lambda \in I$. The vector $v = (1 - \lambda) u - \lambda e_1$ is not $0$, since $e_1 \notin C$. We have $v_1 \le (1 - \lambda) u_1 \le (1 - \lambda) \max_{i \ge 2} |u_i| = \max_{i \ge 2} |v_i|$. So $v$ satisfies the condition of $C$, and so does $N(v)$. The path starts at $u$ and ends at $-e_1$. The map $\zeta$ is constant on $C$, so $\zeta = h \circ q$, where $q \colon \partial I^{n+1} \to \partial I^{n+1} / C$ is the quotient map. The map $h$ is continuous, since $q$ is a quotient map. It sends the point $q(C)$ to $s_0$, and on the open face it is $\varphi_n$. By part 1 of @lem:hhgp-cube-sphere, $\varphi_n$ maps the interior of $I^n$ bijectively onto $S^n \setminus \{ s_0 \}$. So $h$ is a bijection. Its domain is compact and $S^n$ is Hausdorff, so $h$ is a homeomorphism. By @prop:cw-quotient-contractible, $q$ is a homotopy equivalence. So $\zeta \circ \chi_{n+1}$ is a homotopy equivalence, and $d = \pm 1$ by part 4 of @thm:cell-degree-properties.

The map $\kappa_{n+1}$ commutes with the change of sign of $u_1$. So $\chi_{n+1}^{-1} \rho \chi_{n+1} = R_{n+1}^{-1} r R_{n+1}$, where $r$ changes the sign of the first coordinate. This is a reflection in a hyperplane through $0$, so it has degree $-1$ by part 6 of @thm:cell-degree-properties. By part 1 of that theorem, $\deg(\zeta \rho \chi_{n+1}) = \deg(\zeta \chi_{n+1} \circ \chi_{n+1}^{-1} \rho \chi_{n+1}) = -d$. So
$$ D[L \circ \chi_{n+1}] = d - d \, t^{-1} . $$
Since $D(T a) = t D(a)$, we have $D(T^{-1} e_0) = t^{-1}$, so $D(d (e_0 - T^{-1} e_0)) = d - d t^{-1}$. The map $D$ is injective, so $[L \circ \chi_{n+1}] = d (e_0 - T^{-1} e_0)$. Apply $p_*$, with $p_* e_0 = \iota$ and $p_* T^{-1} e_0 = \gamma^{-1} \cdot \iota$:
$$ [\gamma, \iota] = d \, (\iota - \gamma^{-1} \cdot \iota) . $$

*Naturality.* Let $\alpha = [f] \in \pi_1(X, x_0)$ and $\beta = [g] \in \pi_n(X, x_0)$. By part 1 of @lem:hhgp-cube-sphere there are based maps $f' \colon S^1 \to X$ and $g' \colon S^n \to X$ with $f = f' \circ \varphi_1$ and $g = g' \circ \varphi_n$. Let $F = f' \vee g'$. Then $F \circ f_u = f$, $F \circ g_u = g$ and $F \circ W_{f_u, g_u} = W_{f, g}$. So $F_*[\gamma, \iota] = [\alpha, \beta]$ and $F_* \iota = \beta$. By @eq:hhgp-drag, $F \circ (\bar{f}_u \, g_u) = \bar{f} \, g$, so $F_*(\gamma^{-1} \cdot \iota) = \alpha^{-1} \cdot \beta$. Since $F_*$ is a homomorphism, $[\alpha, \beta] = d (\beta - \alpha^{-1} \cdot \beta)$. Apply this to $\alpha^{-1}$ in place of $\alpha$. This gives $[\alpha^{-1}, \beta] = d (\beta - \alpha \cdot \beta)$.

*The case $n = 1$.* Section 1.8 gives $[\alpha, \beta] = \alpha^{-1} \beta^{-1} \alpha \beta$. The action is conjugation, so $\alpha^{-1} \cdot \beta = \alpha^{-1} \beta \alpha$. Then $(\alpha^{-1} \cdot \beta)^{-1} \beta = \alpha^{-1} \beta^{-1} \alpha \beta$. So the formula holds for $n = 1$ with $d = 1$, written in the group law of $\pi_1$.
:::

::: solution exr:hhgp-whitehead-h-space
Let $\alpha = [f]$ and $\beta = [g]$. Let $f_1 = \mu(\cdot, x_0) \circ f$ and $g_1 = \mu(x_0, \cdot) \circ g$. The maps $\mu(\cdot, x_0)$ and $\mu(x_0, \cdot)$ are homotopic rel $x_0$ to the identity. So $[f_1] = \alpha$ and $[g_1] = \beta$ by part 2 of @prop:hhgp-induced. The map $G(a, b) = \mu(f(a), g(b))$ is defined on all of $I^{k+l}$. For $a \in \partial I^k$ it is $\mu(x_0, g(b)) = g_1(b)$, and for $b \in \partial I^l$ it is $f_1(a)$. So $G$ restricts to $W_{f_1, g_1}$ on $\partial I^{k+l}$. Since the Whitehead product depends only on the classes, $[\alpha, \beta]$ is the class of $W_{f_1, g_1} \circ \chi_{k+l} = G \circ \kappa_{k+l}^{-1} \circ R_{k+l}$ on $S^{k+l-1}$. The right side is defined on all of $D^{k+l}$, so the map extends over the disc. By @prop:htpy-nullhomotopic-extends it is nullhomotopic, and by @lem:hhgp-based-null it is null rel $s_0$. By part 2 of @lem:hhgp-cube-sphere, $[\alpha, \beta] = 0$.
:::

::: solution exr:hhgp-wedge-s2
Two facts help. First, for a based map $\psi$ we have $\psi \circ W_{f, g} = W_{\psi f, \psi g}$, so $\psi_*[\alpha, \beta] = [\psi_* \alpha, \psi_* \beta]$. Second, $[\alpha, 0] = 0$ and $[0, \beta] = 0$. For $[\alpha, 0]$, take the constant map $c$ for the class $0$. Then $W_{f, c}(a, b) = f(a)$ on all of $\partial I^{k+l}$, so it extends to the map $(a, b) \mapsto f(a)$ on $I^{k+l}$. The end of the solution of @exr:hhgp-whitehead-h-space then gives $[\alpha, 0] = 0$. The case $[0, \beta]$ is the same.

1. The maps $r_{1*}$, $r_{2*}$ and $\nabla_*$ are homomorphisms by @prop:hhgp-induced, and $H \colon \pi_3(S^2) \to \mathbb{Z}$ is one by @prop:hhgp-hopf-homomorphism with $n = 2$. So $\Lambda$ is a homomorphism.
2. We have $r_1 i_1 = \mathrm{id}$, while $r_2 i_1$ is constant, and $\nabla i_1 = \mathrm{id}$. A constant map induces $0$, and $H(0) = 0$. With $H(\eta) = 1$ this gives $\Lambda(i_{1*}[\eta]) = (1, 0, 1)$. In the same way $\Lambda(i_{2*}[\eta]) = (0, 1, 1)$. For $w$, the first fact gives $r_{1*} w = [\iota_2, 0] = 0$, $r_{2*} w = [0, \iota_2] = 0$ and $\nabla_* w = [\iota_2, \iota_2]$. By @prop:hhgp-whitehead-hopf, $H([\iota_2, \iota_2]) = \pm 2$. So $\Lambda(w) = (0, 0, \pm 2)$.
3. Let $\Psi(x, y, z) = x \, i_{1*}[\eta] + y \, i_{2*}[\eta] + z \, w$. It is a homomorphism $\mathbb{Z}^3 \to \pi_3(S^2 \vee S^2)$. The composite $\Lambda \circ \Psi$ has the matrix with the rows $(1, 0, 1)$, $(0, 1, 1)$ and $(0, 0, \pm 2)$, whose determinant is $\pm 2 \ne 0$. So $\Lambda \circ \Psi$ is injective, and then $\Psi$ is injective. Its image is a subgroup isomorphic to $\mathbb{Z}^3$, with the three classes as a basis.
:::

::: solution exr:hhgp-moore-loops
1. The second coordinate of $*$ is $r + s$, which is continuous. For the first, consider $E((\gamma, r), (\delta, s), t) = \varepsilon(t)$ on $\Omega' X \times \Omega' X \times [0, \infty)$. On the closed set $t \le r$ it is $\gamma(t)$, and on the closed set $t \ge r$ it is $\delta(t - r)$. At $t = r$ both give $x_0$. The space $[0, \infty)$ is locally compact Hausdorff, so evaluation is continuous by @thm:fsp-evaluation, and both pieces are continuous. By @thm:tmap-pasting, $E$ is continuous. By part 1 of @thm:fsp-exponential-law, $((\gamma, r), (\delta, s)) \mapsto \varepsilon$ is continuous. Also $\varepsilon(0) = x_0$, and $\varepsilon(t) = x_0$ for $t \ge r + s$. Both brackets of $(\gamma, r) * (\delta, s) * (\varepsilon', u)$ give the length $r + s + u$ and the path $\gamma(t)$ for $t \le r$, $\delta(t - r)$ for $r \le t \le r + s$ and $\varepsilon'(t - r - s)$ for $t \ge r + s$. So $*$ is associative. The product $(c, 0) * (\delta, s)$ is $(\delta, s)$. The product $(\gamma, r) * (c, 0)$ is $\gamma(t)$ for $t \le r$ and $x_0 = \gamma(t)$ for $t \ge r$, so it is $(\gamma, r)$.
2. Let $i(\gamma) = (\tilde{\gamma}, 1)$ with $\tilde{\gamma}(t) = \gamma(\min(t, 1))$, and let $j(\gamma, r)(t) = \gamma(r t)$ for $t \in I$. Both are continuous by evaluation and part 1 of @thm:fsp-exponential-law, as in part 1. We have $j \circ i = \mathrm{id}$. For the other composite, let $\rho_u = (1 - u) r + u$ for $u \in I$. Let $a(r, u, t) = \min(r t / \rho_u, r)$ if $\rho_u > 0$, and $a = 0$ if $\rho_u = 0$. The function $a$ is continuous where $\rho_u > 0$. Also $\rho_u = 0$ only for $r = u = 0$, and $0 \le a \le r$, so $a$ is continuous there too. Put $H_u(\gamma, r) = (\gamma \circ a(r, u, \cdot), \rho_u)$. It lies in $\Omega' X$: $a = 0$ at $t = 0$, and $a = r$ for $t \ge \rho_u$, where $\gamma(r) = x_0$. It is continuous by evaluation and the exponential law. At $u = 0$ the path is $\gamma(\min(t, r)) = \gamma(t)$, so $H_0 = \mathrm{id}$. At $u = 1$ it is $(\gamma(r \min(t, 1)), 1) = i(j(\gamma, r))$. So $i \circ j \simeq \mathrm{id}$, and $i$ is a homotopy equivalence.
:::

::: solution exr:hhgp-whitehead-odd
1. In each case the product is continuous, and the base point $s_0 = e_1$ is the number $1$, a two-sided unit. So $\mu(x, s_0) = x = \mu(s_0, x)$, and the constant homotopies show that we have H-spaces. It remains to see that the sphere is closed under the product. For $S^1$ this is $|z w| = |z| |w|$ for complex numbers. For $S^3$, with unit quaternions, $|q r|^2 = q r \overline{q r} = q r \bar{r} \bar{q} = |q|^2 |r|^2$. For $S^7$, the octonion $(1, 0)$ is $e_1$, and the formula gives $(1, 0)(b_1, b_2) = (b_1, b_2)$ and $(a_1, a_2)(1, 0) = (a_1, a_2)$. The product is a polynomial in the coordinates, so it is continuous, and $|z w| = |z| |w|$ by [@hatcher2002, Example 4.47].
2. By @exr:hhgp-whitehead-h-space with $\alpha = \beta = \iota_n$.
3. Suppose that $(S^n, x_0, \mu)$ is an H-space with $n \ge 2$ even. Choose a rotation $A$ with $A s_0 = x_0$, and put $\mu'(x, y) = A^{-1} \mu(A x, A y)$. Then $(S^n, s_0, \mu')$ is an H-space. By @exr:hhgp-whitehead-h-space, $[\iota_n, \iota_n] = 0$, so $H([\iota_n, \iota_n]) = H(0) = 0$. This contradicts @prop:hhgp-whitehead-hopf, which gives $\pm 2$.
:::

::: solution exr:hhgp-wedge-orbits
1. By @exr:hhgp-wedge-action, the isomorphism $D (p_*)^{-1}$ turns the action of $\gamma^k$ into multiplication by $t^k$. So the orbits are $\{ 0 \}$ and the sets $\{ t^k P : k \in \mathbb{Z} \}$ for $P \ne 0$.
2. Each $P \ne 0$ is $t^m q$ for exactly one $m \in \mathbb{Z}$ and one $q \in \mathbb{Z}[t]$ with $q(0) \ne 0$: $m$ is the lowest power of $t$ in $P$. So each orbit other than $\{ 0 \}$ contains exactly one such $q$. The sphere $S^n$ is a CW complex with the $0$-cell $s_0$, and $X$ is path-connected. By parts 2 and 3 of @prop:hhgp-free-classes, $[S^n, X]$ is in bijection with the orbits of $\pi_1(X)$ on $\pi_n(X)$. So $[S^n, X]$ is in bijection with $\{ 0 \}$ together with these polynomials $q$.
:::
