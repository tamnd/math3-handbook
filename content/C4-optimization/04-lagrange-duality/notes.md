---
title: Notes
---

## History

J. Lagrange used the multipliers of equations in his mechanics [@lagrange1788], and the dual problem grew out of them much later. J. von Neumann proved the minimax theorem for games in 1928 [@vonneumann1928a], and the duality of linear programs came from his talks with G. Dantzig in 1947. W. Fenchel defined the conjugate in 1949 and proved that the conjugate of the conjugate gives a closed convex function back [@fenchel1949]. The duality for $f + g$ is in the notes of his Princeton lectures of 1951 [@fenchel1953]. R. T. Rockafellar built convex analysis on conjugates and on the optimal value function, and his book made perturbations the standard way to derive duals [@rockafellar1970]. E. T. Jaynes proposed maximum entropy as a rule of inference in 1957 [@jaynes1957]. B. Boser, I. Guyon and V. Vapnik used kernels for the widest strip in 1992, C. Cortes and V. Vapnik added the soft margin in 1995 [@cortes1995], and J. Platt gave the pairwise method for its dual [@platt1998].

## Where it goes

Chapter 5 proves strong duality for linear programs without Slater's condition, and the simplex method computes the primal and the dual solution together. Chapter 9 treats the dual of a semidefinite program, which gives the best bound for the partition problem, and the interior point methods follow a primal and a dual path. Chapter 10 solves the lasso by proximal methods, with the dual gap as a test to stop, and runs gradient methods on smooth duals.

## Other books

S. Boyd and L. Vandenberghe [@boyd2004, Chapter 5] derive the dual of many problems and give the geometric picture with the set $\mathcal{G}$. R. T. Rockafellar [@rockafellar1970, Part VI] develops Lagrange and Fenchel duality from the optimal value function. J.-B. Hiriart-Urruty and C. Lemaréchal [@hiriarturruty1993] treat duality with the methods for nonsmooth dual functions.
