---
title: Sturm-Liouville problems
---

## Regular problems as self-adjoint operators {#sec:sadj-link-n4 link=N4}

This optional section links the chapter to N4 Chapter 8, where Sturm-Liouville problems are solved with Green's functions. The rest of the book does not depend on it.

A [[regular-sturm-liouville-problem|regular Sturm-Liouville problem]] (@def:strm-regular) asks for the $\lambda$ and $y \ne 0$ with $-(p y')' + q y = \lambda w y$ on a bounded closed interval $[a, b]$, together with the separated conditions @eq:strm-conditions at the two ends. Take $p = w = 1$ to keep the formulas short; for general $p$ and $w$ the space is $L^2([a, b], w \, dx)$ and the operator is $w^{-1}(-(p y')' + q y)$, and the argument does not change.

Both ends are regular, so every solution of $\tau u = z u$ is of class $C^2$ on the closed interval $[a, b]$ and square integrable: both ends are in the limit circle case. The minimal operator, $\tau$ on $C_c^\infty(a, b)$, has the deficiency indices $(2, 2)$, as in @sec:sadj-extensions for $q = 0$, and its adjoint is $\tau$ on $H^2(a, b)$. N4's Lagrange identity (@prop:strm-lagrange) is the boundary form @eq:sadj-boundary-form-interval, now with a potential. By part 3 of @thm:sadj-extensions, the self-adjoint extensions are the restrictions of $\tau$ to the $u \in H^2(a, b)$ whose boundary vector $(u(a), u'(a), u(b), u'(b))$ lies in a $2$-dimensional subspace of $\mathbb{C}^4$ on which the boundary form vanishes.

The separated conditions of @def:strm-problem are such subspaces. If $(u(b), u'(b))$ and $(v(b), v'(b))$ are both multiples of the real vector $(\sin\beta, \cos\beta)$, then $\overline{v(b)} u'(b) - \overline{v'(b)} u(b) = 0$, and in the same way at $a$. So every problem of N4 Chapter 8 is a self-adjoint operator. Its eigenvalues are real and its eigenfunctions orthogonal (@thm:strm-real-orthogonal) because self-adjoint operators have real spectrum (@prop:sadj-resolvent-bound) and symmetric operators have orthogonal eigenvectors for different eigenvalues. The family of all self-adjoint extensions is larger, of real dimension $4$. It also contains coupled conditions such as the periodic one, which N4 does not treat and which give eigenvalues of multiplicity $2$.

N4 proves the expansion in eigenfunctions (@thm:strm-expansion) with Green's function (@prop:strm-green-compact), which is the kernel of the resolvent $R(z)$ of the self-adjoint operator; Chapter 4 proves it again from the compactness of $R(z)$. Weyl's alternative of @sec:sadj-weyl is the step from regular to [[sturm-liouville-problem|singular problems]]: a singular end needs a condition exactly in the limit circle case, as a regular end does.

::: check chk:sadj-link-n4
1. Show that the Dirichlet conditions $y(a) = y(b) = 0$ are the conditions @eq:strm-conditions with $\alpha = 0$ and $\beta = \pi$.
2. Why is the end $b$ of a regular problem in the limit circle case?
:::
