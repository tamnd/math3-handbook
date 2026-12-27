---
title: Summary
---

- The theory $\mathsf{I}\Sigma_n$ allows induction for formulas with $n$ alternating blocks of unbounded quantifiers, the first one of type $\exists$ (@def:frag-sigma-induction). Induction for $\Sigma_n$, induction for $\Pi_n$ and the least number principle for either class prove the same formulas (@thm:frag-induction-least).
- Collection finds one bound for the witnesses of finitely many numbers. It lies between two steps of induction (@thm:frag-collection), and no two steps are equal (@thm:frag-strict).
- $\mathsf{I}\Sigma_1$ codes finite sequences and defines functions by recursion (@lem:frag-coding, @lem:frag-recursion). So it proves everything that $\mathsf{PRA}$ proves (@thm:frag-pra-in-isigma).
- As a rule of the sequent calculus, induction stops the elimination of some cuts. These cuts have a formula of the class of the induction, and all others can be removed (@thm:frag-free-cut).
- The witnessing method reads a primitive recursive function from such a proof (@lem:frag-witnessing). A cut becomes a composition and an induction becomes a recursion. So $\mathsf{I}\Sigma_1$ and $\mathsf{PRA}$ prove the same $\Pi_2$ sentences (@thm:frag-parsons).
- $\mathsf{I}\Sigma_{n + 1}$ proves that $\mathsf{I}\Sigma_n$ is consistent (@thm:frag-consistency). So the theories differ, and $\mathsf{PA}$ has no finite list of axioms (@cor:frag-not-finite).
- The functions that $\mathsf{I}\Sigma_n$ proves total are those with programs whose time is bounded by $F_\alpha$ with $\alpha < e_{n - 1}$ (@thm:frag-classification). One more quantifier in the induction costs one more exponential of ordinals.
- Partial results for the program of Hilbert come from conservation: a proof in $\mathsf{I}\Sigma_1$ of a $\Pi_2$ sentence can be changed into one with finitary means, if one takes $\mathsf{PRA}$ for them.
- A program finds the class of a formula by its form (@alg:frag-classify), and another one computes witnesses from a derivation.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Sigma_n$, $\Pi_n$ | classes of formulas by unbounded quantifiers in front | @sec:frag-principles |
| $\Delta_1$ | $\Sigma_1$ and also $\Pi_1$, both in $\mathsf{I}\Sigma_1$ | @sec:frag-isigma-one |
| $\mathsf{I}\Sigma_n$, $\mathsf{I}\Pi_n$ | induction for the formulas of the class | @sec:frag-principles |
| $\mathsf{L}\Sigma_n$, $\mathsf{L}\Pi_n$ | least number principle for the class | @sec:frag-principles |
| $\mathsf{B}\Sigma_n$, $\mathsf{B}\Pi_n$ | collection for the class | @sec:frag-principles |
| $A_w$ | the formula $A$ with the bound $w$ for its first quantifiers | @sec:frag-principles |
| $\beta(c, d, i)$ | member $i$ of the sequence with the code $c, d$ | @sec:frag-isigma-one |
| $\Sigma_n^+$, $\mathsf{I}\Sigma_n^+$ | the class and the theory with signs for primitive recursive functions | @sec:frag-isigma-one |
| $\Phi_n$ | the set of all $\Sigma_n$ and $\Pi_n$ formulas | @sec:frag-free-cut |
| $\operatorname{rk}_\Phi(A)$ | rank of $A$ over the class $\Phi$ | @sec:frag-free-cut |
| $\mathrm{Tr}_{\Sigma_n}$, $\mathrm{Tr}_{\Pi_n}$, $\mathrm{Tr}$ | truth formulas for the classes and for $\Phi_n$ | @sec:frag-consistency |
| $V(d)$ | the end sequent of the derivation $d$ is true for all values | @sec:frag-consistency |
| $e_n$, $t_i$ | towers of ordinals: $e_0 = \omega$, $t_0 = \omega \cdot k$ | @sec:frag-functions |
| $\mathsf{J}(j)$ | name for a derivation of an induction step by step | @sec:frag-functions |
| $W(a)$ | the walk of Hardy from $\hat{\omega}^a$ ends for each number | @sec:frag-functions |
