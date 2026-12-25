---
title: "Expressions and the environment"
---

The kernel reads terms in one form, the type `Lean.Expr`, and an environment gives the constants their meaning.

## Kernel expressions

::: definition def:lkern-expression (Kernel expression)
A **kernel expression** of Lean 4 is a value of the type `Lean.Expr`, built by twelve constructors:

1. `bvar i`, the bound variable with de Bruijn index $i$;
2. `fvar x`, a free variable, which stands for a hypothesis of the local context;
3. `mvar m`, a metavariable, a hole that the elaborator has still to fill;
4. `sort u`, the sort $\mathrm{Sort}\,u$ for a level $u$;
5. `const c us`, the constant named $c$ with a list $us$ of levels;
6. `app f a`, the application of $f$ to $a$;
7. `lam x A b bi`, the λ-term $\lambda x{:}A.\,b$, with a binder name $x$ and the binder information $bi$;
8. `forallE x A B bi`, the Π-type $\Pi x{:}A.\,B$;
9. `letE x A v b nd`, the local definition $\mathrm{let}\ x : A := v;\ b$;
10. `lit l`, a literal: a natural number `natVal n` or a string `strVal s`;
11. `mdata d e`, the expression $e$ with metadata $d$;
12. `proj S i e`, the field number $i$, counted from 0, of $e$, a term of the structure $S$.

A level is `zero`, `succ u`, `max u v`, `imax u v`, a parameter `param p`, or a level metavariable.
:::

::: lean def:lkern-expression
:::

The binder information of `lam` and `forallE`, which says whether the argument is explicit, implicit or an instance, is for the elaborator. The kernel ignores it, as it ignores the flag `nd` of `letE` and the metadata of `mdata`.

The kernel accepts no metavariables. Before it checks a declaration, it tests that the type and the value contain neither `mvar` nor `fvar`, and it refuses the declaration otherwise. Free variables appear only inside the checker. When it goes under the binder of $\lambda x{:}A.\,b$, it replaces `bvar 0` in $b$ by a new `fvar` with the type $A$. This is the locally nameless way of Chapter 1: bound variables are numbers (@def:ulc-de-bruijn), and free variables have names, so no capture can happen. The name $x$ in `lam x A b bi` is kept only for printing.

`fun (f : N → N) (x : N) => f (f x)` is the value of the definition `twice` of a small file, which @sec:lkern-print-axioms exports. In this value each `f` is `bvar 1` and `x` is `bvar 0`, since a de Bruijn index counts the binders between a variable and its own binder. @fig:lkern-expr draws the tree, which `lkern -tree twice` prints. The arrow `N → N` is a Π-type whose body does not use its variable, with a binder name that the elaborator made up.

::: figure fig:lkern-expr {fig=f7-lkern-expr width=1.0}
The kernel expression of `fun (f : N → N) (x : N) => f (f x)` as a tree. Each node is a constructor of `Lean.Expr`. The type `N → N` of `f` is a `forallE` node. Each bound variable has the colour of its binder, which is named below it.
:::

The elaborator spells out the notation, the type classes and the levels of each constant, and each numeral of the source becomes an application of `OfNat.ofNat` to a literal (@exr:lkern-expr-succ).

## The environment

::: definition def:lkern-environment (Environment of Lean)
The [[typing-environment|environment]] of the kernel maps names to constants. Each constant has a name, a list of level parameters and a type, and is of one of eight kinds:

1. an axiom, with no value;
2. a definition, with a value and a reducibility hint: `opaque`, `abbrev`, or `regular h` with a height $h$;
3. a theorem, with a value;
4. an opaque constant, with a value that the kernel never unfolds;
5. one of the four constants of quotients (@def:lkern-quot);
6. an inductive type, with its parameters, indices and constructors;
7. a constructor, with its inductive type and its number of fields;
8. a recursor, with its computation rules.

A declaration may use only the constants that are already in the environment, with the exception of the types and constructors of one mutual inductive block, and a name is declared once.
:::

::: lean def:lkern-environment
:::

This is the global environment of @def:cic-environment, with more kinds. The kernel checks that the type of a theorem is a proposition, and it treats a theorem as having the hint `opaque`, so the check of @sec:lkern-checking unfolds it last. An opaque constant is checked like a definition, but it enters the environment like an axiom with a known witness, so its value is never unfolded.

The kernel does not trust the hints: a hint only orders the unfolding in @sec:lkern-checking, and the source of Lean says that the hints "only affect performance". The elaborator gives a definition the height one more than the greatest height of a regular definition in its value. So in the small file above, `twice` has the height 1, and `two := twice s z` has the height 2.

::: check chk:lkern-expressions
1. Write the kernel expression of `fun (a b : Prop) => a` with de Bruijn indices.
2. A tactic leaves a metavariable in a proof term. What does the kernel do with the declaration?
:::
