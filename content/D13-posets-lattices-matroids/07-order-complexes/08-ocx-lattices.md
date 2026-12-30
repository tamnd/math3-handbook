---
title: Labels for semimodular lattices
---

Every finite semimodular lattice has an EL-labelling, and the labels come from its join-irreducible elements. This section proves it, and then reads off the Möbius functions of distributive lattices and of $\Pi_4$.

We use the words of Chapter 4. A lattice is semimodular when $x \wedge y \lessdot x$ implies $y \lessdot x \vee y$ (@def:dml-semimodular), and a finite semimodular lattice is graded (@thm:dml-semimodular). By @prop:dml-irreducible-join, a join-irreducible element $j$ covers exactly one element $j_*$, and each $z < j$ satisfies $z \le j_*$. Each element of a finite lattice is the join of the join-irreducible elements below it.

One fact holds in every lattice. Let $x \lessdot y$ and let $j$ be any element. Then
$$ x \vee j = y \quad\Longleftrightarrow\quad j \le y \text{ and } j \not\le x . $$ {#eq:ocx-cover-join}
Indeed, if $j \le y$ and $j \not\le x$, then $x < x \vee j \le y$, so $x \vee j = y$. Conversely, $x \vee j = y$ gives $j \le y$, and $j \not\le x$ since $y \ne x$.

::: theorem thm:ocx-lattices (Semimodular lattices have EL-labellings) {lean="none: Mathlib has `IsUpperModularLattice` and `SupIrred`, but not this theorem; planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Let $L$ be a finite semimodular lattice of rank $n \ge 1$. List its join-irreducible elements as $j_1, \dots, j_m$, so that $j_a < j_b$ implies $a < b$. For a cover $x \lessdot y$ put
$$ \lambda(x, y) = \min \{ a : x \vee j_a = y \} . $$
Then $\lambda$ is an EL-labelling of $L$, and $\mu(\hat{0}, \hat{1}) = (-1)^n \cdot \#\{\text{falling chains of } L\}$.
:::

::: proof
First, $\lambda$ is defined. Let $x \lessdot y$. The element $y$ is the join of the join-irreducibles below it, and $y \not\le x$, so some $j_a \le y$ has $j_a \not\le x$. By @eq:ocx-cover-join, $x \vee j_a = y$.

Fix $x < y$, and build a chain $x = x_0 < x_1 < \dots$ in $[x, y]$. While $x_i \ne y$, let $a_i$ be the least index $a$ with $j_a \le y$ and $j_a \not\le x_i$, and put $x_{i+1} = x_i \vee j_{a_i}$. Write $j = j_{a_i}$.

Each step is a cover. Each join-irreducible $j_b < j$ has $b < a_i$ and $j_b \le y$, so $j_b \le x_i$ by the choice of $a_i$. The element $j_*$ is the join of such $j_b$, so $j_* \le x_i$. Also $x_i \wedge j < j$, since $j \not\le x_i$, so $x_i \wedge j \le j_*$. Hence $x_i \wedge j = j_* \lessdot j$, and semimodularity gives $x_i \lessdot x_i \vee j = x_{i+1}$. So the chain is a maximal chain of $[x, y]$; it ends at $y$, since it rises at each step.

The labels are $a_0, a_1, \dots$ in this order. By @eq:ocx-cover-join, $\lambda(x_i, x_{i+1})$ is the least $b$ with $j_b \le x_{i+1}$ and $j_b \not\le x_i$. Such a $b$ has $j_b \le y$, so $b \ge a_i$, and $b = a_i$ is possible. The labels increase strictly. The indices $a < a_i$ with $j_a \le y$ have $j_a \le x_i \le x_{i+1}$, and $j_{a_i} \le x_{i+1}$, so $a_{i+1} > a_i$.

This chain comes strictly first. Let $c = (z_0, z_1, \dots)$ be another maximal chain of $[x, y]$, and let $p$ be the least index with $z_p \ne x_p$. Put $b = \lambda(z_{p-1}, z_p)$. Then $j_b \le z_p \le y$ and $j_b \not\le z_{p-1} = x_{p-1}$, so $b \ge a_{p-1}$. If $b = a_{p-1}$, then $z_p = x_{p-1} \vee j_b = x_p$, which is false. So $b > a_{p-1}$, and the two words first differ at the position $p$, where the word of $c$ is larger.

This chain is the only increasing one. Let $c$ be as before, but increasing, with the labels $b_1 < b_2 < \dots$, and put $a = a_{p-1}$. Then $j_a \le y$ and $j_a \not\le z_{p-1}$. Let $l$ be the least index with $j_a \le z_l$, so $l \ge p$. By @eq:ocx-cover-join, $z_{l-1} \vee j_a = z_l$, so $b_l \le a$. But $b_l \ge b_p > a$, which is false.

So $\lambda$ is an EL-labelling. The formula for $\mu$ is @thm:ocx-labelling.
:::

These labels come from [@stanley2012, Example 3.14.5]. There Stanley states that they give an R-labelling, which asks for one weakly increasing chain in each interval and has no condition on the lexicographic order. [@wachs2007, Section 3.2.3] uses the same rule with the atoms of a geometric lattice, and her Exercise 3.2.14 asks for an EL-labelling of every semimodular lattice. The proof above builds the increasing chain by a greedy choice. By the theorem, $(-1)^{\rho(y) - \rho(x)} \mu(x, y)$ is the number of falling chains of $[x, y]$, so it is at least $0$. This is part 1 of @thm:mfl-sign, by a second route.

::: corollary cor:ocx-distributive (Distributive lattices) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Let $L$ be a finite distributive lattice with $m \ge 1$ join-irreducible elements, listed as in @thm:ocx-lattices. For a cover $x \lessdot y$, the label $\lambda(x, y)$ is the index of the one element of $\varphi(y) \setminus \varphi(x)$. Each maximal chain has the labels $1, \dots, m$, each once. Also $\mu(\hat{0}, \hat{1}) = (-1)^m$ if $\operatorname{Irr}(L)$ is an antichain, and $\mu(\hat{0}, \hat{1}) = 0$ otherwise.
:::

::: proof
A distributive lattice is modular, and a modular lattice is semimodular (@sec:dml-distributive and @sec:dml-semimodular). By @thm:brk-birkhoff and @eq:brk-cover, $\varphi(y) = \varphi(x) \cup \{j_c\}$ for one index $c$. By @eq:ocx-cover-join, $x \vee j_a = y$ holds exactly when $j_a \in \varphi(y) \setminus \varphi(x)$, that is, when $a = c$. So $\lambda(x, y) = c$. Along a maximal chain, the sets $\varphi$ grow from $\varnothing$ to $\operatorname{Irr}(L)$ by one element at each step, so each label appears once. By @prop:brk-maximal-chains, the word of a maximal chain is the list of indices of a linear extension of $\operatorname{Irr}(L)$, and each linear extension occurs.

A falling word with distinct letters is $m, m - 1, \dots, 1$. It occurs exactly when $j_m, \dots, j_1$ is a linear extension. If $j_a < j_b$, then $a < b$ by the choice of the list, and this reversed list puts $j_b$ before $j_a$. So the falling chain exists exactly when $\operatorname{Irr}(L)$ is an antichain, and then it is unique. The rank of $L$ is $m$ by @cor:brk-length, and @thm:ocx-lattices gives the values.
:::

For example, the divisor lattice $D_{12}$ has $\operatorname{Irr} = \{2, 4, 3\}$ with $2 < 4$, so $\mu(1, 12) = 0$, as in @sec:ocx-hall.

::: example ex:ocx-pi4 (The partition lattice $\Pi_4$)
Each partition of $[4]$ other than $\hat{0}$ is the join of the atoms $ij$ with $i$ and $j$ in one block. So the join-irreducible elements of $\Pi_4$ are its six atoms, and we list them as
$$ 12,\ 13,\ 14,\ 23,\ 24,\ 34 , $$
with the indices $1$ to $6$. For example, $\lambda(12, 124) = 3$, since $12 \vee 12 = 12$, $12 \vee 13 = 123$ and $12 \vee 14 = 124$. The increasing chain of $\Pi_4$ is $\hat{0} \lessdot 12 \lessdot 123 \lessdot \hat{1}$, with the word $(1, 2, 3)$. Of the $18$ maximal chains, exactly six are falling:

- $\hat{0} \lessdot 14 \lessdot 134 \lessdot \hat{1}$ with $(3, 2, 1)$, and $\hat{0} \lessdot 23 \lessdot 14|23 \lessdot \hat{1}$ with $(4, 3, 1)$;
- $\hat{0} \lessdot 24 \lessdot 13|24 \lessdot \hat{1}$ with $(5, 2, 1)$, and $\hat{0} \lessdot 24 \lessdot 234 \lessdot \hat{1}$ with $(5, 4, 1)$;
- $\hat{0} \lessdot 34 \lessdot 134 \lessdot \hat{1}$ with $(6, 2, 1)$, and $\hat{0} \lessdot 34 \lessdot 234 \lessdot \hat{1}$ with $(6, 4, 1)$.

So $\mu(\hat{0}, \hat{1}) = (-1)^3 \cdot 6 = -6$, as @thm:mob-partition-lattice gives for $n = 4$. @fig:ocx-labels draws the six chains.
:::

::: figure fig:ocx-labels {fig=d13-ocx-labels width=0.55}
The union of the six falling chains of $\Pi_4$ for the labels of @ex:ocx-pi4. Each cover carries its label. Each of the six paths from $\hat{0}$ up to $\hat{1}$ is a falling chain.
:::

The program computes these labels for a list of join-irreducibles. It checks @thm:ocx-lattices on all $33$ semimodular lattices with $2$ to $7$ elements, and on $\Pi_2, \dots, \Pi_4$; for $\Pi_2, \dots, \Pi_6$ it finds $1, 2, 6, 24, 120$ falling chains.

```go file=examples/D13/ordercomplex/labels.go region=semimodular
// SemimodularLabels returns the labelling of a finite semimodular lattice l by the list irr of its join-irreducible
// elements in the order of a linear extension: the label of x < y is the least index a with x v irr[a] = y.
func SemimodularLabels(l *lattice.Lattice, irr []int) Labelling {
    return func(x, y int) int {
        for a, j := range irr {
            if l.Join(x, j) == y {
                return a + 1
            }
        }
        return 0
    }
}
```

::: check chk:ocx-lattices

1. In $\Pi_4$ with the list of @ex:ocx-pi4, compute $\lambda(\hat{0}, 24)$, $\lambda(24, 13|24)$ and $\lambda(13|24, \hat{1})$.
2. In $B_3$, the join-irreducibles are $\{1\}, \{2\}, \{3\}$. Show that the labels of @thm:ocx-lattices are those of @ex:ocx-boolean-labels.
3. Find $\mu(\hat{0}, \hat{1})$ for the chain $0 < 1 < 2$, with @cor:ocx-distributive.
:::
