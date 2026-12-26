---
title: Summary
---

- A test is best under several conditions if it rejects where $f_0 > \sum_i k_i f_i$ (@thm:umpt-generalized). A least favorable mixture reduces a large hypothesis to one law (@thm:umpt-least-favorable).
- In a one-parameter exponential family the best test for "$\theta$ is between $\theta_1$ and $\theta_2$" rejects inside an interval (@thm:umpt-equivalence).
- Against two sides no UMP test exists. The UMPU test has two cuts with the conditions @eq:umpt-two-sided (@thm:umpt-two-sided). Equal tails can give a biased test.
- Other parameters are removed by conditioning on a complete statistic (@thm:umpt-neyman-structure, @thm:umpt-umpu-nuisance). Examples are the t test (@prop:umpt-t), and Fisher's test with a draw at the cut (@prop:umpt-fisher).
- An invariant test is a function of a maximal invariant (@prop:umpt-maximal-invariant). The F test is UMP invariant (@thm:umpt-f-test).
- Best tests give the most accurate confidence sets (@thm:umpt-accurate), and by Pratt's identity the least mean length (@prop:umpt-pratt).
- The least sum of the two errors is $1 - d_{TV}(P, Q)$. The affinity bounds it from both sides (@prop:umpt-affinity-bounds). With a fixed size the second error falls like $e^{-n D(P \Vert Q)}$ (@thm:umpt-stein).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\phi$ | test: the chance of a rejection for given data | @sec:umpt-opening |
| $\phi^*$ | best test | @sec:umpt-generalized |
| $\beta(\theta)$ | power function | @sec:umpt-unbiased |
| $\psi_a$ | window on the scale of probabilities | @sec:umpt-one-sided |
| $\rho(P, Q)$ | affinity | @sec:umpt-hellinger |
| $H(P, Q)$ | Hellinger distance | @sec:umpt-hellinger |
| $\beta_n(\alpha)$ | least second error with the size $\alpha$ | @sec:umpt-hellinger |
