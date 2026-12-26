---
title: Integrals and derivatives of limits
---

The tents $g_n$ of @sec:fs-pointwise have integral 1 and tend to 0 at each point. Their norms are $\lVert g_n \rVert_{[0, 1]} = 2n$, so the convergence is far from uniform. Under uniform convergence the area between the graphs of $f_n$ and $f$ lies in a strip of height $2\lVert f_n - f \rVert$ over $[a, b]$, so it tends to 0. The theorem below makes this precise for continuous functions, the case of @thm:continuous-integrable.

::: theorem thm:uniform-limit-integral (Integrals of uniform limits)
Let $f_n$ be continuous on $[a, b]$, and let $f_n \to f$ uniformly on $[a, b]$. Then $f$ is continuous, and
$$ \left| \int_a^x f_n - \int_a^x f \right| \le (b - a)\, \lVert f_n - f \rVert_{[a, b]} \quad\text{for all } x \in [a, b] . $$ {#eq:fs-integral-bound}
In particular $\int_a^b f_n \to \int_a^b f$, and the functions $x \mapsto \int_a^x f_n$ converge uniformly on $[a, b]$ to $x \mapsto \int_a^x f$.
:::

::: proof
The limit $f$ is continuous by @thm:uniform-limit-continuous, so all the integrals exist by @thm:continuous-integrable. Put $\varepsilon_n = \lVert f_n - f \rVert_{[a, b]}$. Then $-\varepsilon_n \le f_n(t) - f(t) \le \varepsilon_n$ for $t \in [a, x]$. The integral is linear and keeps inequalities (@thm:integral-properties), so
$$ -(x - a)\varepsilon_n \le \int_a^x f_n - \int_a^x f \le (x - a)\varepsilon_n , $$
and $x - a \le b - a$ gives @eq:fs-integral-bound. The right side of @eq:fs-integral-bound does not depend on $x$ and tends to 0 by @prop:fs-uniform-norm.
:::

::: lean thm:uniform-limit-integral
:::

::: example ex:fs-integral-limits (Limits of integrals)
1. With $f_n(x) = \sqrt{x^2 + 1/n^2}$ of @ex:fs-uniform on $[0, 1]$, the theorem gives $\int_0^1 f_n \to \int_0^1 x \,dx = \tfrac12$, with an error at most $1/n$. We need no formula for $\int_0^1 f_n$.
2. The theorem gives a sufficient condition, not a necessary one. On $[0, 1]$, $\int_0^1 x^n\,dx = 1/(n + 1) \to 0 = \int_0^1 f$, where $f$ is the pointwise limit, although the convergence is not uniform.
:::

Derivatives need more. Uniform convergence of $f_n$ says that the graphs come close; it says nothing about their slopes. @fig:fs-uniform-not-derivative shows $f_n(x) = \sin(nx)/n$, with $\sin$ from Chapter 16. Since $|\sin| \le 1$, $\lVert f_n \rVert \le 1/n$, so $f_n \to 0$ uniformly on $\mathbb{R}$. But $f_n'(x) = \cos(nx)$, which has no limit at most points; at $x = 0$ it is 1 for every $n$, while the limit 0 has the derivative 0.

::: figure fig:fs-uniform-not-derivative {fig=n1-uniform-not-derivative width=1}
(a) $\sin(nx)/n$ on $[0, \pi]$ for $n = 4$ (dashed) and $n = 16$, inside the band between $-\tfrac14$ and $\tfrac14$. As $n$ grows, the waves get flatter, and $f_n \to 0$ uniformly. (b) The derivatives $\cos(nx)$ for the same $n$. They swing between $-1$ and $1$ for every $n$, and they do not tend to the derivative 0 of the limit.
:::

So the hypothesis must be on the derivatives. We state the theorem for functions with continuous derivatives (the class $C^1$ of @def:class-ck), where the fundamental theorem of calculus gives a short proof. @exr:fs-derivative-mvt removes the continuity of the derivatives.

::: theorem thm:uniform-limit-derivative (Derivatives of limits)
Let each $f_n$ have a continuous derivative on $[a, b]$, let $f_n' \to g$ uniformly on $[a, b]$, and let $(f_n(c))$ converge for some $c \in [a, b]$. Then $(f_n)$ converges uniformly on $[a, b]$ to a function $f$, and $f$ is differentiable on $[a, b]$ with $f' = g$.
:::

::: proof
Let $L = \lim f_n(c)$. By @thm:ftc-second, $f_n(x) = f_n(c) + \int_c^x f_n'$ for $x \in [a, b]$, where $\int_c^x = -\int_x^c$ for $x < c$. The limit $g$ is continuous by @thm:uniform-limit-continuous. Define
$$ f(x) = L + \int_c^x g . $$
For $x \in [a, b]$, by the bound of @thm:uniform-limit-integral on the interval between $c$ and $x$,
$$ |f_n(x) - f(x)| \le |f_n(c) - L| + \left| \int_c^x (f_n' - g) \right| \le |f_n(c) - L| + (b - a)\lVert f_n' - g \rVert_{[a, b]} . $$
The right side does not depend on $x$ and tends to 0, so $f_n \to f$ uniformly. Since $g$ is continuous, @thm:ftc-first gives $f'(x) = g(x)$ for $x \in [a, b]$.
:::

::: lean thm:uniform-limit-derivative
:::

::: example ex:fs-derivative-limit (A limit with a known derivative)
Let $f_n(x) = x + \dfrac{x^2}{2} + \dfrac{x^3}{3} + \cdots + \dfrac{x^n}{n}$ on $[-\tfrac12, \tfrac12]$. Then $f_n(0) = 0$, and $f_n'(x) = 1 + x + \cdots + x^{n-1}$. For $|x| \le \tfrac12$,
$$ \left| f_n'(x) - \frac{1}{1 - x} \right| = \frac{|x|^n}{1 - x} \le \frac{2^{-n}}{1/2} = 2^{1-n} , $$
so $f_n' \to 1/(1 - x)$ uniformly. By @thm:uniform-limit-derivative, $f_n$ converges uniformly to a function $f$ with $f(0) = 0$ and $f'(x) = 1/(1 - x)$. Chapter 16 identifies $f(x)$ as $-\ln(1 - x)$.
:::

::: pitfall pit:fs-smooth-to-corner
A uniform limit of differentiable functions need not be differentiable. The functions $\sqrt{x^2 + 1/n^2}$ of @ex:fs-uniform have derivatives at all points, and they converge uniformly to $|x|$, which has no derivative at 0. Their derivatives $x/\sqrt{x^2 + 1/n^2}$ tend to $-1$ for $x < 0$, to 0 at 0 and to 1 for $x > 0$, a limit with a jump, so they cannot converge uniformly. @thm:uniform-limit-derivative does not apply, and its conclusion fails.
:::

::: check chk:fs-integrals-derivatives
1. Show that $\dfrac{x}{1 + x^n} \to x$ uniformly on $[0, \tfrac12]$, and find $\lim_n \int_0^{1/2} \dfrac{x}{1 + x^n}\,dx$.
2. Let $f_n(x) = x^n/n$ on $[0, 1]$. Does $f_n$ converge uniformly? Do the derivatives $f_n'$ converge uniformly?
3. In the proof of @thm:uniform-limit-derivative, where do we use that $(f_n(c))$ converges? Give an example that shows that this hypothesis is needed.
:::
