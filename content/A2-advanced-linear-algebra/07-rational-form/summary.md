---
title: Summary
---

- An operator $T$ on $V$ makes $V$ a module $V_T$ over $F[x]$, with $p \cdot v = p(T)v$ (@def:rcf-module-of-operator). Submodules are the invariant subspaces, module maps are the linear maps that commute with the operators, and an isomorphism $V_A \cong V_B$ is a similarity (@prop:rcf-dictionary).
- The cyclic subspace $Z(v)$ has the basis $v, Tv, \dots, T^{d-1}v$ with $d = \deg m_{T,v}$, and in this basis $T$ has the companion matrix $C(m_{T,v})$ (@thm:rcf-cyclic-companion). The characteristic and minimal polynomials of $C(p)$ are both $p$.
- Row and column operations over $F[x]$ bring each square polynomial matrix to its Smith form $\operatorname{diag}(d_1, \dots, d_n)$ with $d_1 \mid d_2 \mid \dots$, and $d_j = D_j / D_{j-1}$ with $D_j$ the gcd of the $j \times j$ minors (@thm:rcf-smith-form).
- The invariant factors of $A$ are the nonconstant entries of the Smith form of $xI - A$. Their product is $\chi_A$ (@eq:rcf-product), and similar matrices have the same invariant factors (@prop:rcf-similar-same).
- Each $A$ is similar to exactly one matrix $C(d_1) \oplus \dots \oplus C(d_s)$ with $d_1 \mid \dots \mid d_s$, its rational canonical form, and $m_A = d_s$ (@thm:rcf-rational-form).
- Two matrices are similar exactly when $xI - A \approx xI - B$ over $F[x]$, exactly when they have the same invariant factors (@thm:rcf-similarity). An operator is cyclic exactly when $m_T = \chi_T$ (@cor:rcf-cyclic-test).
- The elementary divisors are the prime powers $q^e$ in the factored invariant factors. Each matrix is similar to the sum of their companion matrices (@thm:rcf-elementary-form), and when $\chi_A$ splits this sum is the Jordan form (@cor:rcf-jordan-again).
- The invariant factors do not change when the field grows. So two matrices over $F$ that are similar over a larger field $K$ are similar over $F$ (@thm:rcf-field-independent).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V_T$ | the module over $F[x]$ of an operator $T$ | @sec:rcf-module |
| $Z(v)$ | the cyclic subspace of a vector $v$ under $T$ | @sec:rcf-cyclic |
| $C(p)$ | the companion matrix of a monic polynomial $p$ | @sec:rcf-cyclic |
