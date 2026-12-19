---
title: Well-founded relations
---

The proof of transfinite induction looks for a least counterexample. A least element needs a linear order, but the proof only needs a counterexample with no counterexample below it. That is a minimal element, and it makes sense for any relation.

## The definition

Let $R$ be a relation on a set $A$, that is, $R \subseteq A \times A$, and write $y \mathrel{R} x$ for $(y, x) \in R$. The *predecessors* of $x \in A$ are the $y \in A$ with $y \mathrel{R} x$, and we write $\operatorname{pred}_R(x)$ for the set of them. An element $m$ of a set $X \subseteq A$ is *$R$-minimal* in $X$ if no $y \in X$ has $y \mathrel{R} m$.

::: definition def:tfr-well-founded (Well-founded relation)
A relation $R$ on a set $A$ is **well-founded** if each nonempty subset $X$ of $A$ has an $R$-minimal element.
:::

::: lean def:tfr-well-founded
:::

A well-order is well-founded, since a least element is minimal. But a well-founded relation need not be an order. It need not be transitive, and two points need not be comparable.

::: example ex:tfr-wf-examples (Well-founded or not)
1. The relation $<$ on $\omega$ is well-founded, and so is each well-order.
2. The relation $<$ on $\mathbb{Z}$ is not well-founded: $\mathbb{Z}$ has no minimal element.
3. On the positive integers, let $y \mathrel{R} x$ when $y$ divides $x$ and $y \ne x$. This relation is well-founded: in a nonempty set $X$, the least number in the usual order is $R$-minimal. It is not linear, as $2$ and $3$ are not comparable.
4. Proper inclusion on $\mathcal{P}(\omega)$ is not well-founded. The sets $X_n = \{k \in \omega : k \ge n\}$ form a set with no minimal element, as $X_{n+1} \subsetneq X_n$.
5. A relation with a loop, $x \mathrel{R} x$, is not well-founded: the set $\{x\}$ has no minimal element. Nor is a relation with a cycle $x_0 \mathrel{R} x_1 \mathrel{R} \dots \mathrel{R} x_k \mathrel{R} x_0$.
:::

If $R$ is well-founded, there is no sequence $x_0, x_1, x_2, \dots$ in $A$ with $x_{n+1} \mathrel{R} x_n$ for each $n$: the set of its terms would have no minimal element. Such a sequence is an infinite descending sequence. The converse holds too, but its proof makes infinitely many choices, one after the other. Chapter 7 names this principle, the axiom of dependent choices, and @exr:tfr-descending uses it.

## Induction on a well-founded relation

::: proposition prop:tfr-well-founded-induction (Well-founded induction)
Let $R$ be a well-founded relation on a set $A$, and let $X \subseteq A$. Suppose that for each $x \in A$, if $\operatorname{pred}_R(x) \subseteq X$ then $x \in X$. Then $X = A$.
:::

::: lean prop:tfr-well-founded-induction
:::

The proof is the proof of part 1 of @thm:tfr-induction, with a minimal element in place of a least element. You write it out in @exr:tfr-wf-induction-proof. Each well-order is a well-founded relation, and for a well-order $\operatorname{pred}_<(a) = W_a$, so the proposition contains part 1 of @thm:tfr-induction.

## Membership is well-founded

The axiom of foundation (@def:zfc-foundation) says that each nonempty set $x$ has an element $y$ with $y \cap x = \emptyset$. Such a $y$ is an $\in$-minimal element of $x$. So foundation says that $\in$ is well-founded on each set. The axiom speaks about sets. The next proposition gives the same for classes.

::: proposition prop:tfr-epsilon-well-founded (Membership is well-founded)
1. For each set $A$, the relation $\in$ on $A$ is well-founded.
2. Each nonempty class $C$ has an $\in$-minimal element: some $m \in C$ with $m \cap C = \emptyset$.
:::

::: proof
1. Let $X \subseteq A$ be nonempty. Foundation gives $m \in X$ with $m \cap X = \emptyset$, and this $m$ is $\in$-minimal in $X$.
2. Take $x \in C$. If $x \cap C = \emptyset$, then $x$ is $\in$-minimal. If not, we need a transitive set that contains $x$ as a subset. By the recursion theorem on $\omega$ (@thm:zrel-recursion) there is a sequence with $T_0 = x$ and $T_{n+1} = \bigcup T_n$. By replacement and union, $T = \bigcup_{n \in \omega} T_n$ is a set. It is transitive: if $u \in v \in T_n$, then $u \in T_{n+1}$. Now $T \cap C$ is a set by separation, and it is nonempty, as it contains $x \cap C$. Foundation gives $m \in T \cap C$ with $m \cap (T \cap C) = \emptyset$. Each element of $m$ is in $T$, as $T$ is transitive. So $m \cap C = \emptyset$.
:::

::: lean prop:tfr-epsilon-well-founded
:::

The set $T$ in the proof is the transitive closure of $x$, the least transitive set that contains $x$ as a subset. Chapter 10 studies it, and proves induction and recursion on $\in$ over the whole universe. For this chapter, part 1 is enough.

## Ranks of a finite relation

Let $R$ be a well-founded relation on a finite set $A$. The *rank* of $x \in A$ is the number
$$ \operatorname{rk}_R(x) = \max \{\operatorname{rk}_R(y) + 1 : y \mathrel{R} x\} , $$
with $\operatorname{rk}_R(x) = 0$ when $x$ has no predecessors. The definition uses the ranks of the predecessors to give the rank of $x$, so it is a recursion on $R$. Section 4.3 shows that such a recursion has exactly one solution. @fig:tfr-well-founded draws a relation with its ranks.

::: figure fig:tfr-well-founded {fig=f3-tfr-well-founded width=0.6}
A well-founded relation on six points, with an arrow from $y$ to $x$ when $y \mathrel{R} x$. Each point sits at the height of its rank. The points $a$ and $b$ have no predecessors. The point $f$ has rank $3$, and the longest descending chain from it, in colour, is $f, e, c, a$.
:::

By induction on $R$, the rank of $x$ is the length of the longest chain $x = x_0, x_1, \dots, x_k$ with $x_{i+1} \mathrel{R} x_i$ for each $i$. Such a chain from $x$ goes to a predecessor $y$ and then continues as a chain from $y$, so its greatest length is $\max\{\text{length from } y + 1\}$, the same recursion. A finite relation is well-founded exactly when it has no cycle (@exr:tfr-which-well-founded). The program below follows the recursion. It visits the predecessors of $x$ before $x$, and it finds a cycle when it comes back to a point that it has not finished.

::: algorithm alg:tfr-rank (The ranks of a finite relation)
1. mark all points as not visited
2. to visit $x$: if $x$ is finished, stop; if $x$ is in progress, report a cycle
3. mark $x$ in progress, and set $r(x) = 0$
4. for each predecessor $y$ of $x$: visit $y$, then set $r(x) = \max(r(x), r(y) + 1)$
5. mark $x$ finished
6. visit each point, and return $r$
:::

```go file=examples/F3/wf/wf.go region=rank
visit = func(x int) error {
    switch state[x] {
    case done:
        return nil
    case busy: // x is below itself: a cycle
        return ErrNotWellFounded
    }
    state[x] = busy
    rank[x] = 0 // the supremum of the empty set
    for _, y := range r.Pred[x] {
        if err := visit(y); err != nil { // first the values below x
            return err
        }
        if rank[y]+1 > rank[x] {
            rank[x] = rank[y] + 1 // rank(x) = sup{rank(y) + 1 : y R x}
        }
    }
    state[x] = done
    return nil
}
```

The tests compare the ranks with the longest chains, found by trying all chains, on 300 random relations with no cycles. They also check that relations with a loop or a cycle make the program report an error.

::: check chk:tfr-well-founded
1. Is the relation $y \mathrel{R} x \iff y = x + 1$ on $\omega$ well-founded? What about $y \mathrel{R} x \iff x = y + 1$?
2. Give the ranks of the points of the relation on $\{0, 1, 2, 3\}$ with $0 \mathrel{R} 1$, $0 \mathrel{R} 2$, $1 \mathrel{R} 3$ and $2 \mathrel{R} 3$.
3. Let $A$ be a transitive set. Show that $\operatorname{pred}_\in(x) = x$ for each $x \in A$.
:::
