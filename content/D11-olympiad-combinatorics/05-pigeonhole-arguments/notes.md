---
title: Notes
---

## History

The pigeonhole principle has an old name in German, the Schubfachprinzip, the drawer principle, after P. G. L. Dirichlet. He used it in 1842 to approximate real numbers by fractions, the result that Section 3 meets again through Minkowski's theorem. The olympiad problems of this chapter come from four International Mathematical Olympiads. Problem 1 of the 14th olympiad, held in Toruń in 1972, is the problem of the ten numbers [@imo1972]. Problem 6 of the 20th olympiad, held in Bucharest in 1978, is the society of 1978 members [@imo1978]. Problem 4 of the 26th olympiad, held in Joutsa in 1985, is the problem of the fourth powers [@imo1985]. Problems 3 and 4 of the 42nd olympiad, held in Washington in 2001, are the problems of the 21 boys and 21 girls and of @exr:php-imo2001-p4 [@imo2001].

H. Minkowski found his theorem on convex sets and lattice points in the 1890s, and his book of 1896 gave the geometry of numbers its name [@minkowski1896]. H. F. Blichfeldt proved his lemma in 1914 [@blichfeldt1914]. With the lemma, Minkowski's theorem takes a few lines, and Blichfeldt used it to improve the bounds of Minkowski on the values of quadratic forms.

P. Erdős, A. Ginzburg and A. Ziv published their theorem in 1961 in a short paper of three pages [@egz1961]. It is now the start of zero-sum theory, which asks the same question in other abelian groups. The cycle lemma was proved by A. Dvoretzky and Th. Motzkin in 1947, in a paper on arrangements of votes [@dvoretzky1947]. G. N. Raney found it again in 1960 and used it to count the coefficients of the inverse of a power series [@raney1960].

I. Schur proved his theorem in 1916, as a step towards a result on Fermat's equation modulo a prime [@schur1916]. The value $S(5) = 160$ needed a large computation with a SAT solver, and its proof certificate was checked by a separate program [@heule2018].

Esther Klein asked about five points and a convex quadrilateral in Budapest in the early 1930s. P. Erdős and G. Szekeres answered her with the theorem on cups and caps and with the bound of @cor:php-convex-polygon [@erdos1935]. Klein and Szekeres married a few years later, and Erdős named the question the happy ending problem. Erdős and Szekeres asked whether $2^{n-2} + 1$ points in general position always hold a convex $n$-gon. This is known for $n \le 6$, and the case $n = 6$ needed a computer search. A. Suk proved in 2017 that $2^{n + o(n)}$ points are enough, so the question is now nearly settled, but the exact count is still open.

## Where it goes

Chapter 6 computes totals by counting them in two ways, the step that made the averages of Section 2 work. Chapter 9 uses averages of degrees in graphs, and Chapter 10 returns to points in general position, convex polygons and areas. The probabilistic method is an average in another form: if the average of a quantity over random choices is less than 1, then some choice makes it 0.

Blichfeldt's lemma and Minkowski's theorem hold in all dimensions, with a lattice of volume 1 and the factor $2^n$ in place of 4. They are the first theorems of the geometry of numbers, with uses to sums of squares, to the units of number fields and to the lattices of modern cryptography. The theorem of Erdős, Ginzburg and Ziv holds in every finite abelian group with $n$ elements, and the same question for the grid of pairs of remainders modulo $n$ was settled by C. Reiher in 2007.

## Other books

[@engel1998, Chapter 4] is a long collection of box-principle problems at olympiad level, many of them from the old olympiads of Eastern Europe. [@zeitz2017] treats the pigeonhole principle as one of the main tactics, next to the extremal principle, with many problems at the level of this chapter.
