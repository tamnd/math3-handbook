---
title: The lattice of down-sets
---

Chapter 2 used the down-sets of a poset as the entries of a table (@sec:lnx-counting). Recall that a subset $D$ of a poset $P$ is a down-set when $x \le y$ and $y \in D$ imply $x \in D$, and that $\mathord{\downarrow} x = \{y \in P : y \le x\}$ is the principal down-set of $x$ (@sec:lnx-forests). This section puts all down-sets of $P$ into one lattice and finds its maximal chains and its join-irreducible elements.

::: definition def:brk-down-sets (Lattice of down-sets) {lean="none: Mathlib has the down-sets as `LowerSet`, with the instance `LowerSet.completelyDistribLattice`; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Let $P$ be a finite poset. The **lattice of down-sets** $J(P)$ is the set of all down-sets of $P$, ordered by inclusion.
:::

The name $J(P)$ is that of [@stanley2012, Section 3.4]. Some books write $J(L)$ for the set of the join-irreducible elements of a lattice $L$ (@def:dml-join-irreducible). As in Chapter 4, that set is $\operatorname{Irr}(L)$ here.

## The lattice and its rank

Let $D$ and $E$ be down-sets of $P$. If $x \le y$ and $y \in D \cup E$, then $y$ is in $D$ or in $E$, and so is $x$. If $y \in D \cap E$, then $x$ is in both. So $D \cup E$ and $D \cap E$ are again down-sets. They are the least upper bound and the greatest lower bound of $D$ and $E$ in the order of inclusion. So $J(P)$ is a lattice, with $D \vee E = D \cup E$ and $D \wedge E = D \cap E$, the least element $\hat{0} = \varnothing$ and the greatest element $\hat{1} = P$. It is a [[sublattice|sublattice]] of the lattice of all subsets of $P$, a copy of the [[boolean-lattice|Boolean lattice]] $B_n$ with $n = \lvert P \rvert$. A sublattice of a distributive lattice is distributive (@exr:dml-sublattice). So $J(P)$ is a [[distributive-lattice|distributive lattice]].

For the empty poset, $J(\varnothing) = \{\varnothing\}$ has one element. For a poset with one element $x$, $J(P) = \{\varnothing, \{x\}\}$ is a chain with two elements.

Now let $D \subsetneq E$ be down-sets, and let $x$ be a minimal element of the nonempty set $E \setminus D$. Then $D \cup \{x\}$ is a down-set. Indeed, let $y < x$. Then $y \in E$, since $E$ is a down-set, and $y \notin E \setminus D$, since $x$ is minimal there. So $y \in D$. Hence $D \subsetneq D \cup \{x\} \subseteq E$. If $E$ covers $D$, this forces $E = D \cup \{x\}$. So each cover in $J(P)$ adds exactly one element:
$$ D \lessdot E \quad \Longrightarrow \quad \lvert E \rvert = \lvert D \rvert + 1 . $$ {#eq:brk-cover}
A maximal chain of a finite lattice contains $\hat{0}$ and $\hat{1}$, and each of its elements covers the one before it, since otherwise one more element fits into the chain. So a maximal chain of $J(P)$ goes from $\varnothing$ to $P$ in steps of one element, and it has the length $\lvert P \rvert$. In the words of @def:mob-graded, $J(P)$ is [[graded-poset|graded]] of rank $\lvert P \rvert$, and the rank of a down-set $D$ is $\lvert D \rvert$.

::: example ex:brk-two-one (The down-sets of $2 + 1$)
Let $P = 2 + 1$, with $a < b$ and $c$ incomparable to both. A down-set that contains $b$ contains $a$. So the down-sets are
$$ \varnothing, \quad \{a\}, \quad \{c\}, \quad \{a, b\}, \quad \{a, c\}, \quad \{a, b, c\} , $$
six of the eight subsets. @fig:brk-down-sets draws $J(2 + 1)$. It has the ranks $0, 1, 1, 2, 2, 3$. It is the product of a chain with three elements and a chain with two elements, the down-sets of the chain $a < b$ times the down-sets of $\{c\}$.
:::

::: figure fig:brk-down-sets {fig=d13-brk-down-sets width=0.7}
Left: the poset $2 + 1$, with $a < b$ and $c$ apart. Right: its lattice of down-sets $J(2 + 1)$, with $\varnothing$ at the bottom. A line goes up from a down-set $D$ to a down-set $E$ when $E$ is $D$ with one more element. The three maximal chains from $\varnothing$ to $\{a, b, c\}$ add the elements in the orders $a \, b \, c$, $a \, c \, b$ and $c \, a \, b$.
:::

## Maximal chains

The caption of @fig:brk-down-sets lists three orders. They are the three [[linear-extension|linear extensions]] of $2 + 1$ from Chapter 2. This holds for every finite poset.

::: proposition prop:brk-maximal-chains (Maximal chains are linear extensions) {lean="none: planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Let $P$ be a finite poset with $n \ge 0$ elements. Send a maximal chain $\varnothing = D_0 \subsetneq D_1 \subsetneq \dots \subsetneq D_n = P$ of $J(P)$ to the list $x_1, \dots, x_n$, where $x_i$ is the element of $D_i \setminus D_{i-1}$. This map is a bijection from the maximal chains of $J(P)$ onto the linear extensions of $P$. So $J(P)$ has exactly $e(P)$ maximal chains.
:::

::: proof
By @eq:brk-cover, each step $D_{i-1} \subsetneq D_i$ adds one element $x_i$, so the list $x_1, \dots, x_n$ contains each element of $P$ exactly once. Let $x_j < x_i$. Since $x_i \in D_i$ and $D_i$ is a down-set, $x_j \in D_i$. So $x_j$ was added at a step $j \le i$, and $j \ne i$, since $x_j \ne x_i$. So $j < i$, and the list is a linear extension (@def:lnx-extension).

Conversely, let $x_1, \dots, x_n$ be a linear extension, and put $D_i = \{x_1, \dots, x_i\}$. By @prop:lnx-last each prefix $D_i$ is a down-set. Each $D_i$ has one element more than $D_{i-1}$, so the chain $D_0 \subsetneq \dots \subsetneq D_n$ has the length $n$, and it is maximal since $J(P)$ is graded of rank $n$. The two maps are inverse to each other: a chain gives the list of its added elements, and the list gives back the chain of its prefixes.

For $n = 0$ the only maximal chain is $\{\varnothing\}$, and the empty list is the only linear extension, so $e(\varnothing) = 1$ agrees.
:::

## The join-irreducible elements

In @fig:brk-down-sets the join-irreducible elements of $J(2 + 1)$ are $\{a\}$, $\{c\}$ and $\{a, b\}$. By @prop:dml-irreducible-join they are the elements that cover exactly one element. They are the principal down-sets $\mathord{\downarrow} a$, $\mathord{\downarrow} c$ and $\mathord{\downarrow} b$. The down-set $\{a, c\}$ is not join-irreducible, since it is $\{a\} \cup \{c\}$.

::: proposition prop:brk-principal (The join-irreducible down-sets are the principal ones) {lean="none: Mathlib has this as `LowerSet.supIrred_iff_of_finite`; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Let $P$ be a finite poset. A down-set $D$ is a join-irreducible element of $J(P)$ if and only if $D = \mathord{\downarrow} x$ for some $x \in P$. The element $x$ is then unique, and $x \le y$ holds exactly when $\mathord{\downarrow} x \subseteq \mathord{\downarrow} y$. So $x \mapsto \mathord{\downarrow} x$ is an isomorphism of posets from $P$ onto the set of the join-irreducible elements of $J(P)$, ordered by inclusion.
:::

::: proof
First, $\mathord{\downarrow} x$ is join-irreducible. It is not $\hat{0} = \varnothing$, since it contains $x$. Let $\mathord{\downarrow} x = D \cup E$ with down-sets $D$ and $E$. Then $x \in D$, say. Since $D$ is a down-set, $\mathord{\downarrow} x \subseteq D$, and $D \subseteq \mathord{\downarrow} x$. So $D = \mathord{\downarrow} x$.

Conversely, let $D$ be a join-irreducible down-set. Then $D \ne \varnothing$, since $\hat{0}$ is not join-irreducible. Let $M$ be the set of the maximal elements of $D$. Each element of the finite set $D$ lies below some element of $M$, so $D$ is the union of the sets $\mathord{\downarrow} m$ with $m \in M$. If $M$ has one element $m$, then $D = \mathord{\downarrow} m$. Suppose that $M$ has two or more elements, and take $m \in M$. Then $D \setminus \{m\}$ is a down-set, since $m$ is maximal in $D$. We get $D = \mathord{\downarrow} m \cup (D \setminus \{m\})$. Here $\mathord{\downarrow} m \ne D$, since another maximal element of $D$ is not below $m$, and $D \setminus \{m\} \ne D$. So $D$ is not join-irreducible, which is false.

If $x \le y$, then $\mathord{\downarrow} x \subseteq \mathord{\downarrow} y$. If $\mathord{\downarrow} x \subseteq \mathord{\downarrow} y$, then $x \in \mathord{\downarrow} y$, so $x \le y$. In particular $\mathord{\downarrow} x = \mathord{\downarrow} y$ gives $x = y$, so $x$ is unique. A bijection that keeps the order in both directions is an isomorphism of posets.
:::

The proof also shows how @prop:dml-irreducible-join looks in $J(P)$: each down-set is the union of the principal down-sets of its maximal elements. In $J(2 + 1)$, the top element is $\mathord{\downarrow} b \cup \mathord{\downarrow} c$.

::: example ex:brk-zigzag (The zigzag with four elements)
Let $Z$ be the poset on $a, b, c, d$ with the relations $a < b$, $c < b$ and $c < d$ only. Its Hasse diagram is a zigzag. A down-set that contains $b$ contains $a$ and $c$, and a down-set that contains $d$ contains $c$. So $J(Z)$ has the eight elements
$$ \varnothing, \ \{a\}, \ \{c\}, \ \{a, c\}, \ \{c, d\}, \ \{a, b, c\}, \ \{a, c, d\}, \ \{a, b, c, d\} . $$
By @prop:brk-principal its join-irreducible elements are $\mathord{\downarrow} a = \{a\}$, $\mathord{\downarrow} c = \{c\}$, $\mathord{\downarrow} b = \{a, b, c\}$ and $\mathord{\downarrow} d = \{c, d\}$. By @prop:brk-maximal-chains its maximal chains match the five linear extensions
$$ a \, c \, b \, d, \quad a \, c \, d \, b, \quad c \, a \, b \, d, \quad c \, a \, d \, b, \quad c \, d \, a \, b . $$
:::

The function `DownSets` of `examples/D13/downsets` lists the down-sets of a poset with at most 64 elements. A poset is stored with a word of bits `Below[x]` for each element $x$, with bit $y$ set when $y < x$, and a set of elements is one word of bits. The program first fixes a linear extension. Then it decides for each element in this order whether it goes into the down-set. An element $x$ may go in only when all elements below $x$ are in, and these were decided before $x$:

```go file=examples/D13/downsets/downsets.go region=downsets
// The elements are decided in the order of a linear extension, so all elements below x are decided before x.
var walk func(i int, d uint64)
walk = func(i int, d uint64) {
    if i == len(order) {
        out = append(out, d)
        return
    }
    x := order[i]
    walk(i+1, d)
    if p.Below[x]&^d == 0 {
        walk(i+1, d|1<<uint(x))
    }
}
walk(0, 0)
```

Each call of `walk` with `i == len(order)` gives a new down-set, and each down-set comes out once. The tests check the counts of this section, and @prop:brk-maximal-chains for all posets with at most 6 elements.

::: check chk:brk-down-sets

1. List the down-sets of the poset $P$ with $a < c$, $b < c$ and no other relations. Which of them are join-irreducible in $J(P)$?
2. Find two down-sets $D \subsetneq E$ of the zigzag of @ex:brk-zigzag such that $E \setminus D$ has two elements, and an element $x$ such that $D \cup \{x\}$ lies strictly between them.
3. How many maximal chains does $J(P)$ have when $P$ is an antichain with $3$ elements?
:::
