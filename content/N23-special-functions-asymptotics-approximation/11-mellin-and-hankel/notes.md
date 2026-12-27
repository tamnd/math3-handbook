---
title: Notes
---

## History

The transform has its name from the Finnish mathematician Hjalmar Mellin, who lived from 1854 to 1933. Riemann had used it before in his memoir on the zeta function [@flajoletgourdondumas1995]. Mellin gave a summary of his work in 1910, with gamma functions and hypergeometric functions as the main examples [@mellin1910; @watson1922, Section 6.5].

De Bruijn and Knuth brought the method into the analysis of algorithms. The mean height of a plane tree leads to a sum with the divisor function $d(n)$ and the base function $e^{-x^2}$, and the cost of a method of sorting leads to sums like $B(x)$ of @ex:melh-binary. The sum $B(x)$ belongs to the longest run of ones in a random sequence of bits. Flajolet, Gourdon and Dumas collected such examples in 1995 and gave the general method with the dictionary between terms and poles [@flajoletgourdondumas1995].

Ramanujan wrote his master theorem in 1913, in his first quarterly report to the University of Madras. The report was not published. Hardy presented the theorem in his lectures on Ramanujan and proved it with residues, for functions with the bound @eq:melh-ramanujan-bound. He also saw the relation to the theorem of Carlson [@olafssonpasquale2012].

Hankel wrote his memoir on Fourier integrals with Bessel functions in 1869, and it appeared in 1875 [@hankel1875]. He obtained the inversion there as a limit case of the series of Fourier and Bessel. Watson proved it for real orders $\nu \ge -\frac12$ and functions of bounded variation [@watson1922, Sections 14.3 and 14.4]. The integral of @prop:melh-lipschitz was published by Lipschitz in 1859 [@watson1922, Section 13.2]. The formula @eq:melh-weber of Weber is from 1868 [@watson1922, Section 13.31]. In 1873 Weber connected the integrals of @prop:melh-disc with the potential of an electrified circular disc [@watson1922, Section 13.42].

## Where it goes

Volume T3 studies Dirichlet series with a [[functional-equation]]. As in @exr:melh-eta, a symmetry of the transform and a symmetry of the function are the same fact there. The inverse transform over a vertical line is also the usual first step in the study of sums $\sum_{n \le x} a_n$.

In a wedge the harmonic functions $r^s \cos s\theta$ are the elementary solutions of Laplace's equation, with the distance $r$ from the edge. So the Mellin transform in $r$ solves problems in a wedge, as the Fourier transform solves them in a strip. The Hankel transform does the same for problems with symmetry around an axis, such as @ex:melh-layers. In optics the wave far behind a round lens is the Hankel transform of order 0 of the wave in the lens.

The substitution $x = e^{-t}$ makes $f^*(s)$ into the Laplace transform of $f(e^{-t})$, with an integral over all of $\mathbb{R}$. So each theorem of Chapter 10 on one side of 0 has a form for the Mellin transform of a function on $(0, 1)$.

## Other books

The paper [@flajoletgourdondumas1995] is the best next step for the first half. It needs little preparation, and it has many examples from combinatorics and number theory. The monograph [@titchmarsh1937] treats the transforms of Mellin and of Hankel beside that of Fourier. For integrals with Bessel functions the main source is still [@watson1922]. Chapter 13 there has the integrals from 0 to $\infty$, and Chapter 14 has the repeated integral of Hankel. The paper [@olafssonpasquale2012] begins with a short account of the master theorem and extends it to symmetric spaces.

Mathlib [@mathlib2026] has the Mellin transform (`mellin`) with its strip of convergence, the rules for $\lambda x$, $x^p$ and $x^c f(x)$, and the inversion theorem (`mellinInv_mellin_eq`). It has the transform of a sum of exponentials (`hasSum_mellin`), and with it the functional equation of the zeta function. We found no theorem that takes an expansion to poles, no master theorem of Ramanujan and no Hankel transform.
