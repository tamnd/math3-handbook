---
title: Summary
---

- A classical proof of "there is a $y$" need not name a $y$. No program finds the place of the smallest value of a function (@prop:dial-no-minimum), but a program finds a place that is good enough for a given question.
- Heyting arithmetic is Peano arithmetic without proofs by contradiction (@def:dial-heyting-arithmetic). The negative translation carries each theorem of $\mathsf{PA}$ into $\mathsf{HA}$, and it drops the witnesses (@thm:dial-negative).
- Each theorem of $\mathsf{HA}$ has a number of a program as evidence (@thm:dial-realizability). So $\mathsf{HA}$ does not prove that each program halts or does not halt (@cor:dial-no-excluded-middle).
- With $\exists y \, P$ in the place of $\bot$, a proof of $\neg \neg \exists y \, P$ becomes a proof of $\exists y \, P$ (@thm:dial-markov-rule). So $\mathsf{PA}$ and $\mathsf{HA}$ prove the same $\Pi_2$ sentences (@thm:dial-pi2-conservation).
- Evidence can also be a list of terms of System T (@thm:dial-modified). Then the axiom of choice is free, but Markov's principle has no evidence.
- The Dialectica interpretation gives each formula witnesses and challenges (@def:dial-dialectica). A witness for $A \rightarrow B$ turns witnesses of $A$ into witnesses of $B$, and counterexamples to $B$ into counterexamples to $A$.
- Each proof provides such terms, and equations of System T with induction show that they are good (@thm:dial-soundness). A decision joins two challenges to one assumption (@lem:dial-contraction). So $\mathsf{PA}$ is consistent if these equations are (@cor:dial-peano).
- The functions of System T are exactly the provably total functions of $\mathsf{PA}$ (@thm:dial-system-t). For each single term $\mathsf{PA}$ proves that it has a value, but not for all terms at once (@cor:dial-termination).
- A program can read the terms from a derivation (@alg:dial-extract). From the classical proof that a falling sequence of positive numbers converges it reads a bound for the first calm window, and the bound does not depend on the sequence (@prop:dial-metastable).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathsf{HA}$, $\mathsf{PA}$ | Heyting arithmetic, and the same system with RAA | @sec:dial-heyting |
| $A^N$ | the negative translation of $A$ | @sec:dial-heyting |
| $E$ | the sentence "each number is even or odd" | @sec:dial-heyting |
| $\varphi_e(x)$, $\langle a, b \rangle$, $(c)_0$ | value of program number $e$, code of a pair, its first part | @sec:dial-realizability |
| $e \mathrel{\mathbf{r}} A$ | the number $e$ realizes $A$ | @sec:dial-realizability |
| $\Lambda a . \, t$ | the number of a program for $a \mapsto t$ | @sec:dial-realizability |
| $H(e)$ | program $e$ halts on the input $e$ | @sec:dial-realizability |
| $A^C$ | the Friedman translation of $A$ with $C$ for $\bot$ | @sec:dial-friedman |
| $\mathsf{HA}^\omega$ | Heyting arithmetic in all finite types | @sec:dial-modified |
| $0^\sigma$, $\operatorname{if}(z, a, b)$, $\chi_P$ | constant 0 of type $\sigma$, case distinction, characteristic term | @sec:dial-modified |
| $t \mathrel{\mathbf{mr}} A$ | the terms $t$ modified realize $A$ | @sec:dial-modified |
| $\mathsf{AC}$, $\mathsf{IP}_{\mathrm{ef}}$, $\mathsf{IP}_\forall$, $\mathsf{MP}^\omega$ | choice, independence of premises, Markov's principle | @sec:dial-interpretation |
| $A^D$, $A_D(u, x)$ | the Dialectica interpretation and its part without quantifiers | @sec:dial-interpretation |
| $\mathsf{T}$ | the equations of System T with induction | @sec:dial-soundness |
| $C_\sigma(a)$ | the term $a$ of type $\sigma$ is computable | @sec:dial-system-t |
| $h^k(0)$ | $h$ applied $k$ times to 0, here with $h(n) = n + g(n)$ | @sec:dial-computing |
