---
title: Notes
---

## History

Newton and Leibniz solved differential equations from the start of the calculus, often with series. Euler solved the linear equations with an integrating factor, and he described the method of @sec:ode-euler in his *Institutiones calculi integralis* of 1768 to 1770 [@oconnor1998e]. For a long time a solution meant a formula. Cauchy changed this in his lectures of the 1820s: he proved that the Euler polygons converge to a solution, which is a proof of existence without a formula. Lipschitz found in 1868 the condition of @def:lipschitz under which this proof works.

Émile Picard published the method of successive approximations in a long paper of 1890 on partial differential equations [@picard1890]. Ernst Lindelöf applied the method to equations of first order in 1894, and enlarged the interval on which the iterates converge [@lindelof1894]. In the same year as Picard, Giuseppe Peano proved that continuity of $f$ is enough for a solution to exist [@peano1890], and he gave an equation with many solutions. Thomas Grönwall proved his inequality in 1919, in a paper on the dependence of solutions on a parameter [@gronwall1919].

Pierre-François Verhulst proposed the logistic equation in 1838, in a short note on the growth of the population of France, Belgium and other countries [@verhulst1838]. Karl Heun published his method in 1900, and Carl Runge and Wilhelm Kutta found the methods of higher order of @exr:ode-heun-order around the same time.

## Where it goes

The volume on multivariable calculus treats systems $\mathbf y' = \mathbf f(x, \mathbf y)$, where the same proof of @thm:picard-lindelof works with vectors in place of numbers. The flow lines of a vector field are the solutions of such a system. The linear algebra of A1, Chapter 9 solves the linear systems $\mathbf x' = A\mathbf x$ with eigenvectors. A later volume on ordinary differential equations studies maximal solutions, stability, the phase plane and boundary value problems. A volume on numerical analysis studies the methods of Runge and Kutta and the stiff equations of @pit:ode-euler-unstable. The Lean library of Mathlib proves the theorem of Picard and Lindelöf and the uniqueness through Grönwall's inequality.

## Other books

- Teschl, *Ordinary Differential Equations and Dynamical Systems* [@teschl2012]. Chapter 2 proves the theorem of Picard and Lindelöf and Peano's theorem, and the book continues to the qualitative theory. A free version is on the author's web page.
- Hairer, Nørsett and Wanner, *Solving Ordinary Differential Equations I* [@hairer1993]. Chapter I gives the classical theory with its history, from Newton and Euler to Picard and Peano. Chapter II treats the methods of Runge and Kutta, which improve on Heun's method.
