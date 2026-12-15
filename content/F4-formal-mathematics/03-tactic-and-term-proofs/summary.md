---
title: Summary
---

- A tactic state is a list of goals, each a context of hypotheses and a target type (@def:tac-tactic-state). A tactic acts on the first goal. It can close it, change it, or split it into several goals.
- Each goal is a hole in a term that is not finished. A tactic proof fills the holes, and when no goal is left the term is the proof term (@def:tac-proof-term, @def:tac-tactic-proof). `#print` shows it.
- The basic tactics each write a small piece of term. `intro` writes a `fun`, `apply` an application, and `constructor` and `use` a constructor. `obtain` writes the eliminators, `left` and `right` the injections of `∨`, and `exfalso` the elimination of `False`. `by_contra` writes a proof by contradiction, and `induction` the recursor.
- A term proof writes the term directly, with anonymous constructors, `fun` with patterns, `match`, `▸`, `have` and `show ... from` (@def:tac-term-proof). A `by` block can fill a part of a term, and `exact` and `refine` put terms in a tactic proof.
- `show_term` prints the term that a tactic block builds, and `exact?` and `apply?` search the library for a lemma that closes the goal.
- Equality is the inductive type `Eq` with the one constructor `Eq.refl`. A rewrite abstracts the goal into a motive, and its term is `Eq.mpr (congrArg P h)` applied to a proof of the new goal (@prop:tac-rw-is-eq-rec). `funext`, `ext`, `congr` and `calc` are the other tools for equations.
- A long proof gets a structure from `have` and `suffices`, focus dots, `case`, `all_goals` and `<;>`, and names for the hypotheses that it uses later.
- Elaboration turns source text into a term, and it runs the tactics (@def:tac-elaboration). The kernel checks the term and compares its type with the statement (@def:tac-proof-kernel). So the tactics need no trust: this is the de Bruijn criterion (@rem:tac-de-bruijn). The engine of @alg:tac-goal-engine shows it in Go.
- Lean trusts three axioms: `propext`, `Quot.sound` and `Classical.choice` (@def:tac-standard-axioms). The excluded middle is a theorem of them (@prop:tac-em-from-choice). `#print axioms` lists the axioms that a theorem uses, and a proof by `native_decide` adds an axiom that trusts the compiler.
