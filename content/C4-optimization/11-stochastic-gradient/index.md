---
title: Stochastic gradient methods
---

Fit ten coefficients to $1000$ rows of data by least squares. The function is a mean of $1000$ terms, one for each row, and gradient descent of Chapter 6 computes all their gradients at each step. Take one row at random instead, and step along the gradient of its term, for one thousandth of the cost.

@fig:sgd-opening compares the two methods on a problem with $1000$ rows and $10$ unknowns, for the same work. After one pass over the data, gradient descent has made one step and its gap $f(x) - f^*$ is $0.156$. The method with random rows has made $1000$ steps and its gap is $0.0042$, almost forty times smaller. After that the random method stops improving, and after about $25$ passes gradient descent is below it.

::: figure fig:sgd-opening {fig=c4-sgd-opening width=1}
The gap $f(x) - f^*$ of gradient descent and of stochastic gradient descent on a least squares problem with $1000$ rows and $10$ unknowns, against the number of passes over the rows. Gradient descent with the step $1/L$ makes one step in each pass, and its gap is below $10^{-3}$ after $25$ passes. Stochastic gradient descent with the step $0.1$ makes $1000$ steps in each pass. Its gap is $4.2 \cdot 10^{-3}$ after one pass, and it then moves up and down between $2.6 \cdot 10^{-4}$ and $6.5 \cdot 10^{-3}$.
:::

The random gradient is right on average, so the method makes fast progress far from the minimizer. Near the minimizer its noise is as large as the gradient, and the method stops at a level set by its step. Smaller steps, larger samples, averages of the iterates and corrected gradients each lower that level, at different costs.

@sec:sgd-finite-sums to @sec:sgd-rates set up the method and prove its rates. @sec:sgd-minibatch to @sec:sgd-adaptive lower its noise or adapt its steps, and a Link section connects the chapter to the expectations of P1.

The programs are in `examples/C4/stochastic/`. Each figure is drawn by a program in `figs/C4/` that checks its numbers.

## Goals

After this chapter you can:

- write a problem of fitting to data as a finite sum with an unbiased stochastic gradient;
- run stochastic gradient descent, and explain its two phases and its noise floor with the exact formulas for the mean of $n$ numbers;
- prove the rates $RG/\sqrt{k}$ for convex functions and $G^2/(\mu^2 k)$ for strongly convex ones, and the floor of a constant step;
- choose a batch size and a schedule of steps, and use averaging of the iterates;
- run SVRG, prove that its noise vanishes at the minimizer, and compare its cost with gradient descent;
- state what is proved for AdaGrad and Adam and what is not.

## Prerequisites

You need Chapter 2: convex functions with the first-order condition (@eq:cvxf-first-order) and Jensen's inequality (@eq:cvxf-jensen), L-smooth and strongly convex functions (@def:cvxf-l-smooth, @def:cvxf-strongly-convex) with their bounds (@eq:cvxf-descent, @eq:cvxf-strong-lower, @eq:cvxf-sufficient-decrease), and the test by the Hessian (@prop:cvxf-hessian-bounds). You need Chapter 6: gradient descent and its rates (@thm:gdes-convex-rate, @thm:gdes-strong-rate). Chapter 7 gives the heavy ball method (@def:nest-heavy-ball), and Chapter 10 the subgradient method with its rate (@thm:prox-subgradient-rate), whose proof this chapter repeats with expectations. From S21 you need the [[expected-value|expected value]] of a [[random-variable-school|random variable]], [[linearity-of-expectation|linearity of expectation]] (@thm:rvr-linearity) and the [[variance-school|variance]] with its rules (@thm:rvr-shortcut, @prop:rvr-var-linear, @thm:rvr-independent).
