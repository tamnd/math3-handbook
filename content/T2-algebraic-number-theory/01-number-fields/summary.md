---
title: Summary
---

- A number field $K$ is a field of finite degree $n$ over $\mathbb{Q}$ (@def:nfld-number-field). It is $\mathbb{Q}[x]/(f)$ for one irreducible $f$, and a program computes in it with polynomials modulo $f$ (@alg:nfld-arithmetic).
- The integers of $K$ are the roots in $K$ of monic polynomials in $\mathbb{Z}[x]$. They form a ring $\mathcal{O}_K$ (@def:nfld-ring-of-integers), and $\alpha$ is in it exactly when its minimal polynomial has integer coefficients (@prop:nfld-minimal-polynomial).
- $\mathcal{O}_K \cap \mathbb{Q} = \mathbb{Z}$, each element of $K$ is an integer of $K$ divided by a positive integer, and each nonzero ideal of $\mathcal{O}_K$ contains a positive integer (@prop:nfld-fractions).
- For squarefree $d$ the integers of $\mathbb{Q}(\sqrt d)$ are $\mathbb{Z}[\sqrt d]$ for $d \equiv 2, 3 \pmod 4$ and $\mathbb{Z}[(1 + \sqrt d)/2]$ for $d \equiv 1 \pmod 4$ (@ex:nfld-quadratic). The field $\mathbb{Q}(\sqrt[3]{10})$ has the integer $(1 + \sqrt[3]{10} + \sqrt[3]{100})/3$ (@ex:nfld-cbrt10).
- $K$ has $n$ embeddings into $\mathbb{C}$, one for each root of $f$ (@prop:nfld-embeddings). With $r_1$ real embeddings and $r_2$ complex pairs, $r_1 + 2r_2 = n$ (@def:nfld-signature).
- $\mathcal{O}_K$ is a free abelian group of rank $n$ (@thm:nfld-integral-basis), and so is every nonzero ideal, with a finite quotient (@cor:nfld-ideal-rank). A basis $1, \alpha, \dots, \alpha^{n-1}$ of $\mathcal{O}_K$ need not exist (@def:nfld-power-basis).
- The house of $\alpha$ is the largest absolute value of a conjugate (@def:nfld-house). Finitely many integers of degree at most $n$ have house at most $B$ (@thm:nfld-bounded), and @alg:nfld-bounded lists them without rounding.
- A nonzero integer with all conjugates in the closed unit disc is a root of unity (@thm:nfld-kronecker).
- The roots of unity in $K$ form a finite cyclic group of even order $w_K$, and $\varphi(w_K)$ divides $n$ (@prop:nfld-roots-of-unity). Among the quadratic fields, $w_K = 4$ for $\mathbb{Q}(i)$, $w_K = 6$ for $\mathbb{Q}(\sqrt{-3})$, and $w_K = 2$ for the others.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{O}_K$ | the ring of integers of $K$ | @sec:nfld-integers |
| $\sigma_i$ | the $i$-th embedding of $K$ into $\mathbb{C}$ | @sec:nfld-embeddings |
| $r_1$ | the number of real embeddings of $K$ | @sec:nfld-embeddings |
| $r_2$ | the number of pairs of complex embeddings of $K$ | @sec:nfld-embeddings |
| $\operatorname{house}(\alpha)$ | the largest absolute value of a conjugate of $\alpha$ | @sec:nfld-house |
| $\mu_K$ | the group of roots of unity in $K$ | @sec:nfld-roots-of-unity |
| $w_K$ | the number of roots of unity in $K$ | @sec:nfld-roots-of-unity |
