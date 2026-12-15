---
title: Notes
---

## History

Pierre de Fermat found maxima and minima by a method that compares $f(x)$ with $f(x + e)$, divides the difference by $e$ and then sets $e = 0$. He did this work at Bordeaux in the late 1620s, before the calculus of Newton and Leibniz. Descartes attacked the method, until Fermat was shown to be right [@oconnor2002f]. @thm:fermat-extremum carries his name for this reason.

Michel Rolle stated his theorem in 1691 for polynomials, in a work on the roots of equations. He did not use derivatives in the modern sense, and he was a critic of the calculus. The name "Rolle's theorem" came only in 1846, from Giusto Bellavitis [@oconnor2008r]. Lagrange stated the mean value theorem in 1797, with the error term of the Taylor polynomials of Chapter 9 as his aim. Cauchy proved it in his lectures of 1823, and later gave the form of @thm:cauchy-mean-value. Hairer and Wanner [@hairer2008] follow these steps, with the original arguments.

The first textbook of the calculus, the *Analyse des infiniment petits* of the Marquis de L'Hôpital, appeared in 1696. It contains the rule for the quotient $0/0$, but the rule and much of the book came from the lessons that Johann Bernoulli gave to L'Hôpital for payment [@oconnor2008h]. Gaston Darboux proved in 1875 that a derivative takes all values between two of its values, also when it is not continuous [@darboux1875]. Johan Jensen studied convex functions in 1906 and derived many inequalities between means from the inequality that now carries his name [@jensen1906]. Edmund Landau proved the inequality of @exr:mvt-landau in 1913, and showed that its constant is the best one [@landau1913].

## Where it goes

Chapter 9 extends the mean value theorem to Taylor's theorem, which bounds the error of a polynomial approximation by a higher derivative, and gives the second derivative test for local extrema. Chapter 11 uses @cor:mvt-same-derivative to prove that two antiderivatives of a function differ by a constant, and this is a step to the fundamental theorem of calculus. Chapter 13 uses the bound of @prop:mvt-lipschitz to prove that iterations and Newton's method converge, as in @exr:mvt-contraction. Chapter 16 uses @exr:mvt-exp-unique to characterize the exponential function, and @thm:lhopital for limits with $\exp$, $\ln$, $\sin$ and $\cos$. For functions of several variables, the mean value theorem holds along each segment, and convex functions become the subject of convex optimization.

## Other books

Spivak [@spivak2008, Chapter 11] gives the theorems of this chapter, with L'Hôpital's rule, convexity and the sketching of graphs, and many exercises. Abbott [@abbott2015, Chapter 5] proves the mean value theorems, Darboux's theorem and L'Hôpital's rule for both forms $0/0$ and $\infty/\infty$. Rudin [@rudin1976, Chapter 5] proves the theorems in a few pages, with L'Hôpital's rule for one-sided limits and the bound of Landau as an exercise.
