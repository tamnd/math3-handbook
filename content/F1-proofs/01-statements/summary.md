---
title: Summary
---

- A statement is a sentence that is true or false, but not both (@def:statement). Its truth value is T or F. A question, a command and a sentence with a free letter such as $x + 1 = 3$ are not statements.
- The connectives $\neg$, $\wedge$, $\vee$ build new statements, and the truth value of the result depends only on the truth values of the parts (@def:connective). The word "or" in mathematics is inclusive.
- A formula with $n$ letters has a truth table with $2^n$ rows, one for each choice of truth values for the letters.
- The implication $p \Rightarrow q$ is false only when $p$ is true and $q$ is false (@def:implication). An implication with a false hypothesis is true. "$p$ only if $q$" and "$q$ is necessary for $p$" mean $p \Rightarrow q$.
- The biconditional $p \Leftrightarrow q$ is true when $p$ and $q$ have the same truth value. It is equivalent to $(p \Rightarrow q) \wedge (q \Rightarrow p)$.
- Two formulas are logically equivalent, $A \equiv B$, when they agree in every row of the truth table (@def:logical-equivalence). We prove an equivalence by a table or by a chain of laws.
- De Morgan's laws: $\neg(p \wedge q) \equiv \neg p \vee \neg q$ and $\neg(p \vee q) \equiv \neg p \wedge \neg q$ (@prop:de-morgan-logic). Also $p \Rightarrow q \equiv \neg p \vee q$ and $\neg(p \Rightarrow q) \equiv p \wedge \neg q$ (@prop:implication-as-or).
- An implication is equivalent to its contrapositive $\neg q \Rightarrow \neg p$ (@prop:contrapositive), but not to its converse $q \Rightarrow p$ or its inverse $\neg p \Rightarrow \neg q$.
- A tautology is true in every row, and a contradiction is false in every row (@def:tautology). An argument is valid when its conclusion is true in each row where all its premises are true. Modus ponens, modus tollens and the chain rule are valid. Affirming the conclusion and denying the hypothesis are not.
- In Lean, `theorem name : statement := proof` states a result and proves it, and Lean accepts the line only when the proof is correct.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\neg p$ | not $p$, the negation of $p$ | @sec:not-and-or |
| $p \wedge q$ | $p$ and $q$, the conjunction of $p$ and $q$ | @sec:not-and-or |
| $p \vee q$ | $p$ or $q$ (or both), the disjunction of $p$ and $q$ | @sec:not-and-or |
| $p \Rightarrow q$ | if $p$, then $q$; the implication from $p$ to $q$ | @sec:if-then |
| $p \Leftrightarrow q$ | $p$ if and only if $q$; the biconditional | @sec:if-then |
| $A \equiv B$ | the formulas $A$ and $B$ are logically equivalent | @sec:equivalence |
| `¬ ∧ ∨ → ↔` | the connectives in Lean | @sec:lean |
