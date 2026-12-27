---
title: The Ohsawa-Takegoshi extension theorem
---

Take a pseudoconvex set $\Omega \subseteq \mathbb{C}^{n-1} \times D(0, R)$ and a holomorphic function $f$ on the slice $\Omega'$ where $z_n = 0$, as in @fig:otex-problem. Chapter 6 extends $f$ to $\Omega$. How large must the extension be? The answer is a theorem with a sharp constant: some extension $F$ satisfies
$$ \int_\Omega \lvert F \rvert^2 e^{-\varphi} \, d\lambda \le \pi R^2 \int_{\Omega'} \lvert f \rvert^2 e^{-\varphi} \, d\lambda . $$ {#eq:otex-goal}
The number does not depend on the shape of $\Omega$ or on the weight $\varphi$, which can be any plurisubharmonic function.

::: figure fig:otex-problem {fig=n15-otex-problem width=0.8}
A set $\Omega$, its slice $\Omega'$ and the values that we look for. The function $f$ is given on the slice only.
:::

For the proof we use Hörmander's theorem with two weights and two functions of one variable that fit together. Then we choose special $\varphi$ and get theorems on Bergman kernels, on the poles of plurisubharmonic functions and on integrals of $e^{-\varphi}$.

## Goals

After this chapter you can:

- state the extension theorem, and compute its constant for discs and annuli;
- explain the role of the two weights and of the pole on the slice in the proof;
- bound a Bergman kernel from below;
- approximate a plurisubharmonic function by logarithms of holomorphic functions, and prove Siu's theorem;
- find Lelong numbers and multiplier ideals in examples;
- show that the Bergman kernels of the slices of a pseudoconvex set vary plurisubharmonically.

## Prerequisites

From the earlier chapters we use:

- Chapter 1: @prop:hsev-mean, @eq:hsev-l2-mean, @eq:hsev-l2-bound and @thm:hsev-montel;
- Chapter 4: @prop:plsh-subharmonic with @eq:plsh-derivative and @eq:plsh-regular, @prop:plsh-calculus, @eq:plsh-levi-chi, @prop:plsh-operations, @thm:plsh-exhaustion;
- Chapter 5: @lem:dbar-levi-norm, @def:dbar-minimal, @thm:dbar-hormander, @thm:dbar-singular, @thm:dbar-smooth, @lem:dbar-vanish;
- Chapter 11: @thm:berg-kernel, @thm:berg-transform, @prop:berg-weight, @eq:berg-annulus.

Sections 12.7 and 12.8 also use @def:aset-analytic, @cor:wprp-families, @thm:wprp-noetherian, @cor:ochr-calculus, @lem:lvpb-jet and @cor:acmp-embeds.

From N6 we use @thm:mct-monotone, @thm:mct-fatou and @prop:lsp-mollify. From N5 we use @thm:harm-dirichlet-disc, @thm:harm-harnack, @thm:harm-harnack-principle and @thm:rmt-riemann-mapping.

As before, $D(a, r)$ is a disc, $\Delta = D(0, 1)$, $B(a, r)$ is a ball, and $\lambda$ is the Lebesgue measure. The programs are in `examples/N15/extension/`.
