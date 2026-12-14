---
title: Notes
---

## History

Augustin-Louis Cauchy defined a continuous function in his Cours d'analyse of 1821: an infinitely small increase of the variable always gives an infinitely small increase of the function [@bradley2009]. Bernard Bolzano had given almost the same definition four years earlier, in his paper of 1817 on the intermediate value theorem. He used no infinitely small quantities: the difference $f(x + \omega) - f(x)$ can be made smaller than any given quantity by taking $\omega$ small enough [@russ1980]. The paper was part of his effort to free the calculus from geometry and from the infinitely small [@oconnor2005b], but it was read by few people for a long time.

The form with $\varepsilon$ and $\delta$ that this chapter uses became standard through the lectures of Karl Weierstrass at Berlin. His course Introduction to analysis of 1859 to 1860 was his first treatment of the foundations, and his standards of rigour shaped the analysis that followed [@oconnor1998w].

The function that is 1 at the rationals and 0 at the irrationals carries the name of Lejeune Dirichlet. He gave it in his work on Fourier series, as an example of a function with no integral. Dirichlet also proposed in 1837 the modern definition of a function, as a rule that gives a unique value $y$ for each $x$ [@oconnor2000l]. His example shows how far a function in this sense can be from a formula.

The function $T$ of @sec:cont-gallery is named after Carl Johannes Thomae (1840 to 1921) [@oconnor2006t], who described it in 1875. Vito Volterra, as a student at Pisa, published in 1881 a paper on pointwise discontinuous functions [@oconnor2013v]. It contains the result of @exr:cont-thomae-volterra: no function is continuous exactly at the rationals. A treatment in modern terms is in [@abbott2015, Section 4.6].

## Where it goes

Chapter 6 proves what continuity on a closed interval gives: the intermediate value theorem, the extreme value theorem and uniform continuity. Chapter 7 defines the derivative as the limit of the difference quotient $(f(x) - f(a))/(x - a)$ as $x \to a$, a limit of exactly the kind of @def:function-limit, at a point where the quotient is not defined. There @ex:cont-x-sin returns: $x \sin(1/x)$ has no derivative at 0, while $x^2 \sin(1/x)$ has one. Chapter 10 shows that Thomae's function has a Riemann integral and the Dirichlet function has none. Chapter 14 asks when a limit of continuous functions is continuous, and Chapter 16 proves that $\exp$, $\ln$, $\sin$ and $\cos$ are continuous.

## Other books

Abbott [@abbott2015, Chapter 4] treats limits of functions and continuity with the same sequential criterion, and ends the chapter with a project on the sets of discontinuity of functions. Rudin [@rudin1976, Chapter 4] works in metric spaces from the start, so the definitions of this chapter appear there in a more general form; it is a good next step after this book.
