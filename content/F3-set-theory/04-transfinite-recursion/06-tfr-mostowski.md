---
title: The Mostowski collapse
---

Each well-order is isomorphic to an ordinal (@thm:wo-ordinal-type), so membership on transitive sets is a model of all well-orders. This section extends the result from well-orders to well-founded relations. Each well-founded relation that tells its points apart by their predecessors is isomorphic to membership on a transitive set.

## Extensional relations

Membership on a transitive set $T$ has a property that follows from the axiom of extensionality. For $x \in T$, the predecessors of $x$ under $\in$ are the elements of $x$, so $\operatorname{pred}_\in(x) = x$. Two points with the same predecessors are equal sets.

::: definition def:tfr-extensional (Extensional relation)
A relation $R$ on a set $A$ is *extensional* if for all $x, y \in A$, $\operatorname{pred}_R(x) = \operatorname{pred}_R(y)$ implies $x = y$.
:::

::: lean def:tfr-extensional
:::

::: example ex:tfr-extensional-examples (Extensional or not)
1. Membership on a transitive set is extensional, by the axiom of extensionality.
2. A well-order is extensional. If $x < y$, then $x$ is a predecessor of $y$ and not of $x$.
3. Membership on the set $A = \{\emptyset, \{\{\emptyset\}\}\}$ is not extensional. Its two elements have no predecessors in $A$, since $\{\emptyset\} \notin A$. The set $A$ is not transitive.
4. The relation on $\{a, b, c\}$ with $a \mathrel{R} c$ and $b \mathrel{R} c$ is not extensional: $a$ and $b$ both have no predecessors.
:::

## The collapse

::: theorem thm:tfr-mostowski (Mostowski collapse)
Let $R$ be a well-founded and extensional relation on a set $A$. There is exactly one transitive set $T$ and exactly one bijection $\pi : A \to T$ such that
$$ y \mathrel{R} x \iff \pi(y) \in \pi(x) \quad \text{for all } x, y \in A . $$
It is given by the recursion $\pi(x) = \{\pi(y) : y \mathrel{R} x\}$.
:::

::: lean thm:tfr-mostowski
:::

The map $\pi$ is the **Mostowski collapse** of $(A, R)$, and $T$ is the transitive set to which $R$ collapses. @fig:tfr-mostowski computes it for a relation on five points.

::: figure fig:tfr-mostowski {fig=f3-tfr-mostowski width=0.75}
Left: an extensional well-founded relation $R$, with an arrow from $y$ to $x$ when $y \mathrel{R} x$. Right, in colour: its collapse. The point $a$ has no predecessors and goes to $0 = \emptyset$. Then $b$ goes to $\{0\} = 1$, $c$ to $\{1\}$, $d$ to $\{0, 1\} = 2$ and $e$ to $\{\{1\}, 2\}$. On the right each arrow means $\in$.
:::

::: proof
By @thm:tfr-recursion-wf there is exactly one function $\pi$ on $A$ with $\pi(x) = \{\pi(y) : y \mathrel{R} x\}$, with $G(x, g) = \operatorname{ran} g$. Let $T = \pi[A]$, a set by replacement.

*$T$ is transitive.* An element of $\pi(x) \in T$ is $\pi(y)$ for some $y \mathrel{R} x$, and $\pi(y) \in T$.

*$\pi$ is onto $T$*, by the definition of $T$.

*$y \mathrel{R} x$ implies $\pi(y) \in \pi(x)$*, by the definition of $\pi$.

The rest of the proof uses that $R$ is extensional: $\pi$ is injective, $\pi(y) \in \pi(x)$ implies $y \mathrel{R} x$, and $T$ and $\pi$ are unique. You prove these in @exr:tfr-mostowski-proof, by @prop:tfr-well-founded-induction.
:::

Without extensionality the recursion still defines $\pi$, and $T = \pi[A]$ is still a transitive set. But $\pi$ need not be injective. @fig:tfr-non-extensional shows the smallest case.

::: figure fig:tfr-non-extensional {fig=f3-tfr-non-extensional width=0.62}
A well-founded relation that is not extensional. The points $a$ and $b$ have the same predecessors, none, so the collapse sends both to $\emptyset$, and it sends $c$ to $\{\emptyset\}$. The collapse is not injective: $c$ has two predecessors, but $\{\emptyset\}$ has one element.
:::

::: example ex:tfr-collapse-well-order (The collapse of a well-order)
Let $(W, <)$ be a well-order. It is well-founded and extensional, so it has a collapse $\pi$ onto a transitive set $T$. Since $\pi$ is an isomorphism from $(W, <)$ onto $(T, \in)$, the set $T$ is well-ordered by $\in$, so it is an ordinal: the order type of $W$. This is a second proof of @thm:wo-ordinal-type, and the formula $\pi(x) = \{\pi(y) : y < x\}$ says that the ordinal of a point is the set of the ordinals of the points below it.
:::

## Computing the collapse

For a finite relation the collapse is a finite computation. The image $\pi(x)$ is a hereditarily finite set, and we store it as its Ackermann code from @sec:zfc-hereditarily-finite: the code of a set $\{s_1, \dots, s_k\}$ of distinct sets is $2^{c(s_1)} + \dots + 2^{c(s_k)}$. The program takes the points in order of rank, so the codes of the predecessors of $x$ are known when it reaches $x$.

::: algorithm alg:tfr-collapse (The Mostowski collapse as codes)
1. compute the ranks with @alg:tfr-rank; stop if there is a cycle
2. for each point $x$, in order of increasing rank:
3. $\quad$ let $c = 0$, the code of $\emptyset$
4. $\quad$ for each predecessor $y$ of $x$: set bit $c(\pi(y))$ of $c$ to 1
5. $\quad$ set $c(\pi(x)) = c$
6. return the codes; $R$ is extensional exactly when they are distinct
:::

```go file=examples/F3/wf/wf.go region=collapse
for _, x := range order { // increasing rank
    c := new(big.Int) // the code of the empty set
    for _, y := range r.Pred[x] {
        if !pi[y].IsInt64() || pi[y].Int64() >= 1<<24 {
            return nil, ErrTooLarge
        }
        c.SetBit(c, int(pi[y].Int64()), 1) // add the member pi(y)
    }
    pi[x] = c
}
```

Setting a bit twice changes nothing. So two predecessors with the same image give one element, as in @fig:tfr-non-extensional. For the relation of @fig:tfr-mostowski the codes are $0, 1, 2, 3$ and $2^2 + 2^3 = 12$. The tests take membership on each transitive set whose code is below $2^{16}$, and check that the collapse gives back the codes of its elements. The collapse of $\in$ on a transitive set is the identity. They also check on random relations that the codes are distinct exactly when the relation is extensional.

## Why the collapse matters

The theorem says that each well-founded extensional relation on a set is, up to isomorphism, membership on a transitive set. This is the form in which it enters the study of models of set theory. A model with a well-founded extensional relation in place of $\in$ can be replaced by a transitive set with the true $\in$. Mathlib has no Mostowski collapse, and Section 4.7 says what it has instead.

::: check chk:tfr-mostowski
1. Is the relation on $\{a, b, c\}$ with $a \mathrel{R} b$, $a \mathrel{R} c$ and $b \mathrel{R} c$ extensional? Compute its collapse.
2. Compute the collapse of the relation on $\{a, b, c, d\}$ with $a \mathrel{R} b$, $b \mathrel{R} c$ and $a \mathrel{R} d$. Is the collapse injective?
3. Why is the image of a collapse always a transitive set, even when $R$ is not extensional?
:::
