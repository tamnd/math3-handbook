---
title: Higher derivatives
---

The derivative $f'$ of a differentiable function is a new function, and it can have a derivative of its own. For the falling stone, $s(t) = 5t^2$ gives the speed $s'(t) = 10t$, and the derivative of the speed is the acceleration $10$, in metres per second per second.

::: definition def:higher-derivative (Higher derivatives)
Let $f$ be differentiable on an open interval $I$. If $f'$ is differentiable at $a \in I$, its derivative there is the **second derivative** $f''(a) = (f')'(a)$. In the same way, the derivative of order $n$ is $f^{(n)} = \big(f^{(n - 1)}\big)'$, with $f^{(0)} = f$, $f^{(1)} = f'$ and $f^{(2)} = f''$. We say that $f$ is $n$ times differentiable on $I$ when $f^{(n)}$ exists at each point of $I$. These are the **higher derivatives** of $f$.
:::

::: lean def:higher-derivative
:::

Leibniz wrote $\frac{d^2 f}{dx^2}$ for $f''$ and $\frac{d^n f}{dx^n}$ for $f^{(n)}$. The brackets in $f^{(n)}$ separate the order of a derivative from a power: $f^{(2)}(x) = f''(x)$, while $f^2(x)$ often means $f(x)^2$.

::: example ex:der-higher (Higher derivatives)
1. For $p(x) = x^3 - 2x$: $p' = 3x^2 - 2$, $p'' = 6x$, $p''' = 6$, and $p^{(n)} = 0$ for $n \ge 4$. In general, a polynomial of degree $m$ has $p^{(m)}$ constant, equal to $m!$ times the leading coefficient, and $p^{(n)} = 0$ for $n > m$.
2. For $f(x) = 1/x$ on $(0, \infty)$: $f' = -x^{-2}$, $f'' = 2x^{-3}$, $f''' = -6x^{-4}$, and by induction
$$ f^{(n)}(x) = \frac{(-1)^n \, n!}{x^{n + 1}} . $$
The step of the induction is $\big((-1)^n n! \, x^{-n - 1}\big)' = (-1)^n n! \, (-n - 1) x^{-n - 2} = (-1)^{n + 1} (n + 1)! \, x^{-n - 2}$. Here we used $(x^{-m})' = -m x^{-m - 1}$ for $m \ge 1$, which the quotient rule gives: $(1/x^m)' = -m x^{m - 1}/x^{2m}$.
3. For $f(x) = x^k$ with an integer $k \ge 1$ and $n \le k$: $f^{(n)}(x) = k(k - 1)\cdots(k - n + 1) \, x^{k - n}$. At $x = 0$ this is 0 for $n < k$, and $f^{(k)}(0) = k!$.
:::

A function can be differentiable on an interval while its derivative is not continuous. @exr:der-x2-sin shows this for $x^2 \sin(1/x)$. So the existence of $f'$ and its continuity are two different conditions, and the next definition counts both.

::: definition def:class-ck (The classes $C^k$)
Let $I$ be an open interval and $k \ge 0$ an integer. A function $f$ on $I$ is of class $C^k$ on $I$ when $f$ is $k$ times differentiable on $I$ and $f^{(k)}$ is continuous on $I$. The class $C^0$ consists of the continuous functions. A function of class $C^1$ is **continuously differentiable**. A function that is of class $C^k$ for each $k$ is of class $C^\infty$, or **smooth**.
:::

::: lean def:class-ck
:::

If $f$ is of class $C^{k+1}$, then $f^{(k)}$ is differentiable and hence continuous by @thm:differentiable-continuous, so $f$ is of class $C^k$. By the same theorem each $f^{(j)}$ with $j < k$ is continuous. So the classes form a ladder
$$ C^\infty \subseteq \dots \subseteq C^2 \subseteq C^1 \subseteq C^0 . $$
Polynomials are smooth on $\mathbb{R}$, since each derivative is again a polynomial. Rational functions are smooth where the denominator is not 0, by the quotient rule and induction. Chapter 16 shows that $\exp$, $\sin$ and $\cos$ are smooth on $\mathbb{R}$.

Each step of the ladder is a real step: for each $k$ there is a function of class $C^k$ that is not of class $C^{k+1}$. The functions $x^k |x|$ give such examples.

::: example ex:der-ck-ladder (One more derivative at each step)
1. $f(x) = x|x|$ is $x^2$ for $x \ge 0$ and $-x^2$ for $x < 0$. So $f'(x) = 2x$ for $x > 0$ and $f'(x) = -2x$ for $x < 0$. At 0 the quotient is $h|h|/h = |h|$, which tends to 0, so $f'(0) = 0$. Together, $f'(x) = 2|x|$ on $\mathbb{R}$. This is continuous, so $f$ is of class $C^1$. But $2|x|$ has no derivative at 0, so $f$ is not twice differentiable, and it is not of class $C^2$.
2. $f(x) = x^2 |x| = |x|^3$. In the same way $f'(x) = 3x|x|$ on $\mathbb{R}$; at 0 the quotient is $h|h|$, with the limit 0. By the first case, $f'' = 6|x|$, which is continuous but has no derivative at 0. So $f$ is of class $C^2$ and not of class $C^3$.
3. By induction, $x^k |x|$ is of class $C^k$ and not of class $C^{k+1}$ on $\mathbb{R}$.
:::

@fig:der-ck-ladder draws the second case. The corner of $|x|$ is still there in $|x|^3$, but two derivatives down. Each derivative makes the graph rougher by one step, until the corner appears.

::: figure fig:der-ck-ladder {fig=n1-ck-ladder width=1}
The function $|x|^3$ and its derivatives. (a) $|x|^3$, which looks smooth at 0. (b) Its derivative $3x|x|$, still with a tangent at 0. (c) Its second derivative $6|x|$, with a corner at 0. So $|x|^3$ is of class $C^2$ but has no third derivative at 0.
:::

The product rule extends to higher derivatives. If $f$ and $g$ are twice differentiable, then
$$ (fg)'' = (f'g + fg')' = f''g + 2f'g' + fg'' . $$
The coefficients $1, 2, 1$ are those of $(x + y)^2$, and @exr:der-leibniz proves the rule of Leibniz for $(fg)^{(n)}$ with the binomial coefficients.

::: pitfall pit:der-ck-check-point
To decide whether a piecewise function is of class $C^k$, check the point where the pieces meet with the quotient, at each order. For $f(x) = x^2$ for $x \le 0$ and $f(x) = x^3$ for $x > 0$, the two pieces have the derivatives $2x$ and $3x^2$, both 0 at 0, and the quotient at 0 tends to 0 from both sides. So $f'$ exists and is continuous, and $f$ is of class $C^1$. The second derivatives $2$ and $6x$ have the limits 2 and 0 at 0, and $f''(0)$ does not exist: the quotient $f'(h)/h$ is $2$ for $h < 0$ and $3h$ for $h > 0$.
:::

::: check chk:der-higher
1. Compute $f^{(n)}(x)$ for $f(x) = 1/(1 - x)$ on $(-\infty, 1)$.
2. Is $f(x) = x^3$ for $x \ge 0$ and $f(x) = 0$ for $x < 0$ of class $C^2$? Of class $C^3$?
3. Show that $(fg)''' = f'''g + 3f''g' + 3f'g'' + fg'''$ for three times differentiable $f$ and $g$.
:::
