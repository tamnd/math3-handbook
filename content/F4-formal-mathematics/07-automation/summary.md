---
title: Summary
---

- Choose a tactic by the form of the goal, as in @fig:auto-opening. Some tactics aim at a fixed class of goals, and others search.
- `simp` rewrites with the simp set (@def:auto-simp-set) until it reaches a normal form (@def:auto-normal-form). Use `simp?` and keep the `simp only` line that it prints, except at the end of a branch. Orient simp lemmas from complex to simple, and never tag both directions.
- `norm_num` computes with numerals and proves primality. `decide` runs a decision procedure (@def:auto-decision-procedure) in the kernel and needs a goal without free variables. `omega` handles linear arithmetic over `ℕ` and `ℤ`, with the subtraction of `ℕ`, `/` and `%` by constants. `push_cast`, `norm_cast` and `exact_mod_cast` move casts.
- `ring` proves an equation in a commutative ring by comparing normal forms (@prop:auto-ring-normal-form). `field_simp` clears denominators that the hypotheses show nonzero, `linear_combination` proves an equation from a combination of hypotheses, and `abel` and `group` work in groups.
- `linarith` finds a certificate (@def:auto-certificate): nonnegative coefficients that turn the hypotheses into $0 < 0$. By the lemma of Farkas (@thm:auto-farkas) such coefficients exist whenever a linear system over an ordered field has no solution, and the elimination of Fourier and Motzkin finds them.
- `nlinarith` multiplies hypotheses and hints first, `positivity` gives each node of the syntax tree a sign, `gcongr` compares two expressions of the same shape, and `bound` combines them.
- `tauto` decides propositional logic. `aesop` searches a tree of goals with safe and unsafe rules, `grind` combines congruence closure with solvers, and `fun_prop` proves continuity and similar properties from the structure of a function.
- No tactic decides everything, and some are incomplete inside their class: `omega` fails on a system that `grind` proves. Read the atoms in an error message, give the tactic the lemma that it lacks, cut a slow goal into smaller steps, and keep the steps that a change of Mathlib could break explicit.
