---
title: Notes
---

## History

Viète wrote equations with letters for the known numbers, and the word "coefficient" comes from him. He also knew how the positive roots of some equations are related to the coefficients [@oconnor2000a]. Albert Girard went further in his Invention nouvelle en l'algèbre of 1629. He stated that an equation of degree $n$ has $n$ solutions, and he gave the relations between the roots and the coefficients of @thm:fta-vieta [@oconnor2010]. Girard did not say that the solutions have the form $a + bi$. So he left open that they might come from a larger system of numbers [@oconnor1996a].

The statement was not always believed. In 1702 Leibniz claimed that $x^4 + t^4$ is not a product of two real quadratic factors. In letters of 1742, Euler showed that this is false [@oconnor1996a], with a factorization like the one of @ex:fta-leibniz.

D'Alembert made the first serious attempt at a proof in 1746. His idea was the one of @exr:fta-min-modulus, but his proof had gaps. Euler tried a proof for real coefficients in 1749. In his doctoral thesis of 1799, Gauss criticised the earlier proofs, because they assumed that the roots exist somewhere and then showed that they are complex numbers. His own proof of 1799 was topological, and it also had gaps by modern standards. In 1814 Argand published a short proof based on the idea of d'Alembert. Gauss gave a second proof, complete and correct, and a third proof in 1816. In 1849 he gave a fourth proof, a new form of his first one, and he allowed complex coefficients [@oconnor1996a]. Fine and Rosenberger [@fine1997] collect many of these proofs with modern details.

## Where it goes

The sum and the product of the roots of a quadratic equation in S15 are the case $n = 2$ of @thm:fta-vieta. In N2 Multivariable Calculus the winding number of a closed curve is an integral, and one exercise there proves the fundamental theorem with it, in the way of Section 3. N3 Real Analysis proves that a continuous function on a closed disc has a smallest value. With @exr:fta-min-modulus this gives a complete proof. N5 Complex Analysis proves that the winding number counts the roots inside a circle, the argument principle, and the theorem follows there in a few lines from Liouville's theorem.

In algebra, a system of numbers in which every polynomial of degree at least $1$ has a root is called algebraically closed. The theorem says that $\mathbb{C}$ is algebraically closed. The real numbers are not, and the complex numbers are the smallest system that contains them and is.

In the Lean library of this book the theorem is `Complex.exists_root`, and `Complex.isAlgClosed` states that $\mathbb{C}$ is algebraically closed. The roots of a polynomial, counted with multiplicity, are `Polynomial.roots`.

## Other books

Fine and Rosenberger [@fine1997] give proofs of the theorem from analysis, from algebra and from topology. Fefferman [@fefferman1967] proves the step of @exr:fta-min-modulus in two pages. Needham [@needham2023] draws the winding argument with many pictures. Stillwell [@stillwell2010] tells the history of the theorem. Andreescu and Andrica [@andreescu2005] have many problems on polynomials and their roots.
