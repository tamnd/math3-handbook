---
title: Notes
---

## History

The study of a whole measure by its orthogonal polynomials goes back to continued fractions. Thomas Joannes Stieltjes wrote a long memoir on them in 1894 [@stieltjes1894]. He asks for a distribution of positive mass on the half-line $(0, \infty)$ with given moments of all orders, and he calls this question the moment problem. He finds that there are two cases. In the determinate case there is one solution, and in the indeterminate case there are infinitely many. The numbers in his continued fraction decide which case holds. In No. 55 and No. 56 of the memoir he gives explicit densities with a free parameter and with moments that do not depend on it. The weights of @prop:opol-stieltjes have their source there. To write a sum of point masses and a density in the same way he introduced the integral that now has his name.

The names of the classical polynomials are older than their common theory. Pafnuty Chebyshev found the polynomials $T_n$ in 1854 from a question about steam engines [@chebyshev1854]. The bilinear series of @thm:opol-mehler is in a paper of Mehler from 1866 [@mehler1866]. For @thm:opol-mehler-heine the usual source is his paper of 1868 on the electricity of a body between two spherical caps [@mehler1868]. We did not find a checked source for the first papers of Legendre, Christoffel and Favard on the subjects of this chapter, so we give no dates for them.

The algorithm behind @prop:opol-golub-welsch was published by Gene Golub and John Welsch in 1969 [@golubwelsch1969].

Two results of this century use these tools. In 2009 Doron Lubinsky compared the kernels $K_n$ of different measures on $[-1, 1]$ [@lubinsky2009]. Near a point where the density is positive and continuous, the kernel of a large class of measures, rescaled to the distance of the zeros, has the same limit as for the Legendre weight. In 2011 Percy Deift, Alexander Its and Igor Krasovsky found the asymptotics of the determinants of moments for weights with singular points [@deiftitskrasovsky2011]. They work with orthogonal polynomials on the unit circle.

## Where it goes

Chapter 9 expands a plane wave in Legendre polynomials, and the coefficients are Bessel functions. Chapter 10 uses @lem:opol-selection for monotone functions on $[0, \infty)$. Chapter 12 uses the zeros of the Chebyshev polynomials $U_n$ as nodes, and Chapter 13 bounds the derivative of a polynomial on an interval by the value $T_n'(1)$.

The Jacobi matrix is a discrete version of a differential operator of order two. If we take the infinite matrix with all rows as an operator, the measure is its spectral measure. The moment problem is then determinate if and only if this operator has only one self-adjoint extension. Barry Simon's paper treats the whole problem in this way [@simon1998].

Random matrices are a second place where the kernel $K_n$ appears. Take a Hermitian $n \times n$ matrix whose entries on and above the diagonal are independent Gaussian numbers with suitable variances, real on the diagonal and complex above it. The density of its eigenvalues contains the square of a Vandermonde determinant. So the kernel $K_n$ of the Hermite weight gives all correlations of the eigenvalues, and the formula of Christoffel and Darboux gives their limit for large $n$.

Two chapters of this handbook met these polynomials with other tools. N8 uses the Hermite functions as eigenfunctions of the Fourier transform, and N4 finds the Legendre polynomials from a differential equation.

## Other books

[@szego1939] is the classical book, and its Chapters 3 to 8 have the material of this chapter with many more details on zeros and on large degrees. [@andrewsaskeyroy1999] treats orthogonal polynomials in Chapter 5 and the classical families in Chapter 6, with the hypergeometric function as the main tool. [@gautschi2004] is about computing: how to get the recurrence from a measure, and how much accuracy is lost on the way. [@golubmeurant2010] uses Gauss rules to bound entries of functions of matrices. For approximation and quadrature in practice, [@trefethen2019] is a good next book. The formulas of all the families are in Chapter 18 of [@olver2026].

In Mathlib [@mathlib2026], `Polynomial.hermite` is the family for the weight $e^{-x^2/2}$ with the first coefficient 1, and `Polynomial.hermite_eq_deriv_gaussian` is its formula of Rodrigues. The Legendre polynomials on $[0, 1]$ are `Polynomial.shiftedLegendre`. The Chebyshev polynomials have an orthogonality theorem for their weight, `Polynomial.Chebyshev.integral_eval_T_real_mul_eval_T_real_measureT_of_ne`. Mathlib has no orthogonal polynomials of a general measure, no Gauss rule and no theorem of Favard. The solution of @exr:opol-lean proves that a recurrence with three terms gives polynomials of the right degree.
