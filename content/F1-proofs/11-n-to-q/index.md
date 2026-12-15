---
title: From ℕ to ℚ
---

What is the number $-3$? You can use it: you know that $5 + (-3) = 2$ and that $(-3) \cdot (-3) = 9$. But where does it come from, and why does minus times minus give plus? The same questions hold for $\frac23$, and for the number 2 itself. In school the number systems arrive one after the other, each with its rules, and the rules are learned, not proved. This chapter builds the systems in order from one start. The start is a short list of axioms for the natural numbers, due to Dedekind and Peano. From them we define addition, multiplication and order on $\mathbb{N}$ and prove their rules. Then two quotient sets, as in Chapter 6, give the integers and the rational numbers, each with its rules proved from the rules of the system before it.

::: figure fig:number-towers {fig=f1-number-towers width=0.8}
The number systems of this chapter, one inside the next. Each step adds new numbers, and with them an operation that the smaller system does not always allow: $\mathbb{Z}$ allows each subtraction, and $\mathbb{Q}$ allows each division by a number other than 0. The last step, to $\mathbb{R}$, adds least upper bounds. This chapter shows why that step is needed, and N1 makes it.
:::

@fig:number-towers shows the plan. At each step the new system has the old one inside it, with the same operations on the old numbers. At the end we meet the limit of the method. The rational numbers have gaps: the set of the rationals with square less than 2 is bounded above but has no least upper bound in $\mathbb{Q}$. The real numbers fill the gaps, and the last sections say what they must do and show the first steps of the construction in Lean.

The chapter is a long exercise in the tools of the earlier chapters. Each proof is short, and most proofs are by induction or by a check on representatives. The point is not that the rules are surprising. The point is that a few axioms are enough to prove all of them, and that you can see the proofs. Work through the computations with a friend: one person writes the rule, and the other checks that each step uses a rule that is already proved.

## Goals

After this chapter you can:

- state the Peano axioms, and test whether a set with a start and a step is a Peano system;
- state the recursion theorem, and explain why its proof builds a set of pairs;
- define addition, multiplication and the order on $\mathbb{N}$ by recursion, and prove their rules by induction;
- define the integers as classes of pairs of natural numbers, with their multiplication and their order, and check that each operation is well defined;
- define the rational numbers as classes of pairs of integers, prove that the field operations are well defined, and compute decimal expansions;
- prove that the set of the rationals with square less than 2 has no least upper bound in $\mathbb{Q}$;
- list the properties that the real numbers must have;
- read a Lean definition of the natural numbers and short Lean proofs about it.

## Prerequisites

You need the natural numbers and induction of Chapter 7 (@def:natural-numbers, @thm:induction) and recursive definitions (@prop:recursion-unique). From Chapter 6 you need equivalence relations, quotient sets and well-defined functions (@def:quotient-set, @prop:well-defined-quotient-map), the integers as classes of pairs (@def:int-pair, @prop:int-from-pairs), total orders (@def:total-order) and least upper bounds (@def:least-upper-bound). From Chapter 3 you need the proof that no rational number has the square 2 (@thm:no-rational-square-two). The section on decimals uses the pigeonhole principle of Chapter 10 (@cor:card-pigeonhole), and the proof on lowest terms uses the greatest common divisor and Bézout's identity of Chapter 8.
