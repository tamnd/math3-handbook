---
title: Sturm-Liouville problems
---

## Regular problems as self-adjoint operators {#sec:sadj-link-n4 link=N4}

This optional section links the chapter to N4 Chapter 8, where Sturm-Liouville problems are solved with Green's functions. The rest of the book does not depend on it.

A [[regular-sturm-liouville-problem|regular Sturm-Liouville problem]] (@def:strm-regular) asks for the $\lambda$ and $y \ne 0$ with $-(p y')' + q y = \lambda w y$ on $[a, b]$ and the separated conditions @eq:strm-conditions of @def:strm-problem. We take $p = w = 1$; in general the space is $L^2([a, b], w \, dx)$. Both ends are regular, hence in the limit circle case. As in @sec:sadj-extensions, the minimal operator $\tau$ on $C_c^\infty(a, b)$ has the indices $(2, 2)$ and the adjoint $\tau$ on $H^2(a, b)$. N4's Lagrange identity (@prop:strm-lagrange) is the boundary form @eq:sadj-boundary-form-interval with a potential.

The condition at $b$ says that $(y(b), y'(b))$ is a multiple of the real vector $(\sin\beta, \cos\beta)$, so the boundary form vanishes at $b$, and in the same way at $a$. So every problem of N4 Chapter 8 is a self-adjoint extension, and @thm:strm-real-orthogonal follows from @prop:sadj-resolvent-bound. On $[0, 1]$ the angles give the conditions of @sec:sadj-extensions:

1. Dirichlet: $\alpha = 0$ and $\beta = \pi$.
2. Neumann: $\alpha = \beta = \frac{\pi}{2}$.
3. Robin, $u'(0) = h u(0)$ and $u'(1) = -h u(1)$: $\cot\alpha = h$ and $\cot\beta = -h$.

Coupled conditions, such as the periodic one, are self-adjoint as well, but N4 does not treat them. N4's Green's function (@prop:strm-green-compact) is the kernel of the resolvent $R(z)$, and Chapter 4 proves the expansion @thm:strm-expansion again from the compactness of $R(z)$. Weyl's alternative is the step to [[sturm-liouville-problem|singular problems]].

::: check chk:sadj-link-n4
1. Which angles $\alpha$ and $\beta$ give the conditions $u(0) = 0$ and $u'(1) = 0$ on $[0, 1]$?
2. Why is the end $b$ of a regular problem in the limit circle case?
:::
