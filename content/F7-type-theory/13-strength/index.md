---
title: "Consistency and the strength of type theories"
---

Chapter 3 proved that the simply typed calculus has no closed proof of falsity, and Chapter 6 proved the same for System F. This chapter proves consistency in two ways, by normalization and by a model in sets. It then measures the strength of Lean against set theory with inaccessible cardinals, and places the weaker type theories below it. @fig:tstr-opening shows the ladder.

::: figure fig:tstr-opening {fig=f7-tstr-opening width=1.0}
A ladder of theories by consistency strength, from Heyting and Peano arithmetic on the lowest rung to ZFC with $n$ inaccessible cardinals at the top. Each rung proves the consistency of the rungs below it, but not its own. The type theories stand beside the theories of the same strength: System T beside Peano arithmetic, System F beside second-order arithmetic, and Lean with $n + 2$ universes above ZFC with $n$ inaccessibles.
:::

The Go package `examples/F7/tstr` computes the finite set model of the simply typed calculus. It also finds the numeral of a closed term of type `Nat` in the kernel of Chapter 9, or the axiom that stops it. The claims about Lean were checked with Lean 4.36.0 and Mathlib.

## Goals

After this chapter you can:

- explain why a proof of consistency needs a stronger theory;
- prove consistency from normalization, and prove canonicity;
- build the set model of the simply typed calculus and prove it sound;
- say what the axioms of Lean break and what they keep;
- place Lean, ZFC with inaccessibles and Martin-Löf type theory on one ladder.

## Prerequisites

You need Gödel's second incompleteness theorem (@thm:inc-second) from F2, the normalization theorems of Chapters 2, 6 and 9, W-types (@def:indt-w-type), and the three axioms of Lean (@sec:lkern-axioms).
