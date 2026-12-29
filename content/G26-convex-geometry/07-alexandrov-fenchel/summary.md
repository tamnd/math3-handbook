---
title: Summary
---

- In the plane, $\operatorname{vol}(K + tL)$ is a quadratic polynomial in $t$ with real roots, and this is Minkowski's first inequality. The Alexandrov-Fenchel inequality says the same for each pair of slots of a mixed volume (@thm:alfe-main).
- A symmetric bilinear form has one positive direction (@def:alfe-one-positive) exactly when the reversed inequality of Cauchy and Schwarz holds, and for a matrix exactly when one eigenvalue is positive (@lem:alfe-hyperbolic). An irreducible symmetric matrix with entries $\ge 0$ off the diagonal has a simple largest eigenvalue with a positive eigenvector (@lem:alfe-perron).
- The strongly isomorphic simple polytopes of a class $\mathcal{C}$ have the facet numbers $h(K)$ in an open cone $H$ (@lem:alfe-strong-space). Mixed volumes extend to a symmetric multilinear form on $\mathbb{R}^m$ (@prop:alfe-multilinear), and the facets of a class form classes one dimension lower (@lem:alfe-facets, @prop:alfe-facet-formula).
- Induction on $n$ proves the inequality for a class (@thm:alfe-polytopes): the matrix $A$ of the form has $Ac = c$, each eigenvalue is $\ge 1$ or $\le 0$, and Perron's lemma leaves one positive eigenvalue. Approximation then gives all convex bodies (@thm:alfe-main).
- Mixed volumes $V(K[m - j], L[j], C_{m+1}, \dots, C_n)$ form log-concave sequences without internal zeros (@cor:alfe-log-concave, @prop:alfe-long). The quermassintegrals satisfy $W_j^{k - i} \ge W_i^{k - j} W_k^{j - i}$ (@cor:alfe-quermass), and each mixed volume has a general Brunn-Minkowski inequality (@thm:alfe-general-brunn-minkowski).
- The same method proves Alexandrov's inequality for mixed discriminants of positive semidefinite matrices (@thm:alfe-mixed-discriminants). Diagonal matrices turn it into a quadratic inequality for permanents (@cor:alfe-permanent).
- The numbers $N_i$ of linear extensions of a poset with a fixed element in place $i$ are mixed volumes of two order polytopes, so they form a log-concave sequence (@thm:alfe-stanley).
- Equality can hold for bodies that are not homothetic (@ex:alfe-cut-cube). In dimension three, equality means that the support functions agree up to a homothety on the $1$-extreme normals of the third body (@thm:alfe-equality-three, stated without proof).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\langle x, y \rangle_p$ | the inner product $\sum_i p_i x_i y_i$ with weights $p_i > 0$ | @sec:alfe-forms |
| $\mathcal{C}$ | the class of a simple polytope $P_0$ | @sec:alfe-fan |
| $h(K)$ | the vector of facet numbers $h_K(u_1), \dots, h_K(u_m)$ | @sec:alfe-fan |
| $H$ | the open cone of the vectors $h(K)$, $K \in \mathcal{C}$ | @sec:alfe-fan |
| $J(i)$ | the set of neighbours of facet $i$ | @sec:alfe-fan |
| $L_i$ | the linear map from facet numbers of $K$ to facet numbers of $\pi_i F_i(K)$ | @sec:alfe-fan |
| $V_i$ | the mixed volume in $u_i^\perp$ of the class $\mathcal{C}_i$ | @sec:alfe-fan |
| $A^{(i)}$ | the matrix $A$ without row $i$ and column $i$ | @sec:alfe-discriminants |
| $E_i$ | the matrix $e_i e_i^{\mathsf T}$ | @sec:alfe-discriminants |
| $\operatorname{per}(b_1, \dots, b_k)$ | the permanent of the matrix with the rows $b_i$ | @sec:alfe-discriminants |
| $N_i$ | the number of linear extensions with $\sigma(z) = i$ | @sec:alfe-orders |
| $K_s$ | the section $t_z = s$ of the order polytope of $P$ | @sec:alfe-orders |
