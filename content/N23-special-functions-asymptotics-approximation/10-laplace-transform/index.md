---
title: "The Laplace transform and operational calculus"
---

A bead slides down a curve without friction. If it starts higher, it has a longer way and it becomes faster. Is there a curve for which the time of the descent is the same from every height? Niels Henrik Abel asked the general question: the time is known for each height, and we look for the curve. This is an equation for a function under an integral. The Laplace transform turns it into a division, and one line gives the answer. @fig:lopc-abel shows the curve.

::: figure fig:lopc-abel {fig=n23-lopc-abel width=0.8}
The curve of equal time of descent, $x = a(\varphi + \sin\varphi)$, $y = a(1 - \cos\varphi)$ for $0 \le \varphi \le \pi$, with $a = 1$. Four beads start from rest at the heights $2$, $1.4$, $0.5$ and $0.1$ (large points). The small points show each bead after $\frac14$, $\frac12$ and $\frac34$ of the time of descent. All four reach the lowest point at the same moment.
:::

The [[laplace-transform]] of a function $f$ on $[0, \infty)$ is $F(s) = \int_0^\infty e^{-st} f(t) \, dt$. The first volume on differential equations uses it as a machine: a table turns a linear equation into algebra, and the same table turns the algebra back into a function. Two questions stay open there. Does $F$ determine $f$? And how do we get $f$ from an $F$ that is not in the table?

This chapter proves that $F$ determines $f$, even from its values at the points $1, 2, 3, \dots$ Then it goes from $F$ back to $f$ in four ways. The first is an integral over a vertical line in the plane. The second uses the derivatives of $F$ at real points, and it leads to a theorem on functions whose derivatives have alternating signs. The third gives the behavior of $f(t)$ for large $t$ from the behavior of $F(s)$ near a single point. The last bends the line to the left and gives ten correct digits with 24 values of $F$. Between them stands Abel's equation, with integrals of order $\frac12$, and the calculus of Heaviside, who divided by $\frac{d}{dt}$ before there was a proof that this is allowed.

## Goals

After this chapter you can:

- find the half-plane in which a Laplace transform converges, also if it does not converge absolutely;
- prove that a transform determines its function, and use this to compute integrals;
- take the transform of a convolution, and find limits of $f$ from $F$ or the reverse where this is allowed;
- invert a transform with an integral over a line, with residues, and with an integral around a cut;
- approximate $f$ from the derivatives of $F$ at real points, and say how large the error is;
- recognize a completely monotone function and find its measure;
- compute with integrals of order $\alpha$, and solve Abel's equation;
- solve the heat equation in a half-line with a hot end;
- read the behavior of $f$ for large times from the singularity of $F$ at 0;
- compute an inverse transform to ten digits, and say when the method fails.

## Prerequisites

From N1 you need the integral of $e^{-x^2}$ (@thm:gaussian-integral). From N3 you need functions of [[bounded-variation]], their products (@exr:bv-algebra) and the decomposition of Jordan (@thm:bv-jordan), the second mean value theorem (@prop:bv-second-mean-value), and the theorem that the moments determine a continuous function (@prop:sw-moments). From N4 you need the table of transforms and the rule for derivatives (@def:lsys-laplace), and the series of $J_0$ (@def:frob-bessel).

From N5 you need the theorems of Weierstrass and Liouville (@thm:cif-weierstrass, @thm:cif-liouville), the [[identity-theorem]] (@thm:cif-identity), the residue theorem (@thm:res-residue-theorem) and Jordan's lemma (@thm:res-jordan-lemma), the binomial series (@prop:cps-binomial) and the formula for the [[beta-function]] (@prop:gz-beta-gamma). From N6 you need the theorems on limits under an integral (@thm:mct-monotone, @thm:mct-dominated, @thm:mct-parameter-derivative) and the theorems of Tonelli and Fubini (@thm:fub-tonelli, @thm:fub-fubini). You also need convolutions (@prop:fub-convolution-l1), Lebesgue-Stieltjes measures (@thm:omeas-stieltjes) and the fundamental theorem for the Lebesgue integral (@thm:ldiff-ftc). From N8 you need the lemma of Riemann and Lebesgue (@thm:ftr-riemann-lebesgue), Fourier inversion (@thm:ftr-inversion) and the integral of $\frac{\sin u}{u}$ (@prop:ftr-dirichlet-integral).

From Chapter 1 of this volume you need the definition of $\operatorname{erfc}$ (@def:gmfn-erf), and from Chapter 2 the trapezoidal rule on the whole line (@thm:eums-trapezoid-line). From Chapter 5 you need the theorem on loop integrals (@thm:asxp-loop), and from Chapter 8 the lemma on convergent subsequences of monotone functions (@lem:opol-selection). No proof uses Chapters 3, 4, 6, 7 or 9.

For $x > 0$, $\ln x$ is the natural logarithm. For complex $z \ne 0$, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ is the principal logarithm with $-\pi < \operatorname{Arg} z \le \pi$, and $z^a = e^{a \operatorname{Log} z}$. In particular $\sqrt z = z^{1/2}$ has a nonnegative real part. The *slit plane* is $\mathbb{C} \setminus (-\infty, 0]$. Integrals are integrals of Lebesgue, and a function on $[0, \infty)$ is 0 for $t < 0$ where a formula needs it there.
