---
title: Summary
---

- To read a proof, find the goal, find the plan, check each step, and test the steps on an example. A proof is a tree of goals: each step replaces a goal with simpler goals, and the proof is complete when each leaf is a definition, an axiom or a theorem that is already proved.
- A good written proof states what it proves, names each object before it uses it, gives a reason for each step that is not obvious to its reader, and says where it ends. The words "let", "suppose", "then", "hence" and "so" each have one job.
- Five faults are common: proving the converse or starting from the claim, a missing case, quantifiers in the wrong order, a division by zero, and circular reasoning. Checking examples tests a claim, but it proves only a claim about finitely many cases.
- A tactic changes the goal of a Lean proof (@def:tactic). The tactics `intro`, `apply`, `exact`, `rw`, `simp`, `induction`, `rcases`, `use`, `constructor`, `omega` and `decide` each do one step of a proof on paper. The infoview shows the context and the goal after each tactic.
- Mathlib names a lemma after its statement. To find a lemma, guess its name and test it with `#check`, ask `exact?` or `apply?`, or search the documentation.
- Lean checks each step of a proof, and `#print axioms` shows whether the proof uses `sorry`. Lean does not check that a statement says what its name or its author means. Check that hypotheses can hold, that subtraction and division behave as on paper, and that definitions agree with the usual ones.
