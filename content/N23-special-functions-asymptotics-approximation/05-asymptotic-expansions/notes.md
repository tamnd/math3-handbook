---
title: Notes
---

## History

Divergent series were tools of computation long before they had a theory. Stirling's series is the best example (@sec:eums-divergence), and Euler gave a value to the series $1 - x + 2! \, x^2 - 3! \, x^3 + \cdots$ (@sec:smby-borel).

Henri Poincaré gave the definition of @sec:asxp-definition in 1886, in a paper on linear differential equations [@poincare1886]. He showed that the formal series at infinity, which diverge, still represent solutions. George Neville Watson wrote in 1911 that a consistent theory of divergent series starts with this paper, and that Borel's theory of summability came ten years later [@watson1912]. His own paper of 1911 asks when a function is determined by its asymptotic series. @exr:asxp-watson-unique is one of its theorems. The lemma that has his name is in a paper of 1918 on the functions of the parabolic cylinder [@watson1918].

Émile Borel proved in his thesis of 1895 that the derivatives of a smooth function at a point can be any sequence of numbers [@borel1895]. He used an infinite system of linear equations. In 1916 Joseph Ritt looked for a holomorphic function in a sector. The question came from Edward Kasner. Ritt's factors are $1 - e^{-1/(b z^2)}$, with a sector around the real axis that is as wide as this square allows [@ritt1916]. The factors of @thm:asxp-borel-ritt have the cube root, and so they work in the slit plane.

George Gabriel Stokes met the jump of the constants when he computed Airy's integral, which describes the light near a rainbow [@stokes1883]. The series for one side of 0 and the series for the other side did not fit together. On 19 March 1857 he wrote to Mary Robinson, whom he married later, that he had been up until three in the morning, and that he had at last mastered it. In the paper of that year he says that an analytic formula can be discontinuous for a function that is continuous [@stokes1857]. He also saw that the change happens where all terms of the series have the same sign. He returned to the subject until 1902. He wrote then that the smaller term "enters as it were into a mist, is hidden for a little from view, and comes out with its coefficient changed". Michael Berry tells this story, and he looked into the mist [@berry1988]. If you subtract the best partial sum, then the coefficient of the small exponential does not jump. It changes smoothly in a narrow sector around the Stokes line, and the shape of the change is the error function [@berry1989].

## Where it goes

Chapter 6 finds expansions of integrals with a saddle point. There Watson's lemma is the last step. With this method the chapter computes the Airy functions on both sides of 0. In Chapter 9 the loop integral and the equation $w'' = qw$ give the behavior of the Bessel functions. Chapter 10 uses @thm:asxp-loop for the inverse Laplace transform.

The coefficients of an expansion can also be used after the best term. The method of Borel in @sec:smby-borel makes $S(x)$ out of its divergent series, with all digits. @exr:asxp-watson-unique says when such a function is the only natural one. In physics many series in a small coupling constant have terms that grow like $n!$, and the theorem of Watson was improved for them [@sokal1980].

## Other books

[@olver1974] is the standard book on this subject. Chapters 1, 3 and 4 there contain the definitions, Watson's lemma and loop integrals. Chapter 7 there treats the differential equations of @sec:asxp-ode, with bounds for the errors. [@debruijn1958] is a small book that teaches the method of iteration with many examples, and it is a pleasure to read. [@wong2001, Chapter 1] has the theory of expansions, and the later chapters treat integrals. The formulas of this chapter for special functions are in [@olver2026]. For Lambert's function see [@corless1996].

In Mathlib [@mathlib2026], the order symbols are `Asymptotics.IsBigO` and `Asymptotics.IsLittleO`, and the relation $f \sim g$ for two functions is `Asymptotics.IsEquivalent`. Mathlib has no definition of an asymptotic scale or expansion, no Watson's lemma and no theorem of Borel and Ritt. The solution of @exr:asxp-lean proves the uniqueness of the coefficients for powers of $\frac1x$.
