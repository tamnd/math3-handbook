---
title: "Partial recursive functions and the Church-Turing thesis"
---

Chapter 3 ended with a lesson: a class of total functions that can be listed by an algorithm misses some total computable function. This chapter takes the way out. It adds one more rule to the rules of Chapter 3, an unbounded search: the least $y$ with $f(x, y) = 0$. The search may never stop, so the functions it gives are partial, like the functions that register programs compute. They are the partial recursive functions, also called the μ-recursive functions.

The main theorem says that the partial recursive functions are exactly the computable functions of Chapter 1. One direction compiles each recursive term into a register program. The other codes each run of a program by a number, and finds the run by a search. Together with Chapter 2 this closes a circle of simulations, drawn in @fig:murec-opening: register machines, Turing machines and partial recursive functions compute the same partial functions. Chapter 5 adds the λ-calculus to the circle.

::: figure fig:murec-opening {fig=f5-murec-opening width=1.0}
The circle of simulations. An arrow from one model to another means that every partial function computed in the first model is computed in the second. The arrow names the result that proves it: @thm:turm-simulates-regm and @thm:turm-regm-simulates of Chapter 2, @thm:murec-recursive-computable and @thm:murec-normal-form of this chapter. The dashed arrows to and from the λ-calculus are proved in Chapter 5.
:::

The agreement of so many models, defined in such different ways, is the main evidence for the Church-Turing thesis: the computable functions of Chapter 1 are exactly the functions that some algorithm computes. The thesis is not a theorem, and the chapter says what it claims, what supports it, and how the rest of the volume uses it.

The first section defines the search, and the second the partial recursive functions, with the rules for composing partial functions. The third compiles recursive terms into register programs. The fourth codes the configurations of a register machine by numbers and proves that a step is primitive recursive. It then proves Kleene's normal form theorem: every computable function is $U(\mu s \, T(e, x, s))$ for a fixed primitive recursive $T$ and $U$. The fifth draws the equivalence of the models from it, and the sixth states the Church-Turing thesis. The seventh reads the same results in Mathlib. The Go package `examples/F5/mu` evaluates partial recursive terms with a budget, compiles them into register programs, and computes $T$ and $U$ on codes of runs. With it you can check the numbers of the chapter on your own.

## Goals

After this chapter you can:

- evaluate a minimization, and tell when it is undefined, both because no $y$ is found and because the search meets an undefined value;
- prove that a function is partial recursive, and compose partial functions with the right domains;
- compile a partial recursive term into a register program, and explain each block;
- code a configuration of a register machine and a whole run by numbers, and check a run with Kleene's predicate $T$;
- prove Kleene's normal form theorem, and conclude that one unbounded search suffices;
- state the equivalence of register machines, Turing machines and partial recursive functions, and use it to move between the models;
- state the Church-Turing thesis, say what it does not claim, and use it the way this volume does.

## Prerequisites

From Chapter 1 you need partial functions and the notation $\simeq$ (@def:rgm-partial-function), computable functions (@def:rgm-computable), configurations and runs (@def:rgm-configuration), the macros (@prop:rgm-macro) and the numbering of programs (@prop:rgm-numbering). From Chapter 2 you need @thm:turm-equivalence. From Chapter 3 you need the primitive recursive functions (@def:prec-primitive-recursive), the closure rules with bounded minimization (@thm:prec-closure, @def:prec-bounded-minimization) and the coding of sequences (@prop:prec-coding).
