---
title: Notes
---

## History

N. Z. Shor and his colleagues in Kiev developed the subgradient method in the 1960s for large problems of planning and transport [@shor1985]. J.-J. Moreau defined the proximal operator and the envelope in 1962 and 1965, in a study of convex functions in a Hilbert space with mechanics in mind [@moreau1965]. He proved the decomposition of @prop:prox-moreau-decomposition there. B. Martinet proposed the proximal point method in 1970 to solve variational inequalities [@martinet1970]. R. T. Rockafellar studied it for monotone operators in 1976 and proved convergence with inexact steps [@rockafellar1976]; applied to the dual, it gives the method of multipliers.

ADMM came from the numerical analysis of partial differential equations. R. Glowinski and A. Marroco [@glowinski1975] and D. Gabay and B. Mercier [@gabay1976] proposed it for nonlinear variational problems discretized by finite elements. P.-L. Lions and B. Mercier [@lions1979] studied splitting methods for the sum of two monotone operators, among them forward-backward splitting and the method of J. Douglas and H. Rachford.

R. Tibshirani proposed the lasso in 1996 as a method of regression that shrinks the coefficients and selects variables in one step [@tibshirani1996]. I. Daubechies, M. Defrise and C. De Mol proved in 2004 that iterative soft thresholding converges for inverse problems with a sparse penalty [@daubechies2004]. A. Beck and M. Teboulle called this method ISTA, added the momentum of Nesterov in 2009, and proved the rate $O(1/k^2)$ [@beck2009]. In 2011, S. Boyd and his coauthors showed that ADMM suits statistics and machine learning on many computers [@boyd2011], and the method came back into wide use.

## Where it goes

Chapter 11 replaces the gradient of $f$ by a random estimate. A proximal step can follow such a step as it follows the exact gradient step here, and this handles a regularizer such as the 1-norm in learning problems with many samples. Chapter 12 treats nonconvex problems. There the Kurdyka-Łojasiewicz inequality of that chapter is the usual tool to prove that the proximal gradient method converges to a stationary point. The proximal operator of the nuclear norm thresholds the singular values, and ADMM separates the total variation from the fit of the data in imaging.

## Other books

N. Parikh and S. Boyd [@parikh2014] give a short survey of proximal operators, with a catalogue of the operators of common functions and the methods built on them. A. Beck [@beck2017] proves the rates of these methods with care: Chapter 6 treats the proximal operator and Chapter 10 the proximal gradient method. S. Boyd and his coauthors [@boyd2011] treat ADMM, its convergence, and its use for the lasso, consensus and sharing problems. Y. Nesterov [@nesterov2018, Chapter 3] gives the subgradient method and the lower bounds for nonsmooth problems.
