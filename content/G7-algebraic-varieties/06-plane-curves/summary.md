---
title: Summary
---

- An algebraic plane curve is a nonzero form $F$ up to a constant factor, and repeated factors are allowed (@def:pcrv-curve). The curves of degree $d$ form a projective space of dimension $\frac{1}{2}d(d + 3)$.
- The lowest part of the equation at $p$ gives the multiplicity $m_p(F)$ and the tangent lines (@def:pcrv-multiplicity). They do not depend on the coordinates (@prop:pcrv-invariant).
- A point is smooth on $F$ if $m_p(F) = 1$. Then its local ring is a discrete valuation ring, and each line through $p$ except the tangent gives a uniformizer (@thm:pcrv-dvr).
- A line through $p$ meets $F$ at $p$ with order at least $m_p(F)$, and with a larger order exactly when it is a tangent line (@prop:pcrv-lines).
- If $\operatorname{char} k \ne 2$, a double point on no repeated component is formally equivalent to the origin on $y^2 = x^{n + 1}$ for exactly one $n \ge 1$ (@thm:pcrv-double-points). The number $n$ comes from completing the square.
- If $2(d - 1) \ne 0$ in $k$, the flexes are the smooth points where the Hessian is $0$ (@thm:pcrv-hessian). A smooth curve of degree at least $3$ then has a flex (@cor:pcrv-flex).
- If $\operatorname{char} k \ne 2, 3$, every irreducible cubic is $y^2z = x^3 + axz^2 + bz^3$ in suitable coordinates, and it is smooth exactly when $4a^3 + 27b^2 \ne 0$. There is one irreducible cubic with a node and one with a cusp, up to coordinates (@thm:pcrv-cubics).
- A point of multiplicity $m$ costs $\frac{1}{2}m(m + 1)$ conditions. For several points this is an upper bound (@prop:pcrv-conditions).
- An irreducible curve of degree $d$ with a point of multiplicity $d - 1$ is rational (@prop:pcrv-monoid).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $m_p(F)$, $m_p(f)$ | the multiplicity of the point $p$ on the curve | @sec:pcrv-multiplicity |
| $\operatorname{ord}_p(G)$ | the order of a function or a form at a smooth point $p$ of a curve | @sec:pcrv-order |
| $A_n$ | the type of a double point that looks like $y^2 = x^{n + 1}$ | @sec:pcrv-double |
| $H(F)$, $h_F$ | the matrix of the second derivatives of $F$, and its determinant | @sec:pcrv-hessian |
| $S_d$ | the space of the forms of degree $d$ in $x, y, z$, with $0$ | @sec:pcrv-systems |
