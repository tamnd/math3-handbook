---
title: Summary
---

- A bilinear form has the matrix $A$ with $a_{ij} = B(v_i, v_j)$ and $B(u, v) = x^{\mathsf T}Ay$. A change of basis replaces $A$ by the congruent matrix $P^{\mathsf T}AP$. The rank does not change, and the determinant changes by a nonzero square.
- The radical of $B$ is the set of vectors orthogonal to all of $V$. The form is nondegenerate when its radical is 0, which holds exactly when $\det A \neq 0$.
- When $1 + 1 \neq 0$, every symmetric form has an orthogonal basis. Symmetric elimination finds it with $O(n^3)$ operations, and over $\mathbb{C}$ the rank is the only invariant.
- A quadratic form over a field has $Q(av) = a^2Q(v)$ and a bilinear form $B_Q(u, v) = Q(u + v) - Q(u) - Q(v)$. When $1 + 1 \neq 0$, polarization matches quadratic forms and symmetric bilinear forms one to one.
- Sylvester's law of inertia: the numbers $n_+$, $n_-$ and $n_0$ of positive, negative and zero squares do not depend on the orthogonal basis. Two real symmetric matrices are congruent exactly when they have the same signature.
- The signature can be found from the signs of the eigenvalues, from the signs of the pivots of symmetric elimination, or from the sign changes of the leading principal minors.
- The signature names the conics and the quadric surfaces, and the signature of the Hessian classifies a critical point when the Hessian is nondegenerate.
- An alternating form has $B(v, v) = 0$. It has a symplectic basis, so its rank is even and the rank is its only invariant. The determinant of an alternating matrix is the square of its Pfaffian.
- A Hermitian form changes by $P^*AP$. It has an orthogonal basis with the values $1$, $-1$ and $0$, and its signature counts the signs of the eigenvalues of its matrix.
- The real part of a Hermitian form is a symmetric form and the imaginary part is an alternating form. The determinant of a Hermitian $2 \times 2$ matrix is a real quadratic form of signature $(1, 3)$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{rad} B$ | the radical of a bilinear form | @sec:form-bilinear |
| $(n_+, n_-)$ | the signature of a real quadratic form | @sec:form-inertia |
| $J_m$ | the matrix of the standard alternating form on $F^{2m}$ | @sec:form-alternating |
| $\operatorname{Pf}(A)$ | the Pfaffian of an alternating matrix of even order | @sec:form-alternating |
