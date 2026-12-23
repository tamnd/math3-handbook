---
title: Computing with finite posets
---

A computer cannot build a generic filter over a model. But it can do each step of the construction, and for a finite poset it can list all antichains and all regular open sets. The programs are in `examples/F9/posets`.

## A run of the construction

A condition of $\operatorname{Fn}(\omega, 2)$ gets a number in base 3. The digit at the place $k$ is $0$ if $k$ is not in the domain, and $1 + p(k)$ if it is. For example, $\{(1, 1)\}$ has the number $2 \cdot 3 = 6$. So all conditions form a list, and we can take the first one that does what we need. No choice is used.

::: algorithm alg:fpos-generic (A filter for finitely many dense sets)
Input: a condition $p_0$ and tests for the dense sets $D_1, \dots, D_n$ of $\operatorname{Fn}(\omega, 2)$. Output: conditions $p_0 \ge p_1 \ge \dots \ge p_n$ with $p_k \in D_k$.

1. Set $p = p_0$.
2. For $k = 1, \dots, n$:
   1. go through the conditions $q$ in the order of their numbers, and stop at the first $q$ with $q \le p$ and $q \in D_k$;
   2. set $p = q$, and give $p$ out as $p_k$.
:::

Each search comes to an end since $D_k$ is dense. The filter is $\{q : p_n \le q\}$. For infinitely many dense sets the same steps give a sequence without end. In the program `Decode(n, 2)` is the condition with the number `n`.

```go file=examples/F9/posets/cohen.go region=generic
p := start
for _, d := range dense {
    n := 0
    for !Decode(n, 2).Extends(p) || !d.Has(Decode(n, 2)) {
        n++
    }
    p = Decode(n, 2)
    run = append(run, p)
}
```

For the five demands of @ex:fpos-run the program gives the conditions of the table there: $\emptyset$, then ${\cdot}{\cdot}{\cdot}0$, ${\cdot}{\cdot}{\cdot}0{\cdot}1$, $1100{\cdot}1$, $1100{\cdot}1$ and $110001$.

## Antichains and regular open sets

In a finite poset we number the conditions, and we store a set of conditions as a number whose bits say which conditions are in it. For each condition $p$ let
$$ n(p) = \{q \in \mathbb{P} : q \perp p\} . $$

To list the antichains, we add conditions in the order of their numbers. With an antichain $a$ we keep the set `free` of all conditions that are incompatible with each member of $a$. It is the intersection of the sets $n(p)$ for $p \in a$. The antichain is maximal if and only if `free` is empty.

```go file=examples/F9/posets/posets.go region=antichains
// a is an antichain, free is the set of the conditions that are incompatible with each member of a.
var grow func(a, free uint64, from int)
grow = func(a, free uint64, from int) {
    visit(a, free == 0)
    for p := from; p < P.Len(); p++ {
        if free>>p&1 == 1 {
            grow(a|1<<p, free&neg[p], p+1)
        }
    }
}
grow(0, P.All(), 0)
```

The regular open sets come from the same sets $n(p)$.

::: proposition prop:fpos-regular-open-finite (Regular open sets from incompatible conditions)
Let $\mathbb{P}$ be a forcing poset. A set $U \subseteq \mathbb{P}$ is regular open if and only if $U = \{q \in \mathbb{P} : q \perp a \text{ for all } a \in A\}$ for some $A \subseteq \mathbb{P}$.
:::

::: proof
If $U$ is regular open, then $U = \neg W$ for $W = \neg U$ (@lem:fpos-regular-open), and $\neg W = \{q : q \perp a \text{ for all } a \in W\}$. Now let $A$ be any set. A condition is incompatible with all $a \in A$ if and only if it is incompatible with all elements of $\mathord{\downarrow} A$. So the set for $A$ is $\neg \mathord{\downarrow} A$, and this is regular open.
:::

So the program starts with the whole poset, the intersection of no set, and adds the intersections with $n(p)$ for one $p$ after the other.

```go file=examples/F9/posets/posets.go region=regular
list := []uint64{P.All()}
seen := map[uint64]bool{P.All(): true}
for p := range P.Down {
    n := P.Neg(p)
    for _, a := range list { // the sets that the conditions before p give
        if b := a & n; !seen[b] {
            seen[b] = true
            list = append(list, b)
        }
    }
}
```

| Poset | Conditions | Antichains | Maximal ones | Regular open sets | Atoms |
|---|---|---|---|---|---|
| $\{\mathbb{1}, a, b\}$ with $a \perp b$ | 3 | 5 | 2 | 4 | 2 |
| $\operatorname{Fn}(1, 3)$ | 4 | 9 | 2 | 8 | 3 |
| binary tree of height 2 | 7 | 26 | 5 | 16 | 4 |
| $\operatorname{Fn}(2, 2)$ | 9 | 35 | 8 | 16 | 4 |
| $\operatorname{Fn}(3, 2)$ | 27 | 2089 | 154 | 256 | 8 |

The antichains are counted with the empty one and with those of one element. The maximal antichains of $\operatorname{Fn}(2, 2)$ are the eight of @ex:fpos-fn22. The tree of height 2 and $\operatorname{Fn}(2, 2)$ have the same number of regular open sets, as Section 4.7 predicts, although their antichains are different.

In each row the number of the regular open sets is $2^a$, where $a$ is the number of the atoms. This holds for each finite poset, since a finite Boolean algebra is the algebra of all subsets of its set of atoms. For finite posets, each generic filter belongs to one atom, and all of them are in $M$. New objects come only from infinite posets.

::: check chk:fpos-computing
1. Which condition of $\operatorname{Fn}(\omega, 2)$ has the number 19? Which number has $\{(0, 1), (2, 0)\}$?
2. In the poset $\{\mathbb{1}, a, b\}$ with $a \perp b$, give the sets $n(\mathbb{1})$, $n(a)$, $n(b)$ and all their intersections.
3. Why does the algorithm not stop in general if some $D_k$ is not dense?
:::
