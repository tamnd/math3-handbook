---
title: Notes
---

## History

F. P. Ramsey proved his theorem in 1930, as a lemma in a paper on a problem of logic: the decision problem for a class of formulas [@ramsey1930]. He died in the same year, at the age of 26. The theorem became widely known through a paper of P. Erdős and G. Szekeres in 1935 [@erdos1935]. They found it again, in the setting of points in the plane, and proved the bound $R(s, t) \le \binom{s + t - 2}{s - 1}$ of Section 2. The party problem with six people appeared as a competition problem in the 1950s. A. W. Goodman counted the monochromatic triangles in 1959 [@goodman1959].

In 1947 Erdős proved the lower bound $R(k, k) > 2^{k/2}$ by counting [@erdos1947]. This short paper is often taken as the start of the probabilistic method of Chapter 15. R. E. Greenwood and A. M. Gleason computed $R(3, 4) = 9$, $R(3, 5) = 14$, $R(4, 4) = 18$ and $R(3, 3, 3) = 17$ in 1955 [@greenwood1955]. Later values needed computers: B. McKay and S. Radziszowski proved $R(4, 5) = 25$ in 1995. S. Radziszowski keeps a survey of all known small Ramsey numbers and bounds [@radziszowski2026]. Its most recent entries include the bound $R(5, 5) \le 46$ of V. Angeltveit and B. McKay [@angeltveit2024].

I. Schur proved his theorem in 1916, for congruences [@schur1916], and B. L. van der Waerden proved his in 1927 [@waerden1927]. Both came before Ramsey's paper. Later work showed that the three results belong to one theory. The book of R. L. Graham, B. L. Rothschild and J. H. Spencer is its standard reference [@graham1990].

## Where it goes

The gap between $\sqrt{2}^{\,k}$ and $4^k$ for $R(k, k)$ is a central question of combinatorics. M. Campos, S. Griffiths, R. Morris and J. Sahasrabudhe improved the base of the upper bound below 4 [@campos2026], the first exponential gain since 1935. The lower bound still comes from random colorings, and no explicit construction comes close to it.

Computers settle small cases. M. Heule proved $S(5) = 160$ with a SAT solver [@heule2018], and the proof of $R(4, 5) = 25$ was a large search. Such proofs raise the question of how to trust a computation, which formal proof checkers help to answer.

Ramsey theory reaches far beyond graphs. E. Szemerédi proved in 1975 that every set of integers with positive density contains arbitrarily long arithmetic progressions, a much stronger form of van der Waerden's theorem. B. Green and T. Tao proved in 2004 that the primes contain arbitrarily long arithmetic progressions. In logic, J. Paris and L. Harrington found in 1977 a variant of the finite Ramsey theorem that is true but cannot be proved in Peano arithmetic.

## Other books

Section 8.3 of D. B. West's textbook on graph theory treats Ramsey numbers with many exercises [@west2001]. M. Aigner and G. M. Ziegler present the counting proof of Erdős and other short arguments of this kind [@aigner2018]. The book of Graham, Rothschild and Spencer covers Ramsey theory in depth, with the theorems of Schur and van der Waerden and many generalizations [@graham1990].
