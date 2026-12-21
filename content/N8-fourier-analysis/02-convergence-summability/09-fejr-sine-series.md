---
title: "Link: sine series in N4"
---

This section applies the tests of this chapter to the sine series of N4. The later chapters do not depend on it.

## Sine series and boundary value problems {#sec:fejr-link-n4 link=N4}

N4 Chapter 7 found the eigenfunctions $\sin n\pi t$ of $-y'' = \lambda y$ on $[0, 1]$ with the Dirichlet conditions $y(0) = y(1) = 0$ (@prop:bvp-dirichlet-eigen). It expanded functions in them, with the coefficients
$$ b_n = 2 \int_0^1 f(t) \sin n\pi t \, dt , $$
and it assumed the convergence of the series, as for the parabola $t(1 - t)$ of @ex:bvp-sine-series. N4 Chapter 8 then proved the convergence for the eigenfunctions of any regular Sturm-Liouville problem (@thm:strm-expansion). For a continuous $f$ the series converges in the mean square norm, and it converges uniformly when $f$ is of class $C^2$ and meets the boundary conditions.

The sine series is a Fourier series. Let $f$ be integrable on $[0, 1]$, and let $g$ be the function of period $2\pi$ that is odd and equals $f(\theta / \pi)$ for $0 < \theta < \pi$. Since $g$ is odd, $\hat g(n) = -\frac{i}{\pi} \int_0^\pi f(\theta / \pi) \sin n\theta \, d\theta = -\frac{i}{2} b_n$, and $\hat g(-n) = -\hat g(n)$. So
$$ S_N g(\pi t) = \sum_{n=1}^{N} b_n \sin n\pi t , $$ {#eq:fejr-sine-series}
and every result of this chapter applies to the sine series through $g$. Three consequences follow.

First, let $f$ have bounded variation on $[0, 1]$; a piecewise monotone $f$ is an example. Then $g$ has bounded variation on the circle, and by @thm:fejr-jordan the sine series converges at every $t \in (0, 1)$ to $\frac12 \big( f(t+) + f(t-) \big)$. At $t = 0$ and $t = 1$ it converges to $0$, since $g(0+) + g(0-) = f(0+) - f(0+) = 0$ and $g(\pi+) + g(\pi-) = -f(1-) + f(1-) = 0$, whatever the values $f(0)$ and $f(1)$. The series always meets the Dirichlet conditions, even when $f$ does not.

Second, let $f$ be continuous on $[0, 1]$ with $f(0) = f(1) = 0$. Then $g$ is continuous on the circle, and by @thm:fejr-fejer the Fejér means of the sine series converge to $f$ uniformly. No derivative of $f$ is needed. If in addition $f$ is piecewise smooth, then $\sum |b_n| < \infty$, by the argument of Section 2.7, and the series itself converges uniformly. Part 3 of @thm:strm-expansion asked for $C^2$.

Third, if $f(0+) \ne 0$, the function $g$ jumps at $0$ by $2 f(0+)$, and the Gibbs phenomenon of Section 2.7 appears at the end of the interval. The simplest case is $f = 1$. Then $b_n = \frac{4}{n\pi}$ for odd $n$ and $0$ for even $n$, and $g$ is the square wave: the sine series is @eq:fejr-square-sum at $\theta = \pi t$. It converges to $1$ at each $t \in (0, 1)$ and to $0$ at the ends, and its partial sums $S_N$ rise to $1.17898$ near $t = 0$ as $N$ grows. The constant $1$ does not meet the Dirichlet conditions, and part 3 of @thm:strm-expansion does not apply. Part 2 does, and gives only convergence in the mean square.

For the parabola of @ex:bvp-sine-series, $f(0) = f(1) = 0$ and $f$ is smooth, so Dini's test, the Dirichlet-Jordan test and Fejér's theorem all apply, and the coefficients $b_n$ of size $n^{-3}$ give uniform convergence directly. The tests of this chapter matter for the data that N4 could not treat: a temperature with a jump, or a string plucked into a corner.
