---
title: Paths of steepest descent
---

## Saddle points

Let $f$ and $g$ be holomorphic, and let $x > 0$ be large. How large is $\int_\Gamma g \, e^{xf} \, dz$ over a path $\Gamma$ in the plane? The modulus of $e^{xf}$ is $e^{x \operatorname{Re} f}$, so we need the highest point of $\operatorname{Re} f$ on the path. By Cauchy's theorem we may move the path, and we want this highest point as low as possible. If the path has to cross a mountain range, then it takes a pass.

::: definition def:sdpt-saddle (Saddle point of a holomorphic function) {lean="none: Mathlib has no name for a zero of the derivative of a holomorphic function"}
Let $f$ be holomorphic and not constant on a region $D$. A **saddle point of a holomorphic function** $f$ is a point $z_0 \in D$ with $f'(z_0) = 0$. It is simple if $f''(z_0) \ne 0$.
:::

By the maximum principle $\operatorname{Re} f$ has no local maximum and no local minimum in $D$. So the surface of $\operatorname{Re} f$ over the plane has no peaks and no pits, and its horizontal points are passes. In real terms a simple saddle point of $f$ is a [[saddle-point|saddle point]] of the function $\operatorname{Re} f$ of two real variables.

::: proposition prop:sdpt-saddle-shape (The shape of a saddle) {lean="none: Mathlib has no local form of a holomorphic function at a zero of the derivative"}
Let $z_0$ be a simple saddle point of $f$. There are a neighborhood $V$ of $z_0$ and a conformal map $w$ of $V$ onto a disc $|w| < \rho$ with $w(z_0) = 0$ and
$$ f(z) = f(z_0) - w(z)^2 \quad (z \in V) , \qquad w'(z_0)^2 = -\tfrac12 f''(z_0) . $$ {#eq:sdpt-square}
So inside $V$ the following holds.

1. The set $\operatorname{Re} f = \operatorname{Re} f(z_0)$ is a pair of smooth curves that cross at $z_0$ at a right angle.
2. The set $\operatorname{Im} f = \operatorname{Im} f(z_0)$ is a second such pair. Its curves bisect the angles between the curves of the first pair.
3. On one curve of the second pair $\operatorname{Re} f$ strictly decreases on both sides of $z_0$. Its directions $\omega$ at $z_0$ satisfy $f''(z_0) \, \omega^2 < 0$. On the other curve $\operatorname{Re} f$ strictly increases, and $f''(z_0) \, \omega^2 > 0$.
:::

::: proof
The function $f(z_0) - f$ has a zero of order 2 at $z_0$. By @thm:argp-local-form it is $w^2$ near $z_0$ with a holomorphic $w$, $w(z_0) = 0$ and $w'(z_0) \ne 0$. By @thm:argp-local-form with $m = 1$, $w$ is one-to-one near $z_0$. So by @thm:argp-inverse it maps a neighborhood $V$ of $z_0$ conformally onto a disc $|w| < \rho$. If we differentiate @eq:sdpt-square twice at $z_0$, we get $f''(z_0) = -2w'(z_0)^2$.

In the $w$-plane $\operatorname{Re} f - \operatorname{Re} f(z_0) = -\operatorname{Re} w^2$ and $\operatorname{Im} f - \operatorname{Im} f(z_0) = -\operatorname{Im} w^2$. With $w = u + iv$ the first is 0 on the lines $v = \pm u$. The second is 0 on the axes. The inverse of $w$ takes these lines to smooth curves, and it preserves angles (@thm:conf-holomorphic-conformal). On the real axis $-\operatorname{Re} w^2 = -u^2$ decreases on both sides of 0, and on the imaginary axis it is $v^2$. A direction $\omega$ at $z_0$ belongs to the real axis if $w'(z_0) \, \omega$ is real, and then $f''(z_0) \, \omega^2 = -2 (w'(z_0) \omega)^2 < 0$. On the imaginary axis $w'(z_0) \, \omega$ is imaginary, and the sign changes.
:::

The curves of part 1 divide $V$ into four sectors. In two of them, the valleys, $\operatorname{Re} f < \operatorname{Re} f(z_0)$. In the other two, the hills, $\operatorname{Re} f$ is larger. @fig:sdpt-landscape shows an example. A **path of steepest descent** from $z_0$ is a curve that starts at $z_0$, on which $\operatorname{Im} f$ is constant and $\operatorname{Re} f$ strictly decreases. The name has a reason. Where $f' \ne 0$, the curve $\operatorname{Im} f = \text{const}$ is orthogonal to the level curve of $\operatorname{Re} f$ (@cor:hol-orthogonal-levels), so it has the direction of the gradient of $\operatorname{Re} f$. On such a path $e^{xf} = e^{x f(z_0)} e^{-xu^2}$ has a constant argument. So nothing cancels, and the integral is of the type of Laplace. @exr:sdpt-constant-phase looks at the direction in the other way.

::: figure fig:sdpt-landscape {fig=n23-sdpt-landscape width=0.72}
Level lines of $\operatorname{Re}(e^z - z)$ near the saddle point 0. The two thick lines through 0 have the level 1. The valleys are shaded; they lie above and below the saddle point. The path of steepest descent (with arrows) leaves 0 in the directions $i$ and $-i$.
:::

::: example ex:sdpt-exp-paths (The paths for $e^z - z$)
Let $f(z) = e^z - z$. Then $f'(z) = e^z - 1$ is 0 at 0, and $f(0) = 1$, $f''(0) = 1$. So $f''(0) \, \omega^2 < 0$ for $\omega = \pm i$. With $z = a + ib$ we have $\operatorname{Im} f = e^a \sin b - b$. The set $\operatorname{Im} f = 0$ in the strip $|b| < \pi$ consists of the real axis and the curve
$$ a = \ln \frac{b}{\sin b} \qquad (|b| < \pi) , $$ {#eq:sdpt-exp-curve}
with $a = 0$ at $b = 0$. On the curve $\operatorname{Re} f = e^a \cos b - a = b \cot b - \ln \frac{b}{\sin b}$. For $0 < b < \pi$ the function $b \cot b$ decreases, since its derivative is $\frac{\sin b \cos b - b}{\sin^2 b} < 0$, and $\frac{b}{\sin b}$ increases. So $\operatorname{Re} f$ falls from 1 to $-\infty$ as $b \to \pm\pi$. The curve is the path of steepest descent on both sides. It comes from $\infty - i\pi$, crosses the real axis at 0 and goes to $\infty + i\pi$. On the real axis $\operatorname{Re} f$ increases on both sides of 0.
:::

## The method

The path need not be a path of steepest descent. It is enough that it goes through the saddle point from one valley to the other one, and that it stays lower everywhere else.

::: theorem thm:sdpt-saddle (Method of steepest descent) {lean="none: rests on cor:sdpt-interior and prop:sdpt-saddle-shape"}
Let $f$ and $g$ be holomorphic in an open set that contains the path $\Gamma$. Let $\Gamma$ be piecewise smooth, possibly with one or both ends at infinity. Let $z_0$ be an interior point of $\Gamma$ with $f'(z_0) = 0$ and $f''(z_0) \ne 0$. Suppose the following.

1. Near $z_0$ the path is smooth with the unit direction $\omega$ at $z_0$, and $\operatorname{Re} (f''(z_0) \, \omega^2) < 0$.
2. $\int_\Gamma |g \, e^{x_0 f}| \, |dz| < \infty$ for some $x_0 \ge 0$.
3. For each arc of $\Gamma$ that contains $z_0$ as an interior point, the supremum of $\operatorname{Re} f$ on the rest of $\Gamma$ is less than $\operatorname{Re} f(z_0)$. Here an arc is given by an interval of the parameter, so a path that passes $z_0$ two times is excluded.

Then as $x \to \infty$
$$ \int_\Gamma g \, e^{xf} \, dz = e^{x f(z_0)} \sqrt{\frac{2\pi}{-x f''(z_0)}} \; \Big( g(z_0) + O \Big( \frac1x \Big) \Big) . $$ {#eq:sdpt-saddle}
Here the root is the value whose argument differs from $\arg \omega$ by less than $\frac\pi4$. The bracket has a full expansion in powers of $\frac1x$.
:::

This is the **method of steepest descent for integrals**. In the proof the part of the path near $z_0$ is replaced by a piece of the path of steepest descent and two short connections.

::: proof
*The sign of $w$.* Let $V$ and $w$ be as in @prop:sdpt-saddle-shape. Since $\operatorname{Re} (f''(z_0) \omega^2) < 0$, the number $(w'(z_0) \omega)^2 = -\frac12 f''(z_0) \omega^2$ has a positive real part. We may replace $w$ by $-w$. So we may assume that
$$ | \arg (w'(z_0) \, \omega) | < \tfrac\pi4 . $$ {#eq:sdpt-sign}

*A short arc.* The image of $\Gamma$ under $w$ passes through 0 in the direction $w'(z_0) \, \omega$. So there is an arc $\Gamma_0$ of $\Gamma$ inside $V$, with $z_0$ in its interior, whose image goes from a point $w_1$ to a point $w_2$ with
$$ \operatorname{Re} w_1 < 0 < \operatorname{Re} w_2 , \qquad |\operatorname{Im} w_j| < |\operatorname{Re} w_j| \quad (j = 1, 2) . $$
Let $m > 0$ be the difference of $\operatorname{Re} f(z_0)$ and the supremum of $\operatorname{Re} f$ on $\Gamma \setminus \Gamma_0$. On this part $|g \, e^{xf}| \le e^{(x - x_0)(\operatorname{Re} f(z_0) - m)} |g \, e^{x_0 f}|$ for $x \ge x_0$. So it contributes $O(e^{x \operatorname{Re} f(z_0)} e^{-xm})$.

*The arc.* Let $G(w) = g(z) \, \frac{dz}{dw}$, a holomorphic function on the disc $|w| < \rho$. Then
$$ \int_{\Gamma_0} g \, e^{xf} \, dz = e^{x f(z_0)} \int_{w(\Gamma_0)} G(w) \, e^{-xw^2} \, dw . $$
Let $r_j = \operatorname{Re} w_j$. By Cauchy's theorem in the disc we may go from $w_1$ straight to $r_1$, along the real axis to $r_2$, and straight to $w_2$. On the first and the last segment $\operatorname{Re} w^2 \ge \operatorname{Re} w_j^2 > 0$, so they contribute $O(e^{-x\varepsilon})$ with some $\varepsilon > 0$. On the real segment @cor:sdpt-interior for the function $u^2$, with the second derivative 2, gives
$$ \int_{r_1}^{r_2} G(u) \, e^{-xu^2} \, du = \sqrt{\frac{\pi}{x}} \; \Big( G(0) + O \Big( \frac1x \Big) \Big) , \qquad G(0) = \frac{g(z_0)}{w'(z_0)} , $$
with a full expansion in the bracket.

*The root.* The number $\sqrt{\frac\pi x} \, \frac{1}{w'(z_0)}$ has the square $\frac{2\pi}{-xf''(z_0)}$. Its argument is $\arg \omega - \arg (w'(z_0) \, \omega)$, and by @eq:sdpt-sign it differs from $\arg \omega$ by less than $\frac\pi4$.
:::

If $\Gamma$ runs the other way, then $\omega$ becomes $-\omega$, and the root changes its sign, as it must. The first correction is $\frac Ax$ with the number $A$ of @eq:sdpt-correction for $\varphi = -f$ at $c = z_0$. Indeed for a real $\varphi$ this formula is an identity between Taylor coefficients at $c$: $A = \frac12 \sqrt{\varphi_2} \, h''(0)$ with the function $h$ of @eq:sdpt-h. Up to a power of $\sqrt{\varphi_2}$ both sides are polynomials in the coefficients, so it holds for complex coefficients too.

To use the theorem we need four steps.

1. Solve $f'(z) = 0$.
2. Study the levels $\operatorname{Re} f$ of the saddle points, and find the valleys in which the path ends.
3. Move the path so that it goes from valley to valley through one or more saddle points. Show with Cauchy's theorem that this is allowed.
4. Prove that $\operatorname{Re} f$ is smaller on the rest of the new path.

Step 4 often needs the most work. The bound for $\operatorname{Re} f$ is often easier on a vertical line, a circle or a polygon.

::: remark rem:sdpt-double (Higher order)
If $f'$ has a zero of order $m - 1 \ge 2$ at $z_0$, then $f = f(z_0) - w^m$ near $z_0$ with a conformal $w$. Now there are $m$ valleys. A path that goes from one valley to another one consists of two rays in the $w$-plane, and @thm:sdpt-laplace with $\mu = m$ applies to each of them. If $g(z_0) \ne 0$, the two leading terms do not cancel, since their directions are different. @prop:sdpt-cauchy-bessel is a case with $m = 3$.
:::

::: check chk:sdpt-paths
1. Find the saddle points of $f(z) = z^2 - 2z$ and $f(z) = \cos z$. In which directions does $\operatorname{Re} f$ decrease fastest there?
2. Which valley of $e^z - z$ at the saddle point $2\pi i$ contains the points $2\pi i + is$ with small $s > 0$?
3. Why is the condition $\operatorname{Re} (f''(z_0) \omega^2) < 0$ weaker than "$\Gamma$ is a path of steepest descent"?
:::
