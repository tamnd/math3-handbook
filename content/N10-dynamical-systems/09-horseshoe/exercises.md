---
title: Exercises
---

::: exercise exr:hors-itinerary {level=1}
Let $p = (0.1, 0.8)$ and let $f$ be the horseshoe map of @def:hors-horseshoe.

1. Compute $f(p)$, $f^2(p)$, $f^3(p)$ and $f^{-1}(p)$, and show that $f^{-1}(p)$ has no preimage in $S$.
2. Which of the four boxes of @fig:hors-opening contains $p$? Give the symbols $s_{-1}$, $s_0$, $s_1$, $s_2$ and $s_3$ of the strips that $f^k(p)$ visits.
3. Show that the forward orbit of $p$ stays in $S$ forever, and that $f^k(p)$ approaches the orbit of period $2$ through $(\frac{3}{10}, \frac{9}{10})$.
:::

::: exercise exr:hors-henon-inverse {level=1}
1. Check by composing that $H^{-1}$ of @eq:hors-henon is the inverse of $H$, on both sides.
2. Check that $L \circ H = F \circ L$ for $L(x, y) = (ax, ay/b)$ and $F$ of @eq:hors-henon-f, and that $L \circ H^{-1} = F^{-1} \circ L$.
3. For $a = 1.4$ and $b = 0.3$, compute $H(0, 0)$, $H^2(0, 0)$ and $H^{-1}(0, 0)$.
:::

::: exercise exr:hors-henon-fixed {level=1}
1. Show that the fixed points of $H$ are the points $(x, bx)$ with $a x^2 + (1 - b) x - 1 = 0$, and that for $a \ne 0$ they exist exactly when $4a \ge -(1 - b)^2$.
2. Compute them for $a = 1.4$ and $b = 0.3$, and compare with @ex:hgr-henon.
3. Show that the fixed points of $F$ are the points $(u, u)$ with $u^2 + (1 - b) u - a = 0$, and compute them for $a = 5$ and $b = 0.3$.
:::

::: exercise exr:hors-period-two {level=2}
1. Find the points of the horseshoe with $f^2(p) = p$, and their codes.
2. How many points have $f^4(p) = p$, how many of them have the prime period $4$, and how many orbits do these form?
3. Find the point with the code that repeats $0001$, by the method of @ex:hors-period-three.
:::

::: exercise exr:hors-linear-dimension {level=2}
Change the horseshoe so that it stretches by $4$ and contracts by $5$: $V_0 = [0, \frac14] \times [0, 1]$, $V_1 = [\frac34, 1] \times [0, 1]$, and $f(x, y) = (4x, \frac15 y)$ on $V_0$ and $(4 - 4x, 1 - \frac15 y)$ on $V_1$.

1. Show that $\Lambda = C' \times C''$, where $C'$ is the Cantor set built by keeping the outer quarters and $C''$ the one built by keeping the outer fifths.
2. A Cantor set built from $2$ copies of itself scaled by $r$ has the similarity dimension $\log 2 / \log(1/r)$. Compute it for $C'$ and $C''$, and their sum.
3. Show that $f$ on $\Lambda$ is still conjugate to the two-sided shift.
:::

::: exercise exr:hors-cat-cones {level=2}
Let $A$ be the matrix of the cat map, and $F_k$ the Fibonacci numbers, $F_0 = 0$, $F_1 = 1$.

1. Show that $A^n$ has the rows $(F_{2n+1}, F_{2n})$ and $(F_{2n}, F_{2n-1})$, and that the slopes of the edges of $A^n C$, for the quadrant $C$, tend to $S = (\sqrt5 - 1)/2$.
2. With the norm $\lvert v_1 \rvert + \lvert v_2 \rvert$, show that $\lVert A v \rVert \ge 2 \lVert v \rVert$ for $v$ in the quadrant $\{ v_1, v_2 \ge 0 \}$, and that $A^{-1}$ maps the quadrant $\{ v_1 \ge 0 \ge v_2 \}$ into itself with $\lVert A^{-1} v \rVert \ge 2 \lVert v \rVert$.
3. Explain how part 2 gives an invariant cone test like @prop:hors-cones for the cat map.
:::

::: exercise exr:hors-jacobian {level=2}
1. Show that $\det DH(x, y) = -b$ at every point, and that $\det DF = -b$ too.
2. Compute the area of Hénon's quadrilateral $Q$ of @fig:hors-henon-attractor by the shoelace formula, and the area of $H^5(Q)$.
3. Explain why $H$ reverses orientation for $b > 0$, by following the corners of a small square.
:::

::: exercise exr:hors-henon-period-two {level=2}
1. Show that $F$ has an orbit of prime period $2$ exactly when $4a > 3(1 - b)^2$, and that then $u_0 + u_1 = 1 - b$ and $u_0 u_1 = (1 - b)^2 - a$.
2. Compute the orbit for $a = 5$ and $b = 0.3$, and compare with the output of @alg:hors-periodic in Section 9.5.
3. Compute the orbit of period $2$ of $H$ for $a = 1.4$ and $b = 0.3$, and check that it has the period $2$.
:::

::: exercise exr:hors-henon-expansive {level=2}
1. Let $a$ satisfy @eq:hors-threshold. Show that $F$ on $\Lambda_F$ is expansive with every constant $c < 2m$ in the max norm.
2. Compute $2m$ for $a = 5$, $b = 0.3$, and for $a = 10$, $b = 0.3$.
3. Why is a constant above $2R$ not possible?
:::

::: exercise exr:hors-model {level=2}
Take the model of Section 9.6 with $\kappa = 2$, $\delta = 0.2$ and $N = 1$.

1. Find the smallest $n$, then $M$, $D_0$, $D_1$, $F(D_0)$ and $F(D_1)$.
2. Find the fixed point of $F$ in $D_1$ and its orbit under $f$. What is its period?
3. Find the point of period $2$ of $F$ whose orbit visits $D_0$ and $D_1$.
:::

::: exercise exr:hors-compute {level=2 compute=true}
Use the functions `Orbit`, `Periodic` and `Boxes` of the package `horseshoe` (@alg:hors-periodic, @alg:hors-henon), with $a = 5$ and $b = 0.3$.

1. Compute the orbits with the codes $0011$, $0111$ and $0001$, and their residuals.
2. Count the points with $F^n(z) = z$ for $n \le 12$, and compare with $2^n$. Repeat for $b = -0.3$ and $n \le 4$.
3. Run `Boxes` with the tolerance $0.01$ for $n = 1, 2, 3$, and count the boxes and the distinct codes. What does `Orbit` report for $a = 4$?
:::

::: exercise exr:hors-lean {level=2 lean=true}
In Lean, define the Hénon map and the map of @eq:hors-henon as functions `ℝ × ℝ → ℝ × ℝ` with parameters `a b : ℝ`. Prove that for `b ≠ 0` each is a left and a right inverse of the other. Split the pair with `Prod.mk.injEq`, and finish each coordinate with `field_simp` and `ring`.
:::

::: exercise exr:hors-two-branches {level=3}
Let $I = [c, d]$, and let $I_0, I_1 \subset I$ be disjoint closed intervals, with affine maps $g_i$ of $I_i$ onto $I$ of slope of modulus at least $\kappa > 1$.

1. Show that the set $K$ of the points of $I$ whose orbits under $g = g_0 \cup g_1$ stay in $I_0 \cup I_1$ is compact and has no interior points.
2. Prove the analogue of @lem:hors-tent-itinerary: the itinerary is a homeomorphism from $K$ onto $\Sigma_2$.
3. Explain how this completes the proof of @thm:hors-smale-birkhoff in the model.
:::

::: exercise exr:hors-cones {level=3}
Complete the proof of @prop:hors-cones: construct $E^s_p \subset C^s$ from condition (S), show that it is a line with $Df(p) E^s_p = E^s_{f(p)}$, and prove $\lVert Df^n(p) v \rVert \le \mu^{-n} \lVert v \rVert$ for $v \in E^s_p$.
:::

::: exercise exr:hors-henon-bound {level=3}
Let $a$ satisfy @eq:hors-threshold, and let $u$ and $u'$ be the orbits in $\Lambda_F$ with codes $s$ and $s'$ that agree at the places $\lvert k \rvert \le n$.

1. Show that $e_k = \lvert u_k - u'_k \rvert$ satisfies $e_k \le 2R$ for all $k$, and $e_k \le \theta \max(e_{k-1}, e_{k+1})$ for $\lvert k \rvert \le n$.
2. Deduce $e_k \le 2R \theta^{n + 1 - \lvert k \rvert}$ for $\lvert k \rvert \le n$, and that the points $(u_0, u_{-1})$ and $(u'_0, u'_{-1})$ are at most $2R\theta^n$ apart.
3. Use part 2 to show directly that the inverse of the code $h$ of @thm:hors-henon is continuous, and bound the diameter of the set of the points of $\Lambda_F$ whose codes have given symbols $s_{-n}, \ldots, s_{n-1}$.
:::

::: exercise exr:hors-hyperbolic-limit {level=3}
Under the hypotheses of @prop:hors-cones, show that for each $v \in C^u$ with $v \ne 0$ the lines through $Df^n(f^{-n}(p)) v$ converge to $E^u_p$ as $n \to \infty$, at a geometric rate. Use this to show that $E^u_p$ depends continuously on $p$, without part 2 of @thm:hors-hyperbolic.
:::

::: exercise exr:hors-smale-source {level=4 source=smale1965}
Read Smale's paper on diffeomorphisms with many periodic points. Compare his horseshoe with @def:hors-horseshoe. How does he get the conjugacy to a shift, and what does he deduce about the periodic points of a diffeomorphism with a transverse homoclinic point?
:::

::: exercise exr:hors-henon-source {level=4 source=henon1976}
Read Hénon's paper on the map that carries his name. Compare his map with @eq:hors-henon and the parameters with those of @fig:hors-henon-attractor. Check with a short program that his quadrilateral is mapped into itself, and describe what he saw when he magnified the attractor.
:::
