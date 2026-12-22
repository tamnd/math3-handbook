---
title: Signed sets and involutions
---

Many formulas of counting have signs: the alternating sums of binomial coefficients, inclusion-exclusion, and the formula for a determinant. A sum with signs counts the positive terms minus the negative terms. This section gives a single method to evaluate such a sum: pair off positive terms with negative ones, and count what is left.

## Signed sets

::: definition def:invol-signed-set (Signed set)
A **signed set** is a finite set $A$ with a function $\operatorname{sgn}: A \to \{1, -1\}$. Its [signed sum]{.idx} is
$$ \sum_{a \in A} \operatorname{sgn} a = \lvert A^+ \rvert - \lvert A^- \rvert , $$
where $A^+$ and $A^-$ are the elements with the sign $1$ and with the sign $-1$.
:::

::: lean def:invol-signed-set
:::

For a signed set of subsets of $[n]$ the usual sign is $(-1)^{\lvert S \rvert}$. With this sign, the signed sum of all subsets of $[n]$ is $\sum_k (-1)^k \binom{n}{k}$, which is $(1 - 1)^n = 0$ for $n \ge 1$ by @eq:bin-alternating. A signed set can also carry a weight, and then its generating function is $\sum_{a} \operatorname{sgn}(a)\, x^{w(a)}$, a series with integer coefficients of either sign.

## Involutions that reverse the sign

::: definition def:invol-sign-reversing (Sign-reversing involution)
An **involution** of a set $A$ is a map $\iota: A \to A$ with $\iota(\iota(a)) = a$ for every $a \in A$. An element with $\iota(a) = a$ is a [fixed point]{.idx} of $\iota$, and $\operatorname{Fix} \iota$ is the set of the fixed points. If $A$ is a signed set, $\iota$ is a **sign-reversing involution** when
$$ \operatorname{sgn} \iota(a) = -\operatorname{sgn} a \qquad \text{for every } a \notin \operatorname{Fix} \iota . $$
:::

::: lean def:invol-sign-reversing
:::

An involution is a bijection, since it is its own inverse. It splits $A$ into the fixed points and the pairs $\{a, \iota(a)\}$ with $a \neq \iota(a)$. When $\iota$ reverses signs, each pair holds one positive and one negative element.

::: theorem thm:invol-signed-sum (The signed sum is the signed count of the fixed points)
Let $\iota$ be a sign-reversing involution of a signed set $A$. Then
$$ \sum_{a \in A} \operatorname{sgn} a = \sum_{a \in \operatorname{Fix} \iota} \operatorname{sgn} a . $$ {#eq:invol-signed-sum}
If $A$ also has a weight and $w(\iota(a)) = w(a)$ for all $a$, the same holds with $\operatorname{sgn}(a)\, x^{w(a)}$ in place of $\operatorname{sgn} a$. In particular, if all the fixed points are positive, the signed sum is $\lvert \operatorname{Fix} \iota \rvert$.
:::

::: proof
The set $A \setminus \operatorname{Fix} \iota$ is a disjoint union of pairs $\{a, \iota(a)\}$. In each pair the two signs are opposite, so the pair adds $\operatorname{sgn} a + \operatorname{sgn} \iota(a) = 0$ to the sum. With a weight, the pair adds $(\operatorname{sgn} a + \operatorname{sgn} \iota(a))\,x^{w(a)} = 0$, because both elements have the same weight. Only the fixed points remain.
:::

::: lean thm:invol-signed-sum
:::

The theorem turns an algebraic question into a search: to evaluate an alternating sum, find a set that it counts with signs, and an involution that cancels as much as it can. A good involution leaves few fixed points, all of one sign. The first example has no fixed points at all.

::: example
On the subsets of $[n]$ with $n \ge 1$, let $\iota(S) = S \triangle \{n\}$: add $n$ to $S$ when it is missing, and remove it when it is there. Then $\iota(\iota(S)) = S$, and $\lvert \iota(S) \rvert = \lvert S \rvert \pm 1$, so $\iota$ reverses the sign $(-1)^{\lvert S \rvert}$. It has no fixed points, so $\sum_k (-1)^k \binom{n}{k} = 0$. This is the proof of @eq:bin-alternating by a map. We call this map the [toggle]{.idx} of $n$.
:::

A sum that stops halfway is harder for the binomial theorem, but not for an involution.

::: proposition prop:invol-alternating-binomial (A partial alternating sum)
For $n \ge 1$ and $0 \le m \le n - 1$,
$$ \sum_{k=0}^{m} (-1)^k \binom{n}{k} = (-1)^m \binom{n-1}{m} . $$ {#eq:invol-alternating-binomial}
:::

::: proof
Let $A$ be the set of subsets $S \subseteq [n]$ with $\lvert S \rvert \le m$, with the sign $(-1)^{\lvert S \rvert}$. Its signed sum is the left side. Toggle $n$ when the result stays in $A$:
$$ \iota(S) = \begin{cases} S \triangle \{n\} & \text{if } \lvert S \triangle \{n\} \rvert \le m , \\ S & \text{otherwise.} \end{cases} $$
If $\iota(S) = S \triangle \{n\} = T$, then $T \triangle \{n\} = S$ is in $A$, so $\iota(T) = S$. So $\iota$ is an involution, and it changes the size by one off its fixed points. A set $S$ is fixed exactly when adding $n$ would give $m + 1$ elements, that is, when $n \notin S$ and $\lvert S \rvert = m$. These are the $m$-subsets of $[n - 1]$, each with the sign $(-1)^m$. Now apply @thm:invol-signed-sum.
:::

::: lean prop:invol-alternating-binomial
:::

@fig:invol-pairing draws the proof for $n = 4$ and $m = 2$. The sum $1 - 4 + 6 = 3$ is the number of circled sets.

::: figure fig:invol-pairing {fig=d2-invol-pairing width=1.0}
The 11 subsets of $\{1, 2, 3, 4\}$ with at most two elements, coloured by their sign $(-1)^{\lvert S \rvert}$. The toggle of 4 pairs each set in the top row with the set in the bottom row that has 4 added. The three circled sets would get a third element, so they are fixed, and $1 - 4 + 6 = 3 = \binom{3}{2}$.
:::

## When a map is an involution

The proofs in this chapter all follow one pattern. Find an element, a place or a property that the element $a$ determines, then change $a$ at that place. The pattern needs care: the change must not move the place that the next application will choose.

::: pitfall
"Remove the least element of $S$ if $S \neq \varnothing$, and add 1 otherwise" is not an involution on the subsets of $[n]$. It sends $\{1, 2\}$ to $\{2\}$, and then $\{2\}$ to $\varnothing$, not back to $\{1, 2\}$. After the first step the least element is a different number, so the second step changes a different place. The toggle of $n$ works because the place, the number $n$, is the same for $S$ and for $\iota(S)$.
:::

A program can test a proposed involution on every element of a small signed set. The function `Check` in `examples/D2/involution` takes the set, the sign and the map, tests $\iota(a) \in A$, $\iota(\iota(a)) = a$ and the change of sign, and returns the signed sum and the fixed points. Its test runs the involution of @prop:invol-alternating-binomial for all $n \le 10$ and all $m < n$.

```go file=examples/D2/involution/involution.go region=check
for _, x := range set {
    sum += sign(x)
    y := f(x)
    switch {
    case !in[y]:
        return 0, nil, fmt.Errorf("f(%v) = %v is not in the set", x, y)
    case f(y) != x:
        return 0, nil, fmt.Errorf("f(f(%v)) = %v, not %v", x, f(y), x)
    case y == x:
        fixed = append(fixed, x)
    case sign(y) != -sign(x):
        return 0, nil, fmt.Errorf("f keeps the sign of %v", x)
    }
}
```

::: check chk:invol-signed-sets
1. For $n = 5$ and $m = 3$, find both sides of @eq:invol-alternating-binomial and list the fixed points of the involution.
2. On the subsets of $[3]$, is "toggle 1 if $2 \notin S$, else toggle 3" an involution? Does it reverse the sign?
:::
