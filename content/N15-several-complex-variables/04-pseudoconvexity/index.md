---
title: Plurisubharmonic functions and pseudoconvexity
---

The unit sphere in $\mathbb{C}^2$ has two sides. On the inside, in the ball, the function $\frac{1}{1 - z}$ is holomorphic, and it cannot go further at the point $(1, 0)$. On the outside no function has such a point. By @cor:hart-isolated each function that is holomorphic for $\lvert (z, w) \rvert > 1$ extends to all of $\mathbb{C}^2$. The two sides are equally smooth. How can a function see on which side it is?

Look at the complex line $z = 1$, which touches the sphere at $(1, 0)$, and at the function $\rho = \lvert z \rvert^2 + \lvert w \rvert^2 - 1$. On a circle in this line around the point we have
$$ \rho(1, r e^{i\theta}) = r^2 > 0 = \rho(1, 0) . $$ {#eq:plsh-two-sides}
So near the point the line lies on the outer side, as in @fig:plsh-two-sides. A domain on the inner side is not touched by it. In a domain on the outer side we can push small discs through the sphere, while their boundary circles stay in the domain. By the maximum principle all holomorphic functions must follow the discs.

::: figure fig:plsh-two-sides {fig=n15-plsh-two-sides width=0.95 panels=2}
The unit sphere of $\mathbb{C}^2$ in the plane of $\operatorname{Re} z$ and $\operatorname{Re} w$, near the point $(1, 0)$, and the complex line $z = 1$. The shaded side is the domain. Left: the line touches the domain from outside. Right: the line lies in the domain, except for one point, and near it there are discs in the domain.
:::

This chapter turns the picture into a theory. The first step is a class of functions: the plurisubharmonic functions, whose value at the center of a disc is at most the mean over the boundary circle. They contain all $\log \lvert f \rvert$ with $f$ holomorphic. But they are much easier to build, because we may take maxima and glue. A domain is pseudoconvex if it has such a function that goes to $\infty$ at the boundary.

Four conditions turn out to be the same: a condition on the distance to the boundary, one on functions, one on compact sets and one on moving discs. For a smooth boundary there is a fifth one, the condition of Levi. It is the sign of a matrix of second derivatives on a complex space of dimension $n - 1$, and it can be computed. Each domain of holomorphy is pseudoconvex. The converse is the Levi problem, and Chapter 6 solves it.

There is one more result on the way. Hartogs' lemma on subharmonic functions closes a gap from Chapter 1: a function that is holomorphic in each variable is holomorphic.

## Goals

After this chapter you can:

- decide with the mean value inequality, or with second derivatives, whether a function is subharmonic or plurisubharmonic;
- use Hartogs' lemma, and explain why a function that is holomorphic in each variable is holomorphic;
- compute the Levi form of a function and of a boundary, and follow both under holomorphic maps;
- prove that a set is pseudoconvex by functions, operations, discs or a local test, and show with a family of discs that a set is not;
- replace a continuous plurisubharmonic exhaustion function by a smooth one with a positive definite Levi form;
- find the weak and the strongly pseudoconvex points of a smooth boundary;
- decide which tube domains and which Hartogs domains are pseudoconvex.

## Prerequisites

From Chapter 1 we use:

- the derivatives $\partial_j$ and $\bar\partial_j$ with the chain rule @eq:hsev-chain;
- @prop:hsev-osgood, @thm:hsev-taylor, @prop:hsev-estimates, @thm:hsev-equivalent and the series @eq:hsev-geometric;
- @thm:hsev-inverse, @def:hsev-biholomorphic and, in the exercises, @thm:hsev-identity.

From Chapter 2 we use @thm:hart-extension and @cor:hart-isolated in the introduction, and @lem:hart-tori in one exercise. From Chapter 3 we use:

- @def:dhol-domain, @def:dhol-hull and @thm:dhol-cartan-thullen;
- part 1 of @prop:dhol-operations, and the examples @eq:dhol-figure and @eq:dhol-triangle;
- in one exercise @thm:dhol-reinhardt.

N5 gives harmonic functions in the plane: @thm:harm-mean-value and @thm:harm-dirichlet-disc. From N6 we use @thm:mct-monotone, @thm:mct-fatou, @thm:mct-parameter-derivative, the theorems of Tonelli and Fubini, and mollifiers, @def:lsp-mollifier. N7 gives @cor:baire-category, and N3 gives trigonometric polynomials, @cor:sw-trigonometric. From N2 we use @thm:inverse-function, @thm:taylor-second-order-rn and @prop:ext-convex-hessian, and from N1 the three chords of a convex function, @lem:mvt-three-chords.

As before, $\Delta$ is the unit disc and $D(a, r)$ an open disc. The open ball with center $p$ and radius $r$ is $B(p, r)$, and $B_n$ is the unit ball in $\mathbb{C}^n$. We write $\langle w, z \rangle = \sum w_j \bar z_j$, and $\lambda$ is the Lebesgue measure. In $\mathbb{C}^2$ the variables are $(z, w)$, and a vector is $(s, t)$. The programs are in `examples/N15/levi/`.
