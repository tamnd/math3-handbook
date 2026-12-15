---
title: Summary
---

- A bilinear map is linear in each argument when the other is fixed (@def:tp-bilinear). It is fixed by its values on pairs of basis vectors, which can be chosen freely (@prop:tp-bilinear-basis).
- The tensor product $V \otimes W$ with the bilinear map $(v, w) \mapsto v \otimes w$ turns each bilinear map on $V \times W$ into exactly one linear map on $V \otimes W$ (@def:tp-tensor-product). It exists, as a quotient of a free space, and is unique up to one isomorphism (@thm:tp-universal).
- The pure tensors $v \otimes w$ span $V \otimes W$ (@prop:tp-sum-of-pure), but most tensors are not pure (@pit:tp-not-pure).
- If $e_i$ and $f_j$ are bases, the $e_i \otimes f_j$ form a basis, and $\dim(V \otimes W) = \dim V \dim W$ (@thm:tp-basis). A tensor in $F^m \otimes F^n$ is an $m \times n$ matrix, and its tensor rank is the rank of that matrix (@def:tp-tensor-rank, @prop:tp-rank-matrix).
- The tensor product is commutative, associative, has $F$ as a unit and distributes over direct sums, up to natural isomorphisms (@thm:tp-isomorphisms).
- With three factors the rank is hard to compute, depends on the field, and can jump in a limit (@eq:tp-w-tensor).
- Two linear maps give $S \otimes T$ (@prop:tp-map-product), and its matrix in the product basis is the Kronecker product $A \otimes B$ (@def:tp-kronecker, @thm:tp-kronecker-matrix). Products, transposes, inverses and traces of Kronecker products follow from the factors (@prop:tp-kronecker-rules), and so do the eigenvalues (@prop:tp-kronecker-eigen) and the determinant (@prop:tp-kronecker-det).
- The vec identity $\operatorname{vec}(AXB) = (B^{\mathsf T} \otimes A)\operatorname{vec} X$ turns matrix equations into linear systems (@prop:tp-vec), and a product with a Kronecker matrix does not need the Kronecker matrix (@alg:tp-vec-trick). The Sylvester equation $AX + XB = C$ has exactly one solution when $A$ and $-B$ have no common eigenvalue (@cor:tp-sylvester).
- In finite dimension $V^{*} \otimes W \cong \operatorname{Hom}(V, W)$ by $\alpha \otimes w \mapsto (v \mapsto \alpha(v) w)$ (@thm:tp-hom). The rank of the tensor is the rank of the map.
- The contraction $\alpha \otimes v \mapsto \alpha(v)$ gives the trace with no basis (@def:tp-contraction, @prop:tp-trace-contraction), and composition of maps is a contraction too.
- The complexification $V_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} V$ is a complex space with the same dimension as $V$, and $T_{\mathbb{C}} = \mathrm{id} \otimes T$ has the same matrix as $T$ (@def:tp-complexification, @prop:tp-complex-basis). An eigenvector $x + iy$ for a non-real eigenvalue $a + ib$ gives a real plane on which $T$ acts by $\begin{bmatrix} a & b \\ -b & a \end{bmatrix}$ (@prop:tp-real-plane).
- A bilinear map is a tensor in $U^{*} \otimes V^{*} \otimes W$, and its rank is the least number of products that a bilinear algorithm needs (@eq:tp-bilinear-algorithm). Strassen's seven products show that the tensor $\langle 2, 2, 2 \rangle$ of $2 \times 2$ matrix multiplication has rank at most 7 (@prop:tp-strassen); Winograd proved it is exactly 7.
- Applied to blocks, Strassen's identity multiplies $n \times n$ matrices with $O(n^{\log_2 7})$ operations (@alg:tp-strassen). Every bound on the rank of $\langle m, m, m \rangle$ bounds the exponent $\omega$ (@def:tp-omega, @thm:tp-rank-omega). The best bounds known today are $2 \le \omega < 2.3716$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V \otimes W$ | the tensor product of the vector spaces $V$ and $W$ | @sec:tp-construction |
| $v \otimes w$ | the pure tensor of $v \in V$ and $w \in W$ | @sec:tp-construction |
| $x^{\otimes 3}$ | the tensor $x \otimes x \otimes x$ | @sec:tp-bases |
| $S \otimes T$ | the tensor product of two linear maps | @sec:tp-kronecker |
| $A \otimes B$ | the Kronecker product of two matrices, with the blocks $a_{ij} B$ | @sec:tp-kronecker |
| $\operatorname{vec} X$ | the columns of the matrix $X$ stacked into one column | @sec:tp-kronecker |
| $V \otimes_{\mathbb{R}} W$ | the tensor product over $\mathbb{R}$, when the field must be named | @sec:tp-extension |
| $V_{\mathbb{C}}$, $T_{\mathbb{C}}$ | the complexification of a real space and of a real linear map | @sec:tp-extension |
| $x + iy$ | the element $1 \otimes x + i \otimes y$ of $V_{\mathbb{C}}$ | @sec:tp-extension |
| $\langle m, n, p \rangle$ | the tensor of the product of an $m \times n$ and an $n \times p$ matrix | @sec:tp-rank |
| $M_1, \dots, M_7$ | Strassen's seven products | @sec:tp-rank |
| $\omega$ | the exponent of matrix multiplication | @sec:tp-rank |
