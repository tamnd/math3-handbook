---
title: Automation
---

In the chapters before this one, most steps of a proof used one lemma. Many steps of a proof on paper are routine: expand a square, add two inequalities, check that 97 is prime, see that a sum of squares is not negative. Lean has tactics that do such steps without help. This chapter shows what each of them solves, how it works inside, what it prints when it fails, and what to do then. @fig:auto-opening sorts them by the problems that they solve.

::: figure fig:auto-opening {fig=f4-auto-opening width=1.0}
The tactics of this chapter, sorted by the problems that they solve. Each box gives the kind of goal, the tactics for it, and the section that explains them. The tactics in the top row decide a fixed class of statements. The tactics in the bottom row search, and they can fail on a true statement.
:::

Section 7.1 explains `simp`, which rewrites an expression with many lemmas until no lemma applies. Section 7.2 computes with numbers: `norm_num`, `decide`, `omega` and the tactics for casts. Section 7.3 proves equations in rings, fields and groups with `ring`, `field_simp`, `linear_combination`, `abel` and `group`. Section 7.4 proves inequalities with `linarith`, `nlinarith`, `positivity` and `gcongr`, and proves the lemma of Farkas, which is the reason that `linarith` works. Section 7.5 searches for proofs in logic with `tauto`, `aesop` and `grind`, and proves continuity with `fun_prop`. Section 7.6 says what automation does not do, and when to write the steps yourself.

## Goals

After this chapter you can:

- choose a tactic for a goal from its form, and say why the other tactics fail on it;
- use `simp`, `simp only` and `simp?`, tag a lemma for `simp`, and avoid a loop;
- compute with `norm_num`, `decide` and `omega`, and move casts with `push_cast`;
- prove equations with `ring`, `field_simp` and `linear_combination`, and explain the normal form that `ring` computes;
- prove inequalities with `linarith`, `nlinarith`, `positivity` and `gcongr`, and explain the certificate that `linarith` finds;
- prove the lemma of Farkas by the elimination of Fourier and Motzkin;
- use `aesop`, `grind` and `fun_prop`, and read their scripts;
- see when a tactic is slow or brittle, and replace it by explicit steps.

## Prerequisites

You need Chapters 1 to 6 of this book. In particular, you need the tactic state and the tactic proofs of Chapter 3, decidable propositions from Section 4.7, the layout of Mathlib from Chapter 5, and the searches of Chapter 6. From mathematics you need linear inequalities from S11 and polynomials from S15. Groups and rings appear as examples; Chapter 4 met them as classes, and A3 studies groups. Section 7.4 uses the elimination of one variable from two inequalities, as in the solution of a system of two linear inequalities in the plane.
