---
title: "Uncertainty principles"
---

The Gaussian $e^{-\pi a x^2}$ has the transform $a^{-1/2} e^{-\pi \xi^2 / a}$. For $a = 4$ the function is narrow and its transform is wide. For $a = \frac14$ the function is wide and its transform is narrow (@fig:uncp-opening). The width of the function at half its height is $2 \sqrt{\ln 2 / (\pi a)}$, and that of the transform is $2 \sqrt{a \ln 2 / \pi}$. The product is $\frac{4 \ln 2}{\pi} = 0.8825$ for every $a$.

::: figure fig:uncp-opening {fig=n8-uncp-opening width=0.95}
Left: the Gaussians $e^{-\pi a x^2}$ for $a = \frac14, 1, 4$. Right: their transforms, with the heights $2, 1, \frac12$. The dots mark half of each height.
:::

This chapter shows that no function escapes this exchange. The results are the uncertainty principles, and each has its own measure of width. Heisenberg's inequality uses variances. Hardy's theorem uses Gaussian bounds, and the Paley-Wiener theorem uses the support. On a finite cyclic group we count the points where a function is not $0$. The last section describes a function in time and in frequency together, with a sliding window.

## Goals

After this chapter you can:

- compute the spreads of a function and of its transform, and compare their product with $\frac{1}{4\pi}$;
- prove Heisenberg's inequality on $L^2(\mathbb{R})$, and find all functions with equality;
- explain the inequality as the lowest eigenvalue of the harmonic oscillator;
- prove Hardy's theorem with a maximum principle for sectors;
- recognize a band-limited function by the growth of its extension to $\mathbb{C}$;
- bound the supports of a function on $\mathbb{Z}/N\mathbb{Z}$ and of its transform;
- compute a short-time Fourier transform and read a spectrogram.

## Prerequisites

From Chapter 5 you need the transform of the Gaussian (@thm:ftr-gaussian), the rules for translation and scaling (@prop:ftr-rules), and inversion (@thm:ftr-inversion). From Chapter 6 you need Plancherel's theorem (@thm:plch-plancherel) and the Hermite functions (@def:plch-hermite). Section 11.5 continues the study of band-limited functions of Section 7.6 (@def:psum-band-limited). From N5 you need entire functions (@def:hol-entire), the identity theorem (@thm:cif-identity), Liouville's theorem (@thm:cif-liouville) and the maximum modulus principle (@cor:cif-maximum-boundary). From N6 you need dominated convergence (@thm:mct-dominated), Fubini's theorem (@thm:fub-fubini) and absolutely continuous functions (@def:ldiff-absolutely-continuous). Section 11.6 uses the transform on $\mathbb{Z}/N\mathbb{Z}$ (@def:fagr-fourier), and recalls it.

As before, $\hat f(\xi) = \int f(x) e^{-2\pi i x \xi} \, dx$ and $\langle f, g \rangle = \int \overline{f} g$. For $f \in L^2(\mathbb{R})$ we also write $\hat f$ for its Fourier-Plancherel transform $\mathcal{F} f$ (@def:plch-transform-l2). The norm of $L^2(\mathbb{R})$ is $\lVert \cdot \rVert$, without a subscript. For a function $g$ that is not in $L^2(\mathbb{R})$ we put $\lVert g \rVert = \infty$. We write $xf$ and $\xi \hat f$ for the functions $x \mapsto x f(x)$ and $\xi \mapsto \xi \hat f(\xi)$.
