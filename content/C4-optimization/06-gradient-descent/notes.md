---
title: Notes
---

## History

A. Cauchy proposed the method of steepest descent in 1847, in a short note on the solution of simultaneous equations from astronomy [@cauchy1847]. He wrote the system as one equation $u = 0$ with $u \ge 0$, and moved from a guess along the negative gradient of $u$ by a step that makes $u$ smaller. He chose the step by solving a one-dimensional equation, an early form of exact line search. L. Landweber studied the same iteration for linear integral equations of the first kind in 1951 [@landweber1951], and proved that it converges to a solution when the step is small enough.

B. Polyak proved in 1963 that gradient descent converges linearly under the inequality that now carries his name and that of S. Łojasiewicz [@polyak1963]. A. Goldstein [@goldstein1964] and E. Levitin and B. Polyak [@levitin1966] introduced the projected gradient method for constraints. M. Frank and P. Wolfe gave their method in 1956 for quadratic programs with linear constraints [@frank1956]. L. Armijo proposed his rule for the choice of the step in 1966 [@armijo1966]. It needs no exact line search and keeps the convergence of the method. J. Barzilai and J. Borwein found in 1988 that a step taken from the last two gradients makes gradient descent much faster in practice, although the values do not fall at every step [@barzilai1988].

B. Polyak's book [@polyak1987] collected the theory of gradient methods with the constants $L$ and $\mu$, and Y. Nesterov's lectures [@nesterov2018] add the lower bounds that show which rates are best. Y. Nesterov proved in 2012 the rate of random coordinate descent [@nesterov2012], and S. Wright surveys coordinate methods [@wright2015].

## Where it goes

Chapter 7 shows that no first-order method can do better than the order $1/k^2$ on convex $L$-smooth functions, and gives Nesterov's accelerated method, which reaches it. Under strong convexity it replaces the factor $1 - 1/\kappa$ by about $1 - 1/\sqrt\kappa$, the rate of the conjugate gradient method on a quadratic. Chapter 8 uses second derivatives to remove the dependence on $\kappa$ near a minimum. Chapter 10 extends the projected gradient method to the proximal gradient method for nonsmooth terms such as the norm $\lVert x \rVert_1$. Chapter 11 replaces the gradient by a random estimate, as in machine learning, where the step size is called the learning rate. Chapter 12 uses the rate for nonconvex functions of @thm:gdes-nonconvex-rate.

## Other books

Y. Nesterov [@nesterov2018, Chapters 1 and 2] proves the rates of gradient methods and the lower bounds, and B. Polyak [@polyak1987] is a classical account. A. Beck [@beck2017] treats projected and proximal gradient methods, the Frank-Wolfe method and coordinate descent with full proofs. S. Boyd and L. Vandenberghe [@boyd2004, Chapter 9] and J. Nocedal and S. Wright [@nocedal2006, Chapter 3] discuss line searches and the practice of descent methods. P. C. Hansen [@hansen2010] explains the filter factors of iterative methods and early stopping for ill-posed problems.
