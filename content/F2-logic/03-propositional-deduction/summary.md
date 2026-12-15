---
title: Summary
---

- A proof system has finite proofs that an algorithm can check, and it should be sound and complete (@sec:pnd-why). A table has $2^n$ rows and no form for quantifiers, and a proof can be short.
- A derivation is a tree of formulas built by inference rules (@def:pnd-rule, @def:pnd-derivation). Labels record which assumptions a rule discharges, and the open assumptions are the others (@def:pnd-open-assumption). $\Gamma \vdash \varphi$ means that a derivation of $\varphi$ has all its open assumptions in $\Gamma$ (@def:pnd-derivable).
- Each connective has introduction and elimination rules (@fig:pnd-rule-chart). ${\to}\mathrm{I}$ discharges an assumption, ${\to}\mathrm{E}$ is modus ponens, ${\vee}\mathrm{E}$ is proof by cases, and ${\bot}\mathrm{E}$ concludes any formula from $\bot$. $\neg \varphi$ stands for $\varphi \to \bot$, and $\varphi \leftrightarrow \psi$ for a conjunction of two implications.
- The rule RAA derives $\varphi$ from a derivation of $\bot$ from $\neg \varphi$. With it we derive $\varphi \vee \neg \varphi$, $\neg \neg \varphi \to \varphi$ and Peirce's law (@prop:pnd-excluded-middle, @prop:pnd-double-negation, @prop:pnd-peirce). Without it we get intuitionistic logic (@def:pnd-intuitionistic), which derives $\neg \neg (p \vee \neg p)$ but not $p \vee \neg p$.
- Theorems about derivations are proved by induction on derivations (@lem:pnd-induction-derivations): weakening, the finiteness of the assumptions used, cut and $\Gamma \cup \{\varphi\} \vdash \psi \iff \Gamma \vdash \varphi \to \psi$ (@prop:pnd-weakening, @prop:pnd-finite-assumptions, @prop:pnd-cut, @prop:pnd-move-assumption). Derived rules, such as modus tollens and De Morgan's laws (@prop:pnd-de-morgan), are shorthands for derivations.
- A Hilbert system has three axiom schemes and modus ponens (@def:pnd-hilbert-system). Its deduction theorem (@thm:pnd-deduction) needs exactly H1 and H2, and it derives the same formulas in $\to$ and $\bot$ as natural deduction (@thm:pnd-hilbert-equivalent, @alg:pnd-hilbert-to-nd).
- @alg:pnd-check checks a derivation from the root up with a scope of labels, in linear time (@prop:pnd-check). The layout in numbered lines with boxes carries the same information as the tree.
- In Lean the rules are terms: ${\to}\mathrm{I}$ is `fun`, ${\to}\mathrm{E}$ is application, and RAA is `Classical.byContradiction` (@sec:pnd-lean).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Gamma \vdash \varphi$ | $\varphi$ is derivable from $\Gamma$ in natural deduction | @sec:pnd-trees |
| $\vdash \varphi$ | $\varphi$ is derivable from no assumptions | @sec:pnd-trees |
| $\Gamma \vdash_{\mathrm{i}} \varphi$ | $\varphi$ is derivable from $\Gamma$ without RAA | @sec:pnd-classical |
| $\Gamma \vdash_{\mathrm{H}} \varphi$ | $\varphi$ is derivable from $\Gamma$ in the Hilbert system | @sec:pnd-hilbert |
