---
title: Solutions
---

## Check yourself

::: answer chk:brc-examples
1. The preimages of $-8$ are $-2$ and $2 e^{\pm i \pi / 3}$. A half turn of $w = 8 e^{i \theta}$, from $\theta = 0$ to $\theta = \pi$, moves the cube root $2 e^{i \theta / 3}$ by the angle $\pi / 3$, and the same holds for the other two roots.
2. Over the five fifth roots of unity, where $x^5 - 1 = 0$, and over $\infty$. At $\infty_X$ the function $y$ has a pole of order $5$, so it is not a chart there.
3. Over $(1 : 0)$, $z = 0$ and $y^3 = -x^3$, which gives the points $(1 : -1 : 0)$, $(1 : -\omega : 0)$ and $(1 : -\omega^2 : 0)$ with $\omega = e^{2 \pi i / 3}$. The values with one preimage are $(1 : 1)$, $(\omega : 1)$ and $(\omega^2 : 1)$, where $x^3 = z^3$ forces $y = 0$.
:::

::: answer chk:brc-degree
1. Here $f = (z^4 + 1) / z^2$ and $f'(z) = 2z - 2/z^3$, which vanishes at $z^4 = 1$. So $\pm 1$ and $\pm i$ are ramification points with $e = 2$, with the values $2$ and $-2$. The points $0$ and $\infty$ are poles of order $2$, so $e = 2$ there too. The fibre over $\infty$ is $\{ 0, \infty \}$, and $2 + 2 = 4$.
2. $e_0 = 2 \cdot 3 = 6$, which is the degree $6$ of $z \mapsto z^6$, so $0$ is the only point over $0$.
3. The number of poles, counted with order, is $\deg f$. If it were $1$, then by @cor:brc-simple-pole the torus would be biholomorphic to $\mathbb{P}^1$, which is simply connected while the torus is not.
:::

::: answer chk:brc-coverings
1. The branch points are $2$, $-2$ and $\infty$, so $f$ is a covering over $\mathbb{P}^1 \setminus \{ 2, -2, \infty \}$. Over each of them lie two points with $e = 2$, so each local monodromy is a product of two disjoint transpositions.
2. $\sigma_3 = ((1 \, 2)(2 \, 3))^{-1}$. With $(1 \, 2)$ first, $(1 \, 2)(2 \, 3)$ sends $1 \mapsto 3$, $3 \mapsto 2$ and $2 \mapsto 1$, so it is $(1 \, 3 \, 2)$ and $\sigma_3 = (1 \, 2 \, 3)$. Over the third branch point there is one point, with $e = 3$.
3. With $m = 2$, the group $\pi_1(\mathbb{P}^1 \setminus B, y_0)$ is free on the one loop $\gamma_1$, so it is $\mathbb{Z}$, and its image is cyclic.
:::

::: answer chk:brc-riemann-hurwitz
1. The six points $\pm 1$, $\pm i$, $0$, $\infty$ have $e = 2$, so $-2 = 4 (-2) + 6$.
2. $N = 7$, so $m = 4$ and $g = 3$. Since $N$ is odd, there is one point over $\infty$.
3. No. The formula would read $0 = 3 \cdot 2 + \sum_p (e_p - 1) \ge 6$.
:::

::: answer chk:brc-algebraic-functions
1. Here $a_0 = 1$, and $F = F_y = 0$ gives $y = 0$ and $x(x - 1) = 0$, so $S = \{ 0, 1 \}$. Near $\infty$, $y = \pm x \sqrt{1 - 1/x}$ has two values that do not meet, so there are two points over $\infty$, each with $e = 1$.
2. $y^2 - x^2 = (y - x)(y + x)$ is reducible. The construction gives $X_0$ with two components, the lines $y = x$ and $y = -x$ minus their points over $S = \{ 0 \}$, and filling them gives two disjoint spheres.
3. For $y^2 = x^3$ the series are $y = \pm x^{3/2}$, with one term each. Near $x = 1$, $x^5 - 1 = 5 t^2 + 10 t^4 + \dots$ with $t = (x - 1)^{1/2}$, so $y = \sqrt{5} \, t \, (1 + 2 t^2 + \dots)^{1/2} = \sqrt{5} \, t + \sqrt{5} \, t^3 + \dots$.
:::

::: answer chk:brc-existence
1. No. The product is $1$, but $(1 \, 2)$ and $(3 \, 4)$ generate a group that keeps $\{ 1, 2 \}$, so it is not transitive. The lists give two coverings of degree $2$, not one connected surface.
2. The product $(1 \, 2 \, 3 \, 4)^4$ is $1$, and the group is transitive. Each branch point has one point over it with $e = 4$, so $2g - 2 = 4 (-2) + 4 \cdot 3 = 4$ and $g = 3$. This is the monodromy of $x^4 + y^4 = 1$ over $x$.
3. $2g - 2 = n (-2 + 2 (1 - 1/n)) = -2$, so $g = 0$. By the uniqueness in @thm:brc-existence, the covering is $z \mapsto z^n$ of $\mathbb{P}^1$, with branch points $0$ and $\infty$.
:::

::: answer chk:brc-quotients
1. Since $i (\mathbb{Z} + i \mathbb{Z}) = \mathbb{Z} + i \mathbb{Z}$, the map is an automorphism of order $4$. It fixes $z$ when $(1 - i) z \in \Lambda$, which gives $0$ and $(1 + i)/2$, with stabilizer of order $4$. Its square $z \mapsto -z$ fixes also $1/2$ and $i/2$, which $z \mapsto iz$ swaps; their stabilizer has order $2$. The signature is $(0; 4, 4, 2)$, and indeed $0 = 4 (-2 + \frac{3}{4} + \frac{3}{4} + \frac{1}{2})$.
2. For $\iota$ it is $(0; 2, 2, 2, 2, 2, 2)$. The map $(x, y) \mapsto (\zeta_5 x, y)$ fixes $(0, i)$, $(0, -i)$ and $\infty_X$, with stabilizers of order $5$, so $2 = 5 (2h - 2 + 3 \cdot \frac{4}{5})$ gives $h = 0$ and the signature $(0; 5, 5, 5)$.
3. In the proof of @thm:brc-hurwitz-bound, $r = 4$ and $h = 0$ give $A \ge 1/6$, so $|G| = (2g - 2)/A \le 12 (g - 1)$.
:::

## Exercises

::: solution exr:brc-rational-degree
1. The roots $\pm i$ of $z^2 + 1$ are not roots of $z^3 - 1$, so the fraction is in lowest terms, and $\deg f = \max(3, 2) = 3$.
2. The poles are $\pm i$, simple, and $\infty$, where $f(z) = z (1 - z^{-3}) / (1 + z^{-2})$ has a simple pole. So the fibre over $\infty$ is $\{ i, -i, \infty \}$, each with $e = 1$, and $1 + 1 + 1 = 3$.
:::

::: solution exr:brc-joukowski
1. $f = (z^2 + 1)/z$ has degree $2$. Its derivative $1 - 1/z^2$ vanishes at $z = \pm 1$, which are ramification points with $e = 2$ and the values $\pm 2$. The poles $0$ and $\infty$ are simple. So the branch points are $2$ and $-2$.
2. $-2 = 2 (-2) + 1 + 1$.
:::

::: solution exr:brc-sextic
The branch points are the six sixth roots of unity, each with one point over it with $e = 2$. Since $\deg h = 6$ is even, there are two points over $\infty$ and no ramification there. By @prop:brc-hyperelliptic-genus, $m = 3$ and $g = 2$; indeed $2 = 2 (-2) + 6$.
:::

::: solution exr:brc-degree-one
1. Each fibre has multiplicities that add to $1$, so it is one point with $e = 1$. So $f$ is bijective, and near each point it is $z \mapsto z$ in suitable charts, so its inverse is holomorphic.
2. For such a map of degree $n$, @eq:brc-riemann-hurwitz would read $-2 = n \cdot 0 + \sum_p (e_p - 1) \ge 0$.
:::

::: solution exr:brc-fibre-count
1. By @thm:brc-degree, $\sum_{p \in f^{-1}(q)} e_p = n$, and the number of points is $\sum_{p} 1 = n - \sum_p (e_p - 1)$.
2. Take $V$ and the discs $U_1, \dots, U_r$ round the points of $f^{-1}(q)$ as in the proof of @thm:brc-degree. On $U_i$ the map is $z_i \mapsto z_i^{k_i}$ onto $V$, so each fibre over $V$ has a point in each $U_i$, and these sets are disjoint. So it has at least $r$ points.
:::

::: solution exr:brc-trigonal
Over a root $a$ of $x^4 = 1$, $x^4 - 1$ has a simple zero, so $F_x \ne 0$ at $(a, 0)$, the function $y$ is a chart there, and $x - a = y^3 \cdot u(y)$ with $u(0) \ne 0$. So there is one point with $e = 3$. Near $\infty$, put $u = 1/x$. Then $y^3 = u^{-4} (1 - u^4)$, and a loop round $u = 0$ multiplies $u^{-4/3}$ by $e^{-8 \pi i / 3}$, a primitive cube root of unity, since $\gcd(3, 4) = 1$. So the three values are permuted in a $3$-cycle, and there is one point over $\infty$ with $e = 3$. Elsewhere there are three points. So $2g - 2 = 3 (-2) + 4 \cdot 2 + 2 = 4$, and $g = 3$.
:::

::: solution exr:brc-fermat-quotient
1. The $d^2$ pairs $(a, b)$ give distinct maps, since $(a x : b y : z) = (x : y : z)$ for all points of $C_d$ forces $a = b = 1$. They keep $x^d + y^d = z^d$, and $(a x)^d = x^d$, so $(x^d : z^d)$ is constant on the orbits.
2. A point with $xyz \ne 0$ has a trivial stabilizer, since $(a x : b y : z) = (x : y : z)$ gives $a = b = 1$. The $d$ points with $x = 0$ have the stabilizer $\{ (a, 1) \}$, the $d$ points with $y = 0$ have $\{ (1, b) \}$, and the $d$ points $(1 : \eta : 0)$ with $\eta^d = -1$ have $\{ (a, a) \}$. Each set is one orbit. A general value $(s : 1)$ of $(x^d : z^d)$ has the $d^2$ points with $x^d = s$, $y^d = 1 - s$ over it, one orbit. So the map $C_d / G \to \mathbb{P}^1$ has degree $1$, and $h = 0$ by @exr:brc-degree-one. The signature is $(0; d, d, d)$.
3. $2g - 2 = d^2 (-2 + 3 (1 - 1/d)) = d^2 - 3d$, so $g = (d^2 - 3d + 2)/2 = (d - 1)(d - 2)/2$.
:::

::: solution exr:brc-cubic-monodromy
1. $f'(z) = 3 z^2 - 3$ vanishes at $\pm 1$, with $e = 2$, and $f(1) = -2$, $f(-1) = 2$. At $\infty$ the pole has order $3$. The branch points are $2$, $-2$ and $\infty$.
2. Number the fibre over $0$ as $1 = -\sqrt{3}$, $2 = 0$, $3 = \sqrt{3}$. Over each of $\pm 2$ lie one point with $e = 2$ and one with $e = 1$, so the local monodromy is a transposition. As $w$ runs along $[0, 2]$, the real roots of $z^3 - 3z = w$ on either side of the local maximum $z = -1$ meet there, so the roots $1$ and $2$ are swapped and $\sigma_1 = (1 \, 2)$. In the same way $\sigma_2 = (2 \, 3)$ round $-2$. With the loops round $2$ and then $-2$ in counterclockwise order, $\sigma_1 \sigma_2 = (1 \, 3 \, 2)$, so $\sigma_\infty = (1 \, 2 \, 3)$, a $3$-cycle as part 1 of @prop:brc-monodromy-product requires.
:::

::: solution exr:brc-wp-prime
1. $\wp'$ has one pole in a period parallelogram, of order $3$ at $0$, so $\deg \wp' = 3$ and $e_0 = 3$.
2. @eq:brc-riemann-hurwitz gives $0 = 3 (-2) + 2 + R$, so the other points contribute $R = 4$. At a point $p \ne 0$, in the chart $z$, the multiplicity of $\wp'$ is one more than the order of the zero of $\wp''$ at $p$. The function $\wp''$ has one pole, of order $4$, so it has $4$ zeros counted with order (@thm:ell-zeros-poles), as the count requires.
:::

::: solution exr:brc-equal-genus
1. The formula gives $(1 - n)(2g - 2) = \sum_p (e_p - 1) \ge 0$. With $2g - 2 > 0$ this forces $n = 1$, so $f$ is biholomorphic by @exr:brc-degree-one.
2. With $g = 1$ the formula reads $0 = 0 + \sum_p (e_p - 1)$, so each $e_p = 1$.
3. $z \mapsto z^2$ on $\mathbb{P}^1$.
:::

::: solution exr:brc-cells
1. $Y'$ lies in $Y \setminus B$, and the restriction of a covering to the preimage of a subspace is a covering. By @prop:brc-covering-off-branch it has $n$ sheets.
2. Take a CW structure on $Y$ in which the circles $\partial D_b$ are subcomplexes and each $D_b$ is one $2$-cell. Removing the open discs removes $|B|$ cells of dimension $2$, so $\chi(Y') = \chi(Y) - |B| = 2 - 2h - |B|$. By @eq:brc-over-disc, $f^{-1}(D_b)$ is a disjoint union of closed discs, one for each point over $b$. So $X'$ is $X$ minus $|f^{-1}(B)|$ open discs, and $\chi(X') = 2 - 2g - |f^{-1}(B)|$.
3. By @prop:cell-covering-euler, $\chi(X') = n \chi(Y')$. By @exr:brc-fibre-count, $|f^{-1}(B)| = n |B| - \sum_p (e_p - 1)$. Substituting gives $2 - 2g - n |B| + \sum_p (e_p - 1) = n (2 - 2h) - n |B|$, which is @eq:brc-riemann-hurwitz.
:::

::: solution exr:brc-plane-curve
1. $C$ is not all of $\mathbb{P}^2$, so there is a point $O \notin C$; move it to $(0 : 1 : 0)$. The map $\pi$ has finitely many branch points, so a linear change of $(x, z)$, which fixes $O$, moves a value that is not a branch point to $(1 : 0)$.
2. $F_y$ and $z^{d-1}$ are homogeneous of the same degree $d - 1$, so their quotient is a well defined meromorphic function on $C$. A point of $C$ with $z = 0$ is not $O$, so it has $x \ne 0$ and lies over $(1 : 0)$; it is $(1 : t : 0)$ with $t$ a simple root of $F(1, t, 0)$, so $F_y(1, t, 0) \ne 0$. Since $\pi$ is not ramified there, $z / x$ is a chart with a simple zero, and $G$ has a pole of order $d - 1$.
3. Where $z \ne 0$, put $z = 1$; then $G = f_y$, and @eq:brc-polar gives the order $e_p - 1$.
4. For $d = 1$, $G$ is a nonzero constant with no zeros or poles. For $d \ge 2$, $G \colon C \to \mathbb{P}^1$ is nonconstant, since it has poles. By @thm:brc-degree, the multiplicities over $0$ and over $\infty$ both add to $\deg G$, and they are the orders of the zeros and of the poles.
:::

::: solution exr:brc-genus-two
1. Let $\varphi$ have prime order $p$ and $r$ fixed points. Each fixed point has the stabilizer $\langle \varphi \rangle$, so @eq:brc-quotient-rh reads $2 = 2p(h - 1) + r(p - 1)$. Since $h \ge 0$, $r(p - 1) \le 2 + 2p$, and $r \le 2 + 4/(p - 1) \le 6$.
2. $(e^{\pi i / 4} y)^2 = i y^2 = i x (x^4 - 1) = (i x)((i x)^4 - 1)$, so $\varphi$ keeps the affine curve. It extends to the one point $\infty_X$, which it fixes, by @thm:laur-riemann-removable in the chart there. Since $\varphi^k (x, y) = (i^k x, e^{k \pi i / 4} y)$, the order is $8$ and $\varphi^4 (x, y) = (x, -y) = \iota (x, y)$.
3. The points $(0, 0)$ and $\infty_X$ are fixed by $\varphi$, with stabilizer of order $8$. The four points $(a, 0)$ with $a^4 = 1$ form one orbit, with stabilizer $\langle \iota \rangle$ of order $2$. No other point is fixed by $\varphi^2 (x, y) = (-x, i y)$ or by $\iota$. The signature is $(0; 8, 8, 2)$, and $2 = 8 (-2 + \frac{7}{8} + \frac{7}{8} + \frac{1}{2})$.
:::

::: solution exr:brc-hurwitz-next
Follow the proof of @thm:brc-hurwitz-bound. Every case except $h = 0$, $r = 3$, $m_1 = 2$, $m_2 = 3$ gave $A \ge 1/20$. In that case $m_3 \ge 8$ unless the signature is $(0; 2, 3, 7)$, and then $A = 1/6 - 1/m_3 \ge 1/24$. So $|G| = (2g - 2)/A < 84 (g - 1)$ implies $|G| \le 48 (g - 1)$, with equality only for $(0; 2, 3, 8)$. The value $A = 1/20$ comes only from $(0; 2, 4, 5)$, since $1/6 - 1/m_3 = 1/20$ has no integer solution; this gives $|G| = 40 (g - 1)$.
:::

::: solution exr:brc-hurwitz1891
1. A local monodromy at a branch point is not $1$, so in $S_2$ it is $(1 \, 2)$. The product $(1 \, 2)^{|B|}$ is $1$ exactly when $|B|$ is even, and then the list is transitive when $B$ is not empty. Conjugation in $S_2$ is trivial, so the covering is unique. Its genus is $|B|/2 - 1$.
2. Choose $\tau_1, \tau_2, \tau_3$ among the $3$ transpositions in $27$ ways. Then $\tau_4 = (\tau_1 \tau_2 \tau_3)^{-1}$ is odd, so it is a transposition. The list is transitive unless all four are equal, which happens in $3$ lists, so $24$ lists are transitive. They generate $S_3$, whose centralizer in $S_3$ is trivial, so $S_3$ acts freely on them by conjugation, and there are $24 / 6 = 4$ classes, so $4$ coverings.
3. $2g - 2 = 3 (-2) + 4 = -2$, so $g = 0$.
:::

::: solution exr:brc-macbeath1965
1. In the abelianization, $a^2 = b^3 = 1$ and $(ab)^7 = a^7 b^7 = ab = 1$. So $b = a^{-1}$ has order dividing $2$ and $3$, hence $a = b = 1$, and $G = [G, G]$.
2. If $a = 1$ or $b = 1$ or $ab = 1$, the relations make $G$ cyclic, and a cyclic group equal to its commutator subgroup is trivial. So $a$, $b$ and $(ab)^{-1}$ have orders $2$, $3$ and $7$, they generate $G$, and their product is $1$. Section 2.6 gives a surface on which $G$ acts, and @eq:brc-regular-genus gives $2g - 2 = |G| (-2 + \frac{1}{2} + \frac{2}{3} + \frac{6}{7}) = |G| / 42$, so $g = 1 + |G|/84$.
3. $g = 1 + 504/84 = 7$.
:::

::: solution exr:brc-compute
For $y^2 = x^5 - 1$ the program finds the transposition $(1 \, 2)$ at each fifth root of unity and at $\infty$. The product $(1 \, 2)^6$ is $1$, $R = 6$ and $g = 1 + 2(0 - 1) + 3 = 2$. For $x^4 + y^4 = 1$, with $y = (1 - x^4)^{1/4}$, it finds the $4$-cycle $j \mapsto j + 1$ at each root of $x^4 = 1$ and the identity at $\infty$, where the four values $y \approx e^{\pi i (2k + 1)/4} x$ do not meet. The product of the four shifts is $j \mapsto j + 4$, the identity. So $R = 4 \cdot 3 = 12$ and $g = 1 + 4(0 - 1) + 6 = 3$.
:::

::: solution exr:brc-lean-klein
Both sides are $4$, and `norm_num` evaluates them.

```lean
import Mathlib.Tactic.NormNum

example : (2 * 3 - 2 : ℤ) = 168 * (-2) + 84 * 1 + 56 * 2 + 24 * 6 := by
  norm_num
```
:::
