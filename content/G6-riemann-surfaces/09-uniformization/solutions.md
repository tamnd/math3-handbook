---
title: Solutions
---

## Check yourself

::: answer chk:unfm-models
1. $z \mapsto e^z$ maps the strip onto $H$. So $z \mapsto \frac{e^z - i}{e^z + i}$ is such a map.
2. A holomorphic map $\mathbb{C} \setminus \{ 0 \} \to \mathbb{D}$ is bounded, so it has a removable singularity at $0$ and extends to a bounded entire function. So it is constant.
3. $z + 1$ has no fixed point. The map $- 1/z$ fixes exactly the points with $z^2 = -1$, and only $i$ is in $H$.
:::

::: answer chk:unfm-subharmonic
1. The mean of $|z|^2$ over the circle with centre $a$ and radius $s$ is $|a|^2 + s^2 \geq |a|^2$. On $|z| = \rho$ we have $u = \rho^2$, so $u_B = \rho^2$.
2. By the mean value property $|f(p)|$ is the modulus of the mean of $f$ on a small circle, which is at most the mean of $|f|$. This is the local test.
3. It gives a boundary point of $W'$. On a compact $X$ with $W = X$, $u = 1$ and $h = 0$ the condition on $\partial W = \varnothing$ holds, but $u \leq h$ is false.
:::

::: answer chk:unfm-perron
1. The constant $5$, since it is in $\mathcal{F}$.
2. Yes, by @prop:unfm-max-subharmonic and @prop:unfm-poisson-modification. It contains all constants, so the envelope is $\infty$.
3. $\omega_\Omega = \frac{\log(\rho/|z|)}{\log(\rho/r)}$. It tends to $1$ as $\rho \to \infty$.
:::

::: answer chk:unfm-green
1. $\log \left| \frac{z + i}{z - i} \right|$, from $z \mapsto \frac{z - i}{z + i}$ and $- \log |w|$ on $\mathbb{D}$.
2. $|b - a| = |a - b|$ and $|1 - \bar{a} b| = |1 - \bar{b} a|$, since the two numbers are conjugate.
3. The function $z$ is bounded and holomorphic on $X$, and not constant. By @lem:unfm-liouville, $X$ does not have small cutoffs. So @thm:unfm-green gives Green's function.
:::

::: answer chk:unfm-theorem
1. That $f_p$ is injective near $q$ is a part of the claim. The estimate works for a zero of any order $m \geq 1$, since $- m \log |z| \geq - \log |z|$ near $q$.
2. $G_p = - \log |f|$, by @prop:unfm-green-disc and the biholomorphic map $f$.
3. Part 1 of @prop:unfm-dipole. The closed form $\sigma - d(\frac{\chi}{z})$ is not $dS$. Otherwise there would be a function with one simple pole. It would be a map of degree $1$ from the torus to $\mathbb{P}^1$, that is, a biholomorphic map.
:::

::: answer chk:unfm-quotients
1. $\mathbb{D}$ in both cases. Both groups are free on more than one generator, so they are not abelian. The surfaces that are not hyperbolic have abelian groups.
2. The group is abelian. By @prop:unfm-list the abelian groups that occur are $1$, $\mathbb{Z}$ and $\mathbb{Z}^2$.
3. $\log \lambda = \frac{2 \pi^2}{\log 2} \approx 28.48$, so $\lambda = e^{2 \pi^2/\log 2}$.
:::

::: answer chk:unfm-metrics
1. The metric is $2 m_{\mathbb{D}}$. A constant factor $c$ does not change $\Delta \log \lambda$, and it divides $K$ by $c^2$. So $K = - \frac{1}{4}$.
2. $\cosh d = 1 + \frac{2}{2 \cdot 1 \cdot 2} = \frac{3}{2}$, so $d \approx 0.9624$.
3. The function $e^f$ does not take the value $0$, and not the value $1$, since $e^g \neq 0$. By @thm:unfm-picard it is constant. So the continuous function $f$ has values in a discrete set $c + 2 \pi i \mathbb{Z}$, and it is constant. The same holds for $g$.
:::

## Exercises

::: solution exr:unfm-automorphisms
1. Let $g(z) = az + b$. Then $g(T(z)) = az + a + b$ and $T(g(z)) = az + b + 1$. So $a = 1$, and $g$ is a translation.
2. Here $\Gamma$ consists of the maps $z \mapsto z + n$. Each automorphism has a lift $g(z) = az + b$ with $g \Gamma g^{-1} = \Gamma$. The map $g T g^{-1}$ is $z \mapsto z + a$, so $a \mathbb{Z} = \mathbb{Z}$ and $a = \pm 1$. With $w = e^{2 \pi i z}$ and $c = e^{2 \pi i b}$ the automorphisms are $w \mapsto cw$ and $w \mapsto c/w$ with $c \neq 0$. All of them are automorphisms.
:::

::: solution exr:unfm-green-examples
1. $G_a(0) = - \log |a|$. The curve $G_a = t$ is the preimage of the circle $|w| = e^{-t}$ under the Möbius map $\varphi(z) = \frac{z - a}{1 - \bar{a} z}$. The preimage is a circle or a line, and it lies in $\mathbb{D}$, so it is a circle.
2. Let $\sqrt{z}$ be the root with positive real part. It maps the region onto the right half-plane and $1$ to $1$. Then $s \mapsto \frac{s - 1}{s + 1}$ maps the half-plane onto $\mathbb{D}$ and $1$ to $0$. So $G_1(z) = \log \left| \frac{\sqrt{z} + 1}{\sqrt{z} - 1} \right|$.
:::

::: solution exr:unfm-curvature-examples
1. $\log \lambda = a \log |z|$ is harmonic, so $K = 0$.
2. $\Delta |z|^2 = 4$ and $\lambda^2 = e^{2 |z|^2}$, so $K = - 4 e^{- 2 |z|^2}$.
3. $\log \lambda = - \log \cos x$ has the second derivative $\frac{1}{\cos^2 x} = \lambda^2$, so $K = -1$. The metric is the pullback of $m_H$ by $z \mapsto i e^{iz}$.
:::

::: solution exr:unfm-classify
1. $\mathbb{D}$. If $\mathbb{C}$ or $\mathbb{P}^1$ covered the surface, then $\pi$ would be bounded and so constant.
2. $\mathbb{D}$. The surface is not compact, so a covering by $\mathbb{P}^1$ is impossible. A covering map $\pi \colon \mathbb{C} \to \mathbb{C} \setminus \mathbb{Z}$ would be a nonconstant entire function that omits $0$ and $1$, against @thm:unfm-picard.
3. $\mathbb{D}$. The genus is $3$ by @prop:brc-plane-curve-genus.
4. $\mathbb{C}$. The curve is biholomorphic to $\mathbb{C} \setminus \{ 0 \}$ by the coordinate $x$.
:::

::: solution exr:unfm-plane-not-disc
1. A biholomorphic map carries Green's functions to Green's functions. The disc has them by @prop:unfm-green-disc, and $\mathbb{C}$ has none by @prop:unfm-compact-no-green and @thm:unfm-green.
2. By @prop:unfm-models the automorphisms of $\mathbb{C}$ without fixed points are translations, and they commute. On $H \cong \mathbb{D}$ the maps $z + 1$ and $2z$ have no fixed points, but $2(z + 1) \neq 2z + 1$.
3. Let $\lambda \, |dz|$ be such a metric. The translations are isometries, so $\lambda$ is constant. The map $z \mapsto 2z$ changes $\lambda$ into $2 \lambda$. So $\lambda = 0$, which is not allowed. The disc has the metric $m_{\mathbb{D}}$ with this property.
:::

::: solution exr:unfm-smooth-subharmonic
1. Let $B = \{ |z| \leq \rho \}$ and $v = u - u_B + \varepsilon |z|^2$ on $B$. In $\operatorname{int} B$ we have $\Delta v \geq 4 \varepsilon > 0$. At a maximum in $\operatorname{int} B$ both second derivatives would be at most $0$. So the maximum is on $\partial B$, where $v = \varepsilon \rho^2$. So $u - u_B \leq \varepsilon \rho^2$ on $B$. Let $\varepsilon \to 0$.
2. For a real function $\Delta = 4 \, \partial_z \partial_{\bar{z}}$. First $\partial_{\bar{z}} \log(1 + f \bar{f}) = \frac{f \overline{f'}}{1 + f \bar{f}}$. Then
$$ \Delta \log(1 + |f|^2) = 4 \, \frac{f' \overline{f'} (1 + f \bar{f}) - f \overline{f'} f' \bar{f}}{(1 + f \bar{f})^2} = \frac{4 |f'|^2}{(1 + |f|^2)^2} . $$
3. By parts 1 and 2, $\log(1 + |f|^2)$ is subharmonic. On a compact surface it is constant. So its Laplacian is $0$, and $f' = 0$ in each chart.
:::

::: solution exr:unfm-no-green
1. Let $h$ be a positive harmonic function on $X \setminus \{ p \}$ with a logarithmic pole at $p$. Then $h \to \infty$ at $p$. Outside a small open disc round $p$ the set is compact, so $h$ has a minimum on $X \setminus \{ p \}$. By @prop:unfm-maximum $h$ is constant, a contradiction.
2. Let $h$ be a positive harmonic function on $\mathbb{C} \setminus \{ 0 \}$ with a logarithmic pole at $0$. The restriction of $h$ to $|z| < R$ is positive. The disc $|z| < R$ has Green's function $\log(R/|z|)$, by @prop:unfm-green-disc for $z/R$. It is the least such function, so $h(z) \geq \log(R/|z|)$ for each $R > |z|$. Then $h(z) = \infty$, a contradiction. The same argument works for each other pole.
:::

::: solution exr:unfm-flat-cylinder
1. With $w = e^z$ we have $|dw| = |w| \, |dz|$. So $m = \frac{|dw|}{|w|}$.
2. The length is $\frac{2 \pi r}{r} = 2 \pi$ for each $r$. The area is $\int_1^R \frac{2 \pi t \, dt}{t^2} = 2 \pi \log R$. With this metric $X$ is an infinite cylinder of circumference $2 \pi$.
3. Now $|dw| = 2 \pi |w| \, |dz|$, and $m = \frac{|dw|}{2 \pi |w|}$. So the metric depends on the choice of the covering map, and only a hyperbolic surface has a metric that is determined in this way.
:::

::: solution exr:unfm-constant-maps
1. Let $\pi \colon M \to X$ be the covering by a model. A holomorphic map $f \colon \mathbb{P}^1 \to X$ has a lift $\tilde{f} \colon \mathbb{P}^1 \to M$, which is holomorphic by @lem:unfm-cover. If $f$ is not constant, neither is $\tilde{f}$, so $M$ is compact by @prop:rsurf-onto. Then $M = \mathbb{P}^1$, and $X \cong \mathbb{P}^1$ by @prop:unfm-list.
2. Compose the map with $\mathbb{C} \to \mathbb{C}/\Lambda$. The surface is covered by $\mathbb{D}$, so the composition has a holomorphic lift $\mathbb{C} \to \mathbb{D}$, which is constant.
:::

::: solution exr:unfm-hyperbolic-maps
1. Let $\pi_X$ and $\pi_Y$ be the coverings by $\mathbb{D}$. The map $f \circ \pi_X$ has a holomorphic lift $F \colon \mathbb{D} \to \mathbb{D}$ with $\pi_Y \circ F = f \circ \pi_X$. Let $\tilde{\gamma}$ be a lift of $\gamma$ to $\mathbb{D}$. The covering maps keep lengths. So $\gamma$ has the length of $\tilde{\gamma}$, and $f \circ \gamma = \pi_Y \circ F \circ \tilde{\gamma}$ has the length of $F \circ \tilde{\gamma}$. This is at most the length of $\tilde{\gamma}$ by @prop:unfm-hyperbolic-metric.
2. The covering map is $w = e^{2 \pi i z}$ on $H$, by @ex:unfm-rings. With $y = \operatorname{Im} z$ we have $|w| = e^{-2 \pi y}$, so $\log(1/|w|) = 2 \pi y$, and $|dw| = 2 \pi |w| \, |dz|$. So the given metric pulls back to $\frac{|dz|}{y} = m_H$.
3. The length is $\frac{2 \pi r}{r \log(1/r)} = \frac{2 \pi}{\log(1/r)}$, which tends to $0$.
:::

::: solution exr:unfm-prove-perron
1. Take $v_n \in \mathcal{F}$ with $v_n(x_0) \to s(x_0)$ and $w_n = (\max(v_1, \dots, v_n))_B$. By the two properties of a Perron family $w_n \in \mathcal{F}$, so $w_n \leq s$. The maxima increase with $n$, and so do the functions $w_n$, by @prop:unfm-poisson-modification. Since $v_n(x_0) \leq w_n(x_0) \leq s(x_0)$, the limit at $x_0$ is $s(x_0)$.
2. By Harnack's principle $w$ is harmonic, since $w(x_0) < \infty$. Let $x_1 \in \operatorname{int} B$ and $v_n' \in \mathcal{F}$ with $v_n'(x_1) \to s(x_1)$. Put $w_n' = (\max(v_1, \dots, v_n, v_1', \dots, v_n'))_B$. It increases to a function $w'$ with $w \leq w' \leq s$ and $w'(x_1) = s(x_1)$. Since $w'(x_0) \leq s(x_0) < \infty$, $w'$ is harmonic. The harmonic function $w' - w \geq 0$ is $0$ at $x_0$, so it is $0$ by @prop:unfm-maximum. So $w(x_1) = s(x_1)$.
3. If $s(x_0) < \infty$ for one point of $\operatorname{int} B$, then $s$ is harmonic on $\operatorname{int} B$ by part 2. Otherwise $s = \infty$ on $\operatorname{int} B$. So both $\{ s < \infty \}$ and $\{ s = \infty \}$ are open. Since $W$ is connected, one of them is $W$.
:::

::: solution exr:unfm-prove-uniformization
1. Near each point there is a holomorphic $F$ with $|F| = e^{-G_p}$: off $p$ take $e^{- (G_p + i G_p^*)}$ with a conjugate function on a disc, and near $p$ take $z e^{- (k + i k^*)}$ with $k = G_p + \log |z|$. Two such functions on a connected set differ by a constant factor of modulus $1$. So the germs of these functions form a covering space of $X$. As $X$ is simply connected, it has a section. The section gives $f_p$. We have $|f_p| < 1$, since $G_p > 0$.
2. Let $a = f_p(q)$, $F = \frac{f_p - a}{1 - \bar{a} f_p}$, $h = - \log |F|$, and let $Z$ be the zero set of $F$. Let $v \in \mathcal{F}_q$ and $\varepsilon > 0$. Then $v - (1 + \varepsilon) h$ tends to $- \infty$ at $q$, for any order $m \geq 1$ of the zero, and at the other points of $Z$. It is negative outside a compact set. By the comparison principle it is at most $0$. So $G_q \leq h$. At $p$ this says $G_q(p) \leq - \log |a| = G_p(q)$. Exchange $p$ and $q$ to get equality.
3. The harmonic function $h - G_q \geq 0$ on $X \setminus Z$ is $0$ at $p$, so it is $0$. So $h$ is finite off $q$, and $Z = \{ q \}$. That is, $f_p$ takes the value $a$ only at $q$. This holds for each $q \neq p$, and the value $0$ is taken only at $p$. So $f_p$ is injective, and $X$ is biholomorphic to $f_p(X) \subseteq \mathbb{D}$. This is a simply connected region different from $\mathbb{C}$. By @thm:rmt-riemann-mapping it is biholomorphic to $\mathbb{D}$.
:::

::: solution exr:unfm-prove-picard
1. Let $f$ omit $a \neq b$. Then $\frac{f - a}{b - a}$ is a map $\mathbb{C} \to \mathbb{C} \setminus \{ 0, 1 \}$. This surface has a nonabelian group, so it is covered by $\mathbb{D}$. The lift $\mathbb{C} \to \mathbb{D}$ is holomorphic, since the covering map is locally biholomorphic, and it is constant by Liouville's theorem. So $f$ is constant.
2. A fixed point of $f$ is one of $f \circ f$, so $f$ has none, and $h$ is entire. It omits $0$, and it omits $1$, since $f(f(z)) = f(z)$ would make $f(z)$ a fixed point of $f$. So $h$ is a constant $c \neq 0, 1$, and
$$ f(f(z)) - z = c \, (f(z) - z) . $$
The derivative gives $f'(z) \, (f'(f(z)) - c) = 1 - c \neq 0$. So $f'$ has no zero, and $f'(f(z))$ is never $c$. The entire function $f' \circ f$ omits $0$ and $c$, so it is constant. The function $f$ is not constant, since a constant has a fixed point. So $f(\mathbb{C})$ is open, and $f'$ is constant on it, hence everywhere. So $f(z) = a z + b$. Without a fixed point, $a = 1$ and $b \neq 0$.
:::

::: solution exr:unfm-curvature-comparison
1. The metric $\lambda_r \, |dz|$ on $|z| < r$ is the pullback of $m_{\mathbb{D}}$ by $z \mapsto z/r$, so it has the curvature $-1$. On $|z| \leq r$ the function $\lambda$ is bounded, and $\lambda_r \to \infty$ as $|z| \to r$. So $\lambda/\lambda_r$ has a maximum at a point $z_0$. There
$$ 0 \geq \Delta \log \lambda - \Delta \log \lambda_r = - K \lambda^2 - \lambda_r^2 \geq \lambda^2 - \lambda_r^2 . $$
So $\lambda \leq \lambda_r$ at $z_0$, and then on $|z| < r$. Let $r \to 1$.
2. Let $m_1 = \lambda_1 \, |dz|$ and $m_2 = \lambda_2 \, |dz|$ be two such metrics. By @eq:unfm-metric-change the quotient $\lambda_1/\lambda_2$ is a function on $X$. At its maximum $0 \geq \Delta \log \lambda_1 - \Delta \log \lambda_2 = \lambda_1^2 - \lambda_2^2$. So $\lambda_1 \leq \lambda_2$ there, and then on $X$. Exchange the metrics to get $\lambda_1 = \lambda_2$.
:::

::: solution exr:unfm-exhaustion
1. By @thm:unfm-uniformization for $\Omega_n$, a surface with a Green's function, there is a biholomorphic $g_n \colon \Omega_n \to \mathbb{D}$. After an automorphism of $\mathbb{D}$ we have $g_n(p) = 0$. Let $c$ be its derivative at $p$ in the chart $z$. Since $g_n$ is injective, $c \neq 0$. Put $f_n = g_n/c$ and $R_n = 1/|c|$. The map $F = f_{n + 1} \circ f_n^{-1}$ from $|w| < R_n$ to $|w| < R_{n + 1}$ has $F(0) = 0$ and $F'(0) = 1$. By the Schwarz lemma for $F(R_n \zeta)/R_{n + 1}$ we get $R_n/R_{n + 1} \leq 1$.
2. Fix $m$. For $n \geq m$ the map $F_n = f_n \circ f_m^{-1}$ on $|\zeta| < R_m$ satisfies the conditions with $R = R_m$. So these maps are bounded on each disc $|\zeta| \leq \rho < R_m$ by one number. By @thm:rmt-montel a subsequence converges uniformly on compact sets, and so does the sequence of the $f_n$ on $\Omega_m$. Do this for $m = 1, 2, \dots$, each time with a subsequence of the last one, and take the diagonal sequence. It converges uniformly on compact subsets of each $\Omega_m$, and each compact subset of $X$ is in some $\Omega_m$. The limit $f$ has the derivative $1$ at $p$, so it is not constant on any $\Omega_m$. By @cor:argp-univalent-limits it is injective on each $\Omega_m$, so it is injective on $X$.
3. A closed path in $X$ is a compact set, so it lies in some $\Omega_m$ and is contractible there. So $X$ is simply connected, and it is biholomorphic to the simply connected region $f(X) \subseteq \mathbb{C}$. This is $\mathbb{C}$, or by @thm:rmt-riemann-mapping it is biholomorphic to $\mathbb{D}$.
:::

::: solution exr:unfm-algebraic-functions
1. Let $\pi \colon M \to X$ and $\Gamma$ be as in @thm:unfm-quotients. Let $x(t)$ and $y(t)$ be the compositions of the meromorphic functions $x$ and $y$ on $X$ with $\pi$. They satisfy $F = 0$, and they are invariant since $\pi \circ g = \pi$ for $g \in \Gamma$.
2. In genus $0$ we have $M = X = \mathbb{P}^1$, so $x(t)$ and $y(t)$ are rational functions (@prop:rsurf-sphere-functions). In genus $1$ we have $M = \mathbb{C}$ and a lattice $\Gamma$, so they are elliptic functions.
3. Suppose that $x(t)$ is not constant. For $t$ outside a set $E$ without limit points in $\mathbb{C}$, $(x(t), y(t))$ is a point of the open set $X_0 \subset X$ of @thm:brc-algebraic-function, where $x$ is a local coordinate. This gives a map $\varphi \colon \mathbb{C} \setminus E \to X$. It is holomorphic, since $x \circ \varphi = x(t)$ is holomorphic there. Let $t_0 \in E$. As $t \to t_0$, $x(t)$ tends to a point $x_0 \in \mathbb{P}^1$. The preimage in $X$ of a small disc round $x_0$ is a finite union of disjoint coordinate discs. So $\varphi$ maps a punctured disc round $t_0$ into one of them. In its coordinate $\varphi$ is bounded, so the singularity at $t_0$ is removable. So $\varphi$ extends to a holomorphic map $\mathbb{C} \to X$. As $X$ is hyperbolic, $\varphi$ has a lift $\mathbb{C} \to \mathbb{D}$ and is constant. Then $x(t)$ is constant, a contradiction. So $x(t)$ is a constant $c$. The polynomial $F(c, y)$ is not $0$, since $F$ is irreducible of positive degree in $y$ and $x - c$ does not divide it. So $y(t)$ has only finitely many values, and it is constant.
:::

::: solution exr:unfm-compute
1. The values are $0.7012$ for the disc and $0.7644$ for the square. Green's function of the square with the pole $0$ is positive on $\mathbb{D}$ and has a logarithmic pole at $0$. Green's function of $\mathbb{D}$ is the least such function, so it is not larger.
2. The values are $0.9446$, $1.6296$ and $2.3168$. Each time the radius is doubled, the value grows by about $\log 2$. This agrees with $\log(R/|z|)$ for $R = n/2$ and $|z| = 4$. The values do not stay bounded, as $\mathbb{C}$ has no Green's function.
:::

::: solution exr:unfm-lean
Both statements are in Mathlib.

```lean
import Mathlib.Analysis.Complex.CoveringMap

example : IsCoveringMap
    (fun z : ℂ ↦ (⟨Complex.exp z, z.exp_ne_zero⟩ : {z : ℂ // z ≠ 0})) := by
  exact Complex.isCoveringMap_exp

example (z w : ℂ) : Complex.exp z = Complex.exp w ↔
    ∃ n : ℤ, z = w + n * (2 * Real.pi * Complex.I) := by
  exact Complex.exp_eq_exp_iff_exists_int
```
:::
