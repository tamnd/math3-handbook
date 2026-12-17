---
title: Notes
---

## History

Poincaré met the circle maps in the third part of his memoir on the curves defined by differential equations [@poincare1885]. A flow on the torus without equilibria has a closed curve that every integral curve crosses, and the return map to this curve is a circle homeomorphism. Poincaré defined its mean rotation, proved that it does not depend on the starting point, and showed that it is rational exactly when there is a closed integral curve. For an irrational number he proved that the orbits are ordered as those of a rotation, and he asked whether the limit set of an orbit is always the whole circle.

Denjoy answered the question in 1932 [@denjoy1932]. He proved that the answer is yes when the return map has a derivative of bounded variation, and he built a $C^1$ map with a wandering interval, for which the answer is no. The proof of @thm:rotn-denjoy follows his idea of comparing the derivatives of $f^q$ at the points of the arcs up to a closest return.

Arnold returned to the circle maps in 1961 [@arnold1961], in the paper that started his work on small denominators. He studied the family $x \mapsto x + \omega + \varepsilon \sin 2\pi x$ and drew the regions of rational rotation number that are now called Arnold tongues. He proved that an analytic map close to a rotation with a Diophantine rotation number is analytically conjugate to it. Herman removed the condition of closeness for smooth maps in a long memoir [@herman1979]. Yoccoz completed the picture in the 1980s, with the exact arithmetic condition and with the maps that have critical points [@demelo1993]. At $K = 1$ the staircase of the Arnold family is complete: Świątek proved that the parameters with an irrational rotation number have length $0$ [@swiatek1988].

The three distance theorem was conjectured by Steinhaus. Vera Sós, Stanisław Świerczkowski and others proved it around 1958 [@swierczkowski1958], and it has since received many proofs.

## Where it goes

Chapter 5 meets the circle again, as the invariant circle born in a Neimark-Sacker bifurcation, and the map on that circle has a rotation number. The Arnold family is the simplest model of a forced oscillator, and its tongues reappear wherever two rhythms interact, from the heart to the electronic circuits. Chapter 11 proves that an irrational rotation is uniquely ergodic: every orbit spends in an arc a share of time equal to its length. With @thm:rotn-poincare, the same holds for every circle homeomorphism with an irrational rotation number. The continued fractions of @sec:rotn-link-t1 return in the small denominators of the theory of Kolmogorov, Arnold and Moser for the twist maps of Chapter 12.

## Other books

[@devaney2003] treats circle homeomorphisms, the rotation number and Denjoy's theorem at the level of this chapter, with the Arnold family as an example. [@strogatz2018, Section 8.6] studies flows on the torus and the locking of two coupled oscillators, with many applications. [@demelo1993, Chapter I] is the reference monograph: it proves Denjoy's theorem, Yoccoz's theorem for maps with critical points and the results on the smoothness of the conjugacy.

Mathlib has the lifts of circle maps of degree $1$ as the type `CircleDeg1Lift`, with the translation number `CircleDeg1Lift.translationNumber`, the number $\rho(F)$ of @def:rotn-rotation-number [@mathlib2026]. `translationNumber_conj_eq` is @prop:rotn-conjugacy for lifts, `translationNumber_pow` gives $\rho(F^n) = n\rho(F)$, and `translationNumber_eq_of_dist_bounded` says that two lifts whose iterates stay at a bounded distance have the same translation number, as in @exr:rotn-semiconjugate-rho. `translationNumber_eq_rat_iff` is the first part of @thm:rotn-rational, and `translationNumber_mono` is the first part of @prop:rotn-continuity. @exr:rotn-lean uses `translationNumber_translate`. Poincaré's classification and Denjoy's theorem are not in Mathlib.
