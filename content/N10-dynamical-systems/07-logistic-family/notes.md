---
title: Notes
---

## History

The logistic map entered biology as a model of populations that breed in seasons. May's review of 1976 [@may1976] showed ecologists that the simplest such model has cycles of every period and orbits without any period, and it asked for the mathematics to be taught early. The bifurcation diagram of @fig:logi-opening became one of the best known pictures of the subject.

Sharkovskii published his theorem in 1964, in Russian, in a Ukrainian journal [@sharkovskii1964], and it stayed little known outside the Soviet Union for a decade. Li and Yorke found the case of period three independently [@li1975], with the scrambled sets, and their title gave the word chaos its mathematical use. The proof by loops of intervals, which the outline of @sec:logi-sharkovskii follows, is due to Štefan.

Metropolis, Stein and Stein [@metropolis1973] computed the superstable parameters of several families with one maximum and found that the words of their cycles appear in the same order in each. Singer [@singer1978] proved that a negative Schwarzian derivative allows at most one attracting cycle for each critical point, which explained why the computer finds one attractor at each parameter. Milnor and Thurston wrote their kneading theory in a preprint of 1977, published in 1988 [@milnor1988], with the monotonicity of the kneading sequence for the logistic family.

Feigenbaum found the constant $\delta$ in 1975 with a programmable calculator, first for the logistic family and then for $\mu \sin(\pi x)$, and he explained the universality by the renormalization operator [@feigenbaum1978]. Coullet and Tresser found the same explanation independently. Lanford proved the existence of the fixed point and its hyperbolicity with a computer [@lanford1982]. The monograph of de Melo and van Strien [@demelo1993] collects the real theory of unimodal maps up to the early 1990s.

## Where it goes

Chapter 5 studies the flip and the saddle-node in general one-parameter families, which explains the birth of the cycles of @sec:logi-period-doubling and of the window of period three. For $\mu > 4$ the points that stay in $[0, 1]$ form a Cantor set on which the logistic map is conjugate to the shift on two symbols, and Chapter 8 develops the tools for this. Chapter 10 measures the chaos of the logistic family by its topological entropy and its Lyapunov exponent, and meets the parameters with an absolutely continuous invariant measure. The volume on mathematical biology uses the logistic map and its relatives as models of populations with separate generations.

## Other books

[@devaney2003] treats the logistic family, Sharkovskii's theorem, the Schwarzian derivative and kneading at the level of this chapter, with many pictures. [@strogatz2018, Chapter 10] introduces the logistic map, period doubling and Feigenbaum's constants through numerical experiments, with the renormalization explained by a calculation. [@demelo1993] is the reference for the theory of unimodal maps: the kneading theory, Singer's theorem, the absence of wandering intervals and the renormalization.

Mathlib has the periodic points of a map as `Function.IsPeriodicPt` and the least period as `Function.minimalPeriod`, which is $0$ for a point that is not periodic [@mathlib2026]. `Function.IsPeriodicPt.minimalPeriod_dvd` says that every period is a multiple of the least one, as in @lem:orb-prime-period. `Function.minimalPeriod_eq_prime` says that a point that is not fixed and returns after a prime number $p$ of steps has the least period $p$. @exr:logi-lean uses it. The intervals in the proof of @thm:logi-period-three come from `intermediate_value_Icc`. Sharkovskii's theorem, Singer's theorem and the Feigenbaum constants are not in Mathlib.
