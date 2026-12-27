---
title: The best line for the exponential function
---

## Three signs

We look for the line that approximates $e^x$ best on $[-1, 1]$. The graph is convex, so a good line cuts it twice. The error $e^x - c - sx$ is then largest at the two ends and has its least value in between.

Take the slope of the chord, $s = \frac{e - e^{-1}}{2} = \sinh 1$. The errors at $-1$ and at $1$ are then equal, and both are $\cosh 1 - c$. The derivative $e^x - s$ is zero at $t = \ln s = 0.161439$, and there the error is $s - c - s \ln s$. We choose $c$ so that the two numbers differ only in the sign:
$$ c = \tfrac12 \big( \cosh 1 + s - s \ln s \big) = 1.264279 , \qquad d = \cosh 1 - c = \tfrac12 \big( e^{-1} + \sinh 1 \ln \sinh 1 \big) = 0.278802 . $$
The error has the values $d$, $-d$, $d$ at the points $-1$, $t$, $1$, and it stays between $-d$ and $d$.

Can another line $q$ do better? Let $p(x) = c + sx$ and suppose that $|e^x - q(x)| < d$ at the three points. Then $q - p = (e^x - p) - (e^x - q)$ has the signs of $e^x - p$ there, so the signs $+$, $-$, $+$. A line cannot do this. So $p$ is the best line, and $E_1(e^x) = 0.278802$.

This short proof used three facts: an error with alternate signs at three points, the size of the error there, and a property of lines. A line that is not 0 has at most one zero. For $\mathcal{P}_n$ the same proof works with $n + 2$ points. It gives $E_2(e^x) = 0.0450174$ with the four points of @fig:chba-exponential.

## What we ask

N3 proves that a best polynomial exists (@prop:sw-best-exists) and that its error takes its extreme values with alternate signs (@thm:sw-equioscillation). Three questions remain.

1. *Is the best approximation unique?* For polynomials it is, and @exr:sw-unique has a proof. For the multiples of $x$ on $[0, 1]$ it is not, as we show in the next section. Which spaces have this property?
2. *Do the alternate signs belong to polynomials only?* We used that a line has few zeros and that $[-1, 1]$ has an order. Trigonometric polynomials on a circle and sums of exponential functions have few zeros too.
3. *How does one compute the best approximation?* The line was easy, because we knew where the error is extreme. In general the points and the polynomial have to be found together. N3 has an algorithm for this (@alg:sw-remez), but no proof that it converges.

Haar answered the first question in 1918 with a condition on zeros [@haar1918]. We begin with it.

::: check chk:chba-opening
1. Why does the best line for $e^x$ on $[-1, 1]$ have the slope of the chord?
2. A line $q$ has the errors $0.3$, $-0.25$, $0.27$ at three points $x_0 < x_1 < x_2$ of $[-1, 1]$. What does this tell you about $E_1(e^x)$?
:::
