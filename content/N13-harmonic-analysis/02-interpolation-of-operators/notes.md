---
title: Notes
---

## History

W. H. Young bounded Fourier coefficients for the exponents $p' = 4, 6, \dots$ [@young1912], by a convolution: $\lVert \hat f \rVert_4^2 = \lVert f * f \rVert_2 \le \lVert f \rVert_{4/3}^2$. Hausdorff treated all $p' \ge 2$ [@hausdorff1923]. M. Riesz proved the convexity of the logarithm of the norm in 1926, for bilinear forms and exponents with $p_j \le q_j$ [@rieszm1926]. His student Thorin extended the theorem to complex scalars and the full square in 1939 [@thorin1939]. His thesis of 1948 has the proof by analytic functions in a strip, and more general theorems [@thorin1948].

Marcinkiewicz announced his theorem in a note of two pages in 1939 [@marcinkiewicz1939]. He died in the war, and Zygmund published the proofs in 1956 [@zygmund1956]. Stein's theorem on analytic families is from the same year [@stein1956]. Stein and Weiss proved the theorem on indicator functions in 1959 [@steinweiss1959], and Hunt studied the spaces $L^{p,q}$ [@hunt1966]. Lorentz had introduced spaces of this kind in 1950 [@lorentz1950].

Hardy and Littlewood treated fractional integrals on the line in 1928 [@hardylittlewood1928], and Sobolev treated $\mathbb{R}^n$ in 1938 [@sobolev1938]. The proof here is Hedberg's [@hedberg1972]. Babenko found the best constant of the Hausdorff-Young inequality for $p' = 4, 6, \dots$ in 1961 [@babenko1961], and Beckner found it for all $p$ [@beckner1975].

## Where it goes

Chapter 3 uses @thm:hip-restricted for the Hilbert transform, and Chapter 4 uses @thm:hip-marcinkiewicz for singular integrals. Chapter 10 uses it for means over spheres, and Chapter 11 needs @thm:hip-hls for the theorem of Stein and Tomas.

## Other books

[@grafakos2014, Chapter 1] has both theorems and the Lorentz spaces. [@steinweiss1971, Chapter V] has the theorems of this chapter with the rearrangement, and [@stein1970, Chapter V] has fractional integration and Sobolev spaces.

Mathlib has the three lines theorem as `Complex.HadamardThreeLines.norm_le_interpStrip_of_mem_verticalClosedStrip` [@mathlib2026]. It has neither of the two interpolation theorems. The separate Carleson project in Lean has a version of the theorem of Marcinkiewicz.
