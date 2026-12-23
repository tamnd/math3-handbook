---
title: Summary
---

- The integral of a class function over $G$ is $\frac{1}{|W|}\int_T fJ \, dt$ (@thm:wint-integration). For $U(n)$ the density of the eigenvalues is proportional to $\prod_{j<k} |e^{i\theta_j} - e^{i\theta_k}|^2$ (@cor:wint-eigenvalues).
- For a semisimple $G$ we have $\mathbb{Z}\Phi \subseteq X^*(T) \subseteq P$ (@prop:wint-lattices).
- An irreducible character is $A_{\lambda + \rho}/A_\rho$ (@thm:wint-character-formula).
- The irreducible representations correspond to the dominant weights in $X^*(T)$ (@thm:wint-highest-weight).
- The dimension is a product over the positive roots (@cor:wint-dimension).
- Under $U(n - 1)$ the representation $V(\lambda)$ splits into the $V(\mu)$ that fit between the entries of $\lambda$ (@thm:wint-branching). Its dimension is the number of the patterns.
- The matrix coefficients of $V(\lambda)$ are eigenfunctions of $-\Omega$ for $c_\lambda$ (@prop:wint-laplacian). $V(\lambda)$ is the space $\Gamma(\lambda)$ of functions on $G$ (@thm:wint-borel-weil).
- Characters and tensor products are computed with integers (@alg:wint-character, @alg:wint-tensor).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $M_k(n)$ | the mean of $\lvert\operatorname{tr} g\rvert^{2k}$ over $U(n)$ | @sec:wint-opening |
| $\rho$ | half the sum of the positive roots | @sec:wint-opening |
| $J$ | the weight function on $T$ | @sec:wint-integration |
| $P$ | the weights with integer values on the coroots | @sec:wint-weights |
| $V_\mu$ | the space of the weight $\mu$ in $V$ | @sec:wint-weights |
| $\mu \le \lambda$ | $\lambda - \mu$ is a sum of positive roots | @sec:wint-weights |
| $A_\nu$ | the alternating sum of the $e^{w\nu}$ | @sec:wint-character |
| $V(\lambda)$, $\chi_\lambda$ | the irreducible representation with the highest weight $\lambda$, and its character | @sec:wint-highest-weight |
| $f^\lambda$ | the multiplicity of $V(\lambda)$ in a tensor power of $\mathbb{C}^n$ | @sec:wint-unitary |
| $\Omega$, $c_\lambda$ | the Casimir operator, and its eigenvalue with the sign changed | @sec:wint-laplacian |
| $\Gamma(\lambda)$ | the functions on $G$ in the theorem of Borel and Weil | @sec:wint-laplacian |
