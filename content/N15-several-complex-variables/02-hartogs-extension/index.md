---
title: The Hartogs extension phenomenon
---

In the plane it is easy to build a holomorphic function with one bad point. The function $\frac1z$ is holomorphic everywhere except at 0, and no choice of a value at 0 repairs it.

Try the same with two variables $z$ and $w$. You want a function that is holomorphic on $\mathbb{C}^2$ except at the origin. The formula $\frac1z$ is bad on the whole line $z = 0$. The formula $\frac{1}{z^2 + w^2}$ is bad on two lines, and $\frac{1}{z - w^2}$ on a curve. In @fig:hart-poles each bad curve that enters the small ball leaves it again, and goes on to the edge of the picture.

::: figure fig:hart-poles {fig=n15-hart-poles width=0.95 panels=2}
Left: in the plane one pole fits into a hole. Right: the real part of $\mathbb{C}^2$ with the poles of $\frac1z$, of $\frac{1}{z - w^2}$ and of $\frac{1}{z - w}$. Each of these curves runs through the hole and leaves it.
:::

Maybe we have not found the right formula yet. Or maybe there is none. This chapter proves that there is none. If a function of two or more variables is holomorphic around a hole, then it is holomorphic in the hole too: the values around it fix a unique extension. Hurwitz showed this for $\mathbb{C}^2 \setminus \{0\}$ in 1897, and Hartogs generalized it in 1906.

The first proof uses Cauchy's formula on circles that go around the hole. The second one uses the equation $\bar\partial u = f$. In the plane a solution with compact support is rare. In two or more variables there is one whenever $f$ has compact support and satisfies the condition $\bar\partial f = 0$. This difference closes the hole.

At the end the hole comes back. On $\mathbb{C}^2$ without the origin there is an equation $\bar\partial u = f$ with $\bar\partial f = 0$ and no solution. So the hole does not show in the holomorphic functions, but it shows in the equation.

## Goals

After this chapter you can:

- extend a function from a Hartogs figure by one integral over a circle, and compute the extension;
- expand a function on a Reinhardt domain in a Laurent series, and find the larger domain on which it converges;
- solve $\bar\partial u = f$ in the plane, and say when the solution has compact support;
- solve $\bar\partial u = f$ with compact support for $n \ge 2$, and prove the theorem on compact holes with it;
- decide whether a set can be removed: a point, a compact set, the zeros of a function, two equations;
- solve $\bar\partial u = f$ for forms on a polydisc;
- give a closed form on $\mathbb{C}^2 \setminus \{0\}$ that is not exact.

## Prerequisites

From Chapter 1 we use:

- @thm:hsev-equivalent, @thm:hsev-taylor, the geometric series @eq:hsev-geometric and the volume formula @eq:hsev-volume;
- @thm:hsev-identity, @thm:hsev-maximum, @thm:hsev-weierstrass and, for one exercise, @exr:hsev-hurwitz;
- the forms of type $(p, q)$ with @prop:hsev-dbar and @eq:hsev-compatible, and submanifolds, @def:hsev-submanifold.

N5 gives the theory for one variable:

- Cauchy's formulas: @prop:cint-green, @thm:cif-integral-formula, @prop:cif-integral-holomorphic, @prop:cif-mean-value, @prop:cif-trapezoid-error;
- zeros and singular points: @prop:cif-zeros-isolated, @thm:cif-identity, @thm:laur-laurent, @prop:laur-uniqueness, @thm:laur-riemann-removable, @thm:argp-argument-principle.

From N2 we use the orientation of a boundary, @thm:green-general. From G4 we use smooth cut-off functions, @prop:pou-cutoff. From N3 we use @cor:mcont-nearest-point and @thm:baire-category. From N6 we use @thm:mct-dominated, @thm:mct-parameter-continuity, @thm:mct-parameter-derivative, @thm:fub-fubini, @thm:cvar-polar and @prop:cvar-power-integrable.

As before, a *domain* is an open set that is connected and not empty, and $D(a, r)$ and $C(a, r)$ are the disc and the circle in the plane. For $z \in \mathbb{C}^n$ with $n \ge 2$ we often write $z = (z', w)$ with $z' \in \mathbb{C}^{n-1}$. The programs are in `examples/N15/hartogs/`.
