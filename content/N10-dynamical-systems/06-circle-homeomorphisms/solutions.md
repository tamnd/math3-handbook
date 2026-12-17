---
title: Solutions
---

## Check yourself

::: answer chk:rotn-homeomorphisms
1. Only the second. The derivative of $x + \frac12 \sin 2\pi x$ is $1 + \pi \cos 2\pi x$, which is $1 - \pi < 0$ at $x = \frac12$, so the map is not increasing. The derivative of $x + \frac{1}{2\pi} \cos 2\pi x$ is $1 - \sin 2\pi x \ge 0$, with zeros only at the points $\frac14 + k$, so the map increases, and it commutes with the translation by $1$. The map $2x$ has degree $2$.
2. $F(2) = F(0) + 2 = 2.3$, and $F^{-1}(1.3) = 1$, since $F(1) = F(0) + 1 = 1.3$.
3. $F_{\omega, 1}(0) = \omega$, so $f_{\omega, 1}(0) = 0$ exactly when $\omega$ is an integer.
:::

::: answer chk:rotn-rotation-number
1. $F^n(x) - x = 3.25 n$, so $\rho(F) = 3.25$, and the rotation number of the circle map is $\frac14$.
2. By @eq:rotn-error with $x = 0$, $|41.7 - 100 \rho(F)| < 1$, so $0.407 < \rho(F) < 0.427$.
3. $(F^k)^n(x) - x = F^{kn}(x) - x$, so $\big( (F^k)^n(x) - x \big)/n = k \cdot \big( F^{kn}(x) - x \big)/(kn)$, which tends to $k \rho(F)$.
:::

::: answer chk:rotn-rational
1. By @thm:rotn-rational it is $p/6$ in lowest terms, so $\frac16$ or $\frac56$ modulo $1$.
2. No. A fixed point gives $\rho = 0 = 0/1$, and then every periodic point has the prime period $1$.
3. The point $x_j$ sits where $3j/7 \bmod 1$ sits for the rotation. The point that follows $0$ is $\frac17$, and $3j \equiv 1 \pmod 7$ gives $j = 5$. So $x_5$ follows $x_0$.
:::

::: answer chk:rotn-irrational
1. No. The number $\sqrt2 - 1$ is irrational, and by @thm:rotn-rational such a map has no periodic points.
2. A conjugacy $h$ with $h \circ f = R_\rho \circ h$ maps the orbit of $x$ onto the orbit of $h(x)$, which is dense by @thm:orb-irrational-rotation. The homeomorphism $h^{-1}$ maps a dense set onto a dense set.
3. By @thm:rotn-poincare, $\omega(x) = \Omega$, the Cantor set that is left when the arcs $I_n$ are removed. The point $x$ itself is not in it.
:::

::: answer chk:rotn-denjoy
1. $F'(x) = 1 + \frac12 \cos 2\pi x$ falls from $\frac32$ at $x = 0$ to $\frac12$ at $x = \frac12$ and rises back to $\frac32$. So $\log F'$ falls by $\log 3$ and rises by $\log 3$, and $V = 2 \log 3 = 2.197$.
2. The example has a wandering interval, so by the theorem $\log f'$ cannot have bounded variation. In particular even the $C^1$ version is not $C^2$. The affine version is not even differentiable at the ends of the arcs $I_n$.
3. No. It is a homeomorphism, but $F_{\omega, 1}'(\frac12) = 0$, so its inverse is not differentiable at $f(\frac12)$.
:::

::: answer chk:rotn-staircase
1. The displacement $F(x) - x = \omega + \frac{1}{4\pi} \sin 2\pi x$ takes all the values in $[\omega - \frac{1}{4\pi}, \omega + \frac{1}{4\pi}]$. So $f$ has a fixed point exactly when this interval contains an integer, that is, when $\omega$ is within $1/4\pi = 0.0796$ of an integer: $\omega \in [0, 0.0796] \cup [0.9204, 1)$.
2. For $K = 0$, $\rho(\omega) = \omega$ increases strictly, so it is constant on no interval.
3. $F_{\omega + 1, 1} = F_{\omega, 1} + 1$, so $\rho(\omega + 1) = \rho(\omega) + 1$. The value $\frac32$ is taken on $[1.4630, 1.5370]$.
:::

::: answer chk:rotn-link-t1
1. The partial quotients $a_1 = 1$, $a_2 = 2$, $a_3 = 1$, $a_4 = 2$, $a_5 = 1$ give $q_1 = 1$, $q_2 = 3$, $q_3 = 4$, $q_4 = 11$ and $q_5 = 15$. So the first five closest return times are $1, 3, 4, 11, 15$, with $\| q\rho \| = 0.268$, $0.196$, $0.072$, $0.053$ and $0.019$.
2. The orbit $(x_0 + t, y_0 + 2t/5)$ comes back to its start first at $t = 5$. So it winds $5$ times in the $x$ direction and twice in the $y$ direction.
3. One: the three arcs all have the length $\frac13$.
:::

## Exercises

::: solution exr:rotn-rotation-of-rotation
1. $F'(x) = 1 + 8\pi\varepsilon \cos 8\pi x \ge 1 - 8\pi\varepsilon \ge 0$, with at most finitely many zeros in $[0, 1]$, so $F$ increases, and $F(x + 1) = F(x) + 1$. By @lem:rotn-lift it is the lift of a circle homeomorphism. Since $\sin(8\pi x + 2\pi) = \sin 8\pi x$, $F(x + \frac14) = x + \frac12 + \varepsilon \sin 8\pi x = F(x) + \frac14$.
2. $F(0) = \frac14$, and by part 1, $F(\frac14) = \frac12$, $F(\frac12) = \frac34$ and $F(\frac34) = 1$. So $F^4(0) = 1$, $F^{4n}(0) = n$, and $\rho(F) = \frac14$.
3. Let $G(x) = F(x) - \frac14 = x + \varepsilon \sin 8\pi x$. By part 1, $F$ is $G$ followed by the translation by $\frac14$, which commutes with $G$, so $F^4(x) = G^4(x) + 1$. The map $G$ fixes $0$ and $\frac18$, increases, and has $G(x) > x$ on $(0, \frac18)$. So it maps $(0, \frac18)$ into itself, and $G^4(\frac{1}{16}) > \frac{1}{16}$. Hence $F^4(\frac{1}{16}) \ne \frac{1}{16} + 1$, and by @thm:rotn-rational the point is not periodic. Every point is periodic for $R_{1/4}$, and a conjugacy maps periodic points to periodic points (@thm:orb-conjugacy-keeps), so $f$ is not conjugate to $R_{1/4}$.
:::

::: solution exr:rotn-sine-lift
1. $F'(x) = 1 + 0.2\pi \cos 2\pi x \ge 1 - 0.2\pi > 0$ and $F(x + 1) = F(x) + 1$, so $F$ is the lift of a circle homeomorphism. The fixed points in $[0, 1)$ solve $\sin 2\pi x = 0$: they are $0$ and $\frac12$.
2. $F'(0) = 1 + 0.2\pi = 1.628$, so $0$ repels, and $F'(\frac12) = 1 - 0.2\pi = 0.372$, so $\frac12$ attracts.
3. A fixed point gives $\rho(F) = 0$. On $(0, \frac12)$, $F(x) > x$, and $F$ maps the interval into itself, so the orbit of each such $x$ increases to a fixed point, which is $\frac12$. On $(\frac12, 1)$ the orbits decrease to $\frac12$. So $\omega(x) = \{ \frac12 \}$ for $x \ne 0$, and $\omega(0) = \{ 0 \}$. Both are periodic orbits, as @prop:rotn-rational-limit says.
:::

::: solution exr:rotn-fixed-point
1. Write $x_i = F^i(x)$. Then $F^n(x) - x = \sum_{i < n} (F(x_i) - x_i)$ lies between $n \min (F(y) - y)$ and $n \max (F(y) - y)$. Divide by $n$ and let $n \to \infty$.
2. The function $F(x) - x$ is continuous and has the period $1$, so it attains its minimum $c$ on $[0, 1]$, and $c > 0$. By part 1, $\rho(F) \ge c > 0$.
3. If $\rho(F) = 0$, then by part 2 neither $F(x) > x$ for all $x$ nor, by the same argument, $F(x) < x$ for all $x$. So $F(x) - x$ takes both signs, and by @thm:intermediate-value it vanishes somewhere.
:::

::: solution exr:rotn-arnold-half
1. With $k = K/2\pi$, $F_{1/2, K}(0) = \frac12 + k \sin 0 = \frac12$ and $F_{1/2, K}(\frac12) = 1 + k \sin \pi = 1$. So $F^2(0) = 1$, $F^{2n}(0) = n$, and $\rho = \frac12$.
2. $S(F_{\omega, K}(S(x))) = -(-x + \omega - k \sin 2\pi x) = x - \omega + k \sin 2\pi x = F_{-\omega, K}(x)$. So $F_{-\omega, K}^n = S \circ F_{\omega, K}^n \circ S$, and $F_{-\omega, K}^n(x) - x = -\big( F_{\omega, K}^n(-x) - (-x) \big)$. Divide by $n$: $\rho(F_{-\omega, K}) = -\rho(F_{\omega, K})$. Since $F_{1 - \omega, K} = F_{-\omega, K} + 1$, @thm:rotn-rotation-number gives $\rho(F_{1 - \omega, K}) = 1 - \rho(F_{\omega, K})$.
3. By part 2, $\rho(F_{1 - \omega, K}) = \frac12$ exactly when $\rho(F_{\omega, K}) = \frac12$, and $\rho(F_{1 - \omega, K}) = \frac23$ exactly when $\rho(F_{\omega, K}) = \frac13$. So $(\omega, K) \mapsto (1 - \omega, K)$ maps $T_{1/2}$ onto itself and $T_{1/3}$ onto $T_{2/3}$.
:::

::: solution exr:rotn-rotations-conjugate
1. $S(R_\alpha(S^{-1}(x))) = -(-x + \alpha) = x - \alpha$.
2. The map $g = h \circ S$ has the degree $(-1)(-1) = 1$, so it is a circle homeomorphism, and $h = g \circ S$ since $S^2 = \mathrm{id}$. Then $h \circ f \circ h^{-1} = g \circ (S \circ f \circ S) \circ g^{-1}$. The map $S \circ f \circ S$ has the lift $x \mapsto -F(-x)$, which increases and has degree $1$, and as in @exr:rotn-arnold-half its translation number is $-\rho(F)$. By @prop:rotn-conjugacy, $\rho(h \circ f \circ h^{-1}) = \rho(S \circ f \circ S) = -\rho(f)$.
3. A homeomorphism of the circle has degree $\pm 1$. If $h \circ R_\alpha \circ h^{-1} = R_\beta$, then $\beta \equiv \alpha$ by @prop:rotn-conjugacy when the degree is $1$, and $\beta \equiv -\alpha$ by part 2 when it is $-1$. Conversely, the identity and $S$ give the conjugacies.
:::

::: solution exr:rotn-tongue-half
1. $F(x) = x + \frac12 + \delta + k \sin a$, so $2\pi F(x) = a + \pi + 2\pi\delta + 2\pi k \sin a$, and $\sin 2\pi F(x) = -\sin(a + 2\pi\delta + 2\pi k \sin a)$. Then $F^2(x) - x - 1 = (F(x) - x - \frac12) + (\delta + k \sin 2\pi F(x)) - \frac12$ gives the formula.
2. Put $e = 2\pi\delta + 2\pi k \sin a$. Then $\sin(a + e) = \sin a + e \cos a + O(e^2)$, and $k \cdot O(e^2)$ is of the third order. So $F^2(x) - x - 1 = 2\delta - k e \cos a = 2\delta - 2\pi k\delta \cos a - \pi k^2 \sin 2a$ up to the third order.
3. If $\omega$ lies on the step, the expression of part 2 takes the value $0$, so $2|\delta| \le 2\pi k |\delta| + \pi k^2 + O(k^3)$, and $\delta = O(k^2)$. Then $2\pi k\delta \cos a = O(k^3)$, and the maximum and the minimum over $a$ are $2\delta \pm \pi k^2$ up to $O(k^3)$. By @eq:rotn-locked the step is $|\delta| \le \frac12 \pi k^2 + O(k^3)$, of the width $\pi k^2 = K^2/4\pi$. At $K = \frac12$ this is $0.0199$, close to the computed $0.0195$.
:::

::: solution exr:rotn-composition
1. Since $F$ and $G$ commute, $(F \circ G)^n = F^n \circ G^n$. Put $y = G^n(0)$. Then $(F \circ G)^n(0) = (F^n(y) - y) + G^n(0)$, and by @eq:rotn-error both terms are within $1$ of $n\rho(F)$ and $n\rho(G)$. Divide by $n$.
2. $F'(x) = 1 + 0.3\pi \sin 2\pi x \ge 1 - 0.3\pi > 0$, and in the same way $G' > 0$. Both commute with the translation by $1$. $F$ fixes $0$ and $G$ fixes $\frac12$, so both have the rotation number $0$. Now $F(y) \ge y$ and $G(y) \ge y$ for all $y$, so $F(G(x)) \ge G(x) \ge x$. Equality would need $G(x) = x$, so $x \in \frac12 + \mathbb{Z}$, and $F(G(x)) = G(x)$, so $G(x) \in \mathbb{Z}$; both cannot hold. So $F(G(x)) > x$ for all $x$, and $\rho(F \circ G) > 0$ by @exr:rotn-fixed-point.
3. No. If they commuted, part 1 would give $\rho(F \circ G) = 0$.
:::

::: solution exr:rotn-pruefer-zeros
1. @sec:rotn-homeomorphisms shows that $|N(nT) - (F^n(x) - x)| \le 1$, where $x = \theta(0)/\pi$. Divide by $n$ and use @thm:rotn-rotation-number. The limit does not depend on $x$, so it is the same for all solutions.
2. The solutions are $y = A \sin(ct + \varphi)$, with zeros spaced by $\pi/c$. So $N(nT) = ncT/\pi + O(1)$, and $\rho(F) = cT/\pi$.
3. Suppose that $y$ has zeros $t_1 < t_2$, and that $y > 0$ on $(t_1, t_2)$, replacing $y$ by $-y$ if needed. Then $y'(t_1) > 0$, since $y'(t_1) = 0$ would make $y \equiv 0$. On $(t_1, t_2)$, $(p y')' = -Q y \ge 0$, so $p y'$ does not decrease and stays positive, and $y$ increases on $[t_1, t_2]$. This contradicts $y(t_2) = 0$. So $N(t) \le 1$ for all $t$, and $\rho(F) = 0$.
:::

::: solution exr:rotn-three-gaps
1. $\rho = 0.41421$, so $\| \rho \| = 0.4142$, $\| 2\rho \| = 1 - 0.8284 = 0.1716$ and $\| 5\rho \| = 2.0711 - 2 = 0.0711$.
2. The lengths are $\{ 0.4142, 0.5858 \}$ for $N = 2$, $\{ 0.1716, 0.4142 \}$ for $N = 3$, $\{ 0.1716, 0.2426, 0.4142 \}$ for $N = 4$, $\{ 0.1716, 0.2426 \}$ for $N = 5$, $\{ 0.0711, 0.1716, 0.2426 \}$ for $N = 6$ and $\{ 0.0711, 0.1716 \}$ for $N = 7$. There are at most three, and $0.1716 + 0.2426 = 0.4142$ and $0.0711 + 0.1716 = 0.2427$ agree with @prop:rotn-three-distance up to rounding. The shortest length is $\| \rho \|$ for $N = 2$, $\| 2\rho \|$ for $3 \le N \le 5$ and $\| 5\rho \|$ for $N = 6, 7$.
3. $\| \rho \| = \rho$ and $\| 2\rho \| = 1 - 2\rho$, so $\| \rho \| - \| 2\rho \| = 3\rho - 1 = 0.2426$ and $\| \rho \| - 2 \| 2\rho \| = 5\rho - 2 = \| 5\rho \|$. In general $q_{k+1}\rho - p_{k+1} = a_{k+1} (q_k \rho - p_k) + (q_{k-1}\rho - p_{k-1})$, and the two terms have opposite signs by @prop:rotn-closest-returns. So $\| q_{k+1}\rho \| = \| q_{k-1}\rho \| - a_{k+1} \| q_k \rho \|$; here $k = 1$ and $a_2 = 2$.
:::

::: solution exr:rotn-inverse
1. From $\pi \circ F = f \circ \pi$ we get $\pi \circ F^{-1} = f^{-1} \circ \pi$, so $F^{-1}$ is a lift of $f^{-1}$. Put $y = F^{-n}(x)$. Then $F^{-n}(x) - x = -(F^n(y) - y)$, which is within $1$ of $-n\rho(F)$ by @eq:rotn-error. Divide by $n$.
2. $F^{-k} = (F^k)^{-1}$, so by part 1 and the third question of @sec:rotn-rotation-number, $\rho(F^{-k}) = -\rho(F^k) = -k\rho(F)$. Passing to the circle gives $\rho(f^{-1}) = -\rho(f)$.
3. $f^n(x) = x$ if and only if $x = f^{-n}(x)$. This agrees with @thm:rotn-rational, since $p/q$ and $-p/q$ have the same denominator $q$.
:::

::: solution exr:rotn-staircase-compute
1. For $K = 1$, `Tongue` gives the widths $0.0740$ for $\frac12$, $0.0306$ for $\frac13$ and $\frac23$, $0.0159$ for $\frac14$ and $\frac34$, and $0.0102$ for $\frac25$ and $\frac35$. With the steps of $0$ and $1$, of the total width $1/\pi = 0.318$, the steps with $q \le 5$ fill $0.524$ of $[0, 1]$, and those with $q \le 8$ fill $0.577$.
2. For $K = \frac12$ the steps of $0$ and $1$ have the total width $1/2\pi = 0.159$, the step of $\frac12$ has the width $0.0195$ and that of $\frac13$ the width $0.0042$. The steps with $q \le 5$ fill $0.191$, and those with $q \le 8$ fill $0.192$.
3. At $K = 1$ the total grows slowly with $q$, and Świątek's theorem says that it tends to $1$. At $K = \frac12$ the new steps add almost nothing, and the total stays far below $1$. This agrees with Arnold's result that the irrational rotation numbers fill a set of positive length for $K < 1$.
:::

::: solution exr:rotn-lean
Mathlib proves that the translation by $\alpha$ has the translation number $\alpha$ (`translationNumber_translate`), that the translation number of a power is the multiple (`translationNumber_pow`), and that conjugation by a unit does not change it (`translationNumber_conj_eq`). The last is @prop:rotn-conjugacy for lifts. The three theorems follow by rewriting. The file was checked against Mathlib.

```lean
import Mathlib

open CircleDeg1Lift

/-- The lift `x ↦ x + α` of the rotation by `α` has the translation number `α`. -/
theorem tau_translate (α : ℝ) :
    translationNumber (↑(translate (Multiplicative.ofAdd α)) : CircleDeg1Lift) = α :=
  translationNumber_translate α

/-- Its `n`-th power, the lift `x ↦ x + nα`, has the translation number `nα`. -/
theorem tau_translate_pow (α : ℝ) (n : ℕ) :
    translationNumber ((↑(translate (Multiplicative.ofAdd α)) : CircleDeg1Lift) ^ n) = n * α := by
  rw [translationNumber_pow, translationNumber_translate]

/-- A conjugate `h ∘ (x ↦ x + α) ∘ h⁻¹` by an invertible lift still has the number `α`. -/
theorem tau_conj_translate (h : CircleDeg1Liftˣ) (α : ℝ) :
    translationNumber ((h : CircleDeg1Lift) * ↑(translate (Multiplicative.ofAdd α)) * ↑h⁻¹) = α := by
  rw [translationNumber_conj_eq, translationNumber_translate]
```
:::

::: solution exr:rotn-semiconjugate-rho
1. For $0 \le x < 1$, $H(0) \le H(x) \le H(1) = H(0) + 1$, so $H(x) - x - H(0)$ lies in $[-x, 1 - x]$, and it is $0$ at $x = 0$, so it lies in $(-1, 1)$. The function $H(x) - x$ has the period $1$, so the bound holds for all $x$.
2. By induction $H \circ F^n = G^n \circ H$. Put $y = H(0)$. Then $G^n(y) - y = H(F^n(0)) - H(0)$, which differs from $F^n(0)$ by less than $1$ by part 1. Divide by $n$: $\rho(G) = \rho(F)$.
3. Yes. Part 2 uses only that $H(x) - x$ is bounded, and a continuous $H$ with $H(x + 1) = H(x) + 1$ has $H(x) - x$ continuous and periodic, so bounded.
:::

::: solution exr:rotn-rational-alternate
1. If $f^q(x) = x$, the chain rule applied to $f^q \circ f = f \circ f^q$ at $x$ gives $(f^q)'(f(x)) f'(x) = f'(x) (f^q)'(x)$, and $f'(x) \ne 0$. This is @prop:orb-cycle-derivative.
2. By @thm:rotn-rational, $\pi(x)$ is periodic exactly when $F^q(x) = x + p$, that is $g(x) = 0$. At a zero, $g'(x) = (F^q)'(x) - 1 \ne 0$, so the zero is simple and $g$ changes sign there. Between two consecutive zeros $g$ has one sign, so if $g$ goes up through one zero, it goes down through the next, and $g'$ alternates in sign.
3. Since $(f^q)' > 0$, a periodic point is attracting when $0 < (f^q)' < 1$, that is $g' < 0$, and repelling when $g' > 0$. By part 2 the two kinds alternate around the circle. As $g$ has the period $1$, the number of zeros in $[0, 1)$ is even, half of each kind. By part 1 all the $q$ points of an orbit are of one kind, so there are as many attracting orbits as repelling ones. In @fig:rotn-periodic the five filled and the five hollow points alternate.
:::

::: solution exr:rotn-order
1. $F^{n + q}(x) = F^n(F^q(x)) = F^n(x + p) = F^n(x) + p$. So $F^n(x) + m = F^j(x) + m + \ell p$ for $n = j + \ell q$ with $0 \le j < q$.
2. We have $F^q(y) = y + p$ as well, since $F^q$ commutes with $F^j$. If $F^k(y) = y + m$, then $\pi(y)$ would have the period $k < q$, which @thm:rotn-rational excludes. Suppose $F^k(y) < y + m$. Since $F^k$ increases and commutes with the integer translations, $F^{2k}(y) < F^k(y) + m < y + 2m$, and in $q$ steps $F^{qk}(y) < y + qm$. But $F^{qk}(y) = y + kp$, so $kp < qm$. The case $F^k(y) > y + m$ is the same with the inequalities reversed.
3. By part 1 it suffices to compare $F^{j}(x) + m$ and $F^{j'}(x) + m'$ with $0 \le j, j' < q$. If $j = j'$ both sides compare $m$ and $m'$. Otherwise, apply part 2 with $y = F^{\min(j, j')}(x)$ and $k = |j - j'|$: it shows that the two points compare as $jp/q + m$ and $j'p/q + m'$, and that neither pair is equal. This gives @eq:rotn-order with $\le$. Reading the points $F^j(x) + m$ in increasing order on an interval of length $1$ gives the cyclic order of the $x_j$, the same as that of the points $jp/q \bmod 1$.
:::

::: solution exr:rotn-poincare-limit
1. By @thm:rotn-poincare, $f$ maps the fiber $h^{-1}(t)$ onto $h^{-1}(t + \rho)$, so it maps arc fibers to arc fibers and $E$ onto $E$. The interior $J$ of an arc fiber is a wandering interval, as shown after the proof of @thm:rotn-poincare. These open arcs are pairwise disjoint, and each contains a rational point, so there are countably many.
2. Let $U$ be an open arc around $y$. Since $y \in \Omega$, $U$ lies in no fiber, so $h$ is not constant on $U$, and since $h$ is continuous with a nondecreasing lift, $h(U)$ contains an open arc $V$. The orbit of $h(x)$ under $R_\rho$ is dense, so $h(f^n(x)) = h(x) + n\rho$ lies in $V$ for infinitely many $n \ge 0$. A point $z$ with $h(z)$ in the open arc $V$ between the values of $h$ at the ends of $U$ lies in $U$, by the monotonicity of the lift. So $f^n(x) \in U$ for infinitely many $n$, and $y \in \omega(x)$.
3. Let $z \in E$, in the interior $J$ of an arc fiber. If $f^n(x) \in J$ and $f^m(x) \in J$ with $n < m$, then $f^{m - n}(J)$ meets $J$, which is false. So the orbit of $x$ enters the neighbourhood $J$ of $z$ at most once, and $z \notin \omega(x)$. Together with part 2, $\omega(x) = \Omega$.
4. $\Omega$ is closed, since $E$ is open. Let $y \in \Omega$. Then $y \in \omega(y)$ by part 2, and the points $f^n(y)$ are in $\Omega$, since $f(E) = E$, and differ from $y$, since there are no periodic points. So $y$ is a limit of other points of $\Omega$. If $E$ is empty, $\Omega$ is the circle. Otherwise, let $J \subseteq E$ be a wandering interval and $x \in J$, and suppose $\Omega$ contained an open arc $U$. By part 2, $f^n(x) \in U$ for some $n$, but $f^n(x) \in f^n(J) \subseteq E$, which is disjoint from $\Omega$. So $\Omega$ has no interior.
:::

::: solution exr:rotn-denjoy-source
1. Denjoy assumes that the return map has a derivative of bounded variation, bounded away from $0$, which is the hypothesis of @thm:rotn-denjoy, since then $\log f'$ has bounded variation too [@denjoy1932]. A $C^2$ map satisfies it, and so does a $C^1$ map whose derivative is Lipschitz.
2. He blows up an orbit of a rotation, as in @prop:rotn-denjoy-example, with lengths $\ell_n$ that add up to less than $1$ and whose ratios $\ell_{n+1}/\ell_n$ tend to $1$, such as multiples of $1/(n^2 + 1)$. On each inserted arc he takes a map whose derivative is $1$ at both ends and close to the ratio of the lengths inside. Then the derivative is continuous at the points of the Cantor set.
3. In the exceptional case, Denjoy says that all the integral curves accumulate on one closed set, which meets the curve of the section in a perfect set without interior points. For the return map this says that $\omega(x)$ is the same Cantor set $\Omega$ for every $x$, as in @exr:rotn-poincare-limit.
:::

::: solution exr:rotn-arnold-source
1. Arnold's figure shows the regions of rational rotation number as tongues that start at the points $\omega = p/q$ of the axis $\varepsilon = 0$ and widen as $\varepsilon$ grows [@arnold1961]. Near $\varepsilon = 0$ the tongue of $p/q$ has a width of the order of $\varepsilon^q$, as @exr:rotn-tongue-half finds for $q = 2$.
2. The condition is Diophantine: $|\rho - p/q| \ge c/q^{2 + \tau}$ for all fractions, with constants $c, \tau > 0$. In the language of @sec:rotn-link-t1, the partial quotients of $\rho$ may not grow too fast, since $|\rho - p_k/q_k|$ is about $1/(a_{k+1} q_k^2)$ by @thm:cfr-error.
3. In the sense of measure: for small $\varepsilon$, the set of $\omega \in [0, 1]$ with an irrational rotation number has a length that tends to $1$ as $\varepsilon \to 0$.
:::
