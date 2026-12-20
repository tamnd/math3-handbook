---
title: Solutions
---

## Check yourself

::: answer chk:fgrp-examples
1. $\omega_3(s) = e^{6\pi i s} = \omega_1(s)^3$. The loop $\omega_{-2}$ is at $(-1, 0)$ when $-4\pi s$ is an odd multiple of $\pi$, that is, at $s = \tfrac14$ and $s = \tfrac34$: twice.
2. No. $H(1, t) = f(1 - t)$, which is $x_0$ only when $f(1 - t) = x_0$. The end point moves back along $f$.
3. The diagonal $s \mapsto q(s, s)$ is the loop $(\omega_1, \omega_1)$, with $m = n = 1$.
:::

::: answer chk:fgrp-path-homotopy
1. Yes: $\mathbb{R}^2$ is convex. The straight line homotopy at $t = \tfrac12$ is $s \mapsto (\cos \pi s, 0)$, which passes through $0$ at $s = \tfrac12$. So it leaves $\mathbb{R}^2 \setminus \{ 0 \}$.
2. No. At $s = \tfrac12$ the path $(f \cdot g) \cdot h$ is at $g(1) = z$, while $f \cdot (g \cdot h)$ is at $f(1) = y$. They differ in speed, not in class.
3. $\psi(s) = \min(2s, 1)$. On $[0, \tfrac12]$, $f(\psi(s)) = f(2s)$, and on $[\tfrac12, 1]$, $f(\psi(s)) = f(1) = y = c_y(2s - 1)$.
:::

::: answer chk:fgrp-group
1. For a point, the only loop is constant, so the group is trivial. The slit plane is star-shaped about $(1, 0)$. The segment from $(1, 0)$ to a point $x$ of the slit plane consists of the points $(1 - t, 0) + t x$, whose second coordinate is $t x_2$. If $x_2 \ne 0$, the segment meets the $x$ axis only at $(1, 0)$. If $x_2 = 0$, then $x_1 > 0$, and the whole segment lies on the positive $x$ axis. In both cases it misses the removed half line, so the group is trivial by @exr:fgrp-star-shaped.
2. $\beta_h[f] = [c_{x_0} \cdot f \cdot c_{x_0}] = [f]$, so $\beta_h$ is the identity.
3. $X$ is not path-connected, so it is not simply connected. But a loop at $x_0$ has a connected image, which lies in the disc that contains $x_0$. That disc is convex, so $\pi_1(X, x_0)$ is trivial at each point.
:::

::: answer chk:fgrp-functor
1. $f \circ \gamma$ is the constant loop, so $f_*$ is the trivial homomorphism.
2. $i_*$ goes to the trivial group $\pi_1(\mathbb{R}^2)$, so it is trivial. Nothing follows about $\pi_1(S^1)$: a trivial homomorphism can start at any group. Only a retraction would force $i_*$ to be injective, and $S^1$ is not a retract of $\mathbb{R}^2$.
3. $h(t) = e^{2\pi i t}$ is the loop $\omega_1$. Part 1 gives $\mathrm{id} = \beta_{\omega_1} \circ \mathrm{id}$, so $\beta_{\omega_1}$ is the identity. This agrees with the formula $\beta_{\omega_1}[f] = [\omega_1]^{-1} [f] [\omega_1]$, since $\pi_1(S^1) \cong \mathbb{Z}$ is abelian.
:::

::: answer chk:fgrp-circle
1. $\tilde{f}(s) = 3 + s^2$. Then $\deg f = 4 - 3 = 1$.
2. A lift $\tilde{f}$ maps $I$ into $p^{-1}(U_+)$, the union of the disjoint open intervals $(k - \tfrac12, k + \tfrac12)$. Since $I$ is connected, $\tilde{f}(I)$ lies in one of them. So $\tilde{f}(1) - \tilde{f}(0)$ is an integer of size less than $1$, which is $0$.
3. $(1, 0) + (0, 1) - (1, 0) = (0, 1)$, the class of $b$.
4. The steps are $\sigma((1, 0), (0, 1)) = \tfrac{\pi}{2}$, $\sigma((0, 1), (-1, -1)) = \operatorname{atan2}(1, -1) = \tfrac{3\pi}{4}$ and $\sigma((-1, -1), (1, 0)) = \operatorname{atan2}(1, -1) = \tfrac{3\pi}{4}$. The sum is $2\pi$, so the degree is $1$.
5. The vertex $(1, 0)$ lies on the positive axis, and both edges at it touch the axis there. With the rule, the edge from $(0, -1)$ to $(1, 0)$ crosses upward, since $-1 < 0 \le 0$, and the edge from $(1, 0)$ to $(0, 1)$ does not cross. The count is $1$, the degree. If both edges were counted, the count would be $2$; if neither, $0$.
:::

::: answer chk:fgrp-applications
1. No. The map $x \mapsto -x$ maps the annulus to itself and has no fixed point there.
2. Here $c_1 = 0$ and $c_0 = 1$, so each $R > 1$ works, for instance $R = 2$.
3. Both punctured spaces, $\mathbb{R}^3 \setminus \{ y \} \simeq S^2$ and $\mathbb{R}^4 \setminus \{ y \} \simeq S^3$, are simply connected. Their groups agree, so the proof gives no contradiction.
:::

::: answer chk:fgrp-link-n2
1. By the proposition of Section 2.7, $w(\boldsymbol{\gamma}, \mathbf{p})$ is the degree of $\hat{\gamma}$. The segment from $(\tfrac12, 0)$ to $0$ misses the circle, so by the paragraph after that proposition the two points give the same value. For $\mathbf{p} = 0$ the loop $\hat{\gamma}$ runs twice round the unit circle, so $w = 2$. For $\mathbf{p} = (2, 0)$ the first coordinate of $\hat{\gamma}$ is at most $1 - 2 < 0$, so $\hat{\gamma}$ lies in the left half plane, and its degree is $0$ as in the solution of @exr:fgrp-punctured-plane.
2. $f \circ \gamma = \omega_3$ has degree $3$. The argument principle says that $f$ has $3$ zeros inside the circle, counted with order: the zero of order $3$ at $0$.
:::

## Exercises

::: solution exr:fgrp-star-shaped
Let $f$ be a loop at $a$. Put $H(s, t) = (1 - t) f(s) + t a$. The point $H(s, t)$ lies on the segment from $a$ to $f(s)$, so it lies in $A$. We have $H(0, t) = H(1, t) = a$, so $H$ is a path homotopy from $f$ to $c_a$, and $\pi_1(A, a)$ is trivial. $A$ is path-connected, since the segments from $a$ join $a$ to each point. For another point $x_0$, the group $\pi_1(A, x_0)$ is isomorphic to $\pi_1(A, a)$ by @thm:fgrp-basepoint.
:::

::: solution exr:fgrp-power-degree
The product $\omega_1 \cdot \omega_1 \cdots \omega_1$, with the brackets to the right, is a loop of degree $n$, since the degree is a homomorphism. By @thm:fgrp-circle, two loops at $(1, 0)$ with the same degree are path homotopic, so it is path homotopic to $\omega_n$. In complex notation $g(\omega_1(s)) = e^{2\pi i n s} = \omega_n(s)$. For a loop $f$ of degree $k$, $[f] = [\omega_1]^k$, so $g_*[f] = [\omega_n]^k$, which has degree $n k$. So $g_*$ is multiplication by $n$, an isomorphism of $\mathbb{Z}$ exactly for $n = \pm 1$.
:::

::: solution exr:fgrp-torus-meridian
By @cor:fgrp-torus, $(\omega_m, \omega_n) \simeq_p a$ exactly when $(m, n) = (1, 0)$. The second coordinate of the loop $s \mapsto (\omega_1(s), \omega_1(2s(1 - s)))$ has the lift $2s(1 - s)$, which starts and ends at $0$, so it has degree $0$. The first coordinate has degree $1$, so the loop is path homotopic to $a$. The class of $a \cdot b \cdot \bar{b}$ is $(1, 0) + (0, 1) - (0, 1) = (1, 0)$.
:::

::: solution exr:fgrp-punctured-plane
The straight line homotopy from the ellipse to the unit circle, $(1 - t)\gamma(s) + t \omega_1(s) = ((3 - 2t) \cos 2\pi s, \sin 2\pi s)$, never passes through $0$. By @lem:fgrp-degree-homotopy, applied to the normalized loops, the ellipse has degree $1$. The loop $\gamma - (5, 0)$ has first coordinate $3 \cos 2\pi s - 5 \le -2$, so it lies in the left half plane, where the angle has a continuous branch with values in $(\tfrac{\pi}{2}, \tfrac{3\pi}{2})$. A lift stays in an interval of length $\tfrac12$, so the degree is $0$. For the last claim, the radial retraction $r(x) = x / |x|$ induces an isomorphism $\pi_1(\mathbb{R}^2 \setminus \{ 0 \}, (1, 0)) \to \pi_1(S^1, (1, 0))$, by @prop:htpy-punctured-space and @thm:fgrp-homotopy-invariance. The degree round $0$ is $\deg \circ \, r_*$, an isomorphism to $\mathbb{Z}$ by @thm:fgrp-circle. So two loops have the same class exactly when they have the same degree.
:::

::: solution exr:fgrp-lean-circle
Mathlib proves the theorem as `AddCircle.windingNumberIso`, for each circle `AddCircle p` with `p > 0`. The condition `0 < p` is passed as an instance of `Fact`, which we supply. The isomorphism is a function, not a proof, so the statement wraps it in `Nonempty`.

```lean
import Mathlib.Topology.Covering.FundamentalGroupCircle

example (x : AddCircle (1 : ℝ)) :
    Nonempty (FundamentalGroup (AddCircle (1 : ℝ)) x ≃* Multiplicative ℤ) := by
  have : Fact ((0 : ℝ) < 1) := ⟨one_pos⟩
  exact ⟨AddCircle.windingNumberIso x⟩
```

The winding number of Mathlib is `AddCircle.windingNumber`, and `AddCircle.windingNumber_zsmulLoop` says that the loop that goes $n$ times round has winding number $n$, as $\deg \omega_n = n$.
:::

::: solution exr:fgrp-basepoint-iso
For a loop $f$ at $x_0$, $\beta_{h \cdot k}[f] = [\overline{h \cdot k} \cdot f \cdot h \cdot k]$. The reverse of $h \cdot k$ is $\bar{k} \cdot \bar{h}$, as a direct check of the formulas shows. So $\beta_{h \cdot k}[f] = [\bar{k} \cdot (\bar{h} \cdot f \cdot h) \cdot k] = \beta_k \beta_h [f]$, where the brackets are moved by part 1 of @prop:fgrp-path-laws, which is a path homotopy given by a reparametrization. If $h$ is a loop with $h \simeq_p c_{x_0}$, then by @lem:fgrp-product-classes $\bar{h} \cdot f \cdot h \simeq_p c_{x_0} \cdot f \cdot c_{x_0}$, and by part 2 of @prop:fgrp-path-laws this is $\simeq_p f$. Now $h \cdot \bar{h} \simeq_p c_{x_0}$ by part 3, so $\beta_{\bar{h}} \beta_h = \beta_{h \cdot \bar{h}} = \mathrm{id}$, and likewise $\beta_h \beta_{\bar{h}} = \beta_{\bar{h} \cdot h} = \mathrm{id}$.
:::

::: solution exr:fgrp-product-group
The map is well defined: a path homotopy $F$ from $\gamma$ to $\gamma'$ gives the path homotopies $\mathrm{pr}_X \circ F$ and $\mathrm{pr}_Y \circ F$. It is a homomorphism, since $\mathrm{pr}_X \circ (\gamma \cdot \delta) = (\mathrm{pr}_X \circ \gamma) \cdot (\mathrm{pr}_X \circ \delta)$ as maps, by @eq:fgrp-product, and the same holds for $\mathrm{pr}_Y$. For loops $\alpha$ at $x_0$ and $\beta$ at $y_0$, the loop $s \mapsto (\alpha(s), \beta(s))$ is continuous by @thm:spq-product-universal, and it goes to $([\alpha], [\beta])$. So the map is onto. Let $\gamma = (\alpha, \beta)$ go to $(1, 1)$, with path homotopies $H$ from $\alpha$ to $c_{x_0}$ and $G$ from $\beta$ to $c_{y_0}$. Then $(s, t) \mapsto (H(s, t), G(s, t))$ is continuous by @thm:spq-product-universal. It is $\gamma$ at $t = 0$ and constant at $t = 1$, and it is $(x_0, y_0)$ at $s = 0$ and $s = 1$. So $[\gamma] = 1$, and the kernel is trivial. By induction, $\pi_1((S^1)^n) \cong \mathbb{Z}^n$. Next, $\pi_1(S^1 \times S^2) \cong \mathbb{Z} \times \{ 1 \} \cong \mathbb{Z}$ by @prop:fgrp-sphere, and $\pi_1(S^1 \times D^2) \cong \mathbb{Z}$ and $\pi_1(S^1 \times I) \cong \mathbb{Z}$, since $D^2$ and $I$ are convex. None of these spaces is simply connected.
:::

::: solution exr:fgrp-abelian-basepoint
By the formula after @thm:fgrp-basepoint, $\beta_{h'}[f] = \gamma^{-1} \beta_h[f] \gamma$ with $\gamma = [\bar{h} \cdot h'] \in \pi_1(X, x_1)$. If the group is abelian, then $\beta_{h'} = \beta_h$, since $\pi_1(X, x_1) \cong \pi_1(X, x_0)$ is abelian too. Conversely, take $x_1 = x_0$, $h = c_{x_0}$ and $h'$ any loop at $x_0$. Then $\beta_h$ is the identity, and $\beta_{h'}$ is the conjugation by $[h']$. If they agree for all $h'$, then each element commutes with each $[h']$, so the group is abelian.
:::

::: solution exr:fgrp-topological-group
The product $f \ast g$ is continuous, as the multiplication $G \times G \to G$ composed with $(f, g)$. If $F$ and $G'$ are path homotopies from $f$ to $f_1$ and from $g$ to $g_1$, then $F \ast G'$ is a path homotopy from $f \ast g$ to $f_1 \ast g_1$, since $e e = e$. Now $(f \cdot c_e) \ast (c_e \cdot g)$ is $f(2s) e = f(2s)$ on $[0, \tfrac12]$ and $e \, g(2s - 1)$ on $[\tfrac12, 1]$, which is $f \cdot g$. Since $f \cdot c_e \simeq_p f$ and $c_e \cdot g \simeq_p g$, we get $f \cdot g \simeq_p f \ast g$. In the same way $(c_e \cdot f) \ast (g \cdot c_e) = g \cdot f$, so $g \cdot f \simeq_p f \ast g$ as well. Thus $[f][g] = [g][f]$. For $S^1 \subseteq \mathbb{C}$ this agrees with $\pi_1(S^1) \cong \mathbb{Z}$, and for the torus $S^1 \times S^1$, a topological group under the product in each factor, with $\mathbb{Z}^2$.
:::

::: solution exr:fgrp-simply-connected-paths
Let $X$ be simply connected, and let $f$ and $g$ be paths from $x_0$ to $x_1$. Then $f \cdot \bar{g}$ is a loop at $x_0$, so $f \cdot \bar{g} \simeq_p c_{x_0}$. By @prop:fgrp-path-laws, $f \simeq_p f \cdot \bar{g} \cdot g \simeq_p c_{x_0} \cdot g \simeq_p g$. Conversely, if any two paths with the same ends are path homotopic, then each loop at $x_0$ is path homotopic to $c_{x_0}$, and $X$ is path-connected by assumption.
:::

::: solution exr:fgrp-mobius-boundary
In the model of @ex:htpy-mobius, the edge $y = 1$ runs from $(0, 1)$ to $(1, 1)$, which is glued to $(0, -1)$. The edge $y = -1$ runs from $(0, -1)$ to $(1, -1)$, which is glued to $(0, 1)$. Put $g(s, 1) = e^{\pi i s}$ and $g(s, -1) = -e^{\pi i s}$. This respects the gluing, since $g(0, 1) = 1 = g(1, -1)$ and $g(0, -1) = -1 = g(1, 1)$. So it gives a continuous bijection $E \to S^1$ (@thm:spq-quotient-universal), from a compact space to a Hausdorff one, and $E \cong S^1$ by @thm:tcpt-homeomorphism. Let $e$ run the edge $y = 1$ and then the edge $y = -1$: $e(s) = (2s, 1)$ on $[0, \tfrac12]$ and $e(s) = (2s - 1, -1)$ on $[\tfrac12, 1]$. Then $g \circ e = \omega_1$, so $[e]$ generates $\pi_1(E) \cong \mathbb{Z}$.

The homotopy $H$ of @ex:htpy-mobius moves $e$ through the loops $H_t \circ e$, which run along the heights $1 - t$ and $-(1 - t)$. At $t = 1$ the loop runs along $C$ twice, in the same direction. By part 1 of @thm:fgrp-homotopy-invariance, the class of $e$ in $\pi_1(M)$ is a conjugate of the class of this loop. Since $\pi_1(M) \cong \pi_1(C) \cong \mathbb{Z}$ is abelian, the conjugate is the class itself, which is $2$ times a generator. So the inclusion $i \colon E \to M$ induces multiplication by $\pm 2$. A retraction $\rho \colon M \to E$ would give $\rho_* i_* = \mathrm{id}$ on $\mathbb{Z}$, so $2 \rho_*(1) = \pm 1$, which has no solution in $\mathbb{Z}$.
:::

::: solution exr:fgrp-compute-polygons
The tests of the package give these results.

| polygon | degree | angle sum | up | down |
| --- | --- | --- | --- | --- |
| the square, clockwise | $-1$ | $-2\pi$ | $0$ | $1$ |
| the pentagram | $2$ | $4\pi$ | $2$ | $0$ |
| the pentagram with a vertex at $(1, 0)$ | $2$ | $4\pi$ | $2$ | $0$ |
| $\omega_3$, $12$ vertices | $3$ | $6\pi$ | $3$ | $0$ |
| $\omega_{-2}$, $9$ vertices | $-2$ | $-4\pi$ | $0$ | $2$ |
| the square right of $0$ | $0$ | $0$ | $1$ | $1$ |

The polygon of $\omega_n$ has the vertices at the angles $2\pi k n / m$. Each step is the angle $2\pi n / m$ reduced into $(-\pi, \pi)$. If $m > 2|n|$, then $|2\pi n / m| < \pi$, no reduction happens, and the sum is $2\pi n$. If $m = 2|n|$, the step is $\pm \pi$ and each edge passes through $0$; the package reports this for $\omega_2$ with $4$ vertices. If $m < 2|n|$, the step is $2\pi n / m - 2\pi j$ with $j \ne 0$, and the degree is $n - j m \ne n$. For $\omega_2$ with $3$ vertices the package finds the degree $-1$.
:::

::: solution exr:fgrp-homotopy-lifting
The square is compact, so $F$ is uniformly continuous, and $\delta$ exists. For $z \in I \times I$ the points $z_k$ lie on the segment from $(0, 0)$ to $z$, in the convex square, and $|z_{k+1} - z_k| = |z| / N \le \sqrt{2} / N < \delta$. So $|F(z_{k+1}) - F(z_k)| < 2$, and $F(z_{k+1}) \ne -F(z_k)$. The function $\sigma(u, v)$ is continuous where $v \ne -u$, since $\operatorname{atan2}$ is continuous off the half line $\{ (x, 0) : x \le 0 \}$. So each term, and $\tilde{F}$, is continuous in $z$. The unit vector $F(z_{k+1})$ is $F(z_k)$ turned by the angle $\sigma(F(z_k), F(z_{k+1}))$. So $F(z)$ is $F(0, 0) = p(\tilde{x}_0)$ turned by the sum of the angles, which is $p(\tilde{F}(z))$. Finally $\tilde{F}(0, 0) = \tilde{x}_0$, since all $z_k$ are then $(0, 0)$ and each $\sigma$ is $0$.
:::

::: solution exr:fgrp-borsuk-ulam
1. Let $\tilde{f}$ be a lift of $h \circ \omega_1$. For $s \in [0, \frac12]$, $p(\tilde{f}(s + \frac12)) = h(-\omega_1(s)) = h(\omega_1(s)) = p(\tilde{f}(s))$. So $\tilde{f}(s + \frac12) - \tilde{f}(s)$ is a continuous integer valued function on $[0, \frac12]$, a constant $k$, as in the proof of @lem:fgrp-unique-lift. Then $\deg h = (\tilde{f}(1) - \tilde{f}(\frac12)) + (\tilde{f}(\frac12) - \tilde{f}(0)) = 2k$. The map $z \mapsto z^2$ in complex notation is even, and its degree is $2$ (@exr:fgrp-power-degree).
2. The projection $(x_1, x_2, x_3) \mapsto (x_1, x_2)$ is a continuous bijection from the closed upper hemisphere onto $D^2$, with the continuous inverse $(x_1, x_2) \mapsto (x_1, x_2, \sqrt{1 - x_1^2 - x_2^2})$. So $g$ composed with this inverse is a map $D^2 \to S^1$ that agrees with $h$ on $S^1$. Thus $h$ extends to $D^2$, and it is nullhomotopic by @prop:htpy-nullhomotopic-extends. A homotopy $H$ from $h$ to a constant gives the map $(s, t) \mapsto H(\omega_1(s), t)$, which satisfies @lem:fgrp-degree-homotopy. So $\deg h = 0$, which is even.
3. The distance $d(x, F)$ needs $F \ne \emptyset$. If $F_1$ and $F_2$ are both empty, then $F_3 = S^2$, and it contains each pair $x$, $-x$. If one of them is empty, replace it by the other one. The three sets still cover $S^2$, and an antipodal pair in one of the new sets lies in one of the old sets. So let $F_1$ and $F_2$ be nonempty, and let $f(x) = (d(x, F_1), d(x, F_2))$, a continuous map $S^2 \to \mathbb{R}^2$. By @thm:fgrp-borsuk-ulam-two there is $x$ with $f(x) = f(-x)$. If $d(x, F_1) = 0$, then $x \in F_1$, since $F_1$ is closed, and $d(-x, F_1) = 0$, so $-x \in F_1$. The same holds for $F_2$. Otherwise neither $x$ nor $-x$ lies in $F_1 \cup F_2$, so both lie in $F_3$.
:::

::: solution exr:fgrp-sphere
For $n \ge 1$, $\mathbb{R}^{n+1} \setminus \{ 0 \}$ is path-connected: join $x$ and $y$ by the segment if it misses $0$, and otherwise through a point off the line through $x$ and $y$, as in @ex:mcon-line-plane. The map $x \mapsto x / |x|$ maps it onto $S^n$, so $S^n$ is path-connected.

Let $f$ be a loop at $x_0$. The open hemispheres $U_v = \{ x \in S^n : x \cdot v > 0 \}$, $v \in S^n$, cover $S^n$. By @thm:cpt-lebesgue-number there are $0 = s_0 < s_1 < \dots < s_m = 1$ such that each $f([s_{j-1}, s_j])$ lies in one hemisphere $U_{v_j}$. The central projection $c(x) = x / (x \cdot v_j)$ is continuous on $U_{v_j}$, with values in the plane $L = \{ y : y \cdot v_j = 1 \}$. Its inverse is $y \mapsto y / |y|$, so it is a homeomorphism onto $L$. It maps the arc of a great circle in $U_{v_j}$, which is the intersection of $U_{v_j}$ with a plane through $0$, to a segment of $L$. Let $g_j$ be the arc from $f(s_{j-1})$ to $f(s_j)$; its image under $c$ is the segment between the images of its ends. The restriction of $f$ to $[s_{j-1}, s_j]$, run on $I$, is path homotopic in $U_{v_j}$ to $g_j$, since $c$ carries the straight line homotopy in the convex set $L$ back to $U_{v_j}$. So $f \simeq_p g_1 \cdot g_2 \cdots g_m$, up to a reparametrization (@lem:fgrp-reparametrize).

Each great circle is $S^n \cap V$ for a plane $V$ of dimension $2$. For $n \ge 2$, $V \ne \mathbb{R}^{n+1}$, so $S^n \cap V$ is closed with empty interior in $S^n$: each point of $V$ has points of $S^n$ off $V$ nearby. A finite union of closed sets with empty interior has empty interior, so it is not all of $S^n$. Let $N$ be a point off the new loop. Then the loop lies in $S^n \setminus \{ N \}$, which is homeomorphic to $\mathbb{R}^n$ by the stereographic projection from $N$ (the proof of @prop:tcpt-sphere, after a rotation that moves $N$ to the north pole). By @ex:fgrp-convex the loop is path homotopic to $c_{x_0}$ there, and so in $S^n$.
:::

::: solution exr:fgrp-no-fixed-point
Put $H(z, t) = ((1 - t) g(z) - t z) / |(1 - t) g(z) - t z|$. The denominator is never $0$. If $(1 - t) g(z) = t z$, then taking lengths gives $1 - t = t$, so $t = \tfrac12$ and $g(z) = z$, which is excluded. So $H$ is a homotopy from $g$ to $z \mapsto -z$, and it moves $g(z)$ along the shorter arc from $g(z)$ to $-z$, which avoids $z$. The antipodal map is $\omega_1(s + \tfrac12)$ on $I$, with the lift $s + \tfrac12$, so its degree is $1$. By @lem:fgrp-degree-homotopy, $\deg g = 1$. So a map of degree different from $1$ must have a fixed point.
:::

::: solution exr:fgrp-poincare
Let $\gamma$ be a loop at $1$ in $\mathbb{C} \setminus \{ 0 \}$, and write $\gamma = |\gamma| e^{2\pi i \tilde{u}}$, where $\tilde{u}$ is the lift of $\gamma / |\gamma|$ with $\tilde{u}(0) = 0$. The function $L(s) = \log|\gamma(s)| + 2\pi i \tilde{u}(s)$ is continuous, has $e^{L(s)} = \gamma(s)$ and starts at $0$. So it is the continuation of $\log z$ along $\gamma$, and it ends at $L(1) = 2\pi i \tilde{u}(1) = 2\pi i \deg \gamma$. Likewise $\sqrt{\gamma(s)}$ continues as $e^{L(s)/2}$, which ends at $e^{\pi i \deg \gamma} = (-1)^{\deg \gamma}$. The maps $[\gamma] \mapsto \deg \gamma$ and $[\gamma] \mapsto (-1)^{\deg \gamma}$ are homomorphisms onto $\mathbb{Z}$ and $\{ \pm 1 \}$. In general, a path homotopy can be cut into small squares as in @fig:fgrp-lifting-square, and on each small square the continued values do not change. So the change of the values depends only on the class of the loop, and it respects products. This gives a homomorphism from $\pi_1$ onto Poincaré's group of changes, which is thus a quotient of $\pi_1$.
:::

::: solution exr:fgrp-borsuk-antipodes
A regular tetrahedron centred at $0$ has its vertices at the angle $\arccos(-\tfrac13)$ from each other, seen from $0$. Each face, seen from $0$, lies within the angle $\arccos(\tfrac13) < \tfrac{\pi}{2}$ of the centre $v$ of the face. So its projection lies in the open hemisphere $\{ x : x \cdot v > 0 \}$, which contains no two antipodal points. The four projected faces are closed and cover $S^2$, so four closed sets do not suffice to force an antipodal pair. For the last claim, @thm:fgrp-borsuk-ulam-two gives $x$ with $f(x) = f(-x) = -f(x)$, so $f(x) = 0$.
:::
