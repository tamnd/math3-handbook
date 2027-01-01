---
title: Notes
---

## History

In 1916 H. Weyl defined the sequences that are equidistributed modulo 1, and he proved his criterion by exponential sums [@weyl1916]. J. F. Koksma proved the error bound of @thm:qmcd-koksma in one variable in 1942 [@koksma1942], and E. Hlawka proved the bound in $d$ variables with the variation of Hardy and Krause in 1961 [@hlawka1961]. S. K. Zaremba used integration by parts in several variables for such bounds in 1968 [@zaremba1968], and the identity in the proof of @thm:qmcd-koksma-hlawka carries the names of Hlawka and Zaremba.

K. F. Roth proved the lower bound of @thm:qmcd-roth in 1954 with an orthogonal function method [@roth1954]. W. M. Schmidt proved the bound $\log n/n$ for the star discrepancy in the square in 1972 [@schmidt1972b], and Bilyk, Lacey and Vagharshakyan improved Roth's bound in all dimensions $d \ge 3$ in 2008 [@bilyk2008].

J. H. Halton built his sequences in coprime bases in 1960 [@halton1960]. N. M. Korobov introduced the rules with the points $\{k z/n\}$ in 1959 [@korobov1959], and I. M. Sobol' built his nets and sequences in base 2 in 1967 [@sobol1967]. T. T. Warnock computed the $L^2$ discrepancy of point sets by the formula of @prop:qmcd-l2-formula in 1972 [@warnock1972]. A. B. Owen introduced the scrambling of nets in 1995 [@owen1995], and he computed its variance in 1997 [@owen1997a; @owen1997b]. I. H. Sloan and H. Woźniakowski introduced the weights $\gamma_j$ in 1998 [@sloan1998]. Caflisch, Morokoff and Owen defined two kinds of effective dimension in 1997 [@caflisch1997].

## Where it goes

Chapter 6 leaves the cube: it samples laws that we know only up to a constant, by Markov chains. The planned volume on uncertainty quantification needs the randomly shifted lattice rules of @sec:qmcd-randomized for elliptic equations whose coefficient depends on countably many uniform parameters. Kuo, Schwab and Sloan bound their error with a constant that does not depend on the number of parameters [@kuo2012], and a multilevel version lowers the cost [@kuo2015].

## Other books

[@niederreiter1992] is the classic monograph on discrepancy, nets, sequences and lattice rules, [@kuipers1974] on equidistribution modulo 1, [@matousek1999] on geometric discrepancy and [@sloan1994] on lattice rules. This chapter follows the survey [@dick2013] for the weighted spaces, @thm:qmcd-cbc and the scrambled nets. [@owen2013] is A. B. Owen's free book on Monte Carlo methods.

Mathlib has the digits of a natural number as `Nat.digits`, with `Nat.digits_lt_base`, the geometric sum as `geom_sum_eq`, and the functions of bounded variation on a set as `BoundedVariationOn` with the variation `eVariationOn` [@mathlib2026]. Discrepancy, the inequalities of Koksma and Hlawka, nets and lattice rules are not in Mathlib.
