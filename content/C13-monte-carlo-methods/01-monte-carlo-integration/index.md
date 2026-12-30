---
title: Monte Carlo integration and the central limit theorem
---

To compute an integral, draw random points, evaluate the function at them, and take the mean. This chapter studies this crude estimator with care. We prove when it converges, how large its error is, how to give an interval with a known coverage, and when to stop. We also prove that no deterministic rule can match its rate on all Lipschitz functions in many dimensions. Last, we prove that no linear random rule beats its rate on all functions of variance 1.

::: figure fig:mcin-opening {fig=c13-mcin-opening width=0.5}
One thousand uniform points in the unit square, drawn with a fixed seed. The points inside the quarter disc $x^2 + y^2 \le 1$ are filled, and the points outside are hollow. The fraction of filled points estimates the area of the quarter disc.
:::

## Goals

After this chapter you can:

- write an integral as a mean $\theta = \pi(f)$, estimate it by the crude estimator, and prove that the estimator converges almost surely when $f \in L^1(\pi)$;
- build the interval $\hat{\theta}_n \pm z s_n/\sqrt{n}$, prove that its coverage tends to $1 - a$, and bound the error of the coverage by the theorem of Berry and Esseen;
- choose $n$ for a given error and confidence by Chebyshev's and Hoeffding's inequalities, and prove the bound of the median of means;
- compare two estimators by their work-normalized variance, and find the cost of a rare event;
- prove that every deterministic rule with $n$ nodes has an error of at least $c_d n^{-1/d}$ on the Lipschitz functions of $d$ variables;
- prove that every linear random rule has an error of at least $n^{-1/2}$ on the functions of variance at most 1;
- use a sequential stopping rule, and say why a small first sample makes it fail.

## Prerequisites

From P1 you need the crude [[monte-carlo-estimator|Monte Carlo estimator]] and its error (@def:monte-carlo-estimator, @thm:monte-carlo-error). You also need the [[variance|variance]] of a sum of independent variables (@thm:variance-of-sum), and the inequalities of Chebyshev and Hoeffding (@thm:chebyshev-inequality, @thm:hoeffding). From P3 you need the strong law of large numbers (@prop:slaw-iid-truncation), the central limit theorem (@thm:chf-clt). You also need [[slutsky-lemma|Slutsky's lemma]] (@thm:wconv-slutsky), the portmanteau theorem (@thm:wconv-portmanteau) and the [[berry-esseen-theorem|theorem of Berry and Esseen]] (@thm:lind-berry-esseen). @sec:mcin-dimension compares with the quadrature rules of C1 Chapter 6, and it uses the [[midpoint-rule|midpoint rule]] of N1.
