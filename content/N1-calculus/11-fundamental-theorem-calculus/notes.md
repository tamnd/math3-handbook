---
title: Notes
---

## History

The link between tangents and areas appeared in the 1660s in several forms. Isaac Barrow, Newton's teacher at Cambridge, proved a geometric version in his lectures on geometry of 1670. Isaac Newton found the rule in 1665 and 1666 and wrote it down in *De analysi* of 1669: the rate at which an area grows is the ordinate of the curve [@oconnor2000n]. Gottfried Wilhelm Leibniz reached it in 1675 with his notation, in which $\int$ is a sum of thin strips and $d$ is a difference, so that $d \int y \, dx = y \, dx$ [@oconnor1998l]. For both of them an integral was the reverse of a derivative, and the theorem was the method of computation rather than a theorem to prove [@stillwell2010, Chapter 9].

The logarithm as an area is older than calculus. Grégoire de Saint-Vincent showed in 1647 that the areas under the hyperbola $y = 1/x$ over the intervals $[1, b]$ and $[a, ab]$ are equal, as in @fig:ftc-log-product. Alphonse Antonio de Sarasa noted in 1649 that these areas therefore behave as logarithms. Newton and Nicholas Mercator then computed them with series.

Augustin-Louis Cauchy, in his lectures of 1823, defined the integral of a continuous function as a limit of sums. He then proved the two forms of the theorem much as we do [@grabiner1983]. He proved the first form with the mean value property of the integral, and the second form from the first, as in @rem:ftc-second-from-first. Once the integral had a definition of its own, the theorem became a statement that needs hypotheses. Vito Volterra showed in 1881 that a bounded derivative need not be Riemann integrable [@oconnor2013v], which is @exr:ftc-volterra. Henri Lebesgue showed in his thesis of 1902 that with his integral the second form holds for each differentiable function with a bounded derivative [@lebesgue1902]. [@bressoud2008] tells how these examples led from Riemann to Lebesgue.

## Where it goes

Chapter 12 uses antiderivatives, parts and substitution to build a table of integrals, and extends the integral to infinite intervals and to unbounded functions. Chapter 13 computes integrals that have no antiderivative in closed form by numerical rules, and the integral form of the Taylor remainder in @exr:ftc-taylor-integral gives their error bounds. Chapter 14 asks when the derivative of a limit is the limit of the derivatives, and the first form is one of its tools. Chapter 16 defines $\exp$ by its series and $\ln$ as its inverse, and proves that $\ln = \ell$ with @prop:antiderivatives-differ-by-constant. N2 proves the fundamental theorem for line integrals. It also proves the theorems of Green, Stokes and Gauss for simple regions, surfaces and solids, and states them in general. They are versions of the second form in several variables. The volume on measure and integration proves the second form for the Lebesgue integral and studies which functions are integrals of their derivatives.

## Other books

[@spivak2008, Chapters 14, 18 and 19] proves both forms, defines the logarithm as an integral as we do, and has a long chapter of techniques. [@abbott2015, Chapter 7] proves both forms with the same hypotheses as @thm:ftc-first and @thm:ftc-second. [@rudin1976, Chapter 6] proves them for the Riemann-Stieltjes integral. [@hairer2008, Chapter II] follows the history from Newton and Leibniz to Cauchy, with many of the original computations.
