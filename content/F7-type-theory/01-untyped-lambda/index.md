---
title: "The untyped λ-calculus"
---

In F4 every function was written with `fun`, and Lean computed with it: `(fun x => x ^ 2 + 1) 3` gave `10`. What are the rules of that computation, once numbers, types and every other feature are taken away? This chapter answers with the untyped λ-calculus of Church. Its terms are variables, applications $M N$ and functions $\lambda x.M$, and it has one rule of computation: $(\lambda x.M) N$ becomes $M$ with $N$ put for $x$. @fig:ulc-opening shows this rule at work on the term $(\lambda x.xx)((\lambda y.y)z)$. The term holds two places where the rule applies, and so it can compute in two ways; but all the ways end at the same term $zz$.

::: figure fig:ulc-opening {fig=f7-ulc-opening width=1.0}
The reduction graph of $(\lambda x.xx)((\lambda y.y)z)$. Each box is a term that the top term reaches, and each arrow is one step of the rule. Some paths take two steps and some take three, but every path ends at $zz$, the one term with no step out.
:::

The chapter defines the terms and their free and bound variables, and the renaming of bound variables that makes two terms the same. It defines substitution with the renaming that stops a free variable from being captured, and then it writes the same terms with de Bruijn indices, numbers in place of the bound variables, which is how Lean and every program of this volume store them. It defines β-reduction and η-reduction, and terms with and without a normal form. The main theorem is the Church-Rosser theorem: two reductions of one term can always be joined, so a term has at most one normal form. The proof uses the complete development $M^*$ of a term, which contracts all its redexes at once. The last sections compare the order in which redexes are contracted, and say why a calculus in which every term can be applied to itself cannot serve as a logic. The Go package `examples/F7/ulc` parses terms, translates them to indices, substitutes, reduces with a printed trace and computes $M^*$, so that every reduction in the text can be checked on a computer.

## Goals

After this chapter you can:

- read and write pure λ-terms, draw them as trees, and find their free variables;
- decide whether two terms are α-equivalent, and substitute a term for a variable with the renaming that avoids capture;
- translate a term to de Bruijn indices and back, and shift and substitute on indices;
- reduce a term by β and by η, find its normal form when it has one, and give terms that are weakly but not strongly normalizing;
- prove the Church-Rosser theorem with parallel reduction and complete developments, and conclude that normal forms are unique;
- run normal order and applicative order on a term, and say why normal order finds a normal form when applicative order does not.

## Prerequisites

From F1 you need bound variables (@sec:for-all-there-exists), functions (@def:function), relations, and proof by induction. From F2 you need the free occurrences of a variable and the substitution of a term for a variable in a formula, with the condition that the term is substitutable (@def:fol-term-substitution, @def:fol-substitutable, @fig:fol-capture). From F4 you need functions in Lean written with `fun` and their types (@sec:typ-functions), definitional equality (@def:typ-definitional-equality), and the kernel of Lean (@def:tac-proof-kernel). You do not need F5: its chapter on the λ-calculus uses the calculus as a model of computation, and the Link section at the end of this chapter says how the two chapters meet.
