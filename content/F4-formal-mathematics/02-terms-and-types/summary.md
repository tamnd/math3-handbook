---
title: Summary
---

- Each term of Lean has a type, and `#check` shows it (@def:typ-typed-term). A type is not a set: `3 : ℕ` is a judgement, not a statement. Numerals of different types are different terms, and a coercion `↑` moves a term to another type.
- A function of type `α → β` is written `fun x => t` and applied by writing it before its argument (@def:typ-function-type). A function of two arguments has the type `α → β → γ`, read as `α → (β → γ)`.
- In a dependent function type `(x : α) → β x`, the type of the value depends on the argument (@def:typ-dependent-function-type). `∀ x, P x` is such a type, with proofs as values. Arguments in braces are implicit, and Lean finds them by unification.
- Types live in universes: `Prop : Type`, `Type : Type 1`, and so on (@def:typ-universe). There is no type of all types, since a type theory with `U : U` is inconsistent (@prop:typ-no-type-in-type).
- A statement is a type in `Prop`, and a proof of it is a term of that type (@def:typ-propositions-as-types). Implication and `∀` are function types, `∧` and `∃` are pairs, `∨` has two constructors, `False` has none, and `¬p` is `p → False`. Any two proofs of one statement are equal (@prop:typ-proof-irrelevance).
- To check a proof is to compute the type of a term, by one rule for each form of term (@alg:typ-type-check).
- An inductive type is given by its constructors, and its terms are the finite trees of constructors (@def:typ-inductive-type). `ℕ`, `List`, `Option`, `Or`, `And`, `False`, `Exists` and `Eq` are inductive types. Functions out of them are defined by cases.
- The recursor of an inductive type gives each structural recursion on it (@def:typ-recursor). For `ℕ` it is the recursion theorem of F1, and the function it gives is unique (@thm:typ-nat-rec). Induction is recursion into `Prop`. A recursion that is not structural needs a decreasing measure.
- Two terms are definitionally equal when computation brings them to the same term, and then `rfl` proves their equation (@def:typ-definitional-equality). `n + 0 = n` holds by computation, but `0 + n = n` needs induction (@prop:typ-zero-add).
