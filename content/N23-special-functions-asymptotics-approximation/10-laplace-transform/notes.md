---
title: Notes
---

## History

Abel asked in 1823 for the curve that belongs to a given time of descent [@oconnor1998ab], and a short paper in German followed in 1826. It allows any power between 0 and 1 in the kernel, so it has the equation @eq:lopc-abel in full [@abel1826c].

Oliver Heaviside calculated with $p = \frac{d}{dt}$ as with a number. In 1893 he published a paper on such operators in physics, with powers $p^m$ for every $m$ and with divergent series [@heaviside1893]. The review of the time says that the right of such a calculation can come only afterward, from the correctness of the result. Thomas John I'Anson Bromwich gave a reason in 1917. He solved linear systems with given initial data by integrals in the complex plane, and he called his method equivalent to the operators of Heaviside. He added that Cauchy had proposed such solutions long before [@bromwich1917]. The modern form of the transform is younger than one may think. It became the usual tool of engineers after the calculus of Heaviside, and the papers of Deakin tell how [@deakin1982; @deakin1992].

Mathias Lerch proved in 1892 that a continuous function is determined by its transform. In 1903 he showed that the transform cannot vanish on an infinite arithmetic progression of positive numbers unless it is 0. The same paper has a new proof of the theorem of Weierstrass on polynomials, on which the argument rests [@lerch1903].

Emil Post found the formula with derivatives in 1930, in a long paper on functions $f(D)$ of the operator $D = \frac{d}{dx}$. He refers to Leibniz, Liouville, Riemann and Grünwald for derivatives of an order that is not an integer, and he says that Heaviside worked with physical intuition and not with mathematical rigor [@post1930]. David Widder weakened the conditions in 1932, and he derived Bernstein's theorem from the formula, as @sec:lopc-monotone does [@widder1932]. Serge Bernstein had published his study in 1929 [@bernstein1929]. He worked with functions whose differences of all orders are nonnegative; the change of $s$ into $-s$ leads from them to completely monotone functions. The theorem of Hausdorff in @exr:lopc-hausdorff is from 1921 [@hausdorff1921].

Titchmarsh found his theorem on convolutions in 1926, as an application of a theorem on the zeros of the functions $\int_a^b e^{tz} f(t) \, dt$ [@titchmarsh1926].

Talbot and his student J. S. Green used a bent contour in the middle of the 1950s, and John Butcher had the same idea independently. The paper of Talbot appeared in 1979 [@talbot1979]. Weideman and Trefethen computed the best parabolas and hyperbolas in 2007 [@weidemantrefethen2007]. The history of the contours is in [@trefethenweideman2014, Section 16].

## Where it goes

Chapter 11 studies the Mellin transform, which is the Laplace transform on both sides of 0 after the substitution $x = e^{-t}$. Its poles give expansions, as the singularity at 0 does in @thm:lopc-large-time. Chapter 13 approximates functions with sequences of positive kernels, and the formula of Post and Widder is an example of such a sequence.

The theorem of Karamata in Chapter 4 is the converse direction that @prop:lopc-limits does not give: from $F(s)$ near 0 to $f(t)$ for large $t$, under a condition on the sign.

In probability $F(s)$ with a probability measure in place of $f(t) \, dt$ is the mean of $e^{-sX}$ for a random variable $X \ge 0$. Bernstein's theorem says which functions are such means. The function $e^{-s^a}$ of @exr:lopc-stable belongs to a stable law. In the theory of evolution equations $\frac{1}{s - A}$ is the transform of $e^{tA}$ for an operator $A$, and the formula of Post and Widder becomes $e^{tA} = \lim_{n \to \infty} \big( 1 - \frac tn A \big)^{-n-1}$.

## Other books

The book of Widder [@widder1941] is the classical account. Chapter 2 there has the convergence and Lerch's theorem, Chapter 4 the completely monotone functions, and Chapter 7 the inversion with derivatives. It works with $\int e^{-st} \, d\alpha(t)$ for a function $\alpha$ of bounded variation on each finite interval, which contains the functions and the measures of this chapter. The papers [@post1930] and [@widder1932] are open. For the computation the survey [@trefethenweideman2014] on the trapezoidal rule is the best start.

Mathlib [@mathlib2026] has the Mellin transform (`mellin`) with an inversion theorem (`mellinInv_mellin_eq`), and convolutions (`MeasureTheory.convolution`). It has functions whose derivatives are all nonnegative (`AbsolutelyMonotoneOn`), but not Bernstein's theorem on measures. There is no Laplace transform as a limit over $[0, T]$, no theorem of Lerch, and no integral of order $\alpha$.
