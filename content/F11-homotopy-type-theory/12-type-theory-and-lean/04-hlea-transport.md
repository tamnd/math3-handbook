---
title: Equivalences in Lean
---

Lean has no paths between types that carry data, and in their place Mathlib uses equivalences. For types `α` and `β` the structure `Equiv`, written `α ≃ β`, has four fields. They are a map `toFun`, a map `invFun`, and proofs `left_inv` and `right_inv` that the two maps are inverse to each other.

In this book an equivalence is a [[bi-invertible-map|bi-invertible map]], and not a map with a two-sided inverse. For a map between sets the choice makes no difference. A two-sided inverse is fixed by the map, and the two equations are propositions, so the data `invFun`, `left_inv` and `right_inv` form a type with at most one element. For types in general the difference is real. By @rem:uafe-qinv, the two-sided inverses of the identity of $A$, with their homotopies, form a type equivalent to $\prod_{x : A} (x = x)$. This type can have many elements.

## Structures along an equivalence

In @sec:uafe-structure, univalence turned $e : A \simeq B$ into a path, and transport along it moved each structure on $A$ to $B$. In Lean we must write the formula of the new structure and prove its laws. The next result says that for algebra this always works, and that there is no choice.

Let $e : A \simeq B$. An operation of arity $k$ on $B$ is a map $\omega : B^k \to B$, and a constant is an operation of arity $0$. An equation is a pair of terms built from variables and operations, such as $x \cdot x^{-1} = 1$. It holds if its two sides agree for all values of the variables.

::: proposition prop:hlea-transport (Algebra moves along an equivalence) {lean="none: Mathlib has the cases of groups and rings as Equiv.group and Equiv.ring; no tie in math3-lean yet"}
In Lean let $e : A \simeq B$ be an `Equiv`.

1. For each operation $\omega$ of arity $k$ on $B$ there is exactly one operation $\omega_A$ on $A$ with $e(\omega_A(x_1, \ldots, x_k)) = \omega(e(x_1), \ldots, e(x_k))$ for all $x_i : A$. It is
$$ \omega_A(x_1, \ldots, x_k) := e^{-1}\bigl(\omega(e(x_1), \ldots, e(x_k))\bigr) . $$
2. Let a family of operations on $B$ be given, and carry each of them to $A$ by part 1. Then each equation that holds in $B$ holds in $A$.
3. For each group structure on $B$ there is exactly one group structure on $A$ for which $e$ is an isomorphism. The same holds for rings.
:::

::: proof
Part 1. Apply $e$ to the formula. Since $e(e^{-1}(y)) = y$, the operation satisfies the condition. If $\omega'$ satisfies it too, then $e(\omega'(x_1, \ldots, x_k)) = e(\omega_A(x_1, \ldots, x_k))$. Apply $e^{-1}$ to both sides, and use function extensionality.

Part 2. Let $s$ be a term in the variables $v_1, \ldots, v_m$. Write $s_A$ and $s_B$ for its values in $A$ and in $B$. We claim that
$$ e\bigl(s_A(x_1, \ldots, x_m)\bigr) = s_B\bigl(e(x_1), \ldots, e(x_m)\bigr) . $$
This goes by induction on $s$. For a variable both sides are $e(x_i)$. For an operation applied to smaller terms, it is part 1 and the induction hypothesis for these terms. Now let the equation of $s$ and $t$ hold in $B$. Then the right sides of the claim for $s$ and for $t$ agree, so $e(s_A(x)) = e(t_A(x))$ for all $x$. Apply $e^{-1}$.

Part 3. A group is a set with a product, a unit and an inverse map that satisfy equations. Part 1 gives the three operations and part 2 the equations. The map $e$ is a bijection and respects the operations, so it is an isomorphism. If $e$ is an isomorphism for another group structure on $A$, then it keeps the product, and so by the group laws also the unit and the inverse. So the operations of that structure satisfy the condition of part 1, and they are the ones of part 1. A ring is described by equations in the same way.
:::

Mathlib does exactly this. The definition `Equiv.group` takes `e : α ≃ β` and a group structure on `β`, and it returns a group structure on `α`. The lemma `Equiv.mul_def` states the formula of part 1 for the product:

$$ x \cdot y = e^{-1}\bigl(e(x) \cdot e(y)\bigr) . $$

There are more definitions of this kind, one for each structure, among them `Equiv.ring`. Each of them lists the operations, and a lemma such as `Function.Injective.group` proves the laws again for this one structure. Part 2 covers them in one sentence, but it is a theorem about terms, and Mathlib does not apply it to each structure by itself.

Compare the price with @prop:uafe-transport-structure. There one path in the universe moves every structure, and with it every property $Q$ of the structure, whatever $Q$ is. Here part 2 moves equations only. The property of a type $X$ that $X = B$ is no equation. A rule that moves it along $e$ would turn every `Equiv` into an equality of types, and Lean has no such rule.

## What survives as a theorem on sets

Several results of Chapters 3 to 7 have a useful shadow in Lean, and Mathlib has it under another name. We opened each name in Mathlib at the commit of @sec:hlea-classical.

| In this book | In Lean | Name |
| --- | --- | --- |
| contractible fibers give an equivalence | a map whose fibers each have exactly one element has a two-sided inverse | `Function.bijective_iff_existsUnique`, `Function.bijective_iff_has_inverse` |
| $f \sim g$ gives $f = g$ | the same | `funext` |
| the propositional truncation $\lVert A \rVert_{-1}$ | a proposition | `Nonempty A` |
| the image of a map | the subtype of the values | `Set.rangeFactorization` |
| quotients are effective | $[a] = [b]$ gives $R(a, b)$ | `Quotient.exact` |

The second lemma of the first row uses the axiom `Classical.choice`, since `∃!` hides the element.

One result changes its nature. Type-theoretic choice (@thm:mltt-choice-map) is a theorem here, since "for each $x$ there is $y$" hands over a function. In Lean the statement `∀ x, ∃ y, R x y` hides the $y$, and the passage to a function is the theorem `Classical.axiomOfChoice`. It rests on the axiom `Classical.choice`.

::: check chk:hlea-transport

1. Let $e : A \simeq B$ and let $1_B$ be the unit of a group $B$. What is the unit of the group on $A$?
2. Let $e : \mathbf{2} \simeq \mathbf{2}$ be the exchange. Carry $\mathrm{or}$ from the right side to the left side by part 1 of @prop:hlea-transport. Which operation do you get?
3. Why does part 2 of the proposition not cover the axiom "$0 \ne 1$" of a field? Does this axiom still move along $e$?
:::
