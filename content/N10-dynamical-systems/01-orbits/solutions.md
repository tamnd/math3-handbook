---
title: Solutions
---

## Check yourself

::: answer chk:orb-systems
1. $D(\frac15) = \frac25$, $D^2(\frac15) = \frac45$ and $D^3(\frac15) = \frac35$. For the tent map, $T(\frac15) = \frac25$, $T^2(\frac15) = \frac45$ and $T^3(\frac15) = 2 - \frac85 = \frac25$.
2. $0$ and $1 - 1/3.9 = \frac{29}{39} = 0.7436$.
3. The maps $\varphi_t(x) = \operatorname{sign}(x) |x|^{3^t}$ satisfy $\varphi_0 = \mathrm{id}$ and $\varphi_{t+s} = \varphi_t \circ \varphi_s$, since $(|x|^{3^s})^{3^t} = |x|^{3^{t+s}}$, and $\varphi_1(x) = x^3$. Differentiating at $t = 0$ gives the field $f(x) = (\ln 3) \, x \ln |x|$, with $f(0) = 0$.
:::

::: answer chk:orb-orbits
1. Under $D$ the orbit is $\frac15, \frac25, \frac45, \frac35, \frac15, \ldots$, with preperiod $0$ and period $4$. Under $T$ it is $\frac15, \frac25, \frac45, \frac25, \ldots$, with preperiod $1$ and period $2$.
2. For $x \mapsto x/2$, $\omega(x) = \{ 0 \}$ for every $x$. For $x \mapsto -x$ the orbit is $x, -x, x, \ldots$, so $\omega(x) = \{ x, -x \}$.
3. No: $T([0, \frac12]) = [0, 1]$. Yes: both points are fixed.
:::

::: answer chk:orb-periodic
1. The points are $\frac{k}{7}$ for $k = 1, \ldots, 6$. The cycles are $\{ \frac17, \frac27, \frac47 \}$ and $\{ \frac37, \frac67, \frac57 \}$.
2. Since $7$ is prime, $P_7 = 2^7 - 2 = 126$, and there are $126 / 7 = 18$ cycles.
3. $T(\frac25) = \frac45$ and $T(\frac45) = 2 - \frac85 = \frac25$, and neither point is fixed.
:::

::: answer chk:orb-cobweb
1. For $\mu = 0.5$ the only fixed point in $[0, 1]$ is $0$, with $f'(0) = 0.5$: attracting. For $\mu = 2$, $f'(0) = 2$ and $0$ repels, while $p = \frac12$ has $f'(p) = 0$ and attracts. For $\mu = 3.5$, $0$ repels and $p = \frac57$ has $f'(p) = -1.5$, so it repels too.
2. The fixed points are $0$ and $1$. The derivative $2 - 2x$ is $2$ at $0$, which repels, and $0$ at $1$, which attracts.
3. With $f'(x) = 2x$ the multiplier is $f'(0) f'(-1) = 0$, so the cycle is superattracting.
:::

::: answer chk:orb-conjugacy
1. $h(0) = 0$ and $h(\frac23) = \sin^2(\pi/3) = \frac34$. These are the fixed points of $L$, the solutions of $4x(1 - x) = x$.
2. No. The fixed point $0$ repels for $x \mapsto 2x$ and attracts for $x \mapsto x/2$, and a conjugacy maps it to a fixed point of the same kind by @thm:orb-conjugacy-keeps.
3. No. The semiconjugacy $k$ of @ex:orb-tent-factor goes from $D$, with the one fixed point $0$ on the circle, to $T$, with the two fixed points $0$ and $\frac23$. A semiconjugacy maps fixed points to fixed points, but it need not reach all of them.
:::

::: answer chk:orb-circle
1. $F(x) = 3x$ is a lift, so the degree is $3$. The fixed points solve $3x - x \in \mathbb{Z}$, so they are $0$ and $\frac12$.
2. Every point is periodic with prime period $8$, since $\frac38$ is in lowest terms.
3. $n = 5$: $5\sqrt2 = 7.0711$, so $d(R_\alpha^5(0), 0) = 0.0711$.
:::

::: answer chk:orb-flows-maps
1. The cycle $r = 1$ has period $\pi$, since $\theta$ grows by $2\pi$ in the time $\pi$. Every point returns to the half line after the time $\pi$.
2. $P(0.5, 0.5) = (0.680, 0.267)$.
3. The suspension of the identity of a point is a circle, run through in the time $1$. For $x \mapsto -x$ the two segments $\{ -1 \} \times [0, 1]$ and $\{ 1 \} \times [0, 1]$ are glued end to end into one circle, which is a periodic orbit of period $2$.
:::

## Exercises

::: solution exr:orb-squaring-orbits
We have $f^n(x) = x^{2^n}$. The points $0$ and $1$ are fixed, and $-1$ is eventually fixed, since $f(-1) = 1$. For $0 < |x| < 1$ the orbit decreases to $0$ from the first step on and never reaches it, so $x$ is not eventually periodic and $\omega(x) = \{ 0 \}$. For $|x| > 1$ the orbit increases to $\infty$, and $\omega(x)$ is empty. The negative numbers have no preimage, $0$ has the one preimage $0$, and each $y > 0$ has the two preimages $\pm \sqrt y$.
:::

::: solution exr:orb-quadratic-minus-one
1. $x^2 - 1 = x$ gives $x = (1 \pm \sqrt5)/2$, that is $1.618$ and $-0.618$. Since $f'(x) = 2x$, the derivatives are $3.236$ and $-1.236$, and both fixed points repel.
2. $f(0) = -1$ and $f(-1) = 0$. The multiplier is $f'(0) f'(-1) = 0 \cdot (-2) = 0$.
3. $f^2(x) - x = (x^2 - 1)^2 - 1 - x = x^4 - 2x^2 - x = x (x + 1)(x^2 - x - 1)$. The roots are $0$, $-1$ and the two fixed points, so $\{ 0, -1 \}$ is the only $2$-cycle.
:::

::: solution exr:orb-classify
1. The function $\cos x - x$ has the derivative $-\sin x - 1 \le 0$, with isolated zeros, so it decreases strictly and has one zero, $p = 0.739085$. Then $\cos'(p) = -0.6736$, and $p$ attracts; the cobweb spirals in.
2. $x^3 = x$ gives $-1$, $0$ and $1$. The derivative $3x^2$ is $3$ at $\pm 1$, which repel, and $0$ at $0$, which attracts.
3. $\frac12 x + \frac1x = x$ gives $x = \sqrt2$. The derivative $\frac12 - 1/x^2$ is $0$ there, so $\sqrt2$ attracts. This is Newton's map for $x^2 - 2$.
:::

::: solution exr:orb-doubling-prime
1. With $|\operatorname{Per}_n(D)| = 2^n - 1$ we get $P_1 = 1$, $P_2 = 2$, $P_3 = 6$, $P_4 = 12$, $P_5 = 30$, $P_6 = 54$, $P_7 = 126$ and $P_8 = 255 - 1 - 2 - 12 = 240$.
2. The divisors of $p$ are $1$ and $p$, so $P_p = (2^p - 1) - P_1 = 2^p - 2$. By @lem:orb-prime-period each cycle of prime period $p$ has exactly $p$ points, and distinct cycles are disjoint.
3. The number $P_p / p$ of cycles is an integer, so $p$ divides $2^p - 2$.
:::

::: solution exr:orb-floyd
1. The orbit of $\frac1{10}$ is $\frac1{10}, \frac15, \frac25, \frac45, \frac35, \frac15, \ldots$. In step 3 the pairs $(s, r)$ are $(\frac15, \frac25)$, $(\frac25, \frac35)$, $(\frac45, \frac25)$ and $(\frac35, \frac35)$, so the loop ends with $k = 4$. Step 4 moves $s$ from $\frac1{10}$ to $\frac15$ and $r$ from $\frac35$ to $\frac15$, so $\mu = 1$. Step 5 counts $\lambda = 4$.
2. If $e \ge 1$, then $p$ is odd, and $2p/q = p / (2^{e-1} q')$ is in lowest terms; subtracting an integer does not change the denominator. If $q$ is odd, $2p \bmod q$ is prime to $q$, so the denominator stays $q$. So $D^j(x)$ has the denominator $2^{e - j} q'$ for $j \le e$ and $q'$ after that. By @prop:orb-doubling-periodic the periodic points are the fractions with an odd denominator, so the preperiod is $e$.
3. Let $y = D^e(x) = r/q'$ with $r$ prime to $q'$. Then $D^\lambda(y) = y$ means $2^\lambda r \equiv r \pmod{q'}$, which holds if and only if $2^\lambda \equiv 1 \pmod{q'}$, since $r$ is invertible modulo $q'$.
:::

::: solution exr:orb-power-conjugacy
1. $h(2x) = 2^\gamma x^\gamma$ equals $3 h(x)$ when $2^\gamma = 3$, so $\gamma = \log 3 / \log 2 = 1.585$.
2. On $(0, \infty)$ both $h$ and $h^{-1}(y) = y^{1/\gamma}$ are smooth with positive derivatives. Since $1/\gamma < 1$, the difference quotient $y^{1/\gamma}/y$ of $h^{-1}$ at $0$ tends to $\infty$.
3. A conjugacy maps the only fixed point $0$ of $f$ to the only fixed point $0$ of $g$. If it were differentiable at $0$, differentiating $h(2x) = 3h(x)$ there would give $2h'(0) = 3h'(0)$, so $h'(0) = 0$. Then $h^{-1}$ is not differentiable at $0$, by the chain rule applied to $h^{-1} \circ h = \mathrm{id}$.
:::

::: solution exr:orb-two-cycle-born
1. As $\mu \to 3$ the square root $\sqrt{(\mu + 1)(\mu - 3)}$ tends to $0$, and $q_{1,2} \to 4/6 = \frac23$.
2. The multiplier $m(\mu) = 4 + 2\mu - \mu^2$ decreases for $\mu > 1$, with $m(3) = 1$ and $m(1 + \sqrt6) = 4 + 2 + 2\sqrt6 - (7 + 2\sqrt6) = -1$. So $m(\mu) < -1$ for $\mu > 1 + \sqrt6$, and the cycle repels by @prop:orb-repelling applied to $f^2$.
3. At $\mu = 4$ the cycle is $(5 \mp \sqrt5)/8$, that is $0.3455$ and $0.9045$, with the multiplier $4 + 8 - 16 = -4$. Since $\cos(2\pi/5) = (\sqrt5 - 1)/4$, we get $h(\frac25) = \sin^2(\pi/5) = \frac12 (1 - \cos(2\pi/5)) = (5 - \sqrt5)/8$, and $h(\frac45) = (5 + \sqrt5)/8$ in the same way. The multiplier of the tent cycle is $2 \cdot (-2) = -4$ too. This agrees with the remark after @thm:orb-conjugacy-keeps, since $h$ is a diffeomorphism of $(0, 1)$.
:::

::: solution exr:orb-degree-power
1. $z = e^{2\pi i x}$ gives $z^d = e^{2\pi i d x}$, so the map is $x \mapsto dx \bmod 1$, with the lift $dx$ and the degree $d$.
2. $\bar z = e^{-2\pi i x}$ gives degree $-1$, and $z^2 \bar z^5 = e^{2\pi i (2 - 5) x}$ gives degree $-3$.
3. Let $f$ miss the point $\pi(c)$, and let $F$ be a lift. Then $F(\mathbb{R})$ is an interval that contains no point of $c + \mathbb{Z}$, so it lies in some $(c + k, c + k + 1)$. Then $|F(x + n) - F(x)| = |n \deg f| < 1$ for all $n$, so $\deg f = 0$.
:::

::: solution exr:orb-degree-minus-one
1. Let $F$ be a lift and $G(x) = F(x) - x$. Then $G(x + 1) = G(x) - 2$, so on $[0, 1)$ the function $G$ takes every value in $(G(0) - 2, G(0)]$. This interval contains two integers, taken at two different points, and each such point is fixed. For $x \mapsto -x$ the condition is $2x \in \mathbb{Z}$, which gives $0$ and $\frac12$.
2. A rotation $R_\alpha$ with $\alpha \notin \mathbb{Z}$ has degree $1$ and no fixed point. The identity has degree $1$, and every point is fixed.
3. $\deg f^2 = (-1)^2 = 1$, and the two fixed points of $f$ from part 1 are fixed by $f^2$.
:::

::: solution exr:orb-suspension
1. The flow is $\varphi_t(x, y) = (x + t, y + \alpha t)$ modulo $\mathbb{Z}^2$. A point $(0, y)$ first comes back to the circle $x = 0$ at $t = 1$, at the point $(1, y + \alpha) \equiv (0, y + \alpha)$.
2. The map $(y, s) \mapsto (s, y + \alpha s)$ from $\mathbb{S} \times [0, 1]$ to the torus sends $(y, 1)$ and $(R_\alpha(y), 0)$ to the same point $(0, y + \alpha)$. So it is defined on the glued space, and it is a homeomorphism onto the torus. It sends $\psi_t$ to $\varphi_t$ for small $t$, and so for all $t$.
3. Let $(a, b)$ be a point of the torus and $\varepsilon > 0$. The orbit of a point meets the circle $x = 0$ in a forward orbit of $R_\alpha$, which comes within $\varepsilon$ of $(0, b - \alpha a)$ by @thm:orb-irrational-rotation. Flowing for the time $a$ moves both points by the same translation, so the orbit comes within $\varepsilon$ of $(a, b)$.
:::

::: solution exr:orb-count-periodic
1. The package `iterate` gives $|\operatorname{Per}_n(T)| = 2^n$, as @sec:orb-periodic proves.
2. A program in double precision finds these counts of sign changes for $n = 1, \ldots, 14$:

| $n$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ | $14$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $2^n$ | $128$ | $256$ | $512$ | $1024$ | $2048$ | $4096$ | $8192$ | $16384$ |
| $N = 10^5$ | $128$ | $254$ | $502$ | $982$ | $1928$ | $3760$ | $7218$ | $13560$ |
| $N = 10^6$ | $128$ | $254$ | $508$ | $1006$ | $2004$ | $3982$ | $7874$ | $15468$ |

For $n \le 6$ both grids give $2^n$.

3. By @prop:orb-tent-logistic the laps of $L^n$ are the images under $h$ of the laps $[j/2^n, (j + 1)/2^n]$ of $T^n$. Near the middle $h' \approx \pi/2$, and the laps have the width of about $1.6 \cdot 2^{-n}$. Near the ends $h(x) \approx (\pi x/2)^2$ and $1 - h(1 - x) \approx (\pi x/2)^2$, so the laps are much narrower, and two crossings that lie on either side of a corner come close together. The last two crossings, the images of $1 - 1/(2^n - 1)$ and $1 - 1/(2^n + 1)$, are about $\pi^2 \, 8^{-n}$ apart. For $n = 8$ they are $0.9999621$ and $0.9999626$, which lie between the same two neighbouring points of both grids, so their sign changes cancel. A grid can miss two points that lie closer together than its spacing, and the smallest distance between two of the points shrinks like $8^{-n}$.
:::

::: solution exr:orb-lean
The map sends $0$ to $-1$ and $-1$ to $0$, and `norm_num` evaluates $f^{[2]}(0)$ once the goal is unfolded to `f^[2] 0 = 0`. The point $0$ is not fixed, since $f(0) = -1$. Mathlib's `Function.minimalPeriod_eq_prime` says that if $p$ is a prime number and $x$ is a periodic point of period $p$ that is not fixed, then the least period of $x$ is $p$. The file was checked against Mathlib.

```lean
import Mathlib

open Function

/-- The map x ↦ x² - 1 sends 0 to -1 and -1 back to 0. -/
theorem zero_isPeriodicPt_two :
    IsPeriodicPt (fun x : ℝ => x ^ 2 - 1) 2 0 := by
  show (fun x : ℝ => x ^ 2 - 1)^[2] 0 = 0
  norm_num

theorem zero_not_fixed : ¬ IsFixedPt (fun x : ℝ => x ^ 2 - 1) 0 := by
  unfold IsFixedPt
  norm_num

theorem zero_minimalPeriod :
    minimalPeriod (fun x : ℝ => x ^ 2 - 1) 0 = 2 :=
  minimalPeriod_eq_prime zero_isPeriodicPt_two zero_not_fixed
```
:::

::: solution exr:orb-neutral-cases
1. For $0 < |x| < 1$ we have $|x - x^3| = |x| (1 - x^2) < |x|$, and $x - x^3$ has the sign of $x$. So $|x_n|$ decreases to a limit $c$ with $c = c(1 - c^2)$, that is $c = 0$, and $0$ attracts with $U = (-1, 1)$. As in @sec:orb-cobweb, $1/(x - x^3)^2 = 1/x^2 + 2 + O(x^2)$, so $x_n \sim 1/\sqrt{2n}$. For $x + x^3$, $|f(x)| = |x| (1 + x^2) > |x|$. An orbit that stayed in $(-r, r)$ would increase in modulus to a fixed point other than $0$, and there is none, so $0$ repels.
2. For $f(x) = -x + x^3$ the second iterate is $f^2(x) = x - 2x^3 + O(x^5)$, and the argument of part 1 shows that $0$ attracts for $f^2$, so for $f$. Directly, $|f(x)| = |x| (1 - x^2) < |x|$. For $-x - x^3$ we get $f^2(x) = x + 2x^3 + O(x^5)$ and $|f(x)| > |x|$, so $0$ repels.
3. Let $p$ be attracting with $|f'(p)| > 1$. Replacing $f$ by $f^2$, which has the same $U$ and the derivative $f'(p)^2$ at $p$, we may assume $f'(p) > 1$. We may also replace $U$ by its component $I$ that contains $p$, since $f(I)$ is connected, contains $p$ and lies in $U$. There is an $r > 0$ with $f(x) > x$ for $p < x \le p + r$, and with $p + r \in I$. If $f(z) > z$ for all $z \in I$ with $z > p$, the orbit of $p + r$ increases and does not tend to $p$. Otherwise, there is a $z \in I$, $z > p + r$, with $f(z) \le z$, and $f(x) - x$ has a zero $q$ in $(p + r, z]$. The fixed point $q \in I$ does not tend to $p$. Both cases are impossible. If $p$ is repelling and $|f'(p)| < 1$, then by @thm:orb-attracting the orbits of all points near $p$ stay near $p$, which contradicts the definition.
:::

::: solution exr:orb-conjugacy-keeps
1. If $f^{n_k}(x) \to q$, then $g^{n_k}(h(x)) = h(f^{n_k}(x)) \to h(q)$. So $h(\omega(x)) \subseteq \omega(h(x))$. The inverse $h^{-1}$ is a conjugacy from $g$ to $f$, and the same argument gives $h^{-1}(\omega(h(x))) \subseteq \omega(x)$.
2. Let $U$ be a neighbourhood of $p$ as in @def:orb-attracting-point, and $V = h(U)$, a neighbourhood of $h(p)$. Then $g(V) = h(f(U)) \subseteq V$, and $g^n(h(x)) = h(f^n(x)) \to h(p)$ for $x \in U$. For a repelling $p$, let $y = h(x) \in V$ with $y \ne h(p)$. Then $x \in U$, $x \ne p$, so $f^n(x) \notin U$ for some $n$, and $g^n(y) = h(f^n(x)) \notin h(U) = V$, since $h$ is one to one. The converses follow from $h^{-1}$.
3. The proof of the inclusion in part 1 uses only the continuity of $h$. Let $X$ be compact and $g^{n_k}(h(x)) \to r$. A subsequence of $f^{n_k}(x)$ converges to some $q \in \omega(x)$, and $h(q) = r$ by continuity.
:::

::: solution exr:orb-subgroup-rotation
1. Let $a > 0$. If $a \notin G$, there are $g_1 > g_2$ in $G \cap (a, 2a)$, and $g_1 - g_2 \in G \cap (0, a)$, which is impossible. So $a \in G$. For $g \in G$, the element $g - \lfloor g/a \rfloor a$ of $G$ lies in $[0, a)$, so it is $0$, and $G = a\mathbb{Z}$. If $a = 0$, then for each $\varepsilon > 0$ there is a $g \in G$ with $0 < g < \varepsilon$, and the multiples of $g$ meet every interval of length $\varepsilon$.
2. If $\mathbb{Z} + \alpha\mathbb{Z} = a\mathbb{Z}$, then $1 = ka$ and $\alpha = ja$ for integers $j$ and $k$, and $\alpha = j/k$ is rational.
3. By parts 1 and 2, for each $\varepsilon > 0$ there are integers $n \ne 0$ and $m$ with $|n\alpha + m| < \varepsilon$. Replacing $n$ by $-n$ if needed, $k = |n| \ge 1$ and $R_\alpha^k$ moves every point by less than $\varepsilon$, and not by $0$. The end of the proof of @thm:orb-irrational-rotation shows that the forward orbit of $0$ meets every arc of length $\varepsilon$. The forward orbit of $x$ is that of $0$ moved by $x$, so it is dense too.
:::

::: solution exr:orb-chebyshev
1. $C(\cos \theta) = 2\cos^2 \theta - 1 = \cos 2\theta$. For $x \le \frac12$, $k(T(x)) = \cos 2\pi x$. For $x \ge \frac12$, $k(T(x)) = \cos(2\pi - 2\pi x) = \cos 2\pi x$. And $C(k(x)) = \cos 2\pi x$. The map $k$ decreases from $1$ to $-1$, so it is a homeomorphism of $[0, 1]$ onto $[-1, 1]$.
2. $a(x) = (1 - x)/2$ works: $L(a(x)) = 4 \cdot \frac{1 - x}{2} \cdot \frac{1 + x}{2} = 1 - x^2$ and $a(C(x)) = (2 - 2x^2)/2 = 1 - x^2$. Then $a \circ k$ is a conjugacy from $T$ to $L$, and $a(k(x)) = \frac12 (1 - \cos \pi x) = \sin^2(\pi x/2) = h(x)$.
3. $C^3(\cos \theta) = \cos 8\theta$, which equals $\cos \theta$ when $8\theta = \pm \theta + 2\pi j$. So the points of period $3$ are $\cos(2\pi j/7)$ for $j = 0, \ldots, 3$ and $\cos(2\pi j/9)$ for $j = 0, \ldots, 4$, eight points in all, with $j = 0$ counted once. The fixed points are $1$ and $\cos(2\pi/3) = -\frac12$. The two $3$-cycles are $\{ \cos \frac{2\pi}{7}, \cos \frac{4\pi}{7}, \cos \frac{6\pi}{7} \}$ and $\{ \cos \frac{2\pi}{9}, \cos \frac{4\pi}{9}, \cos \frac{8\pi}{9} \}$.
:::

::: solution exr:orb-newton-doubling
1. The function $\cot(\pi\theta)$ decreases from $+\infty$ to $-\infty$ on $(0, 1)$, so $h$ is a homeomorphism onto $\mathbb{R}$. The double angle formula $\cot 2\phi = (\cot^2 \phi - 1)/(2\cot \phi)$ gives $N(\cot \phi) = \cot 2\phi$, and $\cot$ has the period $\pi$.
2. Send $\theta = 0$ to $\infty$. Then $h$ is a homeomorphism from the circle onto $\mathbb{R} \cup \{ \infty \}$, a circle too. The equation $N \circ h = h \circ D$ holds at $\theta = \frac12$, where both sides are $\infty$ since $h(\frac12) = 0$, and at $\theta = 0$, where both sides are $\infty$.
3. The periodic points of $D$ are dense, and $D$ has a dense orbit, by @prop:orb-doubling-periodic and @sec:orb-circle. A homeomorphism keeps both properties. The $2$-cycle $\{ \frac13, \frac23 \}$ of $D$ gives the $2$-cycle $\{ 1/\sqrt3, -1/\sqrt3 \}$ of $N$; indeed $N(1/\sqrt3) = \frac12 (1/\sqrt3 - \sqrt3) = -1/\sqrt3$.
4. The argument rests on two steps: the double angle formula for the cotangent, and the point at infinity, which makes $h$ a homeomorphism between two circles. Compare the order in which your argument and Devaney's take these steps.
:::

::: solution exr:orb-poincare-torus
1. Poincaré cuts the torus along a closed curve that the integral curves cross without touching it, a cycle without contact in his words. The image of a point of the curve, where its integral curve next meets the curve, is its *conséquent*.
2. Take three points of the section in cyclic order. The strips of the torus swept by their integral curves up to the return cannot cross, since two solutions do not meet. So the returns come in the same cyclic order, and the return map is a homeomorphism of the circle of degree $1$.
3. For $R_\alpha$ the mean rotation per return is $\alpha$, modulo $1$. Poincaré finds closed integral curves when this number is rational and none when it is irrational. This matches @thm:orb-irrational-rotation: for rational $\alpha$ every orbit of the return map is periodic, and for irrational $\alpha$ none is. Chapter 6 defines the number for every circle homeomorphism.
:::
