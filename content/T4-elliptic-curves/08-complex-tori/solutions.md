---
title: Solutions
---

## Check yourself

::: answer chk:ctor-recall
1. $\Phi(z)$ has $Y = \wp'(z) = 0$ exactly at the three half periods $\omega_1/2$, $\omega_2/2$ and $(\omega_1 + \omega_2)/2$, by @prop:ell-distinct-roots. 2. The sum $z_1 + z_2 + z_3$ lies in $\Lambda$, so $z_3 = -2z$. The line meets the curve twice at $\Phi(z)$, so it is the tangent there. 3. Here $a = -1$ and $b = 0$, so $\Delta = -16(4a^3 + 27b^2) = -16 \cdot (-4) = 64$. With $X = x$ and $Y = 2y$ we get $Y^2 = 4X^3 - 4X$, so $g_2 = 4$, $g_3 = 0$ and $g_2^3 - 27g_3^2 = 64$.
:::

::: answer chk:ctor-uniformization
1. With $a_6 = -2$ and the other $a_i = 0$ we get $b_2 = b_4 = 0$ and $b_6 = -8$. So $c_4 = 0$ and $c_6 = -216b_6 = 1728$. Then $g_2 = 0$, $g_3 = 1728/216 = 8$, $\Delta = -27 \cdot 64 = -1728$ and $j = 0$. 2. Both curves have $j = 0$, so their lattices are homothetic by @prop:ctor-homothetic-iso. The change $x = u^2x'$, $y = u^3y'$ takes $y^2 = x^3 + 1$ to $y'^2 = x'^3 + u^{-6}$, so we need $u^6 = -\tfrac12$, for instance $u = i \cdot 2^{-1/6}$. The curves are isomorphic over $\mathbb{Q}(i, 2^{1/6})$, and not over $\mathbb{R}$, where $u^6 < 0$ has no solution. 3. By @eq:ell-scaling, $g_2(\Lambda') = (2i)^{-4}g_2(\Lambda) = g_2(\Lambda)/16$ and $g_3(\Lambda') = (2i)^{-6}g_3(\Lambda) = -g_3(\Lambda)/64$.
:::

::: answer chk:ctor-torsion
1. $E[5]$ has $25$ points, and all but $O$ have order exactly 5. So there are $24$. 2. A rational point $T$ of order 2 is fixed by every $\sigma$, so every $\rho_2(\sigma)$ fixes the nonzero vector of $T$. An element of order 3 in $\mathrm{GL}_2(\mathbb{Z}/2\mathbb{Z})$ permutes the three nonzero vectors cyclically and fixes none, so it is not in the image. 3. The three points $(e_i, -\tfrac12)$ are real, so conjugation fixes each of them, and $\rho_2$ of it is the identity matrix.
:::

::: answer chk:ctor-periods
1. Here $a_1 = 0$ and $a_3 = 1$, so $\omega = dx/(2y + 1)$. Since $b_2 = 0$, the coordinates of @eq:ctor-37a are $X = x$ and $Y = 2y + 1$, and $\omega = dX/Y$. 2. Both pieces give $\omega_1$, so the oval contributes $3.1$ too, and $\Omega_E = 6.2$. 3. The roots are $1, 0, -1$, so $\sqrt{e_1 - e_3} = \sqrt2$ and $\sqrt{e_1 - e_2} = 1$. Three AGM steps give $M = 1.19814023\ldots$, so $\omega_1 = \pi/M = 2.62205755\ldots$ and $\Omega_E = 2\omega_1 = 5.24411510\ldots$, since $\Delta = 64 > 0$.
:::

::: answer chk:ctor-real
1. $y^2 = x^3 - x$ has $\Delta = 64$ and $y^2 + y = x^3 - x$ has $\Delta = 37$, so both are rectangular. $y^2 = x^3 - 2$ has $\Delta = -1728$, so it is rhombic. 2. They are $\omega_1/2$, on the branch $E^0(\mathbb{R})$ with $X = e_1$, and $\omega_2/2$ and $(\omega_1 + \omega_2)/2$, on the oval with $X = e_3$ and $X = e_2$. 3. By @thm:ctor-real-components, $E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z}$, whose only element of order 2 is $\tfrac12$. In terms of the cubic, it has one real root and two complex conjugate roots.
:::

::: answer chk:ctor-maps
1. By @thm:ctor-maps an isomorphism needs $\alpha\Lambda = \Lambda$, and then $|\alpha|^2 = [\Lambda : \alpha\Lambda] = 1$. The $\alpha$ in $\Lambda$ of absolute value 1 are $\pm1$ and $\pm i$, and each satisfies $\alpha\Lambda = \Lambda$. 2. $R_2$ has degree 4, and $R_2 = (x^4 - 2ax^2 - 8bx + a^2)/\big(4(x^3 + ax + b)\big)$, since $\phi_2 = x^4 - 2ax^2 - 8bx + a^2$ and $\psi_2^2 = 4y^2$. 3. If $\alpha\Lambda \subseteq \Lambda$, then $\alpha = \alpha \cdot 1 \in \Lambda$, so $\alpha = a + b\sqrt2\,i$ with $a, b \in \mathbb{Z}$. Conversely such an $\alpha$ has $\alpha \cdot \sqrt2\,i = -2b + a\sqrt2\,i \in \Lambda$. So the answer is every $\alpha \in \mathbb{Z} + \mathbb{Z}\sqrt2\,i$.
:::

::: answer chk:ctor-link-g3
1. $\mathbb{C}/\Lambda$ has genus 1, so $\chi = 2 - 2 \cdot 1 = 0$ by @prop:ggb-genus-chi. 2. Yes. The gradient $(3x^2, 3y^2, -3z^2)$ vanishes only at $0$, so the cubic is nonsingular. At $[1 : 0 : 1]$ the tangent is $x = z$, which meets the curve where $y^3 = 0$, so the point is a rational flex. @thm:glaw-cubic-to-weierstrass then gives a Weierstrass equation over $\mathbb{Q}$.
:::

## Exercises

::: solution exr:ctor-square-two-torsion
The points are $0$, $\tfrac12$, $\tfrac i2$ and $\tfrac{1 + i}2$. Multiplication by $i$ sends $\tfrac12$ to $\tfrac i2$, and $\tfrac i2$ to $-\tfrac12 \equiv \tfrac12$. It sends $\tfrac{1 + i}2$ to $\tfrac{i - 1}2 \equiv \tfrac{1 + i}2$. So $0$ and $\tfrac{1 + i}2$ are fixed, and the other two are swapped.
:::

::: solution exr:ctor-j-1728
For $a = -1$, $b = 0$ we get $c_4 = -48a = 48$, $c_6 = -864b = 0$ and $\Delta = 64$. So $j = 48^3/64 = 110592/64 = 1728$. For $\Lambda = \mathbb{Z} + \mathbb{Z}i$, @eq:ell-scaling gives $g_3(i\Lambda) = i^{-6}g_3(\Lambda) = -g_3(\Lambda)$. Since $i\Lambda = \Lambda$, this says $g_3 = -g_3$, so $g_3 = 0$. Then $g_2 \neq 0$, as $g_2^3 - 27g_3^2 \neq 0$, and $j = 1728g_2^3/g_2^3 = 1728$.
:::

::: solution exr:ctor-order-four
$E[4]$ has $16$ points and $E[2]$ has $4$, so $12$ points have order exactly 4. For $y^2 = x^3 - x$ we have $\Delta = 64 > 0$, so $E(\mathbb{R})[4] \cong \mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ by @thm:ctor-real-components. It has 8 elements, 4 of them of order dividing 2, so 4 real points have order 4. They are the points with $x = 1 \pm \sqrt2$, which satisfy $R_2(x) = 1$ in @exr:ctor-r2, so $2P = (1, 0)$.
:::

::: solution exr:ctor-rhombic-example
An element $m + n(\tfrac12 + i) = (m + \tfrac n2) + ni$ is real when $n = 0$, so $\Lambda \cap \mathbb{R} = \mathbb{Z}$. It is imaginary when $m = -n/2$, so $n = 2k$ and $\Lambda \cap i\mathbb{R} = \mathbb{Z}\,2i$. The basis $1, \tfrac12 + i$ is rhombic as in @lem:ctor-real-lattice with $v = 1$. By @thm:ctor-real-components, $\Delta < 0$.
:::

::: solution exr:ctor-lean-1728
With $g_3 = 0$ the term $27 \cdot 0^2$ vanishes, and $g_2^3 \neq 0$ cancels.

```lean
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.NormNum

example (g₂ : ℂ) (h : g₂ ≠ 0) :
    1728 * g₂ ^ 3 / (g₂ ^ 3 - 27 * 0 ^ 2) = 1728 := by
  have h3 : g₂ ^ 3 ≠ 0 := pow_ne_zero 3 h
  norm_num [h3]
```
:::

::: solution exr:ctor-square-lattice
Here $g_2 = 4$ and $g_3 = 0$, and by @thm:ctor-j-agree exactly one lattice has these invariants. Let $\Lambda_0 = \mathbb{Z} + \mathbb{Z}i$, with $g_3(\Lambda_0) = 0$ by @exr:ctor-j-1728. For $c > 0$, @eq:ell-scaling gives $g_2(c\Lambda_0) = c^{-4}g_2(\Lambda_0)$ and $g_3(c\Lambda_0) = 0$. So $c\Lambda_0$ is the lattice when $c^4 = g_2(\Lambda_0)/4 \approx 47.2682$, that is, $c = \varpi \approx 2.6221$.
:::

::: solution exr:ctor-agm-x3-x
The lattice form is $Y^2 = 4X^3 - 4X$ with roots $1, 0, -1$, and $\Delta = 64 > 0$. Start with $a_0 = \sqrt2 = 1.41421356$ and $b_0 = 1$.

| $n$ | $a_n$ | $b_n$ | $a_n - b_n$ |
| --- | --- | --- | --- |
| 1 | 1.2071067812 | 1.1892071150 | 0.018 |
| 2 | 1.1981569481 | 1.1981235215 | 3.3e-5 |
| 3 | 1.1981402348 | 1.1981402347 | 1.2e-10 |

The mean lies between $b_n$ and $a_n$, so it is right to about 2, 5 and 10 digits after the three steps. Then $\omega_1 = \pi/M = 2.6220575543$ and $\Omega_E = 2\omega_1 = 5.2441151086$.
:::

::: solution exr:ctor-three-torsion-grid
The grid is $\{(a + bi)/3 : 0 \leq a, b \leq 2\}$, and the 8 points other than $0$ have order 3. Each subgroup of order 3 is $\{0, P, -P\}$ and holds 2 of them, so there are $8/2 = 4$ subgroups. They are generated by $\tfrac13$, $\tfrac i3$, $\tfrac{1 + i}3$ and $\tfrac{1 + 2i}3$. For a rectangular real lattice, $E(\mathbb{R})[3] \cong \mathbb{Z}/3\mathbb{Z}$ by @thm:ctor-real-components. So 2 points of order 3 are real, $\psi(\omega_1/3)$ and $\psi(2\omega_1/3)$.
:::

::: solution exr:ctor-x3-minus-2
Here $\Delta = -16 \cdot 27 \cdot 4 = -1728 < 0$. By @thm:ctor-real-components, $E(\mathbb{R})$ is one piece and the lattice is rhombic. The real point of order 2 is $\psi(\omega_1/2)$. Its $x$-coordinate is the real root of $x^3 - 2$, so it is $(2^{1/3}, 0)$.
:::

::: solution exr:ctor-r2
With $a = -1$ and $b = 0$, @prop:ctor-multiplication-n gives
$$ R_2(x) = \frac{x^4 + 2x^2 + 1}{4(x^3 - x)} = \frac{(x^2 + 1)^2}{4x(x^2 - 1)} . $$
Numerator and denominator are coprime of degrees 4 and 3, so the degree is 4. The points with $2P = (0, 0)$ have $R_2(x) = 0$, so $x = \pm i$. For $x = i$ we get $y^2 = -2i$, so $y = \pm(1 - i)$. For $x = -i$ we get $y^2 = 2i$, so $y = \pm(1 + i)$. These four points have order 4.
:::

::: solution exr:ctor-37a-compute
`PeriodsBig` gives
$$ \begin{gathered} \omega_1 = 2.9934586462319596298\ldots , \quad \omega_2 = 2.4513893819867900609\ldots\,i , \\ \Omega_E = 2\omega_1 = 5.9869172924639192597\ldots . \end{gathered} $$
By @eq:ctor-37a the lattice form is $Y^2 = 4X^3 - 4X + 1$, with $g_2 = 4$ and $g_3 = -1$. By @eq:ell-roots its roots are the values of $\wp$ at the half periods. At $e_1 = 0.837565435283323035444$ the cubic $4x^3 - 4x + 1$ is below $10^{-20}$ in size, as the computation confirms. `Wp(w1/2, w1, w2, 4, -1)` returns $0.8375654352833276$, which agrees with $e_1$ to $10^{-14}$ (`TestWp`).
:::

::: solution exr:ctor-torsion-galois
The map $(a, b) \mapsto \psi((a\omega_1 + b\omega_2)/n)$ from $\mathbb{Z}^2$ to $E[n]$ is a homomorphism, since $\psi$ is one. It is onto, since every point of $\tfrac1n\Lambda$ has this form. Its kernel is $n\mathbb{Z}^2$, since $(a\omega_1 + b\omega_2)/n \in \Lambda$ exactly when $n \mid a$ and $n \mid b$. So $(a, b) \mapsto aP_1 + bP_2$ is an isomorphism from $(\mathbb{Z}/n\mathbb{Z})^2$. The order of $(a, b)$ there is $n/\gcd(a, b, n)$, so it is $n$ exactly when $\gcd(a, b, n) = 1$. For $n = p$ there are $p^2 - 1$ such points. For $n = p^2$ the points of order exactly $p^2$ are those outside $E[p]$, so there are $p^4 - p^2$.
:::

::: solution exr:ctor-automorphisms
A holomorphic bijection fixing 0 is $z \mapsto \alpha z$ with $\alpha\Lambda \subseteq \Lambda$ and trivial kernel, by @thm:ctor-maps. So $[\Lambda : \alpha\Lambda] = 1$, that is, $\alpha\Lambda = \Lambda$ and $|\alpha|^2 = 1$. Conversely such an $\alpha$ has the inverse $z \mapsto \alpha^{-1}z$. By @sec:ctor-maps, $\alpha$ is a root of $T^2 - tT + \alpha\bar\alpha = T^2 - tT + 1$ with $t = \alpha + \bar\alpha \in \mathbb{Z}$ and $|t| \leq 2$. For $t = \pm2$ we get $\pm1$, for $t = 0$ we get $\pm i$, and for $t = \pm1$ the primitive cube and sixth roots of 1. The group is a finite subgroup of the unit circle, hence cyclic. It cannot hold both $i$ and a cube root $\rho$ of 1, since $i\rho$ has order 12. Since $-\Lambda = \Lambda$, it always contains $-1$, so its order is even: 2, 4 or 6. If $i\Lambda = \Lambda$, then $g_3(\Lambda) = 0$ as in @exr:ctor-j-1728. If $\rho\Lambda = \Lambda$, then $g_2(\rho\Lambda) = \rho^{-4}g_2(\Lambda)$ gives $g_2 = 0$. Scale $\mathbb{Z} + \mathbb{Z}i$ or $\mathbb{Z} + \mathbb{Z}\rho$ to the same nonzero invariant and use the uniqueness in @thm:ctor-j-agree. Then the order is 4 exactly for the lattices homothetic to $\mathbb{Z} + \mathbb{Z}i$, and 6 for those homothetic to $\mathbb{Z} + \mathbb{Z}\rho$.
:::

::: solution exr:ctor-j-short-form
@alg:glaw-short-form gives an admissible change $[1, r, s, t]$ to $y^2 = x^3 + ax + b$ with $a = -c_4/48$ and $b = -c_6/864$. By @prop:glaw-delta-scale with $u = 1$, it keeps $c_4$, $c_6$ and $\Delta$, so it keeps $j$. With $X = x$ and $Y = 2y$ the short form becomes $Y^2 = 4X^3 + 4aX + 4b$. So $g_2 = -4a = c_4/12$ and $g_3 = -4b = c_6/216$, and
$$ j(\Lambda) = \frac{1728g_2^3}{g_2^3 - 27g_3^2} = \frac{1728 \cdot (-64a^3)}{-64a^3 - 432b^2} = 1728\,\frac{4a^3}{4a^3 + 27b^2} , $$
which is $j(E)$ by @eq:glaw-j-short.
:::

::: solution exr:ctor-real-count
A point of order 2 has $Y = 0$, so it is real exactly when its $X$ is a real root of $f(X) = 4X^3 - g_2X - g_3$. The cubic has real coefficients and distinct roots. It has three real roots when its discriminant $\Delta/16$ is positive, and one real root and a conjugate pair when it is negative. On the torus, the first part of the proof of @thm:ctor-real-components does not use $\Delta$. It gives $E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ with three real points of order 2 for a rectangular lattice, and $\mathbb{R}/\mathbb{Z}$ with one for a rhombic lattice. Comparing the counts, the lattice is rectangular exactly when $\Delta > 0$.
:::

::: solution exr:ctor-halving
If $\Delta < 0$, then $E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} = E^0(\mathbb{R})$, and every $t$ is $2 \cdot (t/2)$. If $\Delta > 0$, then $E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$, and doubling sends $(t, \varepsilon)$ to $(2t, 0)$. Its image is $\mathbb{R}/\mathbb{Z} \times \{0\} = E^0(\mathbb{R})$. For $y^2 + y = x^3 - x$ the point $(0, 0)$ has $X = 0 \in [e_3, e_2]$, so it lies on the oval. If $(0, 0) = 2Q$ with $Q$ rational, then $Q$ is real and $2Q \in E^0(\mathbb{R})$, which is false.
:::

::: solution exr:ctor-abel1827b
(a) Since $du/ds = (1 - s^4)^{-1/2}$, the inverse has $s'(u) = \sqrt{1 - s^4}$, so $s'^2 = 1 - s^4$. (b) With $X = t^{-2}$ we have $dX = -2t^{-3}\,dt$ and $\sqrt{4X^3 - 4X} = 2t^{-3}\sqrt{1 - t^4}$. As $t$ runs from $0$ to $s$, $X$ runs from $\infty$ down to $s^{-2}$, so $u(s) = \int_{1/s^2}^\infty dX/\sqrt{4X^3 - 4X}$. (c) For the lattice of $Y^2 = 4X^3 - 4X$ the roots are $1, 0, -1$, and $\wp$ falls from $\infty$ to $e_1 = 1$ on $(0, \omega_1/2]$ with $\wp' = -\sqrt{f(\wp)}$. Integrating $du = -d\wp/\sqrt{f(\wp)}$ gives $u = \int_{\wp(u)}^\infty dX/\sqrt{f(X)}$ there. Both $\wp(u)$ and $1/s(u)^2$ invert the same decreasing function, so they agree. At $s = 1$ we get $u(1) = \int_1^\infty dX/\sqrt f = \omega_1/2$, and $\omega_1 = \varpi$ by @exr:ctor-square-lattice. (d) The function $1/\wp$ is meromorphic and elliptic for $\varpi(\mathbb{Z} + \mathbb{Z}i)$, and it equals $s^2$ on $(0, \varpi/2]$. So it is the extension of $s^2$.
:::

::: solution exr:ctor-eisenstein1847
(a) By @prop:ell-lattice-sum the sum $\sum'|\omega|^{-k}$ converges for $k \geq 3$. On a compact set $|z - \omega| \geq |\omega|/2$ for all but finitely many $\omega$, so the series converges uniformly there after removing finitely many terms, and $E_k$ is meromorphic. Replacing $z$ by $z + \omega_0$ permutes the terms, so $E_k$ is elliptic. Termwise differentiation of @eq:ell-wp gives $\wp' = -2E_3$, as in @eq:ell-wp-prime. (b) The map $\omega \mapsto -\omega$ permutes $\Lambda \setminus \{0\}$, so $G_k = (-1)^kG_k$, and $G_k = 0$ for odd $k$. (c) Split $G_4(\Lambda_\tau) = \sum'(m\tau + n)^{-4}$ by $m$. The terms with $m = 0$ give $2\zeta(4) = \pi^4/45$. Those with $m$ and $-m$ agree, since the power is even. Lipschitz's formula with $m\tau$ in place of $\tau$ gives
$$ G_4 = \frac{\pi^4}{45} + 2 \cdot \frac{16\pi^4}{6}\sum_{m, r \geq 1} r^3q^{mr} = \frac{\pi^4}{45}\Big(1 + 240\sum_{N \geq 1}\sigma_3(N)q^N\Big) , $$
since $\tfrac{16}{3} \cdot 45 = 240$. Then $g_2(\Lambda_\tau) = 60G_4 = \tfrac{4\pi^4}{3}(1 + 240\sum\sigma_3(N)q^N)$. By @eq:ell-scaling, $g_2(\omega_1\Lambda_\tau) = \omega_1^{-4}g_2(\Lambda_\tau)$, and $\tfrac{4\pi^4}{3} = (2\pi)^4/12$. This is @eq:ctor-q-series.
:::
