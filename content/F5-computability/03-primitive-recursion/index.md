---
title: "Primitive recursive functions and the Ackermann function"
---

Chapters 1 and 2 described an algorithm as a machine that runs. This chapter describes a large class of algorithms without any machine at all. Start from three kinds of functions that need no computing: the constant $0$, the successor $x + 1$, and the projections that pick out one argument. Then close the class under two rules: put functions inside functions, and define a function by recursion on its last argument. The functions so obtained are the primitive recursive functions. Addition, multiplication, powers, the primes and the codes of sequences of Chapter 1 are among them, and so is almost every function of number theory that one meets in practice. They are all total and all computable, and each one comes with a bound on its running time that can be read from its definition.

Are they all the computable total functions? No. @fig:prec-opening shows the function that Ackermann and Péter used to prove it. Its first rows are $n + 1$, $n + 2$ and $2n + 3$, slow and harmless. The row $m = 3$ is $2^{n + 3} - 3$, and the row $m = 4$ is a tower of powers of $2$. A program with a stack computes every value, but no primitive recursive function grows as fast as $n \mapsto A(n, n)$.

::: figure fig:prec-opening {fig=f5-prec-opening width=1.0}
The values $A(m, n)$ of the Ackermann-Péter function of @def:prec-ackermann for $m, n \le 4$. Each row is the previous row iterated: $A(m + 1, n + 1) = A(m, A(m + 1, n))$. The rows $m = 0, 1, 2, 3$ are $n + 1$, $n + 2$, $2n + 3$ and $2^{n + 3} - 3$. In the row $m = 4$, the value $A(4, n)$ is a tower of $n + 3$ twos, less $3$: $A(4, 0) = 2^{2^{2}} - 3 = 13$, $A(4, 1) = 2^{2^{2^{2}}} - 3 = 65\,533$, and $A(4, 2) = 2^{65\,536} - 3$ has $19\,729$ decimal digits.
:::

The first section sets up the initial functions and composition, and the second adds primitive recursion and proves that every function so defined is computable. The third section builds the predicates and the bounded search, and shows that the codes of Chapter 1 are primitive recursive. The fourth gives a programming language, LOOP, in which the number of passes of each loop is fixed on entry, and proves that it computes exactly the primitive recursive functions. The fifth allows a recursion to look at all earlier values. The sixth studies the Ackermann-Péter function: it is computable, and it grows faster than every primitive recursive function. The seventh proves the same kind of result by a diagonal argument, and draws the lesson that leads to the partial functions of Chapter 4. The Go package `examples/F5/prec` evaluates primitive recursive terms and counts the calls, runs LOOP programs, and computes the Ackermann-Péter function with a stack, so that each number in the text can be checked on your own.

## Goals

After this chapter you can:

- build functions from the initial functions by composition and primitive recursion, and draw the derivation tree of a function;
- prove that a function or a predicate is primitive recursive with the closure rules: bounded sums and products, bounded quantifiers, definition by cases and bounded minimization;
- show that the primes, the $n$-th prime and the codes of sequences of Chapter 1 are primitive recursive;
- write LOOP programs, and translate between LOOP programs and primitive recursive definitions in both directions;
- define a function by course-of-values recursion, and reduce it to primitive recursion with the codes of sequences;
- compute values of the Ackermann-Péter function by hand and with a stack, prove its monotonicity, and prove that it grows faster than every primitive recursive function;
- explain why no computable list of total functions contains every total computable function.

## Prerequisites

From Chapter 1 you need register programs and computable functions (@def:rgm-program, @def:rgm-computable), the macros of @prop:rgm-macro, the decidable sets (@def:rgm-decidable), the pairing $\pi$ and the codes of sequences (@eq:rgm-pairing, @thm:rgm-sequence-coding). From F1 you need induction and definitions by recursion (@prop:recursion-unique). The Ackermann function of D12 (@def:dsu-ackermann) and the coding of formulas in F2 (@def:inc-godel-number) appear beside the functions of this chapter, and the chapter recalls what it uses from them.
