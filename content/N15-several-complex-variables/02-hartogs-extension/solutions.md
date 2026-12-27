---
title: Solutions
---

## Check yourself

::: answer chk:hart-opening
1. At all points with $z = w$ or $z = -w$. These are two lines through the origin.
2. We have $a_0(z) = \frac{\sin z}{z}$, and $a_k = 0$ for $k \ge 1$, because $f$ does not depend on $w$. For $z \to 0$ we get $a_0(z) \to 1$.
3. The integral for $z = 0$ needs the values of $f$ on the circle $z = 0$, $\lvert \zeta \rvert = \frac12$. This circle lies in the line that is removed, so $f$ has no values there. The same is true for each other circle in this line.
:::

::: answer chk:hart-figure
1. The missing volume is $\pi^2 (1 - a^2) a^2$. With $t = a^2$ the function $t (1 - t)$ is largest at $t = \frac12$. So $a = \frac{1}{\sqrt2}$, and one quarter of the volume $\pi^2$ is missing.
2. The figure also contains the points $(\frac34, w)$ with $b < \lvert w \rvert < 1$. The function is not holomorphic there, so the theorem says nothing about it.
3. For $\lvert w \rvert < c$ the integral of $\frac{z}{\zeta (\zeta - w)}$ over the circle is 0. For $w \ne 0$ the residues at 0 and at $w$ are $- \frac zw$ and $\frac zw$, and for $w = 0$ the function $\frac{z}{\zeta^2}$ has the residue 0. The part $\zeta^2$ gives $w^2$. So the integral is $w^2$. It does not extend $f$, since $\frac zw$ is not 0 for $z \ne 0$.
:::

::: answer chk:hart-reinhardt
1. No. The point $(2, 0)$ is in the set and $(-2, 0)$ is not.
2. We have $c_{(-1, 0)} = 1$ and $c_{(1, 1)} = 1$, and all others are 0. The domain contains no point with $z = 0$.
3. The series is $\sum_k (zw)^k$. It converges exactly for $\lvert zw \rvert < 1$, and this set is open. So $G = \{ \lvert zw \rvert < 1 \}$, and $\log \lvert G \rvert$ is the half plane $s + t < 0$.
:::

::: answer chk:hart-pompeiu
1. We have $\frac{\partial f}{\partial \bar\zeta} = \zeta$. The first term is $\frac{1}{2\pi i} \int_{\lvert \zeta \rvert = 1} \frac{d\zeta}{\zeta} = 1$. The second one is $- \frac1\pi \int_\Delta 1 \, d\lambda = -1$. The sum is $0 = f(0)$.
2. Exactly the functions $v = u + h$ with an entire function $h$. The difference $v - u$ has the $\bar\partial$-derivative 0 and is of class $C^1$, so it is entire.
3. The function $\varphi$ is a solution with compact support for this $f$. So @cor:hart-moments says that all moments are 0.
:::

::: answer chk:hart-compact
1. Yes, because $\varphi$ depends on $w$ only and $d\bar w \wedge d\bar w = 0$. The coefficient $\varphi(w)$ does not depend on $z$. So for $\varphi \ne 0$ the form has no compact support on $\mathbb{C}^2$.
2. The step $\bar\partial_j f_n = \bar\partial_n f_j$ for $j < n$. Without the condition $u$ is still of class $C^k$, $\bar\partial_n u = f_n$, and $u(z', \cdot) = 0$ for large $\lvert z' \rvert$. But the other equations can be false.
3. Yes. In @ex:hart-shell-form the hole $\lvert (z, w) \rvert < 1$ lies in the support of $u = \chi$ and not in the support of $f$. The proof shows that the support of $u$ is at most $\operatorname{supp} f$ together with the bounded components of its complement.
:::

::: answer chk:hart-extension
1. Yes. All points with $w \ne 0$ form a connected set, and each point $(z, 0)$ with $\frac12 < \lvert z \rvert < 1$ is joined to it by a short segment in the direction of $w$. The function $\frac1w$ is not holomorphic on $\Omega \setminus K$, because this set contains points with $w = 0$. So there is no contradiction.
2. At the end of the part "It extends $f$": the equation $F = f$ is known on $V \cap \Omega$ only, and the identity theorem carries it to all of $\Omega \setminus K$. The connectedness is used again to show that $\Omega$ is connected.
3. Then $F = f$ on $\Omega$, because the extension is unique. By @eq:hart-correction $u = f - (1 - \chi) f = \chi f$ on $\Omega$.
:::

::: answer chk:hart-removable
1. Yes, by @cor:hart-connected with $g = zw$ on the domain $B_2$.
2. Yes. A continuous function is bounded near each point, so @thm:hart-riemann gives an extension $F \in \mathcal{O}(\Omega)$ of $f$ from $\Omega \setminus Z$. The functions $F$ and $f$ are continuous on $\Omega$ and agree on the dense set $\Omega \setminus Z$. So $f = F$.
3. Take $f = 1$ for $\operatorname{Im} z > 0$ and $f = 0$ for $\operatorname{Im} z < 0$. The set is not the zero set of a holomorphic function. The step that fails is the circle: each small circle with center $a$ in a line that is not in the set meets the set.
:::

::: answer chk:hart-dolbeault
1. The type is $(p, q + 1)$ with $q + 1 \le 1$. So $q = 0$, and $p = 0$ or $p = 1$. Write $f = g \, d\bar z$ or $f = g \, d\bar z \wedge dz$, and let $G$ be the transform @eq:hart-transform of $\psi g$ with a cut-off function $\psi$. Then $u = G$ or $u = G \, dz$ solves the equation.
2. The last differential is $d\bar w$, and $f = d\bar w \wedge (- \bar w \, d\bar z)$, so $g = - \bar w \, d\bar z$ and $h = 0$. We need $G$ with $\frac{\partial G}{\partial \bar w} = - \bar w$ for the coefficient. Take $u = - \frac12 \bar w^2 \, d\bar z$. Then $\bar\partial u = - \bar w \, d\bar w \wedge d\bar z = \bar w \, d\bar z \wedge d\bar w = f$. The transform would give another $G$, which differs by a function that is holomorphic in $w$.
3. Each $v_m$ is one of many solutions. Two of them differ by a form with $\bar\partial$ equal to 0, and this form can be large. So the $v_m$ need not converge.
:::

::: answer chk:hart-punctured
1. At $(1, 0)$ we have $f = d\bar w$, and at $(0, 1)$ we have $f = - d\bar z$.
2. Both are exact. By @eq:hart-first $zf = \bar\partial (\bar w / N)$. The function $zw$ is holomorphic, so $z^2 w f = \bar\partial (z w \bar w / N)$.
3. Yes. On this set $z \ne 0$, so $u = \frac{\bar w}{zN}$ is a solution by @eq:hart-first.
:::

## Exercises

::: solution exr:hart-four-sets
Let $s = \log \lvert z \rvert$ and $t = \log \lvert w \rvert$.

1. The picture is a triangle. The set of the logarithms is $e^s + e^t < 1$. The function $e^s + e^t$ is convex, so the set is convex.
2. The set of the logarithms is $e^{s/2} + e^{t/2} < 1$, and it is convex for the same reason. The picture in the plane of $\lvert z \rvert$ and $\lvert w \rvert$ is not convex: its boundary curve bends towards the origin.
3. The set is $s < t < 0$. It is convex.
4. The set is given by $s, t < 0$ and by $s < - \log 2$ or $t < - \log 2$. It contains $(-0.1, -1)$ and $(-1, -0.1)$, but not the midpoint $(-0.55, -0.55)$, since $\log 2 > 0.69$. So it is not convex.

The sets 1, 2 and 3 are logarithmically convex, and 4 is not.
:::

::: solution exr:hart-double-power
The series is $\sum_k (z w^2)^k$. It converges exactly if $\lvert z \rvert \lvert w \rvert^2 < 1$. This set is open, so it is the domain of convergence. In the plane of the logarithms it is the half plane $s + 2t < 0$.

The sum is $\frac{1}{1 - z w^2}$. At a boundary point $\lvert z w^2 \rvert = 1$. If $z w^2 \ne 1$, then the formula defines a holomorphic function near the point, and this is the extension. If $z w^2 = 1$, then the sum is not bounded near the point, and there is no extension.
:::

::: solution exr:hart-segment
*Part 1.* Let $p$ and $q$ be two points of $B \setminus K$, and let $K$ lie on the real line $L$. If a segment from $p$ to a point $m$ meets $K$, then $m$ lies in the real plane through $p$ and $L$ (or on $L$, if $p \in L$). The same is true for $q$. The ball is an open set of real dimension $2n \ge 4$, so two planes do not cover it. Choose $m \in B$ outside both. The two segments from $p$ to $m$ and from $m$ to $q$ lie in $B$ and avoid $K$. So $B \setminus K$ is connected. The segment $K$ is compact, and @thm:hart-extension gives the extension.

*Part 2.* The set $K$ is closed in $B_2$ and contains no open set except the empty one. So it is enough to extend $f$ near each point $a = (0, x) \in K$: where two of the neighborhoods meet, the extensions agree on a dense set.

Choose $\delta > 0$ such that the bidisc $P = \{ \lvert z \rvert < \delta , \lvert w - x \rvert < \delta \}$ lies in $B_2$. Now $z$ is the variable in the disc, and $w$ takes the place of $z'$. Let $D = \{ \lvert w - x \rvert < \delta \}$, let $D_0$ be the part of $D$ with $\operatorname{Im} w \ne 0$, and $b = 0$, $R = \delta$. The set $H$ of @thm:hart-figure consists of all points of $P$ with $\operatorname{Im} w \ne 0$ or $z \ne 0$. This is $P \setminus K$. So $f$ extends to $P$.
:::

::: solution exr:hart-radial
Let $z \ne 0$. With polar coordinates $\zeta = s e^{i\theta}$ (@thm:cvar-polar)
$$ u(z) = \frac1\pi \int_0^\infty \varphi(s) \, s \int_0^{2\pi} \frac{d\theta}{z - s e^{i\theta}} \, ds . $$
If $s < \lvert z \rvert$, then $\zeta \mapsto \frac{1}{z - \zeta}$ is holomorphic near the disc $\lvert \zeta \rvert \le s$. By @prop:cif-mean-value the inner integral is $\frac{2\pi}{z}$. If $s > \lvert z \rvert$, then
$$ \frac{1}{z - \zeta} = - \sum_{k \ge 0} \frac{z^k}{\zeta^{k+1}} $$
uniformly on $\lvert \zeta \rvert = s$. The integral of $e^{-i(k+1)\theta}$ is 0 for each $k \ge 0$, so the inner integral is 0. The one value $s = \lvert z \rvert$ does not count. This gives $u(z) = \frac2z \int_0^{\lvert z \rvert} \varphi(s) \, s \, ds$.

The computation needs only that $\varphi$ is bounded and measurable, so it is also true for $\varphi = 1$ on $[0, 1)$ and 0 after that. For $\lvert z \rvert \le 1$ it gives $\frac2z \cdot \frac{\lvert z \rvert^2}{2} = \bar z$, and for $\lvert z \rvert > 1$ it gives $\frac2z \cdot \frac12 = \frac1z$. This is @ex:hart-disc.
:::

::: solution exr:hart-zeros-compact
Suppose that $Z$ is compact. Then $Z \ne \mathbb{C}^n$, so $f$ is not 0 everywhere, and $\mathbb{C}^n \setminus Z$ is connected by @cor:hart-connected. The function $\frac1f$ is holomorphic on it. By @thm:hart-extension with $\Omega = \mathbb{C}^n$ and $K = Z$ it has an extension $F \in \mathcal{O}(\mathbb{C}^n)$. We have $F f = 1$ on $\mathbb{C}^n \setminus Z$, and by @thm:hsev-identity on $\mathbb{C}^n$. But at a point of $Z$ the product is 0. So $Z$ is not compact.
:::

::: solution exr:hart-root-bound
The function $zf$ is holomorphic for $z \ne 0$, and $\lvert zf \rvert \le \lvert z \rvert^{1/2} \le 1$. By @thm:hart-riemann it has an extension $h \in \mathcal{O}(\Delta^2)$. From $\lvert h(z, w) \rvert \le \lvert z \rvert^{1/2}$ we get $h(0, w) = 0$ for all $w$.

Let $h = \sum c_{jk} z^j w^k$ be the Taylor series on $\Delta^2$. Then $c_{0k} = 0$ for all $k$. The series $\sum_{j \ge 1} c_{jk} z^{j-1} w^k$ converges absolutely at each point of $\Delta^2$ with $z \ne 0$, so by @lem:hart-abel it converges on all of $\Delta^2$ to a holomorphic function $F$. For $z \ne 0$ we have $F = \frac hz = f$.

Fix $w \in \Delta$ and $0 < r < 1$. By the maximum principle for $F(\cdot, w)$ on $\lvert z \rvert \le r$ we have $\lvert F(z, w) \rvert \le r^{-1/2}$ for $\lvert z \rvert \le r$. Let $r \to 1$. This gives $\lvert F \rvert \le 1$ on $\Delta^2$.
:::

::: solution exr:hart-values
Since $F = f$ on $S$, each value of $f$ is a value of $F$. Let $c$ be a number that $f$ does not take on $S$. Then $\frac{1}{f - c} \in \mathcal{O}(S)$, and by @cor:hart-isolated it has an extension $g \in \mathcal{O}(B(0, R))$. We have $g \cdot (F - c) = 1$ on $S$, and by @thm:hsev-identity on the ball. So $F$ does not take the value $c$ either.

For $n = 1$ let $f(z) = z$ on the annulus $r < \lvert z \rvert < R$. The extension $F(z) = z$ takes the value 0, and $f$ does not.
:::

::: solution exr:hart-triangle
The set $\lvert T \rvert$ is given by $0 \le \rho_1 < \rho_2 < 1$, and it is convex. So $T$ is connected, and it is a Reinhardt domain.

1. Exactly for $j < 0$. The domain $T$ contains points with $z = 0$, so $c_{jk} = 0$ for $j < 0$ by part 2 of @thm:hart-laurent. For $j \ge 0$ and each $k \in \mathbb{Z}$ the function $z^j w^k$ is holomorphic on $T$, since $w \ne 0$ there, and its coefficient is 1.
2. Let $\lvert f \rvert \le M$. For $j \ge 0$ take @eq:hart-laurent with the radii $\frac{\rho}{2}$ and $\rho$, where $0 < \rho < 1$. We get
$$ \lvert c_{jk} \rvert \le M \Bigl( \frac\rho2 \Bigr)^{-j} \rho^{-k} = 2^j M \rho^{-(j + k)} . $$
For $j + k < 0$ the right side goes to 0 for $\rho \to 0$. So $c_{jk} = 0$.
3. On $T$ we have $\lvert \frac{z^2}{w} \rvert = \lvert z \rvert \frac{\lvert z \rvert}{\lvert w \rvert} \le \lvert z \rvert$. So the function is bounded by 1 and tends to 0 at the origin. Suppose that it has an extension $F \in \mathcal{O}(\Delta^2)$. The Taylor series of $F$ converges normally on each torus $T_\rho \subset T$, so by part 4 of @thm:hart-laurent it is the Laurent series on $T$. But this series is the one term $z^2 w^{-1}$, and it is not a Taylor series. So there is no extension.
:::

::: solution exr:hart-three
In units of $\log 2$ the three quarter planes have the corners $(0, 3)$, $(2, 2)$ and $(3, 0)$. The middle corner lies above the line $s + t = 3$ through the two others. So the hull has two slanted sides: the line $s + 2t = 6$ through the first two corners, and $2s + t = 6$ through the last two. This gives
$$ \hat\Omega = \{ \lvert z \rvert < 8 , \ \lvert w \rvert < 8 , \ \lvert z \rvert \lvert w \rvert^2 < 64 , \ \lvert z \rvert^2 \lvert w \rvert < 64 \} . $$
Let $m(\rho)$ be the limit for $\lvert w \rvert$ when $\lvert z \rvert = \rho$. By @eq:hsev-volume the volume is $2\pi^2 \int \rho \, m(\rho)^2 \, d\rho$.

For $\Omega$ the limit is 8 up to $\rho = 1$, then 4 up to $\rho = 4$, then 1 up to $\rho = 8$. So
$$ \lambda(\Omega) = 2\pi^2 \Bigl( \frac{64}{2} + 16 \cdot \frac{15}{2} + \frac{48}{2} \Bigr) = 2\pi^2 \cdot 176 = 352 \pi^2 . $$
For $\hat\Omega$ the limit is 8 up to $\rho = 1$, then $\frac{8}{\sqrt\rho}$ up to $\rho = 4$, then $\frac{64}{\rho^2}$ up to $\rho = 8$. So
$$ \lambda(\hat\Omega) = 2\pi^2 \Bigl( 32 + \int_1^4 64 \, d\rho + \int_4^8 \frac{4096}{\rho^3} \, d\rho \Bigr) = 2\pi^2 (32 + 192 + 96) = 640 \pi^2 . $$

With $(2, 2)$ the middle corner is $(1, 1)$, and it lies below the line $s + t = 3$. So it adds nothing to the hull, and $\hat\Omega = \{ \lvert z \rvert < 8, \lvert w \rvert < 8, \lvert zw \rvert < 8 \}$. The volumes are
$$ \lambda(\Omega) = 2\pi^2 \Bigl( 32 + 4 \cdot \frac32 + \frac{60}{2} \Bigr) = 136 \pi^2 , \qquad \lambda(\hat\Omega) = 2\pi^2 \Bigl( 32 + \int_1^8 \frac{64}{\rho} \, d\rho \Bigr) = 64 \pi^2 (1 + 6 \log 2) \approx 330.17 \, \pi^2 . $$
:::

::: solution exr:hart-moment-bumps
*Part 1.* In polar coordinates
$$ m_j(f_k) = \int_0^\infty s^{j + k + 1} \varphi(s) \, ds \int_0^{2\pi} e^{i(j - k)\theta} \, d\theta . $$
This is 0 for $j \ne k$. For $j = k$ it is $\mu_k = 2\pi \int_0^\infty s^{2k+1} \varphi(s) \, ds$, and $\mu_k > 0$ because $\varphi \ge 0$ is continuous and not 0 everywhere.

*Part 2.* Put $c_k = \frac{m_k}{\mu_k}$ for $0 \le k \le N$. The function $f - \sum c_k f_k$ lies in $C^1_c(\mathbb{C})$. Its moments are $m_j - c_j \mu_j = 0$ for $j \le N$, and $m_j = 0$ for $j > N$. By @cor:hart-moments there is a solution with compact support.

*Part 3.* Let $f(\zeta) = \varphi(\zeta - 1)$. Then
$$ m_j = \int_{\mathbb{C}} (\zeta + 1)^j \varphi(\zeta) \, d\lambda(\zeta) = \mu_0 , $$
since by part 1 with $k = 0$ only the term $\zeta^0$ of $(\zeta + 1)^j$ gives something. So all $m_j$ are $\mu_0 > 0$. A finite sum $\sum c_k f_k$ has only finitely many moments that are not 0, so the difference has moments that are not 0. By @cor:hart-moments it has no solution with compact support.
:::

::: solution exr:hart-submanifold
Suppose that $k \ge 1$. Fix a coordinate $z_j$. Let $p$ be a point of $M$. By @def:hsev-submanifold a neighborhood $M_p$ of $p$ in $M$ is the image of a ball in $\mathbb{C}^k$ under a holomorphic map $G$ with $G(0) = p$ that is injective. The function $z_j \circ G$ is holomorphic on the ball. If $\lvert z_j(p) \rvert$ is the maximum of $\lvert z_j \rvert$ on $M_p$, then $z_j$ is constant on $M_p$ by @thm:hsev-maximum.

Let $C$ be a component of $M$. It is closed in $M$, so it is compact. Each $M_p$ is connected, so $C$ contains $M_p$ for each $p \in C$. Let $p \in C$ be a point where $\lvert z_j \rvert$ takes its maximum over $C$, and let $A$ be the set of all $q \in C$ with $z_j(q) = z_j(p)$. It is closed in $C$ and not empty. If $q \in A$, then $\lvert z_j \rvert$ has its maximum over $C$ also at $q$, so $z_j$ is constant on $M_q$, and $M_q \subseteq A$. So $A$ is open in $C$. Since $C$ is connected, $A = C$, and $z_j$ is constant on $C$.

This is true for each $j$, so $C$ is one point. But $C$ contains some $M_p$, and this set is infinite for $k \ge 1$. So $k = 0$. Then each point of $M$ has a neighborhood that contains no other point of $M$. Finitely many of these neighborhoods cover the compact set $M$, so $M$ is finite.
:::

::: solution exr:hart-l2
The set $\Omega = \Delta^2 \setminus \{ z = 0 \}$ is a Reinhardt domain. Let $\sum c_{jk} z^j w^k$ be the Laurent series of $f$. Here $k \ge 0$, since $\Omega$ contains points with $w = 0$. For $0 < \rho_1, \rho_2 < 1$ write @eq:hart-laurent with the angles and use the inequality of Cauchy and Schwarz:
$$ \lvert c_{jk} \rvert^2 \rho_1^{2j} \rho_2^{2k} \le \frac{1}{(2\pi)^2} \int_0^{2\pi} \int_0^{2\pi} \lvert f(\rho_1 e^{i\theta_1}, \rho_2 e^{i\theta_2}) \rvert^2 \, d\theta_1 \, d\theta_2 . $$
Multiply by $\rho_1 \rho_2$ and integrate over $0 < \rho_1, \rho_2 < 1$:
$$ \lvert c_{jk} \rvert^2 \int_0^1 \rho_1^{2j + 1} \, d\rho_1 \int_0^1 \rho_2^{2k + 1} \, d\rho_2 \le \frac{1}{(2\pi)^2} \int \lvert f \rvert^2 \, d\lambda < \infty . $$
For $j \le -1$ the first integral on the left side is infinite, and the second one is positive. So $c_{jk} = 0$ for $j < 0$. The series is a power series that converges at each point of $\Omega$. By @lem:hart-abel it converges on $\Delta^2$, and its sum is the extension.

For the first power it is not enough. The function $\frac1z$ does not extend, and by @eq:hsev-volume $\int \frac{1}{\lvert z \rvert} \, d\lambda = 4\pi^2 \int_0^1 d\rho_1 \int_0^1 \rho_2 \, d\rho_2 = 2\pi^2$.
:::

::: solution exr:hart-points
1. The function `Extend` of this chapter gives these errors:

| $N$ | $c = 0.6$ | $c = 0.7$ |
|---|---|---|
| 8 | $1.69 \cdot 10^{-2}$ | $4.10 \cdot 10^{-2}$ |
| 16 | $6.58 \cdot 10^{-5}$ | $5.24 \cdot 10^{-4}$ |
| 32 | $1.00 \cdot 10^{-9}$ | $9.38 \cdot 10^{-8}$ |

2. The ratio $\frac{0.3}{c}$ falls and $\frac{c}{1.2}$ grows. So the larger one is smallest where they are equal, that is for $c^2 = 0.36$ and $c = 0.6$. Both ratios are then $\frac12$. For $c = 0.7$ the larger ratio is $\frac{0.7}{1.2} \approx 0.583$. From 8 to 16 points we expect the factors $2^{-8} \approx 0.0039$ and $0.583^8 \approx 0.0134$. The table gives the factors 0.0039 and 0.0128.
:::

::: solution exr:hart-zero-q
We prove a stronger statement by induction on $q$, because the induction needs parameters.

*Claim.* Let $1 \le q < n$, and let $T \subseteq \mathbb{C}^m$ be open with $m \ge 0$. Let $f$ be a form of type $(0, q)$ in $z \in \mathbb{C}^n$ whose coefficients are smooth functions of $(z, t) \in \mathbb{C}^n \times T$, holomorphic in $t$, and 0 for $\lvert z \rvert > R$. For each $t$ let $\bar\partial f = 0$ in the variables $z$. Then there are a number $R_1$ and a form $u$ of type $(0, q - 1)$ with $\bar\partial u = f$, whose coefficients are smooth in $(z, t)$, holomorphic in $t$, and 0 for $\lvert z \rvert > R_1$.

The exercise is the case $m = 0$, where there is no parameter.

*The case $q = 1$.* Let $u$ be the transform of $f_n$ in $z_n$. By @prop:hart-transform it is smooth in $(z, t)$ and holomorphic in $t$. For each $t$ it is the function in the proof of @thm:hart-compact. So $\bar\partial u = f$, and $u = 0$ for $\lvert z \rvert > R$.

*The transform for $q \ge 2$.* Let the claim be true for $q - 1$ and all dimensions. Write $z = (z', w)$ with $w = z_n$, and let $\bar\partial'$ be the operator $\bar\partial$ in the variables $z'$. Write $f = d\bar w \wedge g + h$, where $g$ and $h$ do not contain $d\bar w$. Let $G$ be the form with the transforms in $w$ of the coefficients of $g$. It has type $(0, q - 1)$, it is smooth in $(z, t)$, holomorphic in $t$, and 0 for $\lvert z' \rvert > R$. We have
$$ \bar\partial G = d\bar w \wedge g + \bar\partial' G , \qquad f - \bar\partial G = h - \bar\partial' G . $$
Let $k = h - \bar\partial' G$. This form is $\bar\partial$-closed and does not contain $d\bar w$. The terms with $d\bar w$ in $\bar\partial k$ show that the coefficients of $k$ are holomorphic in $w$, for all $w \in \mathbb{C}$. For fixed $z'$ and $t$ they tend to 0 for $\lvert w \rvert \to \infty$. There the form $h$ is 0. The coefficients of $\bar\partial' G$ are sums of transforms of functions with compact support, by part 2 of @prop:hart-transform. By Liouville's theorem $k = 0$. So $\bar\partial G = f$.

*The support.* The form $G$ need not be 0 for large $\lvert w \rvert$. For $\lvert w \rvert > R$ we have $g = 0$ and $h = 0$. So there $G$ is holomorphic in $w$, and $\bar\partial' G = h - k = 0$. Now use the claim for $q - 1$ in the variables $z' \in \mathbb{C}^{n-1}$, with the parameters $(w, t)$ in $\{ \lvert w \rvert > R \} \times T$. This is allowed, since $1 \le q - 1 < n - 1$. We get $R_1$ and a form $V$ of type $(0, q - 2)$ in $z'$ for $\lvert w \rvert > R$ with $\bar\partial' V = G$. It is holomorphic in $w$ and $t$, and 0 for $\lvert z' \rvert > R_1$. So also $\bar\partial V = G$.

Let $\chi$ be a smooth function on $\mathbb{C}$ with $\chi(w) = 0$ for $\lvert w \rvert \le R + 1$ and $\chi(w) = 1$ for $\lvert w \rvert \ge R + 2$. The form $\chi V$, continued by 0, is smooth on $\mathbb{C}^n \times T$. Put
$$ u = G - \bar\partial (\chi V) . $$
Then $\bar\partial u = \bar\partial G = f$, and $u$ is holomorphic in $t$. For $\lvert w \rvert > R + 2$ we have $u = G - \bar\partial V = 0$. For $\lvert z' \rvert > \max(R, R_1)$ we have $G = 0$ and $V = 0$, so $u = 0$. So $u$ is 0 for all $\lvert z \rvert$ larger than some number, and the claim is proved.

*The case $q = n$.* Let $f = \varphi \, d\bar z_1 \wedge \cdots \wedge d\bar z_n$ with $\varphi \in C^\infty_c(\mathbb{C}^n)$ and $\int \varphi \, d\lambda \ne 0$. Then $\bar\partial f = 0$, since there is no form of type $(0, n + 1)$. Let $u$ be a smooth form of type $(0, n - 1)$ with compact support and $\bar\partial u = f$. Each coefficient of $u$ belongs to one $j$, the differential $d\bar z_j$ that is missing. If $u_j$ is this coefficient, then $\varphi = \sum_j \pm \bar\partial_j u_j$. The integral of $\bar\partial_j u_j$ over $\mathbb{C}^n$ is 0: integrate first in the two real coordinates of $z_j$ (@thm:fub-fubini). So $\int \varphi \, d\lambda = 0$, and this is false. So there is no such $u$.
:::

::: solution exr:hart-meromorphic
*Part 1.* Fix $z \in D_0$. For $b < \lvert w \rvert < 1$ we have $q_z(w) f(z, w) = \sum_i \sum_l q_i a_l(z) w^{l + i}$. The coefficient of $w^{-k}$ is $\sum_i q_i a_{-k-i}(z)$. This function extends to a holomorphic function on $\Delta$, so by @prop:laur-uniqueness all coefficients with $k \ge 1$ are 0.

*Part 2.* As in the proof of @thm:hart-figure each $a_l(z) = \frac{1}{2\pi i} \int_{\lvert \zeta \rvert = c} f(z, \zeta) \zeta^{-l-1} \, d\zeta$ is holomorphic on $D$. Let $A(z)$ be the matrix with the rows $k = 1, 2, 3, \ldots$, the columns $i = 0, \ldots, m$ and the entries $a_{-k-i}(z)$. By part 1 the columns of $A(z)$ are linearly dependent for $z \in D_0$. So each determinant of $m + 1$ rows of $A$ is 0 on $D_0$. It is holomorphic on $D$, so it is 0 on $D$ by @thm:cif-identity.

If all entries of $A$ are 0 on $D$, take $q_0 = 1$ and $q_i = 0$ for $i \ge 1$. Otherwise let $r$ be the largest number such that some determinant of $r$ rows and $r$ columns of $A$ is not 0 everywhere on $D$. Then $1 \le r \le m$. Fix such rows $k_1, \ldots, k_r$ and columns $I$, and one more column $i_0 \notin I$. For each $k \ge 1$ consider the determinant of size $r + 1$ with the columns $I \cup \{i_0\}$, the rows $k_1, \ldots, k_r$ and the last row $k$. It is 0 on $D$: if $k$ is one of the $k_j$, two rows are equal, and otherwise $r$ is the largest number. Expand it along the last row. This gives
$$ \sum_{i \in I \cup \{i_0\}} q_i(z) \, a_{-k-i}(z) = 0 \qquad \text{for all } k \ge 1 \text{ and } z \in D , $$
where $q_i$ is a determinant of size $r$ from the rows $k_1, \ldots, k_r$, with a sign. It does not depend on $k$ and is holomorphic on $D$. The function $q_{i_0}$ is the determinant that we fixed, up to the sign, so it is not 0 everywhere. Put $q_i = 0$ for the other $i$.

Let $Q = \sum_i q_i(z) w^i$. For each $z \in D$ the Laurent series of $Q f$ in $w$ has no negative powers. Define $G$ by the integral @eq:hart-integral with $Qf$ in place of $f$. By the first two steps in the proof of @thm:hart-figure, $G \in \mathcal{O}(D \times \Delta)$. For fixed $z$ the function $(Q f)(z, \cdot)$ extends to a holomorphic function on $\Delta$, so Cauchy's formula gives $G = Q f$ for $b < \lvert w \rvert < 1$.

*Part 3.* Fix $z_0 \in D_0$ and $b < c < 1$. The function $h(z, \cdot)$ has no zero on the circle $\lvert w \rvert = c$. By @thm:argp-argument-principle the number of its zeros in $\lvert w \rvert < c$, counted with their orders, is
$$ m(z) = \frac{1}{2\pi i} \int_{\lvert w \rvert = c} \frac{1}{h(z, w)} \, \frac{\partial h}{\partial w}(z, w) \, dw . $$
By @thm:mct-parameter-continuity it is continuous in $z$. It is an integer, so it is constant on a small disc $D_0'$ with center $z_0$. Let $m$ be this number. For $z \in D_0'$ let $w_1, \ldots, w_m$ be the zeros of $h(z, \cdot)$, and $q_z(w) = \prod_i (w - w_i)$. This is a polynomial of degree $m$, not 0. All zeros of $h(z, \cdot)$ in $\Delta$ have $\lvert w \rvert \le b$, so they are among the $w_i$. So $\frac{q_z(w)}{h(z, w)}$ extends to a holomorphic function of $w \in \Delta$, and so does $q_z(w) f(z, w)$.
:::

::: solution exr:hart-bochner
Write $\omega_j = (-1)^{j-1} \, d\bar z_1 \wedge \cdots \wedge \widehat{d\bar z_j} \wedge \cdots \wedge d\bar z_n$ and $\omega = d\bar z_1 \wedge \cdots \wedge d\bar z_n$. Then $d\bar z_j \wedge \omega_j = \omega$, and $d\bar z_i \wedge \omega_j = 0$ for $i \ne j$. So $f = \lvert z \rvert^{-2n} \sum_j \bar z_j \omega_j$.

*Part 1.* For $n = 2$ we have $\omega_1 = d\bar z_2$ and $\omega_2 = - d\bar z_1$. So $f = (\bar z_1 \, d\bar z_2 - \bar z_2 \, d\bar z_1) / \lvert z \rvert^4$, and this is @eq:hart-form. In general $\bar\partial \lvert z \rvert^2 = \sum_i z_i \, d\bar z_i$, so
$$ \bar\partial f = \frac{n \omega}{\lvert z \rvert^{2n}} - \frac{n}{\lvert z \rvert^{2n + 2}} \sum_i z_i \, d\bar z_i \wedge \sum_j \bar z_j \omega_j = \frac{n \omega}{\lvert z \rvert^{2n}} - \frac{n \lvert z \rvert^2 \omega}{\lvert z \rvert^{2n + 2}} = 0 . $$

*Part 2.* We have $\bar\partial \lvert z \rvert = \frac{1}{2 \lvert z \rvert} \sum_i z_i \, d\bar z_i$, so
$$ \bar\partial \varphi \wedge f = \frac{\chi'(\lvert z \rvert)}{2 \lvert z \rvert} \cdot \frac{\lvert z \rvert^2}{\lvert z \rvert^{2n}} \, \omega = \frac{\chi'(\lvert z \rvert)}{2 \lvert z \rvert^{2n - 1}} \, \omega . $$
Let $\sigma > 0$ be the surface measure of the unit sphere in $\mathbb{R}^{2n}$. In polar coordinates (@thm:cvar-polar) the integral of the coefficient is
$$ \sigma \int_0^\infty \frac{\chi'(s)}{2 s^{2n-1}} \, s^{2n - 1} \, ds = \frac\sigma2 \bigl( \lim_{s \to \infty} \chi(s) - \chi(0) \bigr) = - \frac\sigma2 . $$

*Part 3.* Suppose that $u$ is a smooth form of type $(0, n - 2)$ on $\Omega$ with $\bar\partial u = f$. The form $\bar\partial \varphi$ is 0 for $\lvert z \rvert < 1$ and for $\lvert z \rvert > 2$. So $v = \bar\partial \varphi \wedge u$, continued by 0 to the origin, is a smooth form on $\mathbb{C}^n$ with compact support. We have
$$ \bar\partial v = - \bar\partial \varphi \wedge \bar\partial u = - \bar\partial \varphi \wedge f . $$
By part 2 the coefficient of the right side has the integral $\frac\sigma2 \ne 0$. But the coefficient of $\bar\partial v$ is a sum of terms $\pm \bar\partial_j v_j$ with smooth functions $v_j$ with compact support, and the integral of each is 0 by @thm:fub-fubini. This is a contradiction.
:::

::: solution exr:hart-lines
The steps of this exercise are ours. The paper [@maneelon2015] studies the sets $E(F)$ in general and names the older results.

*Part 1.* Here $P_k(z, w) = k! \prod_{i=1}^k (w - t_i z)$, and this is homogeneous of degree $k$. So $P_k(1, t) = k! \prod_{i \le k} (t - t_i)$. For $k \ge j$ this is 0 at $t = t_j$. The series $\sum_k P_k(1, t_j) z^k$ has only finitely many terms, so it converges everywhere.

*Part 2.* The coefficient of $w^k$ in $F$ is $k!$. If $F$ converged on a ball with center 0, then $\sum_k k! \, w^k$ would converge for some $w \ne 0$. But its terms do not go to 0. If a holomorphic function on $B(0, \varepsilon)$ had the Taylor series $F$, then $F$ would converge on a polydisc by @thm:hsev-taylor. This is the same contradiction.

*Part 3.* For $m \ge 1$ let $E_m$ be the set of all $t \in \mathbb{C}$ with $\lvert P_k(1, t) \rvert \le m^k$ for all $k \ge 1$. The functions $P_k(1, \cdot)$ are polynomials, so $E_m$ is closed. The series $\sum_k P_k(1, t) z^k$ has a positive radius of convergence exactly if there is a number $m$ with $\lvert P_k(1, t) \rvert \le m^k$ for all $k \ge 1$. So $E(F) = \bigcup_m E_m$.

Let $E(F)$ contain a disc. Then it contains a closed disc $\overline{D}$, and this is a complete metric space. It is the union of the closed sets $E_m \cap \overline{D}$. By @thm:baire-category one of them contains a disc $D(t_0, \rho)$ with $\rho > 0$. So $\lvert P_k(1, t) \rvert \le m^k$ for $\lvert t - t_0 \rvert < \rho$ and all $k \ge 1$.

The polynomial $P_k(1, t)$ has degree at most $k$. Write it as $\sum_{l=0}^k b_l (t - t_0)^l$. By Cauchy's estimates $\lvert b_l \rvert \le m^k \rho^{-l}$. Let $B = \max \bigl( 1, \frac{1 + \lvert t_0 \rvert}{\rho} \bigr)$. For $\lvert t \rvert \le 1$
$$ \lvert P_k(1, t) \rvert \le \sum_{l=0}^k m^k \Bigl( \frac{1 + \lvert t_0 \rvert}{\rho} \Bigr)^l \le (k + 1) (m B)^k \le (2 m B)^k . $$
We have $P_k(1, t) = \sum_{i + j = k} c_{ij} t^j$. Cauchy's estimates on the unit circle give $\lvert c_{ij} \rvert \le A^{i + j}$ for $i + j \ge 1$, with $A = 2mB$. By @lem:hart-abel with $\rho_1 = \rho_2 = \frac1A$ the series $F$ converges on the bidisc $P(0, (\frac1A, \frac1A))$, and this contains the ball $B(0, \frac1A)$.

*Part 4.* We have $E(F) = \bigcup_m E_m$ with closed sets $E_m$. If some $E_m$ had an interior point, then $E(F)$ would contain a disc, and by part 3 the series would converge on a ball. So no $E_m$ has an interior point.
:::

::: solution exr:hart-lean
```lean
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.Complex.CauchyIntegral

open Metric Set MeasureTheory

theorem cauchy_holomorphic_right {g : ℂ → ℂ} {c : ℝ} (hc : 0 < c)
    (hg : ContinuousOn g (sphere 0 c)) :
    DifferentiableOn ℂ (fun w => ∮ ζ in C(0, c), (ζ - w)⁻¹ * g ζ) (ball 0 c) := by
  have hint : CircleIntegrable g 0 c := hg.circleIntegrable hc.le
  lift c to NNReal using hc.le
  have h := (hasFPowerSeriesOn_cauchy_integral hint (mod_cast hc)).differentiableOn
  rw [Metric.eball_coe] at h
  refine (h.const_mul (2 * Real.pi * Complex.I : ℂ)).congr fun w _ => ?_
  simp only [smul_eq_mul]
  rw [mul_inv_cancel_left₀ Complex.two_pi_I_ne_zero]

theorem integral_holomorphic {U S : Set ℂ} (hU : IsOpen U) {γ k : ℝ → ℂ}
    (hγ : Continuous γ) (hS : ∀ θ, γ θ ∈ S) (hk : Continuous k) (b : ℝ)
    {f f' : ℂ → ℂ → ℂ}
    (hf : ContinuousOn (fun p : ℂ × ℂ => f p.1 p.2) (U ×ˢ S))
    (hf' : ContinuousOn (fun p : ℂ × ℂ => f' p.1 p.2) (U ×ˢ S))
    (hd : ∀ z ∈ U, ∀ ζ ∈ S, HasDerivAt (fun z => f z ζ) (f' z ζ) z) :
    DifferentiableOn ℂ (fun z => ∫ θ in (0 : ℝ)..b, k θ * f z (γ θ)) U := by
  have hcont : ∀ F : ℂ → ℂ → ℂ,
      ContinuousOn (fun p : ℂ × ℂ => F p.1 p.2) (U ×ˢ S) →
      ContinuousOn (fun p : ℂ × ℝ => k p.2 * F p.1 (γ p.2)) (U ×ˢ univ) := by
    intro F hF
    have h1 : ContinuousOn (fun p : ℂ × ℝ => (p.1, γ p.2)) (U ×ˢ univ) := by fun_prop
    exact (hk.comp continuous_snd).continuousOn.mul (hF.comp h1 fun p hp => ⟨hp.1, hS p.2⟩)
  have hslice : ∀ F : ℂ → ℂ → ℂ,
      ContinuousOn (fun p : ℂ × ℂ => F p.1 p.2) (U ×ˢ S) →
      ∀ z ∈ U, Continuous fun θ => k θ * F z (γ θ) := by
    intro F hF z hz
    have h1 : Continuous fun θ : ℝ => (z, θ) := by fun_prop
    exact (hcont F hF).comp_continuous h1 fun θ => ⟨hz, trivial⟩
  intro z₀ hz₀
  obtain ⟨r, hr, hrU⟩ := nhds_basis_closedBall.mem_iff.1 (hU.mem_nhds hz₀)
  obtain ⟨M, hM⟩ := ((isCompact_closedBall z₀ r).prod
    (isCompact_uIcc (a := 0) (b := b))).exists_bound_of_continuousOn
    ((hcont f' hf').mono (prod_mono hrU (subset_univ _)))
  have key := (intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (μ := volume) (a := 0) (b := b) (x₀ := z₀) (bound := fun _ => M)
    (F := fun z θ => k θ * f z (γ θ)) (F' := fun z θ => k θ * f' z (γ θ))
    (closedBall_mem_nhds z₀ hr)
    (by
      filter_upwards [closedBall_mem_nhds z₀ hr] with z hz
      exact (hslice f hf z (hrU hz)).aestronglyMeasurable)
    ((hslice f hf z₀ hz₀).intervalIntegrable _ _)
    (hslice f' hf' z₀ hz₀).aestronglyMeasurable
    (.of_forall fun θ hθ z hz => hM (z, θ) ⟨hz, uIoc_subset_uIcc hθ⟩)
    intervalIntegrable_const
    (.of_forall fun θ _ z hz => (hd z (hrU hz) _ (hS θ)).const_mul (k θ))).2
  exact key.differentiableAt.differentiableWithinAt

theorem cauchy_holomorphic_left {U : Set ℂ} (hU : IsOpen U) {c : ℝ} (hc : 0 < c)
    {f f' : ℂ → ℂ → ℂ}
    (hf : ContinuousOn (fun p : ℂ × ℂ => f p.1 p.2) (U ×ˢ sphere 0 c))
    (hf' : ContinuousOn (fun p : ℂ × ℂ => f' p.1 p.2) (U ×ˢ sphere 0 c))
    (hd : ∀ z ∈ U, ∀ ζ ∈ sphere (0 : ℂ) c, HasDerivAt (fun z => f z ζ) (f' z ζ) z)
    {w : ℂ} (hw : w ∈ ball 0 c) :
    DifferentiableOn ℂ (fun z => ∮ ζ in C(0, c), (ζ - w)⁻¹ * f z ζ) U := by
  have hk : Continuous fun θ => deriv (circleMap 0 c) θ * (circleMap 0 c θ - w)⁻¹ := by
    simp only [deriv_circleMap]
    exact ((continuous_circleMap 0 c).mul continuous_const).mul
      (((continuous_circleMap 0 c).sub continuous_const).inv₀ fun θ h =>
        circleMap_ne_mem_ball hw θ (sub_eq_zero.1 h))
  have h := integral_holomorphic hU (continuous_circleMap 0 c)
    (circleMap_mem_sphere 0 hc.le) hk (2 * Real.pi) hf hf' hd
  simpa only [circleIntegral, smul_eq_mul, mul_assoc] using h
```

The first proof uses the power series of Cauchy's integral. Mathlib states it with the factor $\frac{1}{2 \pi i}$, so the proof multiplies by $2 \pi i$.

The second theorem is @thm:mct-parameter-derivative for a circle. The helper `integral_holomorphic` treats an integral $\int_0^b k(\theta) f(z, \gamma(\theta)) \, d\theta$ for any continuous $\gamma$ and $k$. The product of a small closed disc around $z_0$ with $[0, b]$ is compact, so the derivative of the integrand has a bound $M$ there. This is the step `hM`, and the constant $M$ is the integrable bound that the theorem on the derivative needs. The last theorem takes the circle for $\gamma$.
:::
