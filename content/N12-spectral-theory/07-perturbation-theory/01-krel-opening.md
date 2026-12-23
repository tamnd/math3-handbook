---
title: Is the hydrogen atom self-adjoint?
---

In 1926 Schrödinger found the energy levels of hydrogen as the eigenvalues of a differential operator. In units in which $\hbar^2/2m$ and the square of the charge are $1$, the operator is
$$ H u = -\Delta u - \frac{1}{|x|} u , \qquad u \in C_c^\infty(\mathbb{R}^3) . $$ {#eq:krel-hydrogen}
It is well defined, since $\int_{|x| < 1} |x|^{-2} \, dx = 4\pi$ by polar coordinates (@thm:cvar-polar), so $u/|x| \in L^2(\mathbb{R}^3)$. It is symmetric, since the potential $V(x) = -1/|x|$ is real. For $\psi(x) = e^{-|x|/2}$ and $r = |x| > 0$, $\Delta \psi = (\frac14 - \frac1r) \psi$, so $H \psi = -\frac14 \psi$ away from the origin. This is the ground state of hydrogen, with the energy $-\frac14$ (@fig:krel-opening).

The time evolution $e^{-itH}$ and the spectral measures exist only for a self-adjoint operator (@thm:spub-spectral). Several self-adjoint extensions would give several physical laws, with different spectra. So the question is whether $H$ has exactly one self-adjoint extension, that is, whether its closure is self-adjoint.

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
For a bounded real potential the answer is yes: $-\Delta + V$ is self-adjoint on $H^2(\mathbb{R}^3)$ by part 3 of @prop:sadj-sum-product, and its restriction to $C_c^\infty(\mathbb{R}^3)$ is essentially self-adjoint. But $1/|x|$ is not bounded. Weyl's method in Chapter 2 works one angular momentum at a time and fails for several electrons. Kato answered the question for all atoms in 1951 [@kato1951]. His idea is that the singular part of $V$ is small compared with $-\Delta$. For the Gaussian $u = e^{-r^2/2s^2}$ normalized in $L^2$, $\lVert \nabla u \rVert^2 = \frac{3}{2s^2}$, while $\langle u, V u \rangle = -\frac{2}{\sqrt\pi \, s}$. @sec:krel-relative makes this a definition, and @sec:krel-kato-rellich proves Kato's theorem.

::: check chk:krel-opening
1. Show that $\psi(x) = e^{-|x|/2}$ is in $H^2(\mathbb{R}^3)$ if one accepts that the weak Laplacian of $\psi$ is the function $(\frac14 - \frac1r) \psi$. Is $\psi / |x|$ in $L^2$?
2. For the normalized Gaussian, find the width $s$ at which $|\langle u, V u \rangle| = \lVert \nabla u \rVert^2$, and show that $|\langle u, V u \rangle| / \lVert \nabla u \rVert^2 \to 0$ as $s \to 0$.
:::
