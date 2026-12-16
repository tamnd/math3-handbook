---
title: Notes
---

## History

L. Euler described the method of small steps for differential equations in his textbook on the integral calculus of 1768 [@euler1768]. A. L. Cauchy later used Euler polygons to prove that solutions exist. É. Picard proved existence by successive approximation in 1890 [@picard1890], and E. Lindelöf gave the form with a Lipschitz condition in 1894 [@lindelof1894]. The condition is named after R. Lipschitz, who used it in 1864 in a study of Fourier series [@lipschitz1864], and the inequality of T. H. Grönwall dates from 1919 [@gronwall1919].

C. Runge in 1895 took the midpoint and trapezoidal rules of quadrature over to differential equations, with slopes at points inside the step [@runge1895]. K. Heun gave methods of order 3 in 1900, and W. Kutta derived the conditions up to order 4 and the classical method in 1901 [@kutta1901; @hairer1993, Section II.1]. For sixty years the conditions of higher order were found by long computations. J. C. Butcher brought order to them in 1963 with rooted trees and the tableau that now has his name [@butcher1963], and in 1964 he proved that order 5 needs 6 stages [@butcher1964]. Pairs with an error estimate came in the 1960s; the pair of J. R. Dormand and P. J. Prince of 1980 [@dormand1980] is the default in many programs today, among them `ode45` of MATLAB and the default method of `solve_ivp` in SciPy.

Taylor methods became practical with automatic differentiation, which computes Taylor coefficients from the program for $f$ [@griewank2008]. The insight that the long-time behaviour depends on structure, not only on order, led to the field of geometric integration in the 1990s [@hairer2006].

## Where it goes

Chapter 11 builds multistep methods, which use several earlier values in place of stages, and proves Dahlquist's theorem that consistency and stability together give convergence. Chapter 12 studies the stability function $R(z)$ that appeared in @sec:osm-long-time, explains stiff problems such as @eq:osm-stiff-example, and shows which implicit Runge-Kutta and multistep methods suit them. The volume N4, Ordinary Differential Equations, studies the solutions themselves: their existence, their stability and their behaviour near equilibria. Numerical methods for partial differential equations turn a partial differential equation into a large system of ordinary ones by the method of lines, and then use the methods of this chapter and the next two.

## Other books

Hairer, Nørsett and Wanner [@hairer1993] is the standard reference on nonstiff problems, with the order conditions, the theory of trees and the step size control in full. Butcher [@butcher2016] treats Runge-Kutta methods in depth, by the founder of their modern theory. Iserles [@iserles2009] and Süli and Mayers [@suli2003] give short and clear introductions at the level of this chapter. Hairer, Lubich and Wanner [@hairer2006] is the book on geometric integration and symplectic methods.
