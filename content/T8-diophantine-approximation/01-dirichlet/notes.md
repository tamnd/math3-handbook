---
title: Notes
---

## History

Dirichlet read his paper to the Berlin Academy in April 1842 [@dirichlet1842]. He treats one linear form with the pigeonhole principle, and then he says that the same considerations work for systems of forms.

Kronecker's paper of 1884 treats systems of linear forms with a target, and it describes the possible relations between the numbers [@kronecker1884]. Minkowski's book contains both theorems on convex bodies [@minkowski1896]. Khinchin found the transference inequalities in 1926 [@khinchin1926b], and Jarník proved in two papers that they are sharp [@jarnik1936]. Mahler proved the inequalities between the minima of a body and of its polar body, with the constant $(n!)^2$, and he derived Khinchin's theorem from them [@mahler1939].

The LLL algorithm of 1982 was a step in a method that factors polynomials [@lenstralenstralovasz1982].

## Where it goes

Chapter 2 studies one number in detail. Chapter 9 follows the minima of a body that changes with a parameter, and it uses the dual lattice. Chapter 11 asks how large the set of the badly approximable points is. C9 Cryptography uses LLL to attack systems with weak keys.

Mathlib [@mathlib2026] has Dirichlet's theorem for one number as `Real.exists_int_int_abs_mul_sub_le`, and Minkowski's first theorem as `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure`.

## Other books

Cassels's tract [@cassels1957] is a short introduction to the subject. His book on the geometry of numbers proves the second theorem with the sharp constant [@cassels1997, Chapter VIII]. [@schmidt1980, Chapters 2 and 4] treats simultaneous approximation and integer points in parallelepipeds. [@hardy2008, Chapter XXIII] proves Kronecker's theorem. [@miccianciogoldwasser2002] studies the hard problems on lattices.
