---
title: Where does the integral live?
---

## One peak

Let
$$ I_n = \int_{-1}^{1} (1 - t^2)^n \, dt , \qquad n = 1, 2, 3, \dots $$ {#eq:sdpt-peak}
The integrand is 1 at $t = 0$, and it is smaller everywhere else. For a large $n$ it is almost 0 except near $t = 0$, and @fig:sdpt-peak shows this. How wide is the peak? For small $t$ we have $(1 - t^2)^n \approx e^{-nt^2}$, so the scale of $t$ is $\frac{1}{\sqrt n}$. We put $t = \frac{s}{\sqrt n}$:
$$ \sqrt n \, I_n = \int_{-\sqrt n}^{\sqrt n} \Big( 1 - \frac{s^2}{n} \Big)^n \, ds . $$
For a fixed $s$ the integrand tends to $e^{-s^2}$. Since $1 - u \le e^{-u}$, it is at most $e^{-s^2}$. By dominated convergence (@thm:mct-dominated) and @thm:gaussian-integral we find
$$ \sqrt n \, I_n \to \int_{-\infty}^{\infty} e^{-s^2} \, ds = \sqrt \pi , \qquad I_n \sim \sqrt{\frac{\pi}{n}} . $$ {#eq:sdpt-peak-limit}

| $n$ | $I_n$ | $\sqrt{\pi/n}$ | Part of $I_n$ from $\lvert t \rvert \le 2/\sqrt n$ |
| --- | --- | --- | --- |
| $10$ | $0.540520$ | $0.560499$ | $99.91\%$ |
| $100$ | $0.176584$ | $0.177245$ | $99.59\%$ |
| $1000$ | $0.0560289$ | $0.0560499$ | $99.54\%$ |

The last column tends to $\operatorname{erf}(2) = 0.99532$ (@def:gmfn-erf). So the integral lives in a zone with a width of order $\frac{1}{\sqrt n}$ around the maximum. In this zone we replace the exponent by its first terms, and outside it we need only a bound. This is the idea of the whole chapter.

## Three kinds of exponent

Write $(1 - t^2)^n = e^{-n \varphi(t)}$ with $\varphi(t) = -\ln(1 - t^2)$. The integrals of this chapter have the form $\int g \, e^{xf}$ with a large real number $x$. There are three cases.

1. *The exponent is real:* $f = -\varphi$ with a real function $\varphi$. The integral lives near the minimum of $\varphi$. This is Laplace's method (@sec:sdpt-laplace).
2. *The exponent is imaginary:* $f = i\varphi$. Now $|e^{ix\varphi}| = 1$ everywhere, and no point is larger than another one. But where $\varphi$ changes fast, the positive and the negative parts of the wave cancel. What is left comes from the points with $\varphi' = 0$ and from the end points (@sec:sdpt-stationary).
3. *The exponent is complex and holomorphic.* Then Cauchy's theorem lets us move the path. A good path makes the problem look like the first case (@sec:sdpt-paths).

::: example ex:sdpt-shift (A good path and a bad path)
Let $x > 0$ and $K(x) = \int_{-\infty}^{\infty} e^{x(-t^2/2 + it)} \, dt$. On the real line the modulus of the integrand is $e^{-xt^2/2}$, so it is 1 at $t = 0$. But $-\frac{t^2}2 + it = -\frac12 (t - i)^2 - \frac12$. We move the path to the line $t = s + i$ with real $s$. The vertical sides of the rectangle with the real parts $\pm R$ contribute at most $e^{-xR^2/2 + x/2} \to 0$ each, since $-\operatorname{Re} \frac{t^2}{2} - \operatorname{Im} t \le \frac{1 - R^2}{2}$ there. So
$$ K(x) = e^{-x/2} \int_{-\infty}^{\infty} e^{-xs^2/2} \, ds = \sqrt{\frac{2\pi}{x}} \; e^{-x/2} . $$
For $x = 20$ this is $2.54 \cdot 10^{-5}$. On the real line numbers of size 1 cancel to this small rest, so a sum of values with 5 digits gives nothing useful. On the line through $i$ the integrand is positive up to a constant factor, and nothing cancels. The point $t = i$ is the zero of the derivative of $-\frac{t^2}2 + it$.
:::

::: check chk:sdpt-opening
1. Which part of $(1 - t^2)^{10000}$ do you need for the integral over $[-1, 1]$ with a relative error below $1\%$?
2. The function $(1 - t^4)^n$ has its maximum at $t = 0$ too. What is the width of its peak?
3. In which of the three cases is $\int_0^1 \cos(xt^2) \, dt$?
:::
