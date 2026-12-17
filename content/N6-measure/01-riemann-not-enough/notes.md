---
title: Notes
---

## History

Riemann's integral appeared in 1867, in his thesis on trigonometric series [@riemann1867]. Its limits showed up within a few years. Henry Smith built in 1875 a nowhere dense set of positive length [@smith1875], the fat Cantor set of @fig:riem-volterra. Vito Volterra used such a set in 1881 for a function with a bounded derivative that is not Riemann integrable [@volterra1881]. Thomas Hawkins traces how these examples, the theory of trigonometric series and the study of content led to measure [@hawkins1970].

Henri Lebesgue defined his measure and his integral in his thesis of 1902 [@lebesgue1902]. He stated the problem of measure in the form of @exr:riem-lebesgue-problem and solved it for the measurable sets, leaving open whether every set is measurable. His lectures of 1904 explain the integral by slices of the range, as in @fig:riem-opening, and give the solution to Volterra's problem [@lebesgue1904]. Giuseppe Vitali answered the open question in 1905 with the set of @sec:riem-vitali [@vitali1905].

Felix Hausdorff found in 1914 that the sphere, less a countable set, is paradoxical under rotations [@hausdorff1914]. Stefan Banach showed in 1923 that the line and the plane do carry finitely additive invariant measures on all subsets [@banach1923], and with Alfred Tarski he proved in 1924 the paradox of @thm:riem-banach-tarski [@banachtarski1924].

## Other books

[@tao2011, Chapter 1] starts from Jordan content, as N2 and N3 do, and shows by the Vitali set why Lebesgue measure cannot be defined on all sets. [@tomkowiczwagon2016] treats paradoxical decompositions in full. In Mathlib, Lebesgue measure on $\mathbb{R}$ is `MeasureTheory.volume`, countable sets are null by `Set.Countable.measure_zero`, and translation invariance is the class `MeasureTheory.Measure.IsAddLeftInvariant` [@mathlib2026].
