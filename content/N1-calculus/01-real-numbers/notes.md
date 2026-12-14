---
title: Notes
---

## History

The Greeks knew the gap of @sec:rationals-not-enough. The Pythagoreans found that the side and the diagonal of a square have no common measure, and Eudoxus, in the fourth century BC, built a theory of ratios of lengths that works for such pairs. His definition of equal ratios, which Euclid gives in Book V of the *Elements*, compares two ratios through all the fractions below and above them. It is close to the idea of a cut. The Archimedean property is older than Archimedes: he credits it to earlier geometers, and Euclid states it as Definition 4 of Book V.

For two thousand years mathematicians used the real numbers without a definition. Simon Stevin wrote decimals in 1585 and treated every length as a number. Calculus in the seventeenth and eighteenth centuries took the line as given. Augustin-Louis Cauchy based analysis on limits in 1821, but he assumed without proof that a sequence whose terms come close together has a limit. Bernard Bolzano proved in 1817 that a bounded set has a least upper bound, with a proof that also assumed what it wanted to show. The history of these attempts is told in [@oconnor2005a].

The definitions came in one year. In 1872 Richard Dedekind published his cuts [@dedekind1872], and Georg Cantor, Eduard Heine and Charles Méray (who had his version in 1869) gave the construction by sequences of rationals. Cantor's proof that $\mathbb{R}$ is uncountable followed in 1874 [@cantor1874]. It appeared in a paper on algebraic numbers, and its main result was that the algebraic numbers are countable, so that transcendental numbers exist. David Hilbert listed the axioms of a complete ordered field in 1900 and asked for a proof that they do not contradict each other.

## Where it goes

Chapter 2 uses the absolute value and the Archimedean property in every proof of a limit: the distance $\lvert a_n - L \rvert$ must become smaller than each $\varepsilon > 0$. Chapter 3 turns completeness into theorems on sequences. A bounded increasing sequence converges to its supremum, a bounded sequence has a convergent subsequence, and a sequence whose terms come close together converges. Chapter 6 uses completeness again for the intermediate value theorem, whose proof is a bisection like @alg:reals-bisection-sqrt, and for the theorem that a continuous function on $[a, b]$ has a maximum. In later volumes the completion of $\mathbb{Q}$ by Cauchy sequences becomes the completion of any metric space, and the cut becomes a tool of order theory.

## Other books

[@abbott2015, Chapter 1] starts, as this chapter does, from the irrationality of $\sqrt{2}$, and has a clear section on the Cantor argument. [@spivak2008, Chapters 1, 8 and 27 to 29] states the ordered field axioms with care, proves the consequences in detail, and builds $\mathbb{R}$ by cuts at the end of the book. [@rudin1976, Chapter 1] is short and complete, and its appendix carries out the construction by cuts that @exr:reals-dedekind asks for.
