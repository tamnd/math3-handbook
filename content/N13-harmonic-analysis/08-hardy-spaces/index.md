---
title: "Hardy spaces and atomic decomposition"
---

The Hilbert transform does not map $L^1(\mathbb{R})$ into $L^1(\mathbb{R})$. For which integrable functions $f$ is $Hf$ integrable?

The block $1_{[0, 1]}$ is not one of them, because its transform decays only like $\frac{1}{\pi x}$. The difference $1_{[0, 1]} - 1_{[3, 4]}$ is one. The two tails cancel, and the transform decays like $\frac{1}{x^2}$ (@fig:hhs-opening).

::: figure fig:hhs-opening {fig=n13-hhs-opening width=0.95}
Left: the transforms of $f = 1_{[0, 1]}$ and of $f_3 = 1_{[0, 1]} - 1_{[3, 4]}$. Right: their absolute values for $x > 10$ on logarithmic scales, with the lines $\frac{1}{\pi x}$ and $\frac{3}{\pi x^2}$. The integral of $f$ is $1$, and the integral of $f_3$ is $0$.
:::

An integral $0$ is necessary, but it is not sufficient. The right space is the Hardy space $H^1$. It consists of the sums of simple pieces: each piece lives on a cube, has the integral $0$, and is not larger than its cube allows. This chapter proves that a maximal function decides if a function is in $H^1$, and on the line the Hilbert transform decides it too. The space $H^1$ has a dual space, and this is BMO.

## Goals

After this chapter you can:

- decide for simple functions if they are atoms, and write a function as a sum of atoms;
- prove that a Calderón-Zygmund operator maps $H^1$ to $L^1$, and say why a bound on atoms alone is not enough;
- cut an integrable function into atoms with its grand maximal function;
- prove that on the line $f \in H^1$ if and only if $f$ and $Hf$ are integrable;
- describe the bounded linear functionals on $H^1$ by functions of BMO;
- show that a product $E \cdot B$ is in $H^1$ if $\operatorname{div} E = 0$ and $\operatorname{curl} B = 0$;
- interpolate between $H^1$ and $L^2$;
- compute the norm of $Hf$ in $L^1$ for a step function, and dyadic atoms for a table.

## Prerequisites

You need Calderón-Zygmund operators on $L^1$ (@lem:hcz-extension, @thm:hcz-weak), the bounds of the maximal functions (@prop:ldiff-maximal-lp, @thm:hmx-dyadic, @thm:hmx-majorant) and the Poisson kernel (@prop:hmx-poisson). Section 8.6 uses BMO and its norms (@def:hbm-bmo, @cor:hbm-lp-norms), and Section 8.7 uses the Hardy-Littlewood-Sobolev inequality (@thm:hip-hls).

Functions have complex values unless the text says real. As in Chapter 7, $\ell(Q)$ is the side of a cube $Q$, $f_Q$ is the mean of $f$ over $Q$, and $rQ$ has the same center and $r$ times the side. A cube may be open or closed. The cube $Q^*$ is $2 \sqrt n \, Q$, and $g_t(x) = t^{-n} g(x / t)$. The letter $C$ is a constant that can change from line to line; the text says on what it depends.
