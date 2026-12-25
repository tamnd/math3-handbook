---
title: "Inductive types"
---

System T has one inductive type, with its rules built in. A proof assistant takes a declaration instead, checks it, and makes the rules from it. F4 read declarations of Lean as definitions of types (@def:typ-inductive-type); this section reads them as rules.

::: definition def:indt-declaration (Inductive declaration)
An inductive declaration gives a name $T$, parameters $(p_1 : P_1) \cdots (p_k : P_k)$, a sort $s$, and a list of constructors. Write $T\,\vec{p}$ for $T\,p_1 \cdots p_k$. Each constructor has a type
$$ c : (a_1 : A_1) \to \cdots \to (a_m : A_m) \to T\,\vec{p}, $$
in which each $A_l$ may use $\vec{p}$ and $a_1, \dots, a_{l-1}$. An argument $a_l$ is recursive if $T$ occurs in $A_l$. Then $A_l$ must have the form $(y_1 : B_1) \to \cdots \to (y_r : B_r) \to T\,\vec{p}$ with $T$ in no $B_j$, and $r = 0$ is allowed.
:::

::: lean def:indt-declaration
:::

The condition on a recursive argument is strict positivity, the subject of @sec:indt-positivity. In Lean the declaration is written with `inductive`, the parameters after the name and the constructors after `|`. The parameters are the same in each constructor, so Lean leaves them out of the constructor types and makes them implicit arguments of the constructors. Mathlib has its own `Tree`, so with Mathlib open, put this block in a namespace:

```lean
inductive Tree (α : Type) where
  | leaf : Tree α
  | node (l : Tree α) (a : α) (r : Tree α) : Tree α
#check @Tree.node   -- {α : Type} → Tree α → α → Tree α → Tree α
```

Five declarations recur in this chapter: `Nat`, `List α`, `Tree α`, `Bool` with the constructors `false` and `true`, and `Empty` with no constructor. All but `Tree` are in the core of Lean.

## Four rules

A declaration gives four rules, after the four kinds of rules that Martin-Löf gave for each type of his theory, where the fourth is called the equality rule [@martinlof1984]. For `Tree α` they are these, with the motive $C$ a family of types over the trees.

1. Formation: `Tree α : Type` for each `α : Type`.
2. Introduction: `Tree.leaf : Tree α`, and `Tree.node l a r : Tree α` for `l r : Tree α` and `a : α`.
3. Elimination: from `z : C Tree.leaf` and a function `s` that gives `C (Tree.node l a r)` from `l`, `a`, `r` and values of `C l` and `C r`, a value of `C t` for each tree `t`.
4. Computation: the function of rule 3 gives `z` at `Tree.leaf`, and `s l a r` applied to its values at `l` and `r` at `Tree.node l a r`.

The formation and introduction rules are the declaration. The elimination rule is a new constant, the **eliminator** of the type, whose type states the rule, and the computation rules are its steps in the kernel. Lean calls the eliminator of $T$ the recursor `T.rec`. The name recursor stresses the use to define functions, and the name eliminator the place of the rule in the logic, beside the eliminations of Chapter 3. Lean makes other eliminators from it, such as `T.casesOn`, which drops the induction hypotheses.

The two extreme cases show what the rules say. `Bool` has two constructors with no arguments, so its eliminator takes a value at `false` and one at `true`: it is the conditional, with a type that may depend on the value. `Empty` has no constructors, so the eliminator needs no cases:

```lean
#check @Empty.rec   -- Empty.rec : (motive : Empty → Sort u_1) → (t : Empty) → motive t
```

From a term of `Empty` it gives a term of each type. The proposition `False` has the same declaration in `Prop`, and its eliminator is the rule of Chapter 3 that from $\bot$ any proposition follows. The motive is explicit since no case determines it.

The program of the chapter reads a declaration in a syntax close to Lean, with each constructor type written in full. `ParseDecl` takes the binary trees as

```text
inductive Tree (α : Type) | leaf : Tree α | node : (l : Tree α) → (a : α) → (r : Tree α) → Tree α
```

and `Chapter` holds the declarations of the chapter in this form, the bad ones of @sec:indt-positivity among them.
