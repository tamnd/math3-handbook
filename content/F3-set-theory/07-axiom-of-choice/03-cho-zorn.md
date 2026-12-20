---
title: Zorn's lemma
---

Most proofs in algebra that use choice do not build a well-order. They take a maximal object: a maximal ideal, a maximal independent set, a maximal extension of an order. Zorn's lemma gives such objects. We first name the subsets on which an order is total.

::: definition def:cho-chain (Chain)
Let $(P, \le)$ be a partially ordered set. A **chain** in $P$ is a subset $C \subseteq P$ such that $x \le y$ or $y \le x$ for all $x, y \in C$.
:::

::: lean def:cho-chain
:::

The empty set is a chain, and so is each set with one element. In a total order each subset is a chain. @fig:cho-chain shows a chain in the subsets of $\{1, 2, 3\}$, and two upper bounds of it.

::: figure fig:cho-chain {fig=f3-cho-chain width=0.55}
The subsets of $\{1, 2, 3\}$ ordered by inclusion. The chain $\emptyset \subseteq \{1\} \subseteq \{1, 2\}$ is in colour. Its upper bounds are $\{1, 2\}$ and $\{1, 2, 3\}$, with a ring. The top element is the only maximal element.
:::

::: theorem thm:cho-zorn (Zorn's lemma)
Assume the axiom of choice. Let $(P, \le)$ be a partially ordered set in which each chain has an upper bound. Then $P$ has a maximal element.
:::

We call this statement **Zorn's lemma**. A2, Chapter 1 used it as an axiom. The empty chain has an upper bound too, so the hypothesis makes $P$ nonempty.

::: proof
Suppose that $P$ has no maximal element. Let $C$ be a chain, and let $u$ be an upper bound of $C$. Since $u$ is not maximal, there is $v$ with $u < v$, and $v$ is a strict upper bound of $C$: $c < v$ for each $c \in C$. So the set $U(C)$ of the strict upper bounds of $C$ is nonempty for each chain $C$.

Let $g$ be a choice function for the nonempty subsets of $P$. By transfinite recursion, let $x_\alpha = g(U(\{x_\beta : \beta < \alpha\}))$, as long as $\{x_\beta : \beta < \alpha\}$ is a chain. By induction on $\alpha$, it is always a chain: each $x_\alpha$ is a strict upper bound of the earlier ones, so $x_\beta < x_\gamma$ for $\beta < \gamma$. So the recursion never stops, and $\alpha \mapsto x_\alpha$ is injective. Its restriction to the Hartogs number $h(P)$ is an injection of $h(P)$ into $P$, which contradicts @thm:crd-hartogs.
:::

::: lean thm:cho-zorn
:::

@fig:cho-zorn-proof shows the climb of the proof. It is the proof of @thm:cho-well-ordering in another dress: a choice function makes all the choices, the recursion follows them, and Hartogs' theorem makes the climb stop.

::: figure fig:cho-zorn-proof {fig=f3-cho-zorn-proof width=0.75}
The climb in the proof of @thm:cho-zorn. Each $x_\alpha$ is a strict upper bound of the points before it. At $\omega$ the points $x_n$ form a chain, and $x_\omega$ lies above all of them. If $P$ had no maximal element, the climb would go on through all the ordinals below $h(P)$.
:::

To use Zorn's lemma, you check that each chain has an upper bound. For a family of sets ordered by inclusion, the union of the chain is the usual candidate. Then you show that a maximal element is the object you want. For a finite poset no choice is necessary: the next algorithm reads the points in an order, and keeps each one that is comparable to all the points kept so far.

::: algorithm alg:cho-maximal-chain (A maximal chain of a finite poset)
1. input: a finite partially ordered set $(P, \le)$
2. list the points of $P$ as $p_1, \dots, p_n$
3. set $C = \emptyset$
4. for $i = 1, \dots, n$: if $p_i$ is comparable to each point of $C$, add $p_i$ to $C$
5. return $C$
:::

The result is a chain, as each point added is comparable to the earlier ones. It is maximal: a point $p_i$ that the loop rejects is not comparable to some point of $C$ at step $i$, and that point stays in $C$. The package `examples/F3/zorn` reads the points in the order of a linear extension, from @alg:cho-linear-extension of Section 7.5:

```go file=examples/F3/zorn/zorn.go region=chain
var chain []int
for _, x := range LinearExtension(p) {
    ok := true
    for _, c := range chain {
        if !p.Comparable(x, c) {
            ok = false // x is not comparable to a point kept
            break
        }
    }
    if ok {
        chain = append(chain, x)
    }
}
return chain
```

In an infinite poset, the same loop runs over a well-order of $P$, and the well-order needs choice. This is the Hausdorff maximal principle of Section 7.5.

::: check chk:cho-zorn
1. Find the maximal elements of the set $\{2, 3, 4, 5, 6, 7, 8, 9\}$ ordered by divisibility. Give a chain with three elements.
2. In $\omega$ with its usual order, each chain is a set of natural numbers. Which chains have an upper bound in $\omega$? Why does Zorn's lemma not apply?
3. Let $P$ be the set of the finite subsets of $\omega$, ordered by inclusion. Which hypothesis of Zorn's lemma fails?
:::
