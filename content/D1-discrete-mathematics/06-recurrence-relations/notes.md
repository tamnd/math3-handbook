---
title: Notes
---

## History

Leonardo of Pisa put the problem of the rabbits in his book of arithmetic, the Liber Abaci of 1202 [@sigler2002]. The name "Fibonacci numbers" came much later, from E. Lucas, who studied them and the numbers $L_n$ of @exr:rec-binet-identities in a long memoir of 1878 [@lucas1878]. That memoir also contains the divisibility facts of @exr:rec-fibonacci-gcd. Lucas invented the towers of Hanoi as well. He sold the puzzle as a toy in 1883, under a false name, with a story of a temple where priests move 64 golden discs. The story is printed in his book of mathematical games [@lucas1893].

The method of Sections 2 to 4 grew in the eighteenth century, in the work of A. de Moivre, D. Bernoulli, L. Euler and J. L. Lagrange on recurrent series and on difference equations. De Moivre knew the formula of @thm:binet by 1730. J. Binet published it in 1843 [@binet1843], in a memoir on linear difference equations, and his name stuck to it. J. Steiner counted the regions of the plane and of space cut by lines and planes in 1826 [@steiner1826], as in @prop:lines-regions and @exr:rec-regions-space. D. D. Wall studied the periods of the Fibonacci numbers modulo $m$ in 1960 [@wall1960]. Several questions about them are still open.

The same equations $F_{2k} = F_k(2F_{k+1} - F_k)$ and $F_{2k+1} = F_k^2 + F_{k+1}^2$ behind fast doubling also follow from the powers of the matrix with rows $(1, 1)$ and $(1, 0)$, and both ideas appear in the analysis of algorithms. G. Lamé used the Fibonacci numbers in 1844 to bound the number of steps of the Euclidean algorithm [@knuth1997, Section 4.5.3].

## Where it goes

Chapter 7 solves linear recurrences again with generating functions and partial fractions, and solves the Catalan rule of Section 6, which is not linear. Chapter 16 treats the divide and conquer rule $T(n) = aT(n/b) + f(n)$ for all $n$. A1 Linear Algebra explains the theorems of Sections 2 and 3. There the solutions of a homogeneous rule of order $k$ form a vector space of dimension $k$. The step from $(a_n, \dots, a_{n+k-1})$ to the next window is a matrix, and its eigenvalues are the roots of the characteristic polynomial. The linear differential equations of N1 Chapter 17 follow the same pattern, with $e^{rx}$ in place of $r^n$ and $x e^{rx}$ for a double root. In number theory, the Fibonacci and Lucas numbers give tests of primality, and the periods of @exr:rec-pisano lead to open problems.

## Other books

[@graham1994, Chapter 1] starts with the towers of Hanoi and the lines in the plane, and solves them by guess and induction as in Section 1. [@graham1994, Section 6.6] has many identities for the Fibonacci numbers. [@levin2019, Section 2.4] solves recurrences by the characteristic polynomial at the level of this chapter, with many exercises. [@lovasz2003, Chapter 4] is a short and readable chapter on the Fibonacci numbers and Binet's formula. [@stanley2012, Chapter 4] treats linear recurrences through rational generating functions, at a higher level.
