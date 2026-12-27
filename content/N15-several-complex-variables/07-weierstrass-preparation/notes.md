---
title: Notes
---

## History

Weierstrass called the preparation theorem the "Vorbereitungssatz". It opens a paper on functions of several variables in the second volume of his works [@weierstrass1895]. A footnote there says that he had presented the theorem repeatedly in his university lectures since 1860. His proof uses the logarithmic derivative and the power sums of the zeros, as ours does.

Puiseux studied the roots of an algebraic equation $f(u, z) = 0$ near a point where some of them become equal. He showed that the roots form systems in which one turn of $z$ moves each root to the next, and that they are convergent series in fractional powers [@puiseux1850]. Our proof of @thm:wprp-puiseux follows this path.

Rückert used the algebra of the ring of germs. He proved in 1933 that a germ which vanishes on the common zeros of an ideal has a power in the ideal [@ruckert1933]. Noguchi writes that the importance of this paper was not seen at first, and that its ideas later became basic for spaces with singular points and for coherent sheaves [@noguchi2018]. We prove Rückert's theorem in Chapter 8.

## Where it goes

Chapter 8 studies the common zeros of an ideal of $\mathcal{O}_n$. It starts from @thm:wprp-noether, and it uses @prop:wprp-coprime to pass from one point to the near points. Chapter 9 proves with @thm:wprp-division and @lem:wprp-hensel that relations between holomorphic functions have finitely many generators, near a point and not only at it. The bounds of @thm:wprp-bounds return in Chapter 10, where sections of a sheaf over a larger set are limits, and in the last chapter.

## Other books

Hörmander treats the local theory in the sixth chapter of his book [@hormander1990], and Gunning and Rossi in their second chapter [@gunningrossi2009]. Grauert and Remmert have a chapter on local Weierstrass theory in their book on coherent sheaves [@grauertremmert1984].

## Lean

Mathlib has the formal versions of two theorems of this chapter, for one variable over a complete local ring [@mathlib2026]. A division of formal series is `PowerSeries.IsWeierstrassDivisionAt`, and its existence is `PowerSeries.exists_isWeierstrassDivision`. A preparation is `PowerSeries.IsWeierstrassFactorization`. The discriminant is `Polynomial.discr`, and formal series in several variables are `MvPowerSeries`. With the ring $\mathbb{C}[[z_1, \dots, z_{n - 1}]]$ as the coefficients these are statements on $\hat{\mathcal{O}}_n$. The convergent forms with bounds, the closed modules and the convergent Puiseux series are not there.
