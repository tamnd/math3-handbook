---
title: "The mean and pointwise ergodic theorems"
---

Write a number between $0$ and $1$ in base $2$ and count. What share of the first $N$ digits is $1$? For $\frac13 = 0.010101\ldots$ the share tends to $\frac12$, and for $\frac17 = 0.001001\ldots$ it tends to $\frac13$. @fig:bkh-opening shows two more numbers. For the digits of $\sqrt2 - 1$ the share seems to settle near $\frac12$. The fourth number has blocks of ones and zeros that double in length, and its share moves up and down for ever. Which of these is the usual case? If you choose a number at random, does the share have a limit, and which one?

::: figure fig:bkh-opening {fig=n16-bkh-opening width=0.95}
The share of the digit $1$ among the first $N$ binary digits of four numbers, for $N$ up to $10^4$ on a logarithmic scale.
:::

The digits are read off by the doubling map, and the share is an average along an orbit. So this is a question about one system and one function. The ergodic theorems answer it for each system and each integrable function: for almost every point the average has a limit, and the limit is the conditional expectation on the invariant sets. In an ergodic system this is the integral, for almost every starting point.

## Goals

After this chapter you can:

- prove the mean ergodic theorem for a contraction of a Hilbert space, and use it to find many large returns;
- prove the maximal ergodic theorem and the pointwise ergodic theorem;
- find the limit of the averages of a system that is not ergodic;
- show that almost every number is normal, and find the exponent of the logistic map;
- prove the subadditive ergodic theorem and apply it to products of random matrices;
- say how fast averages converge, and for which functions the rate is $\frac1N$;
- compute averages and a top Lyapunov exponent, and say what the numbers do not show.

## Prerequisites

You need systems, the operator $U_T f = f \circ T$ and ergodicity from Chapter 1 (@def:mps-system, @def:mps-koopman, @thm:mps-ergodic-forms), and syndetic sets from Chapter 2 (@def:prc-syndetic). From N6 you need the convergence theorems (@thm:mct-monotone, @thm:mct-fatou, @thm:mct-dominated). From N7 you need the orthogonal decomposition of a Hilbert space (@thm:hilb-decomposition), the adjoint (@def:sptr-hilbert-adjoint) and weakly convergent subsequences (@prop:wtop-sequential). From P3 you need the conditional expectation $\mathbb{E}[f \mid \mathcal{G}]$ and its rules (@thm:cexp-properties).

In this chapter $(X, \mathcal{B}, \mu, T)$ is a system, so $\mu(X) = 1$. It need not be invertible, standard or ergodic. We say so where a statement needs more. Functions are real or complex. For a complex $f$ the conditional expectation is taken for the real part and the imaginary part.
