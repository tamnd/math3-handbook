---
title: Summary
---

- A multilinear map is linear in each argument when the others are fixed (@def:wedge-multilinear). It is alternating if it is 0 whenever two arguments are equal (@def:wedge-alternating). Then it changes sign under a swap, takes the sign of a permutation, and is 0 on dependent vectors (@prop:wedge-alternating-rules).
- The alternating $n$-linear forms on $F^n$ are the multiples of the determinant (@prop:wedge-top-forms).
- The exterior power $\Lambda^k V$ turns each alternating $k$-linear map into exactly one linear map (@def:wedge-exterior-power). It is the quotient of $V^{\otimes k}$ by the tensors with two equal factors (@prop:wedge-construction).
- If $e_1, \dots, e_n$ is a basis, the $e_S$ with $S$ a $k$-element subset form a basis, so $\dim \Lambda^k V = \binom{n}{k}$, and the coefficients of $v_1 \wedge \dots \wedge v_k$ are the $k \times k$ minors of $[v_1 \; \cdots \; v_k]$ (@thm:wedge-basis).
- A linear map $T$ gives $\Lambda^k T$, and $\Lambda^k(ST) = \Lambda^k S \circ \Lambda^k T$ (@prop:wedge-induced). On the line $\Lambda^n V$, $T$ acts by $\det T$ (@thm:wedge-det-top), and the product rule follows (@cor:wedge-det-rules).
- The matrix of $\Lambda^k A$ is the compound matrix $C_k(A)$ of the $k \times k$ minors (@prop:wedge-compound), and $C_k(AB) = C_k(A) C_k(B)$ contains the Cauchy-Binet formula (@cor:wedge-cauchy-binet).
- The wedge product $\Lambda^k V \times \Lambda^l V \to \Lambda^{k+l} V$ (@def:wedge-exterior-product) is associative and graded commutative, $\beta \wedge \alpha = (-1)^{kl} \alpha \wedge \beta$ (@prop:wedge-product-rules). With it, $\Lambda V$ is an algebra of dimension $2^n$ (@def:wedge-exterior-algebra).
- Vectors are independent if and only if their wedge is not 0 (@thm:wedge-independence), and $v$ lies in the span of independent $v_1, \dots, v_k$ if and only if $v \wedge v_1 \wedge \dots \wedge v_k = 0$ (@cor:wedge-span).
- A $k$-dimensional subspace gives a wedge that is fixed up to a nonzero factor, and the wedge gives the subspace back (@prop:wedge-subspace). Its coefficients are the Plücker coordinates (@def:wedge-decomposable).
- A 2-vector is decomposable if and only if its coordinates satisfy the Plücker relations $p_{ab} p_{cd} - p_{ac} p_{bd} + p_{ad} p_{bc} = 0$, and if $1 + 1 \ne 0$, if and only if $\omega \wedge \omega = 0$ (@thm:wedge-decomposable).
- An inner product on $V$ gives one on $\Lambda^k V$ by $\det[\langle u_i, v_j \rangle]$ (@prop:wedge-inner), and $|v_1 \wedge \dots \wedge v_k|$ is the $k$-dimensional volume of the box on the $v_i$, with $|v_1 \wedge \dots \wedge v_k|^2 = \det G = \sum_S \det(A_S)^2$ (@thm:wedge-gram-volume).
- The Hodge star $\star : \Lambda^k V \to \Lambda^{n-k} V$ is fixed by $\alpha \wedge \star \beta = \langle \alpha, \beta \rangle \mathrm{vol}$ (@def:wedge-hodge-star), with $\star e_S = \varepsilon(S) e_{S'}$ and $\star\star = (-1)^{k(n-k)}$. In $\mathbb{R}^3$, $\star (u \wedge v) = u \times v$ (@ex:wedge-cross).
- The symmetric power $S^k V$ turns symmetric $k$-linear maps into linear maps (@def:wedge-symmetric-power). It has the monomials as a basis, $\dim S^k V = \binom{n+k-1}{k}$, and it is the space of homogeneous polynomials of degree $k$ (@thm:wedge-symmetric-basis).
- If $1 + 1 \ne 0$, $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$, with $\mathrm{Sym} \cong S^2 V$ and $\mathrm{Alt} \cong \Lambda^2 V$ (@prop:wedge-tensor-square).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $u \wedge v$ | the wedge of two vectors, or the wedge product of a k-vector and an l-vector | @sec:wedge-powers |
| $\Lambda^{k} V$ | the k-th exterior power of a vector space or of a linear map, as \Lambda^k V and \Lambda^k T | @sec:wedge-powers |
| $C_{k}(A)$ | the k-th compound matrix of a matrix, the matrix of its minors of size k | @sec:wedge-determinant |
| $\mathbb{P}(W)$ | the projective space of a vector space W, the set of the lines through 0 in W | @sec:wedge-plucker |
| $\mathrm{Gr}(k, V)$ | the Grassmannian, the set of the k-dimensional subspaces of a vector space | @sec:wedge-plucker |
| $\mathrm{vol}$ | the volume element of an oriented inner product space, the wedge of a positive orthonormal basis | @sec:wedge-volume |
| $\star \alpha$ | the Hodge star of a k-vector | @sec:wedge-volume |
| $S^{k} V$ | the k-th symmetric power of a vector space | @sec:wedge-symmetric |
