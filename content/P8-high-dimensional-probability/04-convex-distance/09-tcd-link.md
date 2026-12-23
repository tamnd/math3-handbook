---
title: Talagrand's inequality in D4
---

## Finite products and graphs {#sec:tcd-d4-link link=D4}

D4 Chapter 7 proves [[talagrand-inequality|Talagrand's inequality]] for finite products (@thm:expo-talagrand). There the [[convex-distance|convex distance]] is defined as the distance from $0$ to the hull of the patterns, which is @eq:tcd-hull here. The induction is the same. In a finite product all functions are measurable, so @lem:tcd-measurable and the step to Borel sets are not necessary.

The applications there are to a [[certifiable-function|certifiable function]] of a random graph (@def:expo-certifiable). It takes integer values, and $f(x) \ge s$ is certified by $s$ coordinates. If it also changes by at most $1$ with each coordinate, then @eq:tcd-weights holds with $\alpha_i(x) = 1$ on a certificate for the value $f(x)$. So $\lvert \alpha(x) \rvert^2 \le f(x)$, and @prop:tcd-self contains @thm:expo-certifiable.

The number of the edges of a random graph is a function of this kind, and so is the length of the longest increasing subsequence. A weight that is not $0$ or $1$, as in @thm:tcd-tour, does not occur for certifiable functions.
