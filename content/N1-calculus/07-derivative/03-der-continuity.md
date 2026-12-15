---
title: Differentiable functions are continuous
---

A jump in the graph of $f$ at $a$ makes the difference quotient large. For the step function $H$ of Chapter 5, with $H(x) = 0$ for $x < 0$ and $H(x) = 1$ for $x \ge 0$, the quotient at 0 is $\big(H(h) - H(0)\big)/h = -1/h$ for $h < 0$. It is not bounded near 0, so $H$ has no derivative at 0. The theorem below says that this is the general case.

::: theorem thm:differentiable-continuous (Differentiable functions are continuous)
If $f$ is differentiable at $a$, then $f$ is continuous at $a$.
:::

::: proof
For $h \ne 0$ near 0,
$$ f(a + h) - f(a) = \frac{f(a + h) - f(a)}{h} \cdot h . $$
As $h \to 0$ the first factor tends to $f'(a)$ and the second tends to 0. By @prop:cont-limit-algebra the product tends to $f'(a) \cdot 0 = 0$. So $\lim_{h \to 0} f(a + h) = f(a)$, which is the continuity of $f$ at $a$.
:::

::: lean thm:differentiable-continuous
:::

The converse is false. A continuous function can fail to have a derivative in three ways, and @fig:der-corner shows two of them.

::: figure fig:der-corner {fig=n1-corner width=1}
Two continuous functions with no derivative at 0. (a) $|x|$: the secants from the right all have the slope 1, those from the left the slope $-1$, and no single line is the tangent. (b) $\sqrt[3]{x}$: the secants through the origin become steeper and steeper, and the graph has a vertical tangent, which is no line $y = mx + c$.
:::

**A corner.** For $f(x) = |x|$ at 0 the quotient is $|h|/h$, which is $1$ for $h > 0$ and $-1$ for $h < 0$. The one-sided limits exist and differ, so the limit does not exist (@prop:cont-two-sides). The right derivative $f'_+(0) = 1$ and the left derivative $f'_-(0) = -1$ are the slopes of the two halves of the graph. In general, $f$ is differentiable at an inner point $a$ if and only if both one-sided derivatives exist and are equal, again by @prop:cont-two-sides.

**A vertical tangent.** For $f(x) = \sqrt[3]{x}$ at 0 the quotient is $\sqrt[3]{h}/h = 1/\sqrt[3]{h^2}$, which tends to $\infty$ as $h \to 0$. The secants approach the vertical axis. We say that the graph has a vertical tangent at 0, but $f$ is not differentiable there: the derivative is a real number, and $\infty$ is not one. The same holds for $\sqrt x$ at 0 from the right.

**An oscillation.** For $g(x) = x \sin(1/x)$ with $g(0) = 0$ (Chapter 16 defines $\sin$; we use only $|\sin t| \le 1$ and the values of @ex:cont-sequential-no-limit), the quotient at 0 is
$$ \frac{g(h) - g(0)}{h} = \sin\frac 1h , $$
which has no limit as $h \to 0$ (@ex:cont-sequential-no-limit). So $g$ is continuous at 0 (@ex:cont-x-sin) but not differentiable there. One more factor $x$ changes this. For $k(x) = x^2 \sin(1/x)$ with $k(0) = 0$, the quotient at 0 is $h \sin(1/h)$, and $|h \sin(1/h)| \le |h|$. By @prop:cont-squeeze it tends to 0, so $k'(0) = 0$. @exr:der-x2-sin shows that $k'$ exists at each point but is not continuous at 0.

These failures are at single points. In 1872 Weierstrass gave a continuous function on $\mathbb{R}$ that has a derivative at no point at all [@oconnor1998w]. Its graph has corners at all scales. Chapter 14 builds such a function as the sum of a series of continuous functions.

::: pitfall pit:der-formula-at-point
A formula for $f'(x)$ at the points $x \ne a$ says nothing about $f'(a)$. Let $f(x) = x^2$ for $x \ne 0$ and $f(0) = 1$. For $x \ne 0$ the function agrees with $x^2$ near $x$, so $f'(x) = 2x$, and $2x \to 0$ as $x \to 0$. But $f$ is not continuous at 0, so by @thm:differentiable-continuous it has no derivative there. At a special point, go back to the quotient of @def:derivative.
:::

::: check chk:der-continuity
1. Find the one-sided derivatives of $f(x) = |x^2 - 4|$ at 2. Is $f$ differentiable at 2?
2. Let $f(x) = x^2$ for $x \le 1$ and $f(x) = 2x - 1$ for $x > 1$. Is $f$ differentiable at 1?
3. Is $x|x|$ differentiable at 0? Use the quotient.
:::
