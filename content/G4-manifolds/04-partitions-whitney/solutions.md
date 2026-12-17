---
title: Solutions
---

## Check yourself

::: answer chk:pou-bumps
1. With $p_2(s) = s^4 - 2s^3$ and $p_2'(s) = 4s^3 - 6s^2$, the rule of @lem:pou-flat gives $p_3(s) = s^2 (s^4 - 6s^3 + 6s^2) = s^6 - 6s^5 + 6s^4$, of degree $6$.
2. The factor $h(2t + 1)$ is $0$ for $t \le -1/2$ and $1$ for $t \ge 0$. The factor $h(1 - 2t)$ is $1$ for $t \le 0$ and $0$ for $t \ge 1/2$. So the product is smooth, $0$ outside $(-1/2, 1/2)$, and $h(1)^2 = 1$ at $t = 0$. For $t \ne 0$ one factor is less than $1$, since $h(s) < 1$ for $s < 1$. So the product is $1$ only at $t = 0$.
3. The function is $1$ where $\lVert \mathbf{x} \rVert \le 1$, so it is constant near $\mathbf{0}$. Away from $\mathbf{0}$ the norm is smooth, and so is the composite.
:::

::: answer chk:pou-partitions
1. Take $\psi_2(x) = h(x + 1/2)$ and $\psi_1(x) = 1 - \psi_2(x) = h(1/2 - x)$, by $h(t) + h(1 - t) = 1$. Then $\operatorname{supp} \psi_1 = (-\infty, 1/2] \subseteq U_1$ and $\operatorname{supp} \psi_2 = [-1/2, \infty) \subseteq U_2$. The choice $\psi_2(x) = h\big( (x + 1)/2 \big)$ fails: its support $[-1, \infty)$ is not inside $U_2$.
2. Take the closed discs $K_j = \{ \lVert \mathbf{x} \rVert \le 1 - 1/(j + 1) \}$. Each is compact, $K_j$ lies in the open disc of the radius $1 - 1/(j + 2)$, which is in $\operatorname{int} K_{j+1}$, and the union is the open disc.
3. A function with its support in $\{ (1, 0) \}$ is $0$ outside this point, so it is $0$ everywhere by continuity. Then the other function is $1$ at $(1, 0)$, so its support contains $(1, 0)$ and does not lie in the arc. The set $\{ (1, 0) \}$ is not open, so the cover is not an open cover.
:::

::: answer chk:pou-uses
1. Take $\psi(x) = h(3 - 2\lvert x \rvert)$. It is $1$ for $\lvert x \rvert \le 1$ and $0$ for $\lvert x \rvert \ge 3/2$, and it is smooth because it is constant near $0$. Its support $[-3/2, 3/2]$ lies in $(-2, 2)$. The function $h(2 - \lvert x \rvert)$ has the support $[-2, 2]$, which is not inside $(-2, 2)$.
2. The first is an exhaustion function: $f(x, y) \le c$ gives $\lvert x \rvert \le \sqrt{c}$ and $\lvert y \rvert \le c^{1/4}$, so the sublevel set is closed and bounded. The second is not: $\{ x^2 \le 1 \}$ is the strip $\lvert x \rvert \le 1$, which is not bounded.
3. If $f \le c$ on $M$, then $M = f^{-1}\big( (-\infty, c] \big)$ is compact.
:::

::: answer chk:pou-sard
1. Let $A = \{ \mathbf{a}_1, \mathbf{a}_2, \dots \}$. Given $\varepsilon > 0$, take a closed cube about $\mathbf{a}_j$ of the volume $\varepsilon / 2^{j+1}$. The cubes cover $A$, and their volumes add up to $\varepsilon / 2 < \varepsilon$.
2. $f'(x) = 3x^2 - 3$ vanishes at $x = \pm 1$, and $f(1) = -2$, $f(-1) = 2$. The critical values are $\pm 2$.
3. All points are critical, and the only critical value is the constant $c$. The set $\{ c \}$ has measure zero, as @thm:pou-sard says. Sard's theorem speaks of critical values, not critical points.
:::

::: answer chk:pou-whitney
1. Here $n = 1$ and $k = 2$, so the map lands in $\mathbb{R}^4$. The charts are $\varphi_N(x, y) = x/(1 - y)$ and $\varphi_S(x, y) = x/(1 + y)$. With $V_N = \{ y < 1/2 \}$ and $V_S = \{ y > -1/2 \}$ take $\rho_N = h(3 - 4y)$ and $\rho_S = h(3 + 4y)$. Then $F = (\rho_N \varphi_N, \ \rho_S \varphi_S, \ \rho_N, \ \rho_S)$, where $\rho_N \varphi_N$ is read as $0$ at the north pole.
2. The projection along a unit vector $\mathbf{a} = (a_1, a_2, a_3)$ to $\mathbf{a}^\perp$ has the kernel $\mathbb{R}\mathbf{a}$. If $a_3 \ne 0$, the kernel meets the plane $z = 0$ only in $\mathbf{0}$, so the projection is injective on this plane and is an embedding of the circle. If $a_3 = 0$, the circle goes to a segment: the map is two to one, and it is not an immersion at the two points where the tangent is $\pm \mathbf{a}$. So the injective projections and the immersions are the same, those with $a_3 \ne 0$.
3. $G(1, 0, 0) = (1, 0, 0, 0)$, $G(0, 1, 0) = (-1, 0, 0, 0)$ and $G(0, 0, 1) = \mathbf{0}$.
:::

::: answer chk:pou-transversality
1. The first meets the $x$-axis at $t = 0$ and $t = \pm 1$, with the velocities $(1, -1)$ and $(1, 2)$. These are not on the axis, so with the axis they span $\mathbb{R}^2$, and the map is transverse. The parabola meets the axis at $t = 0$ with the velocity $(1, 0)$, which lies in the axis. So it is not transverse.
2. $S^2 \cap Z = \{ (0, 0, \pm 1) \}$. At these points $T S^2$ is the $xy$-plane and $TZ$ is the $z$-axis, and the sum is $\mathbb{R}^3$.
3. When they are different. Two different planes through $\mathbf{0}$ span $\mathbb{R}^3$, and a plane added to itself gives only the plane.
:::

::: answer chk:pou-degree-mod-2
1. The antipodal map is a diffeomorphism, so each value is regular with one preimage, and $\deg_2 = 1$.
2. The solutions of $2\theta \equiv \pi \pmod{2\pi}$ are $\theta = \pi/2$ and $\theta = 3\pi/2$. There are two, an even number, in accord with $\deg_2 = 0$.
3. Both fix $\mathbf{0}$. A rotation by an angle that is not a multiple of $2\pi$ fixes no other point.
:::

::: answer chk:pou-link-g3
1. It has $4$ vertices, $6$ edges and $4$ triangles, so $V - E + F = 2$.
2. Each triangle has $3$ edges, and each edge lies in $2$ triangles, so $E = 3F/2 = 27$. Or count $9$ horizontal, $9$ vertical and $9$ diagonal edges of the grid.
3. Yes. The map $t$ is a homeomorphism, since its inverse sends a point of the circle to the point where the ray through it meets the square. On the edge $x = 1$, $t(1, s) = (1, s)/\sqrt{1 + s^2}$ extends to the whole line $x = 1$, and its velocity is not $\mathbf{0}$: its angle is $\arctan s$, with the derivative $1/(1 + s^2) > 0$. The other edges follow by symmetry.
:::

## Exercises

::: solution exr:pou-flat-bump
The product of two smooth functions is smooth. For $0 < t < 1$ both factors are positive, and
$$ f(t) = \exp\Big( -\frac{1}{t} - \frac{1}{1 - t} \Big) = \exp\Big( -\frac{1}{t(1 - t)} \Big) . $$
Outside $(0, 1)$ one factor is $0$. The exponent is largest where $t(1 - t)$ is largest, at $t = 1/2$. So the largest value is $f(1/2) = e^{-4} \approx 0.0183$.
:::

::: solution exr:pou-line-partition
The function $S$ is smooth and increasing, $0$ for $x \le -1/4$ and $1$ for $x \ge 1/4$. So $\psi_k \ge 0$. If $x \le k - 3/4$, both terms of $\psi_k(x)$ are $0$, and if $x \ge k + 3/4$, both are $1$. So $\operatorname{supp} \psi_k \subseteq [k - 3/4, k + 3/4] \subseteq U_k$. Each point lies in at most two of these intervals, so the family is locally finite. For fixed $x$ and $N$ large, the sum telescopes:
$$ \sum_{k = -N}^{N} \psi_k(x) = S(x + N + 1/2) - S(x - N - 1/2) = 1 - 0 = 1 . $$
The function $\psi_k$ is $1$ when $S(x - k + 1/2) = 1$ and $S(x - k - 1/2) = 0$, that is, on $[k - 1/4, k + 1/4]$.
:::

::: solution exr:pou-cube-map
In the angle, $F$ is $\theta \mapsto 3\theta$. The preimages of $w = e^{i\phi}$ are $e^{i(\phi + 2\pi j)/3}$ for $j = 0, 1, 2$. The derivative is $3 \ne 0$, so each point is regular. So $\deg_2 F = 1$, and the signed count is $3$. The map $G$ is $\theta \mapsto -3\theta$. The preimages of $w$ are $e^{-i(\phi + 2\pi j)/3}$, again three and regular, but each with the sign $-1$. So $\deg_2 G = 1$, and the signed count is $-3$.
:::

::: solution exr:pou-height-squared
The differential of $f$ at $\mathbf{p}$ is the restriction of $\mathbf{v} \mapsto 2z v_3$ to $T_{\mathbf{p}}S^2 = \mathbf{p}^\perp$. It is $0$ when $z = 0$, and for $z \ne 0$ it is $0$ when $\mathbf{p}^\perp$ is the $xy$-plane, at the poles. So the critical points are the equator and the two poles, and the critical values are $0$ and $1$.

For $c < 0$ and $c > 1$ the level set is empty. For $c = 0$ it is the equator. For $0 < c < 1$ it is the two circles $z = \pm \sqrt{c}$, a regular level set. For $c = 1$ it is the two poles. All five sets are smooth submanifolds. The regular level set theorem gives the case $0 < c < 1$ only; at $c = 1$ the set has dimension $0$, not $1$, and at $c = 0$ no theorem predicts the circle.
:::

::: solution exr:pou-graph-null
Let $\varepsilon > 0$. Since $f$ is uniformly continuous, there is an integer $N \ge 1/\varepsilon$ such that $\lvert f(x) - f(y) \rvert \le \varepsilon$ when $\lvert x - y \rvert \le 1/N$. Over each interval $[j/N, (j + 1)/N]$ the graph lies in a rectangle of the width $1/N$ and the height $2\varepsilon$. This rectangle is covered by $2\varepsilon N + 2$ closed squares of the side $1/N$. So the graph is covered by squares of the total area at most $N (2\varepsilon N + 2)/N^2 = 2\varepsilon + 2/N \le 4\varepsilon$. For a function on $\mathbb{R}$, the graph is the union of the graphs over the intervals $[k, k + 1]$, $k \in \mathbb{Z}$, and a countable union of sets of measure zero has measure zero.
:::

::: solution exr:pou-proper-maps
The map $x \mapsto x^2$ is proper: the preimage of a compact set $K \subseteq [-c, c]$ is closed and lies in $[-\sqrt{c}, \sqrt{c}]$. It is an exhaustion function, by the same bound. The map $x \mapsto e^x$ is not proper, since the preimage of $[0, 1]$ is $(-\infty, 0]$, and for the same reason it is not an exhaustion function. The inclusion of $S^1$ is proper, since $K \cap S^1$ is a closed subset of the compact $S^1$. The projection is not proper, since the preimage of $\{ 0 \}$ is the $y$-axis.

An exhaustion function $f \colon M \to \mathbb{R}$ is always proper, since $f^{-1}([a, b])$ is a closed subset of the compact set $f^{-1}\big( (-\infty, b] \big)$. The converse is false: $x \mapsto -x^2$ is proper but not an exhaustion function.
:::

::: solution exr:pou-homotopy-relation
Reflexive: $H(p, t) = F(p)$. Symmetric: if $H$ goes from $F$ to $G$, then $(p, t) \mapsto H(p, 1 - t)$ goes from $G$ to $F$. Transitive: let $H$ go from $F$ to $G$ and $H'$ from $G$ to $K$, and make both stationary as in @sec:pou-transversality, so that $H(p, t) = G(p)$ for $t \ge 2/3$ and $H'(p, t) = G(p)$ for $t \le 1/3$. Let
$$ L(p, t) = H(p, 2t) \ \text{ for } t \le 1/2 , \qquad L(p, t) = H'(p, 2t - 1) \ \text{ for } t \ge 1/2 . $$
For $1/3 < t < 2/3$ both formulas give $G(p)$. So $L = G \circ \mathrm{pr}_1$ on the open set $M \times (1/3, 2/3)$, and $L$ is smooth on each of the three open sets $t < 1/2$, $t > 1/2$ and $1/3 < t < 2/3$, which cover $M \times \mathbb{R}$. It goes from $F$ to $K$.
:::

::: solution exr:pou-veronese
1. If $V(\mathbf{p}) = V(\mathbf{q})$, the squares give $q_i = \varepsilon_i p_i$ with $\varepsilon_i = \pm 1$. The products give $p_i p_j = \varepsilon_i \varepsilon_j p_i p_j$, so $\varepsilon_i = \varepsilon_j$ whenever $p_i p_j \ne 0$. So the nonzero coordinates all change by the same sign $\varepsilon$, and $\mathbf{q} = \varepsilon \mathbf{p}$. The converse is clear, since $V$ is quadratic.
2. The six coordinates of $V(\mathbf{p})$ are the entries of the symmetric matrix $\mathbf{p}\mathbf{p}^{\mathsf T}$, so $dV_{\mathbf{p}}(\mathbf{v})$ holds the entries of $\mathbf{v}\mathbf{p}^{\mathsf T} + \mathbf{p}\mathbf{v}^{\mathsf T}$. If this matrix is $0$ for some $\mathbf{v} \perp \mathbf{p}$, apply it to $\mathbf{p}$: the result is $\mathbf{v} \lVert \mathbf{p} \rVert^2 + \mathbf{p} \langle \mathbf{v}, \mathbf{p} \rangle = \mathbf{v}$, so $\mathbf{v} = \mathbf{0}$.
3. Since $V(-\mathbf{p}) = V(\mathbf{p})$, $V = W \circ \pi$ for a map $W \colon \mathbb{R}P^2 \to \mathbb{R}^6$. As in the proof of @prop:pou-rp2-r4, $\pi$ is a local diffeomorphism, so $W$ is smooth with an injective differential, by part 2. By part 1, $W$ is injective. An injective continuous map from the compact space $\mathbb{R}P^2$ is a homeomorphism onto its image (@thm:tcpt-homeomorphism). So $W$ is a smooth embedding. Its image lies in the hyperplane $u_1 + u_2 + u_3 = 1$, so $\mathbb{R}P^2$ also embeds in $\mathbb{R}^5$.
:::

::: solution exr:pou-degree-powers
For $k \ne 0$, each value has $\lvert k \rvert$ preimages, all regular, and $F_0$ is constant. So $\deg_2 F_k = k \bmod 2$. Then $\deg_2 F_2 = 0 \ne 1 = \deg_2 \mathrm{id}$ and $\deg_2 F_3 = 1 \ne 0$, the degree of a constant map, and @thm:pou-mod2-degree gives the two claims. The maps $F_3$ and $\mathrm{id}$ both have $\deg_2 = 1$, so $\deg_2$ cannot tell them apart. Their signed counts are $3$ and $1$, and the integer degree of Chapter 10 shows that they are not homotopic.
:::

::: solution exr:pou-torus-curves
The velocity is $\gamma_k'(t) = (i e^{it}, \ ik e^{ikt})$, and at a point $(z, 1)$ of $Z$ the tangent space of $Z$ is $T_z S^1 \times \{ 0 \}$. The sum $T Z + \mathbb{R} \gamma_k'$ is all of $T T^2$ exactly when the second component $ik e^{ikt}$ is not $0$, that is, when $k \ne 0$. For $k = 0$ the curve lies in $Z$, and it is not transverse. For $k \ne 0$, $\gamma_k^{-1}(Z) = \{ t : e^{ikt} = 1 \}$ consists of the $\lvert k \rvert$ angles $2\pi j/\lvert k \rvert$, $j = 0, \dots, \lvert k \rvert - 1$.
:::

::: solution exr:pou-compute
1. The test of the package gives the fractions $0.3821$, $0.2050$ and $0.1067$. Two bands of the width $2\varepsilon$ about curves of the length $L$ have an area of about $4\varepsilon L$, so the fraction is about $4\varepsilon L/(4\pi) = \varepsilon L/\pi$. This gives $L \approx 12.0$, $12.9$ and $13.4$. The estimate improves as $\varepsilon$ shrinks, since the wide bands overlap. The length of the curve of unit tangents is the total curvature $\int \kappa \lVert \gamma' \rVert \, dt \approx 13.95$. The fraction tends to $0$ with $\varepsilon$, as it must for a set of measure zero.
2. The test with $600$ points on the curve and $200$ random directions found $3$ crossings $65$ times, $4$ crossings $58$ times, $5$ crossings $39$ times, $6$ crossings $34$ times and $7$ crossings $4$ times. The smallest count is $3$. A projection with no crossings would be an embedded circle in the plane, and the knot could then be pushed onto it. Knot theory shows that the trefoil is knotted, and that each of its projections has at least $3$ crossings.
3. The critical values of `Folded` are about $0.677$, $2.464$, $3.819$ and $5.606$. Values in $(0.677, 2.464)$ and $(3.819, 5.606)$, such as $y = 1.5$, have $3$ preimages, and the other regular values, such as $y = 3$, have $1$. In both cases the signed count is $1$.
:::

::: solution exr:pou-lean
The lemma applies with the model $\mathbb{R}$ of itself.

```lean
open Manifold Set ContDiff in
example {s t : Set ℝ} (hs : IsClosed s) (ht : IsClosed t) (hd : Disjoint s t) :
    ∃ f : C^∞⟮𝓘(ℝ, ℝ), ℝ; 𝓘(ℝ, ℝ), ℝ⟯, EqOn f 0 s ∧ EqOn f 1 t ∧ ∀ x, f x ∈ Icc 0 1 :=
  exists_contMDiffMap_zero_one_of_isClosed 𝓘(ℝ, ℝ) hs ht hd
```

The Mathlib proof builds the function from a smooth partition of unity subordinate to the cover of $\mathbb{R}$ by the complements of $s$ and $t$, as in the proof of @prop:pou-cutoff.
:::

::: solution exr:pou-sard-line
Let $\varepsilon > 0$. The derivative $f'$ is uniformly continuous on $[0, 1]$, so there is an integer $N$ with $\lvert f'(x) - f'(y) \rvert < \varepsilon$ when $\lvert x - y \rvert \le 1/N$. Cut $[0, 1]$ into the intervals $I_j = [j/N, (j + 1)/N]$. If $I_j$ contains a critical point $c$, then $\lvert f' \rvert = \lvert f' - f'(c) \rvert < \varepsilon$ on $I_j$. By the mean value theorem, $f(I_j)$ is then an interval of the length at most $\varepsilon/N$. These intervals cover $f(C)$, and their total length is at most $N \cdot \varepsilon/N = \varepsilon$. So $f(C)$ has measure zero. The critical values of $f$ on $\mathbb{R}$ are the union of the sets $f(C \cap [k, k + 1])$, $k \in \mathbb{Z}$, which have measure zero by the same argument.
:::

::: solution exr:pou-algebra
1. In the chart $z$, $F = p$ is holomorphic, and as a map of $\mathbb{R}^2$ its Jacobian determinant is $\lvert p'(z) \rvert^2$. So the critical points in $\mathbb{C}$ are the roots of $p'$, finitely many. With $w = 1/z$, $F$ reads $w \mapsto 1/p(1/w) = w^d/(a_d + a_{d-1} w + \dots + a_0 w^d)$ near $w = 0$, which adds at most the point $\infty$. The stereographic charts differ from $z$ and $1/z$ by a complex conjugation at most, which does not change the critical points.
2. The critical values form a finite set, and $S^2$ minus a finite set is connected. By @lem:pou-stack, the count $\# F^{-1}(y)$ is constant near each regular value. A locally constant function on a connected set is constant.
3. If the constant were $0$, then $F(S^2)$ would lie in the finite set of critical values. But $F(S^2)$ is connected, and $p$ is not constant, so $F(S^2)$ is infinite. So the constant is positive, each regular value is in the image, and each critical value is in the image by definition. So $F$ is onto. Since $F^{-1}(\infty) = \{ \infty \}$, the value $0$ is $p(z)$ for some $z \in \mathbb{C}$.
:::

::: solution exr:pou-perron
1. Move an interior point to $\mathbf{0}$, so that $B_r \subseteq K \subseteq B_R$. Let $\mu(\mathbf{x}) = \inf \{ s > 0 : \mathbf{x} \in sK \}$. Convexity gives $\mu(\mathbf{x} + \mathbf{y}) \le \mu(\mathbf{x}) + \mu(\mathbf{y})$, and $\lVert \mathbf{x} \rVert/R \le \mu(\mathbf{x}) \le \lVert \mathbf{x} \rVert/r$. So $\lvert \mu(\mathbf{x}) - \mu(\mathbf{y}) \rvert \le \lVert \mathbf{x} - \mathbf{y} \rVert/r$, and $\mu$ is continuous. Since $K$ is closed, $K = \{ \mu \le 1 \}$. The map $\Phi(\mathbf{x}) = \mu(\mathbf{x}) \mathbf{x}/\lVert \mathbf{x} \rVert$, with $\Phi(\mathbf{0}) = \mathbf{0}$, is continuous by the bounds, and it maps $K$ onto $\bar{B}^k$ with the inverse $\mathbf{y} \mapsto \lVert \mathbf{y} \rVert \mathbf{y}/\mu(\mathbf{y})$. If $g \colon K \to K$ is continuous, then $\Phi \circ g \circ \Phi^{-1}$ has a fixed point by @thm:pou-brouwer, and $\Phi^{-1}$ of it is a fixed point of $g$.
2. The simplex $\Delta$ is compact and convex in the hyperplane $\sum_i x_i = 1$, a copy of $\mathbb{R}^{n-1}$, and $(1/n, \dots, 1/n)$ is an interior point there. For $\mathbf{x} \in \Delta$, the entries of $A\mathbf{x}$ are positive, since $\mathbf{x} \ge \mathbf{0}$ and $\mathbf{x} \ne \mathbf{0}$. So $T(\mathbf{x}) = A\mathbf{x}/\sum_i (A\mathbf{x})_i$ is a continuous map $\Delta \to \Delta$. A fixed point satisfies $A\mathbf{x} = \lambda \mathbf{x}$ with $\lambda = \sum_i (A\mathbf{x})_i > 0$, and $\mathbf{x} = A\mathbf{x}/\lambda$ has positive entries.
:::

::: solution exr:pou-intersection-mod-2
1. By @prop:pou-transversality, $F^{-1}(Z)$ is an embedded submanifold of $M$ of the codimension $\dim N - \dim Z = \dim M$, so its points are isolated. It is closed in the compact $M$, since $Z$ is closed, so it is finite.
2. Take a homotopy $H$ from $F$ to $G$ that is stationary near the ends. On $M \times (-\infty, 1/3)$ it is $F \circ \mathrm{pr}_1$, which is transverse to $Z$, and in the same way near $t = 1$. By the relative form of part 3 of @prop:pou-approximation, which changes $H$ only away from these ends, we may assume that $H \pitchfork Z$ [@guillemin1974, Chapter 2]. Then $W = H^{-1}(Z)$ is a $1$-dimensional submanifold of $M \times \mathbb{R}$, equal to $F^{-1}(Z) \times \mathbb{R}$ for $t < 1/3$ and $G^{-1}(Z) \times \mathbb{R}$ for $t > 2/3$. So $W \cap (M \times [0, 1])$ is a compact $1$-manifold with the boundary $F^{-1}(Z) \times \{ 0 \} \cup G^{-1}(Z) \times \{ 1 \}$. By @prop:pou-one-manifolds its boundary has an even number of points, so $I_2(F, Z) = I_2(G, Z)$.
3. The curve $\gamma_1$ is transverse to $Z$ with one point of $\gamma_1^{-1}(Z)$, so $I_2(\gamma_1, Z) = 1$. A constant map with its value off $Z$ is transverse to $Z$, with no point at all, so its $I_2$ is $0$. All constant maps are homotopic, since $T^2$ is connected, so $\gamma_1$ is not homotopic to any of them.
:::

::: solution exr:pou-sard-paper
Sard treats maps of class $C^q$ from an open set of $\mathbb{R}^m$ to $\mathbb{R}^n$, and the set of points where the rank of the Jacobian matrix is less than $n$. His theorem says that the image of this set has measure zero when $q \ge m - n + 1$, and $q \ge 1$ when $m < n$. For a smaller $q$ the statement fails, and he refers to Whitney's example of 1935 [@whitney1935b] of a function of class $C^1$ on the plane that is not constant on a connected arc of critical points. The case $n = 1$ was proved before by A. P. Morse, and Sard extends it to all $n$.
:::

::: solution exr:pou-brouwer-paper
Brouwer works with continuous maps between closed manifolds of the same dimension $n$, cut into simplices. He replaces a map by a simplicial approximation, which sends each small simplex linearly onto a simplex, and counts with the signs of orientation the simplices that cover a chosen simplex of the target. He shows that the count does not depend on the choices, and that it does not change under a continuous deformation of the map. This number is the degree. Among the uses, he proves that each continuous map of an $n$-dimensional ball into itself has a fixed point. A map of the sphere $S^n$ without fixed points is homotopic to the antipodal map, so it has the degree $(-1)^{n+1}$, and a map of the ball without fixed points would give a map of the sphere of this kind, but of degree $0$. The proof of @thm:pou-brouwer approximates the continuous map by polynomials and uses smooth maps and the degree modulo $2$; Brouwer approximates by maps that are linear on simplices, and he needs the integer degree.
:::
