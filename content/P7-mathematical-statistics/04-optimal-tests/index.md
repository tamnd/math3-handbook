---
title: "Tests: the Neyman-Pearson lemma and uniformly most powerful tests"
---

Two machines have $10$ and $22$ failures in the same time. The usual comparison takes the sum $32$ as fixed and tosses a fair coin $32$ times in thought (@fig:umpt-two-machines). This chapter proves that this test, with a draw at the cut, is the best one in a large class.

::: figure fig:umpt-two-machines {fig=p7-umpt-two-machines width=0.8}
The law of the number of failures of the first machine, given $32$ failures in all, if the machines are equally good. The filled bars are the values that are at most $10$. Their sum is $0.0251$. The tinted bars on the right are the values that are at least $22$.
:::

A test that beats all others at every alternative is rare. So we ask for the best test under a condition: the test must be unbiased, or it must respect a symmetry. At the end we ask how well any test can do, and how fast its error falls when the data grow.

## Goals

After this chapter you can:

- find a best test under several conditions with the generalized Neyman-Pearson lemma;
- test if a parameter lies in a small interval, and compute the power;
- compute an unbiased two-sided test, also for counts;
- remove an unknown parameter by conditioning on a complete statistic;
- find a maximal invariant, and explain why the F test is the best invariant test;
- turn a best test into a confidence set, and say what "best" does not promise;
- bound the errors of all tests between two laws with the affinity, and find the exponent with Stein's lemma.

## Prerequisites

Chapters 1 and 2: @def:smod-complete, @thm:smod-cumulants, @thm:smod-full-rank-complete, @thm:smod-basu, @thm:smod-conditional-family, @ex:smod-two-poisson, @ex:smod-normal-given-squares, @thm:dcsn-minimax. P2: @def:hyt-randomized, @thm:hyt-neyman-pearson, @thm:hyt-karlin-rubin, @prop:hyt-no-two-sided-ump, @thm:hyt-duality, @thm:sdist-normal-sample, @def:nlm-normal-linear-model, @def:nlm-noncentral-chi-squared, @prop:nlm-noncentral-mean, @thm:nlm-f-test. P3: @def:ldev-relative-entropy, @sec:ldev-uses, @eq:pexp-total-variation, @prop:slaw-iid-truncation. N1: @thm:intermediate-value. N6: @thm:fub-tonelli, @prop:lsp-jensen, @thm:lsp-holder, @thm:lsp-dense. N7: @thm:refl-l1-dual.

In this chapter $\varphi_0$ and $\Phi$ are the density and the distribution function of $N(0, 1)$, and $\phi$ is a test. The matrix $\mathbf{1}_n$ is the identity matrix, and $\mathbf{1}$ is the vector $(1, \ldots, 1)$. The numbers $z_\alpha$, $t_{r, \alpha}$ and $F_{q, r, \alpha}$ have the chance $\alpha$ to their right.

The programs are in `examples/P7/umptest/`.
