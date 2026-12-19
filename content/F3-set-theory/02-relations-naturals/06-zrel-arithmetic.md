---
title: Arithmetic and order on omega
---

With the recursion theorem we define addition and multiplication on $\omega$ as F1, Chapter 11, did on a Peano system. Then the rules of arithmetic that F1 proved from the Peano axioms hold in $\omega$ with the same proofs. The new fact in this section is about the order: for the von Neumann naturals, $m < n$ means $m \in n$.

## Addition and multiplication

Fix $m \in \omega$. The recursion theorem, with $X = \omega$, $a = m$ and $g = s$, gives a function $n \mapsto m + n$ with
$$ m + 0 = m, \qquad m + S(n) = S(m + n) . $$
A second use, with $a = 0$ and $g(x) = x + m$, gives $n \mapsto m \cdot n$ with
$$ m \cdot 0 = 0, \qquad m \cdot S(n) = m \cdot n + m . $$
One use of the theorem for each $m$ gives a function for each $m$. To get addition as one function $\omega \times \omega \to \omega$, we collect these functions. The set $\{((m, n), m + n) : m, n \in \omega\}$ is cut out of $(\omega \times \omega) \times \omega$ by separation, with the formula "there is an approximation for $m$ whose value at $n$ is $k$".

::: example ex:zrel-two-plus-two (2 + 2 = 4 as sets)
Since $1 = S(0)$ and $2 = S(1)$:
$$ 2 + 2 = 2 + S(1) = S(2 + 1) = S(2 + S(0)) = S(S(2 + 0)) = S(S(2)) = S(3) = 4 . $$
Each step is one of the two rules of addition. As sets, $S(S(2)) = \{0, 1, 2, 3\}$, the set of @fig:zrel-opening.
:::

F1 proved from the Peano axioms that addition and multiplication are associative and commutative, that multiplication distributes over addition, and that cancellation holds (@prop:nat-add-comm, @prop:nq-add-cancel, @prop:nq-mul-rules). These proofs use only the Peano axioms and the two recursions, so by @thm:zrel-omega-peano they are proofs about $\omega$. We do not repeat them.

## The order is membership

F1 defined $m \le n$ to mean that $n = m + k$ for some $k$, and $m < n$ to mean $m \le n$ and $m \ne n$ (@def:nq-nat-order). For the von Neumann naturals there is a shorter description.

::: proposition prop:zrel-order-membership (Order and membership)
For all $m, n \in \omega$:

1. $m < n$ if and only if $m \in n$;
2. if $m \in n$, then $m \subsetneq n$.

So each natural is the set of the naturals below it: $n = \{m \in \omega : m < n\}$.
:::

::: proof
First we show that $m < S(n)$ if and only if $m < n$ or $m = n$. If $m < S(n)$, then $S(n) = m + k$ with $k \ne 0$. By @ex:zrel-zero-or-successor, $k = S(j)$ for some $j$, so $S(n) = m + S(j) = S(m + j)$ and $n = m + j$, since $s$ is injective. So $m \le n$. Conversely, if $m \le n$, then $n = m + j$ and $S(n) = m + S(j)$, so $m \le S(n)$. Also $m \ne S(n)$, since $m = m + S(j)$ would give $S(j) = 0$ by cancellation.

Now we prove part 1 by induction on $n$. Let $A$ be the set of the $n \in \omega$ such that for all $m \in \omega$, $m < n$ holds exactly when $m \in n$. Then $0 \in A$: no $m$ has $m < 0$, and no $m$ is in $0 = \emptyset$. Let $n \in A$ and $m \in \omega$. Then
$$ m < S(n) \iff m < n \text{ or } m = n \iff m \in n \text{ or } m = n \iff m \in S(n) . $$
So $S(n) \in A$, and $A = \omega$ by @thm:zrel-omega-induction.

For part 2, let $m \in n$. Since $n$ is transitive, $m \subseteq n$. And $m \ne n$, since $m \in m$ is false (@thm:zfc-no-self-member). So $m \subsetneq n$.
:::

::: lean prop:zrel-order-membership
:::

The converse of part 2 also holds: for naturals, $m \subsetneq n$ implies $m \in n$. Its proof needs more care, and @exr:zrel-subset-member asks for it. With it, the three relations $m < n$, $m \in n$ and $m \subsetneq n$ agree on $\omega$. So we can read the order off the sets: $1 \in 3$ since $3 = \{0, 1, 2\}$, and $\{0\} \subsetneq \{0, 1, 2\}$.

## omega is well ordered

F1 proved that each nonempty set of natural numbers has a least element (@thm:well-ordering). For $\omega$ the axiom of foundation gives a short proof.

::: proposition prop:zrel-omega-well-ordered (omega is well ordered by membership)
Each nonempty subset $X$ of $\omega$ has a least element: an $m \in X$ with $m \le k$ for each $k \in X$.
:::

::: proof
By the axiom of foundation (@def:zfc-foundation), $X$ has an element $m$ with $m \cap X = \emptyset$. Let $k \in X$. If $k < m$, then $k \in m$ by @prop:zrel-order-membership, so $k \in m \cap X$, which is empty. So $k < m$ is false, and $m \le k$, since the order of $\omega$ is total (F1, @prop:nq-nat-order).
:::

::: lean prop:zrel-omega-well-ordered
:::

So $\omega$ with $\in$ is a well-ordered set: a total order in which each nonempty subset has a least element. Chapter 3 calls a transitive set that is well ordered by $\in$ an ordinal, and then each natural number and $\omega$ itself are ordinals. They are the first ordinals, and $\omega$ is the least ordinal that is not a natural number.

::: check chk:zrel-arithmetic
1. Compute $2 \cdot 2$ with the two rules of multiplication, step by step.
2. Use @prop:zrel-order-membership to decide whether $2 \in 4$ and whether $4 \in 2$.
3. In the proof of @prop:zrel-omega-well-ordered, which element of $X = \{2, 3, 5\}$ does foundation give?
:::
