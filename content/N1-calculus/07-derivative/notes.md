---
title: Notes
---

## History

Isaac Newton laid the foundations of the calculus while the university of Cambridge was closed by the plague in the 1660s. He thought of a quantity as flowing in time and called its rate of change a fluxion. His treatise on the method of fluxions was written in 1671 but was published only in 1736 [@oconnor2000n]. Gottfried Wilhelm Leibniz developed his calculus in Paris between 1672 and 1676. His first paper on it appeared in 1684 in the journal *Acta Eruditorum*, with the notation $d$ and the rules for powers, products and quotients, but with no proofs [@oconnor1998l]. The two men and their followers later fought a long dispute about priority. The notation of Leibniz won on the continent, and $\frac{dy}{dx}$ is still in use.

Both Newton and Leibniz worked with quantities that are "infinitely small" but not zero, and the critics of the calculus asked what such a quantity is. The answer of this chapter, a limit of difference quotients, came with the work of Cauchy in the 1820s. Hairer and Wanner [@hairer2008] follow this history, with the original computations.

For a long time mathematicians believed that a continuous function has a derivative at most points. In 1872 Weierstrass gave a continuous function with no derivative at any point [@oconnor1998w]. In 1899 Baire proved in his thesis that the limit of a sequence of continuous functions is continuous at the points of a dense set [@baire1899]. A derivative is such a limit, and this gives @exr:der-baire.

## Where it goes

Chapter 8 proves the mean value theorem and draws the consequences of the sign of $f'$: where it is positive, $f$ increases. Chapter 9 adds the higher derivatives to the tangent line and gets the Taylor polynomials, with bounds for the error. Chapter 11 shows that integration undoes differentiation. Chapter 13 uses the tangent line to solve equations by Newton's method, and treats the rounding errors of @exr:der-quotient-compute. Chapter 16 proves that $\exp' = \exp$, $\sin' = \cos$ and $\cos' = -\sin$, and then @thm:inverse-derivative gives the derivatives of $\ln$, $\arcsin$ and $\arctan$. For functions of several variables, the derivative at a point is the linear map of @prop:linear-approximation, and the chain rule becomes the product of matrices.

## Other books

Spivak [@spivak2008, Chapters 9 and 10] develops the derivative and its rules with many exercises, and treats the derivative of an inverse function in Chapter 12. Abbott [@abbott2015, Chapter 5] starts from the question whether derivatives are continuous, and builds a continuous function with no derivative at any point. Rudin [@rudin1976, Chapter 5] gives the definitions and the rules in a few pages, with the chain rule proved as in @sec:der-rules.
