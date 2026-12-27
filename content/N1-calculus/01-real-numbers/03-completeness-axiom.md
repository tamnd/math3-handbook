---
title: The completeness axiom
---

The rationals obey all the rules of @def:reals-ordered-field, and still they have the gap of @prop:reals-rationals-gap. So the gap is not a matter of arithmetic or order. It is a matter of sets: a set of rationals that is bounded above may have no least upper bound. The completeness axiom says that this never happens in $\mathbb{R}$.

## Upper bounds and the supremum

F1, Chapter 6 defines upper bounds and least upper bounds in any ordered set. We recall the definitions for an ordered field $F$ and add the words for the other side.

::: definition def:reals-bounded (Bounded sets)
Let $A$ be a subset of an ordered field $F$. A number $b$ is an upper bound of $A$ if $a \le b$ for each $a \in A$, and a lower bound of $A$ if $a \ge b$ for each $a \in A$. The set $A$ is **bounded above** if it has an upper bound, **bounded below** if it has a lower bound, and a **bounded set** if it has both.
:::

::: lean def:reals-bounded
:::

::: definition def:reals-supremum (Supremum)
Let $A$ be a subset of an ordered field. A number $s$ is the **supremum** of $A$ if $s$ is an upper bound of $A$, and $s \le b$ for each upper bound $b$ of $A$. We write $s = \sup A$.
:::

::: lean def:reals-supremum
:::

So the supremum is the least upper bound. A set has at most one supremum: if $s$ and $s'$ are both suprema, then $s \le s'$ because $s'$ is an upper bound, and $s' \le s$ for the same reason, so $s = s'$. When the supremum lies in $A$, it is the largest element of $A$, its maximum $\max A$.

::: definition def:reals-infimum (Infimum)
A number $t$ is the **infimum** of $A$ if $t$ is a lower bound of $A$, and $t \ge b$ for each lower bound $b$ of $A$. We write $t = \inf A$. When $\inf A$ lies in $A$, it is the minimum $\min A$.
:::

::: lean def:reals-infimum
:::

::: example ex:reals-sup-examples (Suprema and infima)
1. A finite nonempty set has a maximum and a minimum, and they are its supremum and infimum. For $A = \{3, -1, 7, 2\}$, $\sup A = 7$ and $\inf A = -1$.
2. Let $A = \{ 1 - 1/n : n = 1, 2, 3, \dots \} = \{ 0, \tfrac{1}{2}, \tfrac{2}{3}, \tfrac{3}{4}, \dots \}$. Each element is less than 1, so 1 is an upper bound. No number $b < 1$ is an upper bound: once $1/n < 1 - b$, the element $1 - 1/n$ is larger than $b$. So $\sup A = 1$, and 1 is not in $A$, so $A$ has no maximum. Its infimum is $0 = \min A$. @fig:reals-sup-inf draws a set of this kind.
3. The set $\{x \in \mathbb{Q} : x < 5\}$ has supremum 5 and is not bounded below, so it has no infimum.
4. Each number is an upper bound of the empty set, so the empty set has no supremum.
:::

::: figure fig:reals-sup-inf {fig=n1-sup-inf width=1}
A bounded set $A$ on the number line, drawn as dots. Its upper bounds fill a ray to the right, and its lower bounds a ray to the left. The supremum is the left end of the ray of upper bounds, and the infimum is the right end of the ray of lower bounds. Here $\sup A$ is not in $A$, and $\inf A$ is in $A$.
:::

The argument in item 2 uses a fact that we prove only in @sec:archimedean: for each positive $\varepsilon$ there is an $n$ with $1/n < \varepsilon$. We use the example here for the picture, and @cor:reals-one-over-n makes it a proof.

## The axiom

::: definition def:reals-complete-field (Complete ordered field)
An ordered field $F$ is a **complete ordered field** if each nonempty subset of $F$ that is bounded above has a supremum in $F$.
:::

::: lean def:reals-complete-field
:::

By @prop:reals-rationals-gap, $\mathbb{Q}$ is not a complete ordered field. We take the existence of a complete ordered field as the starting point of the volume.

::: definition def:reals-real-numbers (The real numbers)
The **real number** system $\mathbb{R}$ is a complete ordered field. Its elements are the real numbers.
:::

::: lean def:reals-real-numbers
:::

This definition asks for two facts that we do not prove in this chapter: a complete ordered field exists, and any two complete ordered fields are the same up to a renaming of their elements. @sec:constructions-of-r builds one from $\mathbb{Q}$ and states the second fact as @prop:reals-unique-field. From now on, all we use about $\mathbb{R}$ is the list of axioms A1 to O4 and completeness. Every fact about real numbers in this volume is a theorem that follows from them.

Completeness is stated for upper bounds, but it gives lower bounds for free. Flip the line around 0.

::: proposition prop:reals-inf-exists (Infima exist)
Each nonempty subset $A$ of $\mathbb{R}$ that is bounded below has an infimum, and $\inf A = -\sup(-A)$, where $-A = \{ -a : a \in A \}$.
:::

::: proof
By part 2 of @prop:reals-order-rules, $b$ is a lower bound of $A$ if and only if $-b$ is an upper bound of $-A$. So $-A$ is nonempty and bounded above, and it has a supremum $s$. Then $-s$ is a lower bound of $A$. If $b$ is any lower bound of $A$, then $-b$ is an upper bound of $-A$, so $s \le -b$, and $-s \ge b$. So $-s$ is the greatest lower bound.
:::

::: lean prop:reals-inf-exists
:::

## Close to the supremum

The supremum is an upper bound that cannot be pushed down. If you move it to the left by any amount $\varepsilon > 0$, the new point is no upper bound, so some element of the set passes it. This is the form in which the proofs of the volume use the supremum. @fig:reals-sup-approx draws it for one set.

::: proposition prop:reals-sup-approx (Approximation property)
Let $A$ be a nonempty subset of $\mathbb{R}$ and let $s$ be an upper bound of $A$. Then $s = \sup A$ if and only if for each $\varepsilon > 0$ there is an $a \in A$ with $a > s - \varepsilon$.
:::

::: proof
Let $s = \sup A$ and $\varepsilon > 0$. The number $s - \varepsilon$ is less than $s$, so it is not an upper bound of $A$. So some $a \in A$ has $a > s - \varepsilon$.

Conversely, suppose that the condition holds and let $b$ be an upper bound of $A$. If $b < s$, take $\varepsilon = s - b$. Some $a \in A$ has $a > s - \varepsilon = b$, which contradicts the choice of $b$. So $b \ge s$, and $s$ is the least upper bound.
:::

::: lean prop:reals-sup-approx
:::

::: figure fig:reals-sup-approx {fig=n1-sup-approx width=1}
The approximation property for $A = \{1 - 1/n\}$ with $\sup A = 1$. For each $\varepsilon$, some element of $A$ lies in the band from $1 - \varepsilon$ to 1. (a) $\varepsilon = 0.3$: the element $3/4$ is in the band. (b) $\varepsilon = 0.1$: the band is thinner, and the first element in it is $10/11$.
:::

::: example ex:reals-sup-approx-numbers (The property with numbers)
For $A = \{1 - 1/n\}$ and $\varepsilon = 0.1$, we need $1 - 1/n > 0.9$, that is $n > 10$. The element $1 - 1/11 = 10/11 \approx 0.909$ is the first one in the band. For $\varepsilon = 0.001$ we need $n > 1000$. However small $\varepsilon$ is, some element of $A$ lies within $\varepsilon$ of 1, and none lies above 1.
:::

The infimum has the mirror property: $t = \inf A$ for a lower bound $t$ if and only if for each $\varepsilon > 0$ some $a \in A$ has $a < t + \varepsilon$.

::: pitfall pit:reals-sup-not-max
The supremum need not be an element of the set, and a set bounded above need not have a largest element. "Let $a$ be the largest element of $A$" is an error unless $A$ is finite or you have shown that $\sup A \in A$. The approximation property is the right replacement: it gives elements as close to $\sup A$ as you like.
:::

::: check chk:completeness-axiom
1. Find $\sup$ and $\inf$ of $\{ (-1)^n / n : n = 1, 2, 3, \dots \}$. Which of them is in the set?
2. Is $\mathbb{N}$ bounded below? Bounded above?
3. Let $A = \{ x \in \mathbb{R} : 0 < x < 1 \}$ and $\varepsilon = 0.01$. Find an $a \in A$ with $a > \sup A - \varepsilon$.
:::
