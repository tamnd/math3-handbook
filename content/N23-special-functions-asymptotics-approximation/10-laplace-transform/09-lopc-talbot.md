---
title: Inversion on a better contour
---

## Why the line is slow

We want numbers $f(t)$ from a program for $F(s)$. The Bromwich integral is a poor start. On the line $|e^{st}|$ has the constant size $e^{ct}$, so only $F$ makes the integrand small. For $F(s) = \frac{1}{s^2 + 1}$, $t = 1$ and $c = 1$ the integral from $1 - 100i$ to $1 + 100i$ differs from $\sin 1$ by $4 \cdot 10^{-5}$. No rule for the numerical integration can do better on this segment.

By Cauchy's theorem we may bend the line. If its ends go to the left, then $|e^{st}| = e^{t \operatorname{Re} s}$ falls exponentially along the path, as on the loop in @sec:lopc-heat. The bent path must not cross a singular point of $F$. The idea has the name **Talbot's method** if the contour is a smooth curve that winds around the negative axis, and the integral is computed with the trapezoidal rule. @fig:lopc-talbot shows a contour of this type.

::: figure fig:lopc-talbot {fig=n23-lopc-talbot width=0.9}
The contour @eq:lopc-talbot-contour for $N = 16$ and $t = 1$ with its 16 nodes. The shades show the size of $e^{st}$, from more than 1 on the right of the imaginary axis down to less than $10^{-8}$ on the left. The nodes at the left ends contribute almost nothing. The crosses are the poles $\pm i$ of $\frac{1}{s^2 + 1}$.
:::

## A parabola and the trapezoidal rule

The simplest contour is a parabola. For $\mu > 0$ let
$$ s(u) = \mu (1 + iu)^2 = \mu (1 - u^2) + 2i\mu u \qquad (u \in \mathbb{R}) . $$ {#eq:lopc-parabola}
Let $F$ be holomorphic in the slit plane with $|F(s)| \le C$ for $|s| \ge s_1$. As in @thm:lopc-large-time we take $f(t)$ as the integral over the bent path. With $\mu > s_1$
$$ f(t) = \int_{-\infty}^\infty g(u) \, du , \qquad g(u) = \frac{1}{2\pi i} \, e^{t s(u)} F(s(u)) \, s'(u) , \qquad f(t) \approx h \sum_{k=-N}^{N} g(kh) . $$ {#eq:lopc-parabola-rule}
Why is this sum good? In the strip $|{\operatorname{Im} u}| < 1$ the number $1 + iu$ has a positive real part. So $s(u)$ stays in the slit plane, and $g$ is holomorphic there. This is the situation of @thm:eums-trapezoid-line. Let $0 < a < 1$ and $\mu (1 - a)^2 \ge s_1$. For $u = x + ib$ with $|b| \le a$ we have $|s(u)| \ge \mu (1 - a)^2$ and $\operatorname{Re} s(u) = \mu \big( (1 - b)^2 - x^2 \big)$. So
$$ |g(x + ib)| \le \frac{C \mu}{\pi} \, (2 + |x|) \, e^{\mu t (1 + a)^2 - \mu t x^2} , $$
and the error of the infinite sum is at most a constant times $\mu \, e^{\mu t (1 + a)^2 - 2\pi a/h}$, for $\mu t$ bounded from below. The terms that we leave out have the size $e^{\mu t (1 - (Nh)^2)}$.

Now $\mu$ and $h$ should depend on $N$. With
$$ h = \frac3N , \qquad \mu = \frac{\pi N}{12 t} $$ {#eq:lopc-parabola-parameters}
the first exponent is $-\frac{\pi N}{12} \big( 8a - (1 + a)^2 \big)$, and it tends to $-\frac{\pi N}{3}$ for $a \to 1$. The second is $-\frac{2\pi N}{3}$. So for a fixed $t$ the error is $O(e^{-\beta N})$ for each $\beta < \frac\pi3$. Weideman and Trefethen treat the two sides of the strip separately. In the upper half of the strip $e^{ts}$ is smaller, and in the lower half one can go beyond $\operatorname{Im} u = -1$. With this better analysis they find that the parameters @eq:lopc-parabola-parameters balance three errors of the size $e^{-2\pi N/3}$ [@weidemantrefethen2007]. So one more node on each side divides the error by about 8. In our test with $f(1) = \operatorname{erfc}(\frac12)$ and $N = 8$, that is, 17 nodes, the error was $1.1 \cdot 10^{-7}$, and $e^{-2\pi N/3}$ is $5.3 \cdot 10^{-8}$.

## Talbot's contour

Talbot used the curve $\theta \cot\theta + i\theta$ for $-\pi < \theta < \pi$, with a shift and scale factors. A version with good constants is [@trefethenweideman2014, Section 16]
$$ s(\theta) = \frac Nt \big( -0.6122 + 0.5017 \, \theta \cot(0.6407 \, \theta) + 0.2645 \, i\theta \big) , \qquad -\pi \le \theta \le \pi , $$ {#eq:lopc-talbot-contour}
with an even number $N$ of nodes at the midpoints of $N$ equal parts of $[-\pi, \pi]$:
$$ f(t) \approx \frac{1}{iN} \sum_{k=0}^{N-1} e^{s(\theta_k) t} F(s(\theta_k)) \, s'(\theta_k) , \qquad \theta_k = -\pi + \frac{(2k + 1)\pi}{N} . $$ {#eq:lopc-talbot-rule}
The contour is finite. Its ends have the real part $-1.358 \, \frac Nt$, so the part that is missing is of the size $e^{-1.36 N}$. The constants are chosen such that, for an $F$ with all singularities on the negative real axis, the error of the trapezoidal rule has this size too. For a real $f$ the nodes come in conjugate pairs, and $\frac N2$ values of $F$ are enough.

```go file=examples/N23/laplace/talbot.go region=talbot
sum := 0.0
for k := 0; k < n; k++ {
    th := -math.Pi + float64(2*k+1)*math.Pi/float64(n)
    sin, cos := math.Sincos(0.6407 * th)
    cot := cos / sin
    s := complex(r*(-0.6122+0.5017*th*cot), r*0.2645*th)
    ds := complex(r*0.5017*(cot-0.6407*th/(sin*sin)), r*0.2645)
    sum += imag(cmplx.Exp(s*complex(t, 0)) * F(s) * ds)
}
return sum / float64(n)
```

Here `r` is $\frac Nt$, and $f$ is real, so we need only the real part of @eq:lopc-talbot-rule.

::: example ex:lopc-talbot (Two transforms at $t = 1$)
We take $\frac{1}{s^2 + 1}$, with $f(1) = \sin 1 = 0.8414709848$, and $\frac1s e^{-\sqrt s}$, with $f(1) = \operatorname{erfc}(\frac12) = 0.4795001222$ (@prop:lopc-heat). The table has the error of @eq:lopc-talbot-rule, approximation minus value, in arithmetic with 40 digits.

| $N$ | error for $\frac{1}{s^2 + 1}$ | error for $\frac1s e^{-\sqrt s}$ |
| --- | --- | --- |
| 8 | $-1.7 \cdot 10^{-2}$ | $-3.9 \cdot 10^{-5}$ |
| 16 | $5.4 \cdot 10^{-6}$ | $-7.9 \cdot 10^{-10}$ |
| 24 | $1.2 \cdot 10^{-10}$ | $-1.6 \cdot 10^{-14}$ |
| 32 | $-1.7 \cdot 10^{-13}$ | $-3.5 \cdot 10^{-19}$ |

In the second error column 8 more nodes divide the error by a factor between $4 \cdot 10^4$ and $5 \cdot 10^4$. This agrees with $e^{1.36 \cdot 8} \approx 5 \cdot 10^4$. The first error column is worse, because the poles $\pm i$ are not on the negative axis. The contour has the size $\frac Nt$, and for small $N$ the poles are close to it, compared with this size.
:::

What happens in ordinary arithmetic with 53 binary digits? The largest term has the size $e^{0.17 N}$, because the contour crosses the real axis at $0.1708 \, \frac Nt$. So the rounding error grows with $N$. With our program the error for $\frac{1}{s^2 + 1}$ was below $10^{-12}$ in modulus at $N = 32$ and at $N = 48$, and it was $4 \cdot 10^{-9}$ at $N = 128$. These are observations, and other machines can give other digits. About 24 to 32 nodes are a good choice in this arithmetic, and more nodes do harm.

::: pitfall pit:lopc-talbot-poles (All singular points must be on the left side)
The contour depends on $t$. In the variable $z = st$ it is fixed, and it crosses the imaginary axis at $\pm 0.3268 \, i N$. The poles $\pm i$ of $\frac{1}{s^2 + 1}$ are the points $\pm it$ in this variable. So for $t > 0.3268 \, N$ they lie on the wrong side, and the rule computes the integral without them. With $N = 24$:

| $t$ | result | $\sin t$ |
| --- | --- | --- |
| 1 | 0.841471 | 0.841471 |
| 5 | -0.957206 | -0.958924 |
| 10 | 0.021314 | -0.544021 |
| 30 | -0.000000 | -0.988032 |

The last result is small and looks like a decay, but it is wrong. At $t = 30$ one needs $N \ge 92$ for the poles to be on the left side, and then rounding takes the digits. For such an $F$ use the residues at the poles, or a shift of the contour.
:::

A second value of $N$ is a good test, since the contour changes with $N$. For $t = 10$ the values with 24 and 32 nodes are $0.0213$ and $-0.2236$, so the result cannot be trusted. For $t = 30$ this test does not help: both results are close to 0. So one has to know where $F$ is singular.

::: check chk:lopc-talbot
1. Which $N$ do you need so that the poles of $\frac{1}{s^2 + 4}$ lie to the left of the contour @eq:lopc-talbot-contour at $t = 3$?
2. For $F(s) = \frac{1}{s - 2}$ and $t = 1$ the point $s = 2$ must lie to the left of the contour too. For which $N$ is this so? What can you do if $F(s) = \frac{1}{s - 50}$?
3. Why does the method not work for $F(s) = \frac{1 - e^{-s}}{s}$ and $t < 1$, although this $F$ is entire?
:::
