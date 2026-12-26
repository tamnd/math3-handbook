---
title: Little o and the Peano remainder
---

Near $a$ the powers $(x - a)^n$ become small faster as $n$ grows, as @fig:tay-little-o shows. A short notation compares the size of a function with these powers. It lets us state Taylor's theorem under a weaker hypothesis, and it makes computations with Taylor polynomials short.

::: figure fig:tay-little-o {fig=n1-little-o width=0.9}
(a) The powers $h$, $h^2$ and $h^3$ on $[-1, 1]$. (b) The same powers on $[-0.1, 0.1]$. On the small interval $h^2$ and $h^3$ are almost 0 compared with $h$: they are little o of $h$.
:::

::: definition def:little-o-at-point (Little o and big O at a point)
Let $f$ and $g$ be defined on a set $D$, and let $a$ be a point such that each interval $(a - r, a + r)$ with $r > 0$ contains a point of $D$ other than $a$, as in @def:function-limit. We say that $f$ is **little o** of $g$ as $x \to a$, and write $f(x) = o(g(x))$, when for each $\varepsilon > 0$ there is a $\delta > 0$ with
$$ |f(x)| \le \varepsilon\, |g(x)| \quad \text{for all } x \in D \text{ with } 0 < |x - a| < \delta . $$
We say that $f$ is **big O** of $g$ as $x \to a$, and write $f(x) = O(g(x))$, when there are $C > 0$ and $\delta > 0$ with $|f(x)| \le C |g(x)|$ for all $x \in D$ with $0 < |x - a| < \delta$.
:::

::: lean def:little-o-at-point
:::

If $g(x) \ne 0$ for $x \ne a$ near $a$, then $f(x) = o(g(x))$ means that $f(x)/g(x) \to 0$ as $x \to a$, and $f(x) = O(g(x))$ means that $f/g$ is bounded near $a$. The function $o(g(x))$ is not one fixed function. The sign $=$ here is a short way to say "is of the kind". We write $f(x) = h(x) + o(g(x))$ when $f(x) - h(x) = o(g(x))$. In this notation, $f$ is differentiable at $a$ if and only if $f(x) = f(a) + f'(a)(x - a) + o(x - a)$, by @prop:linear-approximation.

::: proposition prop:tay-o-rules (Rules for little o)
Let $m$ and $n$ be natural numbers, and let all statements be for $x \to a$.

1. If $f(x) = o\big((x - a)^n\big)$ and $g(x) = o\big((x - a)^n\big)$, then $f(x) + g(x) = o\big((x - a)^n\big)$.
2. If $f(x) = o\big((x - a)^n\big)$ and $g(x) = O\big((x - a)^m\big)$, then $f(x)\, g(x) = o\big((x - a)^{m+n}\big)$.
3. If $m > n$, then $(x - a)^m = o\big((x - a)^n\big)$, and $f(x) = o\big((x - a)^m\big)$ implies $f(x) = o\big((x - a)^n\big)$.
:::

::: proof
1. Given $\varepsilon > 0$, take $\delta$ for $\varepsilon/2$ for both $f$ and $g$, and the smaller of the two. Then $|f + g| \le \varepsilon |x - a|^n$.
2. Let $|g(x)| \le C |x - a|^m$ for $0 < |x - a| < \delta_1$. Given $\varepsilon > 0$, take $\delta_2$ with $|f(x)| \le (\varepsilon/C) |x - a|^n$. For $|x - a|$ less than both, $|f g| \le \varepsilon |x - a|^{m+n}$.
3. We have $|x - a|^m = |x - a|^{m-n} |x - a|^n \le \varepsilon |x - a|^n$ when $|x - a| < \min(1, \varepsilon)$, since $m - n \ge 1$. The second part follows, since $|x - a|^m \le |x - a|^n$ for $|x - a| < 1$.
:::

::: lean prop:tay-o-rules
:::

For each $n$ the Lagrange form gives $R_n(x) = O\big((x - a)^{n+1}\big)$ when $f^{(n+1)}$ is bounded near $a$, and so $R_n(x) = o\big((x - a)^n\big)$. The next theorem gets the same conclusion from only $n$ derivatives, and the last one only at the point $a$.

::: theorem thm:taylor-peano (Taylor's theorem with the Peano remainder)
Let $n \ge 1$, let $f$ be $n - 1$ times differentiable on an open interval $I$ that contains $a$, and let $f^{(n)}(a)$ exist. Then
$$ f(x) = T_n(x) + o\big((x - a)^n\big) \quad \text{as } x \to a . $$ {#eq:tay-peano}
:::

::: proof
We use induction on $n$. For $n = 1$ the statement is $f(x) - f(a) - f'(a)(x - a) = o(x - a)$, which is the definition of $f'(a)$.

Let $n \ge 2$, and let the theorem hold for $n - 1$ and all functions. Then $f$ is differentiable on $I$, the function $f'$ is $n - 2$ times differentiable on $I$, and $(f')^{(n-1)}(a) = f^{(n)}(a)$ exists. Differentiate @eq:tay-polynomial term by term: the derivative of $T_n$ of $f$ is $T_{n-1}$ of $f'$. So $R_n' = f' - T_{n-1} f'$ is the remainder of order $n - 1$ of $f'$, and the theorem for $n - 1$ gives $R_n'(t) = o\big((t - a)^{n-1}\big)$.

Let $\varepsilon > 0$. Take $\delta > 0$ with $|R_n'(t)| \le \varepsilon |t - a|^{n-1}$ for $0 < |t - a| < \delta$. Let $0 < |x - a| < \delta$. Since $R_n(a) = 0$, @thm:mean-value gives a $\xi$ strictly between $a$ and $x$ with $R_n(x) = R_n'(\xi)(x - a)$. Then
$$ |R_n(x)| \le \varepsilon |\xi - a|^{n-1} |x - a| \le \varepsilon |x - a|^n . $$
So $R_n(x) = o\big((x - a)^n\big)$.
:::

::: lean thm:taylor-peano
:::

The Peano form gives no bound for a given $x$. It only says how fast $R_n(x)$ tends to 0 as $x \to a$. In return it needs less: for $n = 2$ the function $f'$ need only be differentiable at $a$.

A polynomial that approximates $f$ to the order $o\big((x - a)^n\big)$ is the Taylor polynomial. This lets us find Taylor polynomials without derivatives.

::: proposition prop:taylor-uniqueness (Uniqueness of the Taylor polynomial)
Let $p$ and $q$ be polynomials of degree at most $n$ with $p(x) - q(x) = o\big((x - a)^n\big)$ as $x \to a$. Then $p = q$. In particular, if $f$ satisfies the hypotheses of @thm:taylor-peano and $f(x) = p(x) + o\big((x - a)^n\big)$, then $p = T_n$.
:::

::: proof
Write $p(x) - q(x) = \sum_{k=0}^{n} c_k (x - a)^k$, and assume that some $c_k \ne 0$. Let $m$ be the smallest $k$ with $c_k \ne 0$. Then
$$ \frac{p(x) - q(x)}{(x - a)^m} = c_m + c_{m+1}(x - a) + \dots + c_n (x - a)^{n-m} \to c_m \ne 0 $$
as $x \to a$. But the left side is $(x - a)^{n-m} \big(p(x) - q(x)\big)/(x - a)^n$, which tends to 0. This is a contradiction, so $p = q$. For the second statement, $p - T_n = (f - T_n) - (f - p) = o\big((x - a)^n\big)$ by @thm:taylor-peano and @prop:tay-o-rules.
:::

::: lean prop:taylor-uniqueness
:::

::: example ex:tay-uniqueness (Taylor polynomials without derivatives)
1. Put $u = -x^2$ in $1/(1 - u) = 1 + u + \dots + u^m + u^{m+1}/(1 - u)$. Then
$$ \frac{1}{1 + x^2} = 1 - x^2 + x^4 - \dots + (-1)^m x^{2m} + (-1)^{m+1} \frac{x^{2m+2}}{1 + x^2} . $$
The last term is $o(x^{2m+1})$. By @prop:taylor-uniqueness the sum is $T_{2m+1}$ at 0, and so $f^{(2m)}(0) = (-1)^m (2m)!$ and $f^{(2m+1)}(0) = 0$. A direct computation of these derivatives is long.
2. By @ex:tay-polynomials and @thm:taylor-peano, $\sqrt{1 + x} = 1 + \tfrac12 x - \tfrac18 x^2 + o(x^2)$ and $1/(1 - x) = 1 + x + x^2 + o(x^2)$. Multiply, and put all terms of degree 3 and 4 into $o(x^2)$ by @prop:tay-o-rules:
$$ \frac{\sqrt{1 + x}}{1 - x} = 1 + \frac32 x + \frac{11}{8} x^2 + o(x^2) . $$
So this is $T_2$ of the quotient at 0.
:::

::: example ex:tay-limit (Limits from Taylor polynomials)
By @ex:tay-uniqueness, $\sqrt{1 + x} - 1 - x/2 = -\tfrac18 x^2 + o(x^2)$. So
$$ \lim_{x \to 0} \frac{\sqrt{1 + x} - 1 - x/2}{x^2} = \lim_{x \to 0} \Big( -\frac18 + \frac{o(x^2)}{x^2} \Big) = -\frac18 . $$
@ex:mvt-lhopital found this limit with L'Hôpital's rule in two steps. The Taylor polynomial shows at once which term decides the limit.
:::

::: check chk:tay-little-o
1. Is $x^2 \sin(1/x)$ equal to $o(x)$ as $x \to 0$? Is it $O(x^2)$?
2. Find $T_2$ of $(1 + x)^2 / (1 - x)$ at 0 with @prop:taylor-uniqueness.
3. Find $\lim_{x \to 0} \big(1/(1 - x) - 1 - x\big)/x^2$.
:::
