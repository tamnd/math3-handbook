---
title: Where to go next
---

You can now state mathematics in Lean so that the kernel checks it, find what Mathlib already knows, prove the steps between, and read a large library and its tools. You have formalized a chapter of A1 from the definitions to the rank-nullity theorem. These skills open three roads.

## F7 Type Theory

This book used the rules of Lean as a user meets them. F7 states them as formal systems: the lambda calculus, the correspondence of Curry and Howard, System F, and the calculus of inductive constructions with its universes. It proves the facts about these systems that this book took on trust, such as normalization, and it studies the metatheory of the kernel of Chapter 3. F7 also needs F2 Logic.

## F24 Large-Scale Formalization

Chapter 10 described the large projects of the last twenty years, and Chapter 11 the library of this handbook. F24 continues both. It teaches how to design definitions that scale to a library of millions of lines and how to plan with a blueprint. It also tells what the Liquid Tensor Experiment, the PFR project and the FLT project have taught.

## The Lean of the other volumes

Many volumes of this handbook have Lean ties: a statement of the text is tied to a declaration of math3-lean. Read the Lean of the volumes that you study, and do the exercises with `lean=true` in a checkout of math3-lean, as in Section 11.5. A3 Groups and A4 Rings use the algebraic hierarchy of Chapter 4. A2 Advanced Linear Algebra continues Chapter 9, with the quotient space of its second proof.

## Later

Take a chapter of a volume that you know and formalize it as in Chapter 9. Plan the statements, state them with `sorry`, compare each statement with the book, and then prove them. When a fact that you need is missing from Mathlib, prove it in its most general form, and bring it to Mathlib as a small pull request, as in Section 10.6. The Zulip chat of Lean is the place to ask questions and to find a project that needs help.
