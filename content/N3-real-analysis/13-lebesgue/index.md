---
title: Measure zero, Lebesgue's criterion and a first Lebesgue integral
---

Which bounded functions have a Riemann integral? N1 answered in special cases: continuous functions, monotone functions, Thomae's function. Dirichlet's function, which is $1$ on the rationals and $0$ on the irrationals, has none. The difference lies in the size of the set where the function is discontinuous. The rationals of $[0, 1]$ form an infinite and dense set, but they fit inside open intervals whose lengths add up to less than any $\varepsilon > 0$ (@fig:leb-opening). Sets with this property have measure zero.

::: figure fig:leb-opening {fig=n3-leb-opening width=0.85}
The first rationals of $[0, 1]$, listed as $q_1 = 0$, $q_2 = 1$, $q_3 = \frac12$, $q_4 = \frac13$, $q_5 = \frac23$, $q_6 = \frac14$ and so on, each with an open interval of length $\varepsilon / 2^{k}$ around $q_k$, for $\varepsilon = \frac12$. The intervals cover all the rationals of $[0, 1]$, and their lengths add up to $\varepsilon$.
:::

Henri Lebesgue proved in 1902 that a bounded function on $[a, b]$ is Riemann integrable exactly when its set of discontinuities has measure zero. N1 stated this criterion without proof (@rem:ri-lebesgue). This chapter proves it with the oscillation of a function and the compactness of $[a, b]$. The criterion decides all the examples of N1 at once. It also exposes the limits of the Riemann integral. There is a closed set with no interval whose indicator function has no integral. There are Cauchy sequences of step functions for the distance $\int |\varphi - \psi|$ that have no Riemann integrable limit.

The second half of the chapter builds a larger integral. We follow the method of Frigyes Riesz: increasing sequences of step functions define the upper functions, and differences of upper functions are the Lebesgue integrable functions. The only notion of size that we need is measure zero. Every Riemann integrable function is Lebesgue integrable, with the same integral. The chapter ends with the convergence theorems, stated, and the plan of the volume on measure and integration.

## Goals

After this chapter you can:

- decide whether a set of real numbers has measure zero, and prove that an interval does not;
- compute the oscillation of a function at a point, and use it to describe the points of continuity;
- prove Lebesgue's criterion for Riemann integrability, and use it to decide which functions are integrable;
- describe a fat Cantor set, and explain why its indicator function is not Riemann integrable;
- state properties that hold almost everywhere, and explain why the step functions are not complete for the distance $\int |\varphi - \psi|$;
- define the Lebesgue integral from step functions by the method of Riesz, and prove that it extends the Riemann integral.

## Prerequisites

From N1 you need partitions, upper and lower sums and the Riemann integral (@def:ri-partition, @def:lower-sum, @def:upper-sum, @def:refinement, @lem:ri-refinement, @def:riemann-integrable), Riemann's criterion (@thm:riemann-criterion) and the oscillation on a piece (@lem:ri-oscillation). You also need Riemann sums with a small mesh (@thm:riemann-sums-converge), Thomae's function (@prop:cont-thomae) and the discontinuities of monotone functions (@prop:monotone-discontinuities-countable). From the earlier chapters you need the Heine-Borel theorem (@thm:cpt-heine-borel), the Lebesgue number lemma (@thm:cpt-lebesgue-number) and the Cantor set (@def:cpt-cantor-set, @thm:cpt-cantor-set). You also need $F_\sigma$ sets (@def:baire-f-sigma, @thm:baire-continuity-points) and the incomplete $L^1$ distance on $C[0, 1]$ (@prop:cmpl-l1-incomplete).
