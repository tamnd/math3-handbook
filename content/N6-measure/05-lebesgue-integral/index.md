---
title: "The Lebesgue integral"
---

A simple function takes a few values, each on a measurable set. Its area is easy: each value times the measure of the set where the function takes it. In @fig:lint-opening the simple function takes four values under the graph of $f$, and each level has its own colour. The top level has the height $2$ and lies over a set of measure about $0.56$, so it adds about $1.11$ to the area. The four levels together give about $3.76$, while the area under $f$ is about $4.44$. Chapter 4 showed that such staircases rise to $f$. This chapter lets them rise, and calls the limit of their areas the integral of $f$.

::: figure fig:lint-opening {fig=n6-lint-opening width=0.9}
The function $f(x) = 1 + \sin(3x)/2 + x/4$ on $[0, 3]$ and the simple function $\varphi = \frac12 \lfloor 2f \rfloor$ under it. Each value of $\varphi$ has its own colour, and its set is a union of intervals. The area under $\varphi$ is the sum of the four values times the measures of their sets, about $0.5 \cdot 0.46 + 1 \cdot 1.11 + 1.5 \cdot 0.87 + 2 \cdot 0.56 \approx 3.76$.
:::

The integral of a simple function is a finite sum, and it does not depend on how we write the function (@sec:lint-simple). The integral of a measurable $f \ge 0$ is the supremum of the integrals of the simple functions below $f$, and any increasing sequence of simple functions that tends to $f$ reaches it (@sec:lint-nonnegative). Against counting measure the integral is a sum, and against a point mass it is a value (@sec:lint-examples). A function of both signs is the difference of its positive and negative parts, and it is integrable when $\int |f| < \infty$ (@sec:lint-integrable). The new integral agrees with the Riemann integral of N1 and with the integral of N3, and it is more strict about improper integrals (@sec:lint-riemann). Last, the integral over a set behaves well under translations and dilations, and small sets carry a small part of it (@sec:lint-functional). The Link section shows that the expectation of P1 is this integral.

## Goals

After this chapter you can:

- compute the integral of a simple function from any of its forms;
- define the integral of a measurable $f \ge 0$, and compute it from an increasing sequence of simple functions;
- write sums of series and weighted sums as integrals against counting measure and point masses;
- decide whether a function is integrable, and use linearity, $|\int f| \le \int |f|$ and Markov's inequality;
- show that a Riemann integrable function has the same Lebesgue integral, and tell absolutely convergent improper integrals from the others;
- use the integral over a set, its behaviour under translations and dilations, and its absolute continuity.

## Prerequisites

From Chapter 2 you need measures and their continuity (@def:salg-measure, @thm:salg-continuity) and the counting and Dirac measures (@ex:salg-measure-examples). From Chapter 3 you need Lebesgue measure (@def:omeas-lebesgue-measure) and its behaviour under translations and dilations (@prop:omeas-translate-line, @prop:omeas-dilation). From Chapter 4 you need measurable functions (@def:mfn-measurable, @thm:mfn-operations), simple functions (@def:mfn-simple) and their staircases (@thm:mfn-simple-approx), and changes on a null set (@prop:mfn-ae-change). From N1 you need the Riemann integral (@def:riemann-integral) and improper integrals (@def:improper-integral). From N3 you need Lebesgue's criterion (@thm:leb-criterion).
