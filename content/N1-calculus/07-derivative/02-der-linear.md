---
title: The best linear approximation
---

Near $a$, the graph of a differentiable function is close to its tangent line. To say how close, write the value of $f$ at $a + h$ as the value of the tangent line plus an error:
$$ f(a + h) = f(a) + f'(a) h + E(h) . $$
For $f(x) = x^2$ the error is $E(h) = (a + h)^2 - a^2 - 2ah = h^2$. The error is not only small when $h$ is small; it is small compared with $h$, because $E(h)/h = h$ tends to 0. This is the property that characterizes the derivative.

::: proposition prop:linear-approximation (Linear approximation)
Let $f$ be defined on an open interval that contains $a$, and let $L$ be a number. Then $f$ is differentiable at $a$ with $f'(a) = L$ if and only if there is a function $\varepsilon$, defined for the $h$ with $a + h$ in the interval, such that
$$ f(a + h) = f(a) + L h + h \, \varepsilon(h) , \qquad \varepsilon(0) = 0 , \qquad \lim_{h \to 0} \varepsilon(h) = 0 . $$ {#eq:der-linear-approximation}
:::

::: proof
Let $f'(a) = L$. For $h \ne 0$ put $\varepsilon(h) = \big(f(a + h) - f(a)\big)/h - L$, and put $\varepsilon(0) = 0$. Then @eq:der-linear-approximation holds for $h \ne 0$ by the definition of $\varepsilon$, and for $h = 0$ both sides are $f(a)$. By @def:derivative, $\varepsilon(h) \to L - L = 0$. Conversely, let $\varepsilon$ be as in @eq:der-linear-approximation. For $h \ne 0$ we divide by $h$ and get
$$ \frac{f(a + h) - f(a)}{h} = L + \varepsilon(h) , $$
which tends to $L$. So $f'(a) = L$.
:::

::: lean prop:linear-approximation
:::

The conditions $\varepsilon(0) = 0$ and $\varepsilon(h) \to 0$ say together that $\varepsilon$ is continuous at 0 with the value 0. The proof of the chain rule in @sec:der-rules uses $\varepsilon$ in this form. The error term $h\,\varepsilon(h)$ is small compared with $h$; Chapter 9 writes it as $o(h)$, read "little o of $h$".

The proposition explains why the tangent line is the **linear approximation** of $f$ at $a$, and why it is the best one. A line through $(a, f(a))$ with a slope $M$ has the error $f(a + h) - f(a) - Mh = (L - M)h + h\,\varepsilon(h)$. Divided by $h$, this tends to $L - M$. So the tangent line is the only line through $(a, f(a))$ whose error is small compared with $h$. Each other line has an error of the size of $|L - M|\,|h|$ for small $h$. @fig:der-linear-approximation shows the error for the square root.

::: figure fig:der-linear-approximation {fig=n1-linear-approximation width=0.8}
The graph of $\sqrt x$ and its tangent line at $a = 4$, with the slope $\tfrac14$. At $x = 4 + h$ the tangent line rises by $h/4$, and the graph lies below it by the error $|E(h)|$, shaded. For small $h$ the error is about $h^2/64$, so it shrinks much faster than $h$.
:::

::: example ex:der-estimates (Estimates from the tangent line)
1. For $\sqrt x$ at $a = 4$, the derivative is $1/(2\sqrt 4) = \tfrac14$ by @ex:der-from-definition. So $\sqrt{4 + h} \approx 2 + h/4$. For $h = 0.1$ this gives $\sqrt{4.1} \approx 2.025$, while $\sqrt{4.1} = 2.0248457\dots$; the error is about $0.00015$. To bound it, note that $(2 + h/4)^2 = 4 + h + h^2/16$, so for $h > 0$
$$ 0 < 2 + \frac h4 - \sqrt{4 + h} = \frac{h^2/16}{2 + h/4 + \sqrt{4 + h}} < \frac{h^2}{64} . $$
2. For $(1 + h)^n$ at $h = 0$ the derivative of $x^n$ at 1 is $n$, by @prop:power-rule. So $(1 + h)^n \approx 1 + nh$. For $1.001^{10}$ this gives $1.01$, while $1.001^{10} = 1.0100451\dots$.
3. For $1/x$ at $a = 1$, the derivative is $-1$, so $1/(1 + h) \approx 1 - h$. The error is $1/(1 + h) - (1 - h) = h^2/(1 + h)$, small compared with $h$.
:::

The approximation is good near $a$ and can be poor far from it. The tangent of $\sqrt x$ at 4 gives $\sqrt 9 \approx 2 + 5/4 = 3.25$, with an error of $0.25$. Chapter 9 adds terms in $h^2$, $h^3$ and higher powers and proves bounds for the error at a given distance from $a$.

The form @eq:der-linear-approximation is the one that later volumes extend. For a function of two variables a single slope is not enough; the derivative at a point becomes a linear map, and $Lh$ becomes this map applied to a vector $h$. The quotient of @def:derivative has no meaning there, because we cannot divide by a vector, but the condition "the error is small compared with $h$" still has one.

A second form of the derivative avoids the error term. If $f$ is differentiable at $a$, put $\varphi(x) = \big(f(x) - f(a)\big)/(x - a)$ for $x \ne a$ and $\varphi(a) = f'(a)$. Then
$$ f(x) - f(a) = \varphi(x)(x - a) \quad \text{for all } x , $$
and $\varphi$ is continuous at $a$. Conversely, if such a $\varphi$ is continuous at $a$, then $f$ is differentiable at $a$ with $f'(a) = \varphi(a)$. This is the form of Carathéodory, and @exr:der-caratheodory proves the chain rule with it.

::: check chk:der-linear
1. Estimate $1/1.02$ with the tangent line of $1/x$ at 1, and bound the error.
2. For $f(x) = x^2$ at $a = 1$, find $\varepsilon(h)$ in @eq:der-linear-approximation.
3. Show that no number $L$ and no function $\varepsilon$ as in @eq:der-linear-approximation exist for $f(x) = |x|$ at 0.
:::
