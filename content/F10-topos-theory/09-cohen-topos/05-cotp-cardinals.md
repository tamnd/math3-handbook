---
title: The countable chain condition
---

By @thm:cotp-generic the Cohen topos of $B$ holds a family of distinct subsets of $\hat{\mathbb{N}}$ with index $\hat{B}$. For $\mathsf{ICH}$ to fail, the topos must also see that this family is large. A new map could make it small: a map from $\hat{\mathbb{N}}$ onto it would do. In this section we show that a condition can force only few such values. The reason is a count of the conditions that are pairwise incompatible.

## Antichains are countable

An *antichain* of conditions is a set of conditions that are pairwise incompatible. For instance, the four conditions with domain $\{(b, 0), (b, 1)\}$ form an antichain. By part 2 of @prop:cotp-truth, the conditions below an antichain behave independently: a statement can hold below one member and fail below another.

::: lemma lem:cotp-ccc (Antichains are countable) {lean="none: this chapter has no Lean ties"}
In the Cohen poset of a set $B$:

1. A finite antichain whose members each have exactly $n$ places has at most $2^n$ members.
2. Each antichain is countable.
:::

::: proof
*1.* Let $A$ be such an antichain. Let $E$ be the union of the domains of its members, and let $m = \lvert E \rvert$. Then $E$ is finite, since $A$ is finite and each domain is finite. There are $2^m$ functions $t \colon E \to 2$, and each of them is a condition. A member $p$ of $A$ fixes the values of $t$ on $n$ places of $E$ and leaves $m - n$ places free. So exactly $2^{m - n}$ of these functions extend $p$. No function $t$ extends two members of $A$, since $t$ would then be a common extension. So
$$ \lvert A \rvert \cdot 2^{m - n} \le 2^m , \qquad \lvert A \rvert \le 2^n . $$

*2.* Let $A$ be an antichain, and for each $n$ let $A_n$ be the set of the members of $A$ with exactly $n$ places. Each finite subset of $A_n$ is an antichain of the kind in part 1, so it has at most $2^n$ members. So $A_n$ is finite. Then $A = \bigcup_{n \in \mathbb{N}} A_n$ is a countable union of finite sets, and it is countable by @thm:crd-union-bound.
:::

A poset in which each antichain is countable satisfies the *countable chain condition*. The name is old: the condition is about antichains, not chains. The proof in set theory books often uses the $\Delta$-system lemma, which also covers finite partial functions with countably many values. For finite partial functions with values in $2$ the count above is enough. The package `examples/F10/conditions` computes the two sides of the count.

```go file=examples/F10/conditions/antichain.go region=counting
// Count returns, for the conditions cs, the number m of places in the
// union E of their domains and the sum over cs of the number of functions
// from E to {0, 1} that extend each condition. A condition with k places
// has 2^(m-k) such extensions. If cs is an antichain, no function extends
// two of them, so the sum is at most 2^m.
func Count(cs []Cond) (m int, sum uint64) {
    var E uint64
    for _, p := range cs {
        E |= p.Dom
    }
    m = bits.OnesCount64(E)
    for _, p := range cs {
        sum += 1 << (m - p.Len())
    }
    return m, sum
}
```

::: example ex:cotp-eight (Eight conditions and no ninth)
Name three places $0, 1, 2$, and take the eight conditions with domain $\{0, 1, 2\}$, one for each function from $\{0, 1, 2\}$ to $2$. They form an antichain with $n = 3$, and part 1 of @lem:cotp-ccc allows no more members with three places. In fact no condition of any size can join them. The restriction of a condition $q$ to $\{0, 1, 2\}$ extends to one of the eight functions, and $q$ is compatible with that member. The example in the package prints `antichain: true 8` and `places and extensions: 3 8`, which is the count $8 \cdot 2^0 = 2^3$. A search over all conditions with three places among six places finds no antichain with more than $8$ members. With four places among five it finds $16$, which is again $2^n$.
:::

@fig:cotp-counting shows the same count for $n = 2$. The bound $2^n$ does not depend on the number of places. So the conditions with $n$ places never form an infinite antichain, even with infinitely many places.

::: figure fig:cotp-counting {fig=f10-cotp-counting width=0.8}
Four conditions with two places each: $p_1 = \{0 \mapsto 1, 1 \mapsto 1\}$, $p_2 = \{0 \mapsto 1, 1 \mapsto 0\}$, $p_3 = \{0 \mapsto 0, 2 \mapsto 1\}$ and $p_4 = \{0 \mapsto 0, 2 \mapsto 0\}$. The union of the domains is $E = \{0, 1, 2\}$. The eight functions from $E$ to $\{0, 1\}$ are columns of three cells, in four pairs. Each pair extends one condition, whose cells are drawn in full, and the free cell is grey. So $4 \cdot 2 = 2^3$, and the bound $2^2 = 4$ is reached.
:::

## A condition forces few values

The next theorem is the use of the countable chain condition in this chapter. It bounds the number of values that a partial map from $\hat{S}$ can take among elements that the topos keeps apart. A global element of a sheaf $Y$ on the Cohen poset is an element of $Y(\varnothing)$, as $\varnothing$ is the top.

::: theorem thm:cotp-no-epi (A condition forces few values) {lean="none: this chapter has no Lean ties"}
In the Cohen topos of a set $B$, let $S$ be a set, $Y$ a sheaf and $(y_t)_{t \in T}$ a family of global elements of $Y$. Suppose that no condition forces $y_t = y_{t'}$ for $t \neq t'$. Let $r$ be a condition, and let $\psi(x, y)$ be a formula with $x \colon \hat{S}$ and $y \colon Y$, which may contain elements of sheaves at the stage $r$. Suppose that
$$ r \Vdash \forall x \colon \hat{S} \; \forall y, y' \colon Y \; \bigl( \psi(x, y) \wedge \psi(x, y') \Rightarrow y = y' \bigr) . $$
Then the set $T_r$ of the $t \in T$ with $r \Vdash \exists x \colon \hat{S} \; \psi(x, y_t)$ has at most $\lvert S \rvert \cdot \aleph_0$ members.
:::

::: proof
Let $t \in T_r$. By part 3 of @cor:cotp-constants, some $q \le r$ forces $\psi(\hat{s}, y_t)$ for some $s \in S$. With the axiom of choice, take such a condition $q_t$ and such an element $s_t$ for each $t \in T_r$. For $s \in S$ let $T_s$ be the set of the $t \in T_r$ with $s_t = s$. Then $T_r = \bigcup_{s \in S} T_s$.

Fix $s \in S$, and let $t \neq t'$ in $T_s$. We claim that $q_t$ and $q_{t'}$ are incompatible. Suppose that $u$ is a common extension. By part 1 of @prop:cotp-truth, $u$ forces $\psi(\hat{s}, y_t)$ and $\psi(\hat{s}, y_{t'})$. By part 4 of @prop:cotp-truth applied to the hypothesis at $u \le r$, the condition $u$ forces $y_t = y_{t'}$. This is against the hypothesis on the family.

So $t \mapsto q_t$ is injective on $T_s$, because a condition is compatible with itself. Its image is an antichain, which is countable by @lem:cotp-ccc. So each $T_s$ is countable, and $\lvert T_r \rvert \le \lvert S \rvert \cdot \aleph_0$ by @thm:crd-union-bound.
:::

For an infinite set $S$, the bound is $\lvert S \rvert$ by @thm:crd-hessenberg. Two families satisfy the hypothesis on $(y_t)$, and Section 9.6 uses both.

1. The elements $j(\hat{A})$ of $P\hat{\mathbb{N}}$ for $A \subseteq \mathbb{N}$, by parts 5 and 6 of @cor:cotp-constants. Here $\lvert T \rvert = 2^{\aleph_0}$.
2. The generic sets $g(\hat{b})$ for $b \in B$, by part 2 of @thm:cotp-generic and part 5 of @cor:cotp-constants. Here $\lvert T \rvert = \lvert B \rvert$.

So no condition forces that a partial map from $\hat{\mathbb{N}}$ reaches all the $j(\hat{A})$. Externally, a partial map from $\mathbb{N}$ reaches only countably many sets. The theorem says that the topos cannot do better, although it has new maps. In set theory the same fact says that forcing with a ccc poset keeps the cardinals.

::: check chk:cotp-cardinals
When are two conditions with one place each incompatible? Find the largest antichain of conditions with one place each, and compare it with part 1 of @lem:cotp-ccc.
:::
