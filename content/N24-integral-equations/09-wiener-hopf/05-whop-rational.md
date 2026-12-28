---
title: Rational symbols
---

If the symbol is rational, we find the factors from its zeros and poles, and the resolvent kernel is a sum of exponential functions. The first case is the kernel of @sec:whop-opening.

## The exponential kernel

By @eq:whop-two-transforms the symbol of $k(x) = \lambda e^{-|x|}$ is
$$ \sigma(\omega) = 1 - \frac{2\lambda}{\omega^2 + 1} = \frac{\omega^2 + 1 - 2\lambda}{\omega^2 + 1} . $$ {#eq:whop-exponential-symbol}

::: proposition prop:whop-exponential (The exponential kernel) {lean="none: rests on thm:whop-krein"}
Let $\lambda < \frac12$ be real and $b = \sqrt{1 - 2\lambda}$. Then $\sigma_+ = \frac{\omega + ib}{\omega + i}$, $\sigma_- = \frac{\omega - ib}{\omega - i}$, and $\gamma_+(x) = \gamma_-(x) = (1 - b)e^{-bx}$. For $1 \le p \le \infty$ and $g \in L^p(0, \infty)$ the equation
$$ u(x) = g(x) + \lambda \int_0^\infty e^{-|x - y|} \, u(y) \, dy $$
has exactly one solution $u \in L^p(0, \infty)$. It is $u(x) = g(x) + \int_0^\infty r(x, y) \, g(y) \, dy$ with
$$ r(x, y) = \frac{1 - b^2}{2b} \, e^{-b|x - y|} - \frac{(1 - b)^2}{2b} \, e^{-b(x + y)} . $$ {#eq:whop-exponential-resolvent}
For $g = 1$ it is $u(x) = \frac{1}{b^2} - \big( \frac{1}{b^2} - \frac1b \big) e^{-bx}$.
:::

::: proof
The zeros of $\sigma$ are $\pm ib$, and the poles are $\pm i$. So the two fractions are the factors (@prop:whop-unique-factors), and $\kappa = 0$. From
$$ \frac{1}{\sigma_+} = 1 + \frac{i(1 - b)}{\omega + ib} $$
and @eq:whop-two-transforms we get $\gamma_+$, and $\gamma_- = \gamma_+$ since $k$ is even. Let $m = \min(x, y)$. Then $x + y - 2m = |x - y|$, and @cor:whop-resolvent gives
$$ r(x, y) = (1 - b)e^{-b|x-y|} + (1 - b)^2 \int_0^m e^{-b(x + y - 2z)} \, dz , $$
and the second term is
$$ \frac{(1 - b)^2}{2b} \big( e^{-b|x-y|} - e^{-b(x+y)} \big) . $$
Since $(1 - b) + \frac{(1-b)^2}{2b} = \frac{(1 - b)(1 + b)}{2b}$, this is @eq:whop-exponential-resolvent. For $g = 1$ we use @prop:whop-constant with $\sigma_-(0) = b$: $u(x) = \frac1b \big( 1 + \frac{1 - b}{b} (1 - e^{-bx}) \big)$.
:::

The first term of @eq:whop-exponential-resolvent is the resolvent kernel of the whole line. The second term is the correction for the edge. It depends on $x + y$, the distance from $x$ to the mirror image $-y$ of $y$. If $x$ and $y$ are far from the edge, it is small.

::: example ex:whop-three-eighths (The equation of the opening again)
For $\lambda = \frac38$ we have $b = \frac12$ and
$$ r(x, y) = \tfrac34 \, e^{-|x-y|/2} - \tfrac14 \, e^{-(x+y)/2} . $$
So $g = 1$ gives $u(x) = 1 + \frac34 \big( 4 - 2e^{-x/2} \big) - \frac14 \cdot 2 e^{-x/2} = 4 - 2e^{-x/2}$. For the particle, $r(x, y)$ is the density of the later visits: from a start at $x$ the mean number of later visits to a set $A \subseteq (0, \infty)$ is $\int_A r(x, y) \, dy$.
:::

## Complex zeros

::: example ex:whop-cosine (A kernel with a cosine)
Let $k(x) = \frac34 e^{-|x|} \cos x$. It is $\frac34$ times the mean of two exponential functions with the exponents $-(1 \pm i)|x|$, and
$$ \sigma(\omega) = \frac{\omega^4 - \frac32 \omega^2 + 1}{\omega^4 + 4} . $$
The poles are $\pm 1 \pm i$, with all four choices of the signs. The zeros satisfy $\omega^2 = \frac34 \pm \frac{\sqrt7}{4} i$, so they are $\pm\alpha \pm i\beta$ with $\alpha = \sqrt{7/8}$ and $\beta = \frac{1}{2\sqrt2}$ (@fig:whop-planes). There are two zeros and two poles in each half-plane, so $\kappa = 0$. The lower ones give
$$ \sigma_+(\omega) = \frac{(\omega + i\beta)^2 - \alpha^2}{(\omega + i)^2 - 1} = \frac{\omega^2 + \frac{i}{\sqrt2} \omega - 1}{\omega^2 + 2i\omega - 2} . $$
Let $g = 1$. We have $\sigma(0) = \frac14$, so $u(0) = 2$ and $u(\infty) = 4$ by @prop:whop-constant. The poles of $\frac{1}{\sigma_+}$ are $\pm\alpha - i\beta$, so
$$ u(x) = 4 - e^{-\beta x} (2\cos \alpha x + B \sin \alpha x) $$ {#eq:whop-cosine-solution}
with a constant $B$. By @eq:whop-constant $u'(0) = 2\gamma_+(0)$. For large $|\omega|$ we have $\frac{1}{\sigma_+} - 1 \approx \frac{i(2 - 1/\sqrt2)}{\omega}$, and $\hat\gamma_+(\omega) \approx \frac{i \gamma_+(0)}{\omega}$ after one integration by parts. So $\gamma_+(0) = 2 - \frac{1}{\sqrt2}$, and $2\beta - \alpha B = u'(0) = 4 - \sqrt2$ gives
$$ B = \frac{1}{\alpha} \Big( \frac{1}{\sqrt2} + \sqrt2 - 4 \Big) \approx -2.0084 . $$

| $x$ | 0 | 1 | 2 | 3 | 4 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $u(x)$ | 2 | 4.3016 | 5.2375 | 4.8827 | 4.1256 | 3.6625 |

At $x = 0$ and at $\infty$ the solution has the same values as for $\frac38 e^{-|x|}$. But now it goes above its limit and oscillates around it. The real parts $\pm\alpha$ of the zeros give the frequency, and the imaginary part $\beta$ gives the decay.
:::

For $k(x) = \lambda e^{-|x|} \cos x$ the numerator of the symbol is $\omega^4 - 2\lambda\omega^2 + 4 - 4\lambda$. As a polynomial in $\omega^2$ it has a root $\ge 0$ exactly for $\lambda \ge 2\sqrt2 - 2 \approx 0.8284$. So up to this value the equation has a unique solution. At this value two pairs of zeros meet on the real line.

## A zero on the real line

For $\lambda \ge \frac12$ the symbol @eq:whop-exponential-symbol has the real zeros $\pm\beta$ with $\beta = \sqrt{2\lambda - 1}$. Krein's theorem says nothing about this case.

::: proposition prop:whop-critical (No index at a real zero) {lean="none: rests on thm:whop-krein"}
Let $\lambda \ge \frac12$, $k(x) = \lambda e^{-|x|}$ and $1 \le p \le \infty$. Then $W_\sigma$ is not a Fredholm operator on $L^p(0, \infty)$.
:::

::: proof
For $0 < \varepsilon < 1$ let
$$ \sigma_\varepsilon^+(\omega) = \frac{(\omega - \beta - i\varepsilon)(\omega + \beta - i\varepsilon)}{\omega^2 + 1} , \qquad \sigma_\varepsilon^-(\omega) = \frac{(\omega - \beta + i\varepsilon)(\omega + \beta + i\varepsilon)}{\omega^2 + 1} . $$
Both are in $\mathcal{W}$ with the limit 1 and without real zeros. In the upper half-plane there is one pole. The function $\sigma_\varepsilon^+$ has two zeros there, and $\sigma_\varepsilon^-$ has none. So their winding numbers are 1 and $-1$, and the operators have the indices $-1$ and 1 by @thm:whop-krein. On the other hand
$$ \sigma_\varepsilon^\pm(\omega) - \sigma(\omega) = \frac{\mp 2i\varepsilon\omega - \varepsilon^2}{\omega^2 + 1} . $$
The functions $\frac{1}{\omega^2 + 1}$ and $\frac{\omega}{\omega^2 + 1}$ are in $\mathcal{W}$, so the norm of the difference in $\mathcal{W}$ is at most $c\varepsilon$. Hence in each neighborhood of $W_\sigma$ there are Fredholm operators with the index 1 and others with the index $-1$. If $W_\sigma$ were a Fredholm operator, the index would be constant near it (@prop:fred-open).
:::

When $\lambda$ increases past $\frac12$, the operator changes from a bijection to an operator without an index. For $p = \infty$ and $\lambda > \frac12$ it has the null function @eq:whop-opening-wave. For $p = 2$ its range is not closed (@exr:whop-closed-range).

## The differential equation behind it

In @sec:whop-opening we solved the equation with a differential equation. Let $g$ be bounded with two continuous derivatives, and let $u$ be a bounded solution. The same steps give
$$ -u'' + b^2 u = g - g'' , \qquad u'(0) - g'(0) = u(0) - g(0) . $$ {#eq:whop-boundary-problem}
The differential equation is $(\omega^2 + b^2) \hat u = (\omega^2 + 1) \hat g$ with $\omega$ replaced by $i \frac{d}{dx}$. So the numerator of the symbol acts on $u$, and the denominator acts on $g$.

This is true for each rational symbol $\sigma = \frac{P}{Q}$. The equation $W_\sigma u = g$ is a differential equation $P\big( i\frac{d}{dx} \big) u = Q\big( i\frac{d}{dx} \big) g$ with boundary conditions at 0. The count is simple:

- The differential equation without $g$ has the solutions $e^{-i\omega x}$ for the zeros $\omega$ of $P$. The bounded ones among them belong to the zeros in the lower half-plane. A zero of the order $m$ gives $m$ solutions, with the factors $1, x, \dots, x^{m-1}$.
- The function $v = u - g$ is $\int_0^\infty k(x - y) u(y) \, dy$. We can use this formula for $x < 0$ too. There $Q\big( i\frac{d}{dx} \big) v = 0$, and only the poles in the upper half-plane appear, because $v$ is bounded as $x \to -\infty$. At $x = 0$ the function $v$ and its derivatives below the degree of $Q$ go on without a jump, up to terms that come from $u(0)$ and its derivatives. So the number of boundary conditions is the degree of $Q$ minus the number of the poles in the upper half-plane. This is the number of poles in the lower half-plane.

Free constants minus conditions is the number of zeros of $\sigma$ in the lower half-plane minus the number of its poles there. A symbol with the limit 1 has as many zeros as poles, so this number is $-\kappa$. The integral equation hides this count, and the winding number shows it.

::: check chk:whop-rational
1. Find $b$, the resolvent kernel and the solution for $g = 1$ if $\lambda = -4$.
2. Write the equation for $\sigma(\omega) = \frac{\omega + i}{\omega - i}$ as a differential equation. How many boundary conditions does it have?
3. Let $\lambda \to \frac12$ with $\lambda < \frac12$. What is the limit of $r(x, y)$ in @eq:whop-exponential-resolvent?
:::
