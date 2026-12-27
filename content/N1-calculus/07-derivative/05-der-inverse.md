---
title: The derivative of an inverse function
---

The graph of an inverse function is the mirror image of the graph of the function in the line $y = x$. The mirror swaps the two coordinates, so it swaps the rise and the run of each secant. A secant with the slope $m \ne 0$ becomes a secant with the slope $1/m$, and the same holds for the tangents. @fig:der-inverse-derivative shows this for $x^2$ and $\sqrt x$.

::: figure fig:der-inverse-derivative {fig=n1-inverse-derivative width=0.7}
The graph of $f(x) = x^2$ on $[0, 2]$ and of its inverse $\sqrt x$ on $[0, 4]$, mirror images in the dotted line $y = x$. The tangent of $f$ at $(1.5, 2.25)$ has the slope 3. Its mirror image is the tangent of $\sqrt x$ at $(2.25, 1.5)$, with the slope $\tfrac13$.
:::

::: theorem thm:inverse-derivative (Derivative of an inverse function)
Let $f$ be continuous and strictly monotone on an open interval $I$, and let $g : f(I) \to I$ be its inverse. Let $f$ be differentiable at $a \in I$ with $f'(a) \ne 0$. Then $g$ is differentiable at $b = f(a)$, and
$$ g'(b) = \frac{1}{f'(a)} = \frac{1}{f'(g(b))} . $$
:::

::: proof
Let $f$ be increasing; for a decreasing $f$ the proof is the same. By @thm:continuous-inverse, $J = f(I)$ is an interval and $g$ is continuous on $J$. The interval $J$ has no largest element: if $f(x)$ were the largest, a point $x' > x$ of the open interval $I$ would give $f(x') > f(x)$. In the same way $J$ has no smallest element, so $J$ is an open interval, and $g$ is defined near $b$.

Let $Q(h) = \big(f(a + h) - f(a)\big)/h$ for $h \ne 0$ with $a + h \in I$, so that $Q(h) \to f'(a)$ as $h \to 0$. Let $(k_n)$ be a sequence with $k_n \ne 0$, $b + k_n \in J$ and $k_n \to 0$. Put $h_n = g(b + k_n) - a$. Then $h_n \ne 0$ because $g$ is injective and $g(b) = a$, and $h_n \to 0$ because $g$ is continuous at $b$. Also $f(a + h_n) = b + k_n$, so
$$ \frac{g(b + k_n) - g(b)}{k_n} = \frac{h_n}{f(a + h_n) - f(a)} = \frac{1}{Q(h_n)} . $$
By @thm:sequential-criterion, $Q(h_n) \to f'(a)$, and since $f'(a) \ne 0$, the limit rules give $1/Q(h_n) \to 1/f'(a)$. This holds for each such sequence $(k_n)$, so @thm:sequential-criterion gives $g'(b) = 1/f'(a)$.
:::

::: lean thm:inverse-derivative
:::

The condition $f'(a) \ne 0$ is needed. The function $x^3$ is continuous and strictly increasing on $\mathbb{R}$, with the derivative 0 at 0. Its inverse $\sqrt[3]{x}$ has a vertical tangent at 0 and no derivative there (@sec:der-continuity). In the mirror, a horizontal tangent becomes a vertical one.

::: example ex:der-roots (Roots)
Let $n \ge 2$. The function $f(x) = x^n$ is continuous and strictly increasing on the open interval $(0, \infty)$, and its inverse is $g(y) = \sqrt[n]{y}$ on $(0, \infty)$. At $a > 0$ we have $f'(a) = n a^{n - 1} > 0$. With $a = \sqrt[n]{b}$ the theorem gives
$$ \big(\sqrt[n]{b}\big)' = \frac{1}{n \big(\sqrt[n]{b}\big)^{n - 1}} = \frac1n \, b^{\frac1n - 1} \quad \text{for } b > 0 , $$
where $b^{1/n - 1} = \sqrt[n]{b} / b$. For $n = 2$ this is $1/(2\sqrt b)$, as in @ex:der-from-definition. For odd $n$ the same formula holds for $b < 0$, and at $b = 0$ there is no derivative.
:::

For $x > 0$ and integers $p$ and $q \ge 1$, put $x^{p/q} = \big(\sqrt[q]{x}\big)^p$. The rules for powers show that this number depends only on the fraction $p/q$ and not on the way we write it, so $x^r$ is defined for each rational $r$.

::: corollary cor:der-rational-power (Rational powers)
For each rational number $r$, the function $x^r$ is differentiable on $(0, \infty)$, with $(x^r)' = r x^{r - 1}$.
:::

::: proof
Write $r = p/q$ with integers $p$ and $q \ge 1$. For $p \ge 1$ the chain rule with $f(u) = u^p$ and $u = \sqrt[q]{x}$ gives
$$ (x^{p/q})' = p \big(\sqrt[q]{x}\big)^{p - 1} \cdot \frac1q \, x^{\frac1q - 1} = \frac pq \, x^{\frac{p - 1}{q} + \frac1q - 1} = \frac pq \, x^{\frac pq - 1} . $$
For $p = 0$ both sides are 0. For $p < 0$ the quotient rule applied to $1/x^{-r}$ gives $-(-r)x^{-r - 1}/x^{-2r} = r x^{r - 1}$.
:::

::: lean cor:der-rational-power
:::

So the power rule $(x^r)' = r x^{r - 1}$ holds for each rational $r$ on $(0, \infty)$. Chapter 16 defines $x^r$ for each real $r$ and proves the same rule.

::: example ex:der-inverse (Inverses without a formula)
1. The function $f(x) = x^3 + x$ is strictly increasing on $\mathbb{R}$, and its inverse $g$ has no simple formula. Still, $f(1) = 2$ and $f'(1) = 3 + 1 = 4$, so $g'(2) = \tfrac14$.
2. With $\exp$ from Chapter 16, which satisfies $\exp' = \exp$: its inverse $\ln$ has $\ln'(y) = 1/\exp(\ln y) = 1/y$ for $y > 0$.
3. With $\tan$ from Chapter 16, which satisfies $\tan' = 1 + \tan^2$ on $(-\pi/2, \pi/2)$: its inverse $\arctan$ has $\arctan'(y) = 1/(1 + y^2)$ for all $y$.
:::

::: pitfall pit:der-inverse-point
In $g'(b) = 1/f'(g(b))$ the derivative of $f$ is taken at the point $a = g(b)$, not at $b$. In @ex:der-inverse (1), $g'(2) = 1/f'(1) = \tfrac14$, and $1/f'(2) = \tfrac1{13}$ is wrong. The point $(2, 1)$ of the graph of $g$ is the mirror image of the point $(1, 2)$ of the graph of $f$.
:::

::: check chk:der-inverse
1. Let $f(x) = x^5 + 2x - 1$ and $g = f^{-1}$. Compute $g'(2)$.
2. Differentiate $x^{2/3}$ on $(0, \infty)$ and $\sqrt[3]{x^2 + 1}$ on $\mathbb{R}$.
3. Why does @thm:inverse-derivative not apply to $f(x) = x^2$ on $(-1, 1)$?
:::
