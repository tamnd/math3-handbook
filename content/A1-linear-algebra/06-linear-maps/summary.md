---
title: Summary
---

- A linear map $T \colon V \to W$ keeps sums and multiples. It sends $\mathbf{0}$ to $\mathbf{0}$ and each linear combination to the same combination of the images. Matrices, the derivative, the integral, evaluation, the transpose, the trace and the shifts of sequences are linear maps.
- A linear map is fixed by its values on a basis, and these values can be chosen freely (@prop:map-from-basis).
- The kernel $\ker T$ and the image $\operatorname{im} T$ are subspaces. The map is injective exactly when $\ker T = \{\mathbf{0}\}$. The solutions of $T\mathbf{v} = \mathbf{w}$ are one solution plus the kernel.
- The rank-nullity theorem: $\dim V = \dim \ker T + \dim \operatorname{im} T$ for $V$ of finite dimension. An injective map cannot lower the dimension, a surjective map cannot raise it, and between spaces of the same finite dimension injective and surjective are the same.
- Each linear map of $\mathbb{R}^n$ to $\mathbb{R}^m$ is a matrix, with the columns $T\mathbf{e}_j$. In bases $\mathcal{B}$ and $\mathcal{C}$, the matrix $[T]_{\mathcal{C}\mathcal{B}}$ has the columns $[T\mathbf{v}_j]_{\mathcal{C}}$, and $[T\mathbf{v}]_{\mathcal{C}} = [T]_{\mathcal{C}\mathcal{B}}[\mathbf{v}]_{\mathcal{B}}$. The matrix of a composition is the product of the matrices.
- The change of basis matrix $P$ has the new basis vectors, in old coordinates, as its columns. It turns new coordinates into old ones, and the matrix of an operator in the new basis is $P^{-1}AP$.
- Matrices of one operator in different bases are similar. Similar matrices have the same trace and the same rank, but equal traces and ranks do not make matrices similar.
- An isomorphism is a bijective linear map, and its inverse is linear. Two spaces of finite dimension are isomorphic exactly when they have the same dimension.
- For a square matrix $A$, seven statements are the same property. They are: $A$ is invertible, $A\mathbf{x} = \mathbf{0}$ has only the solution $\mathbf{0}$, the columns are independent, the columns span, the rank is full, the reduced form is $I$, and $A$ is a product of elementary matrices.
- Homogeneous coordinates add a last entry 1. Translations, rotations about any point and the perspective of a camera then become matrices, and a whole chain of steps becomes one product.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\ker T$ | the kernel of a linear map, the vectors that it sends to 0 | @sec:kernel-and-image |
| $\operatorname{im} T$ | the image of a linear map, the vectors $T\mathbf{v}$ that it reaches | @sec:kernel-and-image |
| $[T]_{\mathcal{C}\mathcal{B}}$ | the matrix of $T$ in the basis $\mathcal{B}$ of its domain and the basis $\mathcal{C}$ of its target | @sec:matrix-of-a-map |
| $V \cong W$ | the vector spaces $V$ and $W$ are isomorphic | @sec:isomorphisms |
