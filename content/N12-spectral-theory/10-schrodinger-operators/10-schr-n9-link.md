---
title: Spherical harmonics
---

## Spherical harmonics in N9 {#sec:schr-link-n9 link=N9}

N9's $\mathcal{H}_l$ is our $h_\ell$, and N9's spherical harmonics of degree $l$ (@def:psv-spherical-harmonic) form our $\mathcal{H}_\ell$. @prop:psv-dimension has the decomposition $P_\ell = h_\ell \oplus |x|^2 P_{\ell - 2}$, the dimension $2\ell + 1$ and the orthogonality, and adds that a spherical harmonic $Y$ of degree $\ell$ satisfies $-\Delta_S Y = \ell(\ell + 1) Y$ for the Laplacian $\Delta_S$ of the sphere. With $\Delta = \partial_r^2 + \frac2r \partial_r + \frac{1}{r^2} \Delta_S$ this is where the term $\ell(\ell + 1)/r^2$ of @eq:schr-radial comes from; @eq:schr-product avoids $\Delta_S$. @thm:psv-spherical-harmonics is the completeness, proved as in part 3 of @thm:schr-spherical-harmonics.

N9 goes further in two directions. The polynomials in $h_\ell$ that are unchanged by the rotations about the $x_3$-axis are the multiples of $r^\ell p_\ell(x_3/r)$, with $p_\ell$ the Legendre polynomial of degree $\ell$, by @eq:psv-axial. N9 gets a basis of $h_\ell$ from the derivatives $p_\ell^{(m)}$, as $r^{\ell - m} p_\ell^{(m)}(x_3/r)$ times the real and imaginary parts of $(x_1 + i x_2)^m$ (@fig:psv-harmonics). The expansion @eq:psv-generating of $1/|x - y|$ in these polynomials solves the Dirichlet problem in the ball. Hydrogen needs neither: the proof of @thm:schr-hydrogen uses only the dimension of $\mathcal{H}_\ell$ and the completeness. In the disc N9 separates variables for the drum (@thm:psv-disc), and there Bessel functions take the place of our radial polynomials $v_{n\ell}$.

::: check chk:schr-link-n9
1. Check $-\Delta_S Y = 6 Y$ for $Y = x_1 x_2$ on the sphere, from $\Delta(x_1 x_2) = 0$ and the formula for $\Delta$ in polar coordinates.
2. Write down the eigenvector of $H$ with $n = 3$ and $\ell = 2$ whose angular part depends only on $x_3/r$. The Legendre polynomial of degree $2$ is $(3c^2 - 1)/2$.
:::
