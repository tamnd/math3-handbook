---
title: Summary
---

- Neither $\mathrm{P} = \mathrm{NP}$ nor $\mathrm{P} \neq \mathrm{NP}$ holds with every oracle. So no proof that relativizes decides the question (@prop:barr-relativization).
- The time hierarchy theorems, the theorem of Savitch and Toda's theorem hold with every oracle. The completeness of $\mathrm{SAT}$ for $\mathrm{NP}$ and of $\mathrm{TQBF}$ for $\mathrm{PSPACE}$, and $\mathrm{DTIME}(T) \subseteq \mathrm{SPACE}(\sqrt{T \log T})$, do not (@prop:barr-fails).
- For a random oracle $A$ we have $\mathrm{P}^A \neq \mathrm{NP}^A$ and $\mathrm{NP}^A \neq \mathrm{coNP}^A$, each with probability $1$ (@thm:barr-random-oracle, @thm:barr-np-conp).
- A natural property can be decided from the truth table in time $2^{O(n)}$, and for some constant $c$ and all large $n$ it contains at least $2^{-cn} \cdot 2^{2^n}$ functions of $n$ variables (@def:barr-natural).
- If for some $\varepsilon > 0$ a function family in $\mathrm{P/poly}$ is pseudorandom against circuits of size $2^{k^\varepsilon}$, then no natural property is useful against $\mathrm{P/poly}$ (@thm:barr-razborov-rudich).
- If $\mathrm{MCSP} \in \mathrm{P}$, then there is no such family (@cor:barr-mcsp).
- There are $A$ and a low-degree extension $\tilde A$ of $A$ with $\mathrm{NP}^A \not\subseteq \mathrm{P}^{\tilde A}$, and there are others with $\mathrm{NP}^{\tilde A} \subseteq \mathrm{P}^A$. So neither $\mathrm{NP} \subseteq \mathrm{P}$ nor $\mathrm{NP} \not\subseteq \mathrm{P}$ algebrizes (@thm:barr-algebrization).
- Over $\mathbb{F}_p$ with an odd prime $p$, a multilinear polynomial in $n$ variables has at the point $(\frac12, \dots, \frac12)$ the value $2^{-n}$ times the sum of its values at the words (@prop:barr-point).
- Stated without proof: the minimum circuit size problem for partial functions is NP-hard under randomized reductions (@thm:barr-hirahara), and $\mathrm{NEXP} \not\subseteq \mathrm{ACC}^0$ (@thm:barr-williams).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S^A$ | the statement $S$ with the oracle $A$ for all machines and circuits | @sec:barr-relativizing |
| $W_x$ | the $n$ words $x \, 1^j \, 0^{n-j}$ with $1 \leq j \leq n = \lvert x \rvert$ | @sec:barr-random-oracle |
| $Z_n$ | the event that a random oracle has no witness of length $n$ | @sec:barr-random-oracle |
| $\mathcal{P}_n$ | the functions of $n$ variables with the property $\mathcal{P}$ | @sec:barr-natural |
| $\mathcal{H}_n$ | the functions of $n$ variables with size larger than $2^n / (2n)$ | @sec:barr-natural |
| $f_y$ | the function of the family with the key $y$ | @sec:barr-razborov-rudich |
| $\mathrm{MCSP}$ | the pairs of a truth table and a bound $s$ for the size | @sec:barr-mcsp |
| $\tilde A_{n, K}$ | the polynomial in $n$ variables over $K$ that extends $A$ | @sec:barr-algebrization |
| $\delta_w$ | the multilinear polynomial that is $1$ at $w$ and $0$ at the other words | @sec:barr-algebrization |
| $\mathrm{ACC}^0$ | the sets with circuits of polynomial size and constant depth with gates $\mathrm{MOD}_m$ | @sec:barr-ways-around |
