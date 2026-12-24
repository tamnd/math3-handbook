---
title: Summary
---

- Let $K$ be complete and $f \in \mathcal{O}[x]$ with $\bar f \neq 0$. A factorization of $\bar f$ into coprime factors lifts to a factorization $f = gh$ over $\mathcal{O}$, where $g$ keeps its degree (@thm:lhen-factorization). The value group can be dense.
- With $g$ monic there is only one lift, over every local ring (@cor:lhen-unique-factors). Coprime reductions mean that $\operatorname{Res}(g, h)$ is a unit (@lem:lhen-coprime).
- For an irreducible polynomial over a complete field the largest coefficient is the first or the last. If it is monic with an integral constant term, all coefficients are integral (@cor:lhen-ends).
- If $\lvert f(a) \rvert < \lvert f'(a) \rvert^2$, there is exactly one root nearer to $a$ than $\lvert f'(a) \rvert$, and Newton's method doubles the digits (@prop:lhen-newton).
- A local field with $q$ elements in the residue field contains exactly $q - 1$ roots of unity of order prime to $p$ (@prop:lhen-roots-of-unity). If $\lvert u - 1 \rvert < \lvert m \rvert^2$, then $u$ is an $m$-th power (@prop:lhen-powers).
- For $n$ equations in $n$ unknowns the determinant $J$ of the derivatives takes the place of $f'$ (@thm:lhen-several). For factors this gives the condition $\lVert f - g_0h_0 \rVert < \lvert \operatorname{Res}(g_0, h_0) \rvert^2$ (@cor:lhen-resultant).
- Over a local field, polynomials have a common zero in $\mathcal{O}^n$ exactly when they have one modulo each $\pi^m$. For forms we use primitive zeros (@prop:lhen-compactness).
- A smooth zero modulo $\pi$ lifts, and over it there are $q^{(n - 1)(m - 1)}$ zeros modulo $\pi^m$ (@prop:lhen-smooth). Over a singular zero there is no such rule (@ex:lhen-node).
- A local ring is henselian if simple roots lift. For valuation rings of rank one, the lifting of coprime factors and Newton's condition are equivalent to this (@thm:lhen-henselian). The algebraic elements of $\mathbb{Z}_p$ form a henselian ring that is not complete (@prop:lhen-algebraic).
- To factor $f \in \mathbb{Z}[x]$, factor modulo one prime, lift with doubled precision (@alg:lhen-lift), and test the products of the lifted factors. The bound $(M + 2)^d$ says how many digits are enough (@lem:lhen-coefficient-bound).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{O}$ | the valuation ring of $K$, short for $\mathcal{O}_K$ | @sec:lhen-opening |
| $\bar f$ | the reduction of a polynomial $f$ modulo the maximal ideal | @sec:lhen-factorization |
| $\lVert f \rVert$ | the Gauss norm of $f$, its largest absolute value of a coefficient | @sec:lhen-ends |
| $\operatorname{Res}(g, h)$ | the resultant, the determinant of the multiplication by $h$ modulo $g$ | @sec:lhen-factorization |
| $J(x)$ | the determinant of the matrix of derivatives of $n$ polynomials | @sec:lhen-several |
