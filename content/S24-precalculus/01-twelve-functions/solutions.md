---
title: Solutions
---

## Check yourself

::: answer chk:twf-powers
1. For $x = 0.3$: $x^4 = 0.0081 < x^3 = 0.027 < x = 0.3$. For $x = 3$: $x = 3 < x^3 = 27 < x^4 = 81$.
2. $x^3 - x = x(x - 1)(x + 1)$, so $x^3 = x$ exactly for $x = -1$, $0$ and $1$. These are the three points where the graphs of $x$ and $x^3$ meet in @fig:twf-powers.
3. $\frac{1}{(-x)^2} = \frac{1}{x^2}$, so it is even. The domain is $x \ne 0$. The range is $y > 0$: each $y > 0$ is the value at $x = \frac{1}{\sqrt{y}}$.
4. For $x > 0$, divide by $\sqrt{x}$: $\sqrt{x} > x$ means $1 > \sqrt{x}$, that is, $x < 1$. So $\sqrt{x} > x$ exactly for $0 < x < 1$. At 0 and at 1 the two are equal.
:::

::: answer chk:twf-exp-log
1. $x = \ln 5 \approx 1.609$ and $x = e^{-2} \approx 0.135$.
2. $L(3) = \frac{1}{1 + e^{-3}} \approx 0.9526$ and $L(-3) = \frac{1}{1 + e^{3}} \approx 0.0474$. The sum is $1.0000$.
3. Multiply the numerator and the denominator of $\frac{1}{1 + e^{-x}}$ by $e^x$, and use $e^x e^{-x} = 1$.
4. $N(t) = 900$ means $1 + 999 e^{-t} = \frac{10}{9}$, so $999 e^{-t} = \frac{1}{9}$ and $e^t = 8991$. So $t = \ln 8991 \approx 9.1$ days.
:::

::: answer chk:twf-waves
1. $x = -\frac{3\pi}{2}$, $-\frac{\pi}{2}$, $\frac{\pi}{2}$ and $\frac{3\pi}{2}$.
2. The amplitude is 2 and the period is $\frac{2\pi}{3}$. The zeros: $3x = \frac{\pi}{2} + k\pi$, so $x = \frac{\pi}{6} + \frac{k\pi}{3}$ for whole numbers $k$.
3. Put $x - \frac{\pi}{2}$ in place of $x$ in @prop:twf-shift: $\cos\left(x - \frac{\pi}{2}\right) = \sin x$. Cosine is even, so $\cos\left(x - \frac{\pi}{2}\right) = \cos\left(\frac{\pi}{2} - x\right)$.
:::

::: answer chk:twf-corners-steps
1. $\lfloor 3.99 \rfloor = 3$, $\lfloor -3.99 \rfloor = -4$, $\lfloor \pi \rfloor = 3$ and $\lfloor -\pi \rfloor = -4$.
2. $-2 \le x < -1$: on the number line, a filled dot at $-2$, a hollow dot at $-1$ and the segment between them.
3. $x - 1 = 3$ or $x - 1 = -3$, so $x = 4$ or $x = -2$.
4. For 59 g: $1.20 \times (\lfloor 2.95 \rfloor + 1) = 1.20 \times 3 = 3.60$ euros. For 61 g: $1.20 \times (\lfloor 3.05 \rfloor + 1) = 4.80$ euros.
:::

::: answer chk:twf-features
1. $x^2$, $\sqrt{x}$, $e^x$ and $|x|$. All four are at least 0. The floor function is bounded neither above nor below.
2. $x$, $x^3$ and $\ln x$.
3. $|x|$.
4. Yes. Since $1 + x^2 \ge 1$, we get $0 < \frac{1}{1 + x^2} \le 1$. The graph lies in the band $0 \le y \le 1$.
:::

## Exercises

::: solution exr:twf-sketch
Compare each sketch with the graphs in @sec:twf-powers to @sec:twf-corners-steps. Good exact points: $(1, 1)$ on $x$, $x^2$, $x^3$, $\frac{1}{x}$ and $\sqrt{x}$; $(0, 1)$ on $e^x$; $(1, 0)$ on $\ln x$; $(\frac{\pi}{2}, 1)$ on $\sin x$; $(0, 1)$ on $\cos x$; $(-1, 1)$ on $|x|$; $(1.5, 1)$ on $\lfloor x \rfloor$; $(0, \frac{1}{2})$ on $L$.
:::

::: solution exr:twf-order
(a) $x^3 = 0.125 < x^2 = 0.25 < x = 0.5 < \sqrt{x} \approx 0.707 < \frac{1}{x} = 2$. (b) $\frac{1}{x} = 0.5 < \sqrt{x} \approx 1.414 < x = 2 < x^2 = 4 < x^3 = 8$.
:::

::: solution exr:twf-parity
(a) Even: $(-x)^4 = x^4$. (b) Odd: $(-x)^5 - (-x) = -(x^5 - x)$. (c) Neither: the value at 1 is 2 and the value at $-1$ is 0. (d) Even: $(-x)\sin(-x) = (-x)(-\sin x) = x \sin x$. (e) Even: replacing $x$ by $-x$ swaps the two terms. (f) Even, since $|-x| = |x|$.
:::

::: solution exr:twf-domains
(a) Domain $x \ge 3$, range $y \ge 0$. (b) Domain $x > -2$, range all real numbers. (c) Domain $x \ne 1$, range $y \ne 0$. (d) Domain all real numbers, range $y > 1$.
:::

::: solution exr:twf-exp-log-values
$e^{\ln 7} = 7$ and $\ln(e^{-3}) = -3$. From $e^{2x} = 9$: $2x = \ln 9$, so $x = \ln 3 \approx 1.099$. From $\ln x = 3$: $x = e^3 \approx 20.09$.
:::

::: solution exr:twf-floor-values
$\lfloor 7.5 \rfloor = 7$, $\lfloor -7.5 \rfloor = -8$, $\lfloor \sqrt{50} \rfloor = 7$ since $49 < 50 < 64$, and $\lfloor -e \rfloor = -3$ since $e \approx 2.718$. $\lfloor 2x \rfloor = 3$ means $3 \le 2x < 4$, that is, $1.5 \le x < 2$.
:::

::: solution exr:twf-waves-values
(a) Amplitude 4, period $4\pi$, zeros $x = 2k\pi$. (b) Amplitude 1, period 2, zeros $x = \frac{1}{2} + k$, for whole numbers $k$.
:::

::: solution exr:twf-logistic-values
$e^{-\ln 3} = \frac{1}{3}$, so $L(\ln 3) = \frac{1}{1 + \frac13} = \frac{3}{4}$. $e^{\ln 3} = 3$, so $L(-\ln 3) = \frac{1}{4}$. The sum is 1, as @prop:twf-logistic says.
:::

::: solution exr:twf-news
$N(0) = \frac{500}{125} = 4$. Half of the people know the news when $124 e^{-t} = 1$, that is, at $t = \ln 124 \approx 4.8$ hours. As $t$ grows, $e^{-t}$ comes close to 0, so $N(t)$ comes close to 500.
:::

::: solution exr:twf-power-four
For $0 < x < 1$, multiply $x < 1$ by $x^3 > 0$: $x^4 < x^3$. In general $x^4 - x^3 = x^3(x - 1)$. This is positive when $x^3$ and $x - 1$ have the same sign: for $x > 1$ and for $x < 0$.
:::

::: solution exr:twf-unbounded
Let $M$ be any number, and let $K = |M| + 1$, so $K > M$ and $-K < M$. At $x = K^2$ we get $\sqrt{x} = K > M$, so no $M$ is an upper bound of $\sqrt{x}$. At $x = \frac{1}{K}$ we get $\frac{1}{x} = K > M$, and at $x = -\frac{1}{K}$ we get $\frac{1}{x} = -K < M$. So no $M$ is an upper bound or a lower bound of $\frac{1}{x}$.
:::

::: solution exr:twf-bounded-sum
$|\sin x + \cos x| \le |\sin x| + |\cos x| \le 2$, so $\sin x + \cos x$ is bounded. The function $x \sin x$ is not bounded: at $x = \frac{\pi}{2} + 2k\pi$ its value is $\frac{\pi}{2} + 2k\pi$, which passes every bound as $k$ grows. At $x = \frac{3\pi}{2} + 2k\pi$ its value is $-\left(\frac{3\pi}{2} + 2k\pi\right)$, so it is not bounded below either.
:::

::: solution exr:twf-name
(a) $\sin x$. The cosine is even and the logistic function is not odd. (b) $\ln x$. (c) $\lfloor x \rfloor$. (d) $e^x$. The reciprocal is never zero too, but it also takes negative values.
:::

::: hint exr:twf-logistic-inverse
Write $1 + e^{-x} = \frac{1}{y}$ and take the logarithm at the end.
:::

::: solution exr:twf-logistic-inverse
From $y = \frac{1}{1 + e^{-x}}$ we get $1 + e^{-x} = \frac{1}{y}$, so $e^{-x} = \frac{1 - y}{y}$. This is positive since $0 < y < 1$. Taking logarithms, $-x = \ln \frac{1 - y}{y}$, so $x = \ln \frac{y}{1 - y}$. The inverse has the domain $0 < y < 1$, the range of $L$, and its range is all real numbers, the domain of $L$.
:::

::: hint exr:twf-ceiling
For (a), let $n = \lfloor -x \rfloor$ and write $n \le -x < n + 1$. Multiply by $-1$. For (b), a weight $w$ with $20(k - 1) < w \le 20k$ starts $k$ blocks.
:::

::: solution exr:twf-ceiling
(a) Let $n = \lfloor -x \rfloor$. Then $n \le -x < n + 1$, so $-n - 1 < x \le -n$. The whole number $-n$ is at least $x$, and the next smaller whole number $-n - 1$ is less than $x$. So $-n$ is the smallest whole number that is at least $x$, that is, $\lceil x \rceil = -n = -\lfloor -x \rfloor$. (b) If $20(k - 1) < w \le 20k$, the letter starts $k$ blocks. Dividing by 20 gives $k - 1 < \frac{w}{20} \le k$, so $k = \lceil \frac{w}{20} \rceil$ and the price is $1.20 \lceil \frac{w}{20} \rceil$. For $w = 40$ this gives $2.40$ euros. If $w$ is not a multiple of 20, then $\lceil \frac{w}{20} \rceil = \lfloor \frac{w}{20} \rfloor + 1$, and the formula agrees with @ex:twf-postage.
:::

::: hint exr:twf-frac-part
Write $x = n + t$ with $n = \lfloor x \rfloor$. Then $0 \le t < 1$ by @prop:twf-floor.
:::

::: solution exr:twf-frac-part
The graph is a saw: on each interval $n \le x < n + 1$ it is the segment from $(n, 0)$ up to $(n + 1, 1)$, with a filled dot at the left end and a hollow dot at the right end. By @prop:twf-floor, $0 \le x - \lfloor x \rfloor < 1$, and every $t$ with $0 \le t < 1$ is the value at $x = t$. So the range is $0 \le y < 1$, and the function is bounded. Since $\lfloor x + 1 \rfloor = \lfloor x \rfloor + 1$, the value at $x + 1$ equals the value at $x$: the period is 1.
:::

::: hint exr:twf-sin-x
For $|x| \ge 1$ use $|\sin x| \le 1$. For $0 < x < 1$ compare the height of the point $(\cos x, \sin x)$ with the arc of length $x$ from $(1, 0)$ to that point.
:::

::: solution exr:twf-sin-x
For $|x| \ge 1$: $|\sin x| \le 1 \le |x|$. At $x = 0$ both sides are 0. Let $0 < x < 1$, and let $P = (\cos x, \sin x)$ on the unit circle. Since $x < \frac{\pi}{2}$, $P$ lies in the first quarter, and $\sin x$ is the distance from $P$ to the $x$-axis. This distance is at most the length of the chord from $(1, 0)$ to $P$. The chord is at most the arc from $(1, 0)$ to $P$, which has length $x$. So $\sin x \le x$. For $-1 < x < 0$, apply this to $-x$ and use that sine is odd.
:::

::: hint exr:twf-hermite
Write $x = n + t$ with $n = \lfloor x \rfloor$ and $0 \le t < 1$. Treat the cases $t < \frac{1}{2}$ and $t \ge \frac{1}{2}$ apart.
:::

::: solution exr:twf-hermite
Write $x = n + t$ with $n = \lfloor x \rfloor$ and $0 \le t < 1$. For a whole number $n$, $\lfloor n + s \rfloor = n + \lfloor s \rfloor$. If $0 \le t < \frac{1}{2}$, then $0 \le 2t < 1$ and $\frac12 \le t + \frac12 < 1$. So $\lfloor 2x \rfloor = 2n$, and the right side is $n + n = 2n$. If $\frac{1}{2} \le t < 1$, then $1 \le 2t < 2$ and $1 \le t + \frac{1}{2} < \frac32$. So $\lfloor 2x \rfloor = 2n + 1$, and the right side is $n + (n + 1) = 2n + 1$.
:::

::: hint exr:twf-reciprocal-close
The square of the distance from $(x, \frac{1}{x})$ to the origin is $x^2 + \frac{1}{x^2}$. Write it as a square plus a number.
:::

::: solution exr:twf-reciprocal-close
The square of the distance is $x^2 + \frac{1}{x^2} = \left(x - \frac{1}{x}\right)^2 + 2 \ge 2$. Equality holds exactly when $x = \frac{1}{x}$, that is, $x^2 = 1$. So the closest points are $(1, 1)$ and $(-1, -1)$, at the distance $\sqrt{2}$, and every other point of the graph is farther away.
:::
