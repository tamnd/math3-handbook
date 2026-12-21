---
title: Three questions
---

Chapters 1 and 2 built the theory of Fourier series: the coefficients, their decay, convolution, and the means that converge. This chapter uses the theory on three old questions and on one famous function. Each question has a short answer that we state now and prove later.

## Curves of given length

A closed curve of length $L$ encloses a region of area $A$. Which curve makes $A$ largest? Scaling a curve by $c$ multiplies $L$ by $c$ and $A$ by $c^2$, so the ratio $4\pi A/L^2$ does not depend on the size. For a circle of radius $r$ it is $4\pi \cdot \pi r^2/(2\pi r)^2 = 1$. For the regular polygon with $n$ sides it is $\frac{\pi}{n} \cot \frac{\pi}{n}$, which is $0.78540$ for the square, $0.90690$ for the hexagon and $0.97705$ for $n = 12$. The values grow toward $1$ but stay below it.

The answer is the circle: every closed curve that does not cross itself has $4\pi A \le L^2$, with equality only for the circle. This is the isoperimetric inequality. Section 4.3 proves it for curves of class $C^1$. The proof writes the curve as a complex function of period $2\pi$, expresses $L$ and $A$ through its Fourier coefficients, and compares two sums term by term. The comparison rests on Wirtinger's inequality, the subject of Section 4.2.

## Multiples of the square root of two

The numbers $n\sqrt2$ are $1.41421$, $2.82843$, $4.24264$, $5.65685$, $7.07107$ for $n = 1, \dots, 5$. Keep only the fractional parts: $0.41421$, $0.82843$, $0.24264$, $0.65685$, $0.07107$. They jump around $[0, 1)$ with no visible pattern. Count how many of the first $N$ of them fall in $[0, \frac12)$. For $N = 100$, $1000$ and $10000$ the counts are $51$, $501$ and $5002$, close to half each time. @fig:fwrk-weyl sorts the fractional parts into ten bins of width $0.1$. For $N = 10000$ every bin holds between $998$ and $1002$ of them.

::: figure fig:fwrk-weyl {fig=n8-fwrk-weyl panels=3 width=1.0}
The fractional parts of $n\sqrt2$, $n = 1, \dots, N$, in ten bins of width $0.1$, as the count of each bin divided by $N/10$. (a)~$N = 100$: the counts are between $9$ and $11$. (b)~$N = 1000$: between $99$ and $101$. (c)~$N = 10000$: between $998$ and $1002$.
:::

A sequence with this property, where each interval gets its fair share of the terms, is called uniformly distributed modulo $1$. Section 4.4 proves Weyl's criterion: the sequence $x_n$ has this property exactly when the averages of $e^{2\pi i k x_n}$ tend to $0$ for every integer $k \ne 0$. For $x_n = n\alpha$ the averages are geometric sums, and the criterion holds exactly when $\alpha$ is irrational. The same theorem explains why $30.1$ percent of the powers $2^n$ begin with the digit $1$.

## Heat in a ring

Chapter 1 began with the temperature $u(\theta, t)$ of a thin ring, which obeys @eq:fser-heat, $u_t = u_{\theta\theta}$. Each wave $e^{in\theta}$ decays at its own rate $e^{-n^2 t}$. So the temperature that starts as $f$ should be
$$ u(\theta, t) = \sum_{n \in \mathbb{Z}} \hat f(n) e^{-n^2 t} e^{in\theta} . $$ {#eq:fwrk-heat-series}
Start with the square wave $w$, equal to $1$ on $(0, \pi)$ and $-1$ on $(-\pi, 0)$, as in Chapter 2. Its series has the terms $\frac{4}{\pi k} \sin k\theta$ for odd $k$. At $\theta = \frac{\pi}{2}$ the temperature is $0.99911$ at $t = 0.1$ and $0.46835$ at $t = 1$. The second value is close to $\frac{4}{\pi} e^{-1} = 0.46840$, the contribution of the slowest wave, since the next wave has decayed by the factor $e^{-9}$.

Three things need proof. The series converges and solves the equation for $t > 0$, although the square wave has jumps. As $t \to 0$ the temperature returns to $f$. And the temperature never leaves the range of $f$. Sections 4.5 and 4.6 prove all three, and write $u$ as the convolution of $f$ with a good kernel, the heat kernel on the circle.

## The plan

Section 4.2 proves Wirtinger's inequality by Parseval's identity, and Section 4.3 derives the isoperimetric inequality from it. Section 4.4 proves Weyl's criterion with Fejér's theorem and applies it. Sections 4.5 and 4.6 treat the heat equation and its kernel. Section 4.7 returns to the Weierstrass function of N3 and shows, with the de la Vallée Poussin kernel, that some of these functions have no derivative at any point. Section 4.8 compares Section 4.4 with the proof of Weyl's theorem by ergodic theory in N10.

::: check chk:fwrk-examples
1. Compute $\frac{\pi}{n} \cot \frac{\pi}{n}$ for $n = 3$, the equilateral triangle, and check it against $4\pi A/L^2$ computed from the side.
2. Which of the five fractional parts listed above lie in $[0, \frac12)$?
3. Use @eq:fwrk-heat-series to find the temperature when $f(\theta) = \cos\theta$.
:::
