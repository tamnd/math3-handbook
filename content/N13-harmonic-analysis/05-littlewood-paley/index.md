---
title: "Littlewood-Paley theory"
---

Plancherel's theorem reads the norm $\lVert f \rVert_2$ from the size of the frequencies of $f$. For $p \ne 2$ the size does not give $\lVert f \rVert_p$: if we multiply the Fourier coefficients by numbers of modulus $1$, the norm in $L^p$ can change by any factor. @fig:hlp-opening shows two sums of $16$ exponentials with the coefficients $1$. Both have the norm $4$ in $L^2$. The sum on the right is large only near one point of the circle, but the sum on the left has about the same size on each part of it.

::: figure fig:hlp-opening {fig=n13-hlp-opening width=0.95}
The absolute values of the two sums with $16$ terms on $[0, 1]$. Left: the frequencies $2, 4, 8, \dots, 2^{16}$. On each of $128$ short intervals the band goes from the least to the greatest value, and the curve is the root of the mean square. Right: the frequencies $1, 2, \dots, 16$. The dashed line is the norm $4$ in $L^2$. The fourth powers of the norms in $L^4$ and $L^2$ have the ratio $1.9375$ on the left and $10.6875$ on the right.
:::

On the left each octave $2^j \le |\xi| < 2^{j+1}$ has only one frequency. On the right the octave from $8$ to $16$ has eight. Littlewood and Paley found how much of Plancherel's theorem is left. Put all frequencies with $2^{j-1} < |\xi| < 2^{j+1}$ together into one piece $\Delta_j f$. Then the function $\big( \sum_j |\Delta_j f|^2 \big)^{1/2}$ has the same norm in $L^p$ as $f$, up to constants, for $1 < p < \infty$.

At the scale $2^{-j}$ a derivative acts like the factor $2^j$. So the size of the pieces shows how smooth $f$ is.

## Goals

After this chapter you can:

- compute the fourth power of a sum of exponentials by counting, and explain why frequencies in different octaves behave almost like independent random signs;
- prove Khinchin's inequality for all exponents $0 < p < \infty$, and use it to pass from one function to sequences of functions;
- prove the theorem of Littlewood and Paley for smooth pieces and for sharp cuts;
- bound many maximal functions at once, and replace the pieces by the derivative of the Poisson extension;
- read the norms of $H^s$ and $C^{0,\gamma}$ from the pieces, and prove embeddings from them;
- prove that the partial sums of order $2^j$ of a Fourier series converge almost everywhere;
- compute the pieces of a sampled function, and measure its Hölder exponent.

## Prerequisites

You need singular integrals with values in a Hilbert space (@thm:hcz-vector) and the Hilbert transform on $L^p$ (@thm:hht-riesz). A maximal bound gives convergence by @prop:hht-maximal-principle. From Chapter 2 you need the theorem of Marcinkiewicz (@thm:hip-marcinkiewicz) and the converse of Hölder's inequality (@lem:hip-converse). From Chapter 1 you need the maximal function with a weight (@thm:hmx-weighted), @thm:hmx-majorant and the Poisson kernel (@def:hmx-poisson). From N8 you need Schwartz functions (@thm:ftr-inversion) and the spaces $H^s$ (@def:tdis-sobolev), and from N6 the independence of binary digits (@thm:fub-binary-digits).

Functions have complex values unless the text says real. We write $g_t(x) = t^{-n} g(x/t)$ for $t > 0$ and a function $g$ on $\mathbb{R}^n$, and $e_k(x) = e^{2 \pi i k x}$ on $\mathbb{T} = \mathbb{R} / \mathbb{Z}$. The symbol of an operator is the function by which it multiplies the Fourier transform.
