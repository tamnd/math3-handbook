---
title: Notes
---

## History

Dirichlet gave the first correct proof of convergence in 1829, for functions with finitely many jumps, maxima and minima, with the kernel that now has his name [@dirichlet1829]. Riemann's memoir on trigonometric series, written in 1854 and published in 1867, contains the localization principle [@riemann1867]. Dini proved his test in his book of 1880 [@dini1880], and Jordan introduced the functions of bounded variation in 1881 to extend Dirichlet's theorem to them [@jordan1881].

Du Bois-Reymond found the first continuous function with a Fourier series that diverges at a point in 1876 [@duboisreymond1876]. Fejér gave simpler examples in 1909 and 1910, with the blocks of Section 2.8, and found the growth of the Lebesgue constants [@fejer1910]. Kolmogorov found an integrable function whose series diverges almost everywhere in 1923 [@kolmogorov1923]. Lusin had asked in 1915 whether the series of a square integrable function converges almost everywhere, and Carleson proved it in 1966 [@carleson1966].

Fejér proved his theorem in a note of 1900, while still a student [@fejer1900]. Before him, Cesàro had studied the means of divergent series in 1890, and Frobenius had proved @prop:fejr-cesaro-abel in 1880. Tauber proved the partial converse of Abel's theorem of @exr:fejr-tauber in 1897 [@tauber1897], and Hardy proved the Tauberian theorem of @exr:fejr-jordan-tauber in 1910.

Wilbraham computed the overshoot near a jump in 1848 [@wilbraham1848]. His paper went unread, and the effect took its name from two letters of Gibbs to Nature in 1898 and 1899, in a discussion of the sawtooth started by Michelson [@gibbs1899]. The second letter corrects the first and describes the overshoot. Bôcher gave the first full analysis in 1906.

## Where it goes

Chapter 3 of this volume studies the series in $L^2(\mathbb{T})$, where the partial sums converge in the norm for every $f$. Chapter 4 adds the heat kernel of the circle to the good kernels, and uses the de la Vallée Poussin kernel of @exr:fejr-vallee-poussin for Hardy's proof that the Weierstrass function has no derivative. Chapter 5 proves the inversion formula for the Fourier transform with the Gaussian as a good kernel on $\mathbb{R}^n$. Chapter 6 states M. Riesz's theorem on the conjugate function, which gives convergence in $L^p(\mathbb{T})$ for $1 < p < \infty$.

The numerical analysis volume C1 studies the Lebesgue constants of polynomial interpolation, which grow like $\log n$ for the Chebyshev points and exponentially for equally spaced points. Filters in signal processing replace the weights $1$ of $S_N$ by weights that decrease to $0$, as the Fejér means do, and so remove the Gibbs overshoot.

## Other books

[@katznelson2004, Chapters I and II] proves Fejér's theorem for homogeneous Banach spaces of functions on the circle, and builds continuous functions with divergent series and Kolmogorov's function. [@steinshakarchi2003a, Chapters 2 and 3] introduces good kernels and proves Fejér's theorem and the convergence of Abel means at the level of this chapter. [@korner1988, Part I] proves Fejér's theorem first, and follows the convergence problem through its history in short chapters. [@trefethen2019, Chapter 9] studies the Gibbs phenomenon for polynomial interpolation and approximation.

Mathlib has the Fourier coefficients of a function on `AddCircle T` as `fourierCoeff`, the convergence in $L^2$ as `hasSum_fourier_series_L2`, and the pointwise sum for summable coefficients as `has_pointwise_sum_fourier_series_of_summable` [@mathlib2026]. The convergence of the Cesàro means of a convergent sequence is `Filter.Tendsto.cesaro`, and Abel's limit theorem is `Real.tendsto_tsum_powerSeries_nhdsWithin_lt`. Convolution with a family of positive kernels of integral $1$ whose supports shrink to a point is `convolution_tendsto_right`, which proves part 1 of @thm:fejr-good-kernel for such kernels on a group. Mathlib has neither the Dirichlet nor the Fejér kernel.
