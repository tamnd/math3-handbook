---
title: "Stiffness, stability regions and the second Dahlquist barrier"
---

For every $\lambda > 0$ the equation
$$ y' = -\lambda \, (y - \cos t) - \sin t , \qquad y(0) = 1 , $$ {#eq:stf-opening}
has the same solution $y = \cos t$. Solve it on $[0, 10]$ with the Dormand-Prince pair of Chapter 10 and with the Radau IIA method of order 5 of this chapter, both with step size control at the tolerance $10^{-6}$. @fig:stf-opening counts the steps. For $\lambda = 1$ the explicit pair needs 36 steps. For $\lambda = 10^{4}$ it needs 30217 steps, although the solution is the same smooth curve. The implicit method needs between 8 and 22 steps for all five values of $\lambda$.

::: figure fig:stf-opening {fig=c1-stf-opening width=0.8}
The number of accepted steps on $[0, 10]$ for @eq:stf-opening at the tolerance $10^{-6}$, against $\lambda$, on logarithmic scales. The Dormand-Prince pair (accent) needs 36, 143, 609, 3258 and 30217 steps, about $3 \lambda$ for large $\lambda$. The Radau IIA method of order 5 (black) needs 15, 22, 17, 11 and 8 steps. Both end within $2 \cdot 10^{-6}$ of $\cos 10$.
:::

The explicit method does not take small steps for accuracy. It takes them because a larger step makes it unstable: the term $-\lambda y$ pulls every nearby solution onto $\cos t$ at the rate $\lambda$, and an explicit method follows this pull correctly only when $h \lambda$ is small. Problems with such fast decaying components are called stiff. They come from chemical kinetics, from circuits and from the discretization of the heat equation in space, and they are the normal case in applications, not the exception.

This chapter measures the stability of a method by one number for each $z = h \lambda$: the factor by which one step multiplies the solution of $y' = \lambda y$. The set of $z$ where the method does not let solutions grow is its stability region. We compute the regions of the Runge-Kutta methods of Chapter 10 and of the multistep methods of Chapter 11. The methods whose region contains the whole left half plane are called A-stable. They can take steps of any size on stiff linear problems. Explicit methods are never A-stable. Dahlquist proved in 1963 that an A-stable linear multistep method has order at most 2, and we prove this second barrier in full. Implicit Runge-Kutta methods pass the barrier: the Gauss methods with $s$ stages have order $2s$ and the Radau IIA methods have order $2s - 1$, and both are A-stable.

The programs are in `examples/C1/stiff/`, and the figure programs in `figs/C1/`. The package uses the explicit solvers of `examples/C1/ode/`.

## Goals

After this chapter you can:

- recognize a stiff problem by the eigenvalues of its Jacobian and by the behaviour of an explicit solver;
- compute the stability function of a Runge-Kutta method from its tableau and draw its stability region;
- find the stability region of a linear multistep method by the boundary locus;
- decide whether a method is A-stable, L-stable or A($\alpha$)-stable;
- prove that explicit Runge-Kutta methods are not A-stable and that A-stable linear multistep methods have order at most 2;
- build collocation methods and find their stability functions and orders on linear problems;
- solve a stiff system by an implicit Runge-Kutta method with simplified Newton iterations, and choose between implicit Runge-Kutta and BDF codes.

## Prerequisites

From Chapter 10 you need [[initial-value-problem|initial value problems]], [[runge-kutta-method|Runge-Kutta methods]] in the form @eq:osm-runge-kutta with their [[butcher-tableau|Butcher tableaux]], the [[classical-runge-kutta-method|classical Runge-Kutta method]], the Dormand-Prince pair with [[step-size-control|step size control]] (@sec:osm-step-control), and the [[implicit-euler-method|implicit Euler]] and [[trapezoidal-method|trapezoidal methods]] of @sec:osm-implicit with Newton's method for the steps. From Chapter 11 you need [[linear-multistep-method|linear multistep methods]] @eq:lmm-method with their [[characteristic-polynomials-lmm|characteristic polynomials]] @eq:lmm-rho-sigma, the [[error-constant|error constant]] (@def:lmm-error-constant), the [[root-condition|root condition]] (@def:lmm-root-condition), the Adams methods and the [[backward-differentiation-formula|backward differentiation formulas]] @eq:lmm-bdf. From Chapter 6 you need [[gaussian-quadrature|Gauss quadrature]] (@def:qdr-gauss) with its positive weights. From A1 you need [[eigenvalue|eigenvalues]] and [[diagonalizable|diagonalizable]] matrices, and from N2 the [[jacobian-matrix|Jacobian matrix]]. From complex analysis you need the maximum modulus principle for holomorphic functions and the minimum principle for [[harmonic-function|harmonic functions]].
