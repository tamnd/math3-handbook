---
title: Exercises
---

::: exercise exr:rel-test-properties {level=1}
For each relation, decide whether it is reflexive, symmetric, antisymmetric and transitive. Give a short proof or a counterexample for each answer.

1. On $\mathbb{Z}$: $a \mathrel{R} b$ when $a \leq b + 1$.
2. On $\mathbb{R}$: $x \mathrel{R} y$ when $xy > 0$.
3. On $\mathbb{R}$: $x \mathrel{R} y$ when $xy \geq 0$.
4. On $\mathbb{Z}$: $a \mathrel{R} b$ when $a - b$ is a multiple of 5.
5. On $\{1, 2, 3, 4\}$: $R = \{(1, 1), (2, 2), (3, 3), (4, 4), (1, 3), (3, 4), (1, 4)\}$.
6. On the set of the people in a town, each of whom lives in exactly one street: $p \mathrel{R} q$ when $p$ and $q$ live in the same street.
:::

::: exercise exr:rel-tables-graphs {level=1}
Let $A = \{1, 2, 3, 4\}$ and $R = \{(1, 2), (2, 3), (3, 4), (4, 1), (2, 2)\}$.

1. Write the table of $R$ and draw its directed graph.
2. Write $R^{-1}$ as a set of pairs, and draw its directed graph.
3. Which pairs must you add to $R$ to make it reflexive? Which to make it symmetric?
4. Is $R$ the graph of a function from $A$ to $A$? Is $R^{-1}$?
:::

::: exercise exr:rel-classes-compute {level=1}
Find the equivalence classes.

1. Congruence modulo 5 on $\mathbb{Z}$. List five elements of each class.
2. On $\mathbb{R}$, $x \sim y$ when $x - y \in \mathbb{Z}$. Describe $[0]$, $[\frac12]$ and $[\pi]$, and find one representative of each class in the interval $[0, 1)$.
3. On $\mathbb{R}^2$, $(x, y) \sim (x', y')$ when $x^2 + y^2 = x'^2 + y'^2$. Describe the classes as shapes in the plane.
4. The relation of @def:int-pair. List the pairs $(a, b)$ with $a, b \leq 5$ in the class of $(1, 3)$.
:::

::: exercise exr:rel-hasse-draw {level=1}
1. Draw the Hasse diagram of the divisors of 30 under divisibility. Compare it with @fig:hasse-subsets, and explain the likeness.
2. Draw the Hasse diagram of $\{1, 2, \dots, 8\}$ under divisibility. Find its maximal and its minimal elements. Is there a greatest element?
3. Draw the Hasse diagram of $\{1, 2, 3, 4\}$ under $\leq$.
:::

::: exercise exr:rel-bounds-compute {level=1}
In $(\mathbb{R}, \leq)$, find the upper bounds, the lower bounds, the least upper bound and the greatest lower bound of each set, if they exist. Say also whether the set has a greatest and a least element.

1. $(0, 1]$.
2. $\{\frac{1}{n} : n = 1, 2, 3, \dots\}$.
3. $\{x \in \mathbb{R} : x^2 < 4\}$.
4. $\{(-1)^n : n \in \mathbb{N}\}$.
5. $\mathbb{Z}$.
:::

::: exercise exr:rel-five-equivalences {level=2}
1. Write each of the five equivalence relations on $\{1, 2, 3\}$ as a set of pairs, and give the partition of each.
2. Prove that a set of four elements has exactly 15 partitions. Count them by the sizes of the blocks: $4$, $3 + 1$, $2 + 2$, $2 + 1 + 1$ and $1 + 1 + 1 + 1$.
3. How many relations on $\{1, 2, 3\}$ are reflexive? How many are reflexive and symmetric?
:::

::: exercise exr:rel-congruence-classes {level=2}
Let $n$ be a positive integer.

1. Prove that $a \equiv b \pmod{n}$ if and only if $a$ and $b$ have the same remainder on division by $n$.
2. Write the multiplication table of $\mathbb{Z}_4$ with the classes $[0], [1], [2], [3]$.
3. Prove that the square of each integer is congruent to 0 or 1 modulo 4. Conclude that no integer of the form $4k + 3$ is a sum of two squares.
:::

::: exercise exr:rel-kernel-equivalence {level=2}
Let $f \colon A \to B$ be a function, and on $A$ let $a \sim a'$ mean $f(a) = f(a')$.

1. Prove that $\sim$ is an equivalence relation.
2. Prove that the class of $a$ is the preimage $f^{-1}(\{f(a)\})$.
3. Prove that $\bar f([a]) = f(a)$ defines a function $\bar f \colon A/{\sim} \to B$, and that $\bar f$ is injective.
4. Conclude that $\bar f$ is a bijection from $A/{\sim}$ to the range $f(A)$.
:::

::: exercise exr:rel-intersection-union {level=2}
Let $R$ and $S$ be equivalence relations on a set $A$, viewed as subsets of $A \times A$.

1. Prove that $R \cap S$ is an equivalence relation. What are its classes, in terms of the classes of $R$ and of $S$?
2. Show by an example on $\{1, 2, 3\}$ that $R \cup S$ need not be an equivalence relation. Which property can fail?
3. Is the intersection of two partial orders on $A$ a partial order?
:::

::: exercise exr:rel-well-defined {level=2}
Decide whether each rule is well defined. Prove it or give two representatives of one class with different values.

1. $f \colon \mathbb{Z}_6 \to \mathbb{Z}_3$, $f([a]) = [a]$.
2. $g \colon \mathbb{Z}_3 \to \mathbb{Z}_6$, $g([a]) = [a]$.
3. $h \colon \mathbb{Z}_6 \to \mathbb{Z}_6$, $h([a]) = [3a]$.
4. $k \colon \mathbb{Z}_5 \to \mathbb{Z}_5$, $k([a]) = [a^3 + 2a]$.
5. $p \colon \mathbb{Z}_4 \to \mathbb{Z}_4$, $p([a]) = [2^a]$, for $a \geq 0$ only.
:::

::: exercise exr:rel-lean-equivalence {level=2 lean=true}
In Lean with Mathlib, `Equivalence r` means that the relation `r` is reflexive, symmetric and transitive. The proof below shows that "same remainder on division by 3" is an equivalence relation on `ℕ`. The tactic `constructor` splits the goal into the three properties, and each `·` starts the proof of one of them.

```lean
example : Equivalence (fun a b : ℕ => a % 3 = b % 3) := by
  constructor
  · intro a
    rfl
  · intro a b h
    exact h.symm
  · intro a b c hab hbc
    sorry
```

The first part holds by `rfl`, since both sides are `a % 3`. In the second part, `h` is the equation `a % 3 = b % 3`, and `h.symm` turns it round. Replace `sorry` by one line, in the same style, that proves `a % 3 = c % 3` from `hab` and `hbc`. Then change the proof to show the same for the remainder on division by 7.
:::

::: exercise exr:rel-rationals-quotient {level=3}
Let $F = \mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$, the set of the pairs $(a, b)$ of integers with $b \neq 0$. The pair $(a, b)$ stands for the fraction $\frac{a}{b}$. Let $(a, b) \sim (c, d)$ mean $ad = bc$.

1. Prove that $\sim$ is an equivalence relation on $F$. In the proof of transitivity, use that $d \neq 0$.
2. Prove that the rule $[(a, b)] + [(c, d)] = [(ad + bc, bd)]$ is well defined. Why does $bd \neq 0$ hold?
3. Prove that the rule $[(a, b)] \cdot [(c, d)] = [(ac, bd)]$ is well defined.
4. Show that the rule $[(a, b)] \mapsto a$ is not well defined.
:::

::: exercise exr:rel-maximal-finite {level=3}
1. Prove that each nonempty finite subset $S$ of a poset has a maximal element. (Start at any element; if it is not maximal, go to a larger one. Why must this stop?)
2. Prove that if a finite poset has exactly one maximal element, then this element is the greatest element.
3. Show that part 2 fails for infinite posets. Take $A = \mathbb{N} \cup \{m\}$, where $\mathbb{N}$ has its order $\leq$ and $m$ is comparable with nothing but itself. Prove that $m$ is the only maximal element, and that $A$ has no greatest element.
:::

::: exercise exr:rel-int-pairs-multiplication {level=3}
Use the relation $\sim$ of @def:int-pair.

1. Find the pair $(e, f)$ such that the rule $[(a, b)] \cdot [(c, d)] = [(e, f)]$ matches $(a - b)(c - d)$, with $e$ and $f$ built from $a, b, c, d$ by addition and multiplication only.
2. Prove that this rule is well defined. (Change one pair at a time.)
3. Prove that $[(0, 1)] \cdot [(0, 1)] = [(1, 0)]$, that is, $(-1) \cdot (-1) = 1$.
:::

::: exercise exr:rel-lub-lcm {level=3}
Order the positive integers by divisibility.

1. Prove that the least upper bound of $\{a, b\}$ is the least common multiple of $a$ and $b$. You may use the fact that each common multiple of $a$ and $b$ is a multiple of their least common multiple (Chapter 8 proves it).
2. Find the least upper bound of the set of all positive integers, or prove that it does not exist.
3. Add 0 to the set and order $\mathbb{N}$ by divisibility, where $a \mid 0$ for each $a$. Show that 0 is the greatest element, and that each subset of $\mathbb{N}$ has a least upper bound. (You may use that each nonempty set of positive integers has a least element.)
:::

::: exercise exr:rel-lean-dvd-trans {level=3 lean=true}
In Lean, `a ∣ b` (typed `\mid`) means `∃ c, b = a * c`. Prove that divisibility is transitive on `ℕ`:

```lean
example (a b c : ℕ) (h1 : a ∣ b) (h2 : b ∣ c) : a ∣ c := by
  obtain ⟨k, hk⟩ := h1
  sorry
```

After `obtain`, the hypothesis `hk` is `b = a * k`. Take the factor of `h2` in the same way. Then give the factor of the goal as a pair `⟨_, _⟩` of a number and a proof, as in the proof of @ex:rel-divides-order. The tactic `rw` with `hk`, the second equation and `Nat.mul_assoc` closes the proof. Finally find the lemma of Mathlib that proves the statement in one line.
:::

::: exercise exr:rel-szpilrajn {level=4 source=szpilrajn1930}
A total order $\leq$ on $A$ extends a partial order $\preceq$ if $a \preceq b$ implies $a \leq b$. For example, $\leq$ on the positive integers extends divisibility.

1. Let $\preceq$ be a partial order on a finite set $A$ with $n$ elements. Prove that there is a total order on $A$ that extends $\preceq$. Take a minimal element $a_1$ of $A$ (it exists by @exr:rel-maximal-finite, with the order turned round), then a minimal element $a_2$ of $A \setminus \{a_1\}$, and so on. Order $A$ as $a_1, a_2, \dots, a_n$, and prove that this order extends $\preceq$.
2. Find all the total orders on $\{1, 2, 3, 4, 6, 12\}$ that extend divisibility.
3. Edward Szpilrajn proved in 1930 that each partial order on any set, also an infinite one, extends to a total order [@szpilrajn1930]. For the finite subsets of $\mathbb{N}$ you can build such an order by hand. Find a total order on the set of the finite subsets of $\mathbb{N}$ in which $S \subsetneq T$ implies that $S$ comes before $T$. (Compare the largest element of $(S \setminus T) \cup (T \setminus S)$.)
:::

## Talk about it

- Explain to a friend why "has the same birthday as" sorts the people of a school into classes, while "is a friend of" does not. Which of the three properties of an equivalence relation fails for friendship?
- A quotient set "forgets" some differences between elements. Find examples outside mathematics where we treat different objects as the same: coins of the same value, copies of a book, notes of a song in different octaves. What is the equivalence relation in each case, and what do the classes stand for?
- Is the dictionary order the best order for a dictionary? Discuss other orders on words, such as by length first, and which properties of a total order each of them has.
