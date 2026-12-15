---
title: Notes
---

## History

Type classes come from programming languages. Wadler and Blott proposed them in 1989 for the language Haskell, to give one name such as `+` or `==` to many functions in a regular way [@wadler1989]. Their paper also gave the translation that compilers still use. A class becomes a record of functions, called a dictionary, and a function with a class constraint becomes a function with one more argument, the dictionary. This is the instance argument of Section 4.3, and the search for an instance is the search for the right dictionary.

Proof assistants took the idea for mathematics, where the dictionaries hold proofs as well as functions. In Coq, the Mathematical Components library built its hierarchy of algebra with records and with canonical structures, a mechanism of unification hints. Garillot, Gonthier, Mahboubi and Rideau described this design, the packed classes, in 2009 [@garillot2009]. The Lean 3 library Mathlib used type classes for its hierarchy from the start, and its paper of 2020 describes the design and its costs [@mathlib2020].

The instance search of Lean 3 was a depth-first search with no table. Selsam, Ullrich and de Moura showed that it took exponential time on towers of diamonds and that it could loop on cycles of instances, and both appear in a library of the size of Mathlib. Their tabled resolution, with a table of the goals that it has started and solved, is the search of Lean 4 [@selsam2020]. The program of Section 4.4 keeps the table of solved goals only.

The diamonds of Section 4.4 have a name and a fix. Affeldt, Cohen, Kerjean, Mahboubi, Rouhling and Sakaguchi studied the paths of inheritance that compete in a hierarchy for analysis, and they called the fix forgetful inheritance [@affeldt2020]. A class keeps a field for each structure that a path below it can build, such as `nsmul` in `AddMonoid`, so that each instance can fill the field with the value that it already has.

## Where it goes

Chapter 5 is a tour of the folders of Mathlib, where the classes of Section 4.5 live in `Mathlib/Algebra`. Chapter 7 returns to `decide`, `norm_num` and `push_cast` among the tactics that compute. Chapter 8 makes sets, functions and quotients into types, with the subtypes and coercions of this chapter. Chapter 9 uses `Module` and the bundled linear maps to formalize a chapter of A1. In other volumes, A3 Groups gives the theory behind `Group`, and F7 Type Theory gives the rules of the inductive types and records behind structures.

## Other books

*Theorem Proving in Lean 4* [@avigad2024tpil] has a chapter on structures and records and a chapter on type classes, with output parameters, default instances and coercions in more detail. *Mathematics in Lean* [@avigad2020mil] has a chapter on hierarchies, which builds a small algebraic hierarchy by hand and explains forgetful inheritance on it. For the design of the hierarchy, read the paper on Mathlib [@mathlib2020] and the paper on packed classes [@garillot2009]; the second shows how a library with other tools solves the same problems.
