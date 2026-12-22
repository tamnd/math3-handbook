---
title: Solutions
---

## Check yourself

::: answer chk:sdf-examples
1. $z \, dz = -dw/w^3$, with a simple zero at $0$ and a triple pole at $\infty$. $dz/z = -dw/w$, with simple poles at $0$ and $\infty$ and no zeros.
2. By @eq:sdf-genus-two-infinity, $x^2 \, dx/y = -du/(u v) = -2 \, dv/(u (1 - 6u^5))$. Since $u$ has a double zero at $\infty$, this is a double pole. The zeros are $(0, i)$ and $(0, -i)$, both double, since $x$ is a chart there.
3. $dz' = 2 \, dz$, a constant multiple of $dz$, as @prop:sdf-torus-dz says.
:::

::: answer chk:sdf-forms
1. $dx = \frac{1}{2} \, dz + \frac{1}{2} \, d\bar{z}$. By @eq:sdf-type-split with $P = x$ and $Q = y$, $x \, dx + y \, dy = \frac{1}{2} \bar{z} \, dz + \frac{1}{2} z \, d\bar{z}$.
2. $f = z \bar{z}$, so $\bar{\partial} f = z \, d\bar{z}$ and $\partial \bar{\partial} f = dz \wedge d\bar{z} = -2i \, dx \wedge dy$. This agrees with @eq:sdf-laplace, since $\Delta f = 4$.
3. $d\bar{f} = \overline{df}$, and conjugation exchanges the types, so $\bar{\partial} \bar{f} = \overline{\partial f} = 0$. Then $\bar{f}$ is holomorphic by @prop:sdf-holomorphic-dbar.
:::

::: answer chk:sdf-holomorphic
1. The order is $2$ at $0$ and $-1$ at $1$. At $\infty$ the form is $-dw/(w^3 (1 - w))$, of order $-3$. All other orders are $0$, and the sum is $-2$.
2. Here $g = 3$, and the basis is $dx/y$, $x \, dx/y$, $x^2 \, dx/y$. By @eq:sdf-hyperelliptic-infinity $dx/y = -u^2 \, du/v$, so it has a double zero at each of the two points over $\infty$ and no other zero.
3. Up to the factor $1/4$ from $f_y = 4y^3$ they are $dx/y^3$, $x \, dx/y^3$ and $y \, dx/y^3 = dx/y^2$.
:::

::: answer chk:sdf-degree
1. $d\wp = \wp' \, dz$. It has a triple pole at $[0]$ and simple zeros at the three half periods (@exr:rsurf-torus-orders). The degree is $3 - 3 = 0 = 2 \cdot 1 - 2$.
2. $2g - 2 = 1 + 5 = 6$, so $g = 4$.
3. The zeros are the points of the curve on the line $X = 0$, where $Y^3 Z = 0$. At $(0 : 0 : 1)$ the function $y$ is a chart and $x = -y^3 + \cdots$, so the order is $3$. At $(0 : 1 : 0)$ use the chart $r = X/Y$ of @ex:sdf-klein-zeros. There $t = Z/Y$ has order $3$, so $x = r/t$ has order $-2$, and $\omega_1$ has order $3$. So the order is $1$, and the sum is $4$.
:::

::: answer chk:sdf-integration
1. $d(d\bar{z}) = 0$. The integral along a path with the lift from $0$ to $\lambda$ is $\bar{\lambda}$. So the periods are the numbers $\bar{\lambda}$ with $\lambda \in \Lambda$.
2. Near each point $df/f = d \log f$ for a holomorphic branch of $\log f$. Continue the branch along a closed path. At the end $e^{\log f}$ is again $f$, so $\log f$ has changed by $2 \pi i n$ with $n \in \mathbb{Z}$, and this is the integral.
3. The roots are $2, 1, -2$, and the integral is $\pi/M(\sqrt{4}, \sqrt{1}) = \pi/M(2, 1)$. The means are $(1.5, \; 1.414214)$ and $(1.457107, \; 1.456475)$, so $M(2, 1) \approx 1.45679$ and the integral is about $2.15652$.
:::

::: answer chk:sdf-residues
1. $z^3/(z^2 - 1) = z + \frac{1}{2} \big( \frac{1}{z - 1} + \frac{1}{z + 1} \big)$, so the residues at $1$ and $-1$ are $\frac{1}{2}$. The coefficient of $1/z$ for large $|z|$ is $1$, so the residue at $\infty$ is $-1$. The sum is $0$.
2. The first is not possible, since the residue at a simple pole is not $0$ and would be the whole sum. The second is possible: $dz$ on $\mathbb{P}^1$ has one pole, a double one at $\infty$.
3. The only pole is $\infty$, so by @thm:sdf-residue-theorem the residue there is $0$. At all other points the differential is holomorphic, with the residue $0$.
:::

::: answer chk:sdf-star
1. $\star (dz/z) = -i \, dz/z = -i \, dr/r + d\theta$. Since $dz/z = dr/r + i \, d\theta$ and $\star$ maps real forms to real forms, $\star (dr/r) = d\theta$ and $\star d\theta = -dr/r$.
2. By @prop:sdf-star-conformal $i \star \omega = \omega^{1,0} - \omega^{0,1}$. So $\omega + i \star \omega = 2 \omega^{1,0} = (P - iQ) \, dz$.
3. The area of the torus is $1$. By @eq:sdf-pointwise $\| dx \|^2 = 1$, and $\langle dx, dz \rangle = \langle dx, dx + i \, dy \rangle = 1$.
:::

## Exercises

::: solution exr:sdf-dz-infinity
1. $dz = -dw/w^2$ has order $-2$ at $\infty$. The form $z^n \, dz$ has order $n$ at $0$, and it is $-w^{-n - 2} \, dw$, so its order at $\infty$ is $-n - 2$.
2. Let $a$ and $b$ be the leading coefficients of $p$ and $q$. For $w \to 0$, $R(1/w) = w^{\deg q - \deg p} (a/b + O(w))$. Multiply by $-dw/w^2$.
3. The zeros of $p$ and $q$ in $\mathbb{C}$ give the orders at the finite points, with the sum $\deg p - \deg q$. Adding $\operatorname{ord}_\infty (R \, dz) = \deg q - \deg p - 2$ gives $-2$.
:::

::: solution exr:sdf-rational-residues
1. $\frac{1}{z^2 + 1} = \frac{1}{2i} \big( \frac{1}{z - i} - \frac{1}{z + i} \big)$, so the residues are $\frac{1}{2i}$ at $i$ and $-\frac{1}{2i}$ at $-i$. In the chart $w$, $\omega = -dw/(1 + w^2)$. So at $\infty$ the order is $0$ and the residue is $0$.
2. $\frac{z}{z^2 + 1} = \frac{1}{2} \big( \frac{1}{z - i} + \frac{1}{z + i} \big)$, with the residue $\frac{1}{2}$ at both points. At $\infty$, $z \, \omega = -dw/(w (1 + w^2))$ has a simple pole with the residue $-1$. The sums are $\frac{1}{2i} - \frac{1}{2i} + 0 = 0$ and $\frac{1}{2} + \frac{1}{2} - 1 = 0$.
:::

::: solution exr:sdf-rotation-form
1. Here $P = -y$ and $Q = x$, so $\frac{1}{2} (P - iQ) = -\frac{i}{2} (x - iy) = -\frac{i}{2} \bar{z}$. By @eq:sdf-type-split $\omega^{1,0} = -\frac{i}{2} \bar{z} \, dz$ and $\omega^{0,1} = \frac{i}{2} z \, d\bar{z}$. Both are not $0$, so $\omega$ has neither type.
2. $\partial \omega = d(\omega^{0,1}) = \frac{i}{2} \, dz \wedge d\bar{z} = dx \wedge dy$ by @eq:sdf-area. $\bar{\partial} \omega = d(\omega^{1,0}) = -\frac{i}{2} \, d\bar{z} \wedge dz = dx \wedge dy$. The sum is $2 \, dx \wedge dy = d\omega$.
3. $\star \omega = -Q \, dx + P \, dy = -x \, dx - y \, dy$.
:::

::: solution exr:sdf-cubic
1. At the three points $y$ is a chart, since $h'(x) = 3x^2 - 1$ has the values $-1$, $2$ and $2$ there. From $2y \, dy = (3x^2 - 1) \, dx$ we get $dx/y = 2 \, dy/(3x^2 - 1)$, without zero or pole. At the other affine points $x$ is a chart and $y \neq 0$.
2. With $g = 1$ and $j = 0$, $dx/y = -du/v$ on $v^2 = u^4 h(1/u) = u - u^3$. At $\infty$, $u = v = 0$, $v$ is a chart, and $du/v = 2 \, dv/(1 - 3u^2)$ has neither zero nor pole.
3. By parts 1 and 2 $dx = y \cdot dx/y$ has the orders of the function $y$. So it has simple zeros at the three points with $y = 0$. At $\infty$, $y = v/u^2$ has order $1 - 4 = -3$, so $dx$ has a pole of order $3$, and the degree is $0$. For $dy = \frac{1}{2} (3x^2 - 1) \, dx/y$ the zeros are the points with $x = \pm 1/\sqrt{3}$. There $y^2 = x(x^2 - 1) \neq 0$, so they are four simple zeros. At $\infty$, $x = 1/u$ has order $-2$, so $dy$ has a pole of order $4$. The degree is $4 - 4 = 0$.
:::

::: solution exr:sdf-dbar-rules
1. $df_p = (\partial f)_p + (\bar{\partial} f)_p$ is a sum of a $\mathbb{C}$-linear and an antilinear map $T_p X \to \mathbb{C}$. If $\bar{\partial} f = 0$, then $df_p$ is $\mathbb{C}$-linear. If $df_p$ is $\mathbb{C}$-linear, then $(\bar{\partial} f)_p = df_p - (\partial f)_p$ is both antilinear and $\mathbb{C}$-linear. Such a map $\ell$ has $i \, \ell(v) = \ell(Jv) = -i \, \ell(v)$, so it is $0$.
2. Take the parts of type $(0, 1)$ in $d(fg) = f \, dg + g \, df$. Multiplication by a function keeps the types. For holomorphic $h$, $\bar{\partial} h = 0$, so one term is $0$.
3. Section 3.2 shows one direction. For the other, let $w$ be a chart on $V \subseteq Y$, and $\theta = dw$. On the open set $F^{-1}(V)$, $F^* dw = d(w \circ F)$ has type $(1, 0)$, so $\bar{\partial} (w \circ F) = 0$ and $w \circ F$ is holomorphic. This holds for each chart of $Y$, so $F$ is holomorphic.
:::

::: solution exr:sdf-orders-infinity
1. $x$ has a pole of order $2$ at $\infty$, so $\operatorname{ord}_\infty (dx) = -2 - 1 = -3$, and $\operatorname{ord}_\infty (dx/y) = -3 + 5 = 2$.
2. $\operatorname{ord}_\infty (x^i y^j \, dx) = -2i - 5j - 3$.
3. At a point $(a, 0)$ with $a^5 = 1$, $y$ is a chart, $x \neq 0$, and $dx = 2y \, dy/(5x^4)$ has order $1$. So the order of $x^i y^j \, dx$ is $j + 1$, and we need $j \geq -1$. At the other affine points there is no pole for $i \geq 0$. At $\infty$ we need $2i + 5j + 3 \leq 0$. For $j \geq 0$ this fails, and for $j = -1$ it says $i \leq 1$. So the forms are $dx/y$ and $x \, dx/y$.
:::

::: solution exr:sdf-residue-algebra
1. If $F = \sum a_n z^n$, then $F' = \sum n a_n z^{n - 1}$, and the coefficient of $z^{-1}$ is $0 \cdot a_0 = 0$. For $n \neq -1$, $w^n \, dw = dF$ with $F = w^{n + 1}/(n + 1)$, a meromorphic function of $z$ at $0$. So in the chart $z$ it is $F'(z) \, dz$, with the residue $0$.
2. $dw = (h + z h') \, dz$, so $dw/w = dz/z + (h'/h) \, dz$. The second term is holomorphic at $0$, since $h(0) \neq 0$.
3. $\omega = \sum_{n = -m}^{-1} c_n w^n \, dw + \omega_0$ with $\omega_0$ holomorphic at $p$. In the chart $z$ the residue is a sum of finitely many residues. By parts 1 and 2 it is $c_{-1} \cdot 1$, the residue in the chart $w$.
:::

::: solution exr:sdf-zeros-pencil
1. By @ex:sdf-genus-two $dx/y$ has no zero at an affine point, and $x \, dx/y$ has none at $\infty$. So the zeros of $x \, dx/y$ are those of the function $x$, simple zeros at $(0, i)$ and $(0, -i)$.
2. At $\infty$ the function $x - a$ has a pole of order $2$ and $dx/y$ a double zero, so $\omega_a$ has order $0$. At the affine points the zeros are those of $x - a$. For $a^5 \neq 1$ these are two simple zeros at $(a, \pm \sqrt{a^5 - 1})$. For $a^5 = 1$, $y$ is a chart at $(a, 0)$ and $x - a = y^2/5a^4 + \cdots$, so there is one double zero at $(a, 0)$.
3. Let $\omega = (c_0 + c_1 x) \, dx/y$. At an affine point $p = (x_0, y_0)$ it vanishes exactly when $c_0 + c_1 x_0 = 0$, so it is a multiple of $\omega_{x_0}$. At $\infty$, $dx/y$ vanishes and $x \, dx/y$ does not, so $\omega$ vanishes exactly when $c_1 = 0$, and it is a multiple of $dx/y$.
:::

::: solution exr:sdf-pullback
Let $e = e_p$. Take charts $z$ at $p$ and $w$ at $F(p)$ with $w = z^e$, and let $\omega = \sum_{n \geq k} c_n w^n \, dw$ with $c_k \neq 0$. Then
$$ F^* \omega = \sum_{n \geq k} e \, c_n \, z^{e(n + 1) - 1} \, dz . $$

1. The first exponent is $e(k + 1) - 1$. Only the points over the poles of $\omega$ can be poles. They have no limit point $q$. By continuity $F(q)$ would be a pole of $\omega$, and the fibre of $F$ over $F(q)$ is discrete. So $F^* \omega$ is a meromorphic differential.
2. The exponent $e(n + 1) - 1$ is $-1$ only for $n = -1$, and the coefficient is $e \, c_{-1}$.
3. $F^* dz = n z^{n - 1} \, dz$ has order $n - 1$ at $0$ and $-(n - 1) - 2 = -n - 1$ at $\infty$. At both points $e = n$. The formula gives $n(0 + 1) - 1 = n - 1$ and $n(-2 + 1) - 1 = -n - 1$.
:::

::: solution exr:sdf-imaginary-period
1. With $x = -t$, $-h(-t) = (t + e_1)(t + e_2)(t + e_3)$, a cubic with the roots $-e_3 > -e_2 > -e_1$, and $t$ runs over $[-e_3, \infty)$. By @eq:sdf-agm-period the integral is $\pi/M(\sqrt{-e_3 + e_1}, \sqrt{-e_3 + e_2})$.
2. $T'(x) = c/(x - e_2)^2 > 0$. For $x \to -\infty$, $T(x) \to e_2$, and $T(e_3) = e_1$. Next
$$ T - e_1 = \frac{(e_1 - e_2)(e_3 - x)}{x - e_2} , \quad T - e_2 = \frac{(e_1 - e_2)(e_3 - e_2)}{x - e_2} , \quad T - e_3 = \frac{(e_2 - e_3)(x - e_1)}{x - e_2} . $$
The product is $c^2 (x - e_1)(x - e_3)/(x - e_2)^3 = c^2 h(x)/(x - e_2)^4$. So $T'(x) \, dx/\sqrt{-h(T(x))} = dx/\sqrt{-h(x)}$, and the two integrals are equal.
3. On $(e_2, e_1)$, $h < 0$ and $y = \pm i \sqrt{-h}$. The two lifts of the segment meet at $(e_2, 0)$ and $(e_1, 0)$, so together they form a closed loop. On the way forth $dx/y = \mp i \, dx/\sqrt{-h}$. On the way back both $dx$ and $y$ change sign, so the integral is the same. The period is $\mp 2i$ times the integral of part 2.
:::

::: solution exr:sdf-hurwitz-from-degree
1. Add the formula of @exr:sdf-pullback over the points of $X$. The sum over the fibre of $q \in Y$ is $\operatorname{ord}_q \omega \sum_{F(p) = q} e_p + \sum_{F(p) = q} (e_p - 1)$, and $\sum_{F(p) = q} e_p = n$ by @thm:brc-degree. Only finitely many terms are not $0$.
2. If $f$ is a nonconstant meromorphic function on $Y$, so is $f \circ F$ on $X$, since $F$ is onto. By @thm:sdf-degree on $Y$ and on $X$, $\deg \omega = 2h - 2$ and $\deg (F^* \omega) = 2g - 2$. Insert this in part 1.
3. For $g = h$, $(n - 1)(2g - 2) = -\sum_p (e_p - 1) \leq 0$. Since $2g - 2 > 0$, $n \leq 1$.
:::

::: solution exr:sdf-fermat-forms
1. Here $f = x^d + y^d - 1$ and $dx/y^{d - 1} = d \, dx/f_y$, which has no zeros on the affine part. So the zeros of $\omega_{a,b}$ there are those of $x^a y^b$. Where $x = 0$, $y^d = 1$, so $f_y \neq 0$, $x$ is a chart, and the order is $a$ at these $d$ points. In the same way the order is $b$ at the $d$ points with $y = 0$. The points at infinity are $(1 : \eta : 0)$ with $\eta^d = -1$. In the chart of @eq:sdf-plane-infinity, $G = 1 + s^d - t^d$ and $G_s = d s^{d - 1} \neq 0$, so $t$ is a chart. For $P = x^a y^b$, $Q = t^{d - 3 - a - b} s^b$ with $s = \eta \neq 0$ at the point. So the order is $d - 3 - a - b$.
2. The sum is $d \, (a + b + d - 3 - a - b) = d(d - 3)$, and $2g - 2 = (d - 1)(d - 2) - 2 = d^2 - 3d$.
3. Both maps come from linear maps of $\mathbb{P}^2$, so they are automorphisms of $C$. The first pulls $\omega_{a,b}$ back to $\zeta^{a + 1} \omega_{a,b}$, and the second to $\zeta^{b - (d - 1)} \omega_{a,b} = \zeta^{b + 1} \omega_{a,b}$. An automorphism keeps the inner product by @prop:sdf-star-conformal. So $\langle \omega_{a,b}, \omega_{a',b'} \rangle$ equals $\zeta^{a - a'}$ times itself and $\zeta^{b - b'}$ times itself. The exponents lie between $-(d - 3)$ and $d - 3$, so the factors are $1$ only for $a = a'$ and $b = b'$. Otherwise the inner product is $0$. Orthogonal vectors that are not $0$ are linearly independent.
:::

::: solution exr:sdf-single-pole
1. Let $f$ be such a function. Then $f \omega$ has exactly one pole, a simple one at $p$, and $\operatorname{Res}_p (f \omega) \neq 0$. This contradicts @thm:sdf-residue-theorem.
2. At an affine point $dx/y$ has order $0$, by the proof of @prop:sdf-hyperelliptic-differentials. At a point over $\infty$ take $x^{g - 1} \, dx/y = -du/v$, which has order $0$ there.
3. At an affine point take $P = 1$. One of $dx/f_y$ and $-dy/f_x$ is defined there and has no zero. At a point at infinity with $X \neq 0$ take $P = x^{d - 3}$. Then $Q = 1$, and in @eq:sdf-plane-infinity $-dt/G_s$ or $ds/G_t$ has no zero at the point. If $X = 0$, then $Y \neq 0$, and $P = y^{d - 3}$ does the same after the exchange of $x$ and $y$.
4. By @cor:brc-simple-pole such a function is a biholomorphic map $X \to \mathbb{P}^1$. Then $X$ has genus $0$, a contradiction.
:::

::: solution exr:sdf-upper-bound
1. $\bar{\omega}$ is closed, so $d(F \bar{\omega}) = dF \wedge \bar{\omega} = \omega \wedge \bar{\omega} + \bar{\eta} \wedge \bar{\omega}$. The last term is $0$, since both factors have type $(0, 1)$. By Stokes's theorem on $X$, which has no boundary, $i \int_X \omega \wedge \bar{\omega} = 0$, so $\omega = 0$. The conjugate equation is $\eta + \bar{\omega} = d\bar{F}$, and the same argument gives $\eta = 0$.
2. The forms in $\Omega(X)$ and $\overline{\Omega(X)}$ are closed, and the sum is direct by @prop:sdf-orthogonal. The map is linear. If all periods of $\omega + \bar{\eta}$ are $0$, it is $dF$ by @thm:sdf-period-map, and it is $0$ by part 1. The space $\operatorname{Hom}(\mathbb{Z}^{2g}, \mathbb{C})$ has the dimension $2g$. Conjugation maps a basis of $\Omega(X)$ to a basis of $\overline{\Omega(X)}$, so $2 \dim \Omega(X) \leq 2g$.
3. In both cases the forms found span a subspace of $\Omega(X)$ of dimension $g$, by @prop:sdf-hyperelliptic-differentials and @thm:sdf-plane-curve-differentials with @prop:brc-plane-curve-genus. Since $\dim \Omega(X) \leq g$, it is all of $\Omega(X)$.
:::

::: solution exr:sdf-three-kinds
1. Let $\gamma_1$ and $\gamma_2$ be paths from $p_0$ to $p$ in $X \setminus P$. The two integrals differ by the integral along the closed path $\gamma_1 \gamma_2^{-1}$, a period of the closed form $\omega$ on $X \setminus P$. A small circle round $q$ gives $2 \pi i \operatorname{Res}_q \omega$ by @prop:sdf-residue-chart.
2. $dx/y$ is of the first kind (@exr:sdf-cubic). $x \, dx/y$ is holomorphic on the affine part. At $\infty$ it is $-u^{-1} \, du/v$ with $\operatorname{ord} u = 2$, so it has a double pole. It is the only pole, so its residue is $0$, and the differential is of the second kind. $dx/((x - 2) y)$ has simple poles at $(2, \sqrt{6})$ and $(2, -\sqrt{6})$ with the residues $1/\sqrt{6}$ and $-1/\sqrt{6}$. At $\infty$ the factor $1/(x - 2)$ has a double zero, so there is no pole. This is a differential of the third kind.
3. In a chart centred at the pole, $\omega = \sum_{n \geq -m} c_n z^n \, dz$ with $c_{-1} = 0$. Then $\sum_{n \neq -1} c_n z^{n + 1}/(n + 1)$ is a meromorphic primitive on the disc. Each branch of $\int \omega$ in the punctured disc differs from it by a constant.
4. Riemann prescribes the points and the form of the infinities, with logarithmic terms whose coefficients add up to $0$, and the real parts of the $2g$ periods. He concludes that the integral exists and is determined up to a constant. So the sum of the residues is the only condition on an integral. A function is an integral of the second kind whose periods are all $0$. This is a stronger demand, and @eq:sdf-pole-constraint states what it means for the poles. Chapter 4 proves the existence that Riemann took from the Dirichlet principle.
:::

::: solution exr:sdf-fermat-periods
1. On $\gamma$, $y = (1 - x^d)^{1/d}$. With $t = x^d$, $x^{r - 1} \, dx = \frac{1}{d} t^{r/d - 1} \, dt$ and $y^{s - d} = (1 - t)^{s/d - 1}$. So the integral is $\frac{1}{d} \int_0^1 t^{r/d - 1} (1 - t)^{s/d - 1} \, dt$.
2. $\gamma$ runs from $(0, 1)$ to $(1, 0)$, $A \gamma$ from $(0, 1)$ to $(\zeta, 0)$, $B \gamma$ from $(0, \zeta)$ to $(1, 0)$, and $A B \gamma$ from $(0, \zeta)$ to $(\zeta, 0)$. In $\partial \kappa$ the point $(0, 1)$ has the coefficient $-1 + 1$, $(1, 0)$ has $1 - 1$, $(\zeta, 0)$ has $-1 + 1$ and $(0, \zeta)$ has $1 - 1$.
3. $A^* \omega_{r,s} = \zeta^r \omega_{r,s}$ and $B^* \omega_{r,s} = \zeta^{s - d} \omega_{r,s} = \zeta^s \omega_{r,s}$. So the integral along $\kappa$ is $1 - \zeta^r - \zeta^s + \zeta^{r + s} = (1 - \zeta^r)(1 - \zeta^s)$ times the integral along $\gamma$. Along $A^j B^k \kappa$ there is the further factor $\zeta^{jr + ks}$.
4. For $d = 3$ the one form is $\omega_{1,1} = dx/y^2$. The factors $\zeta^{j + k}$ are $1, \zeta, \zeta^2$, which generate the group $\mathbb{Z}[\zeta] = \mathbb{Z} + \mathbb{Z} \zeta$. So the lattice is $\frac{1}{3} (1 - \zeta)^2 B(\frac{1}{3}, \frac{1}{3}) \cdot \mathbb{Z}[\zeta]$.
:::

::: solution exr:sdf-compute
1. $I = 2.62205755429212$. The errors of $\pi/a_n$ are about $-2.0 \cdot 10^{-2}$, $-3.7 \cdot 10^{-5}$ and $-1.3 \cdot 10^{-10}$ for $n = 1, 2, 3$, and for $n = 4$ the value is exact in double precision. So four steps are enough, and three miss the tenth decimal by one unit.
2. With $x = 1/\cos^2 s$, $dx = 2 x \tan s \, ds$ and $x^3 - x = x (x - 1)(x + 1) = x \tan^2 s \, (x + 1)$. So $dx/\sqrt{x^3 - x} = 2 \sqrt{x/(x + 1)} \, ds = 2 \, ds/\sqrt{1 + \cos^2 s}$. The trapezoidal rule has the error $7.8 \cdot 10^{-7}$ with $4$ steps and $4.2 \cdot 10^{-13}$ with $8$ steps, and with $16$ steps only rounding errors are left. The integrand is even and has the period $\pi$. So the rule on $[0, \pi/2]$ is half of the rule on a full period with twice as many steps. It is holomorphic in a strip round the real axis, and for such periodic functions the error decreases geometrically in the number of steps.
3. The program returns $\pm 5.24411510858424$, which is $\pm 2I$, and $y$ returns to its first value. Shrinking the loop to the segment $[-1, 0]$ gives $2 \int_{-1}^0 dx/\sqrt{x^3 - x}$, and the map $x \mapsto -1/x$ turns this into $2I$.
:::

::: solution exr:sdf-lean
The lemma needs that $0$ lies in the open ball of radius $1$. The integral of $(z - 0)^{-1}$ becomes that of $z^{-1}$ by `simp`.

```lean
import Mathlib.MeasureTheory.Integral.CircleIntegral

open Complex

example : (∮ z in C(0, 1), z⁻¹) = 2 * Real.pi * I := by
  have h : (0 : ℂ) ∈ Metric.ball (0 : ℂ) 1 := by simp
  simpa using circleIntegral.integral_sub_inv_of_mem_ball h
```
:::
