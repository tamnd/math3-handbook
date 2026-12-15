---
title: Summary
---

- A literal is a variable or its negation, and a clause is a disjunction of literals (@def:bool-literal). A CNF is a conjunction of clauses (@def:bool-cnf), and a DNF is a disjunction of conjunctions of literals (@def:bool-dnf).
- Each formula is equivalent to a DNF and to a CNF (@thm:bool-normal-form): read them off the table, or rewrite with the laws of logic (@alg:bool-cnf). Some formulas need a CNF of exponential size (@prop:bool-cnf-blowup).
- Each Boolean function is the function of a formula in $\neg$, $\wedge$, $\vee$ (@thm:bool-functional-completeness), so $\{\neg, \wedge\}$, $\{\to, \bot\}$ and $\{\uparrow\}$ are functionally complete. $\{\wedge, \vee, \to\}$ is not, since its formulas are true when all variables are true (@prop:bool-monotone-incomplete).
- A Boolean algebra has join, meet, complement, 0 and 1 with the axioms of @def:bool-algebra. Examples: $\mathcal{P}(X)$, $\mathbf{2}$, the finite and cofinite subsets of $\mathbb{N}$, and the Lindenbaum algebra $\mathcal{L}_V$ of formulas modulo equivalence (@prop:bool-lindenbaum). The laws of @prop:bool-laws follow from the axioms, and $a \leq b$ when $a \wedge b = a$; in $\mathcal{L}_V$ this order is $\models$. A Boolean algebra is a ring with $aa = a$ (@prop:bool-ring).
- An atom is a minimal nonzero element (@def:bool-atom). A finite Boolean algebra is isomorphic to the power set of its atoms (@thm:bool-finite-representation), so it has $2^n$ elements. For $\mathcal{L}_V$ with $n$ variables this gives the $2^{2^n}$ classes and the DNF again.
- A filter is a set closed under meet and upward, with 1 (@def:bool-filter), and an ultrafilter is a maximal proper filter (@def:bool-ultrafilter). A proper filter is an ultrafilter exactly when it contains $a$ or $a'$ for each $a$ (@prop:bool-ultrafilter-char). Ultrafilters match homomorphisms to $\mathbf{2}$, and for $\mathcal{L}_V$ they match truth assignments.
- In a countable Boolean algebra each proper filter lies in an ultrafilter (@lem:bool-ultrafilter-exists), and Zorn's lemma removes the condition. Stone's theorem: each Boolean algebra is isomorphic to an algebra of sets, by $a \mapsto \{U : a \in U\}$ (@thm:bool-stone).
- SAT asks if a finite set of clauses is satisfiable (@def:bool-sat). For Horn formulas the marking algorithm decides it in linear time (@thm:bool-horn-sat). The Tseitin transformation turns each formula into a CNF of linear size that is satisfiable exactly when the formula is (@prop:bool-tseitin). Cook's theorem says that each problem in NP reduces to SAT.
- DPLL uses unit propagation, pure literals and splitting (@alg:bool-dpll), and it is correct (@prop:bool-dpll-correct). On the pigeonhole formulas $P_n$ it needs exponential time.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p \uparrow q$ | the connective NAND, with value 0 only when both parts have value 1 | @sec:bool-complete-sets |
| $a'$ | the complement of an element of a Boolean algebra | @sec:bool-algebras |
| $a \oplus b$ | the sum of a Boolean ring, $(a \wedge b') \vee (a' \wedge b)$ | @sec:bool-algebras |
| $\mathbf{2}$ | the Boolean algebra with the two elements 0 and 1 | @sec:bool-algebras |
| $\mathcal{L}_{V}$ | the Lindenbaum algebra of the formulas in a set of variables, modulo logical equivalence | @sec:bool-algebras |
| $\operatorname{At}(B)$ | the set of the atoms of a Boolean algebra | @sec:bool-atoms |
| $\operatorname{Ult}(B)$ | the set of the ultrafilters of a Boolean algebra | @sec:bool-ultrafilters |
