---
title: Notes
---

## History

In the first half of the eighteenth century the number $de$ was already used, and it led to a puzzle. Two cubics have nine common points, but nine points should determine one cubic. Gabriel Cramer described it in his book of 1750 [@cramer1750]. Leonhard Euler wrote on it in a paper that was printed in the same year [@euler1750]. Étienne Bézout studied the elimination of unknowns from systems with any number of equations. In his book of 1779 the last equation has in general the product of the degrees as its degree [@bezout1779].

Max Noether published his theorem on the forms $AF + BG$ in 1873 [@noether1873]. The theorem on the ninth point of two cubics is due to Michel Chasles [@eisenbudgreenharris1996]. Arthur Cayley stated a form for all degrees in 1843, but without the condition that it needs. Isaak Bacharach corrected the error in his dissertation of 1881 [@eisenbudgreenharris1996]. His paper of 1886 has the name of Cayley in the title [@bacharach1886]. Pascal stated his theorem on the hexagon in 1640, on a single printed sheet [@pascal1640].

## Where it goes

Chapter 8 uses @cor:bzt-noether-smooth to find all functions on a smooth plane curve with given poles, and so the genus of the curve. Chapter 9 blows up the points of a curve, and the numbers of @prop:bzt-singular-bound become the difference between two genera.

Volume T4 uses @thm:bzt-cayley-bacharach for the group law on a smooth cubic: the nine points of two triples of lines show that the addition is associative. Volume G2 proves Pascal's theorem again inside projective geometry, without a count.

For varieties of higher dimension the length of the local ring is not always the right number. If $X$ and $Y$ have complementary dimensions in $\mathbb{P}^n$, Serre's formula corrects the length of $\mathcal{O}_p/(I(X) + I(Y))$ by further terms. In @thm:bzt-hypersurface they are $0$, because the form is not a zero divisor. In the language of schemes, $\mathcal{O}_p/(F, G)_p$ is the ring of the scheme $F \cap G$ at $p$, and @exr:bzt-cayley-bacharach has a version for such schemes of dimension $0$.

In Mathlib [@mathlib2026] the resultant is `Polynomial.resultant`, and `Polynomial.resultant_eq_zero_iff` says when it is $0$. The polynomial that agrees with the coefficients of $p/(1 - X)^d$ for large exponents is `Polynomial.hilbertPoly p d`. At the time of writing we found no Bézout theorem for plane curves there.

## Other books

Fulton gives the seven rules in Chapter 3, and Bézout's theorem with Noether's theorem in Chapter 5 [@fulton1969]. Harris treats Hilbert polynomials in Lecture 13 and the degree in Lecture 18, with many examples [@harris1992]. Eisenbud, Green and Harris tell the story of the ninth point from Pappus to modern algebra [@eisenbudgreenharris1996]. Brieskorn and Knörrer prove Bézout's theorem in Chapter 6 and treat the formulas of Plücker in Chapter 9 [@brieskornknorrer1986].
