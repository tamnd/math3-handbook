---
title: Kan extensions by computer
---

On finite categories, the pointwise formula is an algorithm. The package `kan` stores a finite category in the tables of the package `fincat` of Chapter 1, and a functor to finite sets as a `finlim.Diagram` of Chapter 5. It computes Lan and Ran by the colimits and the limits of the package `finlim`.

## Comma categories

Let $K \colon \mathcal{C} \to \mathcal{D}$ be a functor between finite categories, and let $d$ be an object of $\mathcal{D}$. The comma category $(K \downarrow d)$ has as objects the pairs $(c, a)$ with $c$ an object of $\mathcal{C}$ and $a \colon K(c) \to d$. A morphism $(c_i, a_i) \to (c_j, a_j)$ is a morphism $h \colon c_i \to c_j$ of $\mathcal{C}$ that passes a test in the composition table of $\mathcal{D}$.

::: algorithm alg:kan-comma (Comma category of a finite functor)
1. for each object $c$ of $\mathcal{C}$ and each $a \colon K(c) \to d$
2. | add the object $(c, a)$
3. for each pair of objects $(c_i, a_i)$, $(c_j, a_j)$ and each $h \colon c_i \to c_j$
4. | if $a_j \circ K(h) = a_i$, add the morphism $h$ from $(c_i, a_i)$ to $(c_j, a_j)$
5. compose the morphisms as in $\mathcal{C}$, and return the category
:::

::: lean alg:kan-comma
:::

For $(d \downarrow K)$, the objects use $a \colon d \to K(c)$, and the test in line 4 is $K(h) \circ a_i = a_j$.

The objects take $O(|\mathcal{C}_0| \, |\mathcal{D}_1|)$ steps, and the morphisms $O(n^2 \, |\mathcal{C}_1|)$ for $n$ objects of the comma category.

## The left and the right Kan extension

The function `Lan` applies @eq:kan-pointwise at each object $d$. It computes the colimit of $F \circ P_d$ with the function `Colimit` of @sec:lim-general, which joins classes of pairs as @alg:lim-coeq does. A morphism $g \colon d \to e$ acts on the classes as in the proof of @thm:kan-pointwise.

::: algorithm alg:kan-lan (Left Kan extension by the pointwise formula)
1. for each object $d$ of $\mathcal{D}$
2. | build $(K \downarrow d)$ by @alg:kan-comma
3. | let $L(d)$ be the colimit of $F \circ P_d$, the pairs $[(c, a), x]$ with $x \in F(c)$ up to the relation of @prop:lim-set
4. for each morphism $g \colon d \to e$ of $\mathcal{D}$
5. | set $L(g)[(c, a), x] = [(c, g \circ a), x]$
6. let $\eta_c(x) = [(c, 1_{K(c)}), x]$, and return $(L, \eta)$
:::

::: lean alg:kan-lan
:::

```go file=examples/F6/kan/kan.go region=lan
for d := 0; d < D.Objects; d++ {
    commas[d] = Over(K, d)
    class[d], offset[d], L.Size[d] = restrict(commas[d], F).Colimit()
}
for g := 0; g < D.Morphisms(); g++ { // g: d → e sends [(c, a), x] to [(c, g ∘ a), x]
    d, e := D.Src[g], D.Tgt[g]
    L.Map[g] = make([]int, L.Size[d])
    for i := range commas[d].C {
        c, a := commas[d].C[i], commas[d].A[i]
        j := commas[e].Index(c, D.Comp[g][a])
        for x := 0; x < F.Size[c]; x++ {
            L.Map[g][class[d][offset[d][i]+x]] = class[e][offset[e][j]+x]
        }
    }
}
```

Line 5 is well defined: a morphism $h$ from $(c, a)$ to $(c', a')$ in $(K \downarrow d)$ is also a morphism from $(c, g \circ a)$ to $(c', g \circ a')$ in $(K \downarrow e)$. The function `Ran` is dual. It lists the compatible families by @alg:lim-finset.

::: algorithm alg:kan-ran (Right Kan extension by the pointwise formula)
1. for each object $d$ of $\mathcal{D}$
2. | build $(d \downarrow K)$, and let $R(d)$ be the set of the families $(x_{(c, a)})$ in the limit of $F \circ P_d$
3. for each morphism $g \colon d \to e$ of $\mathcal{D}$ and each family $t \in R(d)$
4. | let $R(g)(t)$ be the family with the entry $t_{(c, a \circ g)}$ at each object $(c, a)$ of $(e \downarrow K)$
5. let $\varepsilon_c(t) = t_{(c, 1_{K(c)})}$, and return $(R, \varepsilon)$
:::

::: lean alg:kan-ran
:::

The function `Nats` lists the natural transformations between two functors to finite sets by a search over all families of maps. With it, `IsLan` checks that $\beta \mapsto \beta K \circ \eta$ is a bijection, as in @eq:kan-left, for a given functor $S$. The function `IsRan` checks the dual map $\beta \mapsto \varepsilon \circ \beta K$. The search grows as $|S(d)|^{|L(d)|}$, so the tests use sets of at most $3$ elements.

## Induced G-sets

For a subgroup $H$ of a group $G$ of permutations, the function `Induced` builds $G \times_H X$ of @eq:kan-induced. It numbers the pair $(g, x)$ as $g |X| + x$ and merges the classes with a union-find structure, as in @alg:lim-coeq.

::: algorithm alg:kan-induced (Induced G-set) {lean="none: the output is the induced G-set of the theorem on induced G-sets, which has no Lean form yet"}
1. make one class for each pair $(g, x)$ in $G \times X$
2. for each $g \in G$, $h \in H$ and $x \in X$
3. | merge the classes of $(g h, x)$ and $(g, h \cdot x)$
4. let $g'$ send the class of $(g, x)$ to the class of $(g' g, x)$, and return the classes
:::

The function `Coinduced` picks one element $g$ of each right coset $H g$ and lists the maps $\varphi$ by their values on these elements, so it finds $|X|^{[G : H]}$ maps.

## The tests

The tests in `kan_test.go` check the results of this chapter on small cases.

1. For the poset with $0 < 2$ and $1 < 2$ and its inclusion in the chain $0 < 1 < 2$, the categories $(K \downarrow d)$ have $1$, $2$ and $3$ objects and $1$, $2$ and $5$ morphisms, as in @fig:kan-comma.
2. Along an identity functor, both extensions give $F$ back, with $\eta$ and $\varepsilon$ bijections.
3. For $H = \{e, (1\,2)\}$ in $S_3$, the induced $G$-set has $6$ elements for the swap and for the trivial action, and the coinduced one has $2^3 = 8$ elements. Lan and Ran along $\mathsf{B}H \to \mathsf{B}G$ give the same sizes.
4. Along the functor to $\mathsf{1}$, Lan and Ran give the colimit and the limit of @prop:kan-limits.
5. Along the inclusion of the discrete category $\{0, 1\}$ in $\mathsf{2}$, Lan and Ran agree with @eq:kan-pointwise computed by hand.
6. For random functors on small posets, `IsLan` and `IsRan` hold for all small $S$.

One more test checks a coequalizer. Let $\mathcal{C}$ be the parallel pair $u, v \colon 0 \to 1$, and let $\mathcal{D}$ add a cone point $2$ with one morphism $1 \to 2$ that makes the two composites from $0$ equal. Then $(K \downarrow 2)$ is $\mathcal{C}$, and the test compares Lan at $2$ with @alg:lim-coeq on $50$ random pairs of maps.

::: check chk:kan-compute
1. Let $K$ be the identity functor of the chain $0 < 1 < 2$. How many objects and morphisms does $(K \downarrow 2)$ have?
2. Let $F(0) = \{0, 1\}$ and $F(1) = \{0, 1, 2\}$, with $F(u) = (0, 1)$ and $F(v) = (1, 2)$ as lists of values. How many elements does Lan have at the cone point?
3. Why does line 4 of @alg:kan-ran use $a \circ g$, and not $g \circ a$?
:::
