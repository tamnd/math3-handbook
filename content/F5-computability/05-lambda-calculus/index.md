---
title: "The lambda calculus as a model of computation"
---

Chapters 1 to 4 built three models of computation: register machines, Turing machines and partial recursive functions. Each has a store of numbers or symbols and rules that change it. This chapter adds a model with no store at all. A λ-term is a function written as a rule, and the only step of computation is to apply a rule to an argument: $(\lambda x.\, M) N$ becomes $M$ with $N$ for $x$. Church built the calculus around 1932 as a foundation for logic, and it became the first model in which the undecidability of a problem was proved.

Numbers are coded as terms that iterate a function, so that $2$ is "apply $f$ twice". Recursion comes from a term $\mathsf{Y}$ with $\mathsf{Y} F = F (\mathsf{Y} F)$. With these two codes the calculus defines exactly the partial recursive functions. This closes the circle of Chapter 4, drawn again in @fig:lcalc-opening, where the dashed arrows of @fig:murec-opening are now solid.

::: figure fig:lcalc-opening {fig=f5-lcalc-opening width=1.0}
The four models of the volume. An arrow from one model to another means that every partial function computed in the first is computed in the second, and it names the result that proves it. The two arrows between the partial recursive functions and the λ-calculus are @prop:lcalc-recursive-definable and the second half of @thm:lcalc-equivalence of this chapter.
:::

A calculus whose steps may be taken in any order has a question that machines do not have: does the result depend on the order? The Church-Rosser theorem says that it does not, and the standardization theorem says that one fixed order, leftmost outermost, finds the result whenever there is one. These two theorems make the λ-calculus a model of computation rather than a set of equations.

The first section defines terms, free and bound variables, and substitution. The second defines β-reduction and normal forms, and the third proves the Church-Rosser theorem by parallel reduction. The fourth codes numbers, truth values and pairs, and the fifth builds recursion from fixed points. The sixth proves that the λ-definable functions are the partial recursive functions. The seventh removes the variables, with the combinators $\mathsf{S}$ and $\mathsf{K}$, and the eighth links the chapter to the typed terms of Lean. The Go package `examples/F5/lambda` parses and reduces terms, counts the steps, and translates terms into combinators, so that the numbers of the chapter can be checked on your own.

## Goals

After this chapter you can:

- read and write λ-terms, find their free variables, rename bound variables, and substitute without capture;
- reduce a term step by step, find its redexes, and tell normal order from applicative order;
- prove the Church-Rosser theorem with parallel reduction, and conclude that normal forms are unique;
- compute with Church numerals, truth values and pairs, including the predecessor;
- build recursive functions with fixed point combinators, and explain why $\mathsf{Y} F$ does not reduce to $F (\mathsf{Y} F)$;
- prove that a partial function is λ-definable exactly when it is partial recursive;
- translate a λ-term into the combinators $\mathsf{S}$ and $\mathsf{K}$ by bracket abstraction.

## Prerequisites

From F1 you need bound variables (@sec:for-all-there-exists) and induction. From F2 you need the substitution of a term for a variable (@def:fol-term-substitution) and the capture that it must avoid (@def:fol-substitutable). From Chapter 1 you need partial functions and $\simeq$ (@def:rgm-partial-function). From Chapter 3 you need the primitive recursive functions (@def:prec-primitive-recursive) and the coding of sequences (@prop:prec-coding). From Chapter 4 you need Kleene's normal form (@thm:murec-normal-form), the proof that a step is primitive recursive (@thm:murec-step-primitive), and the equivalence of the models (@thm:murec-equivalence).
