---
title: Wiener-Hopf equations
---

A particle starts at a point $x > 0$ of a line. At each point that it visits it stops with the probability $\frac14$, and otherwise it jumps to the left or to the right by a random distance with the density $\frac12 e^{-|t|}$. If it lands at a point below 0, it is lost. The mean number of points $\ge 0$ that it visits, with the start, satisfies
$$ u(x) = 1 + \frac38 \int_0^\infty e^{-|x - y|} \, u(y) \, dy , \qquad x > 0 . $$
Without the edge at 0 the answer is the constant 4. With the edge it is $u(x) = 4 - 2e^{-x/2}$. How do we find this function? And why is the value at the edge exactly the square root of the value far away?

::: figure fig:whop-edge {fig=n24-whop-edge width=0.8}
The solution $u(x) = 4 - 2e^{-x/2}$ of the equation with $\lambda = \frac38$, and its limit 4 (dashed). At the edge the value is 2. The difference decreases by the factor $e$ over the length 2.
:::

On the whole line an equation with a kernel $k(x - y)$ is easy: the Fourier transform turns it into a division by one function, the symbol. On a half-line this fails, because the equation says nothing for $x < 0$. Norbert Wiener and Eberhard Hopf found a way around this in 1931. They wrote the symbol as a product of two functions, one that is holomorphic above the real line and one that is holomorphic below it. This is the Riemann-Hilbert problem of Chapter 8 for a line in place of a circle.

As in Chapter 8, a winding number decides. If the curve of the symbol does not go around 0, the equation has exactly one solution for each right side, in every space $L^p$. If it goes around 0, there are null functions or conditions, and their number is the number of turns.

The same idea solves problems that do not look like integral equations at first. We compute the flux of heat at a point where two boundary conditions meet, and the light at the edge of a star. In @sec:whop-finite-section we cut the half-line at a point $T$, as a computer must do, and ask when this is safe.

## Goals

After this chapter you can:

- find the symbol of a kernel, and say if the equation on the whole line has a solution for each right side;
- factor a symbol by its zeros and poles, by a logarithm, or by a fast Fourier transform;
- say how many solutions a Wiener-Hopf equation has, and which conditions the right side must satisfy;
- write down the resolvent kernel, and the values of the solution at the edge and far from it;
- turn an equation with a rational symbol into a boundary value problem for a differential equation;
- solve a boundary value problem with two kinds of boundary conditions by the technique of Wiener and Hopf;
- solve Milne's equation, and compute Hopf's constant in two ways;
- say when the equations on $(0, T)$ give the solution on the half-line in the limit.

## Prerequisites

From this volume you need @sec:volt-paley-wiener, with the algebra of a point mass and $L^1(0, \infty)$ (@lem:volt-half-plane, @lem:volt-characters), and the winding number of a function on a closed curve (@def:rhpr-index, @prop:rhpr-index).

From N7 you need the theory of commutative Banach algebras (@thm:gelf-transform, @prop:gelf-maximal, @thm:gelf-wiener) and the open mapping theorem (@thm:omap-open-mapping). You also need compact and Fredholm operators (@prop:fred-ideal, @def:fred-operator, @def:fred-index, @prop:fred-open) and one fact on the norm of $L^p$ (@prop:refl-holder-norm). From N8 you need the Fourier transform on $L^1$ and $L^2$ (@thm:ftr-riemann-lebesgue, @thm:ftr-convolution, @prop:ftr-derivative, @thm:ftr-inversion, @cor:ftr-injective, @thm:plch-plancherel), and one result on Sobolev spaces (@prop:tdis-sobolev-integer). The transform has another normalization there, and @rem:whop-transform gives the change of variable.

From N6 you need Young's inequality (@prop:lsp-young-convolution), dense sets and translations in $L^p$ (@thm:lsp-dense, @prop:lsp-translation). From N5 you need the theorems of Morera and Liouville (@thm:cif-morera, @thm:cif-liouville, @prop:cif-polynomial-growth). Smaller tools are the Weierstrass theorem of N3 (@thm:sw-weierstrass) and the divergence theorem of N2 (@prop:green-flux-form). Some exercises also use the reflection principle and the identity theorem of N5, and results of Chapter 1 on Volterra equations.
