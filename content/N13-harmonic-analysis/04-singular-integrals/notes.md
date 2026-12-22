---
title: Notes
---

## History

In 1928 M. Riesz published his bound for the Hilbert transform on $L^p$, with a proof by analytic functions. Singular integrals in several variables were studied by Tricomi, Giraud and Mikhlin before 1940, for smooth functions or on $L^2$. In 1952 Calderón and Zygmund proved the bounds on $L^p$ with the cut of a function at a height [@calderonzygmund1952]. Their paper of 1956 contains the method of rotations and treats kernels with no smoothness [@calderonzygmund1956]. Hörmander found the integral condition on the kernel in 1960 [@hormander1960].

The inequality for the maximal truncation goes back to Cotlar's paper of 1955 [@cotlar1955]. Benedek, Calderón and Panzone treated values in Banach spaces in 1962 [@benedek1962]. For operators that are not convolutions, David and Journé found the criterion for a bound on $L^2$ in 1984 [@davidjourne1984].

## Where it goes

Chapter 5 uses the theorem with values in a Hilbert space to cut a function into frequency bands. Chapter 6 needs Hörmander's condition for multipliers, and Chapter 7 treats the end $p = \infty$ with $\mathrm{BMO}$. Chapter 8 treats the end $p = 1$ with Hardy spaces and the Riesz transforms, and Chapter 9 adds weights. N11 uses the bound of the second derivatives for elliptic equations.

## Other books

[@stein1970, Chapters II and III] is the classical account, with the Riesz transforms and their rotations. [@duoandikoetxea2001, Chapters 4 and 5] starts from the method of rotations and has the T1 theorem in Chapter 9. [@grafakos2014, Chapter 5] gives many constants. [@stein1993, Chapter I] works on spaces with a doubling measure, as in @exr:hcz-doubling.

Mathlib has multipliers of tempered distributions, but no singular integrals, no weak $L^p$ and no decomposition at the time of writing [@mathlib2026]. The Carleson project proves in Lean the decomposition and a weak bound on doubling spaces.
