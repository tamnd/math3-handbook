---
title: Notes
---

## History

Evert Nyström published his method in 1930 in an article in German on "the practical solution of integral equations" [@nystrom1930]. It has the three steps of @alg:nyst-solve: a rule in place of the integral, a linear system for the values at the nodes, and the equation itself as the formula for all other points. The article applies the method to boundary value problems.

Collectively compact sets of operators come from the work of Philip Anselone and Ramon Moore on approximate solutions of integral equations [@anselonemoore1964]. The article of 1968 by Anselone and Theodore Palmer names that work as the origin, and it studies the spectra [@anselonepalmer1968]. Suppose that the operators $T_n$ are collectively compact and $T_n u \to Tu$ for each $u$. Then the spectrum of $T_n$ lies in any given neighborhood of the spectrum of $T$ from some $n$ on. For one simple eigenvalue @exr:nyst-eigenvalue gives a rate.

The special weights for the logarithm are older than the name of Kress, under which they are often cited. The survey [@hao2014] says that the scheme is due to Martensen [@martensen1963] and Kussmaul [@kussmaul1969]. Rainer Kress added in 1990 a change of variables that puts many nodes near a corner [@kress1990]. The same survey compares four rules for logarithmic kernels. The scheme of this chapter converges the fastest, but it needs the splitting of the kernel in a formula, and it does not combine directly with the fast multipole method. Among the rules that change only a few weights, the one of Alpert [@alpert1999] gave 2 to 8 more digits than the one of Kapur and Rokhlin [@kapurrokhlin1997] with the same number of nodes.

Vladimir Rokhlin published a fast solver for the integral equations of potential theory in 1985 [@rokhlin1985]. The article with Leslie Greengard of 1987 is about the forces between many particles [@greengardrokhlin1987]. The version for uneven points, with a tree that is finer where the points are dense, followed in 1988 [@carrier1988].

Quadrature by expansion is from 2013 [@klockner2013]. The article has a theorem on the sum of two errors: one from the end of the local expansion, and one from the rule for its coefficients. The article of Barnett of 2014 explains the error of the plain sum near an analytic curve and studies local expansions as a repair [@barnett2014].

## Where it goes

We proved the bounds for the fast method with evenly spread points. For uneven points @sec:nyst-multipole only names the result, and for quadrature by expansion with its rule for the distance we gave the source. In space the powers of $z$ are replaced by spherical harmonics, and the tree has cubes in place of squares.

The volumes C1 and C3 treat the linear systems in general (@sec:nyst-link-condition, @sec:nyst-link-gmres). The planned volume C26 on randomized linear algebra finds low ranks without a formula for the kernel.

An equation of the first kind with a smooth kernel is outside this chapter. More nodes make it worse, as the table in @sec:nyst-link-condition shows, and @sec:hske-tikhonov has the remedy.

## Other books

[@atkinson1997] is a whole book on the subject of this chapter. It has degenerate kernels, projection methods, Nyström's method, iteration, and boundary integral equations in the plane and in space. [@kress2014] has the theory and the numerical methods in one book, with the logarithmic kernels of @sec:nyst-logarithm. The article [@trefethen2014] is a long and readable account of the trapezoid rule for periodic functions. For determinants [@bornemann2010] has error bounds, short programs, and a survey of the history.

In Mathlib [@mathlib2026] the trapezoid rule is `trapezoidal_integral`. The theorem `trapezoidal_error_le_of_c2` is its error bound for a function with two continuous derivatives, and `trapezoidal_error_le` has weaker assumptions. The lemma `isUnit_one_sub_of_norm_lt_one` gives the inverse of $I - B$ for $\lVert B \rVert < 1$, as in the proof of @thm:nyst-anselone. The theorem `isCompactOperator_of_tendsto` says that a limit in the norm of compact operators is compact. By @prop:nyst-no-norm it does not apply to the operators $K_n$ of a rule. Mathlib has no collectively compact sets of operators, no method of Nyström and no fast multipole method.
