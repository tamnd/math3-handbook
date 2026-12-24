---
title: Summary
---

- A representation of $G$ over $k$ is a homomorphism $\rho: G \to \mathrm{GL}(V)$, and its degree is $\dim V$ (@def:rgal-representation). The triangle gives $S_3$ two of them, of degrees $2$ and $3$, and a change of basis keeps the traces.
- The trivial, sign, permutation (@def:rgal-permutation) and regular (@def:rgal-regular) representations exist for many groups. The trace of a permutation matrix counts fixed points. $C_n$ acts by roots of unity, $D_4$ and $Q_8$ by $2 \times 2$ matrices, $S_n$ on the vectors with sum $0$, and $A_4$ and $S_4$ by rotations.
- Intertwining maps compare representations (@def:rgal-intertwining), and their kernels and images are subrepresentations (@prop:rgal-kernel-image). The plane of the triangle is irreducible (@prop:rgal-s3-irreducible), and irreducibility depends on the field.
- Representations of $G$ over $k$ are $k[G]$-modules, with intertwining maps as homomorphisms and irreducible representations as simple modules (@thm:rgal-modules). By Schur's lemma, the irreducible representations of a finite abelian group over $\mathbb{C}$ have degree $1$ (@thm:rgal-abelian-degree-one), and the center acts by scalars.
- The dual acts by $\rho(g^{-1})^{\mathsf{T}}$ (@def:rgal-dual), the tensor product by Kronecker products (@def:rgal-tensor), and $\operatorname{Hom}(V, W) \cong V^{*} \otimes W$ (@prop:rgal-dual-tensor-hom).
- $\operatorname{Hom}_G(V, W) = \operatorname{Hom}(V, W)^G$ (@thm:rgal-hom-invariants). Linear characters factor through $G/G'$ (@prop:rgal-linear-abelianization), and $S_n$ has exactly the trivial and the sign (@prop:rgal-sign-standard).
- $S_3$ has irreducible representations of degrees $1, 1, 2$ and $D_4$ of degrees $1, 1, 1, 1, 2$. Over $\mathbb{F}_2$ the shear of $C_2$ has an invariant line without an invariant complement.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\rho(g)$ | a representation of a group $G$ on a vector space $V$ | @sec:rgal-opening |
| $\mathrm{GL}(V)$ | the group of the invertible linear maps of a vector space $V$ | @sec:rgal-opening |
| $\operatorname{Hom}_G(V, W)$ | the intertwining maps from $V$ to $W$ | @sec:rgal-intertwiners |
| $V^{*}$ | the dual space of $V$, with the dual representation | @sec:rgal-constructions |
| $V^G$ | the invariant vectors of a representation $V$ of $G$ | @sec:rgal-invariants |
| $\chi(g)$ | a character of $G$; in this chapter a linear character | @sec:rgal-invariants |
