---
title: Irrational rotation numbers
---

When the rotation number $\rho$ is irrational, there are no periodic points, and @prop:rotn-order says that every orbit is arranged on the circle like an orbit of the rotation $R_\rho$. Poincaré drew the conclusion that the map is the rotation seen through a monotone change of coordinates, which may collapse some arcs to points. This section proves his theorem and shows, after Denjoy, that the collapse can happen.

## The order of an orbit

@fig:rotn-order compares an orbit of a member of the Arnold family with the orbit of $0$ under the rotation with the same rotation number. The points are spaced differently, but they come in the same order around the circle.

::: figure fig:rotn-order {fig=n10-rotn-order panels=2 width=1.0}
The first $12$ points $x_0, \ldots, x_{11}$ of the orbit of $0$ under $f_{\omega, K}$ with $K = 0.9$ and $\omega = 0.6084$, found by bisection so that the rotation number is $\rho = (\sqrt5 - 1)/2 = 0.6180$ to four places (a). Panel (b) shows the first $12$ points $j\rho \bmod 1$ of the orbit of $0$ under $R_\rho$ (b). Each point carries its index $j$. Read around the circle from $0$, the indices come in the same order in both panels.
:::

## Poincaré's classification

::: theorem thm:rotn-poincare (Poincaré's classification)
Let $f$ be a circle homeomorphism with an irrational rotation number $\rho$.

1. There is a continuous map $h \colon \mathbb{S} \to \mathbb{S}$ of degree $1$, with a nondecreasing lift, such that $h \circ f = R_\rho \circ h$. So $f$ is semiconjugate to the rotation $R_\rho$.
2. If some orbit of $f$ is dense, then $h$ is a homeomorphism, and $f$ is conjugate to $R_\rho$.
3. The set $\Omega = \omega(x)$ is the same for all $x \in \mathbb{S}$. It is either the whole circle, or it is a closed set with no isolated points and no interior, a Cantor set.
:::

::: proof
1. Fix a lift $F$ with $\rho(F) = \rho$ and a point $x \in \mathbb{R}$. Let $A = \{ F^n(x) + m : n, m \in \mathbb{Z} \}$ and $B = \{ n\rho + m : n, m \in \mathbb{Z} \}$. By @prop:rotn-order, the map $H(F^n(x) + m) = n\rho + m$ is a well defined increasing bijection from $A$ onto $B$. The set $B$ is dense in $\mathbb{R}$, since the orbit of $0$ under $R_\rho$ is dense by @thm:orb-irrational-rotation. Extend $H$ to $\mathbb{R}$ by
$$ H(y) = \sup \{ H(a) : a \in A, \ a \le y \} . $$
Then $H$ is nondecreasing, and $H(y + 1) = H(y) + 1$, since $A + 1 = A$. Suppose $H$ jumps at a point $y$, with $H(y^-) < H(y^+)$. The open interval between these values contains infinitely many points of $B$, and so a point $b = H(a) \ne H(y)$. If $a < y$ then $b \le H(y^-)$, and if $a > y$ then $b \ge H(y^+)$; both are false. So $H$ is continuous. Since $F(A) = A$ and $H(F(a)) = H(a) + \rho$ for $a \in A$,
$$ H(F(y)) = \sup \{ H(F(a)) : a \in A, \ F(a) \le F(y) \} = \sup \{ H(a) : a \le y \} + \rho = H(y) + \rho . $$
So $H \circ F = H + \rho$, and $H$ is the lift of a map $h$ with $h \circ f = R_\rho \circ h$, by the argument of @lem:rotn-lift.
2. If the orbit of $\pi(x)$ is dense, then $A$ is dense in $\mathbb{R}$. For $y < y'$ there are $a < a'$ in $A$ between them, and $H(y) \le H(a) < H(a') \le H(y')$. So $H$ is strictly increasing, and $h$ is a homeomorphism. If some other orbit, of $\pi(x')$, is dense, the same proof with $x'$ in place of $x$ applies.
3. The proof is outlined in @exr:rotn-poincare-limit, with the notion of a wandering interval below.
:::

Each fiber $h^{-1}(t)$ of the semiconjugacy is a point or a closed arc, since $H$ is nondecreasing. Let $J = h^{-1}(t)$ be an arc. Its images $f^n(J) = h^{-1}(t + n\rho)$ lie over the distinct points $t + n\rho$ of an orbit of $R_\rho$, so they are pairwise disjoint.

::: definition def:rotn-wandering-interval (Wandering interval)
An open arc $I \subseteq \mathbb{S}$ is a **wandering interval** of a circle homeomorphism $f$ if the arcs $f^n(I)$, $n \in \mathbb{Z}$, are pairwise disjoint.
:::

So the interior of every fiber of $h$ that is an arc is a wandering interval. Conversely, a wandering interval $I$ meets no dense orbit twice, so its points have no dense orbit, and the set $\Omega$ of part 3 is the complement of the union of all wandering intervals. Either there is no wandering interval: then every orbit is dense and $f$ is conjugate to $R_\rho$. Or there is one: then $\Omega$ is a Cantor set, no orbit is dense, and $h$ collapses each wandering interval to a point. In the second case the orbits of the points of $\Omega$ are dense in $\Omega$, and the other orbits approach $\Omega$ through the gaps.

For a map with a rational rotation number, the arcs between an attracting cycle and a repelling cycle can contain wandering intervals as well. The notion matters most when $\rho$ is irrational.

## Denjoy's example

Can the second case occur? Denjoy answered yes, with a construction that blows up an orbit of a rotation. Fix an irrational $\alpha$ and positive numbers $\ell_n$, $n \in \mathbb{Z}$, with $L = \sum_n \ell_n < 1$. Cut the circle at each point $n\alpha$ of the orbit of $0$ and insert there an arc $I_n$ of length $\ell_n$. Then shrink the result by the factor $1 - L$ outside the new arcs, to get a circle of length $1$ again. The rotation, which sends $n\alpha$ to $(n + 1)\alpha$, then gives a map that sends each $I_n$ to $I_{n+1}$.

::: proposition prop:rotn-denjoy-example (Denjoy's example)
For every irrational $\alpha$ there is a circle homeomorphism $f$ with $\rho(f) = \alpha$ that has a wandering interval. Its set $\Omega$ is a Cantor set. If $\ell_{n+1}/\ell_n \to 1$ as $|n| \to \infty$, the map $f$ can be chosen as a $C^1$ diffeomorphism.
:::

::: proof
For $\theta \in [0, 1)$ let
$$ g(\theta) = (1 - L) \theta + \sum \{ \ell_n : 0 \le \{ n\alpha \} < \theta \} , $$
where $\{ \cdot \}$ is the fractional part. The function $g$ increases strictly, and it jumps by $\ell_n$ at $\theta = \{ n\alpha \}$, from $g(\theta^-)$ to the value $g(\theta^-) + \ell_n$ attained from the right. Let $I_n$ be the open interval between these two values. The arcs $I_n$ are disjoint, and their total length is $L$. Define $f$ on the closure $C$ of the image of $g$ by $f(g(\theta)) = g(\theta + \alpha)$, with the arguments modulo $1$, and on each $I_n$ as the increasing affine map onto $I_{n+1}$. The map $f$ is increasing and onto, so it is a circle homeomorphism. Each $I_n$ is a wandering interval, since $f^k(I_n) = I_{n+k}$.

The map $\theta \mapsto g(\theta)$ is inverted by a nondecreasing continuous map $h$, constant on each $\overline{I_n}$, and $h \circ f = R_\alpha \circ h$. So $\rho(f) = \rho(R_\alpha) = \alpha$, by the argument of @prop:rotn-conjugacy for a map of degree $1$ that is only monotone (@exr:rotn-semiconjugate-rho). The set $\Omega$ is the complement of the union of the $I_n$, which has no interior since the orbit of $0$ under $R_\alpha$ is dense. For the $C^1$ version, one replaces the affine maps on $I_n$ by diffeomorphisms whose derivative is $1$ at both ends and close to $\ell_{n+1}/\ell_n$ inside. The condition $\ell_{n+1}/\ell_n \to 1$ makes the derivative continuous at the points of $\Omega$. We omit the details, which are in [@denjoy1932].
:::

The lengths $\ell_n = c/((|n| + 2)(|n| + 3))$ satisfy the condition, for a small $c > 0$. @fig:rotn-denjoy shows the construction for the golden ratio $\alpha = (\sqrt5 - 1)/2$, and @fig:rotn-semiconjugacy shows the semiconjugacy $h$, a function with a flat step over each inserted arc, like the Cantor function of N3 (@prop:bv-cantor-function).

::: figure fig:rotn-denjoy {fig=n10-rotn-denjoy panels=2 width=1.0}
Denjoy's construction for $\alpha = (\sqrt5 - 1)/2$, with $\ell_n = c/((|n| + 2)(|n| + 3))$ and $c = \frac35$, so that $L = \frac12$. (a) The arcs $I_n$ for $|n| \le 8$, drawn on the circle as thick arcs, those with $|n| \le 4$ labelled by $n$; the map sends $I_n$ onto $I_{n+1}$. (b) The graph of the map $f$ on $[0, 1)$, affine with the slope $\ell_{n+1}/\ell_n$ over each $I_n$, for the arcs with $|n| \le 40$.
:::

::: figure fig:rotn-semiconjugacy {fig=n10-rotn-semiconjugacy panels=1 width=0.6}
The semiconjugacy $h$ of Denjoy's example of @fig:rotn-denjoy, with $h \circ f = R_\alpha \circ h$. It is constant on each wandering interval $I_n$, at the value $\{ n\alpha \}$, and it increases only on the Cantor set $\Omega$. Steps are drawn for $|n| \le 40$; they cover $\frac12 - \frac{2c}{43} = 0.47$ of the length of $[0, 1]$.
:::

Denjoy's example cannot be smoothed much further. @sec:rotn-denjoy shows that a $C^2$ diffeomorphism with an irrational rotation number has no wandering interval.

::: check chk:rotn-irrational
1. Can a circle homeomorphism with $\rho = \sqrt2 - 1$ have a point $x$ with $f^5(x) = x$?
2. Let $f$ be conjugate to the rotation $R_\rho$ with $\rho$ irrational. Why is every orbit of $f$ dense?
3. In Denjoy's example, what is $\omega(x)$ for a point $x$ of $I_0$?
:::
