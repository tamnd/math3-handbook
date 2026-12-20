---
title: Comparing well-orders
---

Two finite sets can be compared by size: match their elements one by one, and see which set runs out first. For two well-orders the same idea works, with no counting. Match the least element of one with the least element of the other, then the next with the next, and go on. At a point with no immediate predecessor, such as $\infty$ in $\mathbb{N} \cup \{\infty\}$, match it with the least element of the other order that is not yet used. The theorem of this section says that the process is well defined, and that it ends in one of three ways.

## The comparison theorem

::: theorem thm:wo-comparison (Comparison of well-orders)
Let $A$ and $B$ be well-ordered sets. Then exactly one of these holds:

1. $A \cong B$;
2. $A \cong B_b$ for some $b \in B$;
3. $A_a \cong B$ for some $a \in A$.

In each case the isomorphism is unique, and in case 2 or 3 the point $b$ or $a$ is unique.
:::

The proof does not build the matching step by step. It writes down the whole matching at once, as a set of pairs. A point $a$ goes to a point $b$ when the part of $A$ below $a$ has the same shape as the part of $B$ below $b$. Then it checks that this set of pairs is an isomorphism between initial segments, and that one of the two segments is the whole order.

::: proof
Let
$$ f = \{(a, b) \in A \times B : A_a \cong B_b\} . $$ {#eq:wo-matching}
*Step 1: $f$ is an injective function.* If $(a, b)$ and $(a, b')$ are in $f$, then $B_b \cong A_a \cong B_{b'}$, so $b = b'$ by @prop:wo-segments-distinct. In the same way, $(a, b)$ and $(a', b)$ in $f$ give $a = a'$. Let $D \subseteq A$ be the domain of $f$ and $R \subseteq B$ its range.

*Step 2: $f$ is increasing.* Let $(a, b) \in f$ and $a' < a$. Let $g : A_a \to B_b$ be the isomorphism. It maps the segment $A_{a'}$ of $A_a$ onto the segment of $B_b$ below $g(a')$, so $A_{a'} \cong B_{g(a')}$. So $a' \in D$ and $f(a') = g(a') < b = f(a)$. This shows two things: $D$ is an initial segment of $A$, and $f$ is increasing. The same argument with the roles of $A$ and $B$ exchanged shows that $R$ is an initial segment of $B$. So $f$ is an isomorphism of $D$ onto $R$.

*Step 3: $D = A$ or $R = B$.* Suppose not. Then $D = A_a$ and $R = B_b$ for some $a$ and $b$, by @prop:wo-segments-are-wa. Now $f$ is an isomorphism of $A_a$ onto $B_b$, so $(a, b) \in f$, and $a \in D = A_a$. This is false.

*Step 4: the three cases.* If $D = A$ and $R = B$, then $A \cong B$. If $D = A$ and $R \ne B$, then $R = B_b$ for some $b$, and $A \cong B_b$. If $D \ne A$, then $R = B$, and $A_a \cong B$.

*Step 5: only one case holds.* If $A \cong B$ and $A \cong B_b$, then $B \cong B_b$, against @prop:wo-no-segment-iso. If $A_a \cong B$ and $A \cong B_b$, let $g : A \to B_b$ be an isomorphism. It maps $A_a$ onto $B_{g(a)}$, a segment of $B_b$, so $B \cong A_a \cong B_{g(a)}$, against @prop:wo-no-segment-iso again. The case $A \cong B$ and $A_a \cong B$ is the first case with the roles exchanged. The uniqueness of the isomorphism is @prop:wo-iso-unique, and the uniqueness of $a$ or $b$ is @prop:wo-segments-distinct.
:::

::: lean thm:wo-comparison
:::

The set $f$ of @eq:wo-matching is a set by separation (@def:zfc-separation), as a subset of $A \times B$. The proof chooses nothing: each pair is in $f$ or not, by a property that does not depend on any choice. Chapter 4 builds maps of this kind by transfinite recursion, and the proof above is an early case of that method.

@fig:wo-comparison shows case 2. The matching takes each natural number to itself, the first point after the copy of $\mathbb{N}$ in $A$ to the first point after it in $B$, and the second to the second. Then $A$ runs out, and $B$ runs on.

::: figure fig:wo-comparison {fig=f3-wo-comparison width=0.85}
Two well-orders matched from below. The order $A$ is a copy of $\mathbb{N}$ with two more points, and $B$ is a copy of $\mathbb{N}$ with five more points. The matching joins each point of $A$ to the point of $B$ below it. The points of $B$ after the last joined point are in colour: $A$ is isomorphic to the segment of $B$ below the third extra point of $B$.
:::

## A preorder on well-orders

Write $A \preceq B$ when $A$ is isomorphic to $B$ or to an initial segment $B_b$. The comparison theorem says that $A \preceq B$ or $B \preceq A$ for any two well-orders. It also says that $A \preceq B$ and $B \preceq A$ together give $A \cong B$: otherwise two of the three cases would hold at once. So well-orders, up to isomorphism, form a linear order. The next sections make the classes of this order into sets, the ordinals.

::: pitfall
The order $\preceq$ asks for an isomorphism onto an initial segment, not onto any subset. The order $\mathbb{N}$ is isomorphic to the subset $\{0\} \times \mathbb{N}$ of $\{0, 1\} \times \mathbb{N}$, which is an initial segment. It is also isomorphic to the subset $\{1\} \times \mathbb{N}$, which is not. For well-orders the two notions agree in the end: if $A$ is isomorphic to any subset of $B$, then $A \preceq B$ (@exr:wo-order-preserving-type).
:::

## Comparing finite well-orders

For finite well-orders the matching of @eq:wo-matching is the list of @alg:wo-check, read in parallel. The $k$-th element of $A$ has $k$ elements below it, so its segment is isomorphic to the segment of the $k$-th element of $B$.

::: algorithm alg:wo-compare (Compare two finite well-orders)
1. list $A$ and $B$ in increasing order by @alg:wo-check, as $a_0 < a_1 < \dots < a_{m-1}$ and $b_0 < b_1 < \dots < b_{n-1}$
2. for $i = 0, 1, \dots, \min(m, n) - 1$
3. | set $f(a_i) = b_i$
4. if $m = n$: return $f$ and "$A \cong B$"
5. if $m < n$: return $f$ and "$A \cong B_{b_m}$"
6. return $f$ and "$A_{a_n} \cong B$", with $f$ the isomorphism of $A_{a_n}$ onto $B$
:::

The Go function `Compare` of the package `examples/F3/wellorder` does the same. It returns the matching as a map, and the case as $0$, $-1$ or $+1$:

```go file=examples/F3/wellorder/wellorder.go region=compare
f := map[int]int{}
i := 0
for i < len(la) && i < len(lb) {
    f[la[i]] = lb[i] // the least element not yet matched goes to the least element not yet used
    i++
}
switch {
case i == len(la) && i == len(lb):
    return f, 0, true
case i == len(la):
    return f, -1, true // a runs out first: f maps a onto the segment of b below lb[i]
default:
    return f, +1, true // b runs out first
}
```

The test of the package builds random pairs of finite well-orders and checks that the case agrees with the sizes: $0$ when $m = n$, $-1$ when $m < n$ and $+1$ when $m > n$. For finite orders the comparison theorem says no more than this. Its content lies in the infinite case, where sizes do not decide the matter, as @ex:wo-isomorphisms shows.

::: check chk:wo-comparison
1. Which case of @thm:wo-comparison holds for $A = \mathbb{N} \cup \{\infty\}$ and $B = \{0, 1\} \times \mathbb{N}$? Give the point $b$ or $a$.
2. In the proof, why is the domain $D$ of $f$ an initial segment of $A$?
3. Run @alg:wo-compare on $A$: $2 < 0 < 1$ and $B$: $1 < 3 < 0 < 2$.
:::
