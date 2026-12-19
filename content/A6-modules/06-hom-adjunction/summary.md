---
title: Summary
---

- $\operatorname{Hom}_R(M, N)$ is an abelian group, and a module when $R$ is commutative. $\operatorname{Hom}_R(R/I, N) \cong N[I]$, and over a principal ideal domain, for nonzero $a$ and $b$, $\operatorname{Hom}(R/(a), R/(b)) \cong R/(\gcd(a, b))$ (@prop:hadj-cyclic-hom). Maps out of a direct sum and into a product are families of maps, and maps between finite sums are matrices (@prop:hadj-sums-products). So the order of $\operatorname{Hom}(A, B)$ for finite abelian groups is a product of gcds (@alg:hadj-hom-groups).
- $\operatorname{Hom}_R(M, -)$ and $\operatorname{Hom}_R(-, N)$ are left exact but not exact (@thm:hadj-left-exact). $P$ is projective exactly when $\operatorname{Hom}_R(P, -)$ is exact (@thm:hadj-projective).
- The dual module $M^* = \operatorname{Hom}_R(M, R)$ forgets torsion: $(\mathbb{Z}/n)^* = 0$ and $\mathbb{Q}^* = 0$. The map $M \to M^{**}$ is natural, and an isomorphism for finitely generated projective $M$ (@prop:hadj-double-dual). For such $M$, $M^* \otimes N \cong \operatorname{Hom}(M, N)$ (@thm:hadj-dual-tensor).
- The tensor-Hom adjunction: $\operatorname{Hom}_S(M \otimes_R N, P) \cong \operatorname{Hom}_R(N, \operatorname{Hom}_S(M, P))$ for an $(S, R)$-bimodule $M$, by $f \mapsto (n \mapsto f(- \otimes n))$, and it is compatible with maps (@thm:hadj-adjunction).
- For $R \to S$, each $R$-linear map $M \to N$ into an $S$-module extends to exactly one $S$-linear map $S \otimes_R M \to N$ (@thm:hadj-scalars). For groups this is Frobenius reciprocity for the induced module $k[G] \otimes_{k[H]} V$, of dimension $[G : H] \dim V$ (@def:hadj-induced-module, @prop:hadj-frobenius-reciprocity).
- The matrices $X$ with $XA = BX$ form a space of dimension $\sum_{i, j} \deg \gcd(d_i, e_j)$ over the invariant factors (@thm:hadj-commuting-dimension). The commutant of $A$ has dimension at least $n$, with equality exactly when $A$ has one invariant factor (@exr:hadj-frobenius1910), and $XA - BX = C$ always has exactly one solution when the minimal polynomials are coprime.
- The adjunction, with no other input, proves that tensoring is right exact and keeps direct sums (@prop:hadj-left-adjoint).
