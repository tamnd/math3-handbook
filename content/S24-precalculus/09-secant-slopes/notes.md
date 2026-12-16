---
title: Notes
---

## History

Pierre de Fermat found tangents and largest values around 1636, more than thirty years before calculus had a name. To find the largest product $x(b - x)$, he compared the values at $x$ and at $x + e$, treated them as almost equal, divided by $e$, and then dropped the terms that still held $e$ [@fermat1679]. This is the method of @exr:sec-fermat. He used the same idea for the tangents of curves, and his papers circulated in letters long before they were printed in 1679 [@stillwell2010].

Isaac Newton and Gottfried Wilhelm Leibniz turned these methods into a calculus in the 1660s and the 1680s. Newton spoke of the speed of a moving quantity, its fluxion, and Leibniz of the ratio of two infinitely small differences. Both obtained the slope $n x^{n-1}$ of $x^n$ from the binomial theorem, as in @thm:sec-power. Leonhard Euler wrote the first full textbook of the subject in 1755. He computed slopes as ratios of vanishing increments and found the slopes of $e^x$ and $\sin x$ in the form of this chapter [@euler1755; @hairer2008].

The infinitely small quantities troubled many readers. In 1734 the philosopher George Berkeley asked how a quantity could be nonzero when we divide by it and zero when we drop it, the objection of @pit:sec-zero. The answer came with the limit. Augustin-Louis Cauchy defined the slope in 1823 as the limit of the secant slopes, and proved his results with inequalities of the kind used in @lem:sec-exp-bounds [@grabiner1983].

## Where it goes

N1 Calculus calls the slope of a curve the derivative, and the slope function the derived function, written $f'$. N1 defines the limit of a function directly and shows that it agrees with the sequences of steps of @def:sec-slope. It proves the rules for products, as in @exr:sec-product, for quotients and for compositions. It proves the mean value theorem, of which @exr:sec-chord-midpoint is an example: every secant is parallel to some tangent. The theorem on peaks and valleys becomes the first step of optimization, and the tangent line becomes the linear approximation of Chapter 12 and Newton's method for equations. Chapter 10 asks the second question of calculus, the area under a curve, and the fundamental theorem of N1 shows that the two questions undo each other. The equation "the slope function of $f$ is $f$" of @thm:sec-exp is the first differential equation, and growth and decay in physics and biology follow from it.

## Other books

Axler [@axler2012] and Simmons [@simmons1981] end their precalculus books with average rates of change and a first look at slopes of curves. Wu [@wu2020c] treats the slope of a curve carefully, with the limits of sequences. Rusczyk [@rusczyk2009] has problems on rates and tangents, and Gelfand, Glagoleva and Shnol [@gelfand1990b] teach how to read rising and falling parts and turning points from a graph. Spivak [@spivak2008] is the next step: a first calculus book that defines the derivative from the start and proves every rule. Hairer and Wanner [@hairer2008] tell the story of calculus with the original problems, and Stillwell [@stillwell2010] places Fermat, Newton and Leibniz in the history of mathematics.
