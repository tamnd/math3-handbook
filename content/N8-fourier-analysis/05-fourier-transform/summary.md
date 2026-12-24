---
title: Summary
---

- The Fourier transform $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$ of $f \in L^1(\mathbb{R}^n)$ (@def:ftr-fourier-transform) is the limit of the Fourier coefficients of $f$ for longer and longer periods. The box, $e^{-|x|}$, the Gaussian and the Cauchy density have the transforms $\frac{\sin \pi\xi}{\pi\xi}$, $\frac{2}{1 + 4\pi^2\xi^2}$, $e^{-\pi\xi^2}$ and $e^{-2\pi|\xi|}$ (@ex:ftr-four).
- The transform is bounded by $\lVert f \rVert_1$, uniformly continuous, and tends to $0$ at infinity (@thm:ftr-riemann-lebesgue). It turns translations into modulations and a dilation by $\delta$ into one by $\frac1\delta$ (@prop:ftr-rules), and it keeps radial functions radial (@prop:ftr-radial).
- The transform turns convolution into a product (@thm:ftr-convolution), derivatives into multiplication by $2\pi i \xi_j$, and multiplication by $x_j$ into derivatives (@prop:ftr-derivative). Smoothness of $f$ becomes decay of $\hat f$.
- The Gaussian $e^{-\pi|x|^2}$ is its own transform, and $e^{-\pi\delta|x|^2}$ has the transform $\delta^{-n/2} e^{-\pi|\xi|^2/\delta}$ (@thm:ftr-gaussian).
- The Schwartz space $\mathcal{S}(\mathbb{R}^n)$ of rapidly decreasing functions (@def:ftr-schwartz) is mapped continuously into itself by the transform (@thm:ftr-schwartz-invariant), and it is dense in $L^1$ (@prop:ftr-schwartz-dense).
- The multiplication formula $\int \hat f g = \int f \hat g$ (@thm:ftr-multiplication) and the Gaussian kernels give the Fourier inversion formula $f(x) = \int \hat f(\xi) e^{2\pi i x\cdot\xi} \, d\xi$ on $\mathcal{S}(\mathbb{R}^n)$, and almost everywhere when $f, \hat f \in L^1$ (@def:ftr-inverse, @thm:ftr-inversion). So $\hat f$ determines $f$ (@cor:ftr-injective).
- Inversion turns the row of $e^{-|x|}$ into the Cauchy row, recovers the box at every point as an improper integral (@prop:ftr-dirichlet-integral), and gives $\int (\frac{\sin \pi\xi}{\pi\xi})^2 \, d\xi = 1$ (@eq:ftr-sinc-square). In $\mathbb{R}^n$, $e^{-|x|}$ has the transform @eq:ftr-exp-rn and the ball has the Bessel transform @eq:ftr-ball.
- The trapezoid rule computes transforms and inverse transforms (@alg:ftr-quadrature, @alg:ftr-inverse, @alg:ftr-table); for $e^{-|x|}$ with step $h$ its error is close to $\frac{h^2}{6}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat f(\xi)$ | the Fourier transform of $f$ in $L^1(\mathbb{R}^n)$, the integral of $f(x) e^{-2\pi i x \cdot \xi} \, dx$ | @sec:ftr-examples |
| $\mathcal{S}(\mathbb{R}^n)$ | the Schwartz space of rapidly decreasing smooth functions on $\mathbb{R}^n$ | @sec:ftr-schwartz |
| $\check{f}$ | the inverse Fourier transform of $f$, the integral of $f(\xi) e^{2\pi i x \cdot \xi} \, d\xi$ | @sec:ftr-inversion |
