---
title: Summary
---

- A Hermitian inner product is linear in the second slot, conjugate symmetric and positive. On $\mathbb{C}^n$ it is $\langle z, w \rangle = z^*w$.
- The conjugate transpose $A^*$ moves a matrix across the inner product: $\langle Az, w \rangle = \langle z, A^*w \rangle$, and $(AB)^* = B^*A^*$.
- $\lVert u + v \rVert^2 = \lVert u \rVert^2 + 2\operatorname{Re}\langle u, v \rangle + \lVert v \rVert^2$. Cauchy-Schwarz holds, and polarization gives the inner product from four lengths.
- In an orthonormal basis the coordinates of $v$ are $\langle e_k, v \rangle$, with the basis vector in the first slot. Gram-Schmidt over $\mathbb{C}$ needs the coefficient $\langle q_k, a_j \rangle$ in this order.
- Riesz: on a finite-dimensional space each linear functional is $\varphi(v) = \langle u, v \rangle$ for exactly one vector $u$, and the map $\varphi \mapsto u$ is conjugate linear.
- The adjoint $T^* : W \to V$ of $T : V \to W$ satisfies $\langle T^*w, v \rangle = \langle w, Tv \rangle$. In orthonormal bases its matrix is the conjugate transpose, and $\ker T^* = (\operatorname{range} T)^{\perp}$.
- An operator is unitary when it keeps inner products, that is, when $U^*U = I$. Its eigenvalues lie on the unit circle.
- A self-adjoint operator $T = T^*$ has real values $\langle v, Tv \rangle$, real eigenvalues and orthogonal eigenvectors. Each operator splits as $T = A + iB$ with $A$ and $B$ self-adjoint.
- The Fourier coefficients $c_k = \langle e_k, f \rangle$ give the Fourier sum $S_Nf$, an orthogonal projection, and $\sum |c_k|^2 \le \lVert f \rVert^2$.
- The Fourier vectors $f_k(j) = \omega^{jk}/\sqrt N$ form an orthonormal basis of $\mathbb{C}^N$, and the discrete Fourier transform $X = U^*x$ gives the coordinates in it. It is unitary.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\langle u, v \rangle$ | the Hermitian inner product, linear in the second slot | @sec:cip-hermitian |
| $\lVert v \rVert$ | the length of a vector, $\sqrt{\langle v, v \rangle}$ | @sec:cip-hermitian |
| $A^{*}$ | the conjugate transpose of a matrix | @sec:cip-hermitian |
| $T^{*}$ | the adjoint of a linear map | @sec:cip-adjoint |
| $\omega$ | the root of unity $e^{2\pi i/N}$ of the Fourier basis | @sec:cip-fourier |
