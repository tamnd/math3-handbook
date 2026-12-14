---
title: Notes
---

## History

Sums of infinitely many terms are old. Archimedes found the area of a parabolic segment by a geometric series with the ratio $\tfrac14$, and he argued with finite sums and a bound on what was left, which is the method of @prop:ser-tail. Nicole Oresme, in Paris around 1350, worked on infinite series. He gave the grouping of @prop:harmonic-diverges, with blocks of 2, 4, 8 terms that each add to at least $\tfrac12$ [@oconnor2003o]. The proof was forgotten and found again in the seventeenth century.

In the eighteenth century Euler and his contemporaries computed with series freely. Euler found $\sum 1/n^2 = \pi^2/6$ in 1734, and he also wrote sums for divergent series such as $1 - 1 + 1 - \cdots = \tfrac12$. Augustin-Louis Cauchy put an end to this practice in his Cours d'analyse of 1821, written for students of the Ecole Polytechnique [@bradley2009]. He defined the sum of a series as the limit of its partial sums, and he called a series without such a limit divergent. He proved the root test, the ratio test, the condensation test and the theorem on products of absolutely convergent series [@oconnor1997c]. The tests of this chapter are mostly his. The criterion of @prop:ser-cauchy is also in the Cours, but without a full proof; a proof needs the completeness of the real numbers, which was made precise about fifty years later.

The rearrangement of @sec:series-absolute that halves the sum of the alternating harmonic series is due to Dirichlet in 1837. Bernhard Riemann proved @thm:riemann-rearrangement in his Habilitation thesis of 1854 on the representation of functions by trigonometric series, which was published after his death [@oconnor1998r]. Franz Mertens proved the stronger form of the product theorem in 1875 [@mertens1875].

The level 4 exercise @exr:ser-primes goes back to Euler, who saw in 1737 that the sum of the reciprocals of the primes diverges. The short proof that the exercise follows is by Paul Erdős (1938), and it is one of the proofs collected in [@aigner2018, Chapter 1].

## Where it goes

Chapter 12 turns the comparison of @fig:ser-harmonic-integral into the integral test, which compares a series with an improper integral. Chapter 14 studies series whose terms are functions, and asks when the sum of continuous functions is continuous. Chapter 15 builds the power series $\sum a_n x^n$ and asks for which $x$ they converge; the ratio and root tests of @sec:series-ratio-root give the answer, a radius of convergence. Chapter 16 defines $\exp$, $\sin$ and $\cos$ by power series, proves $E(x)E(y) = E(x + y)$ with @thm:cauchy-product as in @ex:ser-cauchy-exp, and proves the sums $\ln 2$ and $\pi/4$ that this chapter only quotes. The error bounds of @alg:series-sum and of the alternating series test return in Chapter 13 and wherever a program computes a function from its series.

## Other books

[@abbott2015, Chapter 2] treats series together with sequences, and its first section opens with the rearrangement of the alternating harmonic series as a warning. [@rudin1976, Chapter 3] is shorter and states the root and ratio tests with the upper limit, so that they apply even when the limits of this chapter do not exist. [@knopp1990] is a large classical book on series with many more tests and examples. [@hairer2008, Chapter III] tells the history of series with the original computations of Euler and Cauchy.
