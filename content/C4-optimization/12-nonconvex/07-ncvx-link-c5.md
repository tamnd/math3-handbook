---
title: "Link: optimization in later volumes"
---

This last section of the volume looks ahead. Nothing in C4 depends on it.

## Where the methods of this volume go {#sec:ncvx-link-forward link=C5}

### Data analysis

The volume C5 Data Analysis uses the methods of this volume as tools. Principal component analysis there is the problem of @sec:ncvx-benign. The leading [[principal-direction|principal directions]] maximize the variance of the projected data, and the [[eckart-young-mirsky-theorem|Eckart-Young-Mirsky theorem]] (@thm:eym-mirsky-approximation) gives the best approximation of low rank, the minimum of @eq:ncvx-factorization. C5 fits linear models by least squares, the problem of @prop:ncvx-least-squares-pl, and adds the penalties of Chapter 10 for ridge regression and the lasso. Logistic regression minimizes a smooth convex loss by the methods of Chapters 6 and 8, and support vector machines solve a convex quadratic program through the duality of Chapter 4.

### Combinatorial optimization

The volume C7 Combinatorial Optimization, not yet written, will treat integer programming, where the variables must be integers, as in @eq:ncvx-integer-program. Its main tool will be the one of @sec:ncvx-hard: solve the relaxation, a linear program, by the methods of Chapters 5 and 9, and use its value as a bound. Cutting planes add linear inequalities that every integer point satisfies but the fractional optimum violates. For the incidence matrices of bipartite graphs every vertex of the relaxation is an integer point, and the duality of Chapter 5 gives the theorems of Kőnig and Menger and the max-flow min-cut theorem.

### Convex analysis, machine learning and control

Three more later volumes are not yet written either, and we name them in words. C17 Convex Analysis takes up the conjugate, the subdifferential and duality of Chapters 2 and 4 in infinite dimensions, with the theory of monotone operators behind the proximal methods of Chapter 10. C12 Mathematics of Machine Learning starts from the nonconvex problems of this chapter: the training of neural networks, the role of saddles and of benign problems, and the rates of stochastic gradient methods. C24 Control Theory solves optimization problems over trajectories, where the unknown is a function of time.

### What this volume did not cover

Four subjects of optimization are outside C4. Integer programming is left to the future C7. The calculus of variations minimizes a functional over a space of functions, with the Euler-Lagrange equation as its first-order condition. Optimal control adds a dynamical system, with the maximum principle of Pontryagin and the equation of Bellman, the subject of the future C24. Derivative-free methods, such as the method of Nelder and Mead, use only values of $f$, as Piyavskii's algorithm does.
