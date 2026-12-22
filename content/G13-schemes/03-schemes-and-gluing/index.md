---
title: Schemes and gluing
---

Take the fraction $3/5$ and reduce it modulo small primes. Modulo $2$ it is $1$, modulo $3$ it is $0$, and modulo $7$ it is $2$, since $5 \cdot 2 = 10 = 3$ there. Modulo $5$ the denominator is $0$, and there is no answer in $\mathbb{F}_5$. G7 has a name for this answer over a field: it is the point at infinity of the projective line. So the fraction $3/5$ is a path that passes one point over each prime number, and at $5$ it passes through $\infty$ (@fig:schm-opening).

::: figure fig:schm-opening {fig=g13-schm-opening width=0.95}
The projective lines over $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{F}_5$ and $\mathbb{F}_7$, each with its points $0, 1, \dots, p - 1$ and $\infty$. The path of a rational number passes its remainders. The paths of $0$ and $2$ meet over $2$, and the path of $3/5$ meets the path of $\infty$ over $5$.
:::

The path lives in one space, the projective line over $\mathbb{Z}$. What is this space, when there is no field and there are no lines through an origin?

In this chapter we glue it from two copies of the affine scheme $\operatorname{Spec}\mathbb{Z}[t]$. A space that is glued from affine schemes is a scheme. Most schemes have too few global functions to be affine, so we learn to work with the pieces, and to show that an answer does not depend on the choice of the pieces. At the end the varieties of G7 are a part of this world.

## Goals

After this chapter you can:

- glue schemes from pieces, and check the condition on the triple overlaps;
- construct $\mathbb{P}^n$ over any ring, and find its points with values in a local ring;
- prove a property for all affine open sets when you know it for one cover;
- tell reduced, irreducible and integral schemes apart, and compute a function field;
- decide with global functions whether a scheme is affine;
- pass from a variety of G7 to its scheme and back.

## Prerequisites

You need Chapters 1 and 2 of this book: gluing of locally ringed spaces, the open set $X_f$, the structure sheaf of $\operatorname{Spec} A$ and maps to an affine scheme. From A7 you need [[noetherian-ring|Noetherian rings]], [[reduced-ring|reduced rings]] and the [[generic-point|generic points]] of a spectrum. From G7 you need projective space and the [[prevariety|prevarieties]] of Section 12.4. The lists with labels are in @sec:g13-recall.
