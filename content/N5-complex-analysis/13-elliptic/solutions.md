---
title: Solutions
---

## Check yourself

::: answer chk:ell-lattices
(a) No. The equation $a(1 + i) + b(1 - i) = 1$ needs $a + b = 1$ and $a - b = 0$, so $a = b = \frac12$, and $1$ is not in the first set. The first set is the lattice of the $m + ni$ with $m + n$ even, of index $2$ in $\mathbb{Z} + \mathbb{Z} i$. (b) $A = |\operatorname{Im}(2 (1 + 3i))| = 6$ and $h = 6/\sqrt{10} \approx 1.897$. (c) Subtract $2 - 3i$: the point is $\frac12 + \frac23 i$.
:::

::: answer chk:ell-liouville
(a) Three solutions, counted with multiplicity, by @thm:ell-zeros-poles applied to $f - 5$. (b) By @thm:ell-abel the sum of the zeros is congruent to $3b$. (c) No. The residues in $P_a$ would add up to $1 \ne 0$, against @thm:ell-residue-sum.
:::

::: answer chk:ell-wp
(a) $\wp'(z) = -2 z^{-3} + 6 G_4 z + 20 G_6 z^3 + O(z^5)$. (b) As $\omega$ runs over $\Lambda$, so does $i\omega$. With $(iz - i\omega)^{-2} = -(z - \omega)^{-2}$ and $(i\omega)^{-2} = -\omega^{-2}$, every term of @eq:ell-wp changes sign, so $\wp(iz) = -\wp(z)$. Also $G_6(\Lambda) = G_6(i\Lambda) = i^{-6} G_6(\Lambda) = -G_6(\Lambda)$, so $G_6 = 0$. Finally $i \cdot \frac{1 + i}{2} = \frac{1 + i}{2} - 1$, so $e_2 = \wp(\frac{1 + i}{2}) = -e_2$ and $e_2 = 0$.
:::

::: answer chk:ell-differential-equation
(a) Expanding $4(x - e_1) x (x + e_1) = 4x^3 - 4 e_1^2 x$ gives $g_2 = 4 e_1^2$ and $g_3 = 0$. (b) $g_2 \approx 4 \cdot 6.8752^2 \approx 189.07$. (c) By @eq:ell-wp-second, $\wp''(\frac12) = 6 e_1^2 - \frac{g_2}{2} = 4 e_1^2 \approx 189.07$.
:::

::: answer chk:ell-curves
(a) Here $g_2 = 4$ and $g_3 = -4$, so $g_2^3 - 27 g_3^2 = 64 - 432 = -368 \ne 0$. (b) The line through $P$ and $Q$ is $y = 2$, so $m = 0$, and the third point has $x = 0 - 0 - 1 = -1$. So $R = (-1, 2)$, which lies on the curve, and $P + Q = (-1, -2)$. (c) $P + P = O$ means $P = -P$, so $y = 0$ and $x^3 - x + 1 = 0$. This cubic has one real root, so the answer is the one point $(x_0, 0)$ with $x_0 \approx -1.3247$.
:::

::: answer chk:ell-integrals
(a) $a_1 = 1.5$, $b_1 = \sqrt2 \approx 1.414214$, $a_2 \approx 1.457107$, $b_2 \approx 1.456475$, so $M(2, 1) \approx 1.457$. (b) $k = \sin 30^\circ = \frac12$, and $T/T_0 = \frac{2}{\pi} K(\frac12) \approx 1.0732$. (c) Substituting $t = cs$ gives $J(ca, cb) = J(a, b)/c$, so $\frac{\pi}{2 M(ca, cb)} = \frac{\pi}{2c M(a, b)}$. The recursion @eq:ell-agm also scales by $c$ at every step.
:::

::: answer chk:ell-modular
(a) $|\tau|^2 = \frac12 < 1$, so apply $S$: $-1/\tau = -\frac{2}{1 + i} = -1 + i$. Then $T$ gives $i \in F$, and $j(\frac{1 + i}{2}) = j(i) = 1728$. (b) $\tau = (\tau + 1) - 1$ and $\tau + 1$ are integer combinations of $1$ and $\tau$, and the reverse holds. (c) $T^{-5}$ gives $3i \in F$.
:::

## Exercises

::: solution exr:ell-periods-orders
(a) $\wp^2$ has a pole of order $4$ at $0$ and no other pole, so its order is $4$. (b) $\wp'^2$ has order $6$, with a pole of order $6$ at $0$. (c) $\wp(2z)$ has poles where $2z \in \Lambda$: at $0$, $\frac{\omega_1}{2}$, $\frac{\omega_2}{2}$ and $\frac{\omega_1 + \omega_2}{2}$. Near each of them it is $\frac{1}{4(z - u)^2}$ plus a holomorphic function, so the order is $4 \cdot 2 = 8$. (d) $\wp - e_1$ has a double zero at $\frac{\omega_1}{2}$ (@prop:ell-distinct-roots) and no other zero, so $\frac{1}{\wp - e_1}$ has one double pole, at $\frac{\omega_1}{2}$, and order $2$. (e) Double poles at $0$ and at $\frac{\omega_1}{2}$, so the order is $4$.
:::

::: solution exr:ell-laurent
By @eq:ell-wp-laurent with $3 G_4 = g_2/20 \approx 9.4536$ and $5 G_6 = 0$,
$$ \wp(z) = z^{-2} + 9.4536 \, z^2 + 0 \cdot z^4 + O(z^6) . $$
So $\wp(0.1) \approx 100 + 0.094536 = 100.094536$. The next term is $7 G_8 z^6 = 3 G_4^2 z^6 \approx 3 \cdot 3.1512^2 \cdot 10^{-6} \approx 3.0 \cdot 10^{-5}$, which gives $100.094566$. The program of @alg:ell-wp with $n = 400$ gives $100.0945661$ with the error bound $1.5 \cdot 10^{-6}$.
:::

::: solution exr:ell-real-cubics
(a) $g_2 = 4$, $g_3 = 0$, and $g_2^3 - 27 g_3^2 = 64$. It is an elliptic curve with the roots $-1, 0, 1$: its real points are an oval over $[-1, 0]$ and a branch over $[1, \infty)$, as in @fig:ell-cubic. (b) $g_2 = 0$, $g_3 = 4$, and the discriminant is $-432 \ne 0$. It is an elliptic curve with one real root $x = 1$, and its real points form one branch over $[1, \infty)$. (c) The discriminant is $0$, so it is not an elliptic curve. Both partial derivatives $2y$ and $-12 x^2$ vanish at $(0, 0)$, the singular point, a cusp. For $t \ne 0$, $4 t^{-6} = (-2 t^{-3})^2$, so the point lies on the curve. Conversely, at a point $(x, y) \ne (0, 0)$ of the curve $x \ne 0$ and $y \ne 0$. Then $t = -2x/y$ gives $t^{-2} = \frac{y^2}{4x^2} = x$ and $-2 t^{-3} = \frac{y^3}{4x^3} = y$, and this $t$ is the only choice.
:::

::: solution exr:ell-half-period-shift
The left side is elliptic of order $2$, with a double pole at $-\frac{\omega_1}{2} \equiv \frac{\omega_1}{2}$. At $z = 0$ it vanishes together with its derivative $\wp'(\frac{\omega_1}{2}) = 0$, so it has a double zero at $0$ and no other zero. The right side has a double zero at $0$, where $\wp$ has its pole, and a double pole at the double zero $\frac{\omega_1}{2}$ of $\wp - e_1$. So the quotient of the two sides is elliptic without zeros or poles, and constant by @thm:ell-liouville-constant. At $z = \frac{\omega_2}{2}$ the left side is $e_2 - e_1$ and the right side is $\frac{(e_1 - e_2)(e_1 - e_3)}{e_3 - e_1} = e_2 - e_1$. So the constant is $1$.
:::

::: solution exr:ell-duplication
Write $D = \wp'^2 = 4\wp^3 - g_2 \wp - g_3$ and $\wp'' = 6\wp^2 - \frac{g_2}{2}$. Then @eq:ell-duplication gives
$$ \wp(2z) = \frac{\frac14 (6\wp^2 - \frac12 g_2)^2 - 2\wp D}{D} = \frac{9\wp^4 - \frac32 g_2 \wp^2 + \frac{1}{16} g_2^2 - 8\wp^4 + 2 g_2 \wp^2 + 2 g_3 \wp}{D} , $$
which is the stated formula. The right side has a double pole at $0$, where it behaves like $\wp/4$, and a double pole at each half period, where $D$ has a double zero. So its order is $2 + 3 \cdot 2 = 8$, as in @exr:ell-periods-orders.
:::

::: solution exr:ell-agm-quadratic
The first equality in @eq:ell-agm-quadratic is $\frac{a + b}{2} - \sqrt{ab} = \frac12 (\sqrt a - \sqrt b)^2$. The second is $(\sqrt a - \sqrt b)(\sqrt a + \sqrt b) = a - b$. Since $b_n \ge b$, $(\sqrt{a_n} + \sqrt{b_n})^2 \ge 4b$, which gives the bound. With $b = 1$ and $d_n = a_n - b_n$, the numbers $\epsilon_n = d_n/8$ satisfy $\epsilon_{n+1} \le \epsilon_n^2$. So $\epsilon_n \le \epsilon_0^{2^n}$ with $\epsilon_0 = \frac{\sqrt2 - 1}{8} \approx 0.0518 \approx 10^{-1.286}$. Since $M$ lies in $[b_n, a_n]$, the error of $a_n$ is at most $d_n \le 8 \cdot 10^{-1.286 \cdot 2^n}$. For $n = 7$ this is below $10^{-160}$, so $7$ steps give $100$ digits, if the computation keeps enough digits.
:::

::: solution exr:ell-pendulum-90
With $a_0 = 1$, $b_0 = 0.7071068$: $a_1 = 0.8535534$, $b_1 = 0.8408964$; $a_2 = 0.8472249$, $b_2 = 0.8472013$; $a_3 = 0.8472131$, $b_3 = 0.8472131$. So $M(1, \frac{1}{\sqrt2}) = 0.847213$, and @eq:ell-k-agm gives $K(\frac{1}{\sqrt 2}) = \frac{\pi}{2 \cdot 0.847213} = 1.854075$. The ratio is $T/T_0 = \frac{2}{\pi} K = \frac{1}{M} = 1.180341$, as in @fig:ell-pendulum. For $L = 1$ m, $\sqrt{L/g} = 0.319275$ s, so $T_0 = 2.0061$ s and $T = 4 \cdot 0.319275 \cdot 1.854075 = 2.3678$ s.
:::

::: solution exr:ell-g8
Write $\wp = z^{-2} + \sum_{n \ge 1} c_n z^{2n}$ with $c_n = (2n + 1) G_{2n+2}$. Up to $z^4$,
$$ \wp'' = 6 z^{-4} + 2 c_1 + 12 c_2 z^2 + 30 c_3 z^4 , \qquad \wp^2 = z^{-4} + 2 c_1 + 2 c_2 z^2 + (2 c_3 + c_1^2) z^4 . $$
The coefficients of $z^4$ in @eq:ell-wp-second give $30 c_3 = 12 c_3 + 6 c_1^2$, so $c_3 = \frac13 c_1^2$. That is $7 G_8 = 3 G_4^2$, or $G_8 = \frac37 G_4^2$. In general the coefficient of $z^{2n - 2}$ for $n \ge 3$ gives
$$ (2n(2n - 1) - 12) \, c_n = 6 \sum_{i + j = n - 1, \ i, j \ge 1} c_i c_j . $$
The factor on the left is positive, and the right side contains only $c_i$ with $i \le n - 2$. By induction every $c_n$ is a polynomial in $c_1 = 3G_4$ and $c_2 = 5G_6$ with rational coefficients.
:::

::: solution exr:ell-j-real
(a) $G_k(\bar\Lambda) = \sum \bar\omega^{-k} = \overline{G_k(\Lambda)}$, and $g_2$, $g_3$ are real multiples of $G_4$, $G_6$. (b) For $\tau = iy$, $\bar\tau = -\tau$. For $\tau = \pm \frac12 + iy$, $\bar\tau = \pm 1 - \tau$. In both cases $\bar\tau \in \Lambda_\tau$, so $\bar\Lambda_\tau = \mathbb{Z} + \mathbb{Z}\bar\tau = \Lambda_\tau$. For $|\tau| = 1$, $\bar\tau = \tau^{-1}$, and $\bar\Lambda_\tau = \mathbb{Z} + \mathbb{Z}\tau^{-1} = \tau^{-1}(\mathbb{Z}\tau + \mathbb{Z}) = \tau^{-1} \Lambda_\tau$. (c) By (a), $j(\bar\Lambda) = \overline{j(\Lambda)}$. By (b) and the scaling invariance of $j$, $j(\bar\Lambda_\tau) = j(\Lambda_\tau)$ in all these cases. So $j(\tau)$ is real.
:::

::: solution exr:ell-legendre
(a) The term is $\frac{z^2}{\omega^2 (z - \omega)}$, of modulus at most $\frac{2|z|^2}{|\omega|^3}$ for $|\omega| \ge 2|z|$. By @prop:ell-lattice-sum with $s = 3$ the series converges locally uniformly on $\mathbb{C} \setminus \Lambda$, and by @thm:cif-weierstrass we may differentiate term by term: $\zeta'(z) = -z^{-2} - \sum (\frac{1}{(z - \omega)^2} - \frac{1}{\omega^2}) = -\wp(z)$. (b) The derivative of $\zeta(z + \omega_k) - \zeta(z)$ is $-\wp(z + \omega_k) + \wp(z) = 0$, and $\mathbb{C} \setminus \Lambda$ is connected. (c) Take the parallelogram with the corners $a$, $a + \omega_1$, $a + \omega_1 + \omega_2$, $a + \omega_2$, with one lattice point inside and none on the boundary. The function $\zeta$ has a simple pole with residue $1$ at each lattice point, so the integral is $2\pi i$. Pairing opposite sides as in @lem:ell-opposite-sides gives
$$ \int_a^{a + \omega_1} (\zeta(z) - \zeta(z + \omega_2)) \, dz + \int_a^{a + \omega_2} (\zeta(z + \omega_1) - \zeta(z)) \, dz = -\eta_2 \omega_1 + \eta_1 \omega_2 . $$
(d) If $F$ were elliptic with $F' = \wp$, then $\zeta + F$ would be constant. Then $\zeta$ would be elliptic and $\eta_1 = \eta_2 = 0$, against (c).
:::

::: solution exr:ell-period-group
A bounded set contains finitely many points of $G$. Otherwise these points have a limit point, and the differences of nearby points are elements of $G \setminus \{ 0 \}$ arbitrarily close to $0$, so $G$ is not discrete at $0$. So the least moduli in the hint exist. If $t\omega_1 \in G$ with $t \notin \mathbb{Z}$, then $(t - \lfloor t \rfloor)\omega_1$ is an element of smaller modulus. So $G \cap \mathbb{R}\omega_1 = \mathbb{Z}\omega_1$, and if $G \subseteq \mathbb{R}\omega_1$ we are done.

Otherwise take $\omega_2$ as in the hint and $g \in G$. Write $g = x\omega_1 + y\omega_2$ with $x, y$ real, and let $g' = s\omega_1 + t\omega_2$ with $s = x - \lfloor x \rfloor$ and $t = y - \lfloor y \rfloor$. Then $g' \in G$. Suppose $t > 0$. If $s + t \le 1$, then $|g'| < s|\omega_1| + t|\omega_2| \le (s + t)|\omega_2| \le |\omega_2|$. The first inequality is strict since $\omega_1$ and $\omega_2$ point in different directions, and $s > 0$; if $s = 0$, then $|g'| = t|\omega_2| < |\omega_2|$. This contradicts the choice of $\omega_2$, since $g' \notin \mathbb{R}\omega_1$. If $s + t > 1$, the same argument applies to $\omega_1 + \omega_2 - g'$. So $t = 0$, then $g' \in \mathbb{Z}\omega_1$ and $s = 0$, and $g \in \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$.
:::

::: solution exr:ell-rectangle
Since $\bar\Lambda = \Lambda$, $\wp(\bar z) = \overline{\wp(z)}$. With evenness and periodicity, $\wp$ is real on the lines $\operatorname{Re} z \in \frac{\omega_1}{2}\mathbb{Z}$ and $\operatorname{Im} z \in \frac{|\omega_2|}{2}\mathbb{Z}$. For example $\overline{\wp(\frac{\omega_1}{2} + it)} = \wp(\frac{\omega_1}{2} - it) = \wp(-\frac{\omega_1}{2} + it) = \wp(\frac{\omega_1}{2} + it)$. The four open rectangles $R$, $-R$, $\bar R$, $-\bar R$ lie in the open parallelogram with the corners $\pm\frac{\omega_1}{2} \pm \frac{\omega_2}{2}$, where no two points are congruent.

If $\wp(z) = x$ were real for some $z \in R$, then $z, -z, \bar z, -\bar z$ would be four zeros of the order $2$ function $\wp - x$, which is impossible. So $\wp(R)$ is a connected set without real points, and lies in one half plane. For $z = \epsilon e^{i\theta}$ with $0 < \theta < \frac{\pi}{2}$ and small $\epsilon$, $\wp(z) = \epsilon^{-2} e^{-2i\theta} + O(\epsilon^2)$ has negative imaginary part, so $\wp(R)$ lies in the lower half plane, and $\wp(\bar R)$ and $\wp(-\bar R)$ in the upper one.

Let $\operatorname{Im} w < 0$. Then $\wp - w$ has exactly two zeros $z_0$ and $-z_0$ in a fundamental parallelogram, and they do not lie on the lines where $\wp$ is real. So they lie in $R \cup (-R)$, and exactly one of them lies in $R$. Hence $\wp$ maps $R$ one to one onto the lower half plane. The inverse map takes the half plane onto a rectangle, as the Schwarz-Christoffel map of @alg:conf-schwarz-christoffel does, with the four corners going to $\infty, e_1, e_2, e_3$.
:::

::: solution exr:ell-group-law
(a) Let $w \equiv z$ with $z$ not a half period, so $\wp'(z) \ne 0$. The tangent at $\Phi(z)$ has slope $m = \frac{12 \wp(z)^2 - g_2}{2\wp'(z)} = \frac{\wp''(z)}{\wp'(z)}$. Then $f(u) = \wp'(u) - m\wp(u) - b$ has $f(z) = 0$ and $f'(z) = \wp''(z) - m\wp'(z) = 0$, a double zero at $z$. By @thm:ell-abel its third zero is $-2z$, so the tangent meets the curve again at $\Phi(-2z)$, and $\Phi(z) + \Phi(z) = \Phi(2z)$. If $z$ is a half period, the tangent is vertical, $\Phi(z) + \Phi(z) = O = \Phi(2z)$. If $w \equiv -z$, then $\Phi(w)$ is the reflection of $\Phi(z)$, and the sum is $O = \Phi(0)$. If $w \equiv 0$, then $\Phi(z) + O = \Phi(z)$, since the vertical line through $\Phi(z)$ meets the curve again in its reflection.

(b) By (a) and @thm:ell-addition, $P + Q = \Phi(\Phi^{-1}(P) + \Phi^{-1}(Q))$ for all $P, Q \in E$, with the bijection $\Phi$ of @prop:ell-torus-curve. So the sum on $E$ is the group law of $\mathbb{C}/\Lambda$ carried over by $\Phi$. It is associative and commutative, $O$ is neutral, and $(x, -y)$ is the negative of $(x, y)$.

(c) Use $x_3 = \frac{m^2}{4} - x_1 - x_2$, and the line for $y$. For $P + P$: $m = \frac{12 \cdot 0 - 4}{2 \cdot 2} = -1$, so $x = \frac14$, and the line $y = 2 - x$ gives $y = \frac74$. So $P + P = (\frac14, -\frac74)$. Adding $Q$: $m = \frac{2 + 7/4}{1 - 1/4} = 5$, $x = \frac{25}{4} - \frac14 - 1 = 5$, and the line gives $y = 22$, so $(P + P) + Q = (5, -22)$. On the other side, $P + Q = (-1, -2)$ by @chk:ell-curves. Adding $P$: $m = \frac{2 + 2}{0 + 1} = 4$, $x = 4 - 0 + 1 = 5$, the line $y = 4x + 2$ gives $y = 22$, and $P + (P + Q) = (5, -22)$. Indeed $4 \cdot 125 - 20 + 4 = 484 = 22^2$.
:::

::: solution exr:ell-lemniscate
(a) and (b). Start with the square lattice $\Lambda_i$. By @chk:ell-differential-equation and @eq:ell-half-period, its invariants are $g_2 = 4 e_1^2$, $g_3 = 0$ with $e_1 = \varpi^2$, where $\varpi = \pi/M(\sqrt2, 1)$ as in @sec:ell-integrals. By @eq:ell-scaling the lattice $\Lambda = \varpi \Lambda_i = \mathbb{Z}\varpi + \mathbb{Z} i\varpi$ has $g_2 = 4$, $g_3 = 0$, and $e_1 = 1$, $e_2 = 0$, $e_3 = -1$. It is rectangular with $\omega_1 = \varpi$. Now substitute $t = s^{-1/2}$ in the arc length:
$$ \int_0^r \frac{dt}{\sqrt{1 - t^4}} = \int_{1/r^2}^{\infty} \frac{ds}{2\sqrt{s^3 - s}} = \int_{1/r^2}^{\infty} \frac{ds}{\sqrt{4 s^3 - 4 s}} . $$
By @eq:ell-inversion the right side is $u$ exactly when $\wp(u) = 1/r^2$, for $0 < u \le \frac{\varpi}{2}$. So $\operatorname{sl}(u)^2 = 1/\wp(u)$. At $r = 1$ this also gives $\frac{\varpi}{2} = \int_0^1 \frac{dt}{\sqrt{1 - t^4}}$, the half period.

(c) Let $q = \wp(\frac{\varpi}{4})$. By @exr:ell-duplication with $g_2 = 4$ and $g_3 = 0$, $1 = e_1 = \wp(\frac{\varpi}{2}) = \frac{(q^2 + 1)^2}{4q(q^2 - 1)}$. So $q^4 - 4q^3 + 2q^2 + 4q + 1 = (q^2 - 2q - 1)^2 = 0$, and $q = 1 \pm \sqrt2$. Since $\wp > e_1 = 1$ on $(0, \frac{\varpi}{2})$, $q = 1 + \sqrt 2$ and $\operatorname{sl}(\frac{\varpi}{4})^2 = \frac{1}{1 + \sqrt2} = \sqrt2 - 1$. The number $\sqrt{\sqrt2 - 1}$ is built from $1$ by square roots, so it can be constructed with ruler and compass. Abel proved that the lemniscate can be divided into $n$ equal arcs with ruler and compass for the same $n$ as the circle [@abel1827b].
:::

::: solution exr:ell-wp-compute
The program gives, at $z = 0.3 + 0.2i$ and $n = 200$, $\wp(z) \approx 2.962327 - 6.241745 i$ with the bound $9.6 \cdot 10^{-5}$, $\wp'(z) \approx 10.58319 + 47.06282 i$ with the bound $7.1 \cdot 10^{-4}$, $g_2 \approx 104.8414 + 17.9890 i$ and $g_3 \approx 399.1063 - 79.6318 i$. The residual $|\wp'^2 - 4\wp^3 + g_2\wp + g_3|$ is $0.024$, $0.0061$, $0.0015$ and $0.00039$ for $n = 25, 50, 100, 200$. It falls by a factor $4$ when $n$ doubles, like $n^{-2}$, which is the rate of the error bounds. At the half periods $\frac12$, $\frac{1.4 + 1.1i}{2}$ and $\frac{0.4 + 1.1i}{2}$ the values $|\wp'|$ for $n = 200$ are $2.0 \cdot 10^{-5}$, $3.6 \cdot 10^{-5}$ and $2.3 \cdot 10^{-5}$, well inside the bounds $1.0 \cdot 10^{-3}$, $1.8 \cdot 10^{-3}$ and $1.2 \cdot 10^{-3}$.
:::

::: solution exr:ell-lean
Evenness is `PeriodPair.weierstrassP_neg`. For the half period, $\wp'$ is odd and has the period $\omega_1$, so $\wp'(\frac{\omega_1}{2}) = \wp'(-\frac{\omega_1}{2} + \omega_1) = \wp'(-\frac{\omega_1}{2}) = -\wp'(\frac{\omega_1}{2})$. The proof below was checked with Mathlib.

```lean
import Mathlib.Analysis.SpecialFunctions.Elliptic.Weierstrass

open PeriodPair

example (L : PeriodPair) (z : ℂ) : L.weierstrassP (-z) = L.weierstrassP z :=
  L.weierstrassP_neg z

example (L : PeriodPair) : L.derivWeierstrassP (L.ω₁ / 2) = 0 := by
  have h1 := L.derivWeierstrassP_neg (L.ω₁ / 2)
  have h2 := L.derivWeierstrassP_add_coe (-(L.ω₁ / 2)) ⟨L.ω₁, L.ω₁_mem_lattice⟩
  have h3 : -(L.ω₁ / 2) + ((⟨L.ω₁, L.ω₁_mem_lattice⟩ : L.lattice) : ℂ) = L.ω₁ / 2 := by
    show -(L.ω₁ / 2) + L.ω₁ = L.ω₁ / 2
    ring
  rw [h3, h1] at h2
  linear_combination h2 / 2
```
:::
