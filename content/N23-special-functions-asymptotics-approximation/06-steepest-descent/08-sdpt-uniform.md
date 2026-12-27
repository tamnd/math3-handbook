---
title: Uniform expansions
---

## A saddle point near an end point

Let $a \ge 0$ and $I(a, x) = \int_a^\infty g(t) \, e^{-xt^2} \, dt$. For $a > 0$ the minimum of $t^2$ is at the end point $a$, and there $\varphi' = 2a \ne 0$. So @thm:sdpt-laplace with $\mu = \alpha = 1$ gives
$$ I(a, x) \sim \frac{g(a)}{2ax} \, e^{-xa^2} \qquad (x \to \infty , \ a > 0 \text{ fixed}) . $$ {#eq:sdpt-simple}
For $a = 0$ the same theorem with $\mu = 2$ gives $I(0, x) \sim \frac{g(0)}2 \sqrt{\frac\pi x}$. The two formulas do not fit together. If $a \to 0$ with $x$ fixed, then @eq:sdpt-simple tends to infinity, and the integral does not. How large must $x$ be for a given $a$? We need $a\sqrt x$ large, and no single $x$ is enough for all $a$.

An expansion with a parameter $a$ is a **uniform asymptotic expansion** for $a$ in a set if the constants in its error terms do not depend on $a$. To get one we have to use a function that can describe the change from one form to the other. Here this is $\operatorname{erfc}$ (@def:gmfn-erf).

::: theorem thm:sdpt-uniform-erfc (A saddle point near an end point) {lean="none: Mathlib has no name for the error function"}
Let $g \colon [0, \infty) \to \mathbb{C}$ be twice continuously differentiable with $|g''| \le M$. Then for all $x > 0$ and all $a \ge 0$
$$ \int_a^\infty g(t) \, e^{-xt^2} \, dt = \frac{g(0)}2 \sqrt{\frac\pi x} \, \operatorname{erfc}(a \sqrt x) + \frac{g(a) - g(0)}{2ax} \, e^{-xa^2} + E , $$ {#eq:sdpt-uniform-erfc}
$$ |E| \le \frac{\sqrt\pi \, M}{8} \, x^{-3/2} \, e^{-xa^2} . $$
For $a = 0$ the quotient $\frac{g(a) - g(0)}a$ is $g'(0)$.
:::

::: proof
For $t \ge 0$ let $h(t) = \int_0^1 g'(st) \, ds$. Then $g(t) = g(0) + t \, h(t)$, $h(0) = g'(0)$ and $h(a) = \frac{g(a) - g(0)}a$ for $a > 0$. We may differentiate under the integral: $h'(t) = \int_0^1 s \, g''(st) \, ds$, so $|h'(t)| \le \frac M2$. In particular $|h(t)| \le |g'(0)| + \frac{Mt}2$. By @eq:gmfn-erf the constant $g(0)$ gives the first term of @eq:sdpt-uniform-erfc. The other part is
$$ \int_a^\infty h(t) \, t \, e^{-xt^2} \, dt = \frac{h(a)}{2x} \, e^{-xa^2} + \frac{1}{2x} \int_a^\infty h'(t) \, e^{-xt^2} \, dt $$
by integration by parts, since $h(t) \, e^{-xt^2} \to 0$ for $t \to \infty$. The first term on the right is the second one of @eq:sdpt-uniform-erfc, and the last term is $E$. With $t = a + s$ we have $t^2 \ge a^2 + s^2$. So
$$ |E| \le \frac{M}{4x} \int_a^\infty e^{-xt^2} \, dt \le \frac{M}{4x} \, e^{-xa^2} \int_0^\infty e^{-xs^2} \, ds = \frac{\sqrt\pi \, M}{8} \, x^{-3/2} \, e^{-xa^2} . $$
:::

The bound for $E$ holds for all $a \ge 0$ at the same time, and there is no condition on $a\sqrt x$. If $a \sqrt x$ is large, then $\operatorname{erfc}(a\sqrt x) \approx \frac{e^{-xa^2}}{a\sqrt{\pi x}}$ (@prop:gmfn-erfc-bounds). The first two terms then have the sum of @eq:sdpt-simple. If we repeat the step with $h'$ in place of $g$, we get further terms with $\operatorname{erfc}$ and $e^{-xa^2}$. @fig:sdpt-uniform compares the formulas for one $x$.

::: figure fig:sdpt-uniform {fig=n23-sdpt-uniform width=0.8}
The integral $I(a, 20)$ for $g(t) = \frac{1}{1+t}$, multiplied by $e^{20a^2}$, for $0 \le a \le 1$ (solid). The values of @eq:sdpt-uniform-erfc (dashed) are close to it for all $a$. The simple formula @eq:sdpt-simple (dotted) goes to infinity at 0.
:::

::: example ex:sdpt-uniform (Numbers for one $x$)
Let $g(t) = \frac{1}{1 + t}$ and $x = 20$. Here $M = 2$.

| $a$ | $I(a, 20)$ | Uniform formula | Simple formula |
| --- | --- | --- | --- |
| $0$ | $0.17715$ | $0.17317$ | no value |
| $0.05$ | $0.12915$ | $0.12634$ | $0.45297$ |
| $0.2$ | $0.032074$ | $0.031442$ | $0.046805$ |
| $1$ | $2.4870 \cdot 10^{-11}$ | $2.4562 \cdot 10^{-11}$ | $2.5764 \cdot 10^{-11}$ |

The uniform formula has a relative error of at most $2.3\%$ in these rows.
:::

## Two saddle points that meet

The same problem appears for $J_n(n/\cosh\alpha)$. The theorem of Debye holds for each fixed $\alpha > 0$, and @prop:sdpt-cauchy-bessel holds for $\alpha = 0$. For $n = 100$ and $\alpha = 0.1$ the formula of Debye gives a value that is $41\%$ too large. The function that describes the change is $\mathrm{Ai}$.

::: remark rem:sdpt-cfu (The theorem of Chester, Friedman and Ursell)
Let $f(w, \alpha)$ be holomorphic in both variables, and let two simple saddle points $w_1(\alpha)$ and $w_2(\alpha)$ of $w \mapsto f(w, \alpha)$ meet at $\alpha = \alpha_0$, in a point where the third derivative $f_{www}$ is not 0. Then there is a holomorphic change of the variable near this point, for all $\alpha$ near $\alpha_0$, such that
$$ f(w, \alpha) = \frac{v^3}3 - \zeta(\alpha) \, v + c(\alpha) . $$ {#eq:sdpt-cfu}
The saddle points correspond to $v = \pm\sqrt{\zeta}$, so $\frac43 \zeta^{3/2} = f(w_2) - f(w_1)$ if $w_1$ corresponds to $\sqrt\zeta$. The integral of $g \, e^{xf}$ over a path that goes from valley to valley like the path of $\mathrm{Ai}$ has a uniform expansion for $\alpha$ near $\alpha_0$. Its terms contain $\mathrm{Ai}(x^{2/3} \zeta)$ and $\mathrm{Ai}'(x^{2/3} \zeta)$. This is due to Chester, Friedman and Ursell [@chesterfriedmanursell1957]; proofs are also in [@olver1974] and [@wong2001]. We state it without proof, and no proof of this volume uses it.
:::

For @eq:sdpt-debye-f we have $c = 0$ and $\frac23 \zeta^{3/2} = \alpha - \tanh\alpha$. The leading term is
$$ J_n \Big( \frac{n}{\cosh\alpha} \Big) \approx \Big( \frac{4\zeta}{\tanh^2\alpha} \Big)^{1/4} \, \frac{\mathrm{Ai}(n^{2/3} \zeta)}{n^{1/3}} $$ {#eq:sdpt-bessel-uniform}
[@olver2026, 10.20], uniformly for $\alpha > 0$. For $n = 100$ and $\alpha = 0.1$ this is too large by $0.0032\%$ only, and for $n = 10$ and all of $\alpha = 0.1$, $0.3$, $1$ and $2$ the error is below $0.4\%$. If $n^{2/3} \zeta$ is large, then we may use @thm:sdpt-airy for $\mathrm{Ai}$, and @eq:sdpt-bessel-uniform becomes the formula of Debye. For $\alpha \to 0$ the first factor tends to $2^{1/3}$, and we get @prop:sdpt-cauchy-bessel.

::: check chk:sdpt-uniform
1. For which $g$ is $E = 0$ in @eq:sdpt-uniform-erfc for all $a$ and $x$?
2. Is $\frac{1}{a + x} \sim \frac1x$ as $x \to \infty$ uniformly for $a \ge 0$? Is it uniform for $0 \le a \le 1$?
3. Show that the first factor in @eq:sdpt-bessel-uniform tends to $2^{1/3}$ for $\alpha \to 0$.
:::
