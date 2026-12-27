---
title: Bessel functions of large order
---

## A contour integral

For an integer $n$ and $x > 0$, $J_n(x)$ is the coefficient of $t^n$ in the Laurent series of $\exp \big( \frac x2 (t - \frac1t) \big)$ (@eq:frob-generating). Laurent coefficients are unique (@prop:laur-uniqueness), so
$$ J_n(x) = \frac{1}{2\pi i} \oint e^{x(t - 1/t)/2} \, t^{-n-1} \, dt $$ {#eq:sdpt-bessel-circle}
over a circle with the center 0. We put $t = e^w$. The circle with the radius $e^c$ becomes a segment, and $\frac12 (t - \frac1t) = \sinh w$:
$$ J_n(x) = \frac{1}{2\pi i} \int_{c - i\pi}^{c + i\pi} e^{x \sinh w - nw} \, dw \qquad (c \in \mathbb{R}) . $$ {#eq:sdpt-bessel-contour}
The integrand is entire. So we may take any path from $c - i\pi$ to $c + i\pi$.

Let $x$ and $n$ grow together, with $x = \frac{n}{\cosh\alpha}$ for a fixed $\alpha > 0$. Then $x < n$. The exponent is $n f(w)$ with
$$ f(w) = \frac{\sinh w}{\cosh\alpha} - w , \qquad f'(w) = \frac{\cosh w}{\cosh\alpha} - 1 , $$ {#eq:sdpt-debye-f}
and in the strip $|\operatorname{Im} w| \le \pi$ the saddle points are $\pm\alpha$. @fig:sdpt-debye shows them.

::: theorem thm:sdpt-debye (Debye) {lean="none: rests on thm:sdpt-saddle"}
Let $\alpha > 0$ be fixed. As $n \to \infty$ through the integers
$$ J_n \Big( \frac{n}{\cosh\alpha} \Big) = \frac{e^{-n(\alpha - \tanh\alpha)}}{\sqrt{2\pi n \tanh\alpha}} \Big( 1 + O \Big( \frac1n \Big) \Big) . $$ {#eq:sdpt-debye}
:::

::: proof
We take $c = \alpha$ in @eq:sdpt-bessel-contour, so the segment goes through the saddle point $\alpha$ in the direction $\omega = i$. We have $f(\alpha) = \tanh\alpha - \alpha$ and $f''(\alpha) = \tanh\alpha > 0$, so $f''(\alpha) \, \omega^2 < 0$. On the segment
$$ \operatorname{Re} f(\alpha + i\theta) = \frac{\sinh\alpha \cos\theta}{\cosh\alpha} - \alpha = \tanh\alpha \cos\theta - \alpha , $$
and this decreases when $|\theta|$ grows from 0 to $\pi$. So all conditions of @thm:sdpt-saddle hold. The root with an argument near $\arg i = \frac\pi2$ is $i \sqrt{\frac{2\pi}{n \tanh\alpha}}$. We divide by $2\pi i$.
:::

Since $\alpha > \tanh\alpha$, the function $J_n(x)$ is exponentially small for $x = \frac{n}{\cosh\alpha}$. For $\alpha = 1$ the quotient of $J_n$ and the leading term is $0.97389$ for $n = 10$, $0.99268$ for $n = 40$ and $0.99699$ for $n = 100$. For $x > n$ the saddle points are $\pm i\beta$ with $x = \frac{n}{\cos\beta}$. Then the path needs both of them, and $J_n(x)$ oscillates (@exr:sdpt-debye-oscillating).

::: figure fig:sdpt-debye {fig=n23-sdpt-debye width=1}
Paths of steepest descent for $J_n(n/\cosh\alpha)$ in the $w$-plane for $\alpha = 1.2$, $0.5$ and $0$, from left to right. The dots are the saddle points $\pm\alpha$. For $\alpha > 0$ the path crosses the real axis at $\alpha$ at a right angle. For $\alpha = 0$ the two saddle points meet, and the path has a corner with the directions $e^{\pm i\pi/3}$.
:::

## Two saddle points that meet

In @eq:sdpt-debye the factor $\tanh\alpha$ is in the denominator, so the formula fails for $\alpha \to 0$. At $\alpha = 0$, that is at $x = n$, the saddle points $\pm\alpha$ meet. Then $f(w) = \sinh w - w = \frac{w^3}6 + \cdots$ has $f'(0) = f''(0) = 0$, and the integral looks like the one for $\mathrm{Ai}(0)$.

::: proposition prop:sdpt-cauchy-bessel (Cauchy's formula for $J_n(n)$) {lean="none: Mathlib has no Bessel functions"}
As $n \to \infty$
$$ J_n(n) = \frac{2^{1/3}}{3^{2/3} \, \Gamma(2/3)} \, n^{-1/3} \, \big( 1 + O(n^{-2/3}) \big) . $$ {#eq:sdpt-cauchy-bessel}
:::

::: proof
*The path.* We take $c = \frac{\pi}{\sqrt3}$ in @eq:sdpt-bessel-contour. The path $P$ goes from $c - i\pi$ straight to 0 and from 0 straight to $c + i\pi$. These two segments lie on the rays with the directions $e^{\mp i\pi/3}$ and have the length $R = \frac{2\pi}{\sqrt3}$. So $J_n(n) = \frac{1}{2\pi i} \int_P e^{n(\sinh w - w)} \, dw$.

*A bound on the path.* We show that there is a $\kappa > 0$ with
$$ \operatorname{Re} (\sinh w - w) \le -\kappa \, |w|^3 \qquad (w \in P) . $$ {#eq:sdpt-cubic-bound}
Let $w = a + ib$ with $0 < a \le \frac{\pi}{\sqrt3}$ and $|b| = \sqrt3 \, a$. If $\cos b \le 0$, then $\sinh a \cos b - a < 0$. If $|b| < \frac\pi2$, we use $\sinh a \le a e^{a^2/6}$, which follows from $(2k+1)! \ge 6^k k!$, and $\cos b \le e^{-b^2/2}$. They give $\sinh a \cos b \le a e^{a^2/6 - 3a^2/2} < a$. So the left side of @eq:sdpt-cubic-bound is negative on $P$ except at 0. Divided by $|w|^3$ it is continuous for $w \ne 0$, and it tends to $-\frac16$ at 0. So it has a negative maximum $-\kappa$ on $P$, and $\kappa \le \frac16$.

*The comparison.* The function $\sinh w - w - \frac{w^3}6$ is $O(|w|^5)$ on $P$, and $\operatorname{Re} \frac{w^3}6 = -\frac{|w|^3}6$ there. For complex $u, v$ we have $|e^u - e^v| \le |u - v| \, \max(|e^u|, |e^v|)$. So with a constant $K$
$$ \Big| \int_P e^{n(\sinh w - w)} \, dw - \int_P e^{nw^3/6} \, dw \Big| \le 2 K n \int_0^\infty r^5 e^{-n\kappa r^3} \, dr = \frac{2K}{3\kappa^2 n} . $$
If we extend $P$ to the full rays, that is to the path $C$ of @prop:sdpt-airy-integral, the second integral changes by an exponentially small amount.

*The main term.* With $w = (2/n)^{1/3} \, t$ we have $\frac{nw^3}6 = \frac{t^3}3$, so
$$ \frac{1}{2\pi i} \int_C e^{nw^3/6} \, dw = \Big( \frac2n \Big)^{1/3} \mathrm{Ai}(0) , \qquad \mathrm{Ai}(0) = \frac{3^{-2/3}}{\Gamma(2/3)} . $$
So $J_n(n) = (2/n)^{1/3} \, \mathrm{Ai}(0) + O(\frac1n)$, and this is @eq:sdpt-cauchy-bessel.
:::

| $n$ | $1$ | $10$ | $100$ | limit |
| --- | --- | --- | --- | --- |
| $n^{1/3} J_n(n)$ | $0.4400506$ | $0.4470153$ | $0.4472945$ | $0.4473073$ |

The error $O(n^{-2/3})$ is true, but it is not the best one. The next term comes from $\frac{nw^5}{120}$. It contains $\int_C t^5 e^{t^3/3} \, dt$, and this is 0, because $t^5 \, dt$ has the same values on both rays. So the relative error is $O(n^{-4/3})$. The table agrees with this: from $n = 10$ to $n = 100$ the error falls by the factor $23 \approx 10^{4/3}$.

## Stirling's formula from a contour integral

::: example ex:sdpt-stirling-contour (The third way to Stirling's formula)
For $x > 1$ we take @eq:gmfn-vertical with $a = s = x$, and write $s = 1 + i\tau$ for the new variable:
$$ \frac{1}{\Gamma(x)} = \frac{x^{1-x}}{2\pi i} \int_{\operatorname{Re} s = 1} e^{x(s - \operatorname{Log} s)} \, ds . $$ {#eq:sdpt-stirling-contour}
Here $f(s) = s - \operatorname{Log} s$ has $f'(s) = 1 - \frac1s$, so the saddle point is 1, with $f(1) = 1$ and $f''(1) = 1$. On the line, $\operatorname{Re} f = 1 - \frac12 \ln(1 + \tau^2)$ is largest at $s = 1$, and $e^{2 \operatorname{Re} f}$ is integrable. So @thm:sdpt-saddle with $\omega = i$ gives
$$ \frac{1}{\Gamma(x)} = \frac{x^{1-x} e^x}{2\pi i} \cdot i \sqrt{\frac{2\pi}{x}} \; \Big( 1 + O \Big( \frac1x \Big) \Big) = \sqrt{\frac{x}{2\pi}} \; \frac{e^x}{x^x} \Big( 1 + O \Big( \frac1x \Big) \Big) . $$
With $s = e^z$ the function $f$ becomes $e^z - z$. The path of steepest descent is the curve of @ex:sdpt-exp-paths. In the $s$-plane it is a loop around the negative axis, as in Hankel's integral (@thm:gmfn-hankel). The formula for $A$ with $\varphi = -f$, that is with $\varphi_2 = -1$, $\varphi_3 = 2$ and $\varphi_4 = -6$, gives $A = \frac68 - \frac{20}{24} = -\frac1{12}$. This is right, since here we expand $\frac1\Gamma$.
:::

::: check chk:sdpt-examples
1. Which saddle point of @eq:sdpt-debye-f does the path not cross, and what is $\operatorname{Re} f$ there?
2. What is the size of $J_{100}(50)$? Use @eq:sdpt-debye.
3. Why does the proof of @prop:sdpt-cauchy-bessel not take the vertical segment through 0?
:::
