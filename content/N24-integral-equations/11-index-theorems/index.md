---
title: "Fredholm index: the theorems of Noether and Gohberg-Krein"
---

Hold a rubber band around a nail in the wall. You can stretch it and bend it, but as long as it does not cross the nail, it goes around the nail the same number of times. Now take a linear equation $Au = g$ in infinitely many unknowns. It can have free constants in its solution, and it can have conditions on the right side. This chapter shows that for three families of integral equations the constants minus the conditions are, up to the sign, the number of turns of a curve around the point 0.

We met such counts three times. In Chapter 8 the number of solutions of a Riemann-Hilbert problem and of a singular integral equation was the winding number of the coefficient. In Chapter 9 the Wiener-Hopf equation on the half-line had null vectors or conditions, and their number was again a winding number. In Chapter 10 the right shift was injective but not onto, and its symbol $z$ goes once around 0. Each time a factorization of the symbol solved the equation, and the count was a by-product.

Here we go the other way. We do not solve the equations. We show that the count does not change when the symbol is deformed or when a compact operator is added. Then we deform the symbol to a power of $z$, where the count is known. This needs only that the symbol is continuous. The price is that we get the number and not the solutions.

The chapter starts with the curve of @fig:gkrn-regions and a table that a program makes. Then it joins two facts. An operator has an index exactly when it is invertible up to compact operators, and Toeplitz operators multiply like their symbols up to compact operators. The result is the theorem of Gohberg and Krein. It gives the spectrum, and a formula for the index as a trace. Noether's theorem for singular equations and the theorem for the half-line follow from it. At the end the symbols become matrices, or they get jumps.

::: figure fig:gkrn-regions {fig=n24-gkrn-regions width=0.62}
The curve that $a(z) = z^2 + \frac12 z$ describes when $z$ goes once around the unit circle. The large numbers 2, 1 and 0 say how often the curve goes around the points of a region. The five dots are the values of $\lambda$ in @ex:gkrn-opening.
:::

## Goals

After this chapter you can:

- decide if an operator is a Fredholm operator by an inverse up to compact operators;
- find the index of a Toeplitz operator from a drawing of its symbol curve;
- describe the spectrum of a Toeplitz operator with a continuous symbol, and say why the eigenvalues of its finite corners can miss most of it;
- compute an index as a difference of two traces;
- find the index of $aI + bS$ on a closed curve, with the right sign;
- carry a Wiener-Hopf operator to a Toeplitz operator, and find its index for a symbol that is only continuous;
- find the index for a matrix symbol from its determinant, and give an example with index 0 that is not invertible;
- close the curve of a symbol with jumps.

## Prerequisites

From N7 you need Fredholm operators and their index (@def:fred-operator, @def:fred-index, @prop:fred-index-product, @prop:fred-open, @thm:fred-index-stable), compact operators (@prop:fred-ideal, @prop:fred-weak-to-norm, @thm:fred-riesz, @prop:fred-solvability, @thm:fred-schauder), Hilbert-Schmidt operators (@def:cst-hilbert-schmidt, @thm:cst-hilbert-schmidt-kernel), the spectrum (@def:sptr-spectrum) and the bounded inverse theorem (@thm:omap-bounded-inverse).

From this volume you need Sections 2 to 4 of Chapter 10: the Hardy space, Toeplitz and Hankel operators (@sec:tplz-hardy, @sec:tplz-toeplitz, @sec:tplz-hankel). The winding number of a continuous function is in @sec:rhpr-index. @sec:gkrn-trace uses the trace of a product of two Hilbert-Schmidt operators (@prop:fdet-trace). @sec:gkrn-noether uses the operator $S$ on $L^2(\Gamma)$ (@sec:plem-circle, @prop:siec-regularity), and @sec:gkrn-half-line uses the Wiener-Hopf operator (@sec:whop-symbol). You can read Sections 1 to 6 of this chapter after Chapter 10 and @sec:rhpr-index.

From N8 you need Fejér's theorem (@thm:fejr-fejer), Parseval's identity (@prop:ltwo-polarized), the uniqueness of Fourier coefficients (@thm:fser-uniqueness) and the theorem of Plancherel (@thm:plch-plancherel). From N3 you need the Neumann series (@prop:cmap-neumann).

The conventions are those of Chapter 10. The circle has the measure 1, inner products are linear in the second place, and rows and columns start with the number 0. The index is the dimension of the null space minus the codimension of the range. The letter $S$ is the singular Cauchy operator, and the right shift is $T(z)$.
