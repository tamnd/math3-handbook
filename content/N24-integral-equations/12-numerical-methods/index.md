---
title: "Numerical methods: Nyström discretization and fast multipole methods"
---

Few integral equations have a solution that we can write down. A computer needs only sums. If a rule replaces the integral by a sum over $n$ points, the integral equation becomes $n$ linear equations, and every computer can solve these. We did this in Chapter 1 for the lamps, in Chapter 2 for the determinant and in Chapter 5 for a potential in an ellipse. In each case we printed the results and trusted them.

This chapter says when the trust is right. The method of the sums has the name of E. J. Nyström, who described it in 1930 [@nystrom1930]. Its first surprise is that the sums do not converge to the integral operator in the norm, not even for the best rules. The solutions converge all the same. Section 3 finds the property that makes this true, and Sections 4 to 6 find the speed. For smooth data on a closed curve the error falls faster than each power of $\frac1n$. The first picture shows three digits from 32 equal steps, and nine digits from five points.

Then we look at what can go wrong. If the kernel has a logarithm, the weights must know it. If we want the potential close to the curve, the sum has a peak that it does not see. If $n$ is large, the matrix is dense, and each step of a solver costs $n^2$ operations. The answer to the last problem is the fast multipole method of V. Rokhlin and L. Greengard [@rokhlin1985; @greengardrokhlin1987]. It adds up the potentials of $N$ charges at all their places in a time that grows like $N$.

Every table of this chapter comes from two Go packages, `examples/N24/nystrom` and `examples/N24/multipole`. The proofs give the size of the errors, and the tables show that the sizes are right.

::: figure fig:nyst-errors {fig=n24-nyst-errors width=0.72}
The largest error on $[0, 1]$ of the method of @sec:nyst-opening, for the trapezoid rule, for Simpson's rule and for the rules of Gauss, against the number of nodes. The vertical scale is logarithmic. The rules of Gauss reach the accuracy of the computer's numbers with seven nodes.
:::

## Goals

After this chapter you can:

- turn an integral equation of the second kind into a linear system, and find the solution between the nodes;
- explain why the approximate operators do not converge in the norm, and why the solutions converge all the same;
- predict the error from the smoothness of the kernel and from the rule, for solutions and for determinants;
- choose the number of nodes on a closed curve from the width of a strip in the complex plane;
- solve an equation with a logarithm in the kernel, also Symm's equation of the first kind;
- treat a weak singularity by product integration and by a graded mesh;
- compute a potential at a point close to the curve;
- write down multipole and local expansions with bounds for their errors, and say why the fast method needs about $N$ operations;
- compare Nyström's method with projection methods, and say why iterative solvers need few steps for equations of the second kind.

## Prerequisites

From this volume you need Fredholm's alternative for continuous kernels and the determinant with its series (@sec:fdet-alternative, @sec:fdet-series). @sec:nyst-periodic, @sec:nyst-logarithm and @sec:nyst-close use the double layer potential and the ellipse of Chapter 5 (@sec:layr-double, @sec:layr-dirichlet). @sec:nyst-close also needs the potential of the density 1 (@lem:layr-gauss) and two programs of Chapter 6 (@alg:plem-near, @alg:plem-singular). @sec:nyst-logarithm also uses Symm's equation on a closed curve (@sec:siec-logarithm) and the weakly singular equations of @sec:volt-weak. You can read @sec:nyst-method, @sec:nyst-convergence and @sec:nyst-rates after Chapter 2.

From N1 you need the trapezoid rule (N1 calls it the trapezoidal rule) and Simpson's rule with their errors (@thm:trapezoidal-error, @thm:simpson-error, @prop:num-trapezoid-expansion). From N3 you need the theorem of Arzelà and Ascoli (@thm:asc-arzela-ascoli) and the Neumann series (@prop:cmap-neumann). From N5 you need Cauchy's formula, Morera's theorem (@thm:cif-morera), and the series of Taylor and Laurent (@thm:laur-laurent). From N7 you need the theorem of Banach and Steinhaus (@thm:omap-banach-steinhaus), Pólya's theorem on quadrature (@prop:omap-quadrature) and the Fredholm alternative (@thm:fred-alternative). @sec:nyst-projection also needs the theory of Riesz and the spectrum of a compact operator (@thm:fred-riesz, @thm:fred-spectrum), the chains of null spaces and ranges (@prop:fred-chains, @exr:fred-riesz1918) and Gelfand's formula (@thm:sptr-gelfand).

The norm $\lVert \cdot \rVert$ of a function is the maximum norm, and the norm of an operator is the one that belongs to it. A *rule* is a finite list of different nodes with real weights. In Sections 5 to 7 a function on a closed curve is a function of the parameter $t$ with the period $2\pi$. The letter $n$ counts nodes or steps, and $N$ is the number of nodes on a curve or the number of charges.
