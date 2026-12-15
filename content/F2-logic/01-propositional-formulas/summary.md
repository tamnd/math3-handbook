---
title: Summary
---

- The symbols are the propositional variables $p_0, p_1, \dots$, the constant $\bot$, the connectives $\neg, \wedge, \vee, \to, \leftrightarrow$ and two parentheses (@def:plf-propositional-variable). A formula is the last string of a construction sequence (@def:plf-formula). Each formula is atomic, or $\neg \psi$, or $(\psi \circ \chi)$ with shorter formulas $\psi$ and $\chi$ (@lem:plf-forms).
- Formulas are strings of the object language. Statements about them, with $\Rightarrow$, $\Leftrightarrow$ and $\models$, are in the metalanguage.
- In each formula the count of left minus right parentheses is 0, and it is positive on each nonempty proper initial segment that is not a string of $\neg$ (@lem:plf-parenthesis-count). So no proper initial segment of a formula is a formula (@cor:plf-no-prefix).
- Unique readability: a formula has exactly one form, and its parts are unique (@thm:plf-unique-readability), so each formula has exactly one formation tree. The proof is the recursive descent reader @alg:plf-parse. Polish notation is uniquely readable without parentheses.
- Induction on formulas proves a property for all formulas from the atomic case and one step for each connective (@thm:plf-induction-formulas). Recursion on formulas defines a function by its value on atomic formulas and one rule for each connective (@thm:plf-recursion-formulas); unique readability makes it well defined. Subformulas, depth and variables are defined this way (@def:plf-subformula).
- A truth assignment $v$ extends to exactly one function $\overline{v}$ on all formulas that follows the truth tables (@thm:plf-valuation-extension). The value of $\varphi$ depends only on $v$ on $\operatorname{var}(\varphi)$ (@prop:plf-coincidence). @alg:plf-eval and @alg:plf-truth-table compute values and tables.
- $\Gamma$ is satisfiable when some $v$ satisfies each of its formulas (@def:plf-satisfiable). $\Gamma \models \varphi$ when each $v$ that satisfies $\Gamma$ satisfies $\varphi$ (@def:plf-consequence); $\models \varphi$ says that $\varphi$ is a tautology. $\Gamma \models \varphi$ if and only if $\Gamma \cup \{\neg \varphi\}$ is unsatisfiable (@prop:plf-consequence-unsat), and $\Gamma \cup \{\varphi\} \models \psi$ if and only if $\Gamma \models \varphi \to \psi$ (@prop:plf-semantic-deduction). A valid argument of F1 is a consequence with finitely many premises.
- Substitution keeps consequence and tautologies (@prop:plf-substitution), so a law with letters holds for all formulas. Replacing a subformula by an equivalent one gives an equivalent formula (@prop:plf-replacement).
- There are $2^{2^n}$ truth functions of $n$ variables (@prop:plf-truth-function-count). The formulas in $p$ and $\wedge$ with $n$ connectives are counted by the Catalan numbers (@prop:plf-catalan). A truth table costs time of order $2^n \ell$, which is too much for formulas with many variables.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\bot$ | falsum, the constant formula with value 0 | @sec:plf-formulas |
| $\varphi \to \psi$ | the connective of implication inside a formula | @sec:plf-formulas |
| $\varphi \leftrightarrow \psi$ | the connective of the biconditional inside a formula | @sec:plf-formulas |
| $\operatorname{Sub}(\varphi)$ | the set of the subformulas of a formula | @sec:plf-induction |
| $\operatorname{var}(\varphi)$ | the set of the variables that occur in a formula | @sec:plf-induction |
| $\overline{v}$ | the extension of a truth assignment $v$ to all formulas | @sec:plf-valuations |
| $\Gamma \models \varphi$ | $\varphi$ is a semantic consequence of $\Gamma$ | @sec:plf-consequence |
| $\models \varphi$ | $\varphi$ is a tautology | @sec:plf-consequence |
| $\theta[\psi/p]$ | the formula $\theta$ with each occurrence of $p$ replaced by $\psi$ | @sec:plf-substitution |
