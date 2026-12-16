---
title: Summary
---

- An operator $T$ on a space $V$ of finite dimension makes $V$ a finitely generated torsion module $V_T$ over $F[x]$ (@def:canf-module-of-operator). Its submodules are the $T$-invariant subspaces, its cyclic submodules are the cyclic subspaces, and its annihilator is $(m_T)$ (@prop:canf-submodules-invariant, @prop:canf-annihilator-minpoly).
- For every field, $0 \to F[x]^n \to F[x]^n \to V_A \to 0$ with the first map $xI - A$ is exact, so $xI - A$ presents $V_A$ (@thm:canf-presentation).
- The Smith normal form of $xI - A$ is $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$. The structure theorem gives $V_A \cong \bigoplus F[x]/(d_i)$, and the basis $1, x, \dots$ of each summand gives the rational canonical form $C(d_1) \oplus \dots \oplus C(d_s)$, which is unique (@thm:canf-rational, @alg:canf-rational).
- $A$ and $B$ are similar exactly when $V_A \cong V_B$, exactly when $xI - A$ and $xI - B$ have the same Smith normal form. The invariant factors are a complete list of similarity invariants, and they do not change when the field grows (@thm:canf-similarity, @prop:canf-field-extension).
- When $\chi_A$ splits, each elementary divisor $(x - \lambda)^e$ gives a Jordan block $J_e(\lambda)$, and the Jordan form exists and is unique (@thm:canf-jordan). The number of blocks for $\lambda$ of size at least $k$ is $\operatorname{rank}(A - \lambda I)^{k-1} - \operatorname{rank}(A - \lambda I)^k$ (@prop:canf-block-count, @alg:canf-jordan).
- $\chi_A = d_1 \cdots d_s$ and $m_A = d_s$, so $\chi_A(A) = 0$ (@thm:canf-cayley-hamilton). $m_A \mid \chi_A \mid m_A^{\,s}$ (@cor:canf-char-min), and $A$ is diagonalizable exactly when $m_A$ is a product of distinct linear factors (@prop:canf-diagonalizable).
- The structure theorem over $\mathbb{Z}$ and over $F[x]$ is one theorem. Primes match irreducible polynomials, cyclic groups match companion matrices, the order matches $\chi_T$, the exponent matches $m_T$, and groups of order $p^n$ match nilpotent $n \times n$ matrices (@sec:canf-dictionary).
- Over a field with $q$ elements there are $q^2 + q$ similarity classes of $2 \times 2$ matrices, and $\mathrm{GL}_2$ has $q^2 - 1$ conjugacy classes (@prop:canf-classes-gl2).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V_T$ | the module over $F[x]$ of an operator $T$ | @sec:canf-module |
| $m_T$ | the minimal polynomial of $T$, the generator of the annihilator of $V_T$ | @sec:canf-module |
| $\chi_A$ | the characteristic polynomial $\det(xI - A)$, the product of the invariant factors | @sec:canf-cayley-hamilton |
| $J_k(\lambda)$ | the Jordan block of size $k$ with the eigenvalue $\lambda$ | @sec:canf-jordan |
| $\mathrm{GL}_n(F)$ | the group of invertible $n \times n$ matrices over $F$ | @sec:canf-finite-fields |
