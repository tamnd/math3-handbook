---
title: Summary
---

- A many-one reduction $f$ from $A$ to $B$ is total and computable with $x \in A \iff f(x) \in B$; a one-one reduction is an injective one (@def:rice-many-one, @fig:rice-reduction). Reductions compose, and decidability goes down along them, so undecidability goes up (@prop:rice-transitive, @prop:rice-down). $K$ and $K_0$ reduce to each other (@prop:rice-k-k0).
- Totality, equivalence, halting on $0$, emptiness and being the constant $0$ are undecidable, by one program built with the s-m-n theorem (@prop:rice-totality, @prop:rice-equivalence).
- Rice's theorem: every index set other than $\emptyset$ and $\mathbb{N}$ is undecidable. Properties of the text of a program or of its running time are not covered (@def:rice-index-set, @thm:rice-rice, @fig:rice-rice).
- The Post correspondence problem is undecidable: the instance of a machine has a match exactly when the run halts. Over one letter it is decidable (@def:rice-pcp, @lem:rice-pcp-run, @thm:rice-pcp, @prop:rice-pcp-unary, @fig:rice-pcp, @fig:rice-pcp-from-tm).
- The word problem for semigroups is undecidable, by a deterministic Thue system of a machine. The word problem of some finitely presented group and the tiling problem are undecidable too, but both facts are stated without proof (@def:rice-thue-system, @thm:rice-word-semigroups, @thm:rice-word-groups, @thm:rice-tiling, @fig:rice-thue, @fig:rice-wang).
- Church's theorem: the run of a machine is a first-order sentence that is valid exactly when the machine halts, so validity is undecidable (@prop:rice-tableau-sentence, @thm:rice-church, @fig:rice-tableau).
- The mortality of $3 \times 3$ integer matrices and Hilbert's tenth problem are undecidable. The first is stated without proof, and Chapter 13 proves the second. Each single question has an answer, and what fails is a uniform method (@thm:rice-mortality, @fig:rice-mortality).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A \le_m B$ | $A$ is many-one reducible to $B$ | @sec:rice-reductions |
| $A \le_1 B$ | $A$ is one-one reducible to $B$ | @sec:rice-reductions |
| $\mathrm{Tot}$ | the indices of total functions | @sec:rice-programs |
| $\mathrm{Eq}$ | the pairs of indices of the same function | @sec:rice-programs |
| $E$ | the indices of the empty function | @sec:rice-programs |
| $\mathrm{PCP}$ | the instances of the correspondence problem with a match | @sec:rice-pcp |
| $D_{M, w}$ | the instance of a machine $M$ on the input $w$ | @sec:rice-pcp |
| $T_M$ | the semi-Thue system of a machine $M$ | @sec:rice-word |
| $x \sim y$ | $x$ and $y$ are equivalent in a Thue system | @sec:rice-word |
| $\sigma_w$ | the sentence that describes the run on $w$ | @sec:rice-church |
