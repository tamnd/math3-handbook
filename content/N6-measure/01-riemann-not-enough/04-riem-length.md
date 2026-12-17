---
title: What a length should do
---

@sec:riem-slicing ended with a demand: a length for sets such as $\{f > t\}$ when $f$ is a limit. This section writes the demand as three rules.

## A worked case

Take the open intervals $I_n = \left(\frac{1}{n+1}, \frac{1}{n}\right)$ for $n = 1, 2, 3, \dots$, so $I_1 = (\frac12, 1)$, $I_2 = (\frac13, \frac12)$, $I_3 = (\frac14, \frac13)$, and let $U$ be their union. The intervals are disjoint, and $U$ is $(0, 1)$ with the points $\frac12, \frac13, \frac14, \dots$ taken out. Any sensible length gives $U$ the length $1$, since a sequence of points should not count. The lengths of the pieces add up to the same number:
$$ \sum_{n=1}^{N} \left( \frac{1}{n} - \frac{1}{n+1} \right) = 1 - \frac{1}{N+1} \longrightarrow 1 . $$
The partial sums are the lengths of the finite unions $I_1 \cup \dots \cup I_N = U \cap (\frac{1}{N+1}, 1)$, and they increase to the length of $U$. A finite rule (the length of a union of two disjoint sets is the sum of their lengths) cannot give this. It needs a rule for infinitely many pieces at once.

## Three rules

We look for a function $m$ that assigns to every subset $A \subseteq \mathbb{R}$ a number $m(A) \in [0, \infty]$, with three properties.

1. (L1) It extends length: $m(I) = b - a$ for every interval $I$ with ends $a \le b$.
2. (L2) It does not depend on position: $m(A + x) = m(A)$ for every $A$ and every $x \in \mathbb{R}$, where $A + x = \{a + x : a \in A\}$.
3. (L3) It adds over sequences: $m\left(\bigcup_n A_n\right) = \sum_n m(A_n)$ for every sequence of disjoint sets $A_1, A_2, \dots$.

Rules L2 and L3 have names that this book uses for every measure.

::: definition def:riem-translation-invariant (Translation invariance and countable additivity)
Let $\mathcal{A}$ be a collection of subsets of $\mathbb{R}$, and let $m \colon \mathcal{A} \to [0, \infty]$.

1. The function $m$ is **translation invariant** if $A + x \in \mathcal{A}$ and $m(A + x) = m(A)$ for every $A \in \mathcal{A}$ and $x \in \mathbb{R}$.
2. The function $m$ is **countably additive** if $m\left(\bigcup_{n=1}^\infty A_n\right) = \sum_{n=1}^\infty m(A_n)$ whenever $A_1, A_2, \dots$ are disjoint sets in $\mathcal{A}$ whose union lies in $\mathcal{A}$.
:::

The rule for finitely many disjoint sets is called finite additivity. It follows from L3 once $m(\emptyset) = 0$: take $A_n = \emptyset$ for all $n$ after the last set. And $m(\emptyset) = 0$ follows from L1, since $\emptyset = (0, 0)$ is an interval with equal ends.

## What the rules give

The rules decide many lengths before we know whether they can hold at all.

::: proposition prop:riem-wish-consequences (Consequences of the three rules)
Let $m$ be defined on all subsets of $\mathbb{R}$ and satisfy L1 and L3. Then:

1. if $A \subseteq B$ then $m(A) \le m(B)$;
2. every countable set $A$ has $m(A) = 0$;
3. if $A_1 \subseteq A_2 \subseteq \dots$, then $m\left(\bigcup_n A_n\right) = \lim_{n \to \infty} m(A_n)$.
:::

::: proof
For 1, $B$ is the disjoint union of $A$ and $B \setminus A$, so $m(B) = m(A) + m(B \setminus A) \ge m(A)$ by finite additivity. For 2, a point $\{x\} = [x, x]$ is an interval of length $0$, and a countable set is a disjoint union of countably many points, so L3 gives $m(A) = 0$. For 3, put $B_1 = A_1$ and $B_n = A_n \setminus A_{n-1}$ for $n \ge 2$. The sets $B_n$ are disjoint, $B_1 \cup \dots \cup B_n = A_n$, and their union is $\bigcup_n A_n$. By L3 and finite additivity,
$$ m\left(\bigcup_n A_n\right) = \sum_{n=1}^\infty m(B_n) = \lim_{N \to \infty} \sum_{n=1}^{N} m(B_n) = \lim_{N \to \infty} m(A_N) . $$
:::

Part 2 gives $m(\mathbb{Q} \cap [0, 1]) = 0$, the value the Riemann integral could not give to the Dirichlet function, and the same value as @prop:riem-rationals-null. Part 3 is the worked case in general. With it the slices of a limit behave: if $f_n$ increases to $f$, then the sets $\{f_n > t\}$ increase to $\{f > t\}$ by @eq:riem-union-of-slices, so
$$ m(\{ f > t \}) = \lim_{n \to \infty} m(\{ f_n > t \}) \qquad \text{for every } t . $$
Each slab of @eq:riem-layer-cake for $f_n$ then tends to the slab for $f$. This is the mechanism of the monotone convergence theorem, which Chapter 6 proves.

Rule L2 does not enter the proposition. It is there because length on the line does not care where an interval sits, and the next section shows that it is the rule that clashes with the other two.

## Finite additivity is not enough

Finite additivity, which is easier to arrange, does not decide the lengths that matter. With L1 it gives $m(F) = 0$ for every finite set $F$, and for $\mathbb{Q} \cap [0, 1]$ only the bounds $0 \le m(\mathbb{Q} \cap [0, 1]) \le 1$; the proof of part 2 needs the whole sequence of points at once. The same happens with the slices of a limit. Monotonicity, which finite additivity gives, yields $m(\{f > t\}) \ge m(\{f_n > t\})$ for every $n$, so $m(\{f > t\}) \ge \lim_n m(\{f_n > t\})$, but the equality in part 3 used L3. 

::: check chk:riem-length
1. Use the three rules to find $m([0, 1] \setminus \mathbb{Q})$ and $m(\mathbb{Q})$.
2. Let $A_n = [0, 1 - \frac{1}{n}]$. Check part 3 of @prop:riem-wish-consequences for these sets.
3. Show from L1 and L3 that $m$ of the open set $\bigcup_{n \ge 1} (n, n + 2^{-n})$ is $1$.
:::
