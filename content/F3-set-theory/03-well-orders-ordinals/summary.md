---
title: Summary
---

- A well-order is a strict linear order in which each nonempty subset has a least element (@def:wo-well-order). Finite linear orders, $\mathbb{N}$, $\mathbb{N}$ with a point after it, and lexicographic products of well-orders (@prop:wo-lex-product) are well-orders. $\mathbb{Z}$ and the rationals in $[0, 1]$ are not (@ex:wo-not-well). A well-order has no infinite descending sequence (@prop:wo-basic-facts).
- @alg:wo-check decides whether a finite relation is a well-order by taking least elements, one round at a time.
- An order isomorphism is an increasing bijection (@def:wo-isomorphism). A proper initial segment of a well-order $W$ is a segment $W_a$ below a point (@def:wo-initial-segment, @prop:wo-segments-are-wa).
- An increasing map of a well-order into itself has $f(x) \ge x$ (@lem:wo-increasing). So no well-order is isomorphic to a subset of one of its segments (@prop:wo-no-segment-iso), and an isomorphism between well-orders is unique (@prop:wo-iso-unique).
- Of two well-orders, one is isomorphic to the other or to a segment of the other, and only one case holds (@thm:wo-comparison). The proof writes the matching as the set of pairs $(a, b)$ with $A_a \cong B_b$. @alg:wo-compare does this for finite orders.
- An ordinal is a transitive set well-ordered by $\in$ (@def:wo-ordinal). Each element of an ordinal is an ordinal, the segment it marks (@prop:wo-ordinal-elements). Ordinals are linearly ordered by $\in$, which is proper inclusion (@prop:wo-ordinal-trichotomy). Each nonempty set of ordinals has a least element, and each set of ordinals has a supremum, its union (@prop:wo-sup).
- Each well-order is isomorphic to exactly one ordinal, its order type, by replacement (@thm:wo-ordinal-type, @def:wo-order-type).
- The successor of $\alpha$ is $\alpha \cup \{\alpha\}$ (@def:wo-successor). Each ordinal is $0$, a successor or a limit (@def:wo-limit, @prop:wo-three-kinds). The least limit is $\omega$.
- There is no set of all ordinals (@thm:wo-burali-forti), and a class of ordinals is a set exactly when it is bounded (@prop:wo-bounded).
- Each countable linear order embeds in $\mathbb{Q}$ (@thm:wo-countable-in-q). The ordinals $\omega^2$, $\omega^n$ and $\omega^\omega$ are sets of rationals with a simple rule. The countable ordinals form the ordinal $\omega_1$, the least uncountable ordinal.
- In Mathlib, `IsWellOrder` is a well-order, `Ordinal.type` and `Ordinal.typein` give order types, `ZFSet.IsOrdinal` is the von Neumann definition, and `not_small_ordinal` is the Burali-Forti paradox.
