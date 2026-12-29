---
title: Universes
---

A universe is a type whose elements are types. With a universe, a family of types becomes a function, and a type can be defined by recursion like any other function. The opening question needs a universe too: the equation $\mathbf{2} = \mathbf{2}$ is an identity type, so $\mathbf{2}$ must be an element of a type.

## The tower

The theory has a tower of universes

$$ \mathcal{U}_0 : \mathcal{U}_1 : \mathcal{U}_2 : \cdots $$

The elements of $\mathcal{U}_i$ are types, with no decoding map in between: if $A : \mathcal{U}_i$, then $A$ is a type, and its elements are written $a : A$. The universes are cumulative (@def:univ-cumulative): from $A : \mathcal{U}_i$ we get $A : \mathcal{U}_{i+1}$. Each universe is closed under the type formers of this chapter:

1. $\mathbf{0}, \mathbf{1}, \mathbf{2}, \mathbb{N}, \mathbb{Z}$ and each $\mathrm{Fin}(n)$ are elements of $\mathcal{U}_0$;
2. if $A : \mathcal{U}_i$ and $B : A \to \mathcal{U}_i$, then $\Pi(x : A)\, B(x)$ and $\Sigma(x : A)\, B(x)$ are elements of $\mathcal{U}_i$;
3. if $A, B : \mathcal{U}_i$, then $A + B : \mathcal{U}_i$, and $a =_A b : \mathcal{U}_i$ for all $a, b : A$.

By cumulativity, a Π-type over $A : \mathcal{U}_i$ with values in $\mathcal{U}_j$ lies in $\mathcal{U}_{\max(i, j)}$. @fig:mltt-universes draws the first three levels.

::: figure fig:mltt-universes {fig=f11-mltt-universes width=0.9}
The first three universes as nested regions. The types $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$, $\mathbb{N}$, $\mathbb{Z}$ and $\mathrm{Fin}(3)$ lie in $\mathcal{U}_0$. The universe $\mathcal{U}_0$ itself and the type $\mathbb{N} \to \mathcal{U}_0$ lie in $\mathcal{U}_1$ but not in $\mathcal{U}_0$. The type $\mathcal{U}_1$ lies in $\mathcal{U}_2$. Each region contains the region inside it, since the tower is cumulative.
:::

Why a tower and not one universe that contains itself? F7 proved Girard's paradox: in a system with a sort $s$, the axiom $s : s$ and Π-types over $s$, the type $\Pi(q : s)\, q$ has a closed element (@thm:univ-girard). Its value at $q := \mathbf{0}$ would be an element of $\mathbf{0}$, so every type would have an element. In the tower, $\mathcal{U}_i : \mathcal{U}_{i+1}$ goes one level up, and the paradox does not start.

We seldom write the level. A statement about a universe $\mathcal{U}$ holds for each level $i$ with $\mathcal{U} := \mathcal{U}_i$, as in the 2013 book [@hottbook2013, Section 1.3].

## Families as functions

A family of types over $A$ with values in $\mathcal{U}$ is now a function $B : A \to \mathcal{U}$, and the family $B(x)$ of @sec:mltt-judgements is its application. So a family can be defined by the eliminator of its base type, with a universe as the target. This makes the finite types of @def:mltt-finite-types one function in the theory:

$$ \mathrm{Fin} := \mathrm{ind}_{\mathbb{N}}(\lambda n.\, \mathcal{U}_0,\ \mathbf{0},\ \lambda n\, X.\, X + \mathbf{1}) : \mathbb{N} \to \mathcal{U}_0. $$

The rules @eq:mltt-nat-rules give $\mathrm{Fin}(0) \equiv \mathbf{0}$ and $\mathrm{Fin}(\mathrm{succ}(n)) \equiv \mathrm{Fin}(n) + \mathbf{1}$, also for a variable $n$. For a numeral, the result is the type of @sec:mltt-data. So we may now write $\Pi(n : \mathbb{N})\, \mathrm{Fin}(n)$, a type that has no meaning without the universe. A first use of a family into a universe is a proof that two constructors differ.

::: proposition prop:mltt-true-false (The two elements of 2 differ) {lean="none: the proof uses a family into a universe of the type theory of the volume"}
There is a function $(0_{\mathbf{2}} = 1_{\mathbf{2}}) \to \mathbf{0}$.
:::

::: proof
Define a family over $\mathbf{2}$ by its two values, with the eliminator of $\mathbf{2}$ into $\mathcal{U}_0$:

$$ P := \mathrm{ind}_{\mathbf{2}}(\lambda x.\, \mathcal{U}_0,\ \mathbf{1},\ \mathbf{0}), \qquad P(0_{\mathbf{2}}) \equiv \mathbf{1}, \qquad P(1_{\mathbf{2}}) \equiv \mathbf{0}. $$

A path carries elements of a family from one fiber to the other. In detail, take the motive $D(x, y, p) := (P(x) \to P(y))$ of J (@def:idty-j) with the case $\lambda x.\, \lambda u.\, u : \Pi(x : \mathbf{2})\, (P(x) \to P(x))$. This gives a function $\mathrm{transport}^P(p, -) : P(x) \to P(y)$ for each path $p : x = y$, as in @def:idty-transport. Let $p : 0_{\mathbf{2}} = 1_{\mathbf{2}}$. Then $\mathrm{transport}^P(p, \star)$ is an element of $P(1_{\mathbf{2}})$, since $\star : \mathbf{1} \equiv P(0_{\mathbf{2}})$. Since $P(1_{\mathbf{2}}) \equiv \mathbf{0}$, the function $\lambda p.\, \mathrm{transport}^P(p, \star)$ has the type $(0_{\mathbf{2}} = 1_{\mathbf{2}}) \to \mathbf{0}$.
:::

The opening section claimed that $0_{\mathbf{2}} = 1_{\mathbf{2}}$ has no element. The proposition proves this in the form that the theory can state: an element would give an element of $\mathbf{0}$. The universe is the tool. The family $P$ sends one constructor to a type with an element and the other to the empty type. The same family method shows that $\mathrm{inl}(a) = \mathrm{inr}(b)$ gives an element of $\mathbf{0}$, and that $\mathrm{succ}(n) = 0$ does too, as the last question of the check below asks.

## What a universe is not

A universe contains types, not sets or propositions. Nothing in this chapter says that two elements of $\mathcal{U}$ are equal when they have the same elements, or when they match. The type $\mathbf{2} =_{\mathcal{U}} \mathbf{2}$ has the element $\mathrm{refl}_{\mathbf{2}}$. The rules of this chapter neither give a second element nor prove that there is none. The univalence axiom of Chapter 4 adds the second element of the opening section, the exchange. @sec:mltt-axioms states this axiom for each universe.

::: check chk:mltt-universes

1. Find the smallest universe that contains $\mathbb{N} \to \mathcal{U}_0$, and the smallest that contains $\mathbb{N} \to \mathbb{N}$.
2. Compute $\mathrm{Fin}(2)$ from the definition by the eliminator of $\mathbb{N}$, and name the rule of each step.
3. Define a family $Q : \mathbb{N} \to \mathcal{U}_0$ with $Q(0) \equiv \mathbf{1}$ and $Q(\mathrm{succ}(n)) \equiv \mathbf{0}$, and use it to build a function $(0 = \mathrm{succ}(n)) \to \mathbf{0}$.
:::
