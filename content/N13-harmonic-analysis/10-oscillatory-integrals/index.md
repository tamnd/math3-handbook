---
title: Oscillatory integrals and stationary phase
---

The numbers $e^{i\lambda x^2}$ have the modulus $1$. For large $\lambda$ they turn fast, and their integral over $[-1, 1]$ is small. How small is it, and which part of the interval gives most of it?

@fig:hos-opening shows the partial integrals as a curve in the complex plane. The curve is almost straight near $x = 0$, and it winds up at both ends.

::: figure fig:hos-opening {fig=n13-hos-opening width=0.8}
The points $\int_0^u e^{it^2} \, dt$ for $-6 \le u \le 6$. The curve has speed $1$ and turns faster and faster. It winds around the two points $\pm \frac{\sqrt\pi}{2} \, e^{i\pi/4}$. The distance of these points is $\sqrt\pi$.
:::

With $t = \sqrt\lambda \, x$ this curve gives the integral over $[-1, 1]$: it is about $\sqrt{\pi/\lambda} \, e^{i\pi/4}$, and almost all of it comes from an interval of length about $\lambda^{-1/2}$ around the point where the derivative of $x^2$ is $0$. This chapter makes this precise, first on the line and then in $\mathbb{R}^n$. The same principle gives the decay of the Fourier transform of a sphere, the number of integer points in a large disc, and a maximal theorem for means over spheres.

## Goals

After this chapter you can:

- show that an integral with no critical point of the phase falls faster than each power of $\frac1\lambda$;
- bound an integral by van der Corput's lemma from one derivative of the phase;
- compute the main term from the critical points, on the line and in $\mathbb{R}^n$;
- find the decay of the Fourier transform of a measure on a curved surface;
- count integer points in a disc with an error $O(R^{2/3})$;
- bound oscillating operators on $L^2$;
- prove the maximal theorem for spheres in $\mathbb{R}^n$ for $n \ge 3$.

## Prerequisites

You need the Fourier transform and Poisson summation of N8 (@thm:plch-plancherel, @thm:psum-lattice) and the change of variables in $\mathbb{R}^n$. From this book you need @thm:hmx-majorant, @thm:hip-marcinkiewicz and the cutoff functions of @eq:hlp-cutoff.

The letter $\lambda$ is a large positive parameter. A smooth function has derivatives of all orders, and $C_c^\infty(U)$ is the space of the smooth functions with compact support in the open set $U$. The Fourier transform is $\hat f(\xi) = \int f(x) \, e^{-2\pi i x \cdot \xi} \, dx$. For $g$ on $\mathbb{R}^n$ and $t > 0$ we write $g_t(x) = t^{-n} g(\frac xt)$. All integrals converge absolutely, unless the text calls them improper. The letter $C$ is a constant that can change from line to line, but it never depends on $\lambda$.
