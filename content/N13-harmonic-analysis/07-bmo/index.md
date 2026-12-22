---
title: "BMO and the John-Nirenberg inequality"
---

The Hilbert transform is bounded on $L^p(\mathbb{R})$ for $1 < p < \infty$, but not for $p = \infty$. The block $1_{[0, 1]}$ has the bound $1$, and its transform $\frac1\pi \log \big| \frac{x}{x - 1} \big|$ has no bound. How large can $Hf$ be if $|f| \le 1$?

The logarithm is not bounded, but it is almost constant in another sense. The mean of $\log x$ over $(0, 1)$ is $-1$, and the mean distance from this value is $\frac2e = 0.7358$. Over $(0, \frac18)$ the mean falls to $-3.0794$. The mean distance from the new mean is $0.7358$ again (@fig:hbm-opening).

::: figure fig:hbm-opening {fig=n13-hbm-opening width=0.95}
The function $\log x$ on $(0, 1)$ (left) and on $(0, \frac18)$ (right), with its mean over the interval as a dashed line. The gray area between the graph and the mean, divided by the length of the interval, is $0.7358$ in both pictures.
:::

John and Nirenberg studied the functions for which the mean distance from the mean has one bound for all cubes. They form the space BMO. This chapter shows that singular integrals map bounded functions into BMO, and that BMO can take the place of $L^\infty$ in interpolation. It also shows that a function of BMO is never much worse than a logarithm.

## Goals

After this chapter you can:

- compute the mean oscillation of a function, and decide if the function is in BMO;
- prove the inequality of John and Nirenberg, and replace the mean by any norm of $L^p$ with $p < \infty$;
- define $Tf$ for a bounded function $f$ and a singular integral operator $T$, and prove that $Tf$ is in BMO;
- bound a function in $L^p$ by its sharp maximal function, and interpolate between $L^2$ and BMO;
- decide if a measure on the half-space is a Carleson measure, and use the embedding theorem;
- divide a product into three parts by frequency, and bound the paraproduct on $L^2$;
- prove that the commutator of a singular integral operator with a function of BMO is bounded, and decide for examples if it is compact;
- compute the dyadic seminorm of a table and the size of its level sets.

## Prerequisites

You need dyadic cubes and the dyadic maximal function (@prop:hmx-dyadic-cubes, @thm:hmx-dyadic) and the Poisson kernel with its maximal bound (@def:hmx-poisson, @thm:hmx-fatou). From Chapter 4 you need Calderón-Zygmund operators (@def:hcz-operator), their bounds (@thm:hcz-weak) and the formula with the kernel (@prop:hcz-kernel-formula). From Chapter 5 you need the pieces $\Delta_j f$ (@def:hlp-pieces). Section 7.8 also uses that compact operators form a closed ideal (@prop:fred-ideal).

Functions have complex values unless the text says real. A cube $Q$ has sides parallel to the axes and the side length $\ell(Q)$, and $f_Q = \frac{1}{|Q|} \int_Q f \, dx$. The cube $rQ$ has the same center and $r$ times the side. A cube may be open or closed, because its boundary is a null set. The letter $C$ is a constant that can change from line to line; the text says on what it depends.
