---
title: "Link: differential equations"
---

This section connects the chapter with conformal maps and with two planned volumes. Nothing later depends on it. The statements on differential equations are given in words and without proofs.

## Conformal maps {#sec:rhpr-link-conformal link=N5}

The [[riemann-mapping-theorem|Riemann mapping theorem]] of N5 (@thm:rmt-riemann-mapping) says that a simply connected domain $U \ne \mathbb{C}$ has a conformal map onto the unit disc. For the inside $D$ of the curve $\Gamma$ the map is the solution of a problem of the kind of @sec:rhpr-hilbert. Let $0 \in D$ and let $f \colon D \to \mathbb{D}$ be the map with $f(0) = 0$. The function $\frac{f(z)}{z}$ has no zeros in $D$, so it has a logarithm $w$ in $D$. At the boundary $|f| \to 1$. So
$$ \operatorname{Re} w(t) = -\log |t| \qquad (t \in \Gamma) . $$ {#eq:rhpr-map}
This is Hilbert's problem for $D$ with $\lambda = 1$. The real part of $w$ is the solution of a Dirichlet problem, and the free imaginary constant turns the disc. Conversely, the map $f$ moves each problem of Hilbert from $D$ to the disc, and so @thm:rhpr-hilbert gives the count for $D$. This uses that $f$ and its inverse have Hölder continuous derivatives up to the boundary. For a curve of class $C^2$ this is a theorem of Kellogg, which we do not prove. If $D$ is far from a disc, one solves the Dirichlet problem by an integral equation, as in Chapter 5.

## Equations with a given monodromy {#sec:rhpr-link-monodromy}

Consider a system $y'(z) = A(z) y(z)$ of $N$ linear differential equations, where the entries of $A$ are rational functions with the poles $a_1, \ldots, a_p$. If we follow a basis of solutions once around a pole $a_j$, we come back with another basis. It is the first one times a constant invertible matrix $M_j$. These matrices are the *monodromy* of the system. Riemann studied the case $N = 2$ with three poles, and Hilbert asked in 1900 for the converse [@hilbert1902b]: given the points and the matrices, find the system.

Here is the way to @sec:rhpr-matrix. Draw a closed curve $\Gamma$ through $a_1, \ldots, a_p$. Inside we look for a matrix $Y$ of solutions and outside for another one, so that on the arc between two neighboring points the inside matrix is the outside one times a constant matrix $G$. As in @eq:rhpr-fik this constant stands on the right. When we go around one point, we cross two arcs, and the two constants give $M_j$. So the unknown $Y$ solves a problem with a matrix coefficient that is constant on each arc and has a jump at each $a_j$. The jumps are treated as in @sec:rhpr-arcs. If $Y$ is found, then $Y' Y^{-1}$ has the same limits from both sides, because the constant matrices cancel. So it is a rational function, and this is $A$. This is the way of Plemelj [@plemelj1908a]. The planned volume Differential and Difference Equations in the Complex Domain has the details. The partial indices decide which kind of poles $A$ has.

## Large parameters {#sec:rhpr-link-painleve}

The problem @eq:rhpr-fik describes orthogonal polynomials. A similar problem describes the solutions of some nonlinear wave equations. There the space variable and the time are parameters in the jump. The Painlevé equations, six nonlinear differential equations of the second order, have such problems as well. In all of these the solution of the equation can be read from the first coefficient of $\Phi$ at $\infty$.

This helps because a Riemann-Hilbert problem has a theory for large parameters. In the method that ends with @thm:rhpr-small-norm we get formulas for large $n$, $x$ or $t$ with a bound for the error. With it Jinho Baik, Percy Deift and Kurt Johansson found the distribution of the longest increasing subsequence of a random permutation [@baikdeiftjohansson1999]. The planned volume Painlevé Equations and Riemann-Hilbert Problems starts from Sections 8.8 and 8.9.
