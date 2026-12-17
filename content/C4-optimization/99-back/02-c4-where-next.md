---
title: Where to go next
---

You can now prove that a set or a function is convex, separate convex sets by hyperplanes, and write the conditions that a minimum must satisfy, with or without constraints. You can form the dual of a problem, prove strong duality under Slater's condition, and read the multipliers as prices. You can solve a linear program by the simplex method and read its dual from the final tableau. You can choose among gradient descent, Nesterov's method, Newton's method and BFGS by the constants $L$ and $\mu$ of the problem. You can follow the central path of an interior point method, and split a nonsmooth problem into proximal steps. You can run stochastic gradient descent on a sum of many terms, and say what it guarantees when the function is not convex. These skills open several roads.

## C5 Data Analysis

Least squares, ridge regression, the lasso and logistic regression are problems of this book, solved by the methods of Chapters 6, 8, 10 and 11. C5 asks what their solutions say about the data: how to choose the weight of a penalty by cross-validation, and how to compare two models. Principal components, the benign nonconvex problem of Chapter 12, become the method that finds the main directions of a table of data. The milestone of C5, the theorem of Eckart, Young and Mirsky, says why the truncated singular value decomposition is the best summary of the table. C5 needs P2 Statistics, C3 Numerical Linear Algebra and D3 Graph Theory as well as this book.

## C7 Combinatorial Optimization

Chapter 5 solved linear programs whose variables may take any real value. Many problems of planning need whole numbers: a route visits a city or does not, and a worker gets a job or does not. C7 studies these problems: paths, flows, matchings, matroids and tours. It starts from the polyhedra of Chapter 1 and the duality of Chapter 5. It shows that some polyhedra have only corners with integer coordinates, so that a linear program solves the problem in whole numbers. For the hard problems, such as the travelling salesman problem, it rounds the solution of a linear or semidefinite program. Its milestone is the tour of Christofides and Serdyukov, at most $3/2$ times as long as the shortest one. C7 needs D3 Graph Theory and D12 Algorithms as well as this book.

## C12 Mathematics of Machine Learning

The training of a model is a minimum of a loss over a large set of examples, found by the stochastic gradient methods of Chapter 11. C12 asks why a model that fits its training examples also predicts new ones, a question that this book does not touch. It proves the fundamental theorem of PAC learning, treats the support vector machine of Chapter 4 as a method with margins, and returns to optimization in a chapter on optimization for learning. C12 starts from C5 Data Analysis and P8 High-Dimensional Probability.

## C17 Convex Analysis

Chapters 1, 2, 4 and 10 work in $\mathbb{R}^n$. C17 takes convexity to spaces of infinite dimension, where the separation theorems of Chapter 1 become the theorem of Hahn and Banach. The conjugate of Chapter 2, the Fenchel duality of Chapter 4 and the proximal operators of Chapter 10 come back there with full proofs in general form, with monotone operators to unify them. Its milestone completes Chapter 9: a path-following method with a self-concordant barrier of parameter $\nu$ reaches the accuracy $\varepsilon$ in $O(\sqrt{\nu} \log(\nu/\varepsilon))$ Newton steps. C17 needs N7 Functional Analysis as well as this book.

## Games, finance and control

C21 Game Theory starts from the minimax theorem of von Neumann, which Chapter 5 proves by the duality of linear programs. It goes on to the equilibria of games with many players and of whole economies. C22 Mathematical Finance prices contracts by the absence of arbitrage, a theorem of the alternative like Farkas's lemma in Chapter 1. It builds portfolios by duality, as Chapters 3 and 4 do for the portfolio of Markowitz. C24 Control Theory optimizes over curves instead of points. Its linear quadratic regulator is a quadratic problem like those of Chapter 6. Its maximum principle of Pontryagin plays for curves the part that the conditions of Karush, Kuhn and Tucker play for points. C21 needs P3 Probability Theory, C22 needs P6 Stochastic Calculus, and C24 needs N10 Dynamical Systems and P4 Stochastic Processes, as well as this book.

## Alongside this book

C3 Numerical Linear Algebra is a book of the same year. Each step of Newton's method and of an interior point method solves a linear system, often a positive definite one or a saddle point system, by the factorizations of C3. The bound of conjugate gradients in C3 and the rate of Nesterov's method in Chapter 7 depend on the condition number $\kappa$ in the same way. In both, the number of steps grows like $\sqrt{\kappa}$, not like $\kappa$.

## Other books

The classic books behind this one are the textbook of Boyd and Vandenberghe on convex optimization, the book of Nocedal and Wright on numerical optimization, Nesterov's lectures on convex optimization, and Rockafellar's Convex Analysis. Dantzig's book on linear programming tells how the simplex method began, and Schrijver's paper on the history of the transportation and maximum flow problems goes back to the years before it. The notes of each chapter name the papers where the methods first appeared.
