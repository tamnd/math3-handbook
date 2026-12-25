---
title: Summary
---

- A set is in $\Sigma_k^p$ if it has a description with $k$ alternating quantifiers over words of polynomial length, starting with $\exists$, and a matrix in $\mathrm{P}$ (@def:phie-hierarchy). If $\Sigma_k^p \subseteq \Pi_k^p$ for some $k \geq 1$, then $\mathrm{PH} = \Sigma_k^p$ (@thm:phie-collapse).
- For $k \geq 1$, $\Sigma_k\mathrm{SAT}$ is complete for $\Sigma_k^p$ and $\Pi_k\mathrm{SAT}$ is complete for $\Pi_k^p$ (@thm:phie-sigma-sat). If $\mathrm{PH}$ has a complete set, it stops at a level (@cor:phie-complete-collapse).
- $\Sigma_{k+1}^p = \mathrm{NP}^{\Sigma_k^p}$ and $\Pi_{k+1}^p = \mathrm{coNP}^{\Sigma_k^p}$ for $k \geq 0$ (@thm:phie-oracle).
- EXACT-INDEPENDENT-SET is complete for $\mathrm{DP}$ (@prop:phie-exact-independence). A logarithmic number of questions to $\mathrm{NP}$ decides the same sets as polynomially many questions in parallel (@prop:phie-parallel).
- Let $T$ be time-constructible and let $S(n) \geq \log n$ be space-constructible. Then $\mathrm{ATIME}(T) \subseteq \mathrm{SPACE}(T) \subseteq \mathrm{ATIME}(T^2)$, and $\mathrm{ASPACE}(S)$ is the union of the classes $\mathrm{DTIME}(2^{cS})$ for $c \geq 1$ (@thm:phie-alternation). So $\mathrm{AP} = \mathrm{PSPACE}$, $\mathrm{AL} = \mathrm{P}$ and $\mathrm{APSPACE} = \mathrm{EXP}$ (@cor:phie-ap).
- For no constant $c$ does a machine decide $\mathrm{SAT}$ in time $c \, m^{1.2}$ and space $c \, m^{0.2}$ (@thm:phie-fortnow).
- $\mathrm{P}^{\mathrm{TQBF}} = \mathrm{NP}^{\mathrm{TQBF}} = \mathrm{PSPACE}$, and $\mathrm{P}^B \neq \mathrm{NP}^B$ for some decidable set $B$ (@thm:phie-baker-gill-solovay). So a proof that relativizes cannot decide if $\mathrm{P} = \mathrm{NP}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\alpha(G)$ | the independence number of the graph $G$ | @sec:phie-opening |
| $\Sigma_k^p$, $\Pi_k^p$ | the sets with $k$ alternating quantifiers over words of polynomial length and a matrix in $\mathrm{P}$; the first quantifier is $\exists$ for $\Sigma_k^p$ and $\forall$ for $\Pi_k^p$ | @sec:phie-levels |
| $\mathrm{PH}$ | the polynomial hierarchy, the union of the classes $\Sigma_k^p$ | @sec:phie-levels |
| $\Sigma_k\mathrm{SAT}$, $\Pi_k\mathrm{SAT}$ | the codes of the true formulas with $k$ blocks of quantifiers, with $\exists$ first and with $\forall$ first | @sec:phie-complete |
| $\mathrm{P}^A$, $\mathrm{NP}^A$ | the sets decided in polynomial time by deterministic and by nondeterministic machines with the oracle $A$ | @sec:phie-oracles |
| $B \leq_T^p A$ | $B$ is reducible to $A$ in polynomial time by a machine with the oracle $A$ | @sec:phie-oracles |
| $\Delta_{k+1}^p$ | the sets that a deterministic machine decides in polynomial time with an oracle in $\Sigma_k^p$ | @sec:phie-oracles |
| $\mathrm{DP}$ | the intersections of a set in $\mathrm{NP}$ with a set in $\mathrm{coNP}$ | @sec:phie-few-questions |
| $\mathrm{P}^{\mathrm{NP}[\log]}$, $\mathrm{P}_{\parallel}^{\mathrm{NP}}$ | the sets decided in polynomial time with $O(\log n)$ questions to $\mathrm{NP}$, and with questions to $\mathrm{NP}$ in parallel | @sec:phie-few-questions |
| $\mathrm{ATIME}(T)$, $\mathrm{ASPACE}(S)$ | the sets that an alternating machine decides in time $O(T)$ and in space $O(S)$ | @sec:phie-alternation |
| $\mathrm{AP}$, $\mathrm{AL}$, $\mathrm{APSPACE}$ | alternating polynomial time, logarithmic space and polynomial space | @sec:phie-alternation |
| $L_B$ | the words $1^n$ for which $B$ contains a word of length $n$ | @sec:phie-two-oracles |
