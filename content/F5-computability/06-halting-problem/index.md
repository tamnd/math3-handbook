---
title: "Universal machines and the halting problem"
---

Chapter 1 numbered the register programs, and Chapter 4 coded their runs by numbers. This chapter turns these codes into two results. The first is positive: one program, the universal program, runs every program from its number, so one machine does the work of all. The second is negative: no program decides whether a given program halts on a given input. Both come from the same idea, a program that reads programs as data, and @fig:halt-opening shows how the second follows by Cantor's diagonal argument.

::: figure fig:halt-opening {fig=f5-halt-opening width=1.0}
The halting table. For twelve numbers $e$ and the same twelve numbers $x$, the cell in row $e$ and column $x$ is filled when $P_e$ halts on $x$ and empty when the run never ends. The cells with $x = e$ form the diagonal and are framed. The row $D$ below is filled exactly where the diagonal is empty. A program $D$ that halts on $e$ exactly when the cell $(e, e)$ is empty differs from every row, in every such table, so it is no $P_e$. That is the proof of @thm:halt-halting.
:::

The Go package `examples/F5/univ` has the universal program, the s-m-n transformer and the dovetailing, so that every trace of the chapter can be rerun with the package.

## Goals

After this chapter you can:

- find the number of a short program and the program of a number, and produce many indices of one function;
- explain how the universal program runs a program from its number, and follow its trace;
- state and prove the s-m-n theorem, and use it to build programs from programs;
- prove that the halting problem is undecidable, both for $K$ and for pairs;
- prove that the busy beaver function eventually exceeds every total computable function;
- list the inputs on which a program halts by dovetailing, and say why the obvious order fails.

## Prerequisites

From Chapter 1 you need the numbering of programs $P_e$ and $\varphi_e$ (@prop:rgm-numbering), the macros (@prop:rgm-macro) and the diagonal argument of @thm:rgm-uncomputable-exists. From Chapter 2 you need computable functions on words (@def:turm-computable), @thm:turm-equivalence, the busy beaver functions (@def:turm-busy-beaver) and @exr:turm-two-symbols-proof. From Chapter 3 you need the closure rules (@thm:prec-closure) and the coding of sequences (@prop:prec-coding). From Chapter 4 you need Kleene's normal form (@thm:murec-normal-form), the step function (@thm:murec-step-primitive) and @thm:murec-recursive-computable.
