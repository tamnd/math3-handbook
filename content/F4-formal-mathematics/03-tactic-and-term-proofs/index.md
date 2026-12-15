---
title: Tactic proofs and term proofs
---

Chapter 2 showed that a proof is a term: a proof of a statement is a term whose type is the statement. In Chapter 1 and in F1 you wrote proofs in another way, as a list of tactics after `by`. This chapter joins the two. A tactic proof is a program that builds a term, step by step, and Lean checks the term at the end. @fig:tac-opening shows one proof in both forms.

::: figure fig:tac-opening {fig=f4-tac-opening width=1.0}
One proof in two forms. On the left, a tactic script for $(p \to q) \to (q \to r) \to p \to r$ after the introductions of `hpq` and `hqr`. On the right, the term after each line: `?m` is a hole that a later tactic fills. The last term, `fun hp => hqr (hpq hp)`, has no holes, and it is the term that Lean checks.
:::

The chapter starts with the tactic state, the goals that the infoview shows. Then it goes through the basic tactics, and for each it gives the term that it builds. Section 3.3 writes proofs as terms directly, and Section 3.4 moves between the two forms with `show_term` and `exact?`. Equality gets a section of its own, since `rw` is the tactic that you use most and its term is the least clear. Section 3.6 gives a long proof a structure that you can read. The last section asks what Lean trusts when it accepts a proof: the kernel, three axioms, and nothing else.

Do the chapter with Lean open. In each listing, put the cursor after each tactic and compare the infoview with the text. The goals in the text come from `trace_state`, which prints the goals in the messages; the infoview shows the same text.

## Goals

After this chapter you can:

- read a tactic state: the hypotheses, the goal and the names of the cases;
- use the basic tactics of Lean and Mathlib, and say which term each one builds;
- write a short proof as a term, with `fun`, anonymous constructors, `match` and `▸`;
- turn a tactic proof into a term with `show_term`, and find a lemma with `exact?`;
- prove equations with `rw`, `calc`, `congr`, `funext` and `ext`, and say what `rw` does to the term;
- give a long proof a structure with `have`, `suffices`, `case` and the focus dot;
- say what the kernel checks, why the tactics need no trust, and which axioms a theorem uses.

## Prerequisites

You need Chapters 1 and 2 of this book: the infoview, and the reading of propositions as types (@def:typ-propositions-as-types). From F1 you need the logic of Chapters 1 to 3 and the induction of Chapter 7. F1, @sec:paper-to-lean used the first tactics (@def:tactic), and F1, @sec:what-lean-checks used `#print axioms`; here both get their reasons.
