---
title: Notes
---

## History

Heron's rule for square roots is in his *Metrica*, from the first century; Heath describes it with the example $\sqrt{720}$ [@heath1921]. Babylonian tablets suggest that the rule is much older. Heron used it as a method to compute, and he did not ask whether the steps have a limit.

Jacob Bernoulli met the sequence $(1 + 1/n)^n$ in 1683, in a problem about compound interest, and showed that it stays between 2 and 3. Euler wrote the letter $e$ for its limit in the 1730s, and in his *Introductio in analysin infinitorum* of 1748 he gave the series $\sum 1/k!$ and computed $e$ to 23 decimals. For Euler the limit existed without question. The proof by Bernoulli's inequality in @sec:cpl-number-e is from the nineteenth century.

Bernard Bolzano, in his paper of 1817 on the intermediate value theorem, stated the criterion that Cauchy's name now carries: a sequence whose terms come close to each other has a limit [@russ1980]. He also proved that a bounded property has a least upper bound, by halving an interval again and again. Cauchy stated the criterion for series in his *Cours d'analyse* of 1821 [@cauchy1821]. Neither of them could prove it in full, because no definition of the real numbers existed yet. Bolzano's work was little read until the 1860s [@oconnor2005b].

Karl Weierstrass, in his Berlin lectures from the 1860s on, proved that every bounded infinite set of numbers has a limit point. He used Bolzano's halving method, and the theorem now carries both names [@oconnor1998w]. Leopold Kronecker proved in 1884 the theorem on the multiples of an irrational number behind @exr:cpl-sin-n-dense [@hardy2008]. Dedekind and Cantor published their constructions of the real numbers in 1872 [@oconnor2005a]. With them, the completeness axiom, the monotone convergence theorem, the Bolzano-Weierstrass theorem and the Cauchy criterion all became theorems about one object.

## Where it goes

Chapter 4 uses the Cauchy criterion for series and the monotone convergence theorem for series with nonnegative terms. Chapter 6 proves the extreme value theorem with @thm:bolzano-weierstrass: a continuous function on a closed bounded interval attains a maximum. The same theorem gives the uniform continuity of such a function, which the theory of the integral needs. Chapter 16 proves $e = \sum 1/k!$ and defines the exponential function. In later volumes the Cauchy criterion becomes the definition of a complete metric space, and the Bolzano-Weierstrass theorem becomes the compactness of closed bounded sets in $\mathbb{R}^n$. Chapter 13 shows that Heron's iteration is Newton's method for $x^2 - c = 0$, and proves that Newton's method doubles the number of correct digits near a simple root.

## Other books

[@abbott2015, Chapter 2] treats monotone convergence, the Bolzano-Weierstrass theorem and the Cauchy criterion in the same order as we do, and shows their equivalence. [@spivak2008, Chapter 22] has the proof of Bolzano-Weierstrass by peaks and many problems. [@rudin1976, Chapter 3] gives the limit superior and the Cauchy criterion for metric spaces in a few pages. [@knopp1990] is a classic and long treatment of sequences and series, with much on the number $e$.
