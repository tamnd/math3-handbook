---
title: "Ergodicity, weak mixing and mixing"
---

Pour milk into a cup of coffee and stir. Soon each spoonful has the same share of milk. If you only turn the cup, the milk goes around and stays one white spot for ever. @fig:wmx-opening shows two maps of the torus that do these two things. Both keep the area, and both are ergodic. What is the difference?

::: figure fig:wmx-opening {fig=n16-wmx-opening width=0.95}
A disc after $0$, $2$, $4$ and $8$ steps. Above: the cat map, with $4000$ points of the disc in the last square. Below: a translation of the torus.
:::

This chapter compares the set $T^{-n}B$ of the points that are in $B$ at time $n$ with a set $A$ of starting points. Ergodicity says that on average over $n$ the two sets are independent. Mixing says that they become independent as $n$ grows. Between the two lies weak mixing, where independence holds at almost all times. It is the property that passes to products and to several times at once, and the proof of Szemerédi's theorem in Chapter 11 needs it.

## Goals

After this chapter you can:

- decide from a matrix if a Markov shift or a toral map is ergodic or mixing;
- use five forms of weak mixing, and find the eigenfunctions that prevent it;
- find the limit of averages along several powers of a map;
- build Chacon's map by cutting and stacking, and prove that it is weakly mixing and not mixing;
- compute correlations exactly and by samples.

## Prerequisites

From Chapter 1 you need systems and their examples (@def:mps-system, @thm:mps-toral, @def:mps-markov), the operator $U_T$ (@def:mps-koopman) and the forms of ergodicity (@thm:mps-ergodic-forms). From Chapter 2 you need the towers of Rokhlin (@thm:prc-rokhlin), and from Chapter 3 the mean ergodic theorem (@thm:bkh-von-neumann). N6 gives the uniqueness theorem for finite measures (@thm:salg-uniqueness) and Fubini's theorem (@thm:fub-fubini), and N7 gives compact operators and the spectral theorem for them (@prop:fred-ideal, @thm:cst-spectral). A1 and A2 have the theorem of Perron and the irreducible and primitive matrices (@thm:perron-positive, @def:man-irreducible, @def:man-primitive). P1 has the stationary law of a Markov chain (@thm:stationary-exists-unique), and P3 has the approximation by a finite part (@lem:indep-approximation).

In this chapter $(X, \mathcal{B}, \mu, T)$ is a system, so $\mu(X) = 1$. No theorem here needs an invertible map or a standard space, unless we say so. We write $U$ for $U_T$ when there is only one map. All functions in $L^2 = L^2(\mu)$ are complex, and $\langle f, g \rangle = \int f \overline{g} \, d\mu$.
