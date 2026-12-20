---
title: Summary
---

- System T adds the numbers and a recursor $R_A$ at each type to the simply typed calculus (@def:indt-system-t, @fig:indt-system-t). Its terms are strongly normalizing (@thm:indt-system-t-sn), and they define the functions that Peano arithmetic proves total (@thm:indt-system-t-pa).
- A declaration gives formation, introduction, elimination and computation rules (@def:indt-declaration, @fig:indt-opening). The recursor has a minor premise for each constructor, a hypothesis for each recursive argument, and a motive that may depend on the value (@def:indt-recursor, @fig:indt-recursor). Its ι-rules keep the type (@thm:indt-recursor-type), when each recursive argument has the type $T\,\vec{p}$, a value with $n$ constructors takes $n$ ι-steps (@prop:indt-iota, @fig:indt-iota), and into `Prop` it is induction (@prop:indt-induction).
- A negative constructor gives a term with no normal form, and in `Prop` a proof of `False` (@thm:indt-negative, @fig:indt-negative), so declarations must be strictly positive (@def:indt-positive).
- W-types are types of well-founded trees (@def:indt-w-type, @fig:indt-w-tree). They hold ℕ, lists and trees up to function extensionality (@prop:indt-nat-w), and are initial algebras (@thm:indt-w-initial).
- Families have indices that the constructors fix (@def:indt-family, @fig:indt-families). Structures are one-constructor types with projections from the recursor (@prop:indt-projection).
- Lean compiles structural recursion through `brecOn` (@prop:indt-compile, @fig:indt-compile), and well-founded recursion through `Acc` and `WellFounded.fix`, whose equation is a theorem (@prop:indt-acc, @fig:indt-acc).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R_A$ | the recursor of System T at the type $A$ | @sec:indt-system-t |
| $\underline{k}$ | the numeral of $k$ in System T | @sec:indt-system-t |
| $T.\mathrm{rec}$ | the recursor of an inductive type $T$ | @sec:indt-recursor |
| $M_c$ | the minor premise of a constructor $c$ | @sec:indt-recursor |
| $\mathrm{W}_{a : A}\,B\,a$ | the W-type of labels $A$ and branches $B$ | @sec:indt-w-types |
| $\mathrm{sup}\,a\,f$ | the node of a W-tree with label $a$ | @sec:indt-w-types |
| $b_l$ | the table of the values at the tails of $l$ | @sec:indt-compile |
