---
title: Summary
---

- The discrete spectrum is the set of isolated eigenvalues of finite multiplicity, and the essential spectrum is the rest (@def:essp-discrete, @def:essp-essential). $\lambda \in \sigma_{ess}$ if and only if every $E((\lambda - \varepsilon, \lambda + \varepsilon))$ has infinite rank (@prop:essp-characterization).
- Weyl's criterion: $\lambda \in \sigma_{ess}$ if and only if there is a Weyl sequence, or a singular one (@thm:essp-weyl-criterion). Waves cut off at larger scales give $\sigma_{ess}(H_0) = [0, \infty)$ (@ex:essp-cutoff-waves).
- Weyl's theorem: a compact difference of resolvents, or a relatively compact perturbation, does not change $\sigma_{ess}$ (@thm:essp-weyl). Compact resolvent means $\sigma_{ess} = \emptyset$ (@cor:essp-compact-resolvent).
- For $V \in L^2 + L^\infty_\varepsilon$ in dimension $n \le 3$, $\sigma_{ess}(-\Delta + V) = [0, \infty)$, and the negative spectrum is a set of eigenvalues that can accumulate only at $0$ (@thm:essp-schrodinger). A potential that tends to $\infty$ gives compact resolvent (@thm:essp-confining).
- $\lambda \notin \sigma_{ess}(A)$ if and only if $A - \lambda$ is a Fredholm operator from $D_A$ (@prop:essp-fredholm), which gives a second proof of Weyl's theorem.
- A periodic Jacobi matrix is a multiplication by $H(\theta)$ after the Floquet-Bloch decomposition, and its spectrum is a union of at most $p$ bands, the set $|\Delta(E)| \le 2$ (@thm:essp-floquet-bloch, @eq:essp-discriminant). The Kronig-Penney model has the band condition @eq:essp-kronig-penney.
- Box eigenvalues below $0$ settle, those above $0$ fall into $[0, \infty)$ like $L^{-2}$; Sturm bisection finds them, and the discriminant finds the bands (@alg:essp-box-eigenvalues, @alg:essp-bands).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\sigma_d(A)$ | the discrete spectrum of A | @sec:essp-parts |
| $\sigma_{ess}(A)$ | the essential spectrum of A | @sec:essp-parts |
| $L^2 + L^\infty_\varepsilon$ | the V that are an L^2 function plus a function bounded by any given epsilon | @sec:essp-schrodinger |
| $D_A$ | the domain of A with the graph norm | @sec:essp-fredholm |
| $U$ | the Floquet-Bloch map onto L^2 of the circle with values in C^p | @sec:essp-periodic |
| $H(\theta)$ | the p x p matrix of a periodic Jacobi operator at the quasi-momentum theta, as H(theta) | @sec:essp-periodic |
| $\Delta(E)$ | the discriminant of a periodic Jacobi operator, the trace of the monodromy over one period, as Delta(E) | @sec:essp-periodic |
