---
title: A Tauberian theorem and the proof
---

We know the function $-\frac{\zeta'(s)}{\zeta(s)}$ near every point of the line $\sigma = 1$, and we want the sums $\psi(x)$. To go from a sequence to its function is easy: an average of the sums does it. The way back is harder, and a theorem that goes back is called a Tauberian theorem.

A small example shows the difficulty. Let $f(t) = \cos t$ for $t \ge 0$. For $\operatorname{Re} z > 0$ we have $\int_0^\infty f(t) e^{-zt}\, dt = \frac{z}{z^2 + 1}$, and this has the value 0 at $z = 0$. But the integral $\int_0^T \cos t\, dt = \sin T$ has no limit. The function knows this: it has poles at $\pm i$ on the line $\operatorname{Re} z = 0$. Newman's theorem says that without such singular points the integral converges.

::: theorem thm:anpt-newman (Newman's analytic theorem)
Let $f \colon [0, \infty) \to \mathbb{C}$ be bounded, and Riemann integrable on each bounded interval. For $\operatorname{Re} z > 0$ let $g(z) = \int_0^\infty f(t)\, e^{-zt}\, dt$. Suppose that $g$ extends to a holomorphic function on an open set $U$ that contains all $z$ with $\operatorname{Re} z \ge 0$. Then the integral $\int_0^\infty f(t)\, dt$ converges, and its value is $g(0)$.
:::

This is **Newman's Tauberian theorem**. The plan is to write $g(0) - \int_0^T f(t)\, dt$ as a contour integral around 0. A clever factor in the integrand makes the parts far from 0 small, and the part to the left of the line has $e^{zT}$ with $\operatorname{Re} z < 0$, which tends to 0 when $T \to \infty$.

::: figure fig:anpt-contour {fig=t3-anpt-contour width=0.62}
The contour of Newman. $C_+$ is the half circle on the right. $C_-$ has the segment on $\operatorname{Re} z = -\delta$ and two short arcs, and it lies in the set $U$ (shaded, with the dotted border). For the entire function $g_T$ we may use the dashed half circle $C_-'$ in its place.
:::

::: proof
Let $\lvert f(t) \rvert \le B$ for all $t$. For $T > 0$ let $g_T(z) = \int_0^T f(t)\, e^{-zt}\, dt$. For each $z$ the series $e^{-zt} = \sum_k \frac{(-zt)^k}{k!}$ converges uniformly for $0 \le t \le T$, so $g_T(z) = \sum_k \frac{(-z)^k}{k!} \int_0^T f(t)\, t^k\, dt$ by @prop:nsp-integral-limit. This power series converges for every $z$, so $g_T$ is holomorphic on $\mathbb{C}$. We must show that $g_T(0) \to g(0)$ for $T \to \infty$.

*The contour.* Fix $R > 0$. The segment from $-iR$ to $iR$ is a compact subset of the open set $U$. So there is a $\delta$ with $0 < \delta \le \frac R2$ such that the rectangle $-\delta \le \operatorname{Re} z \le 0$, $\lvert \operatorname{Im} z \rvert \le R$ lies in $U$. This $\delta$ depends on $R$. Let $C$ be the boundary of the set of all $z$ with $\lvert z \rvert \le R$ and $\operatorname{Re} z \ge -\delta$, with the positive direction. $C$ and its interior lie in $U$. Let $C_+$ be the part of $C$ with $\operatorname{Re} z \ge 0$ and $C_-$ the rest, as in @fig:anpt-contour.

The function $(g(z) - g_T(z))\, e^{zT} \big( 1 + \frac{z^2}{R^2} \big) \frac1z$ is holomorphic on $U$ apart from $z = 0$, where its residue is $g(0) - g_T(0)$. By the residue theorem (@thm:res-residue-theorem)
$$ g(0) - g_T(0) = \frac{1}{2\pi i} \oint_C \big( g(z) - g_T(z) \big)\, e^{zT} \Big( 1 + \frac{z^2}{R^2} \Big) \frac{dz}{z} . $$ {#eq:anpt-newman-contour}
Write $z = x + iy$. On the circle $\lvert z \rvert = R$ we have $\frac1z = \frac{\bar z}{R^2}$, and so
$$ \Big( 1 + \frac{z^2}{R^2} \Big) \frac1z = \frac{\bar z + z}{R^2} = \frac{2x}{R^2} . $$ {#eq:anpt-newman-factor}

*The integral over $C_+$.* For $x > 0$
$$ \lvert g(z) - g_T(z) \rvert = \Big\lvert \int_T^\infty f(t)\, e^{-zt}\, dt \Big\rvert \le B \int_T^\infty e^{-xt}\, dt = \frac{B e^{-xT}}{x} . $$
We have $\lvert e^{zT} \rvert = e^{xT}$. With @eq:anpt-newman-factor the integrand is at most $\frac{B e^{-xT}}{x} \cdot e^{xT} \cdot \frac{2x}{R^2} = \frac{2B}{R^2}$ in absolute value. By continuity this holds at the two ends, where $x = 0$. The length of $C_+$ is $\pi R$. So the contribution to @eq:anpt-newman-contour is at most $\frac{1}{2\pi} \cdot \frac{2B}{R^2} \cdot \pi R = \frac BR$.

*The integral of the part with $g_T$ over $C_-$.* The function $g_T$ is holomorphic on $\mathbb{C}$. So we may replace $C_-$ by the half circle $C_-'$ with $\lvert z \rvert = R$, $x \le 0$, because the point 0 does not lie between the two curves. For $x < 0$
$$ \lvert g_T(z) \rvert \le B \int_0^T e^{-xt}\, dt \le \frac{B e^{-xT}}{\lvert x \rvert} . $$
As before the integrand is at most $\frac{2B}{R^2}$, and the contribution is at most $\frac BR$.

*The integral of the part with $g$ over $C_-$.* Here nothing depends on $T$ but the factor $e^{zT}$. Let $M$ be the maximum of $\big\lvert g(z) \big( 1 + \frac{z^2}{R^2} \big) \frac1z \big\rvert$ on the compact curve $C_-$, which does not contain 0. $M$ depends on $R$ and $\delta$. On the segment $\lvert e^{zT} \rvert = e^{-\delta T}$, and its length is at most $2R$. On each of the two arcs $\lvert x \rvert \le \delta \le \frac R2$. With $z = R e^{i\varphi}$ we have $\lvert \sin \varphi \rvert = \sqrt{1 - \frac{x^2}{R^2}} \ge \frac12$, so a small step on the arc has the length $\lvert dz \rvert = \frac{\lvert dx \rvert}{\lvert \sin \varphi \rvert} \le 2 \lvert dx \rvert$. So the contribution is at most
$$ \frac{M}{2\pi} \Big( 2R\, e^{-\delta T} + 2 \int_{-\delta}^0 e^{xT} \cdot 2\, dx \Big) \le \frac{M}{2\pi} \Big( 2R\, e^{-\delta T} + \frac4T \Big) . $$
With $R$, $\delta$ and $M$ fixed this tends to 0 for $T \to \infty$.

*The end.* The three bounds give $\limsup_{T \to \infty} \lvert g(0) - g_T(0) \rvert \le \frac{2B}{R}$. The left side does not depend on $R$, and $R$ was any positive number. So the upper limit is 0.
:::

::: pitfall pit:anpt-order
The order of the choices matters. First $R$ is fixed, then $\delta$ and $M$, and then $T$ tends to infinity. You cannot let $R$ and $T$ grow together: when $R$ grows, the width $\delta$ can shrink to 0 and $M$ can grow, and we know nothing about their speed. This is why the theorem gives a limit and no error term.
:::

## From integrals to sums

::: theorem thm:anpt-tauberian (Tauberian theorem for Dirichlet series)
Let $a_1, a_2, \dots$ be complex numbers whose sums $A(x) = \sum_{n \le x} a_n$ satisfy $A(x) = O(x)$ for $x \ge 1$. Then $F(s) = \sum a_n n^{-s}$ converges for $\sigma > 1$. Suppose that there is a constant $c$ such that $F(s) - \frac{c}{s - 1}$ extends to a holomorphic function on an open set that contains all $s$ with $\sigma \ge 1$.

(a) The integral $\int_1^\infty \frac{A(x) - cx}{x^2}\, dx$ converges.

(b) If $a_n \ge 0$ for all $n$, then $\frac{A(x)}{x} \to c$ for $x \to \infty$. So $A(x) \sim cx$ if $c \ne 0$.
:::

::: proof
(a) Partial summation shows that $F(s)$ converges for $\sigma > 1$, and $F(s) = s \int_1^\infty A(x)\, x^{-s - 1}\, dx$ (@prop:ands-integral-formula). Let $f(t) = A(e^t)\, e^{-t} - c$ for $t \ge 0$. This function is bounded, because $A(x) = O(x)$. It has finitely many jumps on each bounded interval, so it is Riemann integrable there. For $\operatorname{Re} z > 0$ the substitution $x = e^t$ gives
$$ \int_0^\infty f(t)\, e^{-zt}\, dt = \int_1^\infty \frac{A(x)}{x^{z + 2}}\, dx - \frac cz = \frac{F(z + 1)}{z + 1} - \frac cz = \frac{1}{z + 1} \Big( F(z + 1) - \frac cz - c \Big) . $$ {#eq:anpt-shift}
By hypothesis the last function extends to an open set that contains all $z$ with $\operatorname{Re} z \ge 0$. By @thm:anpt-newman the integral $\int_0^\infty f(t)\, dt$ converges. With $x = e^t$ this is $\int_1^\infty \frac{A(x) - cx}{x^2}\, dx$.

(b) Now $a_n \ge 0$, so $A$ does not decrease. Also $c = \lim_{\sigma \to 1} (\sigma - 1) F(\sigma) \ge 0$. Since the integral in (a) converges, the integral of $\frac{A(t) - ct}{t^2}$ over $[u, v]$ is as small as we like for all $v > u$, when $u$ is large.

Suppose that $\limsup \frac{A(x)}{x} > c$. Then there is a $c' > c$ with $A(x) \ge c'x$ for arbitrarily large $x$. Choose $\mu > 1$ with $c\mu \le c'$. For such an $x$ and $x \le t \le \mu x$ we have $A(t) \ge A(x) \ge c'x$. With $t = xv$
$$ \int_x^{\mu x} \frac{A(t) - ct}{t^2}\, dt \ge \int_x^{\mu x} \frac{c'x - ct}{t^2}\, dt = \int_1^\mu \frac{c' - cv}{v^2}\, dv . $$
The last integral does not depend on $x$. It is positive, since $cv < c\mu \le c'$ for $v < \mu$ if $c > 0$, and $c' > 0$ if $c = 0$. This is a contradiction, because $x$ can be arbitrarily large.

Suppose that $\liminf \frac{A(x)}{x} < c$. Then $c > 0$, because $A(x) \ge 0$. There is a $c'$ with $0 < c' < c$ and $A(x) \le c'x$ for arbitrarily large $x$. Let $\mu = \frac{c'}{c} < 1$. For $\mu x \le t \le x$ we have $A(t) \le A(x) \le c'x$, and so
$$ \int_{\mu x}^x \frac{A(t) - ct}{t^2}\, dt \le \int_\mu^1 \frac{c' - cv}{v^2}\, dv < 0 , $$
since $cv > c\mu = c'$ for $v > \mu$. Again the bound does not depend on $x$, and $\mu x$ can be arbitrarily large, a contradiction. So both limits are $c$.
:::

Part (b) uses one idea twice. If $A(x)$ is too large at one point, then it stays too large for a while, since it cannot come down. The interval from $x$ to $\mu x$ is long enough to give the integral a fixed push.

::: theorem thm:anpt-prime-number (Prime number theorem)
For $x \to \infty$ we have $\psi(x) \sim x$, $\theta(x) \sim x$ and
$$ \pi(x) \sim \frac{x}{\log x} , \qquad \pi(x) \sim \operatorname{li}(x) . $$
The $n$th prime is $p_n \sim n \log n$ for $n \to \infty$.
:::

::: proof
Take $a_n = \Lambda(n) \ge 0$ in @thm:anpt-tauberian. The sums are $\psi(x)$, and $\psi(x) \le 4x$ by @eq:anpt-psi-bound, a result of the bounds of Chebyshev (@thm:cheb-bounds). The function is $F(s) = -\frac{\zeta'(s)}{\zeta(s)}$. By @lem:anpt-log-derivative the function $F(s) - \frac{1}{s - 1}$ is holomorphic on an open set that contains all $s$ with $\sigma \ge 1$. So $c = 1$ and $\psi(x) \sim x$. The other statements follow by @prop:anpt-equivalents and @prop:anpt-li-expansion.
:::

Look back at what the proof needed. The number 1 in $\psi(x) \sim x$ is the residue of $\zeta(s)$ at its pole. Chebyshev's bound makes $f$ bounded. The line without zeros gives the set $U$. The sign $\Lambda(n) \ge 0$ turns the integral into a limit. The proof gives no error term: at $10^6$ the difference is $\psi(x) - x = -413.40$, and the theorem says only that it is $o(x)$.

::: example ex:anpt-squarefree (Squarefree numbers once more)
Let $a_n = \mu(n)^2$. The sums are at most $x$, and the series is $\frac{\zeta(s)}{\zeta(2s)}$. For $\sigma > \frac12$ we have $\zeta(2s) \ne 0$ by the Euler product. So the only singular point with $\sigma > \frac12$ is $s = 1$, and $c = \frac{1}{\zeta(2)} = \frac{6}{\pi^2}$. The theorem gives $\sum_{n \le x} \mu(n)^2 \sim \frac{6}{\pi^2} x$. In Chapter 1 the elementary method gave more, the error $O(\sqrt x)$ (@cor:ands-squarefree). A contour that comes only up to the line cannot see this error.
:::

::: check chk:anpt-tauberian
1. For which step of the proof of @thm:anpt-newman is the factor $1 + \frac{z^2}{R^2}$ needed? Which bound do you get on $C_+$ without it?
2. Take $f(t) = e^{-t}$ in @thm:anpt-newman. What is $g$, and how fast does $g(0) - g_T(0)$ tend to 0?
3. Let $a_n = 1$ if $n$ is a power of 2, and $a_n = 0$ otherwise. What are $F(s)$, $c$ and the limit of $\frac{A(x)}{x}$? Does the hypothesis on the open set hold?
:::
