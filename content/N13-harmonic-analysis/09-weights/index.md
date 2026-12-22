---
title: "Weighted inequalities and $A_p$ weights"
---

On $L^2(\mathbb{R})$ the maximal function satisfies $\int (Mf)^2 \, dx \le C \int |f|^2 \, dx$. In many problems the measure is not $dx$ but $w(x) \, dx$ with a density $w \ge 0$. Then large values of $f$ are cheap in one place and expensive in another. For which $w$ does $\int (Mf)^2 \, w \, dx \le C \int |f|^2 \, w \, dx$ still hold?

The powers of $|x|$ are a first test. For $w = |x|^a$ on the line the inequality holds exactly for $-1 < a < 1$. With the exponent $4$ in place of $2$ it holds exactly for $-1 < a < 3$ (@fig:hwt-opening).

::: figure fig:hwt-opening {fig=n13-hwt-opening width=0.8}
The pairs $(p, a)$ for which the maximal function on the line is bounded on $L^p$ with the measure $|x|^a \, dx$. The limits $a = -1$ and $a = p - 1$ do not belong to the set. The points mark $a = \frac12$ and $a = 1$ for $p = 2$: the first is in the set, and the second is not.
:::

Muckenhoupt found one condition that decides this for all weights. For $p = 2$ it says that the product of the mean of $w$ and the mean of $\frac1w$ has one bound for all cubes. For $w = |x|^{1/2}$ the largest product is $\frac32$. This chapter proves that the condition is necessary and sufficient. It also proves that the same condition gives bounds for all Calderón-Zygmund operators, and that bounds for one exponent $p$ and all weights give the bounds for all other exponents.

## Goals

After this chapter you can:

- decide for a given weight if it satisfies the condition $A_p$, and compute the characteristic in simple cases;
- prove weak and strong bounds for the maximal function with a weight;
- prove the reverse Hölder property of these weights, and use it to change the exponent $p$;
- write a weight as a product of two weights of the class $A_1$, by the algorithm of Rubio de Francia;
- bound singular integrals on $L^p(w)$ by comparison with the maximal function;
- extend a bound for one exponent to all exponents and to sequences of functions;
- say how the norm of an operator grows with the characteristic of the weight;
- compute the characteristic of a table of numbers.

## Prerequisites

From Chapter 1 you need the comparison of balls and cubes (@eq:hmx-balls-cubes), stopping cubes (@eq:hmx-stopping), the maximal theorems for dyadic cubes and for Radon measures (@thm:hmx-dyadic, @thm:hmx-radon) and Kolmogorov's inequality (@prop:hmx-kolmogorov). From Chapter 2 you need @thm:hip-marcinkiewicz and @lem:hip-converse. Section 9.6 uses Calderón-Zygmund operators (@def:hcz-operator) and their maximal truncations (@thm:hcz-cotlar). Section 9.5 uses BMO at its end (@thm:hbm-john-nirenberg).

$Mf$ is the maximal function over balls with the center $x$. Functions have complex values unless the text says real. A cube $Q$ has sides parallel to the axes and the side length $\ell(Q)$. The mean of $f$ over $Q$ is $f_Q = \frac{1}{|Q|} \int_Q f \, dx$, and $rQ$ is the cube with the same center and $r$ times the side. A cube may be open or closed, because its boundary is a null set. The number $\omega_n$ is the measure of the unit ball, and $p' = \frac{p}{p - 1}$. The letter $C$ is a constant that can change from line to line; the text says on what it depends.
