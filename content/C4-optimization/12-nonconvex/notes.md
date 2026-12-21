---
title: Notes
---

## History

B. T. Polyak proved in 1963 that gradient descent converges linearly when the gradient bounds the gap to the minimum, the inequality of @sec:ncvx-pl [@polyak1963]. In the same year S. Łojasiewicz proved his inequality for real analytic functions, in a study of the gradient flows of such functions [@lojasiewicz1963]. K. Kurdyka extended it in 1998 to the functions definable in an o-minimal structure [@kurdyka1998]. H. Karimi, J. Nutini and M. Schmidt compared the PL inequality in 2016 with other conditions that give linear rates without strong convexity, and found it among the weakest [@karimi2016]. P.-A. Absil, R. Mahony and B. Andrews used the Łojasiewicz inequality in 2005 to prove that the iterates of descent methods converge for analytic functions [@absil2005].

S. A. Piyavskii [@piyavskii1972] and B. O. Shubert [@shubert1972] found the sawtooth method for Lipschitz functions independently in 1972. A. H. Land and A. G. Doig proposed branch and bound in 1960 for integer programs [@land1960]. K. G. Murty and S. N. Kabadi showed in 1987 that even the local question is hard: deciding whether a point is a local minimizer of a quadratic program, or of a polynomial of degree four, is NP-hard [@murty1987].

P. Baldi and K. Hornik studied the error surface of linear neural networks in 1989 and proved that it has no bad local minima [@baldi1989]. Interest in saddles came back with machine learning. R. Ge, F. Huang, C. Jin and Y. Yuan proved in 2015 that stochastic gradient descent with added noise escapes strict saddles in polynomial time [@ge2015]. J. D. Lee and his coauthors showed in 2016 that random starts avoid strict saddles [@lee2016], and S. S. Du and his coauthors showed that the escape can take exponential time [@du2017]. C. Jin and his coauthors proved in 2017 that perturbed gradient descent escapes with a count of steps nearly independent of the dimension [@jin2017]. Y. Carmon and his coauthors proved the matching lower bounds for first-order methods [@carmon2020]. J. Sun, Q. Qu and J. Wright [@sun2018] and R. Ge, J. D. Lee and T. Ma [@ge2016] proved that phase retrieval and matrix completion are benign.

## Where it goes

The last section of the chapter names the later volumes: C5 for principal components and regression, C7 for integer programming, and the volume on machine learning for the training of neural networks.

## Other books

Y. Nesterov [@nesterov2018, Section 1.1] proves the lower bound for global minimization of Lipschitz functions on a cube, as in @prop:ncvx-lower-bound-dimension, and treats the local methods for nonconvex functions. J. Nocedal and S. J. Wright [@nocedal2006, Chapter 4] give the trust region methods that use negative curvature. S. Boyd and L. Vandenberghe [@boyd2004] treat convex relaxations, the bounds of branch and bound in many variables.
