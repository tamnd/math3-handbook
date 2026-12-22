---
title: Exercises
---

::: exercise exr:ell-periods-orders {level=1}
Find the order of each elliptic function for $\Lambda$: (a) $\wp^2$; (b) $\wp'^2$; (c) $\wp(2z)$; (d) $\frac{1}{\wp - e_1}$; (e) $\wp(z) + \wp(z + \frac{\omega_1}{2})$. In each case give the poles in a fundamental parallelogram.
:::

::: exercise exr:ell-laurent {level=1}
For the square lattice $\mathbb{Z} + \mathbb{Z} i$, use $g_2 = 4 e_1^2 \approx 189.07$ from @chk:ell-differential-equation and $G_6 = 0$ to write the Laurent series of $\wp$ at $0$ up to the term with $z^4$. Estimate $\wp(0.1)$, and bound the next term with @exr:ell-g8.
:::

::: exercise exr:ell-real-cubics {level=1}
For each cubic compute $g_2^3 - 27 g_3^2$, say whether it defines an elliptic curve, and sketch its real points: (a) $y^2 = 4x^3 - 4x$; (b) $y^2 = 4x^3 - 4$; (c) $y^2 = 4x^3$. For (c), find the singular point and show that $t \mapsto (t^{-2}, -2t^{-3})$ maps $\mathbb{C} \setminus \{ 0 \}$ onto the other points of the curve.
:::

::: exercise exr:ell-half-period-shift {level=2}
Show that
$$ \wp \left( z + \frac{\omega_1}{2} \right) - e_1 = \frac{(e_1 - e_2)(e_1 - e_3)}{\wp(z) - e_1} . $$
Compare the zeros and poles of the two sides, and evaluate at $z = \frac{\omega_2}{2}$.
:::

::: exercise exr:ell-duplication {level=2}
Use @eq:ell-duplication and @eq:ell-wp-second to show
$$ \wp(2z) = \frac{\wp^4 + \frac12 g_2 \wp^2 + 2 g_3 \wp + \frac{1}{16} g_2^2}{4 \wp^3 - g_2 \wp - g_3} , \qquad \wp = \wp(z) . $$
Check the order of both sides with @exr:ell-periods-orders.
:::

::: exercise exr:ell-agm-quadratic {level=2}
Prove @eq:ell-agm-quadratic. For $a = \sqrt 2$ and $b = 1$, show $a_n - b_n \le 8 \, (\frac{\sqrt2 - 1}{8})^{2^n}$, and find how many steps give $M(\sqrt 2, 1)$ to $100$ digits.
:::

::: exercise exr:ell-pendulum-90 {level=2}
A pendulum swings to $\theta_0 = 90^\circ$. Compute $M(1, \frac{1}{\sqrt 2})$ to six digits by hand with @eq:ell-agm, and then $K(\frac{1}{\sqrt 2})$ and the ratio $T/T_0$. Give $T$ and $T_0$ for $L = 1$ m and $g = 9.81$ m/s².
:::

::: exercise exr:ell-g8 {level=2}
Compare the coefficients of $z^4$ on both sides of @eq:ell-wp-second, and show $G_8 = \frac37 G_4^2$. Explain why every $G_{2k}$ with $k \ge 4$ is a polynomial in $G_4$ and $G_6$ with rational coefficients.
:::

::: exercise exr:ell-j-real {level=2}
(a) Show that $g_2(\bar\Lambda) = \overline{g_2(\Lambda)}$ and $g_3(\bar\Lambda) = \overline{g_3(\Lambda)}$, where $\bar\Lambda$ is the set of conjugates. (b) Show that $\bar\Lambda_\tau = \Lambda_\tau$ for $\tau$ on the imaginary axis and for $\operatorname{Re} \tau = \pm \frac12$, and that $\bar\Lambda_\tau = \tau^{-1} \Lambda_\tau$ for $|\tau| = 1$. (c) Deduce that $j$ is real on the boundary of $F$ and on the imaginary axis.
:::

::: exercise exr:ell-legendre {level=3}
Let $\zeta(z) = \frac1z + \sum_{\omega \ne 0} \left( \frac{1}{z - \omega} + \frac{1}{\omega} + \frac{z}{\omega^2} \right)$, the *Weierstrass zeta function*. (a) Show that the series converges locally uniformly on $\mathbb{C} \setminus \Lambda$ and that $\zeta' = -\wp$. (b) Show that $\zeta(z + \omega_k) - \zeta(z)$ is a constant $\eta_k$ for $k = 1, 2$. (c) With $\operatorname{Im}(\omega_2/\omega_1) > 0$, integrate $\zeta$ around a parallelogram as in @fig:ell-parallelogram-contour, and prove Legendre's relation $\eta_1 \omega_2 - \eta_2 \omega_1 = 2\pi i$. (d) Deduce that $\wp$ has no elliptic primitive.
:::

::: exercise exr:ell-period-group {level=3}
Let $G$ be a discrete subgroup of $\mathbb{C}$. Prove that $G$ is $\{ 0 \}$, a group $\mathbb{Z} \omega$ with $\omega \ne 0$, or a lattice. (Take $\omega_1 \in G \setminus \{ 0 \}$ of least modulus. If $G \not\subseteq \mathbb{R}\omega_1$, take $\omega_2 \in G \setminus \mathbb{R}\omega_1$ of least modulus, and show that a point of $G$ in the parallelogram spanned by $\omega_1$ and $\omega_2$ is a vertex.)
:::

::: exercise exr:ell-rectangle {level=3}
Let $\omega_1 > 0$ and $\omega_2 \in i\mathbb{R}$ with $\operatorname{Im} \omega_2 > 0$, and let $R$ be the open rectangle with the corners $0$, $\frac{\omega_1}{2}$, $\frac{\omega_1 + \omega_2}{2}$, $\frac{\omega_2}{2}$. Show that $\wp$ maps $R$ one to one onto the lower half plane. Use $\wp(\bar z) = \overline{\wp(z)}$, $\wp(-z) = \wp(z)$ and the order of $\wp$. Compare with the map of a rectangle onto a half plane in @alg:conf-schwarz-christoffel.
:::

::: exercise exr:ell-group-law {level=4 source=mckeanmoll1997}
(a) Prove @eq:ell-group-law in the cases that @thm:ell-addition leaves out: $w \equiv z$ with the tangent line, $w \equiv -z$ with the vertical line, and $w \equiv 0$. (b) Deduce that the chord construction makes $E$ an abelian group. (c) On $y^2 = 4x^3 - 4x + 4$ let $P = (0, 2)$ and $Q = (1, 2)$. Compute $(P + P) + Q$ and $P + (P + Q)$ from the formulas of the chord construction, and check that they agree.
:::

::: exercise exr:ell-lemniscate {level=4 source=abel1827b}
The arc of the lemniscate $(x^2 + y^2)^2 = x^2 - y^2$ from the origin to a point at distance $r$ from the origin has length $u = \int_0^r \frac{dt}{\sqrt{1 - t^4}}$. Write $r = \operatorname{sl}(u)$ for the inverse function on $[0, \frac{\varpi}{2}]$, with $\varpi$ from @exr:conf-lemniscate. (a) Substitute $t = s^{-1/2}$ and show $\operatorname{sl}(u)^2 = 1/\wp(u)$, where $\wp$ has $g_2 = 4$ and $g_3 = 0$. (b) Show that the lattice of this $\wp$ is $\mathbb{Z}\varpi + \mathbb{Z} i\varpi$ and that $\varpi = \pi / M(\sqrt2, 1)$. (c) Use @exr:ell-duplication to show $\operatorname{sl}(\frac{\varpi}{4})^2 = \sqrt 2 - 1$. So the point that halves the arc of the first quarter can be constructed with ruler and compass.
:::

::: exercise exr:ell-wp-compute {level=2 compute=true}
Run the program of @alg:ell-wp for $\omega_1 = 1$, $\omega_2 = 0.4 + 1.1i$ and $z = 0.3 + 0.2i$ with $n = 25, 50, 100, 200$. Compute $g_2$ and $g_3$ with the same cut-off, and print $|\wp'^2 - 4\wp^3 + g_2\wp + g_3|$. How fast does it fall with $n$? Check that $\wp'$ nearly vanishes at the three half periods.
:::

::: exercise exr:ell-lean {level=2 lean=true}
In Mathlib a lattice is given by a `PeriodPair` `L`, and `L.weierstrassP` and `L.derivWeierstrassP` are $\wp$ and $\wp'$. Prove that $\wp$ is even, and that $\wp'(\frac{\omega_1}{2}) = 0$, as in the proof of @prop:ell-distinct-roots. Use `PeriodPair.weierstrassP_neg`, `PeriodPair.derivWeierstrassP_neg` and `PeriodPair.derivWeierstrassP_add_coe`.
:::

::: lean exr:ell-lean
:::
