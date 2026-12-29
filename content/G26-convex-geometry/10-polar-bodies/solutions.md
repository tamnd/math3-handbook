---
title: Solutions
---

::: solution exr:plbd-polygon-polars
We use two rules. If $K = \operatorname{conv}\{ v_1, \dots, v_m \}$, then $y \in K^\circ$ if and only if $\langle v_j, y \rangle \le 1$ for all $j$, since the set of the $x$ with $\langle x, y \rangle \le 1$ is convex. If $K$ is the set of the $x$ with $\langle w_i, x \rangle \le 1$ for $i = 1, \dots, m$, then $K = \{ w_1, \dots, w_m \}^\circ$, so part 1 of @thm:plbd-bipolar gives $K^\circ = \operatorname{conv}\{ 0, w_1, \dots, w_m \}$.

1. The rhombus $R$ has the polar $|2 y_1| \le 1$, $|y_2| \le 1$, the rectangle $[-\frac12, \frac12] \times [-1, 1]$ of area $2$. The diagonals of $R$ have the lengths $4$ and $2$, so $\operatorname{vol}(R) = 4$, and the product is $8$.
2. The triangle $T$ has the polar $y_1 \le 1$, $y_2 \le 1$, $y_1 + y_2 \ge -1$, the triangle with the vertices $(1, 1)$, $(1, -2)$, $(-2, 1)$. Its legs have the length $3$, so its area is $\frac92$. The area of $T$ is $\frac12 |\det((-1, 1), (-2, -1))| = \frac32$, and the product is $\frac{27}{4}$.
3. The rectangle $K$ is the set of the $x$ with $x_1/3 \le 1$, $-x_1 \le 1$, $\pm x_2 \le 1$. So $K^\circ = \operatorname{conv}\{ (\frac13, 0), (-1, 0), (0, \pm 1) \}$, with perpendicular diagonals of the lengths $\frac43$ and $2$ and the area $\frac43$. The product is $8 \cdot \frac43 = \frac{32}{3}$. As a check, $K = TQ$ with $Q = [-1, 1]^2$ and $T x = (2 x_1 + 1, x_2)$, and $0 = T z$ for $z = (-\frac12, 0)$. Part 5 of @thm:plbd-santalo-point and @eq:plbd-square give $\Phi_K(0) = \frac12 \Phi_Q(z) = \frac12 \cdot \frac{2}{1 - 1/4} = \frac43$ again.
4. The hexagon $H$ has the edges on the lines $x_1 = \pm 1$, $x_2 = \pm 1$ and $x_2 - x_1 = \pm 1$. So $H^\circ = \operatorname{conv}\{ \pm(1, 0), \pm(0, 1), \pm(1, -1) \}$, the image of $H$ under $(x_1, x_2) \mapsto (x_1, -x_2)$. The shoelace formula gives the area $3$ for both, and the product is $9$.

The bodies $R$ and $H$ satisfy $K = -K$, so $s(K) = 0$. The polar of $T$ has its centroid at $0$, so $s(T) = 0$ by part 4 of @thm:plbd-santalo-point. In these three cases the product is $\mathcal{P}(K)$. The triangle reaches the bound $\frac{27}{4}$ of @thm:plbd-plane, and $H$ has the value $9$ of the regular hexagon. The rectangle has $s(K) = T 0 = (1, 0)$ and $\mathcal{P}(K) = \mathcal{P}(Q) = 8 < \frac{32}{3}$.
:::

::: solution exr:plbd-intersection
For a set $A$ with $0 \in A$, a point $y$ is in $A^\circ$ if and only if $\langle x, y \rangle \le 1$ on $\operatorname{conv}(A)$, since this set of $x$ is convex. So $(\operatorname{conv}(K \cup L))^\circ = (K \cup L)^\circ = K^\circ \cap L^\circ$ by part 2 of @prop:plbd-polar-rules.

Let $C = \operatorname{conv}(K^\circ \cup L^\circ)$. A convex combination of points of $K^\circ \cup L^\circ$ is $(1 - t) p + t q$ with $p \in K^\circ$, $q \in L^\circ$ and $t \in [0, 1]$, since $K^\circ$ and $L^\circ$ are convex. So $C$ is the image of the compact set $K^\circ \times L^\circ \times [0, 1]$ under a continuous map, and $C$ is compact. It contains $K^\circ$, so $0 \in \operatorname{int} C$ by part 3 of @thm:plbd-bipolar. The first part and part 3 of @thm:plbd-bipolar give $C^\circ = K^{\circ\circ} \cap L^{\circ\circ} = K \cap L$, and then $C = C^{\circ\circ} = (K \cap L)^\circ$.
:::

::: solution exr:plbd-ellipse-point
Let $T = \operatorname{diag}(a, b)$, so $E = TB$, and let $z = T w$. Part 5 of @thm:plbd-santalo-point gives $\Phi_E(z) = \Phi_B(w)/(ab)$. Let $U$ be a rotation with $U w = -|w| e_1$. Part 5 again gives $\Phi_B(w) = \Phi_B(U w)$, and $(B + |w| e_1)^\circ$ is the polar in @ex:plbd-polar-disc with $a = |w|$. So $\Phi_B(w) = \pi (1 - |w|^2)^{-3/2}$. Since $\operatorname{vol}(E) = \pi ab$ and $|w|^2 = z_1^2/a^2 + z_2^2/b^2$, we get the formula. It is least at $z = 0$, so $s(E) = 0$ and $\mathcal{P}(E) = \pi^2$.

The product is $2\pi^2$ if and only if $(1 - q)^{3/2} = \frac12$ for $q = z_1^2/a^2 + z_2^2/b^2$, that is, $q = 1 - 2^{-2/3} = 0.370039$. These $z$ form the boundary of the ellipse $0.608309 \, E$.
:::

::: solution exr:plbd-rectangle
The body $R - z = [-s, a - s] \times [-t, b - t]$ has the polar $\operatorname{conv}\{ (\frac{1}{a - s}, 0), (-\frac1s, 0), (0, \frac{1}{b - t}), (0, -\frac1t) \}$ by the first rule in the solution of @exr:plbd-polygon-polars. Its diagonals are perpendicular, with the lengths $\frac{a}{s(a - s)}$ and $\frac{b}{t(b - t)}$, so its area is $\frac{ab}{2 s (a - s) t (b - t)}$. Since $s(a - s) \le a^2/4$ with equality only for $s = a/2$, and in the same way for $t$, the least point is the centre, and $\mathcal{P}(R) = ab \cdot \frac{ab \cdot 16}{2 a^2 b^2} = 8$. For $a = b = 2$ and $s = 1 + \alpha$, $t = 1 + \beta$ we get $\Phi_R(z) = \frac{2}{(1 - \alpha^2)(1 - \beta^2)}$, which is @eq:plbd-square divided by $\operatorname{vol}(R) = 4$.
:::

::: solution exr:plbd-translate

1. By part 1 of @prop:plbd-radial, $\langle z, y \rangle \le h_{K^\circ}(z) = \|z\|_K$ for $y \in K^\circ$, and $\|z\|_K < 1$ since $z \in \operatorname{int} K$. Let $U$ be the open set of the $y$ with $\langle z, y \rangle < 1$ and $V$ the open set of the $w$ with $\langle z, w \rangle > -1$. The map $G(w) = w/(1 + \langle z, w \rangle)$ on $V$ satisfies $1 - \langle z, G(w) \rangle = 1/(1 + \langle z, w \rangle)$, so $F(G(w)) = w$. In the same way $G(F(y)) = y$ on $U$, so $F : U \to V$ is a bijection. For $y \in U$ and $c = \langle z, y \rangle$ we have $\langle x, F(y) \rangle = \langle x, y \rangle/(1 - c)$ and $1 + \langle z, F(y) \rangle = 1/(1 - c)$. So $\langle x - z, F(y) \rangle \le 1$ if and only if $\langle x, y \rangle \le 1$, and $F(y) \in (K - z)^\circ$ if and only if $y \in K^\circ$. Each $w \in (K - z)^\circ$ is in $V$: for a small $\varepsilon > 0$ the point $-\varepsilon z$ is in $K$, so $\langle -(1 + \varepsilon) z, w \rangle \le 1$ and $\langle z, w \rangle > -1$. So $F$ maps $K^\circ$ onto $(K - z)^\circ$.
2. The derivative is $DF(y) = (1 - c)^{-1} (I + (1 - c)^{-1} y z^{\mathsf T})$. For vectors $p$, $q$, the matrix $I + p q^{\mathsf T}$ is the identity on $q^\perp$ and maps $p$ to $(1 + \langle q, p \rangle) p$. So $\det(I + p q^{\mathsf T}) = 1 + \langle q, p \rangle$ when $\langle q, p \rangle \ne 0$, and both sides are polynomials in $p$, so the formula holds for all $p$. Thus $\det DF(y) = (1 - c)^{-n} (1 + c/(1 - c)) = (1 - c)^{-n-1}$, and @thm:cvar-change-of-variables gives the formula. For $K = [-1, 1]$ we get $\int_{-1}^1 (1 - zy)^{-2} \, dy = \frac1z \big( \frac{1}{1 - z} - \frac{1}{1 + z} \big) = \frac{2}{1 - z^2}$, and the polar $[-\frac{1}{1 + z}, \frac{1}{1 - z}]$ of $K - z$ has the same length.
3. Let $K^\circ \subseteq RB$ and $|z| \le 1/(2R)$. Then $\langle z, y \rangle \le \frac12$ on $K^\circ$, and the derivative $(n + 1) y_j (1 - \langle z, y \rangle)^{-n-2}$ of the integrand in $z_j$ is at most $(n + 1) R \, 2^{n+2}$ in absolute value. By @thm:mct-parameter-derivative, $\nabla \Phi_K(0) = (n + 1) \int_{K^\circ} y \, dy$. Applied to $K - z$, this is part 4 at each $z \in \operatorname{int} K$.
:::

::: solution exr:plbd-quadrilateral
The edges of $Q$ lie on the lines $x_2 = 0$, $x_1 = 2$, $x_1 + 2 x_2 = 4$ and $x_1 = 0$. With the rule of @exr:plbd-polygon-polars for $Q - z$, the polar $(Q - z)^\circ$ has the vertices
$$ \Big( \frac{1}{2 - z_1}, 0 \Big), \quad \frac{(1, 2)}{4 - z_1 - 2 z_2}, \quad \Big( -\frac{1}{z_1}, 0 \Big), \quad \Big( 0, -\frac{1}{z_2} \Big) . $$
The Go test `TestQuadrilateral` finds $s(Q) = (0.845299, 0.788675)$ by Newton's method, checks that `PolarMoment` is $0$ there, and gives $M(Q) = 2.598076$ and $\mathcal{P}(Q) = 3 \cdot 2.598076 = 7.794229$. This lies between $\frac{27}{4}$ and $\pi^2$, as @thm:plbd-plane and @thm:plbd-blaschke-santalo say. The centroid of $Q$ is $(\frac89, \frac79) = (0.888889, 0.777778)$: the square $[0, 2] \times [0, 1]$ has the area $2$ and the centroid $(1, \frac12)$, and the triangle on top has the area $1$ and the centroid $(\frac23, \frac43)$. So $s(Q)$ is not the centroid. By hand, at $z = s(Q)$ the vertices are $(0.866025, 0)$, $(0.633975, 1.267949)$, $(-1.183013, 0)$ and $(0, -1.267949)$. The shoelace formula gives the sum $1.098076 + 1.5 + 1.5 + 1.098076 = 5.196152$ and the area $2.598076$ again.
:::

::: solution exr:plbd-gauge-integral

1. For $u \in S^{k-1}$ and $r \ge 0$ we have $\|r u\|_K = r/\rho_K(u)$. By @thm:cvar-polar and the substitution $r = \rho_K(u) s$,
$$ \int \varphi(\|x\|_K) \, dx = \int_{S^{k-1}} \int_0^\infty \varphi \Big( \frac{r}{\rho_K(u)} \Big) r^{k-1} \, dr \, d\sigma(u) = \int_{S^{k-1}} \rho_K^k \, d\sigma \int_0^\infty \varphi(s) s^{k-1} \, ds . $$
By part 3 of @prop:plbd-radial the first factor is $k \operatorname{vol}(K)$. For $\varphi(r) = e^{-r}$ the second factor is $\Gamma(k) = (k - 1)!$ by @def:gamma-function and @prop:gamma-factorial, so the integral is $k! \operatorname{vol}(K)$.

2. Let $a = \|x\|_K$ and $b = \|y\|_L$ with $a, b > 0$. Then $(x, y)/(a + b) = \frac{a}{a + b} (x/a, 0) + \frac{b}{a + b} (0, y/b)$ lies in $K \oplus L$, so $\|(x, y)\|_{K \oplus L} \le a + b$. If $a = 0$ or $b = 0$, the same holds with one term. Conversely, let $(x, y) \in \lambda (K \oplus L)$ with $\lambda > 0$. Then $(x, y) = \lambda (1 - t)(p, 0) + \lambda t (0, q)$ with $p \in K$, $q \in L$ and $t \in [0, 1]$, so $a \le \lambda(1 - t)$ and $b \le \lambda t$, and $a + b \le \lambda$.
3. By part 1 in $\mathbb{R}^{k+l}$, part 2 and @thm:fub-tonelli,
$$ (k + l)! \operatorname{vol}(K \oplus L) = \int e^{-\|x\|_K} \, dx \int e^{-\|y\|_L} \, dy = k! \operatorname{vol}(K) \, l! \operatorname{vol}(L) . $$
This is a second proof of the volume of $K \oplus L$ that part 2 of @prop:plbd-hanner uses.
:::

::: solution exr:plbd-firey
Let $f = h_K$, $g = h_L$ and $F = h_{K+L} = f + g$ (part 1 of @prop:cbod-support-rules), and let $\mu = \sigma/n$. These functions are positive and continuous on $S^{n-1}$, since $0$ is an interior point of the three bodies. By part 4 of @prop:plbd-radial, $I = \operatorname{vol}((K + L)^\circ) = \int F^{-n} \, d\mu$, $A = \operatorname{vol}(K^\circ) = \int f^{-n} \, d\mu$ and $B = \operatorname{vol}(L^\circ) = \int g^{-n} \, d\mu$.

Write $F^{-n} = (F^{-n-1} f)^{n/(n+1)} (f^{-n})^{1/(n+1)}$. The inequality of Hölder (@thm:lsp-holder) with $p = (n + 1)/n$ and $q = n + 1$ gives $I \le X^{n/(n+1)} A^{1/(n+1)}$ for $X = \int F^{-n-1} f \, d\mu$, so $X \ge I^{(n+1)/n} A^{-1/n}$. In the same way $Y = \int F^{-n-1} g \, d\mu \ge I^{(n+1)/n} B^{-1/n}$. Since $f + g = F$, $X + Y = I$. So $I \ge I^{(n+1)/n} (A^{-1/n} + B^{-1/n})$, and division by $I^{(n+1)/n}$ gives the claim.

For $K = L$ both sides are $2 A^{-1/n}$, since $(2K)^\circ = \frac12 K^\circ$. For $K = [-1, 2]$ and $L = [-2, 1]$ we have $K + L = [-3, 3]$ with the polar $[-\frac13, \frac13]$, so the left side is $\frac32$. The polars $[-1, \frac12]$ and $[-\frac12, 1]$ have the length $\frac32$, so the right side is $\frac23 + \frac23 = \frac43 < \frac32$.
:::

::: solution exr:plbd-interval
On paper. The function $x \mapsto x y$ is linear, so its largest value on $[a, b]$ is $a y$ or $b y$. Thus $y$ is in the polar if and only if $a y \le 1$ and $b y \le 1$. Since $a < 0$, the first condition is $y \ge 1/a$. Since $b > 0$, the second is $y \le 1/b$.

In Lean, the direction from left to right uses the two ends of the interval. For the other direction, `nlinarith` multiplies the bounds $a \le x \le b$ with $y \ge 0$ or with $y \le 0$.

```lean
import Mathlib

theorem polar_Icc (a b : ℝ) (ha : a < 0) (hb : 0 < b) :
    {y : ℝ | ∀ x ∈ Set.Icc a b, x * y ≤ 1} = Set.Icc (1 / a) (1 / b) := by
  ext y
  simp only [Set.mem_ofPred_eq, Set.mem_Icc]
  constructor
  · intro h
    have h1 := h a ⟨le_refl a, by linarith⟩
    have h2 := h b ⟨by linarith, le_refl b⟩
    constructor
    · rw [div_le_iff_of_neg ha]; linarith
    · rw [le_div_iff₀ hb]; linarith
  · rintro ⟨h1, h2⟩ x ⟨hx1, hx2⟩
    rw [div_le_iff_of_neg ha] at h1
    rw [le_div_iff₀ hb] at h2
    rcases le_total 0 y with hy | hy
    · nlinarith
    · nlinarith
```

Lean with the pinned Mathlib accepts this proof on our test machine.
:::

::: solution exr:plbd-cube-sections
We identify $E$ with $\mathbb{R}^2$ by an orthonormal basis, so polars and areas in $E$ are those of the plane. The cube is the set of the $x$ with $\langle \pm e_i, x \rangle \le 1$, so $C^\circ = O = \operatorname{conv}\{ \pm e_1, \pm e_2, \pm e_3 \}$ by part 1 of @thm:plbd-bipolar. By part 2 of @prop:plbd-sections, $(C \cap E)^{\circ_E} = O | E$, and this is the convex hull of the six points $\pm p_i$ with $p_1 = \frac13 (2, -1, -1)$, $p_2 = \frac13 (-1, 2, -1)$, $p_3 = \frac13 (-1, -1, 2)$, since the projection is linear. Each $|p_i|^2$ is $\frac23$, and in the order $p_1, -p_3, p_2, -p_1, p_3, -p_2$ two neighbours have the inner product $\frac13$, so the angle $60°$. So $O | E = r P_6$ with $r = \sqrt{2/3}$ in a suitable basis, a regular hexagon of area $\frac{3\sqrt3}{2} r^2 = \sqrt3$ by @eq:plbd-polygons.

By part 3 of @thm:plbd-bipolar in $E$, $C \cap E = (r P_6)^{\circ_E} = r^{-1} P_6^\circ$. By @eq:plbd-polygons its area is $6 \tan(\pi/6) \, r^{-2} = 2\sqrt3 \cdot \frac32 = 3\sqrt3$. The polar of $P_6$ is again a regular hexagon, turned by $30°$, with the vertices at the distance $1/\cos(\pi/6)$. So $C \cap E$ has six vertices at the distance $r^{-1} \cdot 2/\sqrt3 = \sqrt2$. They are the points $\pm(1, -1, 0)$, $\pm(1, 0, -1)$, $\pm(0, 1, -1)$ of $C \cap E$. The product is $3\sqrt3 \cdot \sqrt3 = 9$, the value $6^2 \sin^2(\pi/6)$ of the regular hexagon.
:::

::: solution exr:plbd-boundary-bound
Since $K$ is compact, there is $x_0 \in \partial K$ with $|x_0 - z| = \delta$, and the ball $z + \delta B$ lies in $K$. Part 2 of @thm:cvxh-separation for $\operatorname{int} K$ and $\{ x_0 \}$ gives a unit vector $u$ with $\langle x, u \rangle \le \langle x_0, u \rangle$ on $\operatorname{int} K$, and so on $K$ by part 4 of @prop:cvxh-closure. With $x = z + \delta u$ we get $\delta \le \langle x_0 - z, u \rangle \le |x_0 - z| = \delta$. So $u = (x_0 - z)/\delta$, and $h_{K - z}(u) = \delta$. Thus $u/\delta \in (K - z)^\circ$. Since $K - z \subseteq D B$, parts 1 and 5 of @prop:plbd-polar-rules give $D^{-1} B \subseteq (K - z)^\circ$.

So $(K - z)^\circ$ contains the cone with the apex $u/\delta$ over the $(n-1)$-dimensional disc $D^{-1} B \cap u^\perp$. Its section at the height $s \in [0, 1/\delta]$ is a disc of radius $D^{-1}(1 - s\delta)$, and @thm:fub-tonelli gives the volume
$$ \int_0^{1/\delta} \kappa_{n-1} D^{-(n-1)} (1 - s\delta)^{n-1} \, ds = \frac{\kappa_{n-1}}{n D^{n-1} \delta} . $$
If $z_j \to z_0 \in \partial K$, then the distances $\delta_j$ tend to $0$, so $\Phi_K(z_j) \to \infty$. This is part 2 of @thm:plbd-santalo-point. For $Q = [-1, 1]^2$ and $z = (a, 0)$ with $0 \le a < 1$, the bound is $\frac{1}{2\sqrt2 \, (1 - a)}$, and $\Phi_Q(z) = \frac{2}{1 - a^2} \ge \frac{1}{1 - a}$ is larger.
:::

::: solution exr:plbd-lp-gamma
The function $t \mapsto |t|^p$ is convex for $p \ge 1$, so $G(x) = \sum_i |x_i|^p$ is convex and $B_p^n = \{ G \le 1 \}$ is convex. It is closed, it lies in $[-1, 1]^n$, and it contains $[-n^{-1/p}, n^{-1/p}]^n$, so it is a convex body with $0$ in its interior. Since $G(x/\lambda) = \lambda^{-p} G(x)$, its gauge is $\|x\|_p = G(x)^{1/p}$.

The polar. By @thm:lsp-holder for the counting measure on $\{1, \dots, n\}$, $\langle x, y \rangle \le \|x\|_p \|y\|_q$, so $B_q^n \subseteq (B_p^n)^\circ$. Let $y \ne 0$, and put $x_i = \operatorname{sign}(y_i) |y_i|^{q-1}/\|y\|_q^{q-1}$. Since $(q - 1) p = q$, we have $\|x\|_p = 1$ and $\langle x, y \rangle = \|y\|_q$. So $y \in (B_p^n)^\circ$ gives $\|y\|_q \le 1$.

The volume. Take $\varphi(r) = e^{-r^p}$ in part 1 of @exr:plbd-gauge-integral. By @thm:fub-tonelli the left side is $\big( \int_{\mathbb{R}} e^{-|t|^p} dt \big)^n$. The substitution $s = r^p$ gives $\int_0^\infty e^{-r^p} r^{k-1} \, dr = \Gamma(k/p)/p$ for $k \ge 1$. So the left side is $(2\Gamma(1/p)/p)^n$, the right side is $n \operatorname{vol}(B_p^n) \Gamma(n/p)/p$, and the formula follows.

For $p = 2$ and $n = 2$ we get $(\Gamma(\frac12))^2 \cdot \frac{2}{2 \Gamma(1)} = \pi$ by @ex:tech-gamma-half. In the plane, $\operatorname{vol}(B_4) = \Gamma(\frac14)^2/(2\sqrt\pi)$ and $\operatorname{vol}(B_{4/3}) = 3 \Gamma(\frac34)^2/\sqrt\pi$, where we used $\Gamma(x + 1) = x \Gamma(x)$, an integration by parts in @def:gamma-function. The function `math.Gamma` of Go gives $3.708149$ and $2.541639$, and the product is $9.424778$, the value in @ex:plbd-lp-balls. The test `TestLpBalls` compares `LpArea` with this formula for $n = 2$, and it finds the product $3\pi$ to nine digits.
:::

::: solution exr:plbd-john
Since $-\mathcal{E}_K$ is an ellipsoid in $-K = K$ with the same volume, @thm:jhne-ellipsoid gives $\mathcal{E}_K = -\mathcal{E}_K$. So $\mathcal{E}_K = A B$ for an invertible matrix $A$. The body $A^{-1} K$ is symmetric, and $\mathcal{E}_{A^{-1} K} = A^{-1} \mathcal{E}_K = B$ by @eq:jhne-affine. By @thm:jhne-bounds, $A^{-1} K \subseteq \sqrt{n} B$. So $A B \subseteq K \subseteq \sqrt{n} \, A B$.

Then $\operatorname{vol}(K) \ge |\det A| \kappa_n$. By parts 1, 3, 4 and 5 of @prop:plbd-polar-rules, $K^\circ \supseteq (\sqrt{n} A B)^\circ = n^{-1/2} (A^{\mathsf T})^{-1} B$, so $\operatorname{vol}(K^\circ) \ge n^{-n/2} |\det A|^{-1} \kappa_n$. The product of the two bounds is $n^{-n/2} \kappa_n^2$. For $n = 2$ this is $\pi^2/2 = 4.934802$. @thm:plbd-bourgain-milman gives $\frac{4}{6} \pi^2 = 6.579736$, and the true least value is $8$ by @thm:plbd-plane.
:::

::: solution exr:plbd-hanner-counts
Extreme points. A linear bijection maps extreme points onto extreme points, so their number is the same for $H$ and $TH$.

- A point $(x, y)$ of $H \times H'$ is extreme if and only if $x$ and $y$ are. If $x = \frac12 (x_1 + x_2)$ with $x_1 \ne x_2$ in $H$, then $(x, y)$ is the midpoint of $(x_1, y)$ and $(x_2, y)$. Conversely, if $(x, y) = \frac12 (X + Y)$, then the first parts of $X$ and $Y$ have the midpoint $x$, so they are equal to $x$, and in the same way for the second parts.
- The extreme points of $H \oplus H'$ are the $(p, 0)$ and the $(0, q)$ with $p$ and $q$ extreme. Each point of $H \oplus H'$ is $(1 - t)(p, 0) + t(0, q)$, so for $0 < t < 1$ it is not extreme unless $p = q = 0$. Then it is $0$, the midpoint of $(p', 0)$ and $(-p', 0)$ for each $p' \ne 0$ in $H$, since $H = -H$ by part 3 of @prop:plbd-hanner. So an extreme point is some $(p, 0)$ or $(0, q)$, with $p$ extreme in $H$ or $q$ extreme in $H'$. Conversely, let $p$ be extreme in $H$ and $(p, 0) = \frac12 (X + Y)$ with $X = (x_1, x_2)$ and $Y = (y_1, y_2)$ in $H \oplus H'$. By @exr:plbd-gauge-integral, $\|x_1\|_H + \|x_2\|_{H'} \le 1$, and in the same way for $Y$. Since $p$ is not in $\operatorname{int} H$, $\|p\|_H = 1$, and the gauge is sublinear, so $1 \le \frac12 (\|x_1\|_H + \|y_1\|_H) \le 1 - \frac12 (\|x_2\|_{H'} + \|y_2\|_{H'})$. So $x_2 = y_2 = 0$, and $x_1 = y_1 = p$.

So the counts multiply for $\times$ and add for $\oplus$.

Classes. For linear maps $T$, $T'$ let $T \oplus T'$ act blockwise. Then $TH \times T'H' = (T \oplus T')(H \times H')$ and $TH \oplus T'H' = (T \oplus T')(H \oplus H')$, and exchanging the factors is a linear map. So the class of a product or of a free sum depends only on the classes of the two factors. By induction on the rules of @sec:plbd-mahler, each Hanner polytope in $\mathbb{R}^n$, $n \ge 2$, is $T(H \times H')$ or $T(H \oplus H')$ with Hanner polytopes $H$, $H'$ in the dimensions $k, l \ge 1$, $k + l = n$, and each Hanner polytope in $\mathbb{R}^1$ is $T[-1, 1]$. Let $I = [-1, 1]$, $C_n$ the cube and $O_n$ the cross-polytope.

- $n = 1$: only the $T I$. One class.
- $n = 2$: $I \times I = C_2$ and $I \oplus I = O_2$, and $(x_1, x_2) \mapsto \frac12 (x_1 + x_2, x_1 - x_2)$ maps $C_2$ onto $O_2$. One class.
- $n = 3$: $I \times C_2 = C_3$ and $I \oplus O_2 = O_3$, with $8$ and $6$ extreme points. Two classes.
- $n = 4$: the splits $1 + 3$ give $I \times C_3 = C_4$, $I \times O_3$, $I \oplus C_3$ and $I \oplus O_3 = O_4$. The split $2 + 2$ gives $C_2 \times C_2 = C_4$ and $C_2 \oplus C_2$, which is a linear image of $O_2 \oplus O_2 = O_4$. The counts are $16$, $2 \cdot 6 = 12$, $2 + 8 = 10$ and $8$. They differ, so there are four classes.
:::

::: solution exr:plbd-meyer-plane
If $K = [-\alpha, \alpha] \times [-\beta, \beta]$, then $K^\circ$ is the rhombus with the vertices $(\pm 1/\alpha, 0)$, $(0, \pm 1/\beta)$, and the product is $4 \alpha \beta \cdot \frac{2}{\alpha \beta} = 8$. A rhombus is the polar of a rectangle, so it gives $8$ as well.

Conversely, let the product be $8$, so $V \operatorname{vol}(K^\circ_+) = \frac12$ for $V = \operatorname{vol}(K_+)$. Let $K \cap e_2^\perp = [-\alpha, \alpha] \times \{0\}$ and $K \cap e_1^\perp = \{0\} \times [-\beta, \beta]$. In the proof of @thm:plbd-unconditional with $n = 2$, $a_1 = \beta$, $a_2 = \alpha$, $b_1 = 1/\beta$, $b_2 = 1/\alpha$, and $y = (\beta, \alpha)/(2V)$. The proof gives
$$ \operatorname{vol}(K^\circ_+) \ge \operatorname{vol}(C'_1) + \operatorname{vol}(C'_2) = \frac{1}{4V} (a_1 b_1 + a_2 b_2) = \frac{1}{2V} , $$
where $C'_1 = \operatorname{conv}\{ 0, y, (0, 1/\beta) \}$ and $C'_2 = \operatorname{conv}\{ 0, y, (1/\alpha, 0) \}$ are the cones from $y$. So the first inequality is an equality.

We use a fact twice: if $S$ is a closed subset of a convex body $M$ in the plane with $\operatorname{vol}(S) = \operatorname{vol}(M)$, then $S = M$. Indeed, a point $p$ of $M \setminus S$ has an open disc $U$ that misses $S$. Since $p$ is in the closure of $\operatorname{int} M$ (part 4 of @prop:cvxh-closure), $U \cap \operatorname{int} M$ is a nonempty open subset of $M \setminus S$, so $\operatorname{vol}(M) > \operatorname{vol}(S)$.

So $K^\circ_+ = C'_1 \cup C'_2$. The two triangles have the common side $[0, y]$, so this convex set is $\operatorname{conv}\{ 0, (1/\alpha, 0), y, (0, 1/\beta) \}$. Now apply @eq:plbd-plus to the unconditional body $K^\circ$, whose polar is $K$ by part 3 of @thm:plbd-bipolar. It shows that $K_+$ is the set of the $x \ge 0$ with $\langle x, v \rangle \le 1$ at the four vertices $v$, that is, with $x_1 \le \alpha$, $x_2 \le \beta$ and $\langle x, y \rangle \le 1$.

Let $r = \alpha \beta / V$. For $x \in K$ the point $(x_1, 0)$ is the midpoint of $x$ and $(x_1, -x_2)$, so $|x_1| \le \alpha$, and in the same way $|x_2| \le \beta$. So $\operatorname{conv}\{ 0, (\alpha, 0), (0, \beta) \} \subseteq K_+ \subseteq [0, \alpha] \times [0, \beta]$, and $1 \le r \le 2$. Also $y_1 \alpha = y_2 \beta = r/2$, so $\langle (\alpha, \beta), y \rangle = r$.

If $r = 1$, then $V = \alpha \beta$, so $K_+ = [0, \alpha] \times [0, \beta]$ by the fact above, and $K$ is the rectangle. If $1 < r \le 2$, the line $\langle x, y \rangle = 1$ meets the edge $x_1 = \alpha$ at the height $(1 - r/2)/y_2 = \beta - (r - 1)/y_2 \ge 0$, and the edge $x_2 = \beta$ in the same way. So it cuts from $[0, \alpha] \times [0, \beta]$ a corner triangle with the legs $(r - 1)/y_2$ and $(r - 1)/y_1$. Since $y_1 y_2 = \alpha \beta/(4 V^2)$,
$$ V = \alpha \beta - \frac{(r - 1)^2}{2 y_1 y_2} = \alpha \beta - \frac{2 (r - 1)^2 V^2}{\alpha \beta} . $$
Division by $V$ gives $1 = r - 2(r - 1)^2/r$, that is, $r^2 - 3r + 2 = 0$. So $r = 2$, the legs are $\beta$ and $\alpha$, and $K_+ = \operatorname{conv}\{ 0, (\alpha, 0), (0, \beta) \}$. Then $K$ is the rhombus.

As a check of the numbers, for the rhombus $V = \frac12 \alpha\beta$, $y = (\frac1\alpha, \frac1\beta)$, and the area of $K^\circ_+ = [0, \frac1\alpha] \times [0, \frac1\beta]$ is $\frac{1}{\alpha\beta} = \frac{1}{2V}$.
:::

::: solution exr:plbd-functional-line
Step 1, a case of Prékopa and Leindler. Let $f, g \ge 0$ be continuous and bounded on $\mathbb{R}$, not $0$, and let $H \ge 0$ be measurable with $H(\frac{s + t}{2})^2 \ge f(s) g(t)$ for all $s, t$. We show $\int H \ge (\int f \int g)^{1/2}$. Section 5.7 states the general inequality without proof, so we prove this case.

First, $|A + B| \ge |A| + |B|$ for nonempty compact $A, B \subseteq \mathbb{R}$. The set $A + B$ is compact, as a continuous image of $A \times B$. Translate $A$ and $B$ so that $\max A = 0 = \min B$. Then $A \cup B \subseteq A + B$ and $A \cap B = \{0\}$.

Divide $f$ by $\sup f$, $g$ by $\sup g$ and $H$ by $(\sup f \sup g)^{1/2}$. This keeps the hypothesis, so we may take $\sup f = \sup g = 1$. Let $0 < r < 1$. The sets $A_k = \{ s \in [-k, k] : f(s) \ge r + 1/k \}$ are compact, they increase with $k$, and their union is $\{ f > r \}$, which is not empty. Define $B_k$ for $g$ in the same way. For $s \in A_k$ and $t \in B_k$ we have $H(\frac{s + t}{2}) > r$, so $\frac12 (A_k + B_k) \subseteq \{ H > r \}$ and $|\{ H > r \}| \ge \frac12 (|A_k| + |B_k|)$ for large $k$. As $k \to \infty$, $|\{ H > r \}| \ge \frac12 (|\{ f > r \}| + |\{ g > r \}|)$. By @prop:fub-layer-cake, and since $f, g \le 1$,
$$ \int H \ge \int_0^1 |\{ H > r \}| \, dr \ge \frac12 \Big( \int f + \int g \Big) \ge \Big( \int f \int g \Big)^{1/2} . $$

Step 2. If $\psi = 0$ on $(0, \infty)$, then $\int \psi = 0$, since $\psi$ is even. Otherwise let $\psi(y_0) > 0$ with $y_0 > 0$. Then $\varphi(x) \le e^{-x y_0}/\psi(y_0)$ for $x > 0$, so $x \varphi(x) \le 1/(e y_0 \psi(y_0))$. The same holds with $\varphi$ and $\psi$ exchanged. Put $f(s) = e^s \varphi(e^s)$, $g(t) = e^t \psi(e^t)$ and $H(m) = e^m \exp(-\frac12 e^{2m})$. These are continuous, $f$ and $g$ are bounded, and for $m = \frac{s + t}{2}$
$$ f(s) g(t) \le e^{s + t} \exp(-e^{s + t}) = H(m)^2 . $$
With $x = e^s$ (@thm:cvar-change-of-variables), $\int f = \int_0^\infty \varphi$, $\int g = \int_0^\infty \psi$ and $\int H = \int_0^\infty e^{-x^2/2} \, dx = \sqrt{\pi/2}$ by @prop:cvar-gaussian for $n = 1$. Step 1 gives $\int_0^\infty \varphi \int_0^\infty \psi \le \frac\pi2$. Since $\varphi$ and $\psi$ are even, $\int \varphi \int \psi \le 4 \cdot \frac\pi2 = 2\pi$.

For $\varphi = \psi = e^{-x^2/2}$ we have $\varphi(x) \psi(y) = e^{-(x^2 + y^2)/2} \le e^{-xy}$, and $\int \varphi \int \psi = (\sqrt{2\pi})^2 = 2\pi$.
:::

::: solution exr:plbd-hexagon-path
We have $v_1 - v_5 = (0, \sqrt3)$, so $w_t = (1, \sqrt3 t)$.

1. Take $a = v_5$, $v = v_0$, $b = v_1$, $a' = v_4$ and $b' = v_2$ in @sec:plbd-cases. Then $\det(a - a', w_t - a) = \sqrt3 (t + \frac12)$ and $\det(b - w_t, b' - b) = \sqrt3 (\frac12 - t)$, so $J = (-\frac12, \frac12)$. The moving vertex $-w_t$ is the image of $w_t$ under $x \mapsto -x$, and its two conditions are the same. So $P_t$ is convex for $|t| < \frac12$, and for $|t| \le \frac12$ as a limit. The triangles $v_5 w_t v_1$ and $v_2 (-w_t) v_4$ keep their areas, since $w_t$ moves parallel to their bases, so $\operatorname{vol}(P_t) = \operatorname{vol}(P_0) = \frac32 \sqrt3$ by @eq:plbd-polygons. At $t = \frac12$, $w_t = (1, \frac{\sqrt3}{2})$ and $v_1$ lies on the segment $[v_2, w_t]$. In the same way $v_4$ lies on $[-w_t, v_5]$. So $P_{1/2}$ is the parallelogram with the vertices $w_t$, $v_2$, $-w_t$, $v_5$, and $t = -\frac12$ is the mirror case.
2. Each edge $[p, q]$ of $P_t$ gives the vertex $u$ of $P_t^\circ$ with $\langle u, p \rangle = \langle u, q \rangle = 1$. The edge $[w_t, v_1]$ gives $A = \big( \frac{1 - 2t}{1 - t}, \frac{1}{\sqrt3 (1 - t)} \big)$, the edge $[v_5, w_t]$ gives $F = \big( \frac{1 + 2t}{1 + t}, -\frac{1}{\sqrt3 (1 + t)} \big)$, and the edge $[v_1, v_2]$ gives $T = (0, \frac{2}{\sqrt3})$. The other three vertices are $-A$, $-F$ and $-T$, so the shoelace formula gives
$$ \operatorname{vol}(P_t^\circ) = \det(F, A) + \det(A, T) + \det(F, T) = \frac{2}{\sqrt3 (1 - t^2)} + \frac{2}{\sqrt3} \Big( \frac{1 - 2t}{1 - t} + \frac{1 + 2t}{1 + t} \Big) . $$
The two fractions in the brackets add up to $(2 - 4t^2)/(1 - t^2)$, so $\operatorname{vol}(P_t^\circ) = \frac{2}{\sqrt3} \cdot \frac{3 - 4t^2}{1 - t^2}$. Since $3 - 4t^2 = 4(1 - t^2) - 1$, this is the claim. At $t = 0$ it is $2\sqrt3$, the value of @eq:plbd-polygons. The Go test `TestMovingVertex` compares the formula with `PolarArea` at several $t$. At $t = 0.2$ the value is $3.415989$, and at $t = 0.5$ it is $3.079201$.

3. Since $P_t = -P_t$, $s(P_t) = 0$, and $\mathcal{P}(P_t) = \frac32 \sqrt3 \cdot \operatorname{vol}(P_t^\circ) = 12 - 3/(1 - t^2)$. It falls from $9$ at $t = 0$ to $8$ at $t = \pm\frac12$, where $P_t$ is a parallelogram. So the path ends at the least value of @thm:plbd-plane for symmetric bodies, and the product is a concave function of $t$ on the path.
:::

::: solution exr:plbd-rotation
We follow Barthe and Fradelizi [@barthefradelizi2013, Section 2, Proposition 2 and Corollary 5], in the case of two equal lengths.

Step 1. By part 5 of @thm:plbd-santalo-point, $s(K) = s(RK) = R s(K)$, and $0$ is the only fixed point of $R$. So $s(K) = 0$ and $\mathcal{P}(K) = \operatorname{vol}(K) \operatorname{vol}(K^\circ)$. Let $w$ be a point of $K$ of largest norm. By part 3 of @prop:plbd-polar-rules we may take $|w| = 1$, so $K \subseteq B$. The points $u_k = R^k w$ are in $K$ and have norm $1$, so $[0, u_k] \subseteq K$ and $\langle x, u_k \rangle \le |x| \le 1$ on $K$. Thus $u_k \in K^\circ$.

Step 2, one cone. Let $\alpha = 2\pi/m \le \frac{2\pi}{3}$, and let $C$ be the cone of the $\lambda u_0 + \mu u_1$ with $\lambda, \mu \ge 0$. Turn the coordinates so that $u_0 = (c, -s)$ and $u_1 = (c, s)$ with $c = \cos\frac\alpha2$ and $s = \sin\frac\alpha2$. Let $A = \operatorname{vol}(K \cap C)$, and let $\ell(x) = \det(u_0, x) + \det(x, u_1) = 2 s x_1$. For $x \in K \cap C$ the triangles $\operatorname{conv}\{ 0, u_0, x \}$ and $\operatorname{conv}\{ 0, x, u_1 \}$ lie in $K \cap C$, on the two sides of the line through $0$ and $x$. So $A \ge \frac12 \ell(x)$. With $x = u_1$ this gives $A \ge \frac12 \sin\alpha = sc$.

Now let $x \in K \setminus C$ with $x_1 > 0$. Then $\det(u_0, x) < 0$ or $\det(x, u_1) < 0$. In the first case $s x_1 + c x_2 < 0$, so $-s x_2 > s^2 x_1/c$, and $\langle x, u_0 \rangle = c x_1 - s x_2 \le 1$ gives $x_1/c < 1$. The second case is the mirror image. So $\ell(x) = 2 s x_1 < 2sc \le 2A$. Thus $\ell \le 2A$ on all of $K$, and $y_0 = (s/A, 0)$ satisfies $\langle x, y_0 \rangle = \ell(x)/(2A) \le 1$ on $K$. So $y_0 \in K^\circ \cap C$.

The triangles $\operatorname{conv}\{ 0, u_0, y_0 \}$ and $\operatorname{conv}\{ 0, y_0, u_1 \}$ lie in $K^\circ \cap C$, so
$$ \operatorname{vol}(K^\circ \cap C) \ge \frac12 \ell(y_0) = \frac{s^2}{A} , \qquad \operatorname{vol}(K \cap C) \operatorname{vol}(K^\circ \cap C) \ge \sin^2 \frac{\pi}{m} . $$

Step 3. The cones $R^k C$, $k = 0, \dots, m - 1$, cover the plane and meet only in rays. By part 4 of @prop:plbd-polar-rules, $R K^\circ = (RK)^\circ = K^\circ$. So each of the $m$ cones meets $K$ in the area $\operatorname{vol}(K)/m$ and $K^\circ$ in the area $\operatorname{vol}(K^\circ)/m$, and Step 2 gives $\operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge m^2 \sin^2(\pi/m)$. The regular $m$-gon $P_m$ satisfies $R P_m = P_m$ and reaches this value by @eq:plbd-polygons. Barthe and Fradelizi also show that only the images $\lambda U P_m$ of $P_m$ under rotations $U$ and dilations reach it [@barthefradelizi2013, Corollary 5]. For $m = 4$ the bound is $8$, and for $m = 6$ it is $9$.
:::

::: answer chk:plbd-opening

1. $\operatorname{vol}(P_8) = 4 \sin\frac\pi4 = 2\sqrt2 = 2.828427$ and $\operatorname{vol}(P_8^\circ) = 8 \tan\frac\pi8 = 8(\sqrt2 - 1) = 3.313708$. The product is $64 \sin^2\frac\pi8 = 32 - 16\sqrt2 = 9.372583$, as in the table.
2. $Q - z = [-1.5, 0.5] \times [-1, 1]$, so the polar has the vertices $(2, 0)$, $(-\frac23, 0)$ and $(0, \pm 1)$. Its diagonals have the lengths $\frac83$ and $2$, and its area is $\frac83$.
3. For $x > 0$, $x - \sin x = \int_0^x (1 - \cos t) \, dt > 0$, since the integrand is continuous, not negative and not $0$ on $(0, x)$. With $x = \pi/m$ we get $m \sin(\pi/m) < \pi$.
:::

::: answer chk:plbd-polar

1. The triangle is the set of the $x$ with $\langle (-1, 0), x \rangle \le 1$, $\langle (0, -1), x \rangle \le 1$ and $\langle (1, 1), x \rangle \le 1$. By part 1 of @thm:plbd-bipolar its polar is the triangle with the vertices $(-1, 0)$, $(0, -1)$, $(1, 1)$, which contains $0$ as its centroid.
2. $\|x\|_K = x/2$ for $x \ge 0$ and $\|x\|_K = -x$ for $x \le 0$. The polar is $K^\circ = [-1, \frac12]$, and $h_{K^\circ}(x) = \max(-x, \frac{x}{2})$ is the same function.
3. If $0 \in \partial K$, then $h_K(u_0) = 0$ for an outer normal $u_0$ at $0$. So $\rho_{K^\circ}(u_0) = 1/h_K(u_0)$ makes no sense: $K^\circ$ contains the ray through $u_0$ and is not bounded (part 2 of @thm:plbd-bipolar). Both sides of part 4 are $\infty$: the left side since $K^\circ$ is not bounded and contains a ball, and the right side by @thm:cbod-lipschitz and @lem:plbd-divergent, as in part 2 of @thm:plbd-santalo-point.
:::

::: answer chk:plbd-santalo-point

1. $\Phi_Q(a, b) = \frac{2}{(1 - a^2)(1 - b^2)}$, so $\nabla \Phi_Q = \Big( \frac{4a}{(1 - a^2)^2 (1 - b^2)}, \frac{4b}{(1 - a^2)(1 - b^2)^2} \Big)$. It is $0$ only for $a = b = 0$.
2. $(K - z)^\circ = [-\frac{1}{1 + z}, \frac{1}{2 - z}]$, so $\Phi_K(z) = \frac{3}{(1 + z)(2 - z)}$. It is least at $z = \frac12$ with the value $\frac43$, and $\mathcal{P}(K) = 3 \cdot \frac43 = 4 = \kappa_1^2$.
3. If $K = -K$, then $K^\circ = -K^\circ$, and $y \mapsto -y$ gives $\int_{K^\circ} y \, dy = -\int_{K^\circ} y \, dy = 0$. So $z = 0$ has the property of part 4, and $s(K) = 0$.
:::

::: answer chk:plbd-inequality

1. Here $a = b = 1$ and $A = B = 1$. The point $\frac{2st}{s + t}$ lies in $(0, 1)$, where $F = 1 = f(s)^{t/(s+t)} g(t)^{s/(s+t)}$. So @eq:plbd-three holds, and $\int F = 1 = \frac{2AB}{A + B}$. This is the case of equality of part 2, with $f = g$.
2. The chord over $x_1 \in [0, 1]$ is $[0, 1 - x_1]$, so $\operatorname{St}_u T$ is the set of the $x$ with $0 \le x_1 \le 1$ and $|x_2| \le \frac12 (1 - x_1)$, the triangle with the vertices $(0, \pm\frac12)$, $(1, 0)$. It is an affine image of $T$ with the same area $\frac12$. So $M(\operatorname{St}_u T) = \mathcal{P}(T)/\operatorname{vol}(T) = M(T) = 13.5$, and the inequality of @prop:plbd-steiner-step is an equality here.
3. The Santaló point $y$ is used in Step 1, to get $y \in u^\perp$, and at the end, where $\operatorname{vol}(L') = M(\operatorname{St}_u K)$. The point $z$ is used in Step 4: it gives $A = B$, so that part 1 of @lem:plbd-one-dimensional gives $2A = \operatorname{vol}(L)$ and not only the smaller $\frac{4AB}{A + B}$.
:::

::: answer chk:plbd-equality

1. $h_E(u_\theta) = |(2\cos\theta, \sin\theta)|$, so $h_E(u_\theta)^2 = 4\cos^2\theta + \sin^2\theta = \frac52 + \frac32 \cos 2\theta$, with $\theta_0 = 0$.
2. In the plane, a section by a line is a segment, and each segment is centrally symmetric. So the hypothesis holds for each $L = -L$, for example the square, which is not an ellipse.
3. $L'$ is symmetric in $u^\perp$, so $\operatorname{vol}(L') = 2 \int_0^\infty F$. In the case of equality $\operatorname{vol}(L') = M(\operatorname{St}_u K) = M(K) = \operatorname{vol}(L)$, since $z = s(K) = 0$.
:::

::: answer chk:plbd-mahler

1. $K_+ = [0, 1]^2$. For $y = (\frac12, \frac12)$, $\langle x, y \rangle = \frac12 (x_1 + x_2) \le 1$ on $K_+$, so $y \in K^\circ_+$, and the value $1$ at $x = (1, 1)$ puts $y$ on the edge $y_1 + y_2 = 1$ of $K^\circ_+$.
2. With $k = 2$ and $l = 1$: $\pi^2 \cdot 4 \cdot \frac{2! \, 1!}{3!} = \frac{4\pi^2}{3} = 13.159473$. As a check, $\operatorname{vol}(K) = 2\pi$, and $K^\circ = B_2 \oplus [-1, 1]$ is a double cone of volume $\frac{2\pi}{3}$.
3. The cones $C_i$ must lie in $K_+$, and $\operatorname{vol}(C_i) = x_i a_i/n$ needs $x_i \ge 0$. For a point of $K$ with $x_i < 0$ the cone over $F_i$ leaves $\mathbb{R}^n_+$, and the formula would give a negative volume.
:::

::: answer chk:plbd-cases

1. With $a = (\frac12, -\frac{\sqrt3}{2})$ and $b = (\frac12, \frac{\sqrt3}{2})$: $\Delta = \frac{\sqrt3}{4}$ and $\det(a, b) = \det(v, b) = \det(a, v) = \frac{\sqrt3}{2}$, so the cut triangle has the area $2 \cdot \frac{3}{16} \big/ \frac{3\sqrt3}{8} = \frac{1}{\sqrt3}$. The polar of $P'$ is $P_6^\circ$ together with the triangle with the vertices $(1, \pm\frac{1}{\sqrt3})$ and $(2, 0)$, of area $\frac{1}{\sqrt3}$. So $\operatorname{vol}(P'^\circ) = \frac{7}{\sqrt3} = 4.041452$, and the right side is $\frac{6}{\sqrt3} = 2\sqrt3 = \operatorname{vol}(P^\circ)$.
2. If $0$ lies in the open triangle $a v b$, then $\det(a, b) < 0$ and $0 \notin P'$. So $P'^\circ$ is not bounded by part 2 of @thm:plbd-bipolar, $\operatorname{vol}(P'^\circ) = \infty$, and @eq:plbd-vertex gives no information.
3. Let $g$ and $t^*$ be as in the proof. Equality needs $\int (t - t^*)(f - g) = 0$ for an integrand that is not positive, so $f = g$ almost everywhere. Both functions are continuous where they are positive, so $a = 1/c$ and $f(t) = f(0)(1 - t/a)^{n-1}$ on $[0, a]$. Conversely these $f$ give equality: both sides are $f(0) a^2/(n(n + 1))$.
:::

::: answer chk:plbd-lower

1. For $n = 3$ the bound is $\frac{8}{20} \big( \frac{4\pi}{3} \big)^2 = 7.018385$, less than $\frac{32}{3} = 10.666667$.
2. The bodies $K$ for which $K$ or $K^\circ$ is a parallelepiped. The cube $[-1, 1]^3$ and the octahedron $\operatorname{conv}\{ \pm e_1, \pm e_2, \pm e_3 \}$ are two of them. They have $8$ and $6$ vertices, so no linear map takes one to the other.
:::
