---
title: Notes
---

## History

Plancherel proved his theorem in 1910 [@plancherel1910]. He defined the transform of a square integrable function as the derivative of an integral, the form of @exr:plch-plancherel-1910, and proved that the truncated integrals converge in mean. Wiener built the transform on $L^2(\mathbb{R})$ from the Hermite functions in his book of 1933, as in @exr:plch-wiener [@wiener1933]. Titchmarsh's book of 1937 collects the theory of Fourier integrals on the line, with the transform on $L^p$ and the Hilbert transform [@titchmarsh1937].

The kernel $\frac{1}{\pi x}$ and its version on the circle appear in Hilbert's work on integral equations, and the transform is named after him. M. Riesz proved in 1928 that the conjugate function is bounded on $L^p$ for $1 < p < \infty$ [@riesz1928]. W. H. Young treated Fourier coefficients and even $p'$, in the form of a result on summability [@young1912]. Hausdorff proved the inequality of Section 6.7 for Fourier coefficients and all $p'$ [@hausdorff1923].

## Where it goes

Chapter 7 applies the transform of the Gaussian to theta functions. Chapter 8 extends the transform to tempered distributions, which include $L^p$ for $p > 2$, and computes the transform of the principal value of $\frac1x$, which gives the multiplier of the Hilbert transform. Chapter 10 proves Plancherel's theorem on locally compact abelian groups, and Chapter 11 proves the uncertainty principle and its relatives. Volume N13 proves the Hausdorff-Young inequality by interpolation, and Riesz's theorem with the singular integrals of Calderón and Zygmund.

## Other books

[@steinshakarchi2003a, Chapter 5] proves Plancherel's theorem on $\mathcal{S}(\mathbb{R})$, and Chapter 6 treats $\mathbb{R}^d$. [@folland1999, Chapter 8] proves it by density as well, and defines the transform on $L^p$, $1 < p < 2$, through $L^1 + L^2$. [@katznelson2004, Chapter VI] treats the transform on the line, and its Chapter III proves Riesz's theorem for the conjugate function.

Mathlib has the transform on $L^2$ as the linear isometric equivalence `MeasureTheory.Lp.fourierTransformₗᵢ`, with `MeasureTheory.Lp.norm_fourier_eq` and `MeasureTheory.Lp.inner_fourier_eq` for part 1 of @thm:plch-plancherel [@mathlib2026]. On Schwartz functions, `SchwartzMap.integral_norm_sq_fourier` is @thm:plch-schwartz, and `SchwartzMap.toLp_fourier_eq` says that the two transforms agree. The Hermite polynomials are `Polynomial.hermite`, in the scale $e^{-x^2/2}$, with `Polynomial.deriv_gaussian_eq_hermite_mul_gaussian` as the Rodrigues formula. Mathlib has neither the Hermite functions, nor the Hilbert transform, nor the Hausdorff-Young inequality.
