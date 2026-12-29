---
title: Subdifferentials
---

On $\ell^2$ take again the function $f(x) = \sum n x_n^2$ of Chapter 2, and the point $x$ with $x_n = n^{-1.4}$. The value $f(x) = \sum n^{-1.8}$ is finite, and $f$ is convex and lower semicontinuous. But no continuous affine function below $f$ touches the graph at $x$. The only candidate slope has the coordinates $2 n^{-0.4}$, and they are not square summable (@fig:cvsd-no-subgradient).

::: figure fig:cvsd-no-subgradient {fig=c17-cvsd-no-subgradient width=0.95}
(a) The coordinates $x_n = n^{-1.4}$ of the point (ink) and the coordinates $2 n x_n = 2 n^{-0.4}$ of the only candidate for a subgradient (accent). The second sequence is not in $\ell^2$. (b) For the cut point $z$ with $z_n = x_n$ for $n \le N$ and $z_n = 0$ after, the distance $\lVert z - x \rVert$ falls to $0$ (ink), and the norm of the subgradient at $z$ grows without bound (accent). Both axes of (b) are logarithmic.
:::

In $\mathbb{R}^n$ a convex function has subgradients at each interior point of its domain. In infinite dimension the interior can be empty, and the subdifferential can be empty at a point where the function is finite. This chapter finds what remains true. Continuity at a point gives subgradients and a formula for them. Near any point of the domain there are points with subgradients, and each approximate subgradient lies near one of their subgradients. A formula builds a convex function from each cyclically monotone set of pairs, and the subdifferential decides where the function is differentiable.

The programs are in `examples/C17/subdifferential/`.

## Goals

After this chapter you can:

- compute subdifferentials of norms and of maxima, and use the max formula for a function that is continuous at a point;
- add subdifferentials and compose them with bounded linear maps, and say when the sum rule fails;
- compute $\varepsilon$-subdifferentials, and use them to replace the sum rule when no constraint qualification holds;
- use Ekeland's variational principle, and find a subgradient near an approximate subgradient;
- decide whether a set of pairs is the graph of a subdifferential, and build the function from the pairs;
- prove that a convex function is differentiable on a dense $G_\delta$ set, and say why $\ell^1$ fails for Fréchet derivatives;
- compute the duality mapping of a normed space, and read from it the differentiability of the norm.

## Prerequisites

From Chapter 1 you need separation (@thm:csep-separation), support functions (@prop:csep-support-function), and the theorems of Bishop and Phelps and of James (@thm:csep-bishop-phelps, @thm:csep-james). From Chapter 2 you need the class $\Gamma_0(X)$ (@def:lcvf-gamma-zero), local Lipschitz continuity (@thm:lcvf-lipschitz), conjugates and the Fenchel-Moreau theorem (@def:lcvf-conjugate, @thm:lcvf-fenchel-moreau), and the conjugate of a sum (@cor:lcvf-sum-conjugate). From N7 you need the Hahn-Banach theorem (@thm:hahn-dominated, @thm:hahn-norming) and the Banach-Alaoglu theorem (@thm:wtop-alaoglu). From N3 you need the Baire category theorem (@thm:baire-category) and the derivatives of Gâteaux and Fréchet (@def:bder-gateaux, @def:bder-frechet). C4 treats subgradients in $\mathbb{R}^n$ (@def:cvxf-subgradient), and this chapter proves again what it needs.

The scalars are real, and a locally convex space is Hausdorff. For a locally convex space $X$ we write $\langle x, y \rangle$ for the value of $y \in X^*$ at $x \in X$, as in Chapter 2. The weak-star topology on $X^*$ is $\sigma(X^*, X)$, and by @thm:csep-dual-pair its continuous linear functionals are the maps $y \mapsto \langle x, y \rangle$ with $x \in X$. The functions take values in $(-\infty, +\infty]$, and $\iota_C$ is the indicator function of a set $C$: it is $0$ on $C$ and $+\infty$ off $C$.
