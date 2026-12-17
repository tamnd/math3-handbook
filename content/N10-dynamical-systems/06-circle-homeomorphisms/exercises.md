---
title: Exercises
---

::: exercise exr:rotn-rotation-of-rotation {level=1}
Let $0 < \varepsilon \le 1/(8\pi)$ and $F(x) = x + \frac14 + \varepsilon \sin 8\pi x$.

1. Show that $F$ is the lift of a circle homeomorphism $f$, and that $F(x + \frac14) = F(x) + \frac14$.
2. Compute the orbit of $0$, and show that $\rho(F) = \frac14$.
3. Show that $\frac{1}{16}$ is not a periodic point of $f$. Deduce that $f$ is not conjugate to the rotation $R_{1/4}$, although the two maps have the same rotation number.
:::

::: exercise exr:rotn-sine-lift {level=1}
Let $F(x) = x + 0.1 \sin 2\pi x$.

1. Show that $F$ is the lift of a circle homeomorphism $f$, and find the fixed points of $f$ in $[0, 1)$.
2. Compute $F'$ at the fixed points, and decide which fixed point attracts and which repels.
3. Find $\rho(F)$, and describe $\omega(x)$ for every $x$, in agreement with @prop:rotn-rational-limit.
:::

::: exercise exr:rotn-fixed-point {level=1}
Let $F$ be a lift of a circle homeomorphism.

1. Show that $\min_x (F(x) - x) \le \rho(F) \le \max_x (F(x) - x)$.
2. Show that if $F(x) > x$ for all $x$, then $\rho(F) > 0$. (Hint: $F(x) - x$ has the period $1$.)
3. Deduce from part 2 and the intermediate value theorem (@thm:intermediate-value) that $\rho(F) = 0$ implies that $F$ has a fixed point. This is the case $p/q = 0/1$ of @thm:rotn-rational.
:::

::: exercise exr:rotn-arnold-half {level=2}
Let $F_{\omega, K}$ be the Arnold family @eq:rotn-arnold, with $0 \le K \le 1$.

1. Show that $F_{1/2, K}(0) = \frac12$ and $F_{1/2, K}(\frac12) = 1$, and deduce that $\rho(F_{1/2, K}) = \frac12$.
2. Let $S(x) = -x$. Show that $S \circ F_{\omega, K} \circ S = F_{-\omega, K}$, and deduce that $\rho(F_{-\omega, K}) = -\rho(F_{\omega, K})$ and $\rho(F_{1 - \omega, K}) = 1 - \rho(F_{\omega, K})$.
3. Deduce that the tongue $T_{1/2}$ is symmetric about the line $\omega = \frac12$, and that $T_{2/3}$ is the mirror image of $T_{1/3}$.
:::

::: exercise exr:rotn-rotations-conjugate {level=2}
1. Let $S(x) = -x$. Show that $S \circ R_\alpha \circ S^{-1} = R_{-\alpha}$.
2. Let $h$ be a homeomorphism of the circle of degree $-1$, and $f$ a circle homeomorphism. Show that $h \circ f \circ h^{-1}$ is a circle homeomorphism with the rotation number $-\rho(f)$. (Hint: write $h = (h \circ S) \circ S$.)
3. Deduce that $R_\alpha$ and $R_\beta$ are conjugate by some homeomorphism of the circle if and only if $\beta \equiv \alpha$ or $\beta \equiv -\alpha \pmod 1$.
:::

::: exercise exr:rotn-tongue-half {level=2}
Let $k = K/2\pi$ and $\omega = \frac12 + \delta$, and let $F = F_{\omega, K}$ be the Arnold map @eq:rotn-arnold.

1. Show that $F^2(x) - x - 1 = 2\delta + k \sin a - k \sin(a + 2\pi\delta + 2\pi k \sin a)$ with $a = 2\pi x$.
2. Expand to the second order in $\delta$ and $k$, and show that $F^2(x) - x - 1 = 2\delta - 2\pi k \delta \cos a - \pi k^2 \sin 2a$ up to terms of the third order.
3. Deduce from @eq:rotn-locked that the step of $\frac12$ has the width $K^2/4\pi$ up to terms of the third order in $K$. Compare with the width $0.0195$ at $K = \frac12$ found by @alg:rotn-tongue.
:::

::: exercise exr:rotn-composition {level=2}
Let $F$ and $G$ be lifts of circle homeomorphisms.

1. Suppose that $F \circ G = G \circ F$. Show that $\rho(F \circ G) = \rho(F) + \rho(G)$. (Hint: $(F \circ G)^n = F^n \circ G^n$, and use @eq:rotn-error twice.)
2. Let $F(x) = x + 0.15 (1 - \cos 2\pi x)$ and $G(x) = x + 0.15 (1 + \cos 2\pi x)$. Show that both are lifts of circle homeomorphisms with the rotation number $0$, and that $\rho(F \circ G) > 0$.
3. Do $F$ and $G$ of part 2 commute?
:::

::: exercise exr:rotn-pruefer-zeros {level=2}
Let $p > 0$ and $Q$ be continuous with the period $T > 0$, and let $F$ be the Prüfer map of $(p y')' + Q y = 0$ from @sec:rotn-homeomorphisms.

1. Let $N(t)$ be the number of zeros of a solution $y \ne 0$ in $(0, t]$. Show that $N(nT)/n \to \rho(F)$ as $n \to \infty$, and that the limit is the same for all solutions.
2. Find $\rho(F)$ when $p = 1$ and $Q = c^2$ is a positive constant, from the zeros of $\sin(ct)$.
3. Show that $\rho(F) = 0$ when $Q \le 0$. (Hint: show from $(p y')' = -Q y$ that a solution $y \ne 0$ has at most one zero.)
:::

::: exercise exr:rotn-three-gaps {level=2}
Let $\rho = \sqrt2 - 1 = [0; 2, 2, 2, \ldots]$, with the convergent denominators $1, 2, 5, 12, \ldots$.

1. Compute $\| \rho \|$, $\| 2\rho \|$ and $\| 5\rho \|$ to four places.
2. For $2 \le N \le 7$, list the lengths of the arcs cut out by $j\rho \bmod 1$, $0 \le j < N$. Check @prop:rotn-three-distance, and check that the shortest length is $\| q\rho \|$ for the largest $q_k < N$.
3. Show that $0.2426 = \| \rho \| - \| 2\rho \|$ and $\| 5\rho \| = \| \rho \| - 2 \| 2\rho \|$. Explain the second identity by the recurrence $q_2 = 2q_1 + q_0$ and the signs of $q_k \rho - p_k$ in @prop:rotn-closest-returns.
:::

::: exercise exr:rotn-inverse {level=2}
Let $f$ be a circle homeomorphism with the lift $F$.

1. Show that $F^{-1}$ is a lift of $f^{-1}$ and that $\rho(F^{-1}) = -\rho(F)$.
2. Show that $\rho(F^{-k}) = -k \rho(F)$ for every $k \ge 1$, and that $\rho(f^{-1}) = -\rho(f)$ on the circle.
3. Show that $f$ and $f^{-1}$ have the same periodic points, and check that this agrees with @thm:rotn-rational.
:::

::: exercise exr:rotn-staircase-compute {level=2 compute=true}
Use the function `Tongue` of the package `rotation` (@alg:rotn-tongue).

1. Compute the width of the step of $p/q$ at $K = 1$ for every fraction $p/q$ in $(0, 1)$ with $q \le 8$, and add the steps of $0$ and $1$ inside $[0, 1]$, each of the width $K/2\pi$. What fraction of $[0, 1]$ do the steps with $q \le 5$ fill, and those with $q \le 8$?
2. Repeat for $K = \frac12$.
3. Compare the two totals as $q$ grows with the results of Świątek and Arnold quoted in @sec:rotn-staircase.
:::

::: exercise exr:rotn-lean {level=2 lean=true}
Mathlib represents a lift of a circle map of degree $1$ by the type `CircleDeg1Lift`, its translation number by `CircleDeg1Lift.translationNumber`, and the translation by $\alpha$ by `CircleDeg1Lift.translate (Multiplicative.ofAdd α)`. Prove in Lean that the translation by $\alpha$ has the translation number $\alpha$, and that its $n$-th power has the translation number $n\alpha$. Prove also that a conjugate of it by an invertible lift has the translation number $\alpha$.
:::

::: exercise exr:rotn-semiconjugate-rho {level=3}
Let $F$ and $G$ be lifts of circle homeomorphisms, and let $H \colon \mathbb{R} \to \mathbb{R}$ be continuous and nondecreasing with $H(x + 1) = H(x) + 1$ and $H \circ F = G \circ H$.

1. Show that $|H(x) - x - H(0)| < 1$ for all $x$.
2. Show that $\rho(F) = \rho(G)$. This is the step of the proof of @prop:rotn-denjoy-example that uses @prop:rotn-conjugacy for a map that is only monotone.
3. Is the result true if $H$ is continuous with $H(x + 1) = H(x) + 1$ but not monotone?
:::

::: exercise exr:rotn-rational-alternate {level=3}
Let $f$ be a $C^1$ circle diffeomorphism with $\rho(f) = p/q$ in lowest terms. Suppose that $f$ has finitely many periodic points, and that $(f^q)'(x) \ne 1$ at each of them.

1. Show that $(f^q)'$ takes the same value at all the points of a periodic orbit.
2. Let $g(x) = F^q(x) - x - p$ for the lift $F$ with $\rho(F) = p/q$. Show that the zeros of $g$ in $[0, 1)$ are the periodic points, and that the sign of $g'$ alternates from one zero to the next.
3. Deduce that the attracting and the repelling periodic orbits of $f$ alternate around the circle, and that there are as many of each kind. Check this on @fig:rotn-periodic.
:::

::: exercise exr:rotn-order {level=3}
Prove the rational case of @prop:rotn-order. Let $\rho(F) = p/q$ in lowest terms, and let $F^q(x) = x + p$.

1. Show that $F^{n + q}(x) = F^n(x) + p$ for all $n$, so that every point $F^n(x) + m$ equals some $F^j(x) + m'$ with $0 \le j < q$.
2. Let $y = F^{j}(x)$, $0 < k < q$ and $m \in \mathbb{Z}$. Show that $F^k(y) \ne y + m$. Show that $F^k(y) < y + m$ implies $F^{qk}(y) < y + qm$, and deduce that $kp < qm$. Show in the same way that $F^k(y) > y + m$ implies $kp > qm$.
3. Deduce @eq:rotn-order with $\le$ in place of $<$. Deduce that the points $x_j = \pi(F^j(x))$, $0 \le j < q$, lie on the circle in the cyclic order of the points $jp/q \bmod 1$.
:::

::: exercise exr:rotn-poincare-limit {level=3}
Let $f$ be a circle homeomorphism with an irrational rotation number $\rho$, and let $h$ be the semiconjugacy of @thm:rotn-poincare. Let $E$ be the union of the interiors of the fibers $h^{-1}(t)$ that are arcs, and let $\Omega$ be the complement of $E$.

1. Show that $f(E) = E$, and that $E$ is a union of countably many wandering intervals.
2. Let $x \in \mathbb{S}$ and $y \in \Omega$. Show that $y \in \omega(x)$. (Hint: $h$ is not constant on any open arc $U$ around $y$, so $h(U)$ contains an open arc, and the forward orbit of $h(x)$ under $R_\rho$ is dense.)
3. Show that $\omega(x) \subseteq \Omega$, so that $\omega(x) = \Omega$ for all $x$.
4. Show that $\Omega$ is closed, has no isolated points, and is either the whole circle or has no interior.
:::

::: exercise exr:rotn-denjoy-source {level=4 source=denjoy1932}
Denjoy's paper on the curves defined by differential equations on the torus [@denjoy1932] contains both his theorem and his example.

1. Find the condition on the derivative under which Denjoy proves that the return map has no wandering interval. Compare it with the hypothesis of @thm:rotn-denjoy.
2. Find his construction of a $C^1$ example with a wandering interval. How does he choose the lengths of the inserted arcs, and how does he make the derivative continuous?
3. Denjoy works with the flow on the torus, not with the circle map. Translate one of his statements about the integral curves into a statement about the orbits of the return map.
:::

::: exercise exr:rotn-arnold-source {level=4 source=arnold1961}
Arnold's paper on small denominators and the maps of the circle onto itself [@arnold1961] studies the family $x \mapsto x + \omega + \varepsilon \sin 2\pi x$ and the analytic conjugacy to a rotation.

1. Find the figure of the regions in the plane of the parameters where the rotation number is rational. What does Arnold say about their shape near $\varepsilon = 0$?
2. Find the condition on the rotation number under which he proves that an analytic map close to a rotation is analytically conjugate to it. Relate it to the continued fractions of @sec:rotn-link-t1.
3. Arnold also proves that for small $\varepsilon$ most $\omega$ give an irrational rotation number. In what sense of "most"?
:::
