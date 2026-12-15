---
title: Solutions
---

## Check yourself

::: answer chk:mvt-fermat
1. $f'(x) = 3x^2 - 3$, with the critical point 1 in $(0, 2)$. The values are $f(0) = 0$, $f(1) = -2$ and $f(2) = 2$. The largest value is 2, at 2, and the smallest is $-2$, at 1.
2. $f'(x) = 4x^3 - 4x = 4x(x - 1)(x + 1)$, with the critical points $-1$, 0 and 1. Since $f(x) + 1 = (x^2 - 1)^2 \ge 0$, the function has a minimum, even a global one, at $-1$ and at 1, with the value $-1$. For $|x| < \sqrt2$ we have $f(x) = x^2(x^2 - 2) \le 0 = f(0)$, so 0 is a local maximum.
3. Fermat's rule needs an open interval around $c$ in the domain, and 1 is an end point of $[0, 1]$. The proof uses points on both sides of $c$.
:::

::: answer chk:mvt-rolle
1. The polynomial is continuous and differentiable, and $f(0) = 0 = f(2)$. Then $f'(x) = 2x - 2$ is 0 only at $c = 1$.
2. Let $f(x) = x^3 + 2x + 1$. Then $f(-1) = -2 < 0 < 1 = f(0)$, so @thm:intermediate-value gives a root in $(-1, 0)$. Since $f'(x) = 3x^2 + 2 > 0$, Rolle's theorem allows at most one root.
3. For $x \ne 0$, $f'(x) = -\tfrac23 x^{-1/3} \ne 0$. At 0 the quotient is $-h^{2/3}/h = -h^{-1/3}$, which is not bounded, so $f'(0)$ does not exist. So no $c$ exists; the hypothesis that fails is the differentiability on $(-1, 1)$.
:::

::: answer chk:mvt-mean-value
1. The slope of the chord is $(27 - 0)/3 = 9$, and $3c^2 = 9$ gives $c = \sqrt3$, the only solution in $(0, 3)$.
2. For $x > 0$ the theorem for $\sqrt{1 + t}$ on $[0, x]$ gives $\sqrt{1 + x} - 1 = x/\big(2\sqrt{1 + c}\big)$ with $0 < c < x$. Since $\sqrt{1 + c} > 1$, this is less than $x/2$.
3. Let $f(t)$ be the distance in kilometres after $t$ hours, on $[0, \tfrac76]$. The average speed is $100/\tfrac76 = \tfrac{600}7 > 85.7$. By the mean value theorem, $f'(c) = \tfrac{600}7$ at some time $c$.
:::

::: answer chk:mvt-consequences
1. The derivative $3x^2 + 1$ is positive, so the function is strictly increasing by @prop:derivative-sign-monotone.
2. $f'(x) = 3x^2 - 12 = 3(x - 2)(x + 2)$. The function increases on $(-\infty, -2]$ and on $[2, \infty)$, and decreases on $[-2, 2]$. It has a local maximum $f(-2) = 16$ and a local minimum $f(2) = -16$.
3. $(x^2 + x)' = 2x + 1$, so by @cor:mvt-same-derivative $f(x) = x^2 + x + C$, and $f(0) = 3$ gives $f(x) = x^2 + x + 3$.
:::

::: answer chk:mvt-darboux
1. No. On $[-1, 1]$ we would have $f'(-1) = 0$ and $f'(1) = 1$, and by @prop:darboux the value $\tfrac12$ would be taken in between. It is not.
2. For $x > 0$, $f'(x) = 3x^2$, and for $x < 0$, $f'(x) = -3x^2$. Both tend to 0 as $x \to 0$, and $f$ is continuous at 0. By @prop:mvt-derivative-limit from each side, $f'(0) = 0$.
3. The value 0 lies strictly between $f'(0) = -1$ and $f'(2) = 3$. Apply @prop:darboux on $[0, 2]$.
:::

::: answer chk:mvt-lhopital
1. The quotient of the derivatives is $\tfrac13 (1 + x)^{-2/3}$, which tends to $\tfrac13$.
2. The quotient of the derivatives is $4x^3/(3x^2)$, which tends to $\tfrac{32}{12} = \tfrac83$.
3. Let $f(x) = (1 + x)^{1/2} - 1 - x/2 + x^2/8$ and $g(x) = x^3$. Then $f'(x) = \tfrac12 (1 + x)^{-1/2} - \tfrac12 + \tfrac x4$, $f''(x) = -\tfrac14 (1 + x)^{-3/2} + \tfrac14$ and $f'''(x) = \tfrac38 (1 + x)^{-5/2}$. The functions $f$, $f'$, $f''$ tend to 0 at 0, and $g' = 3x^2$, $g'' = 6x$ are not 0 for $x \ne 0$. The last quotient $f'''/g''' = \tfrac38 (1 + x)^{-5/2}/6$ tends to $\tfrac1{16}$, and so does the first.
:::

::: answer chk:mvt-convex
1. Yes. The second derivative is $12x^2 \ge 0$, so the function is convex by @prop:convex-second-derivative.
2. The second derivative is $6x$. So $x^3 - 3x$ is convex on $(0, \infty)$ and concave on $(-\infty, 0)$.
3. Jensen's inequality for $x^2$ with the weights $\tfrac13$ gives $\big((a + b + c)/3\big)^2 \le (a^2 + b^2 + c^2)/3$. Multiply by 9.
:::

::: answer chk:mvt-sketch
1. $f'(x) = 4x^3 - 12x^2 = 4x^2(x - 3)$, which is $\le 0$ for $x \le 3$ and $> 0$ for $x > 3$. So $f$ falls on $(-\infty, 3]$ and rises on $[3, \infty)$, with the minimum $f(3) = -27$. Next, $f''(x) = 12x^2 - 24x = 12x(x - 2)$. So $f$ is convex on $(-\infty, 0]$ and on $[2, \infty)$ and concave on $[0, 2]$, with the inflection points 0 and 2, where $f(0) = 0$ and $f(2) = -16$. As $x \to \pm\infty$, $f(x) \to \infty$.
2. No. Since $f(x) = x^3(x - 4)$, we have $f(x) > 0$ for $x < 0$ and $f(x) < 0$ for $0 < x < 4$. The point 0 is an inflection point with a horizontal tangent.
:::

## Exercises

::: solution exr:mvt-extrema-practice
1. $f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3)$. The values are $f(0) = 0$, $f(1) = 4$, $f(3) = 0$ and $f(4) = 4$. The largest value is 4, at 1 and at 4, and the smallest is 0, at 0 and at 3.
2. $f'(x) = 1 - 4/x^2$, which is 0 at 2. The values are $f(1) = 5$, $f(2) = 4$ and $f(4) = 5$. The largest value is 5, at 1 and at 4, and the smallest is 4, at 2.
3. On $(-1, 1)$, $f'(x) = \sqrt{1 - x^2} - x^2/\sqrt{1 - x^2} = (1 - 2x^2)/\sqrt{1 - x^2}$, which is 0 at $\pm 1/\sqrt2$. The values are $f(\pm 1/\sqrt2) = \pm\tfrac12$ and $f(\pm 1) = 0$. The largest value is $\tfrac12$, at $1/\sqrt2$, and the smallest is $-\tfrac12$, at $-1/\sqrt2$.
:::

::: solution exr:mvt-rolle-practice
1. $f(1) = 0 = f(3)$ and $f'(x) = 2x - 4$, so $c = 2$.
2. The chord has the slope $(6 - 0)/2 = 3$, and $3c^2 - 1 = 3$ gives $c = 2/\sqrt3 \approx 1.155$.
3. The chord has the slope $(\tfrac13 - 1)/2 = -\tfrac13$, and $-1/c^2 = -\tfrac13$ gives $c = \sqrt3$.
4. The chord has the slope $(2 - 1)/3 = \tfrac13$, but $f'$ is $-1$ or $1$. No $c$ exists. The theorem does not apply, since $|x|$ is not differentiable at $0 \in (-1, 2)$.
:::

::: solution exr:mvt-bounds
1. On $[1, \infty)$ the derivative $1/(2\sqrt x)$ is at most $\tfrac12$. Apply @prop:mvt-lipschitz with $M = \tfrac12$.
2. The mean value theorem for $\sqrt[3]{x}$ on $[27, 28]$ gives $\sqrt[3]{28} - 3 = \tfrac13 c^{-2/3}$ with $27 < c < 28$. Here $9 = 27^{2/3} < c^{2/3} < 28^{2/3} < 64^{2/3} = 16$. So $\tfrac1{48} < \tfrac13 c^{-2/3} < \tfrac1{27}$.
3. For $x \ne y$ there is a $c$ between them with $|\sin x - \sin y| = |\cos c|\,|x - y| \le |x - y|$.
:::

::: solution exr:mvt-monotone-practice
1. $f'(x) = 3x^2 - 6x - 9 = 3(x - 3)(x + 1)$. The function increases on $(-\infty, -1]$ and on $[3, \infty)$ and decreases on $[-1, 3]$, with a local maximum $f(-1) = 6$ and a local minimum $f(3) = -26$.
2. $f'(x) = 4x^3 - 16x = 4x(x - 2)(x + 2)$. The function decreases on $(-\infty, -2]$ and on $[0, 2]$ and increases on $[-2, 0]$ and on $[2, \infty)$. It has local minima $f(\pm 2) = -16$ and a local maximum $f(0) = 0$.
3. $f'(x) = (4 - x^2)/(x^2 + 4)^2$. The function decreases on $(-\infty, -2]$ and on $[2, \infty)$ and increases on $[-2, 2]$, with a local minimum $f(-2) = -\tfrac14$ and a local maximum $f(2) = \tfrac14$.
4. The derivative $5x^4 + 3x^2 + 1 \ge 1$ is positive, so @prop:derivative-sign-monotone applies.
:::

::: solution exr:mvt-lhopital-practice
1. The rule gives $(3x^2 - 3)/(2x - 2)$, again of the form $0/0$, and once more $6x/2 \to 3$. So the limit is 3. As a check, the quotient is $(x - 1)^2(x + 2)/(x - 1)^2 = x + 2$.
2. The quotient of the derivatives is $\tfrac12 (1 + x)^{-1/2} + \tfrac12 (1 - x)^{-1/2}$, which tends to 1.
3. The quotient of the derivatives is $\tfrac13 x^{-2/3}$, which tends to $\tfrac13 \cdot \tfrac14 = \tfrac1{12}$.
4. The quotient of the derivatives is $3\cos 3x/(5\cos 5x)$, which tends to $\tfrac35$.
:::

::: solution exr:mvt-poly-roots
1. For $n = 0$ the polynomial is a constant that is not 0, with no root. Let the claim hold for $n$, and let $p$ have degree $n + 1$. Suppose that $p$ has $n + 2$ roots $r_0 < r_1 < \dots < r_{n+1}$. By @thm:rolle on each $[r_{i-1}, r_i]$, the derivative $p'$ has a root in each of the $n + 1$ open intervals $(r_{i-1}, r_i)$, and these roots are distinct. But $p'$ has degree $n$, with the leading coefficient $(n + 1)a \ne 0$ when $a$ is the leading coefficient of $p$. This contradicts the claim for $n$.
2. Let $f(x) = x^4 + 4x + c$. Then $f'(x) = 4x^3 + 4 = 4(x + 1)(x^2 - x + 1)$, and $x^2 - x + 1 = (x - \tfrac12)^2 + \tfrac34 > 0$. So $f'$ has the single root $-1$. Three roots of $f$ would give two roots of $f'$ by Rolle's theorem.
:::

::: solution exr:mvt-exp-unique
1. The function $f$ is continuous, so $|f|$ has a largest value $M$ on $[0, \tfrac12]$ by @thm:extreme-value. For $0 < x \le \tfrac12$, the mean value theorem gives a $\xi \in (0, x)$ with $f(x) = f(x) - f(0) = f'(\xi) x = f(\xi) x$. So $|f(x)| \le M \cdot \tfrac12$. Taking the largest value on the left gives $M \le M/2$, so $M = 0$.
2. Suppose that $f = 0$ on $[0, k/2]$. On $[k/2, (k + 1)/2]$ the same argument, with $f(k/2) = 0$ in place of $f(0) = 0$, gives $f = 0$ there. By induction $f = 0$ on $[0, \infty)$. On $[-\tfrac12, 0]$ the theorem gives $|f(x)| = |f(\xi)|\,|x| \le M/2$ in the same way, and induction to the left gives $f = 0$ on $(-\infty, 0]$.
3. If $f' = f$ and $g' = g$ with $f(0) = g(0)$, then $h = f - g$ has $h' = h$ and $h(0) = 0$. By part 2, $h = 0$.
:::

::: solution exr:mvt-inequalities
1. Let $g(x) = 1 + \tfrac x2 - \sqrt{1 + x}$. Then $g(0) = 0$ and $g'(x) = \tfrac12 - \tfrac1{2\sqrt{1 + x}} \ge 0$ for $x \ge 0$, so $g \ge 0$ on $[0, \infty)$. Let $h(x) = \sqrt{1 + x} - 1 - \tfrac x2 + \tfrac{x^2}8$. Then $h(0) = 0$, $h'(x) = \tfrac1{2\sqrt{1 + x}} - \tfrac12 + \tfrac x4$ with $h'(0) = 0$, and $h''(x) = \tfrac14 - \tfrac14 (1 + x)^{-3/2} \ge 0$ for $x \ge 0$. So $h'$ increases and $h' \ge 0$, and then $h$ increases and $h \ge 0$.
2. The mean value theorem for $\sqrt x$ on $[a, b]$ gives $\sqrt b - \sqrt a = (b - a)/(2\sqrt c)$ with $a < c < b$, and $\sqrt a < \sqrt c < \sqrt b$.
3. Let $g(x) = (1 + x)^r - 1 - rx$ on $(-1, \infty)$. By @cor:der-rational-power and the chain rule, $g'(x) = r\big((1 + x)^{r - 1} - 1\big)$. For $r = 1$, $g = 0$. For $r > 1$ the function $t^{r - 1}$ has the derivative $(r - 1)t^{r - 2} > 0$ on $(0, \infty)$, so it is strictly increasing, with the value 1 at 1. So $g' < 0$ on $(-1, 0)$ and $g' > 0$ on $(0, \infty)$, and $g(x) \ge g(0) = 0$.
:::

::: solution exr:mvt-cauchy-practice
1. The theorem asks for $(8 - 1) \cdot 2c = (4 - 1) \cdot 3c^2$, that is $14c = 9c^2$, so $c = \tfrac{14}9 \approx 1.556$.
2. For $f$, $3c_1^2 = 7$ gives $c_1 = \sqrt{7/3} \approx 1.528$. For $g$, $2c_2 = 3$ gives $c_2 = 1.5$. Dividing $f(2) - f(1) = f'(c_1)$ by $g(2) - g(1) = g'(c_2)$ gives $\tfrac73 = 3c_1^2/(2c_2)$. The two points differ, and with $c_1 = c_2 = c$ the equation $3c/2 = \tfrac73$ gives the point $\tfrac{14}9$ of part 1, which neither separate theorem gives.
:::

::: solution exr:mvt-convex-practice
1. $(x^4 - 6x^2)'' = 12x^2 - 12 = 12(x - 1)(x + 1)$. The function is convex on $(-\infty, -1]$ and on $[1, \infty)$ and concave on $[-1, 1]$, with the inflection points $\pm 1$. For $f(x) = 1/(1 + x^2)$, $f'(x) = -2x(1 + x^2)^{-2}$ and
$$ f''(x) = \frac{-2(1 + x^2) + 8x^2}{(1 + x^2)^3} = \frac{6x^2 - 2}{(1 + x^2)^3} . $$
So $f$ is convex for $|x| \ge 1/\sqrt3$ and concave on $[-1/\sqrt3, 1/\sqrt3]$, with the inflection points $\pm 1/\sqrt3$.
2. Adding the inequalities @eq:mvt-convex for $f$ and for $g$ gives the one for $f + g$. Let $m = \max(f, g)$ and $z = tx + (1 - t)y$. Then $f(z) \le t f(x) + (1 - t) f(y) \le t m(x) + (1 - t) m(y)$, and the same holds for $g(z)$. So $m(z) \le t m(x) + (1 - t) m(y)$.
3. Let $f(x) \ge f(c)$ for $|x - c| < \delta$, and let $y \in I$. For a small $t \in (0, 1)$ the point $z = (1 - t)c + t y$ satisfies $|z - c| < \delta$. Then $f(c) \le f(z) \le (1 - t) f(c) + t f(y)$, so $t f(c) \le t f(y)$, and $f(c) \le f(y)$.
:::

::: solution exr:mvt-cancellation
1. In Python, with `math.sqrt`, the values of $q(10^{-k})$ for $k = 1, \dots, 10$ are about $-0.119115$, $-0.124379$, $-0.124938$, $-0.124994$, $-0.1249997$, $-0.124941$, $-0.119205$, $-0.303874$, $41.37$ and $413.70$. The values approach $-0.125$ up to $k = 5$, and then move away from it.
2. The computed $\sqrt{1 + x}$ has an absolute error of about $10^{-16}$. The subtraction of the nearly equal numbers $\sqrt{1 + x}$ and $1 + x/2$ keeps this error, and the division by $x^2 = 10^{-2k}$ multiplies it by $10^{2k}$. So the error in $q$ is about $10^{2k - 16}$: about $10^{-4}$ for $k = 6$, $10^{-2}$ for $k = 7$, 1 for $k = 8$, and 100 for $k = 9$, as observed.
3. Let $s = \sqrt{1 + x}$, so $s - 1 = x/(s + 1)$. Then
$$ s - 1 - \frac x2 = \frac{x}{s + 1} - \frac x2 = \frac{x(1 - s)}{2(s + 1)} = -\frac{x^2}{2(s + 1)^2} . $$
Divide by $x^2$. The new formula has no subtraction of nearly equal numbers, and it gives $-0.11911518298484527$ for $k = 1$ and $-0.12499999999375$ for $k = 10$, correct to all digits shown.
:::

::: hint exr:mvt-positive-at-point
1. The quotient at 0 is $1 + 2h\sin(1/h)$, and $|2h\sin(1/h)| \le 2|h|$.
2. For $x \ne 0$, $f'(x) = 1 + 4x\sin(1/x) - 2\cos(1/x)$. At $x_n = 1/(2\pi n)$ this is $1 - 2 = -1$. The function $f'$ is continuous near $x_n \ne 0$, so $f' < 0$ on an interval around $x_n$, where $f$ decreases. And $x_n \to 0$.
:::

::: hint exr:mvt-darboux-monotone
1. If $f'(x) < 0 < f'(y)$ for two points of $I$, then @prop:darboux gives a root of $f'$ between them. So $f'$ has one sign on $I$; use @prop:derivative-sign-monotone.
2. If $f'$ took both values, @prop:darboux would give a point with $f' = \tfrac12$. So $f' = 0$ on $I$ or $f' = 1$ on $I$. Then use @cor:mvt-same-derivative.
:::

::: hint exr:mvt-jensen-amgm
1. Since $\ln'' (x) = -1/x^2 < 0$, the function $-\ln$ is convex by @prop:convex-second-derivative, so $\ln$ is concave. Jensen's inequality for $-\ln$ with the weights $1/n$ gives $\ln\big(\tfrac1n \sum x_i\big) \ge \tfrac1n \sum \ln x_i = \ln \sqrt[n]{x_1 \cdots x_n}$. Since $\ln$ is strictly increasing, the claim follows.
2. Since $(-\ln)'$ is strictly increasing, the proof of @prop:convex-second-derivative gives strict inequalities in @lem:mvt-three-chords. So @eq:mvt-convex for $-\ln$ is strict for $x \ne y$ and $0 < t < 1$. Follow the induction of @prop:jensen-finite with this strict form.
:::

::: hint exr:mvt-lhopital-infinity
1. Let $\varepsilon > 0$ and take $y$ close to $a$ with $|f'(t)/g'(t) - L| < \varepsilon$ for $a < t < y$. For $a < x < y$, Cauchy's theorem on $[x, y]$ gives a $c$ with $\big(f(x) - f(y)\big)/\big(g(x) - g(y)\big) = f'(c)/g'(c)$. Write
$$ \frac{f(x)}{g(x)} = \frac{f(x) - f(y)}{g(x) - g(y)} \Big(1 - \frac{g(y)}{g(x)}\Big) + \frac{f(y)}{g(x)} , $$
and let $x \to a^+$ with $y$ fixed. Then $g(y)/g(x) \to 0$ and $f(y)/g(x) \to 0$.
2. Write $x^r \ln x = \ln x / x^{-r}$. The quotient of the derivatives is $(1/x)/(-r x^{-r-1}) = -x^r/r$, which tends to 0.
:::

::: hint exr:mvt-contraction
1. If $f(u) = u$ and $f(v) = v$, then $|u - v| = |f(u) - f(v)| \le q|u - v|$ by @prop:mvt-lipschitz, so $u = v$.
2. $|x_{n+1} - x_n| = |f(x_n) - f(x_{n-1})| \le q|x_n - x_{n-1}|$. Then use @prop:cpl-geometric-steps and @thm:cauchy-criterion. For the limit $p$, the continuity of $f$ gives $f(p) = \lim f(x_n) = \lim x_{n+1} = p$.
3. $|f'(x)| = 2|x|/(2 + x^2)^2$, and $(2 + x^2)^2 \ge 4(1 + x^2) \ge 8|x|$, so $q = \tfrac14$ works. The iterates are $x_1 = 0.5$, $x_2 = 0.4444$, $x_3 = 0.4551$, $x_4 = 0.4531$. The fixed point is the root $0.45340$ of $x^3 + 2x - 1$.
:::

::: hint exr:mvt-convex-continuous
1. For $c < x' < x$, @lem:mvt-three-chords gives $s(c, x') \le s(c, x)$. For $w < c < x$ it gives $s(w, c) \le s(c, x)$. A monotone bounded function has one-sided limits, as in @prop:cont-monotone-one-sided. The left derivative is the limit of the increasing slopes $s(w, c)$ as $w \to c^-$, and each of them is at most each $s(c, x)$.
2. If both one-sided derivatives exist at $c$, then $f(c + h) - f(c)$ is $h$ times a bounded quotient for small $h$, so it tends to 0.
3. $f(x) = 0$ for $0 \le x < 1$ and $f(1) = 1$.
:::

::: hint exr:mvt-landau
1. By @prop:convex-second-derivative, $f(x) \ge f(c) + f'(c)(x - c)$ for all $x$ and $c$. If $f'(c) \ne 0$, the right side is not bounded above.
2. Here $\varphi(0) = \psi(0) = 0$ and $\psi'(t) = 2t \ne 0$ on $(0, 2h)$. Cauchy's theorem gives an $s \in (0, 2h)$ with $\varphi(2h)/(4h^2) = \big(f'(x + s) - f'(x)\big)/(2s)$, and the mean value theorem for $f'$ on $[x, x + s]$ turns the right side into $f''(\xi)/2$.
3. From part 2, $2h|f'(x)| \le |f(x + 2h)| + |f(x)| + 2h^2 M_2 \le 2M_0 + 2h^2 M_2$. If $M_2 > 0$, take $h = \sqrt{M_0/M_2}$. If $M_2 = 0$, let $h \to \infty$.
:::
