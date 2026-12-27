---
title: Solutions
---

## Check yourself

::: answer chk:plsh-opening
1. In $\mathbb{C}$ the only complex line is $\mathbb{C}$ itself. So there is no complex line that goes through $\frac12$ and stays outside the hole. The family of discs $\varphi_x$ is missing.
2. Take $\varphi_t(\zeta) = (r \zeta, -\alpha r^2 \zeta^2 - t)$ with a small $r > 0$ and $0 < t \le 1$. The left side of the inequality in @eq:plsh-model is $-t - r^2 \lvert \zeta \rvert^2 < 0$. So the discs lie in $\Omega$. The centers $(0, -t)$ tend to 0. On the boundary circles the left side is at most $-r^2$, also for $t = 0$, so these circles stay in a compact subset of $\Omega$.
:::

::: answer chk:plsh-subharmonic
1. The first one is not, since $\partial \bar\partial v = -1$. The second one is, because it is the maximum of the harmonic functions $\operatorname{Re} z$ and $-\operatorname{Re} z$. Such a maximum is at most the maximum of the two means, and so at most the mean of the maximum.
2. For $v(0) = 1$ the function is upper semicontinuous, but at $a = 0$ the value 1 is larger than the means, which are 0. For $v(0) = -1$ the mean value inequality holds at each point. But $\limsup_{z \to 0} v(z) = 0 > v(0)$, so $v$ is not upper semicontinuous.
3. Fatou's lemma gives an estimate of the integral over the fixed disc $D(a, r)$, for all $k \ge k_a$. The disc $D(z, r + \delta)$ contains $D(a, r)$, and $v_k \le 0$, so the estimate goes over to it. The disc $D(z, r)$ does not contain $D(a, r)$. For it we would need a new $k_a$ for each $z$.
:::

::: answer chk:plsh-separate
1. In steps 3 and 4. The functions $v_k$ must be subharmonic with a common bound on a disc that contains $\lvert z_n \rvert \le \frac R2$ inside. At the end the set on which $f$ is bounded must contain the points with small $z_n$.
2. The set $E_M$ is closed because $f(\cdot, z_n)$ is continuous for each $z_n$. We know only that $f(\cdot, z_n)$ is holomorphic in each of its $n - 1$ variables. The theorem for $n - 1$ variables makes it holomorphic, and so continuous.
3. Polynomials are holomorphic, so $f$ is holomorphic in each variable. By @thm:plsh-separate $f \in \mathcal{O}(\mathbb{C}^2)$.
:::

::: answer chk:plsh-functions
1. The first, third and fourth. The function $\operatorname{Re}(zw)$ is pluriharmonic. The Levi form of $\lvert z \rvert^2 - \lvert w \rvert^2$ is $-1$ at the vector $(0, 1)$. The sum of the logarithms is $\log \lvert zw \rvert$, and $\lvert zw \rvert$ is $\chi(\log \lvert zw \rvert)$ with $\chi(t) = e^t$.
2. It is $\lvert s + t \rvert^2$ at the vector $(s, t)$. It is 0 for $t = -s$.
3. At a point $p$ of the unit circle the upper limit of $v_1$ is $0 > -1 = v_2(p)$, so @eq:plsh-glue is false. The function $v$ is 0 in the disc and $-1$ outside. It is not upper semicontinuous on the circle, so it is not subharmonic.
:::

::: answer chk:plsh-pseudoconvex
1. The complement of $\mathbb{C}^n$ is empty, so $d_\Omega$ is not defined.
2. Take $\Omega = \mathbb{C} \setminus \{0\}$ and $\varphi_t(\zeta) = \zeta$ for all $t$. The boundary circle lies in $\Omega$ and the point $\varphi_t(0) = 0$ does not. As an open plane set $\Omega$ is pseudoconvex.
3. By @ex:plsh-standard and the exponential function $v = \lvert f_1 \rvert^2 + \cdots + \lvert f_m \rvert^2$ is plurisubharmonic. Also $\mathbb{C}^n$ is pseudoconvex. Use part 5 of @prop:plsh-operations with $c = 1$.
:::

::: answer chk:plsh-exhaustion
1. A point $x \in L'$ is not in $U$, so it is not in the hull. This gives the function $v$ with $v(x) > \max_K v$.
2. Take $p(z) = \lvert z \rvert^2 - 2$. Its Levi form is $\lvert w \rvert^2$, and its sublevel sets are closed balls. On $K$ we have $p \le -1$, and outside $U$ we have $p \ge 2$.
3. We mollified a function that is defined on all of $\mathbb{C}^n$ and is bounded with bounded support. So $v_j \in C^\infty(\Omega)$. Only the estimate and the plurisubharmonic property are limited to a neighborhood of $K_j$.
:::

::: answer chk:plsh-levi
1. For $\rho = \lvert z \rvert^2 + \lvert w \rvert^2 - 1$ the condition at $(1, 0)$ is $s = 0$. So they are the vectors $(0, t)$. The line $\{ (1, \tau) \}$ touches the unit sphere in the same way as the line $\{ (\frac12, \tau) \}$ touches the inner sphere of the shell.
2. The Levi form of $\rho$ at $p$ needs second derivatives. In the proof we also use that $s$ is of class $C^2$ near $\partial\Omega$. This gives Taylor's formula for $\log d_\Omega$, and it lets $L_s(z; w)$ tend to $L_s(p; w)$ for $z \to p$.
3. With $\rho = \operatorname{Re} w$ the Levi form is 0 everywhere. So the condition holds and $\Omega$ is pseudoconvex. The vector $(1, 0)$ is a complex tangent vector with the value 0, so no boundary point is strongly pseudoconvex.
:::

::: answer chk:plsh-tubes
1. For all intervals, because an interval is convex. This fits the result that each open set in $\mathbb{C}$ is pseudoconvex.
2. No. By part 1 of @prop:plsh-operations the tube over $(0, 1) \cup (2, 3) \subset \mathbb{R}$ is pseudoconvex. Each component of $\omega$ is convex, but $\omega$ is not.
3. It is pseudoconvex for each $\alpha$. It is $G_v$ for $G = \Delta \setminus \{0\}$ and $v(z) = -\alpha \log \lvert z \rvert$, which is harmonic. For $\alpha < 0$ we can take $v(0) = -\infty$, and for $\alpha = 0$ we take $v(0) = 0$. For $\alpha > 0$ the values $v(z)$ tend to $\infty$ for $z \to 0$, so no value $v(0) < \infty$ makes $v$ upper semicontinuous.
:::

## Exercises

::: solution exr:plsh-four
1. Yes. For $g = z + iw$ it is $\max(\operatorname{Re} g, -\operatorname{Re} g)$, a maximum of two pluriharmonic functions.
2. No. We have $\partial \bar\partial (\operatorname{Re} z)^2 = \frac14 \cdot 2 = \frac12$. So the Levi form at $(s, t)$ is $\frac12 (\lvert s \rvert^2 - \lvert t \rvert^2)$, and it is negative for $(0, 1)$.
3. Yes. The function $\lvert z \rvert^2 + \operatorname{Re} w$ is plurisubharmonic with the Levi form $\lvert s \rvert^2$, and the exponential function is convex and increasing.
4. No. The function is $1 + z \bar w + \bar z w + \lvert zw \rvert^2$, and
$$ v_{z \bar z} = \lvert w \rvert^2 , \qquad v_{z \bar w} = 1 + \bar z w , \qquad v_{w \bar w} = \lvert z \rvert^2 . $$
At 0 the Levi form is $s \bar t + \bar s t$. It is $-2$ for $(s, t) = (1, -1)$.
:::

::: solution exr:plsh-product-square
By @eq:plsh-levi-map with $F(z, w) = zw$ and $\lvert \cdot \rvert^2$ on $\mathbb{C}$, the Levi form at $(s, t)$ is $\lvert ws + zt \rvert^2$. At $(0, 0)$ it is 0 for all vectors. At any other point it is 0 exactly for the multiples of $(z, -w)$.

These vectors are the tangent vectors of the curve $zw = c$ through the point. On this curve $v$ has the constant value $\lvert c \rvert^2$, so the Levi form must be 0 there.
:::

::: solution exr:plsh-log-one
We use @eq:plsh-levi-chi with $\chi(t) = \log(1 + t)$. By the Cauchy-Schwarz inequality
$$ L(z; w) = \frac{\lvert w \rvert^2}{1 + \lvert z \rvert^2} - \frac{\lvert \langle w, z \rangle \rvert^2}{(1 + \lvert z \rvert^2)^2} \ge \frac{\lvert w \rvert^2 (1 + \lvert z \rvert^2) - \lvert w \rvert^2 \lvert z \rvert^2}{(1 + \lvert z \rvert^2)^2} = \frac{\lvert w \rvert^2}{(1 + \lvert z \rvert^2)^2} . $$
This is positive for $w \ne 0$.
:::

::: solution exr:plsh-product
1. The product rule gives $\partial_j \bar\partial_k (uv) = u v_{j \bar k} + v u_{j \bar k} + \partial_j u \, \bar\partial_k v + \partial_j v \, \bar\partial_k u$. Put $U = \sum_j \partial_j u \, w_j$ and $V = \sum_j \partial_j v \, w_j$. Since $u$ and $v$ are real, $\sum_k \bar\partial_k v \, \bar w_k = \overline{V}$. So
$$ L_{uv} = u L_v + v L_u + 2 \operatorname{Re}(U \overline{V}) . $$

2. Both functions have $4 \partial \bar\partial = 2 > 0$. The product is $(x^2 - x)^2$ with the second derivative $2(2x - 1)^2 + 4(x^2 - x)$. At $x = \frac12$ this is $-1$.

3. The function $\log u + \log v$ is plurisubharmonic. The product is its image under the exponential function, which is convex and increasing.
:::

::: solution exr:plsh-sum-pluriharmonic
Let $h = v + w$. It has real values, so $v$ and $w$ have real values too. The function $-v = w + (-h)$ is a sum of two plurisubharmonic functions. So $v$ is pluriharmonic, and by symmetry $w$ is.

Since $v$ is real, it is not $-\infty$ on any component. So we have the mollified functions $v_\varepsilon$ on $\Omega_\varepsilon$, and $v_\varepsilon \ge v$ by part 4 of @prop:plsh-calculus. The same statement for $-v$ gives $-v_\varepsilon \ge -v$. So $v = v_\varepsilon$ on $\Omega_\varepsilon$, and $v_\varepsilon$ is of class $C^\infty$. The sets $\Omega_\varepsilon$ cover $\Omega$.
:::

::: solution exr:plsh-liouville
*Part 1.* We may take $M \ge m$. The function
$$ h(z) = m + (M - m) \frac{\log \lvert z \rvert}{\log R} $$
is harmonic on $1 < \lvert z \rvert < R$. It is $m$ on the unit circle and $M$ on the circle $\lvert z \rvert = R$. So $v - h$ is subharmonic between the circles, and its upper limits at both circles are at most 0. By the maximum principle $v \le h$. For fixed $z$ and $R \to \infty$ we get $v(z) \le m$ for all $\lvert z \rvert > 1$. By the maximum principle $v \le m$ on the disc as well.

Let $m_0$ be the maximum of $v$ on the unit circle. If $m_0 = -\infty$, then the result holds for each real $m$, and $v = -\infty$. If $m_0$ is real, take $m = m_0$. Then $v$ has a largest value, which it takes on the unit circle. By part 1 of @prop:plsh-subharmonic it is constant.

*Part 2.* Let $z \in \mathbb{C}^n$. The function $\tau \mapsto v(\tau z)$ is subharmonic on $\mathbb{C}$ and bounded above. So it is constant, and $v(z) = v(0)$.
:::

::: solution exr:plsh-real-part
By @exr:plsh-sum-pluriharmonic with $w = -v$ the function $v$ is of class $C^\infty$. The Levi forms of $v$ and $-v$ are $\ge 0$, so $L_v = 0$ and $\partial_j \bar\partial_k v = 0$ for all $j$ and $k$. So the functions $g_j = 2 \partial_j v$ are holomorphic, and $\partial_k g_j = \partial_j g_k$. Put
$$ f(z) = v(0) + \sum_{j=1}^n z_j \int_0^1 g_j(tz) \, dt . $$
We may differentiate under the integral. So $f$ is holomorphic, and
$$ \partial_k f(z) = \int_0^1 \Bigl( g_k(tz) + t \sum_{j=1}^n z_j \, (\partial_j g_k)(tz) \Bigr) dt = \int_0^1 \frac{d}{dt} \bigl( t \, g_k(tz) \bigr) dt = g_k(z) . $$
Since $\partial_k \overline{f} = 0$, we have $\partial_k \operatorname{Re} f = \frac12 g_k = \partial_k v$. The real function $\operatorname{Re} f - v$ has $\partial_k = 0$ for all $k$, so all its real partial derivatives are 0. It is constant, and its value at 0 is 0.

Suppose that $\log \lvert z \rvert = \operatorname{Re} f$ on $\mathbb{C} \setminus \{0\}$. Then $f' = 2 \partial \log \lvert z \rvert = \frac1z$. But the integral of $f'$ over the unit circle is 0, and the integral of $\frac1z$ is $2\pi i$.
:::

::: solution exr:plsh-minimum
1. The value at 0 is 0. On each circle around 0 the function is $\le 0$, and it is negative on one half of the circle. So the means are negative.
2. The function $\min(u_1, u_2) - u_2 = \min(u_1 - u_2, 0)$ is plurisubharmonic and $\le 0$. If it takes the value 0 at some point, this is its largest value. Then it is 0 on $\Omega$ by the maximum principle, and $u_1 \ge u_2$. If it does not take the value 0, then $u_1 < u_2$ on $\Omega$.
:::

::: solution exr:plsh-siegel
1. Let $\rho = \lvert z \rvert^2 - \operatorname{Re} w$. The Levi form is $\lvert s \rvert^2$, and a complex tangent vector $(s, t)$ satisfies $\bar z s - \frac12 t = 0$. So $s = 0$ gives $t = 0$, and the form is positive on all complex tangent vectors $\ne 0$.
2. No. It is 0 at all points $(0, 1 + iy)$ with $y \in \mathbb{R}$, and these points are not in one compact set.
3. Let $\zeta_1 = \frac{2z}{w + 1}$ and $\zeta_2 = \frac{w - 1}{w + 1}$. For $w \ne -1$ we have
$$ 1 - \lvert \zeta_1 \rvert^2 - \lvert \zeta_2 \rvert^2 = \frac{\lvert w + 1 \rvert^2 - \lvert w - 1 \rvert^2 - 4 \lvert z \rvert^2}{\lvert w + 1 \rvert^2} = \frac{4 (\operatorname{Re} w - \lvert z \rvert^2)}{\lvert w + 1 \rvert^2} . $$
On $D$ we have $\operatorname{Re} w > 0$, so $w \ne -1$. Hence the map $F$ takes $D$ to $B_2$. Its inverse is $w = \frac{1 + \zeta_2}{1 - \zeta_2}$, $z = \frac{\zeta_1}{1 - \zeta_2}$, since $w + 1 = \frac{2}{1 - \zeta_2}$. On $B_2$ we have $\zeta_2 \ne 1$, and the formula above shows that the image lies in $D$.

By @eq:plsh-ball the function $u = -\log(1 - \lvert \zeta \rvert^2)$ is a strictly plurisubharmonic exhaustion function of $B_2$. So $u \circ F$ is an exhaustion function of $D$. It is strictly plurisubharmonic by @eq:plsh-levi-map, because $F'(z)$ is invertible. Up to the constant $-\log 4$ it is
$$ -\log(\operatorname{Re} w - \lvert z \rvert^2) + 2 \log \lvert w + 1 \rvert . $$
:::

::: solution exr:plsh-quartic
1. Let $\rho = \lvert z \rvert^4 - \operatorname{Im} w$. The Levi form is $4 \lvert z \rvert^2 \lvert s \rvert^2 \ge 0$, so $D$ is pseudoconvex. The complex tangent vectors satisfy $2 \lvert z \rvert^2 \bar z s + \frac i2 t = 0$. So $t$ is determined by $s$, and the tangent vectors $\ne 0$ have $s \ne 0$. The form is 0 at such a vector exactly for $z = 0$. The weak points are $(0, x)$ with $x \in \mathbb{R}$.
2. Take the line $w = x$. On it $\operatorname{Im} w = 0$, and $\overline D$ needs $0 \ge \lvert z \rvert^4$. So the only common point is $(0, x)$. For the domain @eq:plsh-kohn-nirenberg the line $w = 0$ fails: the right side of the inequality is negative for some $z$, for example where $z^6 < 0$, because $\frac{15}{7} > 1$.
:::

::: solution exr:plsh-change
1. We have $\sum_j \partial_j \rho(p) \, w_j = \sum_j \bar p_j w_j = \langle w, p \rangle$. By @eq:plsh-levi-chi with $\chi(t) = t + A t^2$,
$$ L_{\rho_A}(p; w) = \lvert w \rvert^2 + 2A \, \lvert \langle w, p \rangle \rvert^2 . $$
The smallest value for $\lvert w \rvert = 1$ is the one at $w = p$ if $A < 0$, and it is $1 + 2A$. So the form takes negative values exactly for $A < -\frac12$. On complex tangent vectors $\langle w, p \rangle = 0$, and the form is $\lvert w \rvert^2$ for each $A$.

2. Let $\rho'$ be a defining function near $p'$. Then $\rho = \rho' \circ F$ is a defining function near $p$, since the derivative of $F$ is invertible. The chain rule gives $\sum_j \partial_j \rho(p) \, w_j = \sum_i \partial_i \rho'(p') \, (F'(p) w)_i$. So $w$ is a complex tangent vector at $p$ exactly if $F'(p) w$ is one at $p'$. By @eq:plsh-levi-map $L_\rho(p; w) = L_{\rho'}(p'; F'(p) w)$. The map $F'(p)$ is a bijection between the complex tangent vectors, so both claims follow. By @lem:plsh-change the choice of the defining functions does not matter.
:::

::: solution exr:plsh-convex
1. Choose a vector $b$ with $d\rho(p) b = -1$. Suppose that $H(v) < 0$, and let $\kappa = \frac14 H(v) < 0$. Taylor's formula gives
$$ \rho(p \pm tv + \kappa t^2 b) = -\kappa t^2 + \tfrac12 t^2 H(v) + o(t^2) = \tfrac14 H(v) \, t^2 + o(t^2) . $$
This is negative for small $t > 0$. So both points lie in $\Omega$, and so does their midpoint $p + \kappa t^2 b$. But $\rho(p + \kappa t^2 b) = -\kappa t^2 + o(t^2) > 0$, a contradiction.

2. The number $L_\rho(p; w)$ is $\partial_\tau \bar\partial_\tau \rho(p + \tau w)$ at $\tau = 0$, by @eq:plsh-levi-map. With $\tau = \sigma + i\eta$ this is $\frac14$ of the sum of the second derivatives in $\sigma$ and $\eta$, which are $H(w)$ and $H(iw)$. If $w$ is a complex tangent vector, then $w$ and $iw$ are real tangent vectors. By part 1 both numbers are $\ge 0$.

3. Take $\rho = \operatorname{Re} w + \operatorname{Re} z^2$ and $p = 0$. The Levi form is 0. The vector $v = (i, 0)$ is a real tangent vector, and $\rho(tv) = -t^2$ gives $H(v) = -2$.
:::

::: solution exr:plsh-reinhardt
*Part 1.* The map $E$ is holomorphic from $\mathbb{C}^n$ to $\mathbb{C}^n$, and $\mathbb{C}^n$ is pseudoconvex. By part 4 of @prop:plsh-operations $E^{-1}(\Omega)$ is pseudoconvex. The point $E(\zeta)$ has the moduli $e^{\operatorname{Re} \zeta_j}$, and $\Omega$ is a Reinhardt domain. So $E(\zeta) \in \Omega$ exactly if $\operatorname{Re} \zeta \in \log \lvert \Omega \rvert$. This says that $E^{-1}(\Omega)$ is the tube over $\omega = \log \lvert \Omega \rvert$.

By @lem:hart-tori the set $\omega$ is open, connected and not empty. By @thm:plsh-tube $\omega$ is convex.

*Part 2.* Let $z \in \Omega$, and let $p$ satisfy $\lvert p_j \rvert \le \lvert z_j \rvert$ for all $j$. By @lem:hart-tori we may make the $\lvert z_j \rvert$ larger, so that $\lvert z_j \rvert > 0$ for all $j$. Let $s \in \omega$ be the point $s_j = \log \lvert z_j \rvert$.

First, $s - h \in \omega$ for all $h \in [0, \infty)^n$. For $\Omega$ contains a polydisc with center 0, so there is a $q \in \mathbb{R}^n$ such that $\omega$ contains $q - h$ for all $h \in [0, \infty)^n$. Since $\omega$ is open, there are a small $\varepsilon > 0$ and an $s' \in \omega$ with $s = (1 - \varepsilon) s' + \varepsilon q$. So $s - h = (1 - \varepsilon) s' + \varepsilon (q - \frac1\varepsilon h)$ lies in the convex set $\omega$. So $\Omega$ contains each $p$ as above with $p_1 \cdots p_n \ne 0$.

Now let $p_j = 0$ exactly for $j$ in a set $J \ne \emptyset$. Consider the discs
$$ \varphi_\sigma(\zeta) , \qquad \text{with the coordinates } \sigma p_j \ (j \notin J) \ \text{ and } \ \sigma \zeta \lvert z_j \rvert \ (j \in J) , \qquad \sigma_0 \le \sigma \le 1 . $$
For $\lvert \zeta \rvert = 1$ no coordinate is 0, so these points lie in $\Omega$. For a small $\sigma_0 > 0$ the whole disc $\varphi_{\sigma_0}$ lies in the polydisc in $\Omega$ with center 0. By the continuity principle of @thm:plsh-pseudoconvex $p = \varphi_1(0) \in \Omega$. (For $\Omega = \mathbb{C}^n$ there is nothing to prove.)

With @thm:dhol-reinhardt we get: a pseudoconvex Reinhardt domain that contains 0 is a domain of holomorphy.
:::

::: solution exr:plsh-compute
1. Let $X = \lvert z \rvert^2$ and $Y = \lvert w \rvert^2$, so $\rho = X^2 + Y^2 + aXY - 1$. For $a > -2$ the quadratic form $X^2 + aXY + Y^2$ is positive for $X, Y \ge 0$ outside 0. So it is at least $c(X^2 + Y^2)$ with some $c > 0$, and $D_a$ is bounded. Along the real line through 0 and a boundary point $p$ the function $\rho + 1$ is $t^4$, so its derivative at $t = 1$ is $4 \ne 0$, and $d\rho \ne 0$ there. The function $\lvert z \rvert^4$ is $\lvert z^2 \rvert^2$. So by @eq:plsh-levi-map
$$ L_\rho = 4 \lvert z \rvert^2 \lvert s \rvert^2 + 4 \lvert w \rvert^2 \lvert t \rvert^2 + a \, \lvert ws + zt \rvert^2 . $$

2. The complex tangent vectors at $(z, w)$ are the multiples of $(-\rho_w, \rho_z)$, with $\rho_z = (2X + aY) \bar z$ and $\rho_w = (2Y + aX) \bar w$. The function `TangentMin` in `examples/N15/levi/` goes through a grid of boundary points and finds these least values:

| $a$ | Least value | Point $(\lvert z \rvert, \lvert w \rvert)$ |
| --- | --- | --- |
| $1$ | $1$ | $(1, 0)$ and $(0, 1)$ |
| $0$ | $0$ | $(1, 0)$ and $(0, 1)$ |
| $-\frac12$ | $-\frac12$ | $(1, 0)$ and $(0, 1)$ |

3. For $a \ge 0$ the Levi form is a sum of terms $\ge 0$, so $D_a$ is pseudoconvex. At $(1, 0)$ the vector $(0, 1)$ is a complex tangent vector, and the form there is $a$. So $D_a$ is not pseudoconvex for $-2 < a < 0$, and $D_0$ is not strongly pseudoconvex.

Let $a > 0$, and let $L_\rho = 0$ at a complex tangent vector $(s, t)$ at a boundary point. Then $zs = 0$, $wt = 0$ and $ws + zt = 0$. If $z \ne 0$ and $w \ne 0$, then $s = t = 0$. If $w = 0$, then $z \ne 0$, so $s = 0$ and $t = 0$. The case $z = 0$ is the same. Hence $D_a$ is strongly pseudoconvex for each $a > 0$.
:::

::: solution exr:plsh-removable
*Part 1.* First, $V < \infty$, and $V$ is upper semicontinuous. At points outside the closed set $E$ this is clear. Let $a \in E$ and $c > V(a)$. There is a ball around $a$ with $v < c' < c$ on its points outside $E$, and then $V \le c' < c$ on the whole ball.

We show the mean value inequality for small circles. Outside $E$ it is clear. Let $a \in E$, and let $B$ be a ball around $a$ on which $g$ is bounded and $V \le M$. We multiply $g$ by a small constant, so that $\lvert g \rvert < 1$ on $B$.

For $j \ge 1$ let $v_j = v + \frac1j \log \lvert g \rvert$ on $B \setminus E$ and $v_j = -\infty$ on $B \cap E$. Since $v \le M$ on $B \setminus E$, the function $v_j$ is upper semicontinuous. At points of $E$ the mean value inequality is trivial, and at the other points it holds for small circles. So $v_j \in \operatorname{PSH}(B)$, and $v_j \le V$.

Let $b \in B \setminus E$, and let $b + \tau w \in B$ for $\lvert \tau \rvert \le 1$. Then $v_j(b)$ is at most the mean of $v_j$, and so at most the mean of $V$ over the circle $b + e^{i\theta} w$. For $j \to \infty$ we have $v_j(b) \to v(b) = V(b)$.

Now let $a + \tau w \in B$ for $\lvert \tau \rvert \le 1$. Choose $a_k \to a$ with $a_k \notin E$ and $v(a_k) \to V(a)$. For large $k$ we can take $b = a_k$ with this $w$. The functions $M - V(a_k + e^{i\theta} w)$ are $\ge 0$, so Fatou's lemma gives
$$ V(a) \le \limsup_{k \to \infty} \frac{1}{2\pi} \int_0^{2\pi} V(a_k + e^{i\theta} w) \, d\theta \le \frac{1}{2\pi} \int_0^{2\pi} \limsup_{k \to \infty} V(a_k + e^{i\theta} w) \, d\theta . $$
Since $V$ is upper semicontinuous, the last integrand is at most $V(a + e^{i\theta} w)$.

*Part 2.* Let $V' \in \operatorname{PSH}(\Omega)$ with $V' = v$ outside $E$, and let $a \in E$. By @thm:hsev-identity $g$ is not 0 everywhere on a ball around $a$. So there is a complex line through $a$ on which $g$ is not 0 everywhere near $a$. The zeros of $g$ on this line are isolated. So all small circles around $a$ in this line do not meet $E$, and $V' = V$ on them. By part 3 of @prop:plsh-subharmonic the means over these circles tend to $V'(a)$ and to $V(a)$. So $V'(a) = V(a)$.

*Part 3.* Let $\Omega = \mathbb{C}$, $g(z) = z$ and $v(z) = -\log \lvert z \rvert$. This function is harmonic outside 0. It tends to $\infty$ at 0, so it has no upper semicontinuous extension with values in $[-\infty, \infty)$.
:::

::: solution exr:plsh-disc-boundary
1. Suppose that $p = \varphi(\zeta_0)$ is strongly pseudoconvex. By part 1 of @lem:plsh-strong there is a defining function $\rho$ near $p$ with a positive definite Levi form. Near $\zeta_0$ we have $\rho(\varphi(\zeta)) = 0$, so by @eq:plsh-levi-map
$$ 0 = \partial \bar\partial (\rho \circ \varphi)(\zeta) = L_\rho \bigl( \varphi(\zeta) ; \varphi'(\zeta) \bigr) . $$
Hence $\varphi' = 0$ near $\zeta_0$. By the identity theorem $\varphi$ is constant, a contradiction.

2. Let $\rho = \lvert z \rvert^2 + h(\lvert w \rvert^2) - 1$. For $t > 1$ the function $h$ is convex with $h' > 0$, so $h(t) \to \infty$, and the domain is bounded. Along the segment from a point of it to 0 the function $\rho$ does not increase, because $h$ is increasing. So the domain is connected. We have $\rho_z = \bar z$ and $\rho_w = h'(\lvert w \rvert^2) \bar w$. If $z = 0$ at a boundary point, then $h(\lvert w \rvert^2) = 1$. So $\lvert w \rvert > 1$ and $\rho_w \ne 0$. Hence $d\rho \ne 0$ on the boundary.

By @eq:plsh-levi-chi the Levi form of $\rho$ is $\lvert s \rvert^2 + \bigl( h'(\lvert w \rvert^2) + \lvert w \rvert^2 h''(\lvert w \rvert^2) \bigr) \lvert t \rvert^2 \ge 0$. So the domain is pseudoconvex by @thm:plsh-levi. For $\lvert z_0 \rvert = 1$ the disc $\zeta \mapsto (z_0, \zeta)$ lies in the boundary, since $h = 0$ for $\lvert \zeta \rvert < 1$.
:::

::: solution exr:plsh-worm
Write $\lambda = \log \lvert w \rvert^2$. For $w \ne 0$ let
$$ \rho(z, w) = \bigl\lvert z - e^{i\lambda} \bigr\rvert^2 - 1 + \eta(\lambda) = \lvert z \rvert^2 - 2 \operatorname{Re} \bigl( z e^{-i\lambda} \bigr) + \eta(\lambda) , $$
so that $W = \{ \rho < 0 \}$.

*Part 1.* For $x_2 > x_1 > \mu$ the slope of the chord of $\eta$ from $\mu$ to $x_2$ is at least the slope from $\mu$ to $x_1$, which is positive. So $\eta$ increases strictly on $[\mu, \infty)$ and tends to $\infty$. There is exactly one $a > \mu$ with $\eta(a) = 1$, and $\eta'(a) > 0$. For points of $W$ we have $\eta(\lambda) < 1$, so $\lvert \lambda \rvert < a$, and $\lvert z \rvert < 2$. Hence $W$ is bounded, and $e^{-a/2} \le \lvert w \rvert \le e^{a/2}$ on $\overline W$. So $\rho$ is of class $C^\infty$ near $\overline W$.

At a point with $\rho = 0$ suppose that $d\rho = 0$. We have $\partial_z \rho = \bar z - e^{-i\lambda}$, so $z = e^{i\lambda}$. Then $\rho = 0$ gives $\eta(\lambda) = 1$ and $\lambda = \pm a$. Since $\partial_w \lambda = \frac1w$,
$$ \partial_w \rho = \frac1w \Bigl( -2 \operatorname{Re} \bigl( -i z e^{-i\lambda} \bigr) + \eta'(\lambda) \Bigr) = \frac{\eta'(\pm a)}{w} \ne 0 , $$
because $z e^{-i\lambda} = 1$. This is a contradiction. So $d\rho \ne 0$ on $\{ \rho = 0 \}$. Then $\rho$ takes positive and negative values near each of these points, so $\partial W = \{ \rho = 0 \}$.

*Part 2.* Let $(z_0, w_0) \in \partial W$, and let $B$ be a ball around this point in $\{ w \ne 0 \}$. On $B$ there is a holomorphic branch $\ell = \log w^2$ with $\operatorname{Re} \ell = \lambda$ and $\operatorname{Im} \ell = 2 \arg w$. Let $m = e^{2 \arg w} > 0$. Then $e^{-i\ell} = m e^{-i\lambda}$, and $\lvert e^{-i\ell} \rvert = m$. So
$$ m \rho = \bigl\lvert z^2 e^{-i\ell} \bigr\rvert - 2 \operatorname{Re} \bigl( z e^{-i\ell} \bigr) + \eta(\operatorname{Re} \ell) \, e^{\operatorname{Im} \ell} . $$
The first term is the modulus of a holomorphic function, so it is plurisubharmonic. The second term is pluriharmonic. The function $\eta(x) e^y$ of $\xi = x + iy$ has
$$ 4 \partial \bar\partial \bigl( \eta(x) e^y \bigr) = \bigl( \eta''(x) + \eta(x) \bigr) e^y \ge 0 . $$
So it is subharmonic, and its composition with the holomorphic function $\ell$ is plurisubharmonic. Hence $m\rho \in \operatorname{PSH}(B)$, and $W \cap B = \{ m \rho < 0 \}$ is pseudoconvex by part 5 of @prop:plsh-operations. By part 2 of @cor:plsh-local $W$ is pseudoconvex.

*Part 3.* For $z = 0$ and $\lvert \lambda \rvert \le \mu$ we have $\rho = \eta(\lambda) = 0$. So $\partial W$ contains the annulus $\{ (0, w) : e^{-\mu/2} \le \lvert w \rvert \le e^{\mu/2} \}$. Its interior contains discs $\zeta \mapsto (0, w_0 + r \zeta)$, so by @exr:plsh-disc-boundary its interior points are not strongly pseudoconvex. By continuity of the Levi form the points on its two boundary circles are not strongly pseudoconvex either.
:::

::: solution exr:plsh-lean
```lean
import Mathlib.Analysis.SpecialFunctions.Integrals.PosLog

open Real

theorem log_norm_le_circleAverage {a : ℂ} (ha : a ≠ 0) {r : ℝ} (hr : 0 < r) :
    log ‖a‖ ≤ circleAverage (fun z => log ‖z‖) a r := by
  have h := circleAverage_log_norm_sub_const_eq_log_radius_add_posLog
    (a := 0) (c := a) (R := r) hr.ne'
  simp only [sub_zero] at h
  rw [h, posLog]
  have hn : 0 < ‖a‖ := norm_pos_iff.mpr ha
  have h1 : log (r⁻¹ * ‖a‖) = log ‖a‖ - log r := by
    rw [log_mul (inv_ne_zero hr.ne') hn.ne', log_inv]; ring
  have h2 := le_max_right 0 (log (r⁻¹ * ‖a‖))
  linarith
```

In Mathlib the logarithm of 0 is 0. For $a = 0$ the claim would be $0 \le \log r$, and this is false for $r < 1$. In our text $\log 0 = -\infty$, so the inequality at $a = 0$ is trivial.
:::
