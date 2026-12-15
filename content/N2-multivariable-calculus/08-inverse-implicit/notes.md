---
title: Notes
---

## History

Implicit functions are as old as the calculus. Newton and Leibniz found the slope of a curve $F(x, y) = 0$ by differentiating the equation, as in @eq:inv-implicit-derivative, and they did not ask whether a function $y = \varphi(x)$ exists. The book of Krantz and Parks tells the history of the theorem [@krantz2013, Chapter 2]. Cauchy gave the first proof of existence, for functions given by power series. Dini gave the version for real functions of class $C^1$ in his lectures at Pisa in the 1870s, with the hypothesis $F_y \ne 0$ of @thm:implicit-function-two-variables. Jacobi studied the determinant of the partial derivatives of $n$ functions of $n$ variables in 1841 [@jacobi1841]. He showed that it is zero exactly when the functions are dependent, that is, when one of them is a function of the others. This determinant is the condition of the inverse function theorem.

The proof of @sec:inv-inverse solves an equation by successive approximations. Goursat used this method in 1903 to prove the implicit function theorem without power series [@goursat1903]. Banach stated the contraction principle in a complete normed space in his thesis of 1922 [@banach1922], and the principle of @thm:contraction-rn now bears his name.

Newton's method for systems goes back to the methods of Newton and Raphson for one equation. Kantorovich proved in 1948 that conditions at the start, with no solution known in advance, give a solution and the convergence of the method [@kantorovich1948], the theorem of @exr:inv-kantorovich. Cayley asked in 1879 which starting points in the complex plane lead Newton's method to which root [@cayley1879]. He solved the case of a quadratic, and he found the cubic difficult. The pictures of the basins, as in @fig:inv-newton-basins, came a century later, with the computer.

## Where it goes

Chapter 9 uses the implicit function theorem to justify Lagrange multipliers: on a level set of a regular value, the tangent space of @prop:tangent-space-kernel is the set of directions in which you can move. At an extremum the gradient of the function is normal to it. Chapter 11 changes variables in a multiple integral with a diffeomorphism, and the inverse function theorem tells you when a map is one. The level sets of regular values are the first examples of manifolds, the main objects of differential geometry, and the inverse and implicit function theorems are the tools that make the theory of manifolds work. Newton's method for systems is the standard solver of nonlinear equations in numerical analysis, and it returns in the volumes on optimization and on differential equations.

## Other books

[@rudin1976, Chapter 9] proves both theorems by the contraction principle in a few pages. [@spivak1965, Chapter 2] is shorter still. [@munkres1991, Chapter 2] and [@apostol1974, Chapter 13] give full proofs at the level of this chapter. [@hubbard2015, Chapter 2] proves the inverse function theorem from Kantorovich's theorem on Newton's method, an approach that gives explicit sizes for the sets $V$ and $W$. [@krantz2013] is a whole book on the implicit function theorem, with its history and its versions in infinite dimensions. [@ortega2000] is the standard text on Newton's method and other iterative methods for systems of equations.
