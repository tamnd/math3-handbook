---
title: Ordinals as order types
---

The ordinals form a line, and each ordinal is a well-order. This section shows that the line has room for every well-order: each well-ordered set has the shape of exactly one ordinal. The proof is the first place in this book where the axiom of replacement does real work.

## Each well-order has an ordinal

::: theorem thm:wo-ordinal-type (Each well-order is isomorphic to an ordinal)
Each well-ordered set $(W, <)$ is isomorphic to exactly one ordinal. The isomorphism is unique, and it maps each $a \in W$ to the ordinal that is isomorphic to $W_a$.
:::

::: proof
Uniqueness: if $W \cong \alpha$ and $W \cong \beta$, then $\alpha \cong \beta$, so $\alpha = \beta$ by @prop:wo-ordinal-elements. The isomorphism is unique by @prop:wo-iso-unique.

Existence. Let $D$ be the set of the $a \in W$ such that $W_a$ is isomorphic to some ordinal. For $a \in D$ this ordinal is unique; call it $F(a)$. The formula "$\gamma$ is an ordinal and $W_a \cong \gamma$" defines $F$ on $D$, so by replacement (@def:zfc-replacement) the image
$$ \alpha = \{F(a) : a \in D\} $$
is a set. We show that $D = W$, that $\alpha$ is an ordinal, and that $F$ is an isomorphism of $W$ onto $\alpha$.

*$F$ is increasing, and $D$ is an initial segment.* Let $a \in D$, with $g : W_a \to F(a)$ an isomorphism, and let $b < a$. Then $g$ maps $W_b$, a segment of $W_a$, onto the segment of $F(a)$ below $g(b)$, which is the ordinal $g(b)$ by @prop:wo-ordinal-elements. So $b \in D$, and $F(b) = g(b) \in F(a)$.

*$\alpha$ is an ordinal.* Its elements are ordinals. It is transitive: if $\delta \in F(a)$, then $\delta = g(b)$ for some $b < a$, with $g$ as above, and $g(b) = F(b) \in \alpha$. By @prop:wo-sup, $\alpha$ is an ordinal.

*$D = W$.* Now $F$ is an increasing map of $D$ onto $\alpha$, so an isomorphism. If $D \ne W$, then $D = W_c$ for some $c \in W$ by @prop:wo-segments-are-wa. Then $W_c \cong \alpha$, so $c \in D = W_c$, which is false. So $D = W$ and $W \cong \alpha$.
:::

::: lean thm:wo-ordinal-type
:::

The proof follows the proof of @thm:wo-comparison, with the class of all ordinals in place of $B$. The class is not a set, so the matching cannot be cut out of a product by separation. Replacement does the work: it collects the values $F(a)$, one for each $a$, into a set.

Replacement cannot be dropped here. Chapter 10 builds a model of the other axioms in which the well-order $\{0, 1\} \times \omega$ of @ex:wo-first-examples exists, and no ordinal is isomorphic to it. That model is the stage $V_{\omega + \omega}$ of the cumulative hierarchy.

## The order type

::: definition def:wo-order-type (Order type)
The **order type** of a well-ordered set $W$ is the unique ordinal isomorphic to $W$. We write it $\operatorname{type}(W)$.
:::

::: lean def:wo-order-type
:::

The theorem gives two facts at once. First, two well-orders are isomorphic exactly when they have the same order type. So the order type does for well-orders what the number of elements does for finite sets. Second, the isomorphism of $W$ onto its type maps $a$ to $\operatorname{type}(W_a)$. So for $a, b \in W$,
$$ a < b \iff \operatorname{type}(W_a) < \operatorname{type}(W_b) . $$ {#eq:wo-typein}
The ordinal $\operatorname{type}(W_a)$ is the place of $a$ in $W$, counted from 0. For a finite well-order this is the position of $a$ in the list of @alg:wo-check.

::: example ex:wo-order-types (Order types)
1. A linear order of $n$ elements has type $n$, by @ex:wo-isomorphisms.
2. $\operatorname{type}(\mathbb{N}) = \omega$, and $\operatorname{type}(\mathbb{N} \cup \{\infty\}) = \omega + 1 = \omega \cup \{\omega\}$.
3. The type of $\{0, 1\} \times \mathbb{N}$ in the lexicographic order is the ordinal
$$ \omega \cdot 2 = \{0, 1, 2, \dots, \omega, \omega + 1, \omega + 2, \dots\} , $$
where $\omega + n$ is the $n$-th ordinal after $\omega$, and $\omega + 0 = \omega$. The point $(0, n)$ goes to $n$ and the point $(1, n)$ goes to $\omega + n$.
4. The type of $\mathbb{N} \times \mathbb{N}$ in the lexicographic order is called $\omega^2$. The point $(m, n)$ goes to the ordinal $\omega \cdot m + n$, which has $m$ copies of $\omega$ and then $n$ points below it.
:::

The names $\omega + 1$, $\omega \cdot 2$ and $\omega^2$ suggest an arithmetic of ordinals. Chapter 5 defines it, with sum, product and power of any two ordinals, and the names above become true equations there. In this chapter they are only names for the types of the orders in @fig:wo-opening.

::: pitfall
The order type depends on the order, not only on the set. The set $\mathbb{N}$ with the usual order has type $\omega$. With the order $1 < 2 < 3 < \dots < 0$, which moves 0 to the end, it has type $\omega + 1$. With the order that puts the even numbers first and then the odd numbers, it has type $\omega \cdot 2$. All three sets have the same number of elements.
:::

## Comparison, again

With order types, @thm:wo-comparison reads: for well-orders $A$ and $B$, $\operatorname{type}(A) < \operatorname{type}(B)$, or the types are equal, or $\operatorname{type}(A) > \operatorname{type}(B)$. The first case is the case $A \cong B_b$, and then $b$ is the element of $B$ whose place is $\operatorname{type}(A)$. The ordinals are the places in a line, and each well-order is an initial run of places along it.

Lean's library takes this view from the start. It defines an ordinal as a well-order up to isomorphism, and it proves the comparison theorem in the form "the ordinals are linearly ordered". @sec:wo-lean shows the statements.

::: check chk:wo-order-types
1. Give the order type of each set with the usual order of $\mathbb{Q}$: $\{0, 1, 2, 3\}$, $\{1 - 2^{-n} : n \in \mathbb{N}\} \cup \{1\}$, $\{-n : n \in \mathbb{N}\}$.
2. In $\{0, 1\} \times \mathbb{N}$, what is the order type of the segment below $(1, 3)$?
3. Why does the proof of @thm:wo-ordinal-type need replacement, and not only separation?
:::
