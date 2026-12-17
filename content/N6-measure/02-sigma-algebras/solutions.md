---
title: Solutions
---

## Check yourself

::: answer chk:salg-algebras
1. The first family is an algebra: it is the family of the unions of the cells $\{1\}$ and $\{2, 3, 4\}$. The second is not, since the complement $\{2, 3, 4\}$ of $\{1\}$ is missing.
2. For $E_1, E_2, \dots \in \mathcal{A}$ the sets $A_n = E_1 \cup \dots \cup E_n$ are in $\mathcal{A}$ and increase, with the same union as the $E_n$.
3. It is an algebra: complements swap finite and cofinite sets, the union of two finite sets is finite, and a union with a cofinite set is cofinite. It is not a σ-algebra: the even numbers are the union of the sets $\{2n\}$, and they are neither finite nor cofinite.
:::

::: answer chk:salg-generated
1. The atoms are $\{1\}$, $\{2\}$, $\{3\}$ and $\{4, 5\}$, so $\sigma(\{A, B\})$ has $2^4 = 16$ members.
2. The one-point sets lie in the σ-algebra $\mathcal{C}$ of the countable and co-countable sets, so $\sigma(\text{points}) \subseteq \mathcal{C}$. Each countable set is a countable union of points, and each co-countable set is the complement of one, so $\mathcal{C} \subseteq \sigma(\text{points})$. The interval $[0, 1]$ is a Borel set that is not in $\mathcal{C}$.
3. The half-lines $(x, \infty)$ are open, so they are Borel sets. Their complements are the half-lines $(-\infty, x]$ with rational $x$, and by @prop:salg-borel-generators these generate $\mathcal{B}(\mathbb{R})$.
:::

::: answer chk:salg-measures
1. $\mu(\{a, b, c\}) = 0.55$, $\mu(\{c, d, e\}) = 0.60$, and the union is $X$, of measure $1$. The intersection is $\{c\}$, of measure $0.15$, and $1 + 0.15 = 0.55 + 0.60$.
2. $\mu([0, 1]) = 5$, $\mu((0, 1)) = 0$ and $\mu(\{1, 2, 3\}) = 3$.
3. $\mu(A_n) = n$ increases to $\infty = \mu(\mathbb{N})$.
:::

::: answer chk:salg-complete
1. The null sets are the Borel sets that do not contain $0$. The statement $x^2 > 0$ fails only at $0$, and $\{0\}$ is not null, so it does not hold $\mu$-a.e. The statement $x^2 \ge 0$ holds everywhere, so it holds $\mu$-a.e.
2. The null set is $\{1, 2\}$, so $\overline{\mathcal{A}}$ has the $8$ sets $\emptyset$, $\{1\}$, $\{2\}$, $\{1, 2\}$, $\{3, 4\}$, $\{1, 3, 4\}$, $\{2, 3, 4\}$ and $X$.
3. If the space is complete, each $N$ in a null set lies in $\mathcal{A}$, so $A \cup N \in \mathcal{A}$. Conversely, if $\overline{\mathcal{A}} = \mathcal{A}$, then a subset $N$ of a null set is $\emptyset \cup N \in \mathcal{A}$.
:::

::: answer chk:salg-pi-lambda
1. No: two disjoint intervals meet in $\emptyset$, which is not an interval $[a, b]$ with $a \le b$. With $\emptyset$ added, the family is a π-system.
2. $\{\emptyset, X, \{1, 2\}, \{3, 4\}, \{1, 3\}, \{2, 4\}\}$. It is not a σ-algebra, since $\{1, 2\} \cap \{1, 3\} = \{1\}$ is missing.
3. By the laws of De Morgan, $E \cap F = (E^c \cup F^c)^c$, so the system is a π-system, and @lem:salg-pi-dynkin applies.
:::

::: answer chk:salg-uniqueness
1. The half-lines $[x, \infty)$ form a π-system, since $[x, \infty) \cap [y, \infty) = [\max(x, y), \infty)$. Their complements $(-\infty, x)$ give $(-\infty, x] = \bigcap_n (-\infty, x + \frac1n)$, so they generate $\mathcal{B}(\mathbb{R})$ by @prop:salg-borel-generators. Since $\mu(\mathbb{R}) = \nu(\mathbb{R}) = 1$, @thm:salg-uniqueness gives $\mu = \nu$.
2. The counting measure and twice the counting measure: both give $\infty$ to each open interval $(a, b)$ with $a < b$, and $0$ to $\emptyset$.
3. The sets $(a - \frac1n, a]$ decrease to $\{a\}$ and have finite measure, so $\mu(\{a\}) = \lim_n \left(F(a) - F(a - \frac1n)\right) = F(a) - F(a^-)$, the jump of $F$ at $a$.
:::

## Exercises

::: solution exr:salg-two-sets
The atoms are $\{1, 2\} = A \setminus B$, $\{3\} = A \cap B$, $\{4\} = B \setminus A$ and $\{5\}$. The $16$ unions are $\emptyset$, $\{1, 2\}$, $\{3\}$, $\{4\}$, $\{5\}$, $\{1, 2, 3\}$, $\{1, 2, 4\}$, $\{1, 2, 5\}$, $\{3, 4\}$, $\{3, 5\}$, $\{4, 5\}$, $\{1, 2, 3, 4\}$, $\{1, 2, 3, 5\}$, $\{1, 2, 4, 5\}$, $\{3, 4, 5\}$ and $X$. The set $\{1\}$ is not a member, and $\{1, 2, 5\}$ is.
:::

::: solution exr:salg-which-families
1. A π-system, since $\{1\} \cap \{2\} = \emptyset$. Not a Dynkin system or an algebra, since $X$ is missing.
2. Not a π-system: $\{2, 3, 4\} \cap \{1, 2\} = \{2\}$ is missing. Not a Dynkin system: $\{1\}$ and $\{3, 4\}$ are disjoint, and their union $\{1, 3, 4\}$ is missing. So not an algebra.
3. A Dynkin system: it contains $X$ and the complements, and the only disjoint pairs are a set and its complement, or pairs with $\emptyset$. Not a π-system, since $\{1, 2\} \cap \{1, 3\} = \{1\}$ is missing, and so not an algebra.
4. These are the $8$ unions of the cells $\{1\}$, $\{2\}$ and $\{3, 4\}$, so the family is a σ-algebra, and all three.
:::

::: solution exr:salg-three-sets
1. $\mu(C) = 0.9 - 0.2 - 0.3 = 0.4$ and $\mu(A \cup C) = 0.6$.
2. By part 2 of @prop:salg-subadditive, $\mu(A \cup B \cup C) = \mu(A \cup B) + \mu(C) - \mu((A \cap C) \cup (B \cap C))$. Apply the same rule to $\mu(A \cup B)$ and to $\mu((A \cap C) \cup (B \cap C))$, whose intersection term is $\mu(A \cap B \cap C)$, and collect the terms.
:::

::: solution exr:salg-generators
1. Compact sets are closed, so they are Borel sets. Each $[a, b]$ is compact, and $(a, b) = \bigcup_n [a + \frac1n, b - \frac1n]$, so the open intervals lie in the σ-algebra generated by the compact sets. Apply part 1 of @prop:salg-borel-generators.
2. Each $[a, b) = \bigcap_n (a - \frac1n, b)$ is a Borel set. For rational $a < b$, $(a, b) = \bigcup_n [a + \frac1n, b)$, with $n$ large, is a countable union of such intervals with rational ends. Apply @prop:salg-borel-generators with rational ends.

Open discs are open. Let $U \subseteq \mathbb{R}^2$ be open, $x \in U$ and $B(x, r) \subseteq U$. Take a point $q$ with rational coordinates and $|x - q| < \frac r3$, and a rational $s$ with $\frac r3 < s < \frac{2r}3$. Then $x \in B(q, s)$, and for $y \in B(q, s)$, $|y - x| < s + \frac r3 < r$, so $B(q, s) \subseteq U$. So $U$ is the union of the countably many discs with rational centre and radius that lie in $U$.
:::

::: solution exr:salg-finite-or-uncountable
1. Call $E \in \mathcal{A}$ big if infinitely many members of $\mathcal{A}$ lie in $E$. The set $X$ is big. Let $E$ be big, and take $G \in \mathcal{A}$ with $G \subseteq E$, $G \ne \emptyset$ and $G \ne E$. A member $F \subseteq E$ is $(F \cap G) \cup (F \cap (E \setminus G))$, so if $G$ and $E \setminus G$ each had finitely many members below them, so would $E$. So one of them is big. Call it $E_1$, and let $A_1$ be the other one, which is not empty. Repeat with $E_1$ in place of $X$ to get $A_2 \subseteq E_1$ and a big $E_2 \subseteq E_1$, and so on. Each $A_{n+1}$ lies in $E_n$, which is disjoint from $A_1, \dots, A_n$.
2. For each set $S \subseteq \mathbb{N}$, the union $\bigcup_{n \in S} A_n$ is in $\mathcal{A}$, and different sets $S$ give different unions, since the $A_n$ are disjoint and not empty. So $\mathcal{A}$ has at least as many members as $\mathcal{P}(\mathbb{N})$, which is uncountable (@cor:card-power-nat-uncountable).
:::

::: solution exr:salg-finitely-additive
1. If $E$ and $F$ are disjoint and both finite, the union is finite and $0 = 0 + 0$. If one is infinite, the union is infinite and $\infty = \infty$. But $\mathbb{N}$ is the disjoint union of the sets $\{n\}$, and $\mu(\mathbb{N}) = \infty \ne 0 = \sum_n \mu(\{n\})$.
2. Two cofinite sets meet, since their intersection is cofinite. So of two disjoint members at most one is cofinite, and $\nu(E \cup F) = \nu(E) + \nu(F)$ in each case. But $\nu(\mathbb{N}) = 1$ and $\sum_n \nu(\{n\}) = 0$, though $\mathbb{N}$ and all $\{n\}$ are members of the algebra.
:::

::: solution exr:salg-countable-measure
The empty set is countable, so $\mu(\emptyset) = 0$. Let the $E_n$ be disjoint members. Two co-countable sets meet, since $\mathbb{R}$ is uncountable, so at most one $E_n$ is co-countable. If none is, the union is countable and both sides are $0$. If $E_m$ is co-countable, the union is co-countable, and both sides are $1$. The measure is complete: the null sets are the countable sets, and their subsets are countable, so they are members.
:::

::: solution exr:salg-dirac-completion
The null sets are the Borel sets that do not contain $0$. Let $S$ be a set that is not a Borel set. Then $S \setminus \{0\}$ is not a Borel set either, since otherwise $S$ would be the union of two Borel sets. It lies in the null set $\mathbb{R} \setminus \{0\}$, so $\mu$ is not complete. In the completion, each $E$ with $0 \notin E$ is $\emptyset \cup E$ with $E \subseteq \mathbb{R} \setminus \{0\}$, of measure $0$, and each $E$ with $0 \in E$ is $\{0\} \cup (E \setminus \{0\})$, of measure $\delta_0(\{0\}) = 1$. So $\overline{\mathcal{A}} = \mathcal{P}(\mathbb{R})$ and $\bar\mu = \delta_0$.
:::

::: solution exr:salg-restriction
1. $\mu_E(\emptyset) = 0$, and if the $A_n$ are disjoint, so are the $A_n \cap E$, with union $\left(\bigcup_n A_n\right) \cap E$.
2. $E = X \cap E$; the complement of $A \cap E$ in $E$ is $A^c \cap E$; and $\bigcup_n (A_n \cap E) = \left(\bigcup_n A_n\right) \cap E$. Each $A \cap E$ is in $\mathcal{A}$, and a member $B \subseteq E$ is $B \cap E$.
3. If $X = \bigcup_n X_n$ with $\mu(X_n) < \infty$, then $Y_n = X_1 \cup \dots \cup X_n$ increase to $X$, and $\mu(Y_n) \le \sum_{k \le n} \mu(X_k) < \infty$. The converse holds by @def:salg-measure, since increasing sets are a special case.
:::

::: solution exr:salg-compute
A run with $10\,000$ trials gave these means:

| $m$ | mean number of atoms | $2^m (1 - (1 - 2^{-m})^{10})$ | share with $10$ atoms |
| --- | --- | --- | --- |
| $1$ | $1.998$ | $1.998$ | $0$ |
| $2$ | $3.766$ | $3.775$ | $0$ |
| $3$ | $5.897$ | $5.895$ | $0$ |
| $4$ | $7.590$ | $7.609$ | $0.026$ |
| $5$ | $8.701$ | $8.705$ | $0.203$ |
| $6$ | $9.328$ | $9.325$ | $0.481$ |

Each point gets a random word of $m$ answers, one of $2^m$ words, all equally likely. The atoms are the words that some point gets. A given word is missed by all $10$ points with probability $(1 - 2^{-m})^{10}$, and summing over the $2^m$ words gives the expected number. The σ-algebra is the whole power set when the $10$ points get $10$ different words, which for $m = 6$ has the probability $\frac{64 \cdot 63 \cdots 55}{64^{10}} \approx 0.477$. For $m \le 3$ there are at most $8$ words, so never $10$ atoms.
:::

::: solution exr:salg-lean
The first part is `Measure.dirac_apply_of_mem`, which needs no measurability. For the second, `Measure.dirac_apply'` writes $\delta_a(s)$ as the indicator of $s$ at $a$ when $s$ is measurable. The third is `tendsto_measure_iUnion_atTop`; Mathlib proves it for all sets, not only measurable ones, since it works with the outer measure. The code was checked with Lean 4.36.0 and Mathlib.

```lean
import Mathlib

open MeasureTheory Set Filter Topology

theorem dirac_of_mem {α : Type*} [MeasurableSpace α] {a : α} {s : Set α} (h : a ∈ s) :
    Measure.dirac a s = 1 :=
  Measure.dirac_apply_of_mem h

theorem dirac_of_not_mem {α : Type*} [MeasurableSpace α] {a : α} {s : Set α}
    (hs : MeasurableSet s) (h : a ∉ s) : Measure.dirac a s = 0 := by
  rw [Measure.dirac_apply' a hs, Set.indicator_of_notMem h]

theorem from_below {α : Type*} [MeasurableSpace α] (μ : Measure α) (A : ℕ → Set α)
    (hA : Monotone A) : Tendsto (fun n => μ (A n)) atTop (𝓝 (μ (⋃ n, A n))) :=
  tendsto_measure_iUnion_atTop hA
```
:::

::: solution exr:salg-limits-of-sets
1. The sets $B_n = \bigcap_{k \ge n} E_k$ increase to $\liminf E_n$, and $\mu(B_n) \le \inf_{k \ge n} \mu(E_k)$. By @thm:salg-continuity, $\mu(\liminf E_n) = \lim_n \mu(B_n) \le \lim_n \inf_{k \ge n} \mu(E_k) = \liminf \mu(E_n)$.
2. The sets $C_n = \bigcup_{k \ge n} E_k$ decrease to $\limsup E_n$, have finite measure, and $\mu(C_n) \ge \sup_{k \ge n} \mu(E_k)$. Part 2 of @thm:salg-continuity gives the claim. For the counting measure on $\mathbb{N}$ and $E_n = \{n\}$, each point lies in one $E_n$ only, so $\limsup E_n = \emptyset$, while $\mu(E_n) = 1$.
3. For each $n$, $\mu(\limsup E_n) \le \mu(C_n) \le \sum_{k \ge n} \mu(E_k)$, by @prop:salg-subadditive, and the tail of a convergent series tends to $0$.
:::

::: solution exr:salg-completion-sandwich
If $E = A \cup N$ with $N \subseteq Z$ and $\mu(Z) = 0$, take $B = A \cup Z$; then $A \subseteq E \subseteq B$ and $B \setminus A \subseteq Z$. Conversely, if $A \subseteq E \subseteq B$ with $\mu(B \setminus A) = 0$, then $E = A \cup (E \setminus A)$ with $E \setminus A \subseteq B \setminus A$. In both cases $\bar\mu(E) = \mu(A)$ and $\mu(B) = \mu(A) + \mu(B \setminus A) = \mu(A)$.
:::

::: solution exr:salg-monotone-class
1. For members $E_1, E_2, \dots$ of a monotone class $\mathcal{M}$ that is an algebra, the sets $E_1 \cup \dots \cup E_n$ are members and increase, so their union $\bigcup_n E_n$ is a member.
2. The family of the sets $A$ with $A^c \in \mathcal{M}$ is a monotone class, since complements turn increasing sequences into decreasing ones, and it contains $\mathcal{A}_0$. So it contains $\mathcal{M}$, and $\mathcal{M}$ is closed under complements. Step 1: for $B \in \mathcal{A}_0$, the sets $A$ with $A \cap B \in \mathcal{M}$ form a monotone class, since $\left(\bigcup_n A_n\right) \cap B = \bigcup_n (A_n \cap B)$ and in the same way for intersections. It contains $\mathcal{A}_0$, so it contains $\mathcal{M}$. Step 2: for $A \in \mathcal{M}$, the sets $C$ with $C \cap A \in \mathcal{M}$ form a monotone class that contains $\mathcal{A}_0$ by step 1, so it contains $\mathcal{M}$. So $\mathcal{M}$ is closed under intersections and complements, and $X \in \mathcal{A}_0 \subseteq \mathcal{M}$, so it is an algebra.
3. By parts 1 and 2, $\mathcal{M}$ is a σ-algebra that contains $\mathcal{A}_0$, so $\sigma(\mathcal{A}_0) \subseteq \mathcal{M}$. A σ-algebra is a monotone class, so $\mathcal{M} \subseteq \sigma(\mathcal{A}_0)$.
:::

::: solution exr:salg-four-points
1. Let $\mu$ give each point $\frac14$, and $\nu = \frac12 \delta_1 + \frac12 \delta_4$. Both give $\frac12$ to $\{1, 2\}$ and to $\{1, 3\}$, and $\mu(\{1\}) = \frac14 \ne \frac12 = \nu(\{1\})$. The atoms of the two sets are the four points, so they generate $\mathcal{P}(X)$.
2. The family $\{\{1, 2\}, \{1, 3\}, \{1\}\}$ is a π-system, and the total masses are both $1$. Apply @thm:salg-uniqueness.
3. Each set $(a, b] \cap \mathbb{Q}$ with $a < b$ is infinite, so both measures give it $\infty$. Two such sets meet in a set of the same form or in $\emptyset$. Each point $\{q\} = \bigcap_n (q - \frac1n, q] \cap \mathbb{Q}$ is in the generated σ-algebra, and so is each subset of $\mathbb{Q}$, as a countable union of points. But $\mu(\{0\}) = 1 \ne 2 = \nu(\{0\})$. The hypothesis that fails is the one on the sets $X_n$: no member of the π-system has finite measure.
:::

::: solution exr:salg-translation
1. The interval $(0, 1]$ is the disjoint union of the $q$ translates $(0, \frac1q] + \frac jq$, $j = 0, \dots, q - 1$, so $1 = q \, \mu((0, \frac1q])$. For rational $a < b$, write $b - a = \frac pq$; then $(a, b]$ is the disjoint union of the $p$ translates $(0, \frac1q] + a + \frac jq$, $j = 0, \dots, p - 1$.
2. Let $a < b$ be real, and take rationals $a_m \downarrow a$ and $b_n \downarrow b$. For fixed $n$, the intervals $(a_m, b_n]$ increase to $(a, b_n]$, so $\mu((a, b_n]) = \lim_m (b_n - a_m) = b_n - a$. The intervals $(a, b_n]$ decrease to $(a, b]$ and have finite measure, so $\mu((a, b]) = \lim_n (b_n - a) = b - a$.
3. Two such measures agree on all $(a, b]$, with finite values, so they are equal by @cor:salg-line.
:::

::: solution exr:salg-borel-1898
Let $\mathcal{B}_0$ be the smallest family that contains the intervals of $[0, 1]$ and is closed under the two operations. It contains $[0, 1]$, and the complement $[0, 1] \setminus E$ is a difference of the allowed kind, so $\mathcal{B}_0$ is a Dynkin system on $[0, 1]$. The intervals, with $\emptyset$, form a π-system that generates $\mathcal{B}([0, 1])$, so $\mathcal{B}([0, 1]) \subseteq \mathcal{B}_0$ by @thm:salg-pi-lambda. Conversely $\mathcal{B}([0, 1])$ contains the intervals and is closed under both operations, so $\mathcal{B}_0 \subseteq \mathcal{B}([0, 1])$. Borel still had to show that his rules give each set one value: a set can be reached in many ways, and the value must not depend on the way, and must not be negative. The lectures do not give a full proof of this. By @thm:salg-uniqueness there is at most one such value, and Chapter 3 shows, after Lebesgue, that there is one.
:::

::: solution exr:salg-dynkin-1961
Let $\mathcal{L}$ contain $X$ and be closed under proper differences and increasing unions. Then $E^c = X \setminus E \in \mathcal{L}$. If $E$ and $F$ are disjoint members, then $E \subseteq F^c$, so $F^c \setminus E \in \mathcal{L}$ and its complement $E \cup F$ is in $\mathcal{L}$. By induction finite disjoint unions are members, and a countable disjoint union is the increasing union of its finite parts. So $\mathcal{L}$ is a Dynkin system. Conversely a Dynkin system is closed under proper differences, as shown before @lem:salg-pi-dynkin, and an increasing union $\bigcup_n A_n$ is the disjoint union of $A_1$ and the proper differences $A_{n+1} \setminus A_n$. In Dynkin's terms the theorem reads: if a π-system $\mathcal{P}$ lies in a system $\mathcal{L}$ of this kind, then $\sigma(\mathcal{P}) \subseteq \mathcal{L}$. The proof of @thm:salg-pi-lambda goes through: in step 1, $A^c \cap B = B \setminus (A \cap B)$ is a proper difference, and an increasing union of sets $A_n$ gives the increasing union of the sets $A_n \cap B$.
:::
