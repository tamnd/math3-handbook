---
title: Summary
---

- $C(x)$ is the length of a shortest program of $U$ for $x$. The invariance theorem makes it independent of $U$ up to a constant (@def:kolm-complexity, @thm:kolm-invariance, @prop:kolm-upper).
- There are $2^n - 1$ programs shorter than $n$, so incompressible strings exist and most strings are close to incompressible (@def:kolm-incompressible, @thm:kolm-incompressible, @alg:kolm-count).
- Berry's paradox shows that every computable lower bound of $C$ is bounded. $C$ is computable from above (@thm:kolm-uncomputable, @prop:kolm-from-above).
- A consistent c.e. theory $T \supseteq \mathsf{Q}$ proves $C(x) > L$ only for $L < L_T$ (@thm:kolm-chaitin).
- Prefix-free machines satisfy Kraft's inequality. The first $n$ bits of $\Omega$ decide halting on programs of length at most $n$ (@def:kolm-prefix-free, @prop:kolm-kraft, @def:kolm-omega, @thm:kolm-omega-halting).
- Incompressible strings prove that there are infinitely many primes and that one tape needs order $n^2$ steps for the palindromes (@prop:kolm-primes, @thm:kolm-palindromes).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{str}(n)$, $\mathrm{num}(x)$ | the string number $n$, the number of the string $x$ | @sec:kolm-descriptions |
| $\hat{s}$ | the code $1^{\lvert s \rvert} 0 s$ | @sec:kolm-descriptions |
| $C_M(x)$, $C(x)$ | the complexity for $M$ and for $U$ | @sec:kolm-descriptions |
| $C_s(x)$ | the approximation of $C(x)$ at stage $s$ | @sec:kolm-uncomputable |
| $L_T$ | the bound of Chaitin's theorem for $T$ | @sec:kolm-chaitin |
| $K_M(x)$, $K(x)$ | the prefix-free complexity | @sec:kolm-prefix |
| $\Omega_M$, $\Omega$ | the halting probability | @sec:kolm-prefix |
