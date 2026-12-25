---
title: The general adjoint functor theorem
---

This section puts the two previous ones together. A left adjoint at $X$ is an initial object of a category built from $X$ and $G$. When $G$ preserves limits this category is complete, and the solution set condition gives it a weakly initial set.

## Comma categories

::: definition def:aft-comma (Comma category)
Let $G \colon \mathcal{D} \to \mathcal{C}$ be a functor, and let $X$ be an object of $\mathcal{C}$. The **comma category** $(X \downarrow G)$ has as objects the pairs $(A, a)$ of an object $A$ of $\mathcal{D}$ and a morphism $a \colon X \to G(A)$. A morphism $(A, a) \to (B, b)$ is a morphism $h \colon A \to B$ of $\mathcal{D}$ with $G(h) \circ a = b$. Composites and identities are those of $\mathcal{D}$.
:::

::: lean def:aft-comma
:::

The functor $(A, a) \mapsto A$ is the forgetful functor of $(X \downarrow G)$ to $\mathcal{D}$. The hom-set from $(A, a)$ to $(B, b)$ is a subset of $\mathcal{D}(A, B)$, so $(X \downarrow G)$ is locally small. When $\mathcal{C} = \mathsf{Set}$ and $X = \{\ast\}$, a morphism $\{\ast\} \to G(A)$ is an element of $G(A)$. Then $(\{\ast\} \downarrow G)$ is the category of elements $\operatorname{el}(G)$ of @def:yon-elements. In general, $(X \downarrow G) = \operatorname{el}(\mathcal{C}(X, G(-)))$. Three instances follow.

1. Let $U \colon \mathsf{Grp} \to \mathsf{Set}$ be the forgetful functor, and let $S$ be a set. An object of $(S \downarrow U)$ is a group $H$ with a map $f \colon S \to H$, and a morphism is a homomorphism that commutes with the maps from $S$.
2. Let $G \colon Q \to P$ be a monotone map between posets, as a functor. For $x \in P$, the comma category $(x \downarrow G)$ is the set $\{ y \in Q : x \le G(y) \}$ with the order of $Q$.
3. Let $I \colon \mathsf{CHaus} \to \mathsf{Top}$ be the inclusion of the full subcategory of compact Hausdorff spaces, and let $X$ be a space. An object of $(X \downarrow I)$ is a compact Hausdorff space $K$ with a continuous map $X \to K$.

::: lemma lem:aft-comma-initial (Universal arrows are initial objects)
A pair $(A, \eta)$ is a universal arrow from $X$ to $G$ exactly when it is an initial object of $(X \downarrow G)$. So $G$ has a left adjoint exactly when $(X \downarrow G)$ has an initial object for each object $X$ of $\mathcal{C}$.
:::

::: proof
By @def:adj-universal-arrow, $(A, \eta)$ is universal when each object $(Y, f)$ of $(X \downarrow G)$ has exactly one $h \colon A \to Y$ with $G(h) \circ \eta = f$. These $h$ are the morphisms $(A, \eta) \to (Y, f)$, so this says that $(A, \eta)$ is initial. The second statement follows by @thm:adj-universal-arrows.
:::

::: lean lem:aft-comma-initial
:::

::: lemma lem:aft-comma-complete (Comma categories are complete)
Let $\mathcal{D}$ be complete, and let $G \colon \mathcal{D} \to \mathcal{C}$ preserve limits. Then $(X \downarrow G)$ is complete for each object $X$ of $\mathcal{C}$, and its forgetful functor to $\mathcal{D}$ preserves limits.
:::

::: proof
Let $K \colon J \to (X \downarrow G)$ be a diagram with $J$ small, with $K(j) = (A_j, a_j)$. Let $(L, p)$ be a limit of the diagram $j \mapsto A_j$ in $\mathcal{D}$. Since $G$ preserves limits, $(G(L), G(p))$ is a limit of $j \mapsto G(A_j)$. For each $u \colon j \to j'$ in $J$, $K(u)$ is a morphism of the comma category, so $G(K(u)) \circ a_j = a_{j'}$. So the $a_j$ form a cone from $X$, and there is exactly one $\ell \colon X \to G(L)$ with $G(p_j) \circ \ell = a_j$ for all $j$. Then each $p_j$ is a morphism $(L, \ell) \to (A_j, a_j)$, and these form a cone over $K$.

Let $(B, b)$ be an object with a cone of morphisms $q_j \colon (B, b) \to (A_j, a_j)$. The $q_j$ form a cone over $j \mapsto A_j$ in $\mathcal{D}$, so there is exactly one $m \colon B \to L$ with $p_j \circ m = q_j$ for all $j$. Then $G(p_j) \circ G(m) \circ b = G(q_j) \circ b = a_j$ for all $j$, so $G(m) \circ b = \ell$ by the uniqueness of $\ell$. So $m$ is a morphism $(B, b) \to (L, \ell)$, and it is the only one with $p_j \circ m = q_j$. Thus $(L, \ell)$ is a limit of $K$, with the legs $p_j$.
:::

::: lean lem:aft-comma-complete
:::

## The solution set condition

When $\mathcal{D}$ is complete and $G$ preserves limits, @lem:aft-comma-complete, @thm:aft-initial and @lem:aft-comma-initial give a left adjoint as soon as each comma category has a weakly initial set. This is Freyd's condition.

::: definition def:aft-solution-set (Solution set condition)
A functor $G \colon \mathcal{D} \to \mathcal{C}$ satisfies the **solution set condition** when each object $X$ of $\mathcal{C}$ has a set of morphisms $f_i \colon X \to G(A_i)$, $i \in I$, with the following property. Each morphism $f \colon X \to G(Y)$ is $f = G(h) \circ f_i$ for some $i \in I$ and some $h \colon A_i \to Y$. The set of the pairs $(A_i, f_i)$ is a solution set at $X$.
:::

::: lean def:aft-solution-set
:::

So a solution set at $X$ is a weakly initial set of $(X \downarrow G)$. The morphism $h$ need not be unique. @fig:aft-solution-set shows the condition, and a finite case of it. Four instances follow.

::: figure fig:aft-solution-set {fig=f6-aft-solution-set width=0.9}
The solution set condition as a factorization through a set of objects. Left: the condition for a functor $G$ at an object $X$. Each morphism $f \colon X \to G(Y)$ factors as $f = G(h) \circ f_i$ through one of the morphisms $f_i \colon X \to G(A_i)$ of the solution set, by a morphism $h \colon A_i \to Y$, dashed. Right: the maps from the set $\{x\}$ with one element to the symmetric group $S_3$, one for each element of $S_3$, and the subgroup that the image of each map generates. Each map factors through the inclusion of its subgroup, so the five subgroups form a solution set for the maps from $\{x\}$ to $S_3$. The program computes the subgroup that each element generates. It checks that there are $5$ of them, of the orders $1$, $2$, $2$, $2$ and $3$, and that the map $x \mapsto \sigma$ takes its values in the subgroup that $\sigma$ generates.
:::

1. When $\mathcal{D}$ is small, all the pairs $(A, f)$ with $f \colon X \to G(A)$ form a set, and this set is a solution set at $X$. So each functor from a small category satisfies the condition. This covers the monotone maps between posets.
2. If $G$ has a left adjoint $F$, then the single unit $\eta_X \colon X \to G(F(X))$ is a solution set at $X$, by @def:adj-universal-arrow.
3. For the forgetful functor $U \colon \mathsf{Grp} \to \mathsf{Set}$, each map $f \colon S \to H$ factors through the subgroup $\langle f(S) \rangle$. These subgroups have a bounded size, but they form a proper class. @sec:aft-free-groups chooses a set of them, up to isomorphism.
4. The functor $G \colon \mathsf{Ord}^{\mathrm{op}} \to \mathbf{1}$ of @sec:aft-question fails the condition. A solution set at $\ast$ would be a set $W$ of ordinals that is weakly initial in $\mathsf{Ord}^{\mathrm{op}}$, and @sec:aft-initial showed that there is none.

## The theorem

::: theorem thm:aft-general (General adjoint functor theorem)
Let $\mathcal{D}$ be a complete category, and let $G \colon \mathcal{D} \to \mathcal{C}$ be a functor. Then $G$ has a left adjoint exactly when $G$ preserves limits and satisfies the solution set condition.
:::

::: proof
If $G$ has a left adjoint, then $G$ preserves limits by @thm:adj-preserves-limits, and the units form solution sets, by the second instance above.

Conversely, let $G$ preserve limits and satisfy the solution set condition, and fix an object $X$ of $\mathcal{C}$. We find an initial object of $(X \downarrow G)$ in four steps.

1. The category $(X \downarrow G)$ is complete and locally small, by @lem:aft-comma-complete.
2. A solution set $\{(A_i, f_i)\}$ at $X$ is a weakly initial set of $(X \downarrow G)$. Its product is $(P, p)$, with $P = \prod_i A_i$ and $p \colon X \to G(P)$ the morphism with the components $f_i$, as in the proof of @lem:aft-comma-complete.
3. Let $(E, x)$ be the joint equalizer of all the endomorphisms of $(P, p)$ in $(X \downarrow G)$.
4. By the proof of @thm:aft-initial, $(E, x)$ is an initial object of $(X \downarrow G)$.

By @lem:aft-comma-initial, $(E, x)$ is a universal arrow from $X$ to $G$. Since $X$ was arbitrary, $G$ has a left adjoint, by @thm:adj-universal-arrows.
:::

::: lean thm:aft-general
:::

This theorem is the **general adjoint functor theorem**. The proof builds $F(X)$ as an equalizer in a product of the objects of a solution set. @fig:aft-general shows the steps, and runs them in a case where each step can be seen.

::: figure fig:aft-general {fig=f6-aft-general width=0.95}
The steps of the proof of the general adjoint functor theorem. Left: the comma category of $X$ over $G$. An object is a morphism $X \to G(A)$, and a morphism from $(A, a)$ to $(B, b)$ is a morphism $h \colon A \to B$ with $G(h) \circ a = b$. Since $G$ preserves limits, the product $P$ of the solution set $A_1, \dots, A_k$ comes with the morphism $p \colon X \to G(P)$ whose components are the $f_i$. Right: the four steps, from the solution set to the product $(P, p)$, from $(P, p)$ to the equalizer $(E, x)$ of all its endomorphisms, and from $(E, x)$ to the universal arrow $(F(X), \eta_X)$. The program runs these steps for the inclusion $G$ of the closed sets of a space into all of its subsets, for each of the $29$ topologies on $3$ points. For each subset $A$, the solution set is the set of the closed sets that contain $A$. Its product is their intersection, the equalizer step changes nothing in a preorder, and the result is the closure of $A$. The program checks that the result is the least closed set that contains $A$ and that it is a left adjoint of $G$.
:::

The left adjoint is unique up to isomorphism (@thm:adj-unique), so the construction does not matter for the result. But the proof shows more than existence. It shows that $F(X)$ has a monomorphism into a product of objects of the solution set. For groups, this says that the free group on $S$ is a subgroup of a product of groups generated by images of $S$.

## Posets

Let $Q$ be a poset in which each subset has a greatest lower bound, and let $G \colon Q \to P$ be a monotone map into a poset $P$. As categories, $Q$ is complete, and $G$ preserves limits exactly when it preserves all greatest lower bounds. The solution set condition holds by the first instance above. So @thm:aft-general says that $G$ has a left adjoint exactly when it preserves all greatest lower bounds. The proof gives
$$ F(x) = \bigwedge \{ y \in Q : x \le G(y) \} , $$
the product of the comma category $(x \downarrow G)$, since the equalizer step does nothing. This is @prop:adj-galois-meets, with $P$ an arbitrary poset. For the inclusion of the closed sets of a space into all of its subsets, $F$ is the closure, as in @fig:aft-general.

::: algorithm alg:aft-poset (Left adjoint of a map between finite posets, by meets)
1. for each $x \in P$
2. | let $T_x = \{ y \in Q : x \le G(y) \}$, the comma category $(x \downarrow G)$
3. | let $m$ be the greatest lower bound of $T_x$ in $Q$; if it does not exist, stop: there is no left adjoint
4. | if $x \not\le G(m)$, stop: there is no left adjoint
5. | put $F(x) = m$
6. check that $x \le G(y)$ exactly when $F(x) \le y$, for all $x$ and $y$
:::

::: lean alg:aft-poset
:::

When $G$ preserves greatest lower bounds, $G(m)$ is the greatest lower bound of $G(T_x)$, so $x \le G(m)$ and step 4 does not stop. Then $m$ is the least element of $T_x$, so @alg:aft-poset returns the same map as @alg:adj-galois. Step 2 takes $O(|Q|)$ comparisons for each $x$. In step 3, `Meet` tests each element of $Q$ against all of $T_x$, which takes $O(|Q|^2)$ comparisons. Step 6 takes $O(|P| \, |Q|)$, so the whole algorithm takes $O(|P| \, |Q|^2)$ time. Here is the loop.

```go file=examples/F6/aft/aft.go region=poset
for x := 0; x < P.N; x++ {
    var comma []int
    for y := 0; y < Q.N; y++ {
        if P.Leq[x][G[y]] {
            comma = append(comma, y)
        }
    }
    m, ok := Meet(Q, comma)
    if !ok || !P.Leq[x][G[m]] {
        return nil, false // the meet is not in the comma set
    }
    F[x] = m
}
```

The function `PreservesMeets` checks the other side of the theorem: it runs through all subsets of $Q$ and compares $G$ of each greatest lower bound with the greatest lower bound of the image. The tests check that `LeftAdjoint` succeeds exactly when `PreservesMeets` holds, for random monotone maps between small lattices.

::: check chk:aft-general
1. Let $G \colon \mathsf{Ab} \to \mathsf{Set}$ be the forgetful functor and $S = \{a\}$. Describe two objects of $(S \downarrow G)$ and a morphism between them.
2. Let $G \colon \{0 < 1\} \to \{0 < 1 < 2\}$ be the monotone map with $G(0) = 0$ and $G(1) = 2$. Compute the comma categories $(x \downarrow G)$, and find the left adjoint.
3. In the second step of the proof of @thm:aft-general, why is the product $(P, p)$ computed by the product $P$ in $\mathcal{D}$?
:::
