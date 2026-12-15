---
title: Reading and writing proofs, with Lean
---

You have now read and written many proofs: direct proofs, proofs by contradiction and by cases, proofs by induction, proofs about sets, functions and sizes. This last chapter looks at proofs themselves. How do you read a proof that you did not write? How do you turn a page of notes into a proof that a friend can check? Which faults are common, and how do you find them? And what does it mean when a computer says that a proof is correct? @fig:two-checks shows the answer of this chapter in one picture.

::: figure fig:two-checks {fig=f1-two-checks width=1.0}
Who checks what. A reader checks each step of a proof with some trust, and Lean checks each step with no trust. Both check that the proof proves the statement. The dashed step from what you mean to the statement that you write has no checker but you.
:::

The chapter has two halves. The first three sections are about proofs on paper. They give a method to read a proof, and the parts and the words of a good written proof. Then they list five faults that you will meet again and again, in the work of others and in your own. The last three sections are about Lean. Earlier chapters each did one proof in Lean, with a few tactics at a time. Here the tactics come together in one table, with the step of a proof on paper that each one does. Then we see how to find a lemma in Mathlib, and what Lean does and does not check.

The two halves meet in one idea. A proof is a list of steps, each of which follows from what came before by a rule. A reader checks the steps with care and some trust. Lean checks them with no trust at all. Neither one checks that the statement says what you meant, and that part stays your job.

Most exercises of this chapter are Lean exercises. You learn more from them if you run Lean, but the first ones can be done on paper. Do the exercises with a friend: one person writes, the other reads as a doubter, and then you swap.

## Goals

After this chapter you can:

- read a proof with the four steps: find the goal, find the plan, check each step, test on an example;
- write a proof in a good order, with the usual words, clear notation and the right level of detail;
- find the five common faults in a proof: the converse, a missing case, quantifiers in the wrong order, a division by zero, and circular reasoning;
- turn a short proof on paper into a Lean proof with the tactics `intro`, `apply`, `exact`, `rw`, `simp`, `induction`, `rcases`, `use`, `constructor`, `omega` and `decide`;
- find a lemma in Mathlib by its name, with `exact?` and `apply?`, and with the documentation;
- say what a Lean proof guarantees, and check that a Lean statement says what it should.

## Prerequisites

This chapter uses the whole book, but nothing new. You need the logic of Chapters 1 and 2, the methods of proof of Chapter 3 and the induction of Chapter 7. The examples use sets (Chapter 4), functions (@prop:comp-surjective), divisibility (@prop:divides-rules) and the natural numbers of Chapter 11. For the Lean sections, you need to have read at least one Lean section of an earlier chapter, such as @sec:proofs-in-lean.
