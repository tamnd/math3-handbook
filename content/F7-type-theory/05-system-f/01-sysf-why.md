---
title: "One program for every type"
---

In the simply typed λ-calculus a term has its types written in it. The identity on the atom $o$ is $\lambda x{:}o.x$, of the type $o \to o$, and the identity on $o \to o$ is $\lambda x{:}o \to o.x$, another term. Composition, the swap of a pair and every function on lists come in one copy for each type, and the copies differ only in their labels. The computation is the same in each copy: after the types are erased, all the identities are $\lambda x.x$.

Lean does not work like this. The identity of its library is declared once, as `def id {α : Sort u} (a : α) : α := a`, and `id 3`, `id true` and `id id` all check. The type `α` is an argument of `id`, written in braces because Lean finds it from the other argument.

System F makes the type argument a part of the calculus. A type can be a variable $X$, a term can take a type as an argument, written $\Lambda X.M$, and a term can be applied to a type, written $M\,[A]$. The identity is
$$ \mathrm{id} = \Lambda X.\lambda x{:}X.x \quad\text{of the type}\quad \forall X.X \to X, $$
and $\mathrm{id}\,[A]$ is the identity $\lambda x{:}A.x$ of each type $A$. The type $\forall X.X \to X$ says: for every type $X$, a function from $X$ to $X$.

Composition is a single term of this kind too:
$$ \begin{aligned} \mathrm{comp} &= \Lambda X.\Lambda Y.\Lambda Z.\lambda g{:}Y \to Z.\lambda f{:}X \to Y.\lambda x{:}X.g\,(f\,x) \\ &:\ \forall X.\forall Y.\forall Z.(Y \to Z) \to (X \to Y) \to X \to Z. \end{aligned} $$
The type of a term of System F tells much about what the term does, since the term has to work in the same way at every type. @sec:sysf-parametricity makes this precise.

Girard found the calculus in 1972 as the system of proof terms of second-order logic, and named it System F [@girard1972]. Reynolds found it in 1974 as the polymorphic λ-calculus, a language in which one program serves many types [@reynolds1974]. These are the two sides of the Curry-Howard correspondence of Chapter 3, and this chapter uses both.
