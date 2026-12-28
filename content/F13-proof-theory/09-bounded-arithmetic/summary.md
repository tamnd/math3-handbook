---
title: Summary
---

- A term with $+$ and $\cdot$ makes a number longer by a constant factor. The sign $\#$ multiplies lengths, and terms with it have the polynomials as lengths (@prop:barm-growth).
- If $\mathsf{I}\Delta_0$ proves that something exists, then a term bounds it (@thm:barm-parikh). So $\mathsf{I}\Delta_0$ does not prove that $2^x$ exists (@cor:barm-no-exponential).
- Recursion on the digits has $|z|$ steps. With a bound for the values it gives exactly the functions that are computable in polynomial time (@thm:barm-cobham).
- A $\Sigma^b_1$ formula has one existential quantifier with a bound before an open formula. These formulas define the sets in NP (@thm:barm-np). With $i$ alternating quantifiers one gets level $i$ of the polynomial hierarchy.
- Polynomial induction goes from half of $x$ to $x$. $\mathsf{S}^i_2$ has it for $\Sigma^b_i$ formulas, and $\mathsf{T}^i_2$ has ordinary induction for them. The theories form a ladder (@prop:barm-s-in-t, @thm:barm-t-in-s).
- From a proof in $\mathsf{S}^1_2$ of $\forall x \, \exists y \, A$ with $A$ in $\Sigma^b_1$ one gets a function in $\mathsf{FP}$ that finds $y$ (@thm:barm-witnessing). The bound of the induction formula becomes the bound of the recursion.
- If $\mathsf{S}^1_2$ proves that a set is in NP and in coNP, then the set is in P (@cor:barm-delta).
- If $\mathsf{T}^i_2 = \mathsf{S}^{i + 1}_2$ for some $i \ge 1$, then the polynomial hierarchy collapses (@thm:barm-collapse). Nobody knows whether two theories of the ladder are equal (December 2026).
- A program carries out bounded recursions and counts the steps (@alg:barm-recursion).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathsf{I}\Delta_0$ | arithmetic with induction for bounded formulas | @sec:barm-parikh |
| $\lvert x \rvert$ | number of binary digits of $x$ | @sec:barm-smash |
| $x \mathbin{\#} y$ | $2^{\lvert x \rvert \cdot \lvert y \rvert}$ | @sec:barm-smash |
| $\mathsf{FP}$ | functions that are computable in polynomial time | @sec:barm-cobham |
| $\mathcal{C}$ | functions made by composition and bounded recursion on notation | @sec:barm-cobham |
| $\mathrm{sh}(x, z)$ | $x$ without its last $\lvert z \rvert$ digits | @sec:barm-cobham |
| $\mathrm{top}(x, u)$ | the number that the first $u$ digits of $x$ form | @sec:barm-theories |
| $\Sigma^b_i$, $\Pi^b_i$ | classes of formulas by bounded quantifiers | @sec:barm-formulas |
| $\mathsf{BFP}$ | the base theory, with a sign for each function in $\mathsf{FP}$ | @sec:barm-theories |
| $\langle y, z \rangle$, $\ell$, $r$ | pair of two numbers, and its two parts | @sec:barm-theories |
| $\mathsf{S}^i_2$, $\mathsf{T}^i_2$ | theories with polynomial and with ordinary induction for $\Sigma^b_i$ | @sec:barm-theories |
| $\mathsf{S}_2$ | the union of all $\mathsf{S}^i_2$ | @sec:barm-theories |
