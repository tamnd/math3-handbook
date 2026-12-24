---
title: Summary
---

- A $\mathbb{Z}/n$-module is an abelian group killed by $n$ (@prop:lmod-zn-modules). A $k[x]$-module is a space with one matrix, and a $k[x, y]$-module is a space with two commuting matrices, up to simultaneous conjugation (@prop:lmod-commuting-pairs). Over $\mathbb{F}_2^2$ there are $88$ commuting pairs in $28$ classes.
- A left module over any ring has $(rs)m = r(sm)$ (@def:lmod-left-module). The examples are the columns over $M_n(k)$, which have no submodules other than $0$ and $k^n$, and the modules over $k[G]$, which are representations of $G$ (@prop:lmod-group-action). The quaternions are a module, and so is $k[x]$ over the Weyl algebra, which has no nonzero module of finite dimension in characteristic $0$ (@prop:lmod-weyl-no-finite).
- A right module has $m(rs) = (mr)s$ and is a left module over the opposite ring $R^{\mathrm{op}}$ (@prop:lmod-right-is-left). A bimodule carries a left and a right action that commute (@def:lmod-bimodule).
- Submodules, quotients, the isomorphism theorems and direct sums work over any ring. But $\operatorname{Hom}_R(M, N)$ is only an abelian group, and $m \mapsto rm$ is a homomorphism only for $r$ in the center.
- $\operatorname{End}_R(R) \cong R^{\mathrm{op}}$ (@thm:lmod-end-of-r) and $\operatorname{End}_R(R^n) \cong M_n(R^{\mathrm{op}})$ (@thm:lmod-end-free). The idempotents of $\operatorname{End}_R(M)$ correspond to the decompositions $M = N \oplus K$ (@thm:lmod-summands-idempotents). @alg:lmod-commutant computes the commutant of a list of matrices, and @alg:lmod-submodules lists the submodules of a finite module.
- A representation of a quiver is a module over its path algebra (@prop:lmod-quiver-modules). The representations of one arrow are sums of three indecomposables, counted by the rank (@prop:lmod-two-vertex).
- A ring with a homomorphism to a division ring has invariant basis number (@thm:lmod-ibn-division), and so does every nonzero commutative ring. The ring of endomorphisms of a space of countable dimension has $R \cong R^2$ (@prop:lmod-no-ibn).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| ${}_RM$ | a left $R$-module $M$ | @sec:lmod-left |
| $M_R$ | a right $R$-module $M$ | @sec:lmod-right |
| ${}_RM_S$ | an $(R, S)$-bimodule $M$ | @sec:lmod-right |
| $V_A$ | the $k[x]$-module of the matrix $A$ | @sec:lmod-concrete |
| $k[G]$ | the group algebra of a group $G$ over $k$ | @sec:lmod-left |
| $\mathbb{H}$ | the quaternions | @sec:lmod-left |
| $A_1(k)$ | the Weyl algebra over $k$ | @sec:lmod-left |
| $T_2(k)$ | the upper triangular 2 by 2 matrices | @sec:lmod-left |
| $R^{\mathrm{op}}$ | the opposite ring of $R$, with the product $r * s = sr$ | @sec:lmod-right |
| $\operatorname{End}_R(M)$ | the ring of endomorphisms of $M$ | @sec:lmod-endomorphisms |
| $\rho_a$ | right multiplication by $a$ | @sec:lmod-endomorphisms |
| $S'$, $S''$ | the commutant and the double commutant of a set of matrices | @sec:lmod-endomorphisms |
| $kQ$ | the path algebra of a quiver $Q$ over $k$ | @sec:lmod-quivers |
