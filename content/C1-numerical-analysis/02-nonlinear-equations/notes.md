---
title: Notes
---

## History

The rule of false position is older than algebra: it solved linear problems in Egyptian, Chinese and Indian texts, and medieval Europe called it regula falsi. I. Newton described his method in 1669 on the equation $x^3 - 2x - 5 = 0$, as a change of variable in a polynomial. J. Raphson gave a simpler form in 1690, and T. Simpson in 1740 the form with derivatives, which he also used for two equations in two unknowns [@ypma1995].

A. Aitken introduced his process in 1926 to speed up Bernoulli's method for the largest root of a polynomial [@aitken1927], and J. Steffensen used it inside the iteration [@steffensen1933]. M. Dowell and P. Jarratt analysed the Illinois method in 1971 [@dowell1971]. T. Dekker combined bisection with the secant method in 1969, and R. Brent added inverse quadratic interpolation and the proof of the guarantee [@brent1971; @brent1973]. L. Kantorovich proved his theorem in 1948 in the setting of Banach spaces [@kantorovich1948], and C. Broyden's method of 1965 [@broyden1965] began the quasi-Newton methods. J. Wilkinson studied the deflation of polynomials and the order of the roots [@wilkinson1963; @peterswilkinson1971].

## Where it goes

Chapter 3 studies the interpolating polynomials behind the secant method and inverse quadratic interpolation. Chapter 9 finds all roots of a polynomial as the eigenvalues of the companion matrix. Chapters 11 and 12 solve a nonlinear system by Newton's method or the chord method at each step of an implicit method for differential equations, where the good starting point comes from the previous step.

## Other books

E. Süli and D. Mayers [@suli2003, Chapters 1 and 4] give a first course with full proofs for one equation and for systems. R. Brent [@brent1973, Chapters 3 and 4] proves the orders of the interpolation methods and the guarantee of his method. C. Kelley [@kelley2003] is a short practical guide to Newton's method for systems, and J. Ortega and W. Rheinboldt [@ortega2000] is the full theory.
