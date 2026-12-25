---
title: "The Hilbert transform"
---

On $L^2(\mathbb{R})$ the Hilbert transform multiplies the Fourier transform by $-i \operatorname{sgn} \xi$. So it keeps every norm $\lVert f \rVert_2$. What does it do to the other norms $\lVert f \rVert_p$? As in @exr:plch-hilbert-interval, the transform of the block $1_{[0, 1]}$ is
$$ H 1_{[0,1]}(x) = \frac1\pi \log \Big| \frac{x}{x - 1} \Big| . $$ {#eq:hht-block}
@fig:hht-opening shows it. The block is in every $L^p$. Its transform is not bounded, because of the logarithms at $0$ and $1$. It is not integrable, because it is close to $\frac{1}{\pi x}$ for large $|x|$. So $H$ is bounded neither on $L^\infty$ nor on $L^1$. But the integral of $|H 1_{[0,1]}|^p$ is finite for each $p$ with $1 < p < \infty$.

::: figure fig:hht-opening {fig=n13-hht-opening width=0.8}
The block $1_{[0,1]}$ (dashed) and its Hilbert transform. The transform tends to $-\infty$ at $0$ and to $\infty$ at $1$, and it has the value $\frac{1}{\pi} \log 2 = 0.2206$ at $x = 2$. The curve $\frac{1}{\pi x}$ (thin) shows the decay.
:::

This chapter proves that $H$ is bounded on $L^p(\mathbb{R})$ for $1 < p < \infty$, and finds what is left at $p = 1$. The kernel $\frac{1}{\pi x}$ is not integrable, so no bound follows from the size of the kernel. Every proof must use that the parts of the kernel on the two sides of $0$ cancel.

## Goals

After this chapter you can:

- prove the bound of $H$ on $L^p$ by an algebraic identity, and give the constants for $p = 2, 4, 8, \dots$;
- prove the weak bound at $p = 1$ by a division of $f$ into a good part and a bad part;
- find the measure of the set where $|H 1_E| > \alpha$, for every set $E$ of finite measure;
- control all truncations of the kernel at once, and find $Hf(x)$ as a limit for almost every $x$;
- deduce that Fourier series and Fourier integrals converge in $L^p$ for $1 < p < \infty$;
- prove the theorem of Rademacher and Menshov, and say what Carleson's theorem adds;
- transfer the bounds to sequences;
- compute Hilbert transforms and their level sets.

## Prerequisites

From N8 you need the Hilbert transform on $L^2(\mathbb{R})$ (@def:plch-hilbert, @thm:plch-hilbert-unitary, @prop:plch-principal-value) and Fourier series (@def:fser-partial-sum, @thm:fejr-fejer). From Chapter 1 you need weak $L^p$ (@def:hmx-weak-lp), the rising sun lemma (@lem:hmx-rising-sun) and @thm:hmx-majorant. From Chapter 2 you need the theorem of Riesz and Thorin (@thm:hip-riesz-thorin) and restricted weak type (@thm:hip-restricted). From N6 you need the maximal function (@thm:ldiff-maximal-inequality, @prop:ldiff-maximal-lp) and convergence in measure (@prop:lsp-modes).

All functions have complex values unless the text says real, and $\log$ is the natural logarithm. For $f \in L^2(\mathbb{R})$ we write $\hat f$ for the transform $\mathcal{F} f$ of N8. $S(\mathbb{R})$ is the space of the simple functions that vanish outside a set of finite measure.
