---
title: Summary
---

- $\operatorname{Tor}_i^R(M, N)$ and $\operatorname{Ext}_R^i(M, N)$ are derived functors of $\otimes$ and $\operatorname{Hom}$. We may resolve either variable (@thm:exto-tor-balance, @thm:exto-ext-balance).
- $N$ is flat exactly when $\operatorname{Tor}_1^R(R/I, N) = 0$ for all finitely generated right ideals $I$ (@thm:exto-flat). $\operatorname{pd} M \leq n$ exactly when $\operatorname{Ext}_R^{n+1}(M, -) = 0$ (@prop:exto-dimension).
- $\operatorname{Ext}^1(A, B)$ is the group of classes of extensions of $A$ by $B$ with the Baer sum (@thm:exto-extensions, @thm:exto-baer-sum). $\operatorname{Ext}^n(A, B)$ consists of the classes of exact sequences with $n$ inner terms (@thm:exto-yoneda), and the product is the splice (@prop:exto-yoneda-product).
- The Koszul complex of a regular sequence is a resolution (@thm:exto-koszul-regular). Over $S = k[x_1, \dots, x_n]$ it computes $\operatorname{Tor}_i^S(k, M)$, which is $0$ for $i > n$ (@cor:exto-koszul-tor).
- The cyclic modules decide the global dimension (@thm:exto-cyclic-test), and $\operatorname{gl.dim} R[x] = \operatorname{gl.dim} R + 1$ (@thm:exto-polynomial-ring).
- Every finitely generated module over $k[x_1, \dots, x_n]$ has a finitely generated free resolution of length at most $n$ (@thm:exto-hilbert). The minimal graded resolution has $\beta_{ij} = \dim_k \operatorname{Tor}_i^S(k, M)_j$ (@prop:exto-minimal-graded).
- Over a principal ideal domain $H(C \otimes D)$ and $H(C \otimes M)$ are given by $\otimes$ and $\operatorname{Tor}_1$, and $H(\operatorname{Hom}(C, M))$ by $\operatorname{Hom}$ and $\operatorname{Ext}^1$. The sequences are natural, and their splittings are not (@thm:exto-kunneth, @thm:exto-universal-coefficients).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Tor}_i^R(M, N)$ | the left derived functors of the tensor product | @sec:exto-tor |
| $\operatorname{Ext}^i_R(M, N)$ | the right derived functors of Hom | @sec:exto-ext |
| $\varepsilon_n$ | the sign $(-1)^{n(n+1)/2}$ | @sec:exto-ext |
| $c(\xi)$ | the class of an extension | @sec:exto-extensions |
| $K(x_1, \dots, x_n)$ | the Koszul complex of a sequence | @sec:exto-koszul |
| $H_i(x_1, \dots, x_n; M)$ | Koszul homology with coefficients in $M$ | @sec:exto-koszul |
| $\operatorname{gl.dim} R$ | the global dimension of a ring | @sec:exto-global |
| $S(-a)$ | the free graded module with a generator in degree $a$ | @sec:exto-hilbert |
| $\beta_{ij}$ | the graded Betti numbers of a module | @sec:exto-hilbert |
