---
title: "Fourier multipliers and the Mikhlin theorem"
---

Multiply the Fourier transform of $f$ by a bounded function $m$, and transform back. The result $T_m f$ is a function in $L^2$ whenever $f$ is, and $\lVert T_m f \rVert_2 \le \sup |m| \, \lVert f \rVert_2$. For $p = 2$ only the size of $m$ counts. @fig:hml-opening shows three functions $m$ of modulus at most $1$: the sign of $\xi$, the wave $e^{i\xi^2}$, and the indicator function of a disc.

::: figure fig:hml-opening {fig=n13-hml-opening width=0.95}
Three symbols of modulus at most $1$. Left: $\operatorname{sgn} \xi$ on the line. Middle: the real part of $e^{i\xi^2}$, and its imaginary part (dashed). Right: the indicator function of the unit disc in the plane.
:::

Take $1 < p < \infty$ and $p \ne 2$. The first symbol gives a bounded operator on $L^p$, because it is $i$ times the symbol of the Hilbert transform. The second does not, although it is smooth and has modulus $1$. It moves the part of $f$ with frequencies near $\xi$ by a distance that grows with $|\xi|$, and so it spreads a narrow function over a long interval. The third looks harmless, but it defeats every tool of this chapter: its operator is unbounded too, and the proof needs the sets of Chapter 12.

So the question is which properties of $m$ decide if $T_m$ is bounded on $L^p$. The answer of this chapter compares $m$ on the octaves $2^j \le |\xi| < 2^{j+1}$. If the change of $m$ over each octave is bounded by one constant, then $T_m$ is bounded. Symbols that come from the Laplace equation have this property, and those of the heat equation have it in each variable separately. So we get bounds in $L^p$ for the derivatives of the solutions.

## Goals

After this chapter you can:

- compute with the algebra of $L^p$ multipliers, and find the norms of simple ones;
- write half-lines, intervals and polygons by the Hilbert transform, with bounds that do not depend on their size;
- prove the theorem of Marcinkiewicz for symbols with bounded variation on each octave;
- prove the theorem of Mikhlin and Hörmander, and say how many derivatives it needs;
- show that $k$ derivatives in $L^p$ are the same as $(I - \Delta)^{k/2} u \in L^p$ up to scale;
- treat symbols that scale in a different way in each variable, such as that of the heat operator;
- pass from the line to Fourier series, and bound partial sums over squares;
- compute lower bounds for the norm of a multiplier.

## Prerequisites

You need multipliers on $L^2$ (@def:fpde-multiplier), Plancherel's theorem (@thm:plch-plancherel) and tempered distributions (@def:tdis-tempered) from N8. From Chapter 2 you need @thm:hip-riesz-thorin and @lem:hip-converse, and from Chapter 3 the Hilbert transform on $L^p$ (@thm:hht-riesz). @sec:hml-mikhlin uses @thm:hcz-weak and the smooth pieces of @eq:hlp-telescope. @sec:hml-marcinkiewicz and @sec:hml-product use the sharp pieces of @thm:hlp-sharp and Khinchin's inequality (@thm:hlp-khinchin).

Functions have complex values. We call $m$ the symbol of $T_m$. The number $N_p$ is the norm of the Hilbert transform on $L^p(\mathbb{R})$, and $M_b f(x) = e^{2\pi i b \cdot x} f(x)$. The torus is $\mathbb{T}^n = \mathbb{R}^n / \mathbb{Z}^n$, and $e_k(x) = e^{2\pi i k \cdot x}$ for $k \in \mathbb{Z}^n$. A constant $C$ can change from one line to the next.
