---
title: Solutions
---

## Check yourself

::: answer chk:isog-isogenies
1. Yes. If $y^2 = x^3 - x$, then the image $(X, Y) = (x + 1, y)$ satisfies $Y^2 = (X - 1)^3 - (X - 1)$, and $O$ goes to $O$. The map has degree 1 and the inverse $(x - 1, y)$, so it is an isomorphism, an admissible change of coordinates. 2. For $[-1](x, y) = (x, -y)$, $r = x$ and $s = -1$. For $[i](x, y) = (-x, iy)$, $r = -x$ and $s = i$. 3. The definition asks for a nonconstant map. The constant map is the element 0 of $\operatorname{Hom}(E, E')$, which is added to the isogenies by hand.
:::

::: answer chk:isog-degree
1. Both have $r = \pm x$, so degree 1, and $r' = \pm1 \neq 0$, so both are separable. 2. No: $c_{[3]} = 3 = 0$ in $\mathbb{F}_3$. So $\#E[3] < 9$ by @thm:isog-kernel-degree, and in fact $\#E[3]$ is 1 or 3 by @prop:isog-deg-n. 3. The composite has degree 15 by @lem:isog-field-degree and is separable since $c_{\psi\phi} = c_\psi c_\phi \neq 0$. So $\#\ker(\psi\phi) = 15$.
:::

::: answer chk:isog-velu
1. Here $f = x^3 + x$, $x_Q = 0$ has order 2, $v = f'(0) = 1$ and $w = 0$. So $E'$ is $y^2 = x^3 - 4x$. 2. $\deg \phi = \#E[2] = 4$. Both $\phi$ and $[2]$ have kernel $E[2]$, so $\phi = \lambda[2]$ with $\lambda$ an isomorphism by @lem:isog-factor, and $E/E[2] \cong E$. 3. Such an isogeny has kernel $\{O, (e, 0)\}$ with $e \in \mathbb{F}_p$, and $(e, 0)$ is a point of order 2 in $E(\mathbb{F}_p)$. Then $2 \mid \#E(\mathbb{F}_p)$ by Lagrange's theorem.
:::

::: answer chk:isog-dual
1. $\deg[i] = 1$ and $(-[i])[i] = -[-1] = 1$, so $\widehat{[i]} = -[i] = [-i]$. 2. $\hat{\phi}\phi = 5$, so $\hat{\phi}\phi\hat{\phi} = 5\hat{\phi}$. 3. No. By part 3 of @prop:isog-deg-n, $E[7]$ is trivial or cyclic of order 7 in characteristic 7.
:::

::: answer chk:isog-endomorphisms
1. $\hat{\alpha} = 1 - [i]$, so $t = 2$ and $\deg \alpha = 2$. The equation is $\alpha^2 - 2\alpha + 2 = 0$; indeed $(1 + [i])^2 = 1 + 2[i] - 1 = 2[i]$. 2. $\deg(1 - \varphi) = 1 + 3 + 5 = 9$ by @lem:ecff-char-poly. Since $1 - \varphi$ is separable, this is the number of points of $E(\mathbb{F}_5)$. 3. For $p \equiv 1 \pmod 4$, $i \in \mathbb{F}_p$, so $i^p = i$ and $\varphi[i] = [i]\varphi$. Then $E$ is ordinary, since $a_p = 2A \neq 0$ by @sec:ecff-supersingular and $|a_p| \leq 2\sqrt{p} < p$. So its endomorphism ring is commutative.
:::

::: answer chk:isog-weil
1. $e_3(2P, Q) = 4^2 = 2$. For $P + Q$ and $P - Q$, $ad - bc = -1 - 1 = -2 \equiv 1$, so the value is 4. 2. Over $\mathbb{F}_{13}$ it can happen, since $4 \mid 12$. For example $y^2 = x^3 + 5$ has 16 points over $\mathbb{F}_{13}$, all killed by 4. Over $\mathbb{F}_{11}$ it cannot, since $4 \nmid 10$. 3. $c(\zeta) = \zeta^{-1}$ for every root of unity, so $\det \rho_\ell(c) = \chi_\ell(c) = -1$.
:::

::: answer chk:isog-link-a6
1. $\det \varphi_\ell = \deg \varphi = 5$ and $\operatorname{tr} \varphi_\ell = a = -3$. As a check, $\det(I - \varphi_\ell) = 1 + 3 + 5 = 9 = \#E(\mathbb{F}_5)$. 2. $[2]$ acts by $2I$, and the map @eq:isog-tate-rep is injective.
:::

## Exercises

::: solution exr:isog-two-kernel
(a) Here $r = (x^2 - 1)/x$ has denominator $x$. So $\phi(P) = O'$ exactly when $x(P) = 0$ or $P = O$, and $\ker \phi = \{O, (0, 0)\}$. (b) At $x = \pm1$ we get $x - 1/x = 0$ and $y = 0$, so both points go to $(0, 0)$. (c) By @thm:isog-homomorphism, $\phi(Q) = \phi(P)$ exactly when $Q - P \in \ker \phi$, that is $Q \in \{P, P + (0, 0)\}$.
:::

::: solution exr:isog-deg-three
Chapter 3 states $x([3]P) = (x\psi_3^2 - \psi_2\psi_4)/\psi_3^2$ in characteristic 0 only (@prop:tors-division-recursion). The formula holds in every characteristic other than 2, with coprime numerator and denominator [@washington2008, Section 3.2]. By part 1 of the proposition, $\psi_3^2$ has leading term $9x^8$. Also $\psi_2\psi_4 = 8y^2(x^6 + \dots) = 8x^9 + \dots$, so the numerator has leading term $x^9$, and $\deg[3] = 9$. For $p \neq 3$, $c_{[3]} = 3 \neq 0$, so $[3]$ is separable and $\#E[3] = 9$ by @thm:isog-kernel-degree. The 8 points of order 3 have $y \neq 0$, since they do not have order 2. They form 4 pairs $\pm P$, one for each root of $\psi_3$, so $\psi_3$ has 4 distinct roots.
:::

::: solution exr:isog-negation
By the group law, $-(x, y) = (x, -y)$, so the map is $[-1]$. It has $r = x$ and $s = -1$, so degree 1 and $c_{[-1]} = r'/s = -1$. By part 5 of @thm:isog-dual, $\widehat{[-1]} = [-1]$. Directly, $[-1][-1] = 1 = [\deg[-1]]$.
:::

::: solution exr:isog-frobenius-degrees
(a) By @lem:ecff-char-poly, $\deg(r + s\varphi) = r^2 - 3rs + 5s^2$. This gives $1 + 3 + 5 = 9$, $1 - 3 + 5 = 3$ and $9 - 9 + 5 = 5$. (b) Since $\varphi$ has $r(x) = x^5$, $r' = 0$ and $c_\varphi = 0$. By @lem:isog-differential, $c_{r + \varphi} = r$, which is $-1$, $1$ or $3$, and nonzero in $\mathbb{F}_5$. So all three are separable, with kernels of 9, 3 and 5 points. (c) On $E(\mathbb{F}_5)$ the map $\varphi$ is the identity, so $\varphi + 3$ acts as $4$. The group has order 9, and $\gcd(4, 9) = 1$, so $4P = O$ forces $P = O$.
:::

::: solution exr:isog-lean-partner
We have $a'^2 - 4b' = 4a^2 - 4a^2 + 16b = 16b$. The image curve is $y^2 = x(x^2 + a'x + b')$. Its cubic has distinct roots exactly when $b' \neq 0$ and $a'^2 - 4b' \neq 0$. Here $b' = a^2 - 4b \neq 0$ and $b \neq 0$, because $E$ is nonsingular, and $16 \neq 0$ since $p \neq 2$.

```lean
import Mathlib.Tactic.Ring

example (a b : ℤ) : (-2 * a) ^ 2 - 4 * (a ^ 2 - 4 * b) = 16 * b := by
  ring
```
:::

::: solution exr:isog-image-x3-x2-x
(a) With $a = b = 1$, @prop:isog-two-isogeny gives $y^2 = x^3 - 2x^2 - 3x = x(x - 3)(x + 1)$. Vélu's formulas with $x_Q = 0$ give $v = f'(0) = 1$ and $w = 0$, so $y^2 = x^3 + x^2 - 4x - 4 = (x + 1)(x^2 - 4)$. The substitution $x \mapsto x - 1$ turns the roots $-1, 2, -2$ into $0, 3, -1$, so the two answers agree. (b) For $y^2 = x^3 + ax^2 + bx$, $j = 256(a^2 - 3b)^3/(b^2(a^2 - 4b))$. So $j(E) = 256 \cdot (-8)/(-3) = 2048/3$ and $j(E') = 256 \cdot 13^3/(9 \cdot 16) = 35152/9$. The j-invariants differ, so the curves are not isomorphic over $\overline{\mathbb{Q}}$.
:::

::: solution exr:isog-i-squared
(a) If $y^2 = x^3 - x$, then $(iy)^2 = -y^2 = (-x)^3 - (-x)$, and $O$ goes to $O$. Then $[i]^2(x, y) = [i](-x, iy) = (x, i^2y) = (x, -y) = [-1](x, y)$. (b) $r = -x$ and $s = i$, so $\deg[i] = 1$ and $c_{[i]} = -1/i = i$. (c) $(-[i])[i] = -[-1] = 1 = [\deg[i]]$, so $\widehat{[i]} = -[i]$ by part 1 of @thm:isog-dual. Also $-[i](x, y) = (-x, -iy) = [-i](x, y)$ and $[i]^3 = [-1][i] = -[i]$.
:::

::: solution exr:isog-three-isogenous
(a) $\psi_3 = 3x(x^3 + 4)$, so the other roots have $x_0^3 = -4$. Since $-4$ is not a cube in $\mathbb{Q}$, $x_0 \notin \mathbb{Q}$, and the three subgroups are permuted by Galois. So none of them is defined over $\mathbb{Q}$. (b) Here $g = 3x_0^2$, $v = 6x_0^2$, $u = 4(x_0^3 + 1) = -12$ and $w = -12 + 6x_0^3 = -36$. So $a_4 = -30x_0^2$ and $a_6 = 1 + 252 = 253$. (c) $4a_4^3 = -4 \cdot 27000 \cdot 16 = -1728000$ and $27 \cdot 253^2 = 1728243$, with sum 243. So $j = 1728 \cdot (-1728000)/243 = -12288000$ for each $x_0$.
:::

::: solution exr:isog-weil-two
(a) $f_{2,T_i} = \ell_{T_i,T_i}/v_O$. The tangent at $T_i$ is vertical, since $2T_i = O$, so $\ell_{T_i,T_i} = x - e_i$, and $v_O = 1$. (b) $e_2(T_i, T_j) = (e_j - e_i)/(e_i - e_j) = -1$. (c) $T_1 + T_2 = T_3$, so the left side is $e_2(T_3, T_1) = -1$. The right side is $1 \cdot (-1) = -1$.
:::

::: solution exr:isog-velu-compute
(a) The roots are 17 and 28. (b) The root 28 gives $y^2 = x^3 + 4x + 84$ with $j = 15$, and 17 gives $y^2 = x^3 + 7x + 62$ with $j = 82$. Both have 105 points, as @exr:isog-isogenous-count predicts. (c) $f(28)$ is a square in $\mathbb{F}_{101}$, so the kernel has 3 rational points and the image of $E(\mathbb{F}_{101})$ has 35 points. $f(17)$ is not a square, so the kernel meets $E(\mathbb{F}_{101})$ only in $O$, and the map is a bijection $E(\mathbb{F}_{101}) \to E'(\mathbb{F}_{101})$. The test `TestThreeIsogenyFp` checks the curves, their j-invariants, the kernel counts and the image sizes. (d) The curve has $j = 74$, and its component has 12 vertices. The j-invariants 28, 30 and 65 form a triangle. Each has one more neighbour, 27, 98 and 60, and each of these has two leaves: 45 and 68, 22 and 74, 39 and 62. The curve $y^2 = x^3 + 2x + 3$ has 96 points, so trace 6. The test `TestVolcano101` checks this shape.
:::

::: solution exr:isog-isogenous-count
(a) Write $\phi = (R_1, R_2)$ with coefficients in $\mathbb{F}_q$. Then $R_i(x, y)^q = R_i(x^q, y^q)$, so $\varphi_{E'}\phi = \phi\varphi_E$. Since $\phi$ is a homomorphism, $(\varphi_{E'} - 1)\phi = \phi(\varphi_E - 1)$. Taking degrees, $\deg(\varphi_{E'} - 1) = \deg(\varphi_E - 1)$. Both maps are separable, so the degrees are $\#E'(\mathbb{F}_q)$ and $\#E(\mathbb{F}_q)$. (b) Here $e = 100 = -1$ and $v = f'(-1) = 5$. So $a_4 = 2 - 25 = 78$ and $a_6 = 3 - 7 \cdot (-1) \cdot 5 = 38$, and $E'$ is $y^2 = x^3 + 78x + 38$. A count gives 96 points on each curve.
:::

::: solution exr:isog-homomorphism-tori
(a) By @thm:ctor-maps, the map of tori is $z \mapsto cz$ with $c\Lambda \subseteq \Lambda'$. The uniformizations are group isomorphisms, and $z \mapsto cz$ is additive, so $\phi$ is a homomorphism. (b) $z + \Lambda$ lies in the kernel exactly when $cz \in \Lambda'$. So $\ker \phi = c^{-1}\Lambda'/\Lambda$, and multiplication by $c$ maps it isomorphically onto $\Lambda'/c\Lambda$. (c) For $[n]$, $c = n$ and $\ker[n] = \tfrac1n\Lambda/\Lambda$ has $n^2$ elements.
:::

::: solution exr:isog-deg-quadratic
By @thm:isog-dual, parts 1 and 4, $\deg(\phi + \psi) = (\hat{\phi} + \hat{\psi})(\phi + \psi) = \deg \phi + \hat{\phi}\psi + \hat{\psi}\phi + \deg \psi$. This also holds when $\phi + \psi = 0$. So $B(\phi, \psi) = \hat{\phi}\psi + \hat{\psi}\phi$, an integer since the other terms are. It is symmetric, and linear in $\psi$ because composition distributes over sums and the dual is additive. Also $B(\phi, \phi) = 2\hat{\phi}\phi = 2\deg \phi$. A nonzero $\phi$ is nonconstant, so $\deg \phi \geq 1$. The inequality follows as in @lem:ecff-quadratic: the form $r^2\deg \phi - rsB(\phi, \psi) + s^2\deg \psi = \deg(r\phi - s\psi)$ is nonnegative on $\mathbb{Z}^2$, hence on $\mathbb{R}^2$, so its discriminant is at most 0.
:::

::: solution exr:isog-roots-of-unity
(a) Let $\zeta = e_n(P, Q)$ with $P, Q \in E[n] \subseteq E(K)$. Each automorphism $\sigma$ of $\overline{K}$ over $K$ fixes $P$ and $Q$, so $\sigma(\zeta) = \zeta$ by part 4. Since $p \nmid n$, $\zeta$ is separable over $K$, so $\zeta \in K$. By part 3 every element of $\mu_n$ is such a value. (b) The only roots of 1 in $\mathbb{Q}$ are $\pm1$, so $\mu_n \subseteq \mathbb{Q}$ forces $n \leq 2$. (c) $x^n - 1$ and its derivative $nx^{n - 1}$ have no common root, so $\mu_n$ has $n$ elements. It is a subgroup of $\mathbb{F}_q^{\times}$, so $n \mid q - 1$. (d) No, since $5 \nmid 18$.
:::

::: solution exr:isog-no-zero-divisors
(a) If $\alpha\beta = 0$, then $\deg \alpha \deg \beta = 0$ by @lem:isog-field-degree, so $\alpha = 0$ or $\beta = 0$. (b) $\deg(n\phi) = \deg[n]\deg \phi = n^2\deg \phi$ by @prop:isog-deg-n. If $n\phi = 0$, this is 0, so $\phi = 0$. (c) If $\alpha\beta = 1$, then $\deg \alpha \deg \beta = 1$, so $\deg \alpha = 1$. If $\deg \alpha = 1$, then $\hat{\alpha}\alpha = 1$ and $\alpha\hat{\alpha} = 1$ by @thm:isog-dual, so $\alpha$ is a unit. For $y^2 = x^3 - x$ the four units $\pm1$ and $\pm[i]$ have degree 1.
:::

::: solution exr:isog-dual-frobenius
(a) By @lem:ecff-char-poly, $\hat{\varphi} = a - \varphi$. By @lem:isog-differential, $c_{\hat{\varphi}} = c_{[a]} - c_\varphi = a - 0 = a$. (b) The map $\varphi$ is a bijection on $E(\overline{\mathbb{F}}_p)$, since $x \mapsto x^p$ is a bijection of $\overline{\mathbb{F}}_p$. So $\#E[p] = \#\ker \hat{\varphi}$, where $\deg \hat{\varphi} = p$. If $p \nmid a$, then $\hat{\varphi}$ is separable, and $\#E[p] = p$ by @thm:isog-kernel-degree. If $p \mid a$, then $\hat{\varphi}$ is inseparable and $\#E[p] < p$. By @prop:isog-deg-n, $E[p]$ is trivial. (c) The curve is supersingular exactly when $p \mid a$, so supersingular curves over $\mathbb{F}_p$ have no points of order $p$, and ordinary curves have $p$ of them, counting $O$.
:::

::: solution exr:isog-velu1971
(a) Write $f(x) = (x - e)g(x)$, so $g(e) = f'(e)$, and $g(x) - g(e) = (x - e)(x + 2e + a_2)$. The chord through $P$ and $T$ has slope $\lambda = y/(x - e)$, so $\lambda^2 = g(x)/(x - e) = f'(e)/(x - e) + x + 2e + a_2$. Then $x(P + T) = \lambda^2 - a_2 - x - e = e + f'(e)/(x - e)$. (b) With $S = \{T\}$ we have $v_T = f'(e)$ and $u_T = 4f(e) = 0$, so @eq:isog-velu-map is $X = x + f'(e)/(x - e)$, which is $x(P) + x(P + T) - e$. (c) Since $2T = O$, $X(P + T) = x(P + T) + x(P) - e = X(P)$. (d) Here $v = b$ and $w = 0$, so $E'$ is $y^2 = x^3 + ax^2 - 4bx - 4ab = (x + a)(x^2 - 4b)$. Replacing $x$ by $x - a$ gives $x(x^2 - 2ax + a^2 - 4b)$, the curve $y^2 = x^3 - 2ax^2 + (a^2 - 4b)x$.
:::

::: solution exr:isog-deuring1941
(a) By @exr:isog-i-squared, $\hat{\beta} = -\beta$. Since $a_p = 0$, $\hat{\gamma} = -\gamma$, and $\widehat{\beta\gamma} = \hat{\gamma}\hat{\beta} = \gamma\beta = -\beta\gamma$. So $\hat{\alpha} = a - b\beta - c\gamma - d\beta\gamma$. (b) Put $X = b\beta + c\gamma + d\beta\gamma$, so $\deg \alpha = (a - X)(a + X) = a^2 - X^2$. We have $\beta^2 = -1$, $\gamma^2 = -p$ and $(\beta\gamma)^2 = -\beta^2\gamma^2 = -p$. The cross terms cancel: $\beta\gamma + \gamma\beta = 0$, $\beta(\beta\gamma) + (\beta\gamma)\beta = -\gamma + \gamma = 0$, and $\gamma(\beta\gamma) + (\beta\gamma)\gamma = -\beta\gamma^2 + \beta\gamma^2 = 0$. So $X^2 = -b^2 - pc^2 - pd^2$, and $\deg \alpha = a^2 + b^2 + p(c^2 + d^2)$. (c) If $\alpha = 0$, then $\deg \alpha = 0$, which forces $a = b = c = d = 0$. (d) For $\beta\gamma$, $t = \beta\gamma - \beta\gamma = 0$ and $\deg = p$, so $(\beta\gamma)^2 + p = 0$. For $1 + \gamma$, $t = 2$ and $\deg = 1 + p$, and $(1 + \gamma)^2 - 2(1 + \gamma) + 1 + p = \gamma^2 + p = 0$.
:::
