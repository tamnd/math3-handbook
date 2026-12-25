---
title: Notes
---

## History

Isaac Newton sorted the real cubics into species in a work that he published in 1704 [@newton1704]. He also stated that every cubic is a central projection of one of the form $y^2 = ax^3 + bx^2 + cx + d$, which is close to @thm:pcrv-cubics. Gabriel Cramer studied the singular points of curves in his book of 1750. He counted that $\frac{1}{2}d(d + 3)$ points determine a curve of degree $d$ in general [@cramer1750]. Leonhard Euler explained in a paper printed in the same year why nine points need not determine a cubic: the conditions can depend on each other, as in @ex:pcrv-grid [@euler1750].

Julius Plücker wrote on the singular points, the flexes and the bitangents of curves, also in his book of 1839 [@plucker1839]. Otto Hesse introduced the determinant of the second derivatives in 1844 [@hesse1844]. Axel Harnack proved the bound of @exr:pcrv-harnack in 1876 and showed that it is reached for every degree [@harnack1876].

## Where it goes

Chapter 7 defines the intersection multiplicity of two curves at a point, and proves Bézout's theorem. Then a smooth curve of degree $d \ge 2$ has at most $3d(d - 2)$ flexes in characteristic $0$. Chapter 8 uses the order at a smooth point for divisors on curves. Chapter 9 blows up singular points, and there the type $A_n$ becomes $A_{n - 2}$. In characteristic $2$ and $3$ a smooth cubic has the longer equation
$$ y^2z + a_1xyz + a_3yz^2 = x^3 + a_2x^2z + a_4xz^2 + a_6z^3 . $$

Volume T4 studies cubics with rational coefficients, and uses the normal form for the group law on a smooth cubic. In Volume G6 a smooth complex curve is a Riemann surface, and the order at a point is the order of a holomorphic function. For the branches of an arbitrary singular point one needs power series with fractional exponents. If $\operatorname{char} k = 0$, all roots of a polynomial in $y$ over $k((x))$ lie in the fields $k((x^{1/n}))$. This is the theorem of Puiseux, and Volume G29 treats it. In the language of schemes, a curve with repeated components is the scheme $\operatorname{Proj} k[x, y, z]/(F)$.

In Mathlib [@mathlib2026] `WeierstrassCurve` is a cubic given by the five coefficients above, and `WeierstrassCurve.Δ` is its discriminant. For $y^2 = x^3 + ax + b$ it is $-16(4a^3 + 27b^2)$. The predicate for the rings of @thm:pcrv-dvr is `IsDiscreteValuationRing`.

## Other books

Fulton treats multiplicities and tangent lines in Chapter 3 and linear systems in Chapter 5 [@fulton1969]. The book of Brieskorn and Knörrer is about plane curves only. It has many pictures and much history, and its last chapter studies singular points [@brieskornknorrer1986]. Reid begins with conics and cubics in Sections 1 and 2 [@reid1988]. Shafarevich discusses plane curves, singular points and rational parametrizations in Chapter I, Section 1 [@shafarevich2013].
