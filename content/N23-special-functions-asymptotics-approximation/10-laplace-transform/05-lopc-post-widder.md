---
title: Inversion with real numbers
---

## Densities that concentrate at one point

The Bromwich integral needs $F$ on a line in the complex plane. But by @thm:lopc-lerch the values of $F$ on the positive axis determine $f$. There is also a formula for $f$ that uses real numbers only.

By @eq:lopc-derivative the derivative of order $n$ is, up to a sign, the integral of $f(u)$ with the weight $u^n e^{-su}$. This weight has its peak at $u = \frac ns$. For $s = \frac nt$ the peak is at $t$, and for large $n$ it is narrow. So for $t > 0$ and $n = 1, 2, \dots$ let
$$ L_n f(t) = \frac{(-1)^n}{n!} \Big( \frac nt \Big)^{n+1} F^{(n)}\Big( \frac nt \Big) . $$ {#eq:lopc-widder-operator}
This has a sense if $\frac nt > \sigma_c$, so for each $t$ it is defined for all large $n$. The substitution $u = tv$ in @eq:lopc-derivative gives
$$ L_n f(t) = \int_0^\infty k_n(v) \, f(tv) \, dv , \qquad k_n(v) = \frac{n^{n+1}}{n!} \, v^n e^{-nv} . $$ {#eq:lopc-widder-kernel}
@fig:lopc-widder shows the densities $k_n$. By Euler's integral for the gamma function,
$$ \int_0^\infty v^j k_n(v) \, dv = \frac{(n + j)!}{n! \, n^j} \qquad (j = 0, 1, 2, \dots) . $$ {#eq:lopc-widder-moments}
For $j = 0$ this is 1. So $L_n f(t)$ is a mean of the values of $f$ near $t$.

::: figure fig:lopc-widder {fig=n23-lopc-widder width=0.85}
The densities $k_n(v) = \frac{n^{n+1}}{n!} v^n e^{-nv}$ for $n = 5$, $20$ and $80$. Each has its largest value at $v = 1$, about $\sqrt{n/(2\pi)}$. The standard deviation is $\sqrt{n + 1}/n$. With four times the order $n$ the peak has about half the width.
:::

We need a bound for $k_n$ away from the peak. Let $\varphi(v) = v e^{1 - v}$. This function increases on $[0, 1]$ from 0 to 1 and decreases on $[1, \infty)$. Since $n! \ge (\frac ne)^n$,
$$ k_n(v) = \frac{n^{n+1}}{n! \, e^n} \, \varphi(v)^n \le n \, \varphi(v)^n . $$ {#eq:lopc-widder-bound}

::: theorem thm:lopc-post-widder (Post and Widder) {lean="none: Mathlib has no inversion formula with derivatives of the transform"}
Let $f$ be locally integrable on $[0, \infty)$, and let its transform converge at some point.

1. If $f$ is continuous at $t > 0$, then $L_n f(t) \to f(t)$ as $n \to \infty$. If $f$ is continuous on an open interval $J \subseteq (0, \infty)$, then the convergence is uniform on each compact subset of $J$.
2. If $f(u) = f(t) + f'(t) (u - t) + \frac12 f''(t) (u - t)^2 + o\big( (u - t)^2 \big)$ as $u \to t$, with two numbers $f'(t)$ and $f''(t)$, then
$$ L_n f(t) = f(t) + \frac1n \Big( t f'(t) + \frac{t^2}{2} f''(t) \Big) + o\Big( \frac1n \Big) \qquad (n \to \infty) . $$ {#eq:lopc-widder-error}
:::

The first part is the **Post-Widder formula**:
$$ f(t) = \lim_{n \to \infty} \frac{(-1)^n}{n!} \Big( \frac nt \Big)^{n+1} F^{(n)}\Big( \frac nt \Big) . $$ {#eq:lopc-post-widder}
The hypothesis of the second part holds if $f$ has two derivatives at $t$. The proof is the method of Laplace for the density $k_n$. Only the part far to the right needs care, because there the integral may converge only conditionally.

::: proof
Let $K$ be a compact subset of $(0, \infty)$, and take a real $s_0 \ge 0$ at which the transform converges. Let $0 < \eta < 1$, and let $q = \max(\varphi(1 - \eta), \varphi(1 + \eta)) < 1$.

*The left part.* For $0 \le v \le 1 - \eta$ we have $k_n(v) \le n q^n$ by @eq:lopc-widder-bound. So for $t \in K$
$$ \int_0^{1 - \eta} k_n(v) \, |f(tv)| \, dv \le n q^n \, \frac1t \int_0^t |f(u)| \, du , $$
which tends to 0 uniformly for $t \in K$.

*The right part.* Let $\rho$ be as in @eq:lopc-rest and $R = \sup_{t \ge 0} |\rho(t)|$. We write
$$ k_n(v) f(tv) = h(v) \, e^{-s_0 tv} f(tv) , \qquad h(v) = k_n(v) \, e^{s_0 tv} . $$
For $v \ge 1 + \eta$ the derivative of $\ln h$ is $\frac nv - n + s_0 t \le -\frac{n\eta}{1 + \eta} + s_0 t$. For large $n$ this is negative for all $t \in K$. So $h$ decreases on $[1 + \eta, \infty)$, and $h(v) \to 0$ as $v \to \infty$. The function $-\frac1t \rho(tv)$ has the derivative $e^{-s_0 tv} f(tv)$ almost everywhere. Integration by parts gives
$$ \Big| \int_{1 + \eta}^\infty k_n(v) f(tv) \, dv \Big| \le \frac Rt \Big( h(1 + \eta) + \int_{1 + \eta}^\infty |h'(v)| \, dv \Big) = \frac{2R}{t} \, h(1 + \eta) . $$
The right side is at most $\frac{2R}{t} \, n q^n e^{2 s_0 t}$. This tends to 0 uniformly for $t \in K$.

*Part 1.* Both steps also apply to the function 1, for which $L_n 1 = 1$. So the integral of $k_n$ over $|v - 1| \ge \eta$ tends to 0. Hence
$$ |L_n f(t) - f(t)| \le \sup_{|v - 1| \le \eta} |f(tv) - f(t)| + o(1) . $$
The term $o(1)$ is uniform for $t \in K$ if $f$ is bounded on $K$. If $f$ is continuous at $t$, we take $K = \{t\}$, and the supremum is as small as we like for small $\eta$. If $f$ is continuous on $J$ and $K \subset J$ is compact, then $f$ is uniformly continuous on a compact neighborhood of $K$ in $J$. So the supremum tends to 0 uniformly for $t \in K$ as $\eta \to 0$.

*Part 2.* From @eq:lopc-widder-moments for $j = 1, 2$,
$$ \int_0^\infty (v - 1) \, k_n(v) \, dv = \frac1n , \qquad \int_0^\infty (v - 1)^2 \, k_n(v) \, dv = \frac{(n+1)(n+2)}{n^2} - \frac{2(n + 1)}{n} + 1 = \frac{n + 2}{n^2} . $$ {#eq:lopc-widder-variance}
Let $p(u)$ be the polynomial $f(t) + f'(t)(u - t) + \frac12 f''(t) (u - t)^2$. By these formulas
$$ L_n p(t) = f(t) + \frac{t f'(t)}{n} + \frac{t^2 f''(t)}{2} \cdot \frac{n + 2}{n^2} , $$
and this has the form @eq:lopc-widder-error. Let $\varepsilon > 0$. There is an $\eta$ with $|f(tv) - p(tv)| \le \varepsilon (v - 1)^2$ for $|v - 1| \le \eta$. This part of the integral of $k_n(v) (f - p)(tv)$ is at most $\varepsilon \frac{n + 2}{n^2} \le \frac{3\varepsilon}{n}$. The parts with $|v - 1| \ge \eta$ are $O(n q^n)$ by the first two steps, applied to $f - p$. So $n \, |L_n f(t) - L_n p(t)| \le 4\varepsilon$ for large $n$.
:::

## Good for proofs, poor for numbers

::: example ex:lopc-post-widder (The error for $e^{-t}$)
For $f(t) = e^{-t}$ we have $F(s) = \frac{1}{s + 1}$ and $F^{(n)}(s) = \frac{(-1)^n n!}{(s + 1)^{n+1}}$. So
$$ L_n f(t) = \Big( \frac{n/t}{1 + n/t} \Big)^{n+1} = \Big( 1 + \frac tn \Big)^{-n-1} , $$
and the limit is a well-known one. At $t = 1$:

| $n$ | $L_n f(1)$ | $L_n f(1) - e^{-1}$ | $-\frac{1}{2n} e^{-1}$ |
| --- | --- | --- | --- |
| 10 | 0.3504939 | -0.0173855 | -0.0183940 |
| 100 | 0.3660507 | -0.0018287 | -0.0018394 |

The limit is $e^{-1} = 0.3678794$. The last column is the first term of the error, $\frac1n (t f' + \frac12 t^2 f'')$. With ten times the order we gain one digit.
:::

An error of the size $\frac1n$ is one difficulty. The other is the derivative of order $n$. If $F$ is known only through its values with some error, then a numerical derivative of high order is useless. The exact value of the derivatives can come from a power series, and this is a way for some functions. For numbers we use the contour of @sec:lopc-talbot.

For proofs the formula is excellent. It shows, for example, that $f \ge 0$ on $(0, \infty)$ for a continuous $f$ whose transform satisfies $(-1)^n F^{(n)}(s) \ge 0$ for all $n$ and all large $s$. The next section asks which functions $F$ have this property.

::: pitfall pit:lopc-widder-order (The order must be large compared with $t$)
The number $L_n f(t)$ uses $F$ near the point $\frac nt$. If $\frac nt$ is not larger than $\sigma_c$, it has no sense. For $f(t) = e^{2t}$ and $t = 10$ we need $n > 20$. Here $L_n f(t) = \big( 1 - \frac{2t}{n} \big)^{-n-1}$. This is close to $e^{2t}$ only if $\frac{(2t)^2}{n} = \frac{400}{n}$ is small, so $n$ must be in the thousands.
:::

::: check chk:lopc-post-widder
1. Find $L_n f(t)$ for $f(t) = t$. Compare the error with @eq:lopc-widder-error.
2. Let $f = 0$ on $[0, 1)$ and $f = 1$ on $[1, \infty)$. What does @thm:lopc-post-widder say about $L_n f(t)$ for $t < 1$ and for $t > 1$?
3. Show with @thm:lopc-post-widder: if $f$ is continuous and bounded by $M$, then $|F^{(n)}(s)| \le \frac{M \, n!}{s^{n+1}}$. Does the direct estimate of @eq:lopc-derivative give the same bound?
:::
