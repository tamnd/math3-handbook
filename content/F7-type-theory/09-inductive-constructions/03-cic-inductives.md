---
title: "Inductive declarations"
---

Chapter 8 read a declaration as rules. Before the kernel adds those rules to the environment, it checks that they keep the calculus consistent. It then reduces mutual and nested declarations to the plain kind.

::: definition def:cic-inductive (Conditions on a declaration)
Let $\mathcal{E}$ be a well-formed environment. A declaration of $T$ with the parameters $(\vec{p} : \vec{P})$ and the type former
$$ T : (\vec{p} : \vec{P}) \to (\vec{\imath} : \vec{I}) \to \mathrm{Sort}\,\ell, $$
with constructors $c_j : (\vec{p} : \vec{P}) \to (a_1 : A_1) \to \cdots \to (a_m : A_m) \to T\,\vec{p}\,\vec{e}$, is admissible in $\mathcal{E}$ when:

1. the type of $T$ is a type in $\mathcal{E}$;
2. the type of each $c_j$ is a type in $\mathcal{E}$ with $T$ added as an axiom;
3. each constructor and each occurrence of $T$ in it has $\vec{p}$, in order, as its first arguments, so that the parameters are uniform;
4. $T$ is strictly positive in each $A_i$ (@def:indt-positive);
5. if $\ell > 0$, then each $A_i$ has a type $\mathrm{Sort}\,u_i$ with $u_i \le \ell$.

The recursor $T.\mathrm{rec}$ of @def:indt-recursor then takes all the arguments explicitly, in the order parameters, motive, minor premises, indices, major premise. Its motive ends in $\mathrm{Sort}\,u$ for each level $u$ if $\ell > 0$, and in `Prop` if $\ell = 0$.
:::

::: lean def:cic-inductive
:::

Condition 5 is the universe constraint, and it does not apply to the parameters: `List (α : Type) : Type` is admissible. A constructor `Big.mk : Type → Big` of `Big : Type` breaks the constraint, since `Type` has the sort `Type 1`. Lean 4.36.0 refuses `Big`: the parameter of `Big.mk` has the type `Type` at universe level 2, which is not less than or equal to level 1, the level of `Big`. With `Big` the type `Type` would fit inside `Type`, and the paradox of Chapter 10 would follow. In `Prop` the constraint is not needed, because an impredicative sort may hold anything. Instead, the motive is restricted: a type in `Prop` eliminates only into `Prop` in the kernel of the chapter. Lean lets some propositions, such as `Eq` and `Acc`, eliminate into every sort, and Chapter 10 says which ones.

The kernel of the chapter checks the five conditions in this order. It refuses the four declarations of `Rejected` in `chapter.go`:

```text
rejected: positivity: D.lam, argument 1 of type D → D: D occurs to the left of an arrow, in D
rejected: positivity: Rose.node, argument 1 of type List Rose: Rose occurs inside an argument of List, in List Rose
rejected: Big.mk: the argument A : Type lives in Type 1, above Type
rejected: positivity: V.mk returns V Nat: the parameter α is replaced by Nat
```

The second line refuses a declaration that Lean accepts. The rest of this section shows how Lean reduces it to declarations that satisfy @def:cic-inductive.

**Mutual inductive types** are declared together, and each one may occur in the constructors of the others. Evenness and oddness are a pair of this kind:

```lean
mutual
  inductive Even : Nat → Prop
    | zero : Even 0
    | succ : (n : Nat) → Odd n → Even (n + 1)
  inductive Odd : Nat → Prop
    | succ : (n : Nat) → Even n → Odd (n + 1)
end
```

Lean 4.36.0 gives `Even.rec` two motives, `motive_1` for `Even` and `motive_2` for `Odd`, and one minor premise for each of the three constructors. The kernel of Lean checks mutual declarations as they are. They add nothing new, by the next result.

::: proposition prop:cic-mutual (Mutual types as one family) {lean="none: this library has only the example of trees and forests, not the general case"}
Let $T_1, \dots, T_n$ be mutual inductive types with the parameters $\vec{p} : \vec{P}$ and no indices, each in $\mathrm{Sort}\,\ell$. Let $K$ be an inductive type in `Type` with $n$ constructors $k_1, \dots, k_n$ and no arguments. Let $U : (\vec{p} : \vec{P}) \to K \to \mathrm{Sort}\,\ell$, with $\vec{p}$ left implicit below, be the family with one constructor $c'$ for each constructor $c$ of each $T_j$. The constructor $c'$ has the arguments of $c$ with each $T_m$ replaced by $U\,k_m$, and ends in $U\,k_j$. Then $T_j := U\,k_j$ with the constructors $c'$ satisfies the rules of the mutual declaration. The constructors have the right types, and the mutual recursor and its ι-rules are definable from $U.\mathrm{rec}$, with each ι-rule an equation by conversion.
:::

::: proof
The types of the constructors are right by the definition of $U$. Take motives $M_j : T_j \to \mathrm{Sort}\,u$ for $j = 1, \dots, n$. Define the motive $M$ of $U$ by cases on the index with $K.\mathrm{rec}$, which eliminates into every sort, so that $M\,k_j\,t \to_\iota M_j\,t$ up to β. The minor premise of $U.\mathrm{rec}$ for $c'$ with the motive $M$ is then convertible with the minor premise of the mutual recursor for $c$ with the motives $M_1, \dots, M_n$. Let $T_j.\mathrm{rec}$ be $\lambda \vec{f}\,t.\,U.\mathrm{rec}\,M\,\vec{f}\,k_j\,t$. An ι-step of $U.\mathrm{rec}$ on $c'\,\vec{a}$ gives the case for $c$ applied to $\vec{a}$ and to the hypotheses $U.\mathrm{rec}\,M\,\vec{f}\,k_m\,a_l$ for the recursive arguments $a_l : U\,k_m$. Up to β these are $T_m.\mathrm{rec}\,\vec{f}\,a_l$, which gives the ι-rule of the mutual recursor.
:::

For two types the index can be `Bool`. The kernel of the chapter declares trees and forests this way, with `TF Bool.true` for trees and `TF Bool.false` for forests, the lists of trees:

```text
inductive TF : Bool → Type | node : (cs : TF Bool.false) → TF Bool.true | nil : TF Bool.false | cons : (t : TF Bool.true) → (f : TF Bool.false) → TF Bool.false
```

and prints the recursor with one motive $\Pi(a : \mathrm{Bool}).\,\mathrm{TF}\,a \to \mathrm{Type}$ in place of the two motives of Lean.

::: definition def:cic-nested (Nested inductive type)
Let $F$ be an inductive type declared before $T$. A declaration of $T$ is a **nested inductive type** when an argument of a constructor of $T$ has a type that contains $F\,\vec{q}$, and $T$ occurs in a parameter among $\vec{q}$. The declaration is admissible when replacing $F\,\vec{q}$ by a new type as below gives admissible mutual declarations.
:::

::: lean def:cic-nested
:::

Rose trees are the first example: `inductive Rose | node : List Rose → Rose`, where a tree has a list of subtrees. The occurrence of `Rose` inside `List Rose` is not strictly positive in the sense of @def:indt-positive, which allows $T$ only at the head. It is harmless, because `List` uses its parameter only in strictly positive places. Lean replaces `List Rose` by a new type `RoseList` with the constructors of `List`, and checks the mutual pair. For `#check @Rose.rec`, Lean 4.36.0 prints

```text
@Rose.rec : {motive_1 : Rose → Sort u_1} → {motive_2 : List Rose → Sort u_1} →
  ((a : List Rose) → motive_2 a → motive_1 (Rose.node a)) → motive_2 [] →
  ((head : Rose) → (tail : List Rose) → motive_1 head → motive_2 tail → motive_2 (head :: tail)) →
  (t : Rose) → motive_1 t
```

The second motive and the last two minor premises come from the mutual pair, with `RoseList` translated back to `List Rose`. @fig:cic-nested draws the translation.

::: figure fig:cic-nested {fig=f7-cic-nested width=1.0}
A nested type and its mutual translation. Left, `Rose` with one constructor whose argument is `List Rose`. Right, the mutual pair `Rose` and `RoseList`, where `RoseList` has a copy of each constructor of `List` with the parameter set to `Rose`. The maps between `RoseList` and `List Rose` send each constructor to the one with the same name.
:::

::: theorem thm:cic-nested-reduction (Nested types are mutual types) {lean="none: this library has only the example of lists of trees, not the general case"}
Let $F$ be an inductive type with one parameter $\alpha$ and no indices, in which $\alpha$ occurs only strictly positively, and whose recursive arguments have the type $F\,\alpha$. Let $T$ be nested, with $F\,T$ in the arguments of its constructors. Let $T'$ and $F'$ be the mutual pair in which each $F\,T$ in the constructors of $T$ becomes $F'$. For each constructor of $F$, the type $F'$ has a constructor with $\alpha$ replaced by $T'$ and $F\,\alpha$ by $F'$. Then there are maps $\varphi : F' \to F\,T'$ and $\psi : F\,T' \to F'$ with $\psi\,(\varphi\,x) = x$ and $\varphi\,(\psi\,y) = y$ in `Eq` for all $x$ and $y$.
:::

::: proof
Define $\varphi$ with the recursor of the mutual pair, with the motive $T'$ at $T'$ and $F\,T'$ at $F'$. Each case sends an element of $T'$ to itself, and a constructor $d'$ of $F'$ to the constructor $d$ of $F$, with the recursive arguments of type $F'$ replaced by their images. Define $\psi$ with the recursor of $F$ at the parameter $T'$, in the other direction: $d$ goes to $d'$, and each recursive argument to its image. Both are well typed, since each argument of a constructor of $F'$ has the type of the matching argument of $F$, with $T'$ for $\alpha$ and $F'$ for $F\,\alpha$.

For $\psi\,(\varphi\,x) = x$, use the recursor of the mutual pair into `Prop`, with the motive $\lambda x.\,\psi\,(\varphi\,x) = x$ at $F'$ and the motive true at $T'$. In the case of $d'\,\vec{a}$, two ι-steps give $\psi\,(\varphi\,(d'\,\vec{a})) \equiv d'\,\vec{b}$, where $b_i = \psi\,(\varphi\,a_i)$ when $a_i$ is a recursive argument and $b_i = a_i$ otherwise. The induction hypotheses give $b_i = a_i$, and congruence gives the equation. The proof of $\varphi\,(\psi\,y) = y$ is the same, by induction on $y$ with the recursor of $F$ into `Prop`.
:::

The kernel of Lean checks `Rose` as the mutual pair, with `List Rose` for $F'$, and translates the types of the recursor and its ι-rules back. The maps $\varphi$ and $\psi$ show that the translation loses nothing.

::: check chk:cic-inductives
1. Is `inductive W (α : Type) : Type 1 | mk : (α → Type) → W α` admissible? Which condition decides it?
2. Which constructors does `RoseList` have, and what are their types?
:::
