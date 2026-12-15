---
title: Solutions
---

## Check yourself

::: answer chk:der-definition
1. The quotient is $\big((2 + h)^2 - 3(2 + h) - (4 - 6)\big)/h = (h + h^2)/h = 1 + h$, which tends to 1. So $f'(2) = 1$.
2. The derivative of $1/x$ at 2 is $-\tfrac14$, so the tangent line is $y = \tfrac12 - \tfrac14(x - 2) = 1 - \tfrac x4$.
3. Here $f(1) = 1$ and $f(1 + h) = |h| + 1 + h$, so the quotient is $(|h| + h)/h$. It is 2 for $h > 0$ and 0 for $h < 0$. So $f'_+(1) = 2$ and $f'_-(1) = 0$.
:::

::: answer chk:der-linear
1. The tangent line of $1/x$ at 1 gives $1/(1 + h) \approx 1 - h$, so $1/1.02 \approx 0.98$. The error is $h^2/(1 + h) = 0.0004/1.02 < 0.0004$. In fact $1/1.02 = 0.98039\dots$.
2. $(1 + h)^2 = 1 + 2h + h \cdot h$, so $\varepsilon(h) = h$.
3. Suppose $|h| = Lh + h\,\varepsilon(h)$. For $h > 0$, dividing by $h$ gives $1 = L + \varepsilon(h)$, so $L = 1$ in the limit $h \to 0^+$. For $h < 0$ it gives $-1 = L + \varepsilon(h)$, so $L = -1$. These cannot both hold.
:::

::: answer chk:der-continuity
1. For $x > 2$ near 2, $f(x) = x^2 - 4$, and the quotient is $(4h + h^2)/h \to 4$. For $x < 2$ near 2, $f(x) = 4 - x^2$, and the quotient is $(-4h - h^2)/h \to -4$. So $f'_+(2) = 4$ and $f'_-(2) = -4$, and $f$ is not differentiable at 2.
2. $f(1) = 1$. From the right the quotient is $\big(2(1 + h) - 1 - 1\big)/h = 2$, and from the left it is $\big((1 + h)^2 - 1\big)/h = 2 + h \to 2$. So $f'(1) = 2$.
3. Yes. The quotient is $h|h|/h = |h|$, which tends to 0. So the derivative at 0 is 0.
:::

::: answer chk:der-rules
1. By the quotient rule the derivative is
$$ \frac{(3x^2 - 2)(x^2 + 1) - (x^3 - 2x) \cdot 2x}{(x^2 + 1)^2} = \frac{x^4 + 5x^2 - 2}{(x^2 + 1)^2} . $$
2. $\big((2x + 1)^5\big)' = 5(2x + 1)^4 \cdot 2 = 10(2x + 1)^4$, with the coefficient $10 \cdot 2^4 = 160$ of $x^4$. The expansion of $(2x + 1)^5$ starts with $32x^5$, whose derivative is $160x^4$, and the lower terms give no $x^4$.
3. The chain rule gives $(2x - 2)/\big(2\sqrt{x^2 - 2x + 5}\big) = (x - 1)/\sqrt{x^2 - 2x + 5}$. Since $x^2 - 2x + 5 = (x - 1)^2 + 4 \ge 4$, the square root is taken only at positive numbers, where it is differentiable.
:::

::: answer chk:der-inverse
1. $f$ is strictly increasing as a sum of strictly increasing functions. $f(1) = 2$ and $f'(x) = 5x^4 + 2$, so $g'(2) = 1/f'(1) = \tfrac17$.
2. $(x^{2/3})' = \tfrac23 x^{-1/3}$. With the chain rule, $\big((x^2 + 1)^{1/3}\big)' = \tfrac13 (x^2 + 1)^{-2/3} \cdot 2x = \dfrac{2x}{3(x^2 + 1)^{2/3}}$.
3. $x^2$ is not monotone on $(-1, 1)$: $f(-\tfrac12) = f(\tfrac12)$. So it has no inverse on this interval.
:::

::: answer chk:der-higher
1. $f(x) = (1 - x)^{-1}$, so $f'(x) = (1 - x)^{-2}$, $f''(x) = 2(1 - x)^{-3}$, and by induction $f^{(n)}(x) = n!/(1 - x)^{n + 1}$.
2. $f'(x) = 3x^2$ for $x > 0$ and $0$ for $x < 0$; at 0 the quotient is $h^2$ or 0, so $f'(0) = 0$. Next, $f''(x) = 6x$ for $x > 0$ and $0$ for $x \le 0$, since $f'(h)/h$ is $3h$ or 0. So $f''$ is continuous and $f$ is of class $C^2$. At 0 the quotient $f''(h)/h$ is 6 for $h > 0$ and 0 for $h < 0$, so $f'''(0)$ does not exist, and $f$ is not of class $C^3$.
3. Differentiate $(fg)'' = f''g + 2f'g' + fg''$ with the product rule: $f'''g + f''g' + 2f''g' + 2f'g'' + f'g'' + fg''' = f'''g + 3f''g' + 3f'g'' + fg'''$.
:::

## Exercises

::: solution exr:der-definition-practice
1. The quotient is $\big((a + h)^2 + 3(a + h) - a^2 - 3a\big)/h = 2a + 3 + h$, so $f'(a) = 2a + 3$.
2. The quotient is $\frac1h\big(\frac{1}{a + h + 1} - \frac{1}{a + 1}\big) = \frac{-1}{(a + 1)(a + h + 1)}$, so $f'(a) = -1/(a + 1)^2$.
3. The quotient is $\dfrac{\sqrt a - \sqrt{a + h}}{h \sqrt a \sqrt{a + h}} = \dfrac{-1}{\sqrt a \sqrt{a + h}\,\big(\sqrt a + \sqrt{a + h}\big)}$, so $f'(a) = -1/(2a\sqrt a)$.
4. By the binomial theorem the quotient is $4a^3 + 6a^2 h + 4a h^2 + h^3$, so $f'(a) = 4a^3$.
:::

::: solution exr:der-tangent-lines
1. $f'(x) = 3x^2 - 1$, so $f'(1) = 2$ and the tangent line is $y = 2x - 2$. Then $x^3 - x - (2x - 2) = x^3 - 3x + 2 = (x - 1)^2 (x + 2)$, so the line meets the graph again at $(-2, -6)$.
2. The tangent at $(t, t^2)$ is $y = t^2 + 2t(x - t) = 2tx - t^2$. It passes through $(0, -1)$ when $t^2 = 1$. So the points are $(1, 1)$ and $(-1, 1)$, and the lines are $y = 2x - 1$ and $y = -2x - 1$.
:::

::: solution exr:der-rules-practice
1. By the product rule, $2x(x^3 - x) + (x^2 + 1)(3x^2 - 1) = 5x^4 - 1$. As a check, the product is $x^5 - x$.
2. By the quotient rule, $\dfrac{-(1 + x) - (1 - x)}{(1 + x)^2} = \dfrac{-2}{(1 + x)^2}$ for $x \ne -1$.
3. By the product rule and the chain rule, $2x\sqrt{1 - x} - \dfrac{x^2}{2\sqrt{1 - x}} = \dfrac{4x - 5x^2}{2\sqrt{1 - x}}$ for $x < 1$.
4. By the chain rule, the power rule and the quotient rule, $3\Big(\dfrac{x + 1}{x - 1}\Big)^2 \cdot \dfrac{-2}{(x - 1)^2} = \dfrac{-6(x + 1)^2}{(x - 1)^4}$ for $x \ne 1$.
:::

::: solution exr:der-one-sided
1. $f(x) = x^2 - 1$ for $|x| \ge 1$ and $f(x) = 1 - x^2$ for $|x| < 1$. Near each $x \ne \pm 1$ the function is one of these polynomials, so it is differentiable there. At 1 the right quotient is $(2h + h^2)/h \to 2$ and the left quotient is $(-2h - h^2)/h \to -2$. At $-1$ the right quotient is $(2h - h^2)/h \to 2$ and the left quotient is $(-2h + h^2)/h \to -2$. So $f$ is differentiable at each point except $\pm 1$.
2. By @thm:differentiable-continuous, $g$ must be continuous at 1, so $a + b = 1$. Then the right quotient is $\big(a(1 + h) + b - 1\big)/h = a$ and the left quotient tends to 2. So $a = 2$ and $b = -1$.
:::

::: solution exr:der-higher-practice
1. $f'(x) = x(1 + x^2)^{-1/2}$ and $f''(x) = (1 + x^2)^{-1/2} - x^2 (1 + x^2)^{-3/2} = (1 + x^2)^{-3/2}$.
2. $f'(x) = -2(2x + 1)^{-2}$, $f''(x) = 2 \cdot 2^2 (2x + 1)^{-3}$, and by induction $f^{(n)}(x) = (-1)^n \, n! \, 2^n / (2x + 1)^{n + 1}$.
3. $p''(1) = 2a = 4$ gives $a = 2$, $p'(1) = 2a + b = 3$ gives $b = -1$, and $p(1) = a + b + c = 2$ gives $c = 1$. So $p(x) = 2x^2 - x + 1$.
:::

::: solution exr:der-integer-powers
1. $(1/x^m)' = -m x^{m - 1}/x^{2m} = -m x^{-m - 1}$.
2. Let $a \ne 0$ and $0 < |h| < |a|$, so that $u = a + h$ has the sign of $a$. With $v = a$,
$$ \frac1h \Big( \frac{1}{u^m} - \frac{1}{v^m} \Big) = \frac{v^m - u^m}{h \, u^m v^m} = - \frac{u^{m - 1} + u^{m - 2} v + \dots + v^{m - 1}}{u^m v^m} , $$
since $u - v = h$. As $h \to 0$, $u \to a$, the numerator tends to $m a^{m - 1}$ and the denominator to $a^{2m}$. The limit is $-m a^{-m - 1}$.

For $n \ge 1$ the rule is @prop:power-rule, for $n = 0$ both sides are 0, and for $n = -m < 0$ it is the result above.
:::

::: solution exr:der-x2-sin
1. For $x \ne 0$, the product rule and the chain rule with $(1/x)' = -1/x^2$ give $k'(x) = 2x \sin(1/x) + x^2 \cos(1/x) \cdot (-1/x^2) = 2x \sin(1/x) - \cos(1/x)$.
2. At $x_n = 1/(2\pi n)$ we get $k'(x_n) = 0 - 1 = -1$, and at $y_n = 1/(2\pi n + \pi)$ we get $k'(y_n) = 0 + 1 = 1$. Both sequences tend to 0, so by @thm:sequential-criterion $k'$ has no limit at 0.
3. $k'$ exists at each point, by part 1 and $k'(0) = 0$. It is not continuous at 0, because it has no limit there. So $k$ is not of class $C^1$.
4. Let $m(x) = x^3 \sin(1/x)$ with $m(0) = 0$. At 0 the quotient is $h^2 \sin(1/h)$, with $|h^2 \sin(1/h)| \le h^2$, so $m'(0) = 0$. For $x \ne 0$, $m'(x) = 3x^2 \sin(1/x) - x\cos(1/x)$, and $|m'(x)| \le 3x^2 + |x| \to 0$. So $m'$ is continuous at 0, and at the other points by the rules for continuity.
:::

::: solution exr:der-quotient-compute
1. A run in Go or Python gives errors $3.1 \cdot 10^{-1}$, $3.0 \cdot 10^{-2}$, and so on, falling by a factor 10 at each step down to about $4 \cdot 10^{-9}$ at $h = 10^{-8}$. Then they grow: about $2.5 \cdot 10^{-7}$ for $h = 10^{-9}$ to $10^{-11}$, about $2.4 \cdot 10^{-3}$ at $h = 10^{-13}$, and $3$ at $h = 10^{-16}$, where $1 + h$ rounds to 1 and the quotient is 0. For large $h$ the error of the exact quotient dominates. For small $h$ the subtraction $f(1 + h) - f(1)$ loses almost all digits, and the division by $h$ magnifies the rounding error.
2. The exact quotient is $\big((1 + h)^3 - 1\big)/h = 3 + 3h + h^2$, so its error is $3h + h^2$. The numbers $1 + h$, $f(1 + h)$ and $f(1)$ are near 1, and each carries a rounding error of about $10^{-16}$. These errors do not cancel in the difference, and after the division by $h$ they are of the size of $10^{-16}/h$. The sum $3h + 10^{-16}/h$ is smallest when $3h = 10^{-16}/h$, that is $h \approx 6 \cdot 10^{-9}$, with a total error near $10^{-8}$. This agrees with part 1.
3. $(1 + h)^3 - (1 - h)^3 = 6h + 2h^3$, so the symmetric quotient is exactly $3 + h^2$, with the error $h^2$. The sum $h^2 + 10^{-16}/h$ is smallest near $h \approx 4 \cdot 10^{-6}$, with an error of about $10^{-10}$. A run gives errors near $10^{-10}$ for $h$ from $10^{-5}$ to $10^{-7}$, a hundred times better than the best one-sided quotient.
:::

::: solution exr:der-even-odd
1. Differentiate $f(-x) = f(x)$ with the chain rule: $-f'(-x) = f'(x)$, so $f'$ is odd. For an odd $f$, $f(-x) = -f(x)$ gives $-f'(-x) = -f'(x)$, so $f'$ is even.
2. Differentiate $f(x + p) = f(x)$ with the chain rule: $f'(x + p) \cdot 1 = f'(x)$.
3. $f(x) = x + 1$ has the even derivative 1, and $f(-x) = 1 - x \ne -f(x)$.
:::

::: solution exr:der-tangent-pair
1. The tangent at $(t, t^2)$ is $y = 2tx - t^2$. It passes through $(1, -3)$ when $-3 = 2t - t^2$, that is $t^2 - 2t - 3 = (t - 3)(t + 1) = 0$. So $t = 3$ or $t = -1$, and the lines are $y = 6x - 9$ and $y = -2x - 1$.
2. At $(a, 1/a)$ with $a > 0$ the tangent is $y = 1/a - (x - a)/a^2 = 2/a - x/a^2$. It meets the $x$-axis at $x = 2a$ and the $y$-axis at $y = 2/a$. The triangle has the legs $2a$ and $2/a$, so its area is $\tfrac12 \cdot 2a \cdot 2/a = 2$.
:::

::: solution exr:der-inverse-practice
1. For $x < y$ we have $x^3 < y^3$ and $3x < 3y$, so $f(x) < f(y)$. Then $f(1) = 5$ and $f(0) = 1$, and $f'(x) = 3x^2 + 3$. So $g'(5) = 1/f'(1) = \tfrac16$ and $g'(1) = 1/f'(0) = \tfrac13$.
2. By @thm:inverse-derivative, $g'(y) = 1/f'(g(y))$. The chain rule and the quotient rule give $g''(b) = -f''(g(b))\,g'(b)/f'(g(b))^2 = -f''(a)/f'(a)^3$. Here $f''(x) = 6x$, so $g''(5) = -6/6^3 = -\tfrac1{36}$.
:::

::: hint exr:der-caratheodory
1. For $x \ne a$ the function $\varphi$ must be the difference quotient; put $\varphi(a) = f'(a)$. For the converse, the quotient equals $\varphi(x)$ for $x \ne a$.
2. $f(g(x)) - f(g(a)) = \psi(g(x))\big(g(x) - g(a)\big) = \psi(g(x))\,\varphi(x)\,(x - a)$. The factor $\psi(g(x))\varphi(x)$ is continuous at $a$ by @thm:composition-continuous and the rules for continuity, and its value at $a$ is $f'(b)g'(a)$. No division by $g(x) - g(a)$ occurs.
3. $f(x)g(x) - f(a)g(a) = \big(\varphi_f(x) g(x) + f(a) \varphi_g(x)\big)(x - a)$.
:::

::: hint exr:der-leibniz
1. In the step from $n$ to $n + 1$, differentiate each term $f^{(k)} g^{(n - k)}$ with the product rule and collect the terms with $f^{(k)} g^{(n + 1 - k)}$. Their coefficient is $\binom nk + \binom n{k-1}$.
2. Take $f(x) = x^2$ and $g(x) = 1/(1 - x)$ with $g^{(j)}(x) = j!/(1 - x)^{j + 1}$. Only the terms with $k \le 2$ remain, and their sum is $\dfrac{n!}{(1 - x)^{n + 1}}\big(x^2 + 2x(1 - x) + (1 - x)^2\big) = \dfrac{n!}{(1 - x)^{n + 1}}$.
:::

::: hint exr:der-symmetric
1. The symmetric quotient is the mean of the quotients with the steps $h$ and $-h$. For $|x|$ at 0 it is 0 for each $h$.
2. With $\lambda_n = (y_n - a)/(y_n - x_n) \in (0, 1)$, the quotient is $\lambda_n Q(y_n - a) + (1 - \lambda_n) Q(x_n - a)$, where $Q$ is the difference quotient at $a$. Subtract $f'(a) = \lambda_n f'(a) + (1 - \lambda_n) f'(a)$.
3. Take $y_n = 1/(2\pi n + \pi/2)$ and $x_n = 1/(2\pi n + 3\pi/2)$. Then $f(y_n) = y_n^2$ and $f(x_n) = -x_n^2$, and the quotient tends to $2/\pi$, while $f'(0) = 0$.
:::

::: hint exr:der-only-at-zero
1. $|f(0)| \le 0$ gives $f(0) = 0$, and $|f(h)/h| \le |h|$.
2. At 0 use part 1. At $a \ne 0$, rational numbers and irrational numbers that tend to $a$ give the values $a^2 \ne 0$ and 0, so $f$ is not continuous at $a$. Apply @thm:differentiable-continuous.
3. Take $x^2(x - 1)^2$ at the rational points and 0 at the irrational points.
:::

::: hint exr:der-double-root
1. Expand each power $x^j = \big((x - a) + a\big)^j$ with the binomial theorem, so that $p(x) = \sum_k c_k (x - a)^k$. Then $p(a) = c_0$ and $p'(a) = c_1$.
2. Apply part 1 to $p(x) - mx - c$. Its value at $a$ is 0 when the line passes through $(a, p(a))$, and its derivative at $a$ is 0 when $m = p'(a)$.
3. $x^4 - 2x^3 + 2x - 1 = (x - 1)^2 (x^2 - 1)$, so the tangent line at 1 is $y = -2x + 1$. For the second question, $x^4 - 2x^2 + 1 = (x^2 - 1)^2$, so $y = -1$ is tangent at $x = 1$ and at $x = -1$.
:::

::: hint exr:der-baire
For $x \in I$ the values $g_n(x)$ tend to $f'(x)$, since $1/n$ is a step $h \to 0$. Fix $\varepsilon > 0$ and a closed interval $K$ inside the given open interval. The sets $F_N = \{x \in K : |g_m(x) - g_n(x)| \le \varepsilon \text{ for all } m, n \ge N\}$ are closed, and their union is $K$. If no $F_N$ contained an interval, you could choose nested closed intervals $K_1 \supseteq K_2 \supseteq \dots$ with $K_N$ disjoint from $F_N$; their common point would lie in no $F_N$. So some $F_N$ contains an interval $J$, and on $J$ the inequality $|f' - g_N| \le \varepsilon$ holds. Since $g_N$ is continuous, the values of $f'$ on a smaller interval differ by at most $3\varepsilon$. Repeat with $\varepsilon = 1/k$ inside the interval of the previous step, and take the common point of the nested intervals.
:::
