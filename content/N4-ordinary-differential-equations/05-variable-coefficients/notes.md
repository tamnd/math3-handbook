---
title: Notes
---

## History

Hoëné Wroński used determinants built from a set of functions in his book of 1812 against Lagrange's theory of analytic functions. Thomas Muir's history of determinants describes them: their rows are the successive differences of the functions, and in one place differentials take the place of the differences [@muir1906]. The determinant of @def:lvar-wronskian, with derivatives in the rows, now carries Wroński's name.

Niels Henrik Abel found the formula @eq:lvar-abel-two in 1827 in a paper on definite integrals [@abel1827]. For two solutions $y_1$, $y_2$ of $y'' + p y' + q y = 0$ he eliminated $q$ and integrated, which gave $y_1 y_2' - y_2 y_1' = C e^{-\int p}$, the argument of @exr:lvar-abel-direct. He used the identity to find relations between definite integrals that solve such equations. Joseph Liouville proved the form for equations of order $n$ in 1838 [@liouville1838].

Émile Mathieu met the equation @eq:lvar-mathieu in 1868, when he studied the vibrations of a membrane with an elliptic boundary [@mathieu1868]. In elliptic coordinates the wave equation separates, and the angular factor $P$ satisfies $P'' + (R - 2h^2 \cos 2\alpha) P = 0$, which is @eq:lvar-mathieu with other names for the constants.

George William Hill studied the motion of the perigee of the moon, the point of its orbit nearest to the earth. His memoir was published separately in 1877 and appeared again in Acta Mathematica in 1886 [@hill1886]. He reduced the problem to a linear equation of second order whose coefficient is a cosine series in the time. He wrote the solution as a series of exponentials, as in @exr:lvar-hill-paper, and obtained infinitely many linear equations for the coefficients. Their determinant is of infinite order, and Hill showed that the condition on the exponent $c$ takes the form $\sin^2 \frac{\pi c}{2} = \nabla(0) \sin^2 \frac{\pi \sqrt{\theta_0}}{2}$, where $\nabla(0)$ is the value of this determinant at $c = 0$ and $\theta_0$ is the constant term of the coefficient. He stated the criterion for $c$ to be real, which decides whether the solution stays bounded, the content of @thm:lvar-hill.

Gaston Floquet treated in 1883 a linear equation of any order whose coefficients have a common period [@floquet1883]. He formed the equation of degree $n$ for the multipliers of the substitution that one period applies to a fundamental system, and showed that for each root $s$ there is a solution with $f(t + T) = s f(t)$. For repeated roots polynomials in $t$ appear, as in @exr:lvar-floquet-paper. His method followed the work of Fuchs on linear equations.

## Where it goes

Chapter 6 finds the solutions of equations with analytic coefficients as power series. The Airy functions of @fig:lvar-basis and the Legendre polynomials of @ex:lvar-legendre come out of it, and the Euler-Cauchy equation of @eq:lvar-euler-cauchy is the model for a regular singular point. Chapter 7 uses the Green's function @eq:lvar-green with boundary conditions at two ends in place of initial conditions. Chapter 8 proves Sturm's comparison theorem, which gives the interlacing of zeros of @sec:lvar-second-order and the zeros of the oscillating solutions of @exr:lvar-euler-cauchy-solve, and its proof uses the Wronskian.

Chapter 9 linearizes a nonlinear system along a solution. Along an equilibrium the linear system has constant coefficients, but along a periodic orbit it is a periodic system as in @sec:lvar-floquet. One multiplier is then always $1$, from the shift along the orbit, and the other multipliers decide the stability of the orbit. Chapter 12 and the volume on dynamical systems use this for limit cycles. The stability charts of Hill's equation return in the volume on mathematical physics, where Mathieu functions describe waves in elliptic regions and in periodic media.

## Other books

[@teschl2012, Chapter 3] treats linear systems with variable coefficients, the principal matrix solution, Liouville's formula and Floquet theory, with Hill's equation as the main example. [@hirsch2013, Chapter 7] meets a linear system with variable coefficients as the variational equation along a solution of a nonlinear system.

In Mathlib the Wronskian of two functions is not defined, but it is the determinant `Matrix.det` of a $2 \times 2$ matrix, and `Matrix.det_fin_two_of` expands it, as @exr:lvar-lean uses. The exponential of a matrix is `NormedSpace.exp`, and `Matrix.exp_add_of_commute` gives $e^{A + B} = e^A e^B$ for commuting matrices, the fact behind @exr:lvar-scalar-multiple [@mathlib2026].
