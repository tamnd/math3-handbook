---
title: Initial segments and isomorphisms
---

Two well-orders can have the same shape and different elements. The order of $\mathbb{N}$ and the order of the even numbers $0, 2, 4, \dots$ are of this kind: the map $n \mapsto 2n$ carries one onto the other and keeps the order. This section makes "the same shape" precise, and proves three facts that the rest of the chapter rests on. A well-order has no order-preserving map into itself that goes down. It is not the same shape as a part of itself that stops early. Two well-orders of the same shape are matched in only one way.

## Order isomorphisms

::: definition def:wo-isomorphism (Order isomorphism)
Let $(A, <_A)$ and $(B, <_B)$ be strict linear orders. A map $f : A \to B$ is *increasing* if $x <_A y$ implies $f(x) <_B f(y)$. An **order isomorphism** is an increasing bijection $f : A \to B$. If there is one, $A$ and $B$ are *isomorphic*, and we write $A \cong B$.
:::

::: lean def:wo-isomorphism
:::

An increasing map between linear orders is injective: if $x \ne y$, then $x < y$ or $y < x$, so $f(x) \ne f(y)$. It also reflects the order: if $f(x) < f(y)$, then $x < y$, because $x = y$ and $y < x$ would give $f(x) = f(y)$ and $f(y) < f(x)$. So the inverse of an order isomorphism is an order isomorphism. The identity is one, and the composite of two is one, so $\cong$ behaves as an equivalence relation on linear orders.

::: example ex:wo-isomorphisms (Isomorphic and not isomorphic)
1. The orders $\mathbb{N}$ and $\{1 - 2^{-n} : n \in \mathbb{N}\}$, a subset of $\mathbb{Q}$, are isomorphic by $n \mapsto 1 - 2^{-n}$. This is the way we draw $\mathbb{N}$ in the figures.
2. Two finite linear orders are isomorphic exactly when they have the same number of elements. List each one in increasing order; the map takes the $k$-th element of one to the $k$-th element of the other.
3. The orders $\mathbb{N}$ and $\mathbb{N} \cup \{\infty\}$ of @ex:wo-first-examples are equinumerous, but they are not isomorphic. The second has a greatest element and the first has none, and an isomorphism takes a greatest element to a greatest element.
:::

Example 3 shows that an order isomorphism asks for more than a bijection. Equinumerous sets (@def:equinumerous) can carry well-orders of different shapes. @sec:wo-countable shows that a countable set carries a great many of them.

## Initial segments

::: definition def:wo-initial-segment (Initial segment)
Let $(W, <)$ be a linear order. A subset $I \subseteq W$ is an **initial segment** of $W$ if it is closed downward: if $y \in I$ and $x < y$, then $x \in I$. For $a \in W$, the *segment below* $a$ is
$$ W_a = \{x \in W : x < a\} . $$
An initial segment $I$ is *proper* if $I \ne W$.
:::

::: lean def:wo-initial-segment
:::

The set $W_a$ is an initial segment, and it is proper, since $a \notin W_a$. In a well-order these are the only proper ones.

::: proposition prop:wo-segments-are-wa (Segments of a well-order)
Let $W$ be well-ordered. Each proper initial segment $I$ of $W$ is $W_a$, where $a$ is the least element of $W \setminus I$.
:::

::: proof
The set $W \setminus I$ is nonempty, so it has a least element $a$. If $x < a$, then $x \notin W \setminus I$ by the choice of $a$, so $x \in I$. If $x \in I$ and $x \not< a$, then $a \le x$, and $a \in I$ because $I$ is closed downward. This is false. So $I = W_a$.
:::

::: lean prop:wo-segments-are-wa
:::

In @fig:wo-segments the segment $W_a$ is infinite, though $a$ is only the second point after the copy of $\mathbb{N}$. For $\mathbb{N}$ itself, $\mathbb{N}_n = \{0, 1, \dots, n - 1\}$. In $\mathbb{Q}$ the set $I = \{x \in \mathbb{Q} : x < \sqrt{2}\}$ is a proper initial segment that is not of the form $\mathbb{Q}_a$, since $\mathbb{Q} \setminus I$ has no least element.

::: figure fig:wo-segments {fig=f3-wo-segments width=0.8}
A well-order with a copy of $\mathbb{N}$ and three more points. The segment $W_a$ below the point $a$ is all that lies to the left of $a$: the whole copy of $\mathbb{N}$ and the first of the three points.
:::

The segments below the points are nested in the order of the points: if $a < b$, then $W_a \subseteq W_b$, and $(W_b)_a = W_a$. A segment of a segment is a segment.

## Increasing maps go up

::: lemma lem:wo-increasing (Increasing maps go up)
Let $W$ be well-ordered and let $f : W \to W$ be increasing. Then $f(x) \ge x$ for each $x \in W$.
:::

::: proof
Suppose the set $S = \{x \in W : f(x) < x\}$ is nonempty, and let $x$ be its least element. Put $y = f(x)$. Then $y < x$, and as $f$ is increasing, $f(y) < f(x) = y$. So $y \in S$ and $y < x$, against the choice of $x$.
:::

::: lean lem:wo-increasing
:::

The proof is short, and it uses the well-order in one place: the least element of $S$. For $\mathbb{Z}$ the lemma fails, since $x \mapsto x - 1$ is increasing. For $\mathbb{Q}$ it fails with $x \mapsto x / 2$ on the positive rationals. @exr:wo-increasing asks you to write the proof as a descent: if $f(x) < x$, then $x > f(x) > f(f(x)) > \dots$ goes down forever.

::: proposition prop:wo-no-segment-iso (No well-order is a segment of itself)
A well-ordered set $W$ is not isomorphic to $W_a$ for any $a \in W$. More generally, it is not isomorphic to any subset of $W_a$.
:::

::: proof
Let $f : W \to W$ be an isomorphism onto a subset of $W_a$. Then $f$ is increasing from $W$ to $W$, so $f(a) \ge a$ by @lem:wo-increasing. But $f(a) \in W_a$, so $f(a) < a$.
:::

::: lean prop:wo-no-segment-iso
:::

This is the place where well-orders differ from the finite sets of F1. The set $\mathbb{N}$ is equinumerous to its proper subset of even numbers, and to $\mathbb{N}_n$ for no $n$. An infinite set can be equinumerous to a part of itself. A well-order can never be isomorphic to a segment of itself, finite or not. The same lemma gives the uniqueness of isomorphisms.

::: proposition prop:wo-iso-unique (Isomorphisms are unique)
If $A$ and $B$ are well-ordered and $A \cong B$, then there is only one isomorphism $f : A \to B$. In particular, the only isomorphism of $A$ onto itself is the identity.
:::

::: proof
Let $f, g : A \to B$ be isomorphisms. The map $g^{-1} \circ f : A \to A$ is increasing, so $g^{-1}(f(x)) \ge x$ for each $x$ by @lem:wo-increasing. Apply $g$, which is increasing: $f(x) \ge g(x)$. In the same way $f^{-1} \circ g$ gives $g(x) \ge f(x)$. So $f = g$.
:::

::: lean prop:wo-iso-unique
:::

The proposition fails for other linear orders. The map $x \mapsto x + 1$ is an isomorphism of $\mathbb{Z}$ onto itself and not the identity, and so is $x \mapsto 2x$ on $\mathbb{Q}$. A well-order has no symmetry: each element is fixed by its place in the order. This is what lets the next section build an isomorphism by matching one point at a time, with no choice to make.

::: proposition prop:wo-segments-distinct (Segments of different points differ)
Let $W$ be well-ordered and let $a, b \in W$. If $W_a \cong W_b$, then $a = b$.
:::

::: proof
If $a < b$, then $W_a$ is a segment of $W_b$, namely $(W_b)_a$. By @prop:wo-no-segment-iso, $W_b$ is not isomorphic to it. The case $b < a$ is the same. So $a = b$.
:::

::: lean prop:wo-segments-distinct
:::

::: check chk:wo-segments
1. List the initial segments of the well-order $0 < 1 < 2$. How many are there, and which of them are of the form $W_a$?
2. Is the map $n \mapsto n + 1$ an isomorphism of $\mathbb{N}$ onto a proper initial segment of $\mathbb{N}$? Does this agree with @prop:wo-no-segment-iso?
3. In $\mathbb{N} \cup \{\infty\}$, what is the segment below $\infty$? Is it isomorphic to the whole order?
:::
