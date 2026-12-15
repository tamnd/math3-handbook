---
title: Inductive types
---

The types so far came with Lean: `ℕ`, `Bool`, the function types. This section makes new types. One form of definition, the inductive type, gives the natural numbers, lists, trees, and also the connectives of @sec:typ-propositions.

## Constructors

F1, @sec:numbers-in-lean made a copy of the natural numbers with two lines, one for `zero` and one for `succ`. Each line names a way to build a term of the new type. The same form works for any finite list of ways.

```lean
namespace F4

inductive Day where
  | mon | tue | wed | thu | fri | sat | sun
  deriving Repr

def Day.next : Day → Day
  | mon => tue | tue => wed | wed => thu | thu => fri
  | fri => sat | sat => sun | sun => mon

#eval Day.next Day.sun

end F4
```

```text
F4.Day.mon
```

::: definition def:typ-inductive-type (Inductive type) {lean="none: a form of definition of the type theory, not one declaration"}
An **inductive type** $T$ is given by a finite list of **constructors**. Each constructor is a function whose type ends in $T$, and whose arguments may be terms of $T$ itself. The terms of $T$ are the terms built by finitely many applications of the constructors. Terms built by different constructors are different, and each constructor is injective.
:::

The type `Day` has seven constructors with no arguments. The type `Bool` of Lean is the same with two, `false` and `true`. The natural numbers have a constructor with an argument of the type being defined: `Nat.succ` takes a natural number and gives one. The command `#print` shows the definition.

```lean
#print Nat
```

```text
inductive Nat : Type
number of parameters: 0
constructors:
Nat.zero : ℕ
Nat.succ : ℕ → ℕ
```

The numeral `3` stands for `Nat.succ (Nat.succ (Nat.succ Nat.zero))`, though the kernel of Lean stores numerals in binary for speed. @fig:typ-nat-tree draws the term as a chain of constructors.

::: figure fig:typ-nat-tree {fig=f4-typ-nat-tree width=1.0}
The term `3 : ℕ` as a tree of constructors: `succ` applied three times, with `zero` at the bottom. A term of an inductive type is a finite tree whose nodes are constructors.
:::

The last sentence of @def:typ-inductive-type is the content of the axioms of Peano: `succ n ≠ zero`, and `succ m = succ n` gives `m = n`. Lean proves both from the definition of the type, with no axiom.

```lean
example (n : ℕ) : n + 1 ≠ 0 := Nat.succ_ne_zero n
example (m n : ℕ) (h : m + 1 = n + 1) : m = n := Nat.succ.inj h
```

## Parameters: lists and options

An inductive type can take a type as a parameter. The type of lists of terms of `α` has two constructors: the empty list, and a term put in front of a list.

```lean
namespace F4

inductive MyList (α : Type) where
  | nil : MyList α
  | cons (a : α) (l : MyList α) : MyList α

#check MyList.cons 1 (MyList.cons 2 MyList.nil)

end F4
```

```text
MyList.cons 1 (MyList.cons 2 MyList.nil) : MyList ℕ
```

The `List` of Lean has the same two constructors, `List.nil` and `List.cons`, written `[]` and `a :: l`. So `[1, 2, 3]` is `1 :: 2 :: 3 :: []`, the tree of @fig:typ-list-tree.

::: figure fig:typ-list-tree {fig=f4-typ-list-tree width=1.0}
The list `[1, 2, 3]` as a tree of constructors. Each `cons` node has two children: the head, a term of `ℕ`, and the tail, a term of `List ℕ`. The last tail is `nil`.
:::

The type `Option α` has the constructors `none` and `some a`. It is the type of a value that may be missing, as the predecessor of a natural number, which `0` does not have.

```lean
def F4.pred? : ℕ → Option ℕ
  | 0 => none
  | n + 1 => some n

#eval (F4.pred? 0, F4.pred? 5)
```

```text
(none, some 4)
```

## Pattern matching

A function out of an inductive type is defined by one case for each constructor, as `Day.next` and `F4.pred?` are. Lean checks that the cases cover every constructor, and reports a missing one as an error. A binary tree with a number at each node shows the form with two recursive arguments.

```lean
namespace F4

inductive BTree where
  | leaf : BTree
  | node (l : BTree) (a : ℕ) (r : BTree) : BTree

def BTree.sum : BTree → ℕ
  | leaf => 0
  | node l a r => l.sum + a + r.sum

def BTree.mirror : BTree → BTree
  | leaf => leaf
  | node l a r => node r.mirror a l.mirror

#eval (BTree.node (.node .leaf 1 .leaf) 2 .leaf).sum

end F4
```

```text
3
```

The functions `sum` and `mirror` call themselves, on the subtrees `l` and `r`. Such a definition is a recursion, and @sec:typ-recursion says why Lean accepts it.

## Logic as inductive types

The connectives of @sec:typ-propositions are inductive types too, in `Prop`. The type `Or a b` has two constructors, and `False` has none.

```lean
#print Or
#print False
```

```text
inductive Or : Prop → Prop → Prop
number of parameters: 2
constructors:
Or.inl : ∀ {a b : Prop}, a → a ∨ b
Or.inr : ∀ {a b : Prop}, b → a ∨ b
inductive False : Prop
number of parameters: 0
constructors:
```

This explains the rules. A proof of `a ∨ b` was built by one of two constructors, so to use it you give one case for each (@fig:typ-or-cases). A proof of `False` would be built by a constructor, and there is none; so a function out of `False` needs no cases, and it has every type. The type `And a b` has one constructor with two arguments, and `Exists P` has one constructor that takes a witness `w` and a proof of `P w`. Equality is an inductive type with the one constructor `Eq.refl`, which `rfl` uses.

::: figure fig:typ-or-cases {fig=f4-typ-or-cases width=1.0}
A proof of `a ∨ b` is one of two boxes: `Or.inl ha` or `Or.inr hb`. To prove `c` from it, give a function from each box to `c`. The two arrows meet at `c`, and that is `Or.elim`.
:::

A type with one constructor is a *structure*. Its arguments are its fields, and Lean gives each field a name and a projection, as `h.1` and `h.2` for `And`. Chapter 4 builds the structures of algebra in this way.

An inductive type can also be a family of types, indexed by terms. The order `m ≤ n` on `ℕ` is the family `Nat.le m n` with two constructors: `n ≤ n`, and from `n ≤ m` to `n ≤ m + 1`. @exr:typ-even defines the even numbers in this way.

::: check chk:typ-inductive
1. How many terms does an inductive type with the constructors `a`, `b` and `c`, none with arguments, have?
2. Give the constructors of `Option Bool`, and list all its terms.
3. Why can a function out of `False` be defined with no cases?
:::
