---
title: Solutions
---

## Check yourself

::: answer chk:rsurf-many-valued
1. Along the loop $\log z$ gains $2 \pi i$, so $z^{1/3} = e^{(\log z)/3}$ gains the factor $e^{2 \pi i/3}$. After three turns the factor is $e^{2 \pi i} = 1$.
2. It is the graph $z = w^3$ over the $w$-plane, three sheets over $z \neq 0$ that meet over $0$. The map $(z, w) \mapsto w$ is continuous, with the continuous inverse $w \mapsto (w^3, w)$.
3. The loop is homotopic to $\gamma^2$. So $\sqrt{z}$ returns to itself, since $(-1)^2 = 1$, and $\log z$ gains $4 \pi i$.
:::

::: answer chk:rsurf-charts
1. The transition map $z \mapsto 2z + 1$ is holomorphic with the holomorphic inverse $(w - 1)/2$. The map $f(z) = z |z|$ has $\partial f/\partial \bar{z} = z^2/(2|z|) \neq 0$ for $z \neq 0$, so it is not holomorphic.
2. Here $u = x^2 - y^2$ and $v = 2xy$, with Jacobian determinant $4x^2 + 4y^2 = 4|z|^2$. At $1 + i$ it is $8$, and $|f'(z)|^2 = |2 + 2i|^2 = 8$.
3. Let $\psi$ be such a chart and $\varphi'$ a chart of the maximal atlas. Near a point, take a chart $\varphi$ of $\mathcal{A}$. Then $\psi \circ \varphi'^{-1} = (\psi \circ \varphi^{-1}) \circ (\varphi \circ \varphi'^{-1})$ there, a composite of holomorphic maps.
:::

::: answer chk:rsurf-first-examples
1. The domain is $\varphi_1(\mathbb{P}^1 \setminus \{ 0, 1 \}) = \mathbb{C} \setminus \{ 1 \}$, and $\psi(\varphi_1^{-1}(w)) = 1/(1/w - 1) = w/(1 - w)$. It also holds at $w = 0$, the point $\infty$. It is a Möbius map, holomorphic with inverse $u/(1 + u)$.
2. The shortest vectors have length $1$, so $\varepsilon = 1/2$. Near $0.45$ both discs contain the point, and the transition map is $z \mapsto z$. The point $-0.45 + 0.2 i$ lies in $D(0, 1/2)$, and $0.55 + 0.2 i$ lies in $D(0.9, 1/2)$, so there the map is $z \mapsto z + 1$.
3. The function $[z] \mapsto \operatorname{Im} z$ is well defined, continuous and unbounded on $\mathbb{C}/\mathbb{Z}$.
:::

::: answer chk:rsurf-functions
1. The zeros $\pm i$ have order $1$, the pole $0$ has order $-1$, and $\operatorname{ord}_\infty f = 1 - 2 = -1$. The sum is $1 + 1 - 1 - 1 = 0$.
2. The function $f \circ \pi$ is meromorphic and $\Lambda$-periodic, so the integrals over opposite sides cancel and the integral is $0$. By the residue theorem it is $2 \pi i$ times the residue at the one simple pole inside, which is not $0$. This is @cor:ell-no-order-one.
3. The function $z$ on $\mathbb{D}$ is holomorphic and not constant. The disc is not compact.
:::

::: answer chk:rsurf-maps
1. $F(z) = (z + \frac{1}{2})^2 - \frac{1}{4}$. With the chart $u = z + \frac{1}{2}$ at $p$ and the chart $w = F + \frac{1}{4}$ at $F(p) = -\frac{1}{4}$, the map reads $w = u^2$. Since $F'(z) = 2z + 1$, $k = 2$ at $-\frac{1}{2}$ and $k = 1$ elsewhere.
2. $T(z) = 1/(1 - z)$. Then $T^2(z) = (z - 1)/z$ and $T^3(z) = z$, while $T \neq \mathrm{id}$ and $T^2(0) = \infty$.
3. Its derivative $e^z$ never vanishes, so $k = 1$ everywhere, and $e^{z + 2 \pi i} = e^z$.
:::

::: answer chk:rsurf-affine-curves
1. $F = xy - 1$ has $F_x = y$ and $F_y = x$, which vanish together only at $(0, 0)$, where $F = -1$. On the curve $x \neq 0$ and $y = 1/x$, so $(x, y) \mapsto x$ is a homeomorphism onto $\mathbb{C} \setminus \{ 0 \}$. The curve is biholomorphic to $\mathbb{C} \setminus \{ 0 \}$.
2. $F_y = 2y$ and $F_x = -3x^2 + 3$ vanish at $(\pm 1, 0)$. Since $x^3 - 3x + 2 = (x - 1)^2 (x + 2)$, only $(1, 0)$ lies on the curve, and it is the one singular point.
3. $dy/dx = 5x^4/(2y) = 40/\sqrt{31}$. With $x = 1 + t$, $(1 + t)^5 - 1 = 5t + 10 t^2 + \cdots = y^2$ gives $x = 1 + y^2/5 - 2y^4/25 + O(y^6)$.
:::

::: answer chk:rsurf-projective-curves
1. For the Fermat curve, $z = 0$ gives $x^d + y^d = 0$, so the $d$ points $(1 : \eta : 0)$ with $\eta^d = -1$. For the Klein quartic, $z = 0$ gives $x^3 y = 0$, so the points $(1 : 0 : 0)$ and $(0 : 1 : 0)$.
2. The partial derivatives $y$, $x$ and $-2z$ vanish together only at $0$. The point $(t^2 : 1 : t)$ lies on the conic, and $z/y$ recovers $t$. A point with $y \neq 0$ is $(z^2 : 1 : z)$ when scaled to $y = 1$, and a point with $y = 0$ has $z = 0$, so it is $(1 : 0 : 0)$.
3. Over $\mathbb{F}_2$, $a^3 = a$ and $-1 = 1$, so the equation reads $x + y + z = 0$. Its points are $(1 : 1 : 0)$, $(1 : 0 : 1)$ and $(0 : 1 : 1)$, three in all.
:::

::: answer chk:rsurf-genus
1. $g(\mathbb{P}^1) = 0$ with $H_1 = 0$, and the torus has genus $1$ with $H_1 \cong \mathbb{Z}^2$.
2. $V - E + F = 6 - 12 + 8 = 2 = 2 - 2 \cdot 0$.
3. The branch points are the three roots and $\infty$, so $\chi = 2 \cdot 2 - 4 = 0$ and the genus is $1$.
:::

::: solution exr:rsurf-sphere-transition
1. Both images are $\mathbb{C} \setminus \{ 0 \}$, and the transition map is $z \mapsto 1/z$.
2. It is holomorphic on $\mathbb{C} \setminus \{ 0 \}$ and is its own inverse.
3. The transition map from $\bar{z}$ to $1/z$ is $w \mapsto 1/\bar{w}$, which has $\partial/\partial \bar{w} = -1/\bar{w}^2 \neq 0$. So it is not holomorphic.
:::

::: solution exr:rsurf-liouville
1. $|f|$ is continuous on the compact space $\mathbb{P}^1$, so it is bounded.
2. The restriction to $\mathbb{C}$ is a bounded entire function, so it is a constant $c$ by @thm:cif-liouville. By continuity $f(\infty) = c$ as well.
:::

::: solution exr:rsurf-order-rational
1. $f = (z - 1)(z + 1)/z^3$, so $\operatorname{ord}_1 f = \operatorname{ord}_{-1} f = 1$ and $\operatorname{ord}_0 f = -3$. All other points of $\mathbb{C}$ have order $0$.
2. $f(1/w) = (w^{-2} - 1) w^3 = w (1 - w^2)$, so $\operatorname{ord}_\infty f = 1$, which is $3 - 2$, the degree of the denominator minus the degree of the numerator.
3. $1 + 1 - 3 + 1 = 0$.
:::

::: solution exr:rsurf-torus-orders
1. By @prop:ell-wp-laurent, $\wp(z) = z^{-2} + O(z^2)$, so $\operatorname{ord}_{[0]} \wp = -2$ and $\operatorname{ord}_{[0]} \wp' = -3$.
2. $\wp$ is even, so $\wp'$ is odd. For a half period $\omega/2$, $\wp'(\omega/2) = -\wp'(-\omega/2) = -\wp'(\omega/2 - \omega) = -\wp'(\omega/2)$, so $\wp'(\omega/2) = 0$. By @thm:ell-zeros-poles, $\wp'$ has three zeros in a period parallelogram counted with order, as many as its poles. The three half periods are distinct points of $\mathbb{C}/\Lambda$, so each is a simple zero.
3. $1 + 1 + 1 - 3 = 0$.
:::

::: solution exr:rsurf-circle
1. $F_x = 2x$ and $F_y = 2y$ vanish together only at $(0, 0)$, where $F = -1$.
2. Put $t = x + iy$. Then $t (x - iy) = x^2 + y^2 = 1$, so $t \neq 0$ and $x - iy = 1/t$. Solving gives the formula for $x$ and $y$. Conversely these $x, y$ satisfy $x^2 + y^2 = ((t + t^{-1})^2 - (t - t^{-1})^2)/4 = 1$.
3. A polynomial in $x$ and $y$ is holomorphic on $C$, since in the chart $x$ the coordinate $y$ is a holomorphic function of $x$, and the same holds in the chart $y$. So $x + iy$ is holomorphic, and it is bijective, so it is biholomorphic by Section 1.5. Here $C$ is connected: the inverse in part 2 is continuous, so $C$ is the continuous image of $\mathbb{C} \setminus \{ 0 \}$.
:::

::: solution exr:rsurf-fermat
1. The partial derivatives $d x^{d-1}$, $d y^{d-1}$ and $-d z^{d-1}$ vanish together only at $0$. At infinity, $x^d + y^d = 0$ gives the $d$ points $(1 : \eta : 0)$ with $\eta^d = -1$.
2. $y^d = 1 - x^d$ is not $0$, so it has $d$ distinct roots $\zeta^k y$.
3. Near $x = 1$, $1 - x^d = (1 - x) u(x)$ with $u(1) = d \neq 0$. So $y = (1 - x)^{1/d} u(x)^{1/d}$, where $u^{1/d}$ has a holomorphic branch on a small disc. Along the loop the first factor gains $e^{2 \pi i/d}$, so $y$ returns as $\zeta y$. The affine points with $x^d \neq 1$ form a covering of $\mathbb{C}$ minus the $d$-th roots of unity with $d$ sheets, by @thm:rsurf-affine-curve. The loop permutes the sheets cyclically, so this open set $C^\circ$ is connected. Each of the finitely many other points of $C$ lies in a chart in which $C^\circ$ is the complement of a finite set, so it lies in the closure of $C^\circ$. So $C$ is the closure of a connected set, and it is connected.
:::

::: solution exr:rsurf-infinity
1. Let $a$ be the leading coefficient of $h$. Then $v^2 = h(x)/x^{2m} = u^{2m} h(1/u) = k(u)$, a polynomial. For $n = 2m$, $k(0) = a$. For $n = 2m - 1$, $k(u) = u (a + O(u))$. The nonzero roots of $k$ are the inverses of the nonzero roots of $h$, and $0$ is a simple root for odd $n$. So $k$ has distinct roots, and $v^2 = k(u)$ is a smooth curve $C'$ by @prop:rsurf-hyperelliptic-chart.
2. Over $u = 0$ we need $v^2 = k(0)$. For odd $n$ this is $v = 0$, one point. For even $n$ it is $v = \pm \sqrt{a}$, two points.
3. Both $C$ and $C'$ are Hausdorff, so it remains to separate an added point $P$ from a point $Q$ of $C$ with $x(Q) = x_0$. Take $\{ |x - x_0| < 1 \}$ about $Q$ and $\{ |u| < r \}$ about $P$, with $r < 1/(|x_0| + 1)$. On the second set $|x| > |x_0| + 1$, so the two sets are disjoint. Two added points both lie in $C'$.
:::

::: solution exr:rsurf-compact-onto
1. $F$ is not constant near any point, since a locally constant map on the connected $X$ is constant (Section 1.5). So near each $p$ it reads $z \mapsto z^k$ in charts with $k \ge 1$, and it maps each small disc about $p$ onto a disc about $F(p)$. So $F(X)$ is open.
2. $F(X)$ is compact, so it is closed in the Hausdorff space $Y$. It is open and not empty, and $Y$ is connected, so $F(X) = Y$, and $Y$ is compact.
3. By @prop:rsurf-meromorphic-maps the function is a holomorphic map to $\mathbb{P}^1$ that is not constant. By part 2 it takes the values $0$ and $\infty$.
:::

::: solution exr:rsurf-klein-points
1. The line $z = 0$ meets $C$ in $x^3 y = 0$, the points $(1 : 0 : 0)$ and $(0 : 1 : 0)$. The line $x = 0$ gives $(0 : 1 : 0)$ and $(0 : 0 : 1)$, and the line $y = 0$ gives $(1 : 0 : 0)$ and $(0 : 0 : 1)$.
2. Over $\mathbb{F}_2$ and $\mathbb{F}_3$, $a^3 = a$, so on rational points $F$ takes the values of $xy + yz + zx$. Over $\mathbb{F}_2$ the three coordinate points give $0$, while $(1 : 1 : 0)$, $(1 : 0 : 1)$, $(0 : 1 : 1)$ and $(1 : 1 : 1)$ give $1$. So there are $3$ points. Over $\mathbb{F}_3$ the zeros are the three coordinate points and $(1 : 1 : 1)$, since $3 = 0$. A point with exactly one zero coordinate gives a product of two units, which is not $0$. A point $(1 : b : c)$ with $bc \neq 0$ needs $b + bc + c = 0$, and only $b = c = 1$ works. So there are $4$ points, as the program finds.
3. $F(y, z, x) = y^3 z + z^3 x + x^3 y = F(x, y, z)$.
:::

::: solution exr:rsurf-pole-orders
1. In the chart $y$, $x - 1 = y^2/5 + O(y^4)$, so $\operatorname{ord}_{(1, 0)} (x - 1) = 2$ and $\operatorname{ord}_{(1, 0)} y = 1$.
2. At $(u, v) = (0, 0)$ the chart is $v$, and $u = v^2 + O(v^{12})$, so $\operatorname{ord}_\infty u = 2$. Then $x = 1/u$ has order $-2$, and $y = v/u^3$ has order $1 - 6 = -5$.
3. $x^i$ has a pole of order $2i$ and $x^i y$ one of order $2i + 5$. These give every order except $1$ and $3$.
:::

::: solution exr:rsurf-irreducible
1. On $C \cap U_z \cap U_x$ the ratio $x/z = t$ is not $0$, and $z/x = 1/t$, a holomorphic function of $t$ there.
2. $F_x = G_x H + G H_x$, and in the same way for $y$ and $z$. All terms vanish where $G = H = 0$.
3. Choose coordinates in which $(0 : 0 : 1)$ lies on neither curve. Then $G$ and $H$ have the terms $c z^{\deg G}$ and $c' z^{\deg H}$ with $c, c' \neq 0$. Their resultant in $z$ is a homogeneous polynomial in $x, y$ of degree $\deg G \deg H \ge 1$, or $0$. In both cases it has a zero $(a, b) \neq (0, 0)$. Then $G(a, b, z)$ and $H(a, b, z)$ have a common root $c$, since their leading coefficients are not $0$. So $(a : b : c)$ is a common zero, and by part 2 a singular point of $C$. A smooth $F$ is therefore irreducible.
:::

::: solution exr:rsurf-klein-mod-p
1. If $x = 0$, then $F_x = z^3$ gives $z = 0$, and $F_z = y^3$ gives $y = 0$; the cyclic shift handles $y = 0$ and $z = 0$. If $xyz \neq 0$, multiplying $z^3 = -3x^2 y$, $x^3 = -3y^2 z$ and $y^3 = -3z^2 x$ gives $28 (xyz)^3 = 0$. This is impossible unless $p$ divides $28$.
2. $F = 2 + 32 + 64 = 98$, $F_x = 6 + 64 = 70$, $F_y = 1 + 48 = 49$ and $F_z = 8 + 48 = 56$, all divisible by $7$.
3. $(2 : 4 : 1) = (2 : 4 : 8) = 2 \cdot (1 : 2 : 4)$ modulo $7$.
:::

::: solution exr:rsurf-aut-c
1. $F^{-1}$ is continuous, so $F^{-1}(\{ |w| \le R \})$ is compact and lies in some disc $|z| \le R'$. For $|z| > R'$, $|F(z)| > R$.
2. For small $w \neq 0$, $F(1/w) \neq 0$ by part 1, so $g(w) = 1/F(1/w)$ is holomorphic, and $g(w) \to 0$ as $w \to 0$. By @thm:laur-riemann-removable, $g$ extends with $g(0) = 0$. So $F$ extended by $F(\infty) = \infty$ is holomorphic in the chart $1/z$.
3. By @prop:rsurf-meromorphic-maps, $F$ is a meromorphic function on $\mathbb{P}^1$, so it is rational by @prop:rsurf-sphere-functions. It has no pole in $\mathbb{C}$, so it is a polynomial, and it is not constant. If its degree were at least $2$, then $F'$ would have a zero $z_0$, and $F$ would have multiplicity at least $2$ at $z_0$. By @thm:rsurf-local-normal-form, $F$ would not be injective. So $F(z) = a z + b$ with $a \neq 0$.
:::

::: solution exr:rsurf-triangulable
1. A holomorphic map is smooth as a map of $\mathbb{R}^2$, so the atlas is smooth. The derivative of a chart inverse is multiplication by a nonzero complex number, which is injective.
2. By @thm:pou-triangulation, $X$ has a smooth triangulation. It is locally finite and $X$ is compact, so it has finitely many triangles.
3. Orient each triangle by a positive chart. Two triangles with a common edge induce opposite directions on it, since the orientation of $X$ is the same on both sides. So in the word of the triangles each letter appears once with exponent $1$ and once with $-1$, and pasting keeps this. The word is orientable, so $X$ is $S^2$ or $M_g$ by @thm:cw-classification.
:::

::: solution exr:rsurf-rado
1. Let $\mathcal{U}$ be the family of the connected components of the sets $f^{-1}(V)$, for rational discs $V$, that have a countable base. First, $\mathcal{U}$ is a base. Given $y$ and a neighbourhood $W$, take a relatively compact coordinate disc $W' \subseteq W$ about $y$ whose boundary misses the discrete fibre $f^{-1}(f(y))$. Take a rational disc $V \ni f(y)$ that misses the compact set $f(\partial W')$. The component of $f^{-1}(V)$ through $y$ is connected and misses $\partial W'$, so it lies in $W'$ and has a countable base. Second, a set $U_0 \in \mathcal{U}$ meets only countably many members of $\mathcal{U}$. For each $V$, the open set $U_0 \cap f^{-1}(V)$ of $U_0$ has countably many components. Since $Y$ is connected, each member of $\mathcal{U}$ is joined to a fixed $U_0$ by a finite chain of members that meet in turn. So $\mathcal{U}$ is countable.
2. This is granted.
3. Since $X$ is connected, so is $X \setminus D$. Locally $u = \operatorname{Re} h$ with $h$ holomorphic, and $\partial u = \frac{1}{2} h' \, dz$, so $\partial u$ is holomorphic. It is not $0$, since $u$ is not constant. On the universal cover $\tilde{Y}$ of $X \setminus D$ its integral from a base point is a holomorphic function that is not constant. Its fibres are discrete by the identity theorem. By part 1, $\tilde{Y}$ has a countable base, and so has its image $X \setminus D$ under the open covering map. Adding a coordinate disc about $D$ gives a countable base of $X$.
:::

::: solution exr:rsurf-polynomial-inverse
1. $F = P(w) - z$ has $F_z = -1 \neq 0$, so $X$ is smooth. The map $(z, w) \mapsto w$ has the holomorphic inverse $w \mapsto (P(w), w)$, and on $X$, $P(w) = z$.
2. A multiple root $w$ of $P(w) - z$ has $P'(w) = 0$, so $z$ is a critical value. Otherwise there are $n$ distinct roots.
3. $P(w) - P(w_0) = (w - w_0)^k g(w)$ with $g(w_0) \neq 0$. Then $s = (w - w_0) g(w)^{1/k}$ is a local coordinate in $w$ with $z - P(w_0) = s^k$. Inverting, $w - w_0$ is a power series in $s$ with first coefficient $g(w_0)^{-1/k}$, and $s$ is a $k$-th root of $z - P(w_0)$.
4. $P'(w) = 3w^2 - 3$ vanishes at $\pm 1$, with the critical values $P(1) = -2$ and $P(-1) = 2$. Over $z = 2$ the roots are $-1$, double, and $2$. Near $-1$, $w + 1$ is a series in $(z - 2)^{1/2}$, so a small loop around $2$ swaps the two values near $-1$ and fixes the value near $2$. The same holds at $-2$.
:::

::: solution exr:rsurf-compute
1. The loop $|x - 1| = 1/2$ encloses only the root $1$, since the other fifth roots of unity are at distance at least $2 \sin(\pi/5) > 1/2$ from it. The program returns $-y_0 = -i \sqrt{31/32}$, up to the tolerance.
2. On $|x| \ge 2$, $y = x^{5/2} (1 - x^{-5})^{1/2}$, where the second factor has a single-valued branch, since $|x^{-5}| < 1$. Once around, $x^{5/2}$ gains the factor $e^{5 \pi i} = -1$. The program returns $-\sqrt{31}$.
3. Each root is a simple root of $x^5 - 1$, so each small loop swaps the two values. The large loop is the product of the five small loops, five swaps, which is one swap. It is also a small loop around $\infty$, so $\infty$ is a branch point too, the one point over $x = \infty$ of Section 1.7.
:::

::: solution exr:rsurf-lean
The lemma gives $c$ and an equation between $f$ and the constant function with value $c$. Then `congrFun` evaluates this equation at each point.

```lean
import Mathlib.Geometry.Manifold.Complex

open scoped Manifold

example {M : Type*} [TopologicalSpace M] [ChartedSpace ℂ M] [IsManifold 𝓘(ℂ) 1 M]
    [CompactSpace M] [ConnectedSpace M] (f : M → ℂ) (hf : MDifferentiable 𝓘(ℂ) 𝓘(ℂ) f) :
    ∃ c : ℂ, ∀ x, f x = c := by
  obtain ⟨c, hc⟩ := hf.exists_eq_const_of_compactSpace
  exact ⟨c, fun x => congrFun hc x⟩
```
:::
