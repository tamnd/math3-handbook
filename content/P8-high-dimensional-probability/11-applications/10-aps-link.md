---
title: Compressed sensing in C6
---

## Given matrices and random matrices {#sec:aps-c6-link link=C6}

C6 treats the same recovery problem from the side of the matrix. There $k$ is the number of nonzero entries and $N$ the dimension. A given matrix recovers all $k$-sparse vectors exactly when no nonzero vector of its kernel has half of its $\ell^1$ norm or more in $k$ entries (@def:cpsr-null-space-property, @thm:cpsr-null-space). This is @prop:aps-kernel for all supports of size $k$ at once, and @eq:aps-null-space is the opposite inequality for one vector of the kernel.

The isometry constants of C6 use the squares $\lVert Ax \rVert^2$ and have the factor $1/\sqrt m$ in the matrix (@def:cpsr-isometry). With them the recovery needs only $2k$ coordinates, not $3k$, by a finer proof (@thm:cpsr-exact-recovery). The order of $m$ in @thm:aps-isometry cannot be improved for this purpose. If a matrix recovers all $2k$-sparse vectors, then $m \ge k \log(N/(4k))/\log 9$ (@thm:cpsr-lower-bound). C6 also has the algorithms that engineers use.
