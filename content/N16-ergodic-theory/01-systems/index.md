---
title: "Measure-preserving systems and examples"
---

Take the number $0.1$, double it, and drop the integer part. Do this again and again. A computer says that the orbit reaches $0$ after $55$ steps and stays there. By hand you find $\frac{1}{10}, \frac15, \frac25, \frac45, \frac35$ and then $\frac15$ again, so the orbit runs through four points for ever. @fig:mps-opening shows both answers. Which one is right, and what does either of them say about the orbit of another number?

::: figure fig:mps-opening {fig=n16-mps-opening width=0.95}
The first $70$ steps of $x \mapsto 2x \bmod 1$ from $0.1$. Above: in floating point the orbit follows the true one for about $50$ steps, and it is $0$ from step $55$ on. Below: the exact orbit of $\frac{1}{10}$ has the period $4$ from its second point on.
:::

Two starting points that a computer cannot tell apart have different orbits. So this book does not ask where a point goes. It asks how large the set of the points is that arrive in a given place, and this size does not change with time. A map with this property is a measure-preserving map. This chapter defines these maps, builds the examples that come back in all later chapters, and says when a system cannot be split into two parts.

## Goals

After this chapter you can:

- prove that a map keeps a measure, from a few sets or from Fourier coefficients;
- build rotations, toral maps, Bernoulli shifts and Markov shifts, and say which of them are invertible;
- find and test an invariant density with the transfer operator;
- make new systems by products, skew products and factors, and make a system invertible;
- read invertibility and ergodicity from the operator $f \mapsto f \circ T$;
- prove in five ways that a system is ergodic or not;
- compute exact orbits and invariant densities.

## Prerequisites

From N6 you need image measures (@def:mfn-image, @prop:lint-translation), the uniqueness theorem for finite measures (@thm:salg-uniqueness), Tonelli's theorem (@thm:fub-tonelli) and the change of variables (@thm:cvar-change-of-variables). The theorem of Riesz (@thm:rmk-riesz) and Lusin's theorem (@prop:rmk-lusin) are used for standard spaces. From N3 you need the theorem of Stone and Weierstrass (@thm:sw-stone-weierstrass, @thm:sw-complex), and from P3 the extension theorem (@thm:indep-kolmogorov-extension) and the zero-one law (@thm:indep-kolmogorov-01) of Kolmogorov. N10 has the shift (@def:symb-shift), cylinders (@def:symb-cylinder) and the cat map (@def:sst-cat-map).

Lebesgue measure is $m$, on $[0, 1)$, on the line and on the torus $\mathbb{T}^d = \mathbb{R}^d / \mathbb{Z}^d$. A null set is a set of measure $0$.
