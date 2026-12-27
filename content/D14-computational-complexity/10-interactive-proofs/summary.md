---
title: Summary
---

- $\mathrm{IP}$ has the sets with a verifier in polynomial time with private coins: for members some prover is accepted with probability at least $\frac23$, and for non-members each prover with probability at most $\frac13$. Without coins the class is $\mathrm{NP}$ (@prop:ipsp-deterministic). The error can be made at most $2^{-q(n)}$ for each polynomial $q$ (@prop:ipsp-repeat).
- The best prover is found by sums over questions and maxima over answers. So $\mathrm{IP} \subseteq \mathrm{PSPACE}$ (@prop:ipsp-in-pspace).
- $\mathrm{GNI}$ has a protocol with at most two rounds and completeness $1$ (@thm:ipsp-gni), and it is in $\mathrm{AM}$ (@cor:ipsp-gni-am).
- $\mathrm{MA} \subseteq \mathrm{AM} \subseteq \Pi_2^p$ (@thm:ipsp-am-pi-two). A constant number of messages with public coins gives only sets in $\mathrm{AM}$ (@thm:ipsp-babai-moran).
- If membership in $S$ has certificates, an AM protocol tells $|S| \geq K$ from $|S| \leq \frac K2$ (@thm:ipsp-set-lower-bound). If $\mathrm{GI}$ is $\mathrm{NP}$-complete, then $\mathrm{PH} = \Sigma_2^p$ (@thm:ipsp-gi-not-complete).
- The sum of a polynomial over $\{0, 1\}^n$ with degree at most $d$ in each of its $n$ variables has a protocol with $n$ rounds, completeness $1$ and error at most $\frac{nd}{p}$ in $\mathbb{F}_p$ (@thm:ipsp-sum-check). So the number of satisfying assignments has an interactive proof (@thm:ipsp-sharp-sat), and $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{\#P}} \subseteq \mathrm{IP}$ (@cor:ipsp-ph).
- $\mathrm{IP} = \mathrm{PSPACE}$, with public coins and completeness $1$ (@thm:ipsp-shamir). For each extension $\tilde{A}$ of $A$, $\mathrm{PSPACE}^A \subseteq \mathrm{IP}^{\tilde{A}}$ (@prop:ipsp-algebrizes).
- If $\mathrm{PSPACE} \subseteq \mathrm{P/poly}$, then $\mathrm{PSPACE} = \mathrm{MA}$ (@thm:ipsp-pspace-ma). There is an oracle $A$ with $\mathrm{coNP}^A \not\subseteq \mathrm{IP}^A$ (@thm:ipsp-fortnow-sipser).
- Stated without proof: $\mathrm{MIP} = \mathrm{NEXP}$ (@thm:ipsp-mip), and sets with circuits of polynomial size and small depth that a machine in logarithmic space writes down have interactive proofs with a prover in polynomial time (@thm:ipsp-delegation).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{IP}$ | the sets with interactive proofs | @sec:ipsp-protocols |
| $N(h)$ | the number of coin words that the best prover wins after the history $h$ | @sec:ipsp-protocols |
| $\mathrm{GI}$ | the pairs of isomorphic graphs | @sec:ipsp-non-isomorphism |
| $\mathrm{GNI}$ | the pairs of graphs that are not isomorphic | @sec:ipsp-non-isomorphism |
| $\mathrm{MA}$ | the sets with a protocol in which Merlin writes and Arthur tests with coins | @sec:ipsp-public-coins |
| $\mathrm{AM}$ | the sets with a protocol in which Arthur sends coins and Merlin answers | @sec:ipsp-public-coins |
| $\hat\varphi$ | the polynomial of the formula $\varphi$ | @sec:ipsp-sum-check |
| $\forall_i, \exists_i$ | the operators of the quantifiers on polynomials | @sec:ipsp-shamir |
| $\Lambda_i$ | the linearization in $x_i$ | @sec:ipsp-shamir |
| $\tilde{A}$ | an extension of the set $A$ | @sec:ipsp-shamir |
| $\mathrm{MIP}$ | the sets with interactive proofs with several provers | @sec:ipsp-many-provers |
