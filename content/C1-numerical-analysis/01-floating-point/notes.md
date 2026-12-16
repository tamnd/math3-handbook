---
title: Notes
---

## History

K. Zuse's relay computer Z3 of 1941 already used binary floating point. In the 1960s and 1970s each maker of computers had its own format and rules for rounding. W. Kahan led the work that became the standard IEEE 754 in 1985, revised in 2008 and 2019 [@ieee2019], and received the Turing Award in 1989 for it. His note on compensated summation [@kahan1965] is older.

J. Wilkinson created the analysis of rounding errors in the 1950s at the National Physical Laboratory in England. His paper [@wilkinson1959] described the polynomial of @sec:flp-conditioning, which he met by accident, and his book [@wilkinson1963] made backward error analysis the standard method. P. Sterbenz proved his lemma in 1974, and D. Goldberg's survey [@goldberg1991] brought these results to programmers. W. Horner published his method in 1819, but Chinese mathematicians of the thirteenth century and I. Newton knew it earlier.

## Where it goes

The standard model starts every error analysis of this volume. Chapter 2 uses the running bound of Horner's method to stop Newton's method. Chapter 7 proves the backward stability of Gaussian elimination from @eq:flp-model, and Chapter 11 turns the unstable recurrence of @sec:flp-stability into a theory of stability for multistep methods. C3 continues the analysis for numerical linear algebra.

Error-free transformations, as in @lem:flp-two-sum, give compensated Horner's methods and inner products as accurate as twice the precision [@muller2018]. Mixed precision uses formats of 16 bits, as bfloat16 with $u = 2^{-8}$, for most of the work and double precision where the analysis says it is needed.

## Other books

N. Higham [@higham2002], Chapters 1 to 5, is the reference for this chapter, with full proofs and history. M. Overton [@overton2001] is a short introduction to IEEE 754. J.-M. Muller and his coauthors [@muller2018] wrote the handbook of floating point arithmetic. L. Trefethen and D. Bau [@trefethenbau1997, Lectures 13 to 15] treat floating point and stability in the language of linear algebra.
