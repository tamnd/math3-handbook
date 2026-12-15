---
title: Summary
---

- A structure is an inductive type with one constructor, whose arguments are named fields (@def:cls-structure). Lean defines a projection for each field. A value is written with the constructor, with angle brackets, or with the names of the fields, and the eta rule holds by `rfl`.
- A field can hold a proof, so a value of the structure carries its proof. `Rat` holds a numerator, a denominator, and proofs that the fraction is in lowest terms. `extends` copies the fields of a parent, and a field shared by two parents appears once.
- The subtype `{x : α // p x}` holds a value and a proof that `p` holds for it (@def:cls-subtype). A subtype is a type, and a set `{x | p x}` is a predicate.
- A bundled notion keeps the data and its proofs in one structure, as the linear maps `V →ₗ[ℝ] W` do (@def:cls-bundled). Mathlib bundles the maps that it composes, and keeps properties such as `Continuous f` unbundled.
- A type class is a structure whose values Lean finds by itself (@def:cls-type-class). An instance is a declared value of a class (@def:cls-instance). An argument in square brackets is found by instance search. Notation such as `+` and numerals goes through the classes `HAdd`, `Add` and `OfNat`.
- Instance search chains instances, with instance arguments as new goals, and goes back when a goal fails (@def:cls-instance-search, @alg:cls-instance-search). `#synth` shows the result. Two paths to one instance form a diamond, and Mathlib makes the two values equal by `rfl`.
- The algebraic hierarchy is a graph of classes linked by `extends` (@def:cls-algebraic-hierarchy). `Group.ofLeftAxioms` makes a group from three axioms (@prop:cls-group-from-monoid). `Module K V` with `Field K` and `AddCommGroup V` gives the eight axioms of a vector space (@prop:cls-module-is-vector-space).
- A coercion is a function that Lean inserts and shows as `↑` (@def:cls-coercion). The casts `Nat.cast`, `Int.cast` and `Rat.cast` link `ℕ`, `ℤ`, `ℚ` and `ℝ`. They respect addition (@prop:cls-cast-add) and the other operations, which `push_cast`, `norm_cast` and `exact_mod_cast` use. They do not respect the subtraction of `ℕ`.
- A proposition is decidable when an instance of `Decidable p` gives a Boolean that reflects it (@def:cls-decidable). `if` and `decide` need such an instance. Equality of real numbers is decidable only by classical logic, so a definition that tests it must be `noncomputable`.
