---
title: "Janson's inequality and the clique number of G(n, 1/2)"
---

The graph $G(100, 0.03)$ holds $\binom{100}{3} \cdot 0.03^3 \approx 4.37$ triangles on average. How likely is it to hold none? If the $161700$ triples were independent, the answer would be $e^{-4.37} \approx 0.0127$. A program finds about $0.0190$. The triples are not independent: two triangles that share an edge are more likely together, and this makes "no triangle" more likely too.

::: figure fig:jsn-opening {fig=d4-jsn-opening width=1}
The probability that $G(100, p)$ has no triangle, against $pn$, for $p = 0.003, 0.006, \dots, 0.03$. Each dot is the fraction of $20000$ samples with no triangle (seed 2026). The curve is $e^{-\mu}$ with $\mu = \binom{100}{3} p^3$. At $pn = 1.5$ the dot is at $0.5894$ and the curve at $0.5794$; at $pn = 3$ they are at $0.0190$ and $0.0127$.
:::

Chapter 8 gave a lower bound for such a probability: the events "the triple spans a triangle" are increasing, so by Harris's inequality "no triangle" is at least as likely as for independent events. This chapter proves an upper bound of the same shape. S. Janson found it in 1990 [@janson1990]: when the dependent pairs carry little weight, the probability that none of the events occurs is close to $e^{-\mu}$, where $\mu$ is the mean number of events that occur.

The chapter proves Janson's inequality and its extended form, and it finds the Poisson limits of counts by Brun's sieve. It then turns to $G(n, 1/2)$. The clique number is less than its typical value with a probability that is exponentially small in $n^{2 - o(1)}$. This bound gives the chromatic number of $G(n, 1/2)$, a theorem of B. Bollobás. The last sections treat random sets of integers with no progression of length $3$ and the upper tail.

## Goals

After this chapter you can:

- compute the sums $\mu$ and $\Delta$ for a family of events $\{B_i \subseteq R\}$, and bound the probability that no event occurs from both sides;
- prove Janson's inequality by the argument of Boppana and Spencer, and its extended form by a random subfamily;
- prove a Poisson limit by Brun's sieve, as for the copies of a strictly balanced graph at its threshold;
- prove that $\omega(G(n, 1/2)) < k_0 - 3$ has a probability at most $e^{-n^{2 - o(1)}}$;
- prove that $\chi(G(n, 1/2)) = (1 + o(1)) \, n / (2 \log_2 n)$ whp;
- estimate these probabilities by a program, and compare them with the bounds.

## Prerequisites

From P1: the [[poisson-distribution|Poisson law]] (@def:poisson), the [[total-variation-distance|total variation distance]] (@def:total-variation) and the union bound (@thm:union-bound). From D1: [[clique|cliques]] and [[independent-set|independent sets]] (@def:col-clique-independent), the [[chromatic-number|chromatic number]] (@def:chromatic-number), [[inclusion-exclusion|inclusion-exclusion]] (@thm:inclusion-exclusion) and the Bonferroni inequalities (@thm:bonferroni). From Chapter 3: the sum $\Delta$ over dependent pairs (@def:smm-delta, @prop:smm-variance-indicators) and the clique number of $G(n, 1/2)$ (@thm:smm-clique-two-point). From Chapter 4: the [[binomial-random-graph|random graph]] $G(n, p)$ (@def:gnp-model), [[strictly-balanced-graph|strictly balanced graphs]] (@def:gnp-balanced) and factorial moments (@prop:gnp-factorial-moments). From Chapter 8: [[up-set|up-sets]] (@def:corr-up-set) and [[harris-inequality|Harris's inequality]] (@thm:corr-harris, @cor:corr-harris-product).
