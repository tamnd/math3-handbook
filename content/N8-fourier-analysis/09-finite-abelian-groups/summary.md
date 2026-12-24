---
title: Summary
---

- A character of a finite abelian group $G$ is a function with values of modulus $1$ and $\chi(x + y) = \chi(x)\chi(y)$ (@def:fagr-character). On $\mathbb{Z}/N\mathbb{Z}$ the characters are $\chi_k(j) = e^{2\pi i jk/N}$ (@prop:fagr-cyclic-characters), and on a product they are products (@prop:fagr-product).
- The characters are orthonormal (@thm:fagr-orthogonality), and there are $|G|$ of them (@thm:fagr-dual-size).
- The transform $\hat f(\chi)$ is the mean of $f \overline{\chi}$ (@def:fagr-fourier). It has an inversion formula (@thm:fagr-inversion), keeps inner products (@thm:fagr-plancherel) and turns convolution into a product (@prop:fagr-convolution). The dual of the dual is $G$ (@thm:fagr-double-dual).
- Dirichlet characters come from the units modulo $q$ (@def:fagr-dirichlet-character), and a linear combination of them picks out one residue class (@prop:fagr-progression).
- Characters diagonalize the maps that commute with translations (@prop:fagr-circulant). The lazy walk on $\mathbb{Z}/N\mathbb{Z}$ has the eigenvalues $\cos^2 \frac{\pi k}{N}$ and needs about $N^2$ steps to mix.
- The Walsh-Hadamard transform uses signs only and takes $n 2^n$ additions and subtractions (@prop:fagr-walsh).
- The radix-2 transform takes $\frac N2 \log_2 N$ multiplications in place of $N^2$ (@thm:fagr-fft). Three transforms multiply two polynomials (@cor:fagr-multiplication).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\chi(x)$ | the value of a character of a finite abelian group, or of a Dirichlet character | @sec:fagr-characters |
| $\chi_k$ | the character $e^{2\pi i jk/N}$ of $\mathbb{Z}/N\mathbb{Z}$; the trivial character is the one with index 0 | @sec:fagr-characters |
| $\hat G$ | the dual group of $G$, the characters under multiplication | @sec:fagr-fourier |
| $\hat f(\chi)$ | the Fourier transform of $f$ on $G$, the mean of $f$ times the conjugate of the character | @sec:fagr-fourier |
| $f * g$ | the convolution on $G$, the mean of $f(x - y) g(y)$ over $y$ | @sec:fagr-fourier |
| $W_n$ | the Walsh-Hadamard matrix of order $2^n$ | @sec:fagr-uses |
| $\omega_N$ | the root of unity $e^{2\pi i/N}$ | @sec:fagr-fft |
