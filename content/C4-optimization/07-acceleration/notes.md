---
title: Notes
---

## History

B. Polyak introduced the heavy ball method in 1964 [@polyak1964]. He derived it from the motion of a body with friction, proved its rate on quadratic functions, and proved the same rate near a minimum of a smooth function with a positive definite Hessian. On linear systems, the Chebyshev iteration of C3 had reached the same factor some years before, with coefficients that change at each step.

A. Nemirovski and D. Yudin built a theory of the complexity of convex problems in a book that appeared in Russian in 1979 [@nemirovski1983]. They fixed a model of a method that learns about the function only through its values and gradients, and proved lower bounds that hold for every such method. For smooth convex functions the bound has the order $1/k^2$, and no simple gradient method of that time reached it. Y. Nesterov found a method that reaches it in 1983 [@nesterov1983]. His method uses the sequence $t_k$ of @sec:nest-method and finds the step by halving, so it does not need $L$. His book [@nesterov2018] gives the worst functions of @sec:nest-lower-bounds, the method with constant momentum, and the estimate sequences behind his proofs.

A. Beck and M. Teboulle wrote the method with a proximal step in 2009 and called it FISTA [@beck2009]. Their form, with the sequence $t_k$ and a short proof, made the method a standard tool in signal processing and statistics. B. O'Donoghue and E. Candès explained the ripples of the method on strongly convex functions as the oscillation of a mass with too little friction, and proposed to restart when the value rises [@odonoghue2015]. W. Su, S. Boyd and E. Candès showed that the method follows the differential equation $\ddot x + (3/t) \dot x + \nabla f(x) = 0$ as the step tends to zero [@su2016]. L. Lessard, B. Recht and A. Packard studied methods as feedback systems of control theory, and found the function of one variable on which the heavy ball cycles [@lessard2016]. Their tool, integral quadratic constraints, finds a rate of a method by the solution of a small semidefinite program. O. Devolder, F. Glineur and Y. Nesterov showed that fast methods accumulate the errors of an inexact gradient, while gradient descent does not [@devolder2014]. With errors, the best method trades speed against robustness.

## Where it goes

Chapter 8 uses second derivatives. Newton's method removes the dependence on $\kappa$ near a minimum. Chapter 10 adds a proximal step to Nesterov's method and obtains FISTA for the lasso, with the Lyapunov function of @prop:nest-lyapunov and with adaptive restart. Chapter 11 replaces the gradient by a random estimate. Its adaptive methods keep a momentum term, and the noise limits what acceleration can gain, as @sec:nest-restart says for errors in the gradient. Methods with momentum are the standard methods for the training of neural networks, a use that the theory of this chapter does not cover, since those problems are not convex.

## Other books

Y. Nesterov [@nesterov2018, Chapter 2] proves the lower bounds and the rates of the accelerated methods with estimate sequences. B. Polyak [@polyak1987] treats the heavy ball and its local analysis. A. Beck [@beck2017] proves the rate of FISTA and of its variants with full details. J. Nocedal and S. Wright [@nocedal2006, Chapter 5] describe the conjugate gradient method and its nonlinear variants, the methods that @sec:nest-link-c1 compares with momentum.
