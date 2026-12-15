---
title: Notes
---

## History

The QR algorithm was found twice around 1960. J. Francis published it in two papers [@francis1961; @francis1962], the second with the double shift for real matrices, and V. Kublanovskaya found the same iteration in Leningrad [@kublanovskaya1962]. It grew from the LR algorithm of H. Rutishauser, which used triangular factors in place of orthogonal ones and was less stable. C. Lanczos described his method in 1950 [@lanczos1950] and W. Arnoldi his in 1951 [@arnoldi1951]. M. Hestenes and E. Stiefel published conjugate gradients in 1952 [@hestenes1952]. All three methods were seen at first as direct methods that end after $n$ steps, and rounding seemed to spoil them. Only around 1970 did C. Paige show that the Lanczos method works well as an iteration, and J. Reid that conjugate gradients do for large sparse systems.

J. Wilkinson created the analysis of rounding errors. His 1961 paper [@wilkinson1961] gave the backward error analysis of elimination and the role of the growth factor, and his books [@wilkinson1963; @wilkinson1965] made the method standard. Randomized methods for low rank approximation came much later; the survey of N. Halko, P.-G. Martinsson and J. Tropp [@halko2011] collected the theory and the practice.

## Where it goes

The methods of this chapter are the core of libraries such as LAPACK and ARPACK, and of the linear algebra in every system for scientific computing. In numerical analysis, preconditioning changes $Ax = b$ into a system with a smaller condition number, so that @eq:nla-cg-bound gives fast convergence. GMRES is the Arnoldi analogue of conjugate gradients for matrices that are not symmetric. The analysis of the Lanczos method in floating point, where orthogonality is lost and Ritz values repeat, is a field of its own. Randomized sketches of matrices are now standard tools of data science and of machine learning. @sec:nla-next names the volumes of this handbook that continue the story.

## Other books

L. Trefethen and D. Bau [@trefethenbau1997] cover all of this chapter in forty short lectures, and the order of this chapter follows theirs. G. Golub and C. Van Loan [@golubvanloan2013] is the standard reference for the algorithms. N. Higham [@higham2002] is the reference for rounding errors and stability.
