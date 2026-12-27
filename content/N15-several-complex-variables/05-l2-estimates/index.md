---
title: "The $\\bar\\partial$-equation and Hörmander's $L^2$ estimates"
---

We look for a holomorphic function with the value 1 at a point and a small norm. A cut-off function $\chi$ has these properties, but it is not holomorphic: its error is $\bar\partial \chi$. If we can solve $\bar\partial u = \bar\partial \chi$ with a small $u$ that is 0 at the point, then $\chi - u$ is holomorphic and has the value 1 there.

So the task is to solve $\bar\partial u = f$ with a bound. The inequality of this chapter is
$$ \int_\Omega \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \frac1c \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda . $$ {#eq:dbar-goal}
Here $\Omega$ is a pseudoconvex open set, $f$ is a $(0, 1)$-form with $\bar\partial f = 0$, and all eigenvalues of the Levi form of the weight $\varphi$ are at least $c > 0$. The constant contains neither the size nor the shape of $\Omega$. We may choose $\varphi$. A weight with a pole at a point forces $u$ to be 0 there. The third weight in @fig:dbar-weights has such a pole.

::: figure fig:dbar-weights {fig=n15-dbar-weights width=0.75}
The weight $e^{-\varphi}$ along the real axis of the plane, for $\varphi = \lvert z \rvert^2$, for $\varphi = 2 \lvert z \rvert^2$ and for $\varphi = \lvert z \rvert^2 + \log \lvert z \rvert^2$. The third weight goes to infinity at the point 0.
:::

The proof needs no kernel. One lemma on Hilbert spaces turns an inequality for the adjoint operator into a solution. Integration by parts gives the inequality, and the second derivatives of $\varphi$ come from a commutator. In several variables the boundary of $\Omega$ makes difficulties, and weights that grow fast there remove them.

## Goals

After this chapter you can:

- find the adjoint of a closed operator, and explain how an inequality for it gives a solution;
- compute minimal solutions of $\bar\partial u = f$ on the plane, the disc and the ball;
- derive the basic identity, and explain the three weights in Hörmander's proof;
- use Hörmander's theorem with a weight of your choice, also for forms of higher degree and for weights with poles;
- force a solution to be 0 at a point, and build holomorphic functions in this way.

## Prerequisites

From Chapter 1 we use @prop:hsev-dbar, @prop:hsev-mean, @eq:hsev-mean and @eq:hsev-l2-mean. From Chapter 2 we use:

- the Cauchy transform @eq:hart-transform and the equation on a polydisc, @cor:hart-polydisc;
- in examples @prop:hart-punctured and @thm:hart-extension.

From Chapter 4 we use @prop:plsh-levi-form, @prop:plsh-operations, @prop:plsh-calculus, @ex:plsh-standard and above all @thm:plsh-exhaustion.

N7 gives these results:

- for Hilbert spaces @thm:hilb-decomposition, @prop:hilb-perp-perp, @thm:hilb-riesz-frechet and @def:omap-closed-operator;
- for weak limits @prop:wtop-sequential and @cor:wtop-lower-semicontinuous;
- for distributions @def:lcvx-derivative, @prop:lcvx-function-determined, @prop:lcvx-solve and @thm:lcvx-mollifier-density.

From N6 we use @thm:mct-monotone, @thm:mct-fatou, @thm:mct-dominated, @thm:lsp-riesz-fischer, @prop:lsp-mollify, @thm:cvar-polar and Fubini's theorem. G4 gives @lem:pou-compact-exhaustion and @prop:pou-cutoff, and N5 gives @thm:laur-riemann-removable for one exercise.

The inner product $(g, f)$ of functions is linear in $f$. As before, $\Delta$ is the unit disc, $B_n$ the unit ball and $\lambda$ the Lebesgue measure. The program is in `examples/N15/dbar/`.
