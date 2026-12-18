---
title: "The lambda calculus as a model of computation"
---

Chapters 1 to 4 built three models of computation: register machines, Turing machines and partial recursive functions. This chapter adds a model with no store at all. A λ-term is a function written as a rule, and the only step of computation is to apply a rule to an argument: $(\lambda x.\, M) N$ becomes $M$ with $N$ for $x$. Church built the calculus around 1932 as a foundation for logic, and it became the first model in which the undecidability of a problem was proved.

Numbers are coded as terms that iterate a function, so that $2$ is "apply $f$ twice". Recursion comes from a term $\mathsf{Y}$ with $\mathsf{Y} F = F (\mathsf{Y} F)$. With these two codes the calculus defines exactly the partial recursive functions. This closes the circle of Chapter 4, drawn again in @fig:lcalc-opening, where the dashed arrows of @fig:murec-opening are now solid.

::: figure fig:lcalc-opening {fig=f5-lcalc-opening width=1.0}
The four models of the volume. An arrow from one model to another means that every partial function computed in the first is computed in the second, labelled by the result that proves it. The two arrows between the partial recursive functions and the λ-calculus are @prop:lcalc-recursive-definable and the second half of @thm:lcalc-equivalence of this chapter.
:::

Steps may be taken in any order. The Church-Rosser theorem says that the result does not depend on the order, and the standardization theorem that one fixed order finds the result whenever there is one.

The Go package `examples/F5/lambda` parses and reduces terms, counts the steps and translates terms into combinators, so that the numbers of the chapter can be checked on your own.

## Goals

After this chapter you can:

- substitute in λ-terms without capture, and reduce them by normal and applicative order;
- prove the Church-Rosser theorem by parallel reduction, and conclude that normal forms are unique;
- compute with Church numerals, truth values and pairs, and define recursion by fixed points;
- prove that the λ-definable functions are the partial recursive functions;
- translate λ-terms into the combinators $\mathsf{S}$ and $\mathsf{K}$.

## Prerequisites

You need bound variables from F1 (@sec:for-all-there-exists), and substitution and capture from F2 (@def:fol-term-substitution, @def:fol-substitutable). From this volume you need partial functions (@def:rgm-partial-function), primitive recursion and the coding of sequences (@def:prec-primitive-recursive, @prop:prec-coding), and Kleene's normal form (@thm:murec-normal-form).
