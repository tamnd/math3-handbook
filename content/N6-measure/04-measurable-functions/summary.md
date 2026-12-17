---
title: Summary
---

- A measurable map pulls measurable sets back to measurable sets (@def:mfn-measurable). For a real function it is enough to test the sets $\{f > t\}$ (@prop:mfn-test-sets). Continuous and monotone functions are Borel measurable (@prop:mfn-continuous-borel), and compositions of measurable maps are measurable (@prop:mfn-composition).
- On the extended real line $\overline{\mathbb{R}}$ (@def:mfn-extended-reals), sums, products, maxima and quotients of measurable functions are measurable (@thm:mfn-operations), and so are the supremum, infimum, lim sup, lim inf and pointwise limit of a sequence (@thm:mfn-limits).
- A simple function has a standard form $\sum a_i \mathbf{1}_{A_i}$ with distinct values and disjoint sets (@def:mfn-simple). Each measurable $f \ge 0$ is the increasing limit of the staircases $\varphi_n = s_n \circ f$, uniformly where $f$ is bounded (@thm:mfn-simple-approx, @alg:mfn-staircase).
- For a complete measure, a change on a null set and a limit almost everywhere keep a function measurable (@prop:mfn-ae-change). Each Lebesgue measurable function is equal almost everywhere to a Borel measurable one (@prop:mfn-borel-version).
- On a space of finite measure, convergence almost everywhere is almost uniform (@thm:mfn-egorov, @alg:mfn-egorov). The sliding bump shows that finite measure is needed.
- A Lebesgue measurable function on $\mathbb{R}$ is continuous on a closed set whose complement has small measure, and it agrees there with a continuous function on $\mathbb{R}$ (@thm:mfn-lusin).
- A measurable map $T$ carries a measure $\mu$ to the image measure $T_*\mu(B) = \mu(T^{-1}(B))$ (@def:mfn-image, @prop:mfn-image-measure). The square map carries Lebesgue measure on $[0, 1]$ to a measure with density $\frac{1}{2\sqrt y}$, and the quantile map carries it to any law on $\mathbb{R}$. The distribution function $\lambda_f(t) = \mu\{|f| > t\}$ decreases and is continuous from the right (@prop:mfn-distribution-function).
- A random variable is a measurable function, and its law is its image measure (@sec:mfn-link-p1).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\overline{\mathbb{R}}$ | the extended real line $[-\infty, \infty]$ | @sec:mfn-operations |
| $T_*\mu$ | the image measure of $\mu$ under a measurable map $T$ | @sec:mfn-image |
