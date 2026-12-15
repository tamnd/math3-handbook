---
title: Summary
---

- A first-order language is a set of constant, function and relation symbols, each function and relation symbol with an arity (@def:fol-language). Variables, connectives, $\forall$, $\exists$ and $=$ are the same in each language.
- Terms are built from variables and constant symbols by function symbols, in Polish form (@def:fol-term). A count of weights shows that a term has one reading (@thm:fol-unique-readability).
- Formulas are built from atomic formulas by the connectives and the quantifiers (@def:fol-formula), and they also have one reading (@prop:fol-formula-readability). An occurrence of $x$ inside a subformula $\forall x \, \psi$ or $\exists x \, \psi$ is bound, and the others are free (@def:fol-free-occurrence). A sentence has no free occurrences (@def:fol-sentence).
- A structure has a nonempty universe and an interpretation of each symbol (@def:fol-structure). Tables give the finite structures, and a structure for one binary relation symbol is a directed graph.
- Tarski's recursion defines $\mathfrak{A} \models \varphi[s]$, with $s(x \mid a)$ for each $a$ at a quantifier (@def:fol-satisfaction). Only the free variables matter (@thm:fol-coincidence), so a sentence is true or false in a structure. On a finite structure, @alg:fol-eval decides satisfaction.
- A model of a set of sentences satisfies each of them (@def:fol-model). $\Gamma \models \varphi$ when each structure and assignment that satisfy $\Gamma$ satisfy $\varphi$, and a valid formula holds in each structure under each assignment (@def:fol-consequence). Sentences can say "at least $n$ elements" and "exactly $n$ elements" (@prop:fol-at-least-n).
- The substitution $\varphi[t/x]$ replaces the free occurrences of $x$ (@def:fol-term-substitution). When no variable of $t$ is captured (@def:fol-substitutable), $\varphi[t/x]$ says of the value of $t$ what $\varphi$ says of $x$ (@thm:fol-substitution). Renaming the bound variables first (@prop:fol-renaming) makes each substitution safe.
- Substructures keep the formulas with no quantifiers (@prop:fol-substructure-qf), and isomorphisms keep all formulas (@thm:fol-isomorphism-invariance). So one sentence can show that two structures are not isomorphic, as density does for $(\mathbb{Z}, <)$ and $(\mathbb{Q}, <)$.
- Each formula is logically equivalent to a formula with all its quantifiers in front (@thm:fol-prenex).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $c^{\mathfrak{A}}$ | the interpretation of a symbol in the structure $\mathfrak{A}$, also $f^{\mathfrak{A}}$ and $R^{\mathfrak{A}}$ | @sec:fol-structures |
| $\operatorname{FV}(\varphi)$ | the set of the variables that have a free occurrence in a formula | @sec:fol-formulas |
| $t^{\mathfrak{A}}[s]$ | the value of a term in a structure under a variable assignment | @sec:fol-satisfaction |
| $\mathfrak{A} \models \varphi[s]$ | the structure satisfies the formula under the variable assignment | @sec:fol-satisfaction |
| $\Gamma \models \varphi$ | $\varphi$ is a consequence of $\Gamma$ in first-order logic | @sec:fol-models |
| $\varphi[t/x]$ | the formula $\varphi$ with each free occurrence of $x$ replaced by the term $t$ | @sec:fol-substitution |
| $\mathfrak{A} \cong \mathfrak{B}$ | the structures are isomorphic | @sec:fol-isomorphism |
