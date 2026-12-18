---
title: Functions as rules
---

F1 defined a function as a set of pairs, its graph (@def:function). In daily work a function is more often a rule: "square and add one". This section introduces the notation of Church for a function given by a rule, and the idea that a function of several arguments is a function of one argument whose values are functions.

## The function and its value

Mathematics writes $x^2 + 1$ both for the function and for its value at $x$. The sentence "$x^2 + 1$ is increasing" is about the function, and "$x^2 + 1$ is positive" is about each value. The notation $x \mapsto x^2 + 1$ separates the two, and Church wrote it as

$$ \lambda x.\, x^2 + 1 $$ {#eq:ulc-lambda}

in a paper of 1932 on the foundations of logic [@church1932]. The term $\lambda x.M$ is the function whose value at $x$ is $M$, and the variable $x$ is bound by the $\lambda$, as the $x$ of $\forall x$ is bound by the quantifier (@sec:for-all-there-exists). The application of a function $F$ to an argument $A$ is written $F A$, with no brackets round $A$. Applying @eq:ulc-lambda to $3$ gives the term $(\lambda x.\, x^2 + 1)\, 3$, and the rule of computation puts $3$ for $x$ in the body:

$$ (\lambda x.\, x^2 + 1)\, 3 \;\to\; 3^2 + 1. $$

This one rule, called β, is the whole computation of the λ-calculus. F4 used it in every chapter: `fun x => x ^ 2 + 1` is Lean's notation for @eq:ulc-lambda, and `(fun x => x ^ 2 + 1) 3` evaluates to `10` (@sec:typ-functions).

## Functions of several arguments

A function of two arguments, as $(x, y) \mapsto x - y$, needs no new notation. Take the first argument and give back a function of the second:

$$ \lambda x.\, \lambda y.\, x - y. $$

Applied to $5$, this gives $\lambda y.\, 5 - y$, the function that subtracts from $5$; applied to $5$ and then to $2$, it gives $5 - 2$. The application $F\,5\,2$ is read as $(F\,5)\,2$. This device is called currying, after Curry, who used it in all his work on combinators [@curry1958]. So functions of one argument are enough, and the λ-calculus has only those. Lean does the same. Its type `Nat → Nat → Nat` is `Nat → (Nat → Nat)`, and a function of two arguments is a function that returns a function. Applied to `5`, the function `fun x y => x - y` gives a function of type `Nat → Nat`, and applied to `5` and `2`, it gives `3`.

```lean
#check fun (x y : Nat) => x - y
#check (fun (x y : Nat) => x - y) 5
#reduce (fun (x y : Nat) => x - y) 5 2
```

```text
fun x y => x - y : Nat → Nat → Nat
(fun x y => x - y) 5 : Nat → Nat
3
```

## Rules and nothing else

Church's calculus goes one step further than the examples above: it drops the numbers, the $+$ and the $-$, and keeps only variables, application and $\lambda$. The pure calculus has no other terms. Then each term is a function, and each term can be applied to each term, also to itself: $\lambda x.\, x x$ applies its argument to itself. With no types to say what may be applied to what, a term can compute for ever, and @sec:ulc-beta-eta gives the shortest example. Chapter 2 adds types, which forbid $x x$, and the rest of this volume builds on them up to the type theory of Lean. The untyped calculus comes first because every typed calculus of the volume has its terms and its rule β, and because its theorems about substitution and reduction hold, with the same proofs, in all of them.

::: check chk:ulc-rules
1. Write the function $x \mapsto 2x + 1$ in λ-notation, apply it to $4$, and carry out the step of β.
2. Write the function $(x, y, z) \mapsto x + y z$ as a function of one argument at a time.
3. What is $(\lambda x.\, \lambda y.\, x - y)\, 5$ after one step of β, and what is the function it denotes?
:::
