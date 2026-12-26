---
title: Composition
---

To compute $(2x + 1)^2$ for $x = 3$, you first compute $2 \cdot 3 + 1 = 7$, and then you square: $7^2 = 49$. You apply one function and then a second one to the result. This section names this operation and proves its first law.

## The composite of two functions

::: definition def:composition (Composition)
Let $f \colon A \to B$ and $g \colon B \to C$. The **composition** of $g$ and $f$ is the function
$$ g \circ f \colon A \to C, \qquad (g \circ f)(a) = g(f(a)) . $$
We read $g \circ f$ as "$g$ after $f$".
:::

::: lean def:composition
:::

The rule $a \mapsto g(f(a))$ is a function from $A$ to $C$: each $a$ gives one $f(a) \in B$, and this element gives one $g(f(a)) \in C$. The codomain of $f$ must be the domain of $g$, or at least a subset of it, so that $g$ can take each value of $f$. The order of the letters can surprise you at first. In $g \circ f$ the function $f$ acts first, because it stands next to the argument in $g(f(a))$.

@fig:composition-chain shows a composite as arrow diagrams. In part (a) you follow an arrow of $f$ and then an arrow of $g$. In part (b) the composite has one arrow for each such path of two steps.

::: figure fig:composition-chain {fig=f1-composition-chain width=0.95}
(a) A function $f$ from $A = \{1, 2, 3\}$ to $B = \{p, q, r, s\}$ and a function $g$ from $B$ to $C = \{x, y\}$. (b) The composite $g \circ f$ from $A$ to $C$. For example, $1 \mapsto p \mapsto y$, so $(g \circ f)(1) = y$.
:::

::: example ex:fun-compose-formulas (The order matters)
Let $f, g \colon \mathbb{R} \to \mathbb{R}$ with $f(x) = 2x + 1$ and $g(x) = x^2$. Then
$$ (g \circ f)(x) = g(2x + 1) = (2x + 1)^2, \qquad (f \circ g)(x) = f(x^2) = 2x^2 + 1 . $$
At $x = 1$ the first gives $9$ and the second gives $3$. So $g \circ f \neq f \circ g$: composition is not commutative.
:::

Sometimes only one of the two composites makes sense. For $f \colon \mathbb{N} \to \mathbb{R}$, $f(n) = \sqrt{n}$, and $g \colon \mathbb{R} \to \mathbb{R}$, $g(x) = x - 5$, the composite $g \circ f$ is a function from $\mathbb{N}$ to $\mathbb{R}$. The composite $f \circ g$ is not defined, since $g(1) = -4$ is not in the domain $\mathbb{N}$ of $f$.

## Composition is associative

With three functions there are two ways to compose. Both give the same function.

::: proposition prop:fun-comp-assoc (Associativity of composition)
Let $f \colon A \to B$, $g \colon B \to C$ and $h \colon C \to D$. Then
$$ h \circ (g \circ f) = (h \circ g) \circ f . $$
:::

::: proof
Both sides are functions from $A$ to $D$. By @prop:fun-equal-functions it is enough to compare their values. For each $a \in A$,
$$ (h \circ (g \circ f))(a) = h((g \circ f)(a)) = h(g(f(a))) $$
and
$$ ((h \circ g) \circ f)(a) = (h \circ g)(f(a)) = h(g(f(a))) . $$
The values agree, so the functions are equal.
:::

::: lean prop:fun-comp-assoc
:::

So we can write $h \circ g \circ f$ without brackets: apply $f$, then $g$, then $h$. The same holds for longer chains.

## Identity functions

One function on each set does nothing.

::: definition def:fun-identity (Identity function)
The **identity function** of a set $A$ is the function $\operatorname{id}_A \colon A \to A$ with $\operatorname{id}_A(a) = a$ for each $a \in A$.
:::

::: lean def:fun-identity
:::

Composing with an identity function changes nothing. For $f \colon A \to B$,
$$ f \circ \operatorname{id}_A = f \qquad\text{and}\qquad \operatorname{id}_B \circ f = f , $$
because both sides give $f(a)$ at each $a \in A$. The identity functions play the part of the number 1 in multiplication. In @sec:inverse-functions they help us to say what it means to undo a function.

## Composites and preimages

The preimage under a composite comes from two preimages, taken in the opposite order: for $T \subseteq C$,
$$ (g \circ f)^{-1}(T) = f^{-1}(g^{-1}(T)) . $$
To check it, take $a \in A$. Then $a$ lies in the left side when $g(f(a)) \in T$, that is when $f(a) \in g^{-1}(T)$, that is when $a$ lies in the right side. The order reverses because we walk backwards: first back along $g$, then back along $f$.

::: example ex:fun-composite-machine (Breaking a formula into steps)
The function $F(x) = \sqrt{x^2 + 1}$ on $\mathbb{R}$ is a composite. Let $f(x) = x^2$, $g(y) = y + 1$ and $h(z) = \sqrt{z}$ on $[0, \infty)$. Then $F = h \circ g \circ f$, where $f$ goes from $\mathbb{R}$ to $[0, \infty)$ and $g$ from $[0, \infty)$ to $[0, \infty)$. The chain rule of calculus computes the derivative of such a composite from the derivatives of the steps.
:::

::: check chk:fun-composition
1. For the functions of @fig:composition-chain, find $(g \circ f)(2)$ and $(g \circ f)(3)$. Is there an element of $A$ that $g \circ f$ maps to $y$?
2. Let $f(x) = x + 3$ and $g(x) = 2x$ on $\mathbb{R}$. Find $g \circ f$, $f \circ g$ and $f \circ f$.
3. Find functions $f$ and $g$ from $\mathbb{R}$ to $\mathbb{R}$, neither of them the identity, with $g \circ f = f \circ g$.
:::
