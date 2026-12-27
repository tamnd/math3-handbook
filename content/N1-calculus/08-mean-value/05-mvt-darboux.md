---
title: Derivatives cannot jump
---

A derivative need not be continuous. For $k(x) = x^2 \sin(1/x)$ with $k(0) = 0$, Chapter 7 found $k'(0) = 0$, and @exr:der-x2-sin shows that $k'$ has no limit at 0. But a derivative still has the intermediate value property of continuous functions. Darboux proved this in 1875 [@darboux1875].

::: proposition prop:darboux (Darboux's theorem)
Let $f$ be differentiable on $[a, b]$, with one-sided derivatives at $a$ and $b$, and let $k$ be a number strictly between $f'(a)$ and $f'(b)$. Then there is a $c \in (a, b)$ with $f'(c) = k$.
:::

::: proof
Let $f'(a) < k < f'(b)$; the other case follows for $-f$ and $-k$. Let $g(x) = f(x) - kx$. Then $g$ is continuous on $[a, b]$, with $g'(a) = f'(a) - k < 0$ and $g'(b) = f'(b) - k > 0$. By @thm:extreme-value, $g$ has a minimum on $[a, b]$ at some point $c$. The minimum is not at $a$. Indeed, the quotient $\big(g(a + h) - g(a)\big)/h$ tends to $g'(a) < 0$ as $h \to 0^+$, so it is negative for all small $h > 0$, and then $g(a + h) < g(a)$. In the same way, the quotient $\big(g(b - h) - g(b)\big)/(-h)$ tends to $g'(b) > 0$, so $g(b - h) < g(b)$ for all small $h > 0$, and the minimum is not at $b$. So $c \in (a, b)$, and by @thm:fermat-extremum $g'(c) = 0$, that is $f'(c) = k$.
:::

::: lean prop:darboux
:::

The proof does not use the continuity of $f'$, which may fail. It uses only the extreme value theorem for $g$, which is continuous by @thm:differentiable-continuous. The intermediate value theorem for continuous functions has a proof by bisection; this proof is different.

A second fact about derivatives comes from the mean value theorem. It is a test for the derivative at a single point, and it is often easier than the quotient.

::: proposition prop:mvt-derivative-limit (The limit of the derivative)
Let $f$ be continuous on $[c, c + \delta)$ and differentiable on $(c, c + \delta)$. If $f'(x) \to L$ as $x \to c^+$, then the right derivative $f'_+(c)$ exists and equals $L$. The same holds from the left.
:::

::: proof
For $0 < h < \delta$, @thm:mean-value on $[c, c + h]$ gives a point $\xi_h \in (c, c + h)$ with
$$ \frac{f(c + h) - f(c)}{h} = f'(\xi_h) . $$
Let $\varepsilon > 0$, and take $\eta \in (0, \delta)$ with $|f'(x) - L| < \varepsilon$ for $c < x < c + \eta$. For $0 < h < \eta$ the point $\xi_h$ lies in $(c, c + \eta)$, so the quotient differs from $L$ by less than $\varepsilon$. So the quotient tends to $L$ as $h \to 0^+$.
:::

::: lean prop:mvt-derivative-limit
:::

For example, let $f(x) = x^2$ for $x \le 1$ and $f(x) = 2x - 1$ for $x > 1$. This $f$ is continuous at 1, and $f'(x)$ tends to 2 from both sides. So $f'(1) = 2$, with no quotient to compute. The two propositions together give the kind of discontinuity that a derivative can have.

::: corollary cor:mvt-no-jump (Derivatives have no jumps)
Let $f$ be differentiable on an open interval $I$, and let $c \in I$. If $f'$ has a limit $L$ from the right at $c$, then $L = f'(c)$, and the same holds from the left. So $f'$ has no jump and no removable discontinuity in $I$.
:::

::: proof
By @prop:mvt-derivative-limit the right derivative of $f$ at $c$ is $L$. Since $f$ is differentiable at $c$, its right derivative is $f'(c)$. So $L = f'(c)$.
:::

::: lean cor:mvt-no-jump
:::

So the step function $H$ of Chapter 5 is not the derivative of any function on $\mathbb{R}$: it has a jump at 0. The only discontinuities of a derivative are those where a one-sided limit does not exist, as for $k'$ at 0. For $k$, Chapter 16 gives $k'(x) = 2x \sin(1/x) - \cos(1/x)$ for $x \ne 0$, which oscillates between values near $-1$ and $1$ as $x \to 0$. By Darboux's theorem, $k'$ takes each value between $-1$ and $1$ in each interval $(0, \delta)$.

::: check chk:mvt-darboux
1. Is there a function $f$ on $\mathbb{R}$ with $f'(x) = 0$ for $x < 0$ and $f'(x) = 1$ for $x \ge 0$?
2. Let $f(x) = |x|^3$. Use @prop:mvt-derivative-limit to find $f'(0)$.
3. Let $f$ be differentiable on $\mathbb{R}$ with $f'(0) = -1$ and $f'(2) = 3$. Prove that $f'(c) = 0$ for some $c \in (0, 2)$.
:::
