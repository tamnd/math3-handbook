---
title: Notes
---

## History

Archimedes found the area of a parabolic segment in the third century BC. He filled the segment with triangles, and he showed with a double argument by contradiction that the area is neither more nor less than four thirds of the largest triangle [@heath1921]. This method of exhaustion is the idea of @sec:ri-area: squeeze the area between two sets of figures whose areas you know. Gottfried Wilhelm Leibniz wrote the sign $\int$ in a manuscript of 1675, as a long letter S for "summa", the sum of thin strips. For Leibniz and Newton the integral was the reverse of the derivative, and they did not ask which functions have an integral.

Augustin-Louis Cauchy, in his lectures of 1823 at the École polytechnique, defined the integral of a continuous function as the limit of the sums $\sum f(x_{k-1}) \, \Delta x_k$ with the left ends as tags. He was the first to define the integral before the antiderivative, and to prove that the limit exists. His proof used uniform continuity without its name, and it was complete only after Heine's work of 1872. His *Cours d'analyse* of 1821 had prepared the ground with the definition of a limit [@cauchy1821].

Bernhard Riemann wrote his Habilitation thesis of 1854 on trigonometric series, and it appeared in print only in 1868, after his death [@oconnor1998r]. To ask which functions are the sums of such series, he needed integrals of discontinuous functions. He allowed any tags, defined the integral as the limit of the sums as the mesh tends to 0, and stated a criterion with the oscillations on the pieces, close to @thm:riemann-criterion. He also gave an integrable function that is discontinuous at each rational point with an even denominator. Gaston Darboux, in 1875, introduced the lower and the upper sums and the lower and the upper integral, and proved the theorem of @exr:ri-darboux-mesh [@darboux1875]. Our definition is the one of Darboux, and @thm:riemann-sums-converge shows that it agrees with Riemann's.

Henri Lebesgue, in his thesis of 1902, measured sets instead of intervals and built a larger integral [@lebesgue1902]. In the same work he proved the criterion of @rem:ri-lebesgue. [@bressoud2008] tells this history with the problems that made each step necessary.

## Where it goes

Chapter 11 proves the fundamental theorem of calculus: the integral of $f$ from $a$ to $x$ is an antiderivative of a continuous $f$, and an integral is the change of any antiderivative. This connects the integral of this chapter with the derivative of Chapter 7, and it computes most of the integrals that this chapter estimates by sums. Chapter 12 extends the integral to unbounded functions and to infinite intervals by limits. Chapter 13 uses the weighted mean value theorem (@prop:ri-weighted-mean-value) for the integral form of the remainder in Taylor's theorem, and Chapter 14 uses @exr:ri-change-one-point and the oscillation lemma for integrals of limits of functions. Chapter 16 defines the logarithm as an integral, $\log x = \int_1^x dt/t$. The volume on measure and integration builds the Lebesgue integral, proves Lebesgue's criterion, and shows that the Riemann integral is a special case.

## Other books

[@abbott2015, Chapter 7] defines the integral by lower and upper sums as we do, and ends with Lebesgue's criterion in a project. [@spivak2008, Chapter 13] gives the same definition with many exercises and a long discussion of the area problem. [@rudin1976, Chapter 6] defines the Riemann-Stieltjes integral, with a weight function in the sums, and proves the theorems of this chapter in that setting. [@bressoud2008] starts from the questions of Fourier series that led Riemann to his definition.
