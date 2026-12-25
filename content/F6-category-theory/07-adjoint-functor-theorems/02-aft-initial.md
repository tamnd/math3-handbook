---
title: Initial objects from weakly initial sets
---

An initial object is a limit of the whole category. This section replaces the whole category by a set of objects, and proves that a complete category with such a set has an initial object. It also shows why a set is needed: a small complete category is a preorder.

## Weakly initial sets

::: definition def:aft-weakly-initial (Weakly initial set)
Let $\mathcal{C}$ be a category. A set $W$ of objects of $\mathcal{C}$ is a **weakly initial set** when each object $X$ of $\mathcal{C}$ has at least one morphism $w \to X$ from some $w \in W$.
:::

::: lean def:aft-weakly-initial
:::

An initial object $I$ gives the weakly initial set $\{I\}$. The difference is that the morphisms from $W$ need not be unique. Three instances follow.

1. In the category of nonempty sets, $\{\{0\}\}$ is weakly initial, since each nonempty set receives a map from $\{0\}$. This category has no initial object. An initial object $I$ would be nonempty, and then it has two different maps to $\{0, 1\}$. The category has all products, with the empty product $\{0\}$. But no nonempty set has a map to $\{0\}$ that equalizes the two constant maps $\{0\} \to \{0, 1\}$, so this equalizer does not exist.
2. In a preorder, a set $W$ is weakly initial when each object lies above some element of $W$. In the finite truncation $\{0, 1, \dots, n\}$ of $\mathsf{Ord}^{\mathrm{op}}$ in @fig:aft-question, a set is weakly initial exactly when it contains $n$.
3. Let $\mathcal{E}$ be the category of the pairs $(G, g)$ of a finite group $G$ whose elements all satisfy $x^6 = 1$ and an element $g \in G$. A morphism $(G, g) \to (H, h)$ is a homomorphism that sends $g$ to $h$. The order of each $g$ divides $6$, so the cyclic group $\langle g \rangle$ is isomorphic to $\mathbb{Z}/d$ with $d \in \{1, 2, 3, 6\}$. The homomorphism $\mathbb{Z}/d \to G$ with $1 \mapsto g$ is a morphism $(\mathbb{Z}/d, 1) \to (G, g)$. So the four pairs $(\mathbb{Z}/d, 1)$ form a weakly initial set.

## The initial object theorem

The proof takes the product of a weakly initial set, and then cuts it down by an equalizer. @fig:aft-weakly-initial shows the two steps, in general and in the third instance above.

::: figure fig:aft-weakly-initial {fig=f6-aft-weakly-initial width=0.95}
An initial object from a weakly initial set, by a product and an equalizer. Left: the proof of the theorem. A weakly initial set $w_1, \dots, w_k$, its product $P$ with the projections, the endomorphisms $s$ of $P$, and the equalizer $e \colon E \to P$ of all of them. Each object $X$ gets a morphism from some $w_i$, and so from $P$ and from $E$. Right: the same steps in the category of the pairs $(G, g)$ of a finite group $G$ of exponent dividing $6$ and an element $g$ of $G$. A morphism $(G, g) \to (H, h)$ is a homomorphism that sends $g$ to $h$. The four cyclic groups $\mathbb{Z}/1$, $\mathbb{Z}/2$, $\mathbb{Z}/3$ and $\mathbb{Z}/6$, each with the generator $1$, form a weakly initial set, since each $(G, g)$ receives a morphism from the cyclic group that $g$ generates. Their product is $P = \mathbb{Z}/2 \times \mathbb{Z}/3 \times \mathbb{Z}/6$ with $p = (1, 1, 1)$, and the equalizer of the endomorphisms of $(P, p)$ is the subgroup that $p$ generates, a copy of $\mathbb{Z}/6$. The program lists the $1296$ endomorphisms of the group $P$, keeps the $36$ that fix $p$, and checks that the elements fixed by all of them are the $6$ multiples of $p$. It then checks that $(\mathbb{Z}/6, 1)$ has exactly one morphism to each pair $(G, g)$ with $G$ a product of at most two of the groups $\mathbb{Z}/2$, $\mathbb{Z}/3$ and $\mathbb{Z}/6$.
:::

The theorem needs the endomorphisms of an object to form a set. This holds because every category in this book is locally small (@def:cat-small).

::: theorem thm:aft-initial (Initial objects from weakly initial sets)
Let $\mathcal{C}$ be a complete category with a weakly initial set $W$. Then $\mathcal{C}$ has an initial object.
:::

::: proof
Let $P = \prod_{w \in W} w$, with the projections $\pi_w$. For each object $X$ there is a morphism $f \colon w \to X$ with $w \in W$, and then $f \circ \pi_w \colon P \to X$. So $\{P\}$ is weakly initial.

The endomorphisms of $P$ form a set $\mathcal{C}(P, P)$. Let $e \colon E \to P$ be their joint equalizer: the limit of the diagram with the two objects $P$, $P$ and all the endomorphisms of $P$ as its arrows. So $s \circ e = e$ for each $s \colon P \to P$, and $e$ is universal with this property. A morphism $f \colon P \to X$ gives the morphism $f \circ e \colon E \to X$, so $\{E\}$ is weakly initial. Also $e$ is a monomorphism, since two morphisms $a, b$ with $e \circ a = e \circ b$ are two factorizations of the same cone through the limit.

Let $h, k \colon E \to X$. Let $m \colon M \to E$ be the equalizer of $h$ and $k$, and let $r \colon P \to M$ be a morphism, which exists since $\{P\}$ is weakly initial. Then $e \circ m \circ r$ is an endomorphism of $P$, so
$$ e \circ (m \circ r \circ e) = (e \circ m \circ r) \circ e = e = e \circ 1_E . $$
Since $e$ is a monomorphism, $m \circ r \circ e = 1_E$. Then
$$ h = h \circ m \circ r \circ e = k \circ m \circ r \circ e = k , $$
since $h \circ m = k \circ m$. So each object receives exactly one morphism from $E$, and $E$ is initial.
:::

::: lean thm:aft-initial
:::

In the third instance, the product of the weakly initial set is $(P, p)$ with $P = \mathbb{Z}/1 \times \mathbb{Z}/2 \times \mathbb{Z}/3 \times \mathbb{Z}/6$ and $p = (0, 1, 1, 1)$, which is the pair $(\mathbb{Z}/2 \times \mathbb{Z}/3 \times \mathbb{Z}/6, (1, 1, 1))$ of the figure up to isomorphism. An endomorphism of $(P, p)$ fixes $p$, and so it fixes each multiple of $p$. The program behind @fig:aft-weakly-initial finds that these $6$ multiples are the only common fixed points. So $E = \langle p \rangle$, and $(E, p) \cong (\mathbb{Z}/6, 1)$, which is the initial object: a homomorphism $\mathbb{Z}/6 \to G$ with $1 \mapsto g$ exists and is unique, since $g^6 = 1$. The category $\mathcal{E}$ is not complete. A product $(Q, q)$ of countably many copies of $(\mathbb{Z}/2, 0)$ would give a bijection from the finite set $\mathcal{E}((\mathbb{Z}/2, 0), (Q, q))$ onto $\prod_n \mathcal{E}((\mathbb{Z}/2, 0), (\mathbb{Z}/2, 0))$. This product of sets has $2^{\aleph_0}$ elements, since each factor has the $2$ elements $0$ and the identity. So no such product exists in $\mathcal{E}$. The proof uses only the product of the four pairs and an equalizer of a finite set of morphisms, and these exist in $\mathcal{E}$.

## A small complete category is a preorder

Why not take $W$ to be the set of all objects? A complete category whose objects form a set has few morphisms. The following theorem of Freyd [@freyd1964] shows that only preorders qualify.

::: theorem thm:aft-freyd-preorder (Freyd)
Let $\mathcal{C}$ be a small complete category. Then between any two objects of $\mathcal{C}$ there is at most one morphism, so $\mathcal{C}$ is a preorder.
:::

::: proof
Suppose that $f \ne g$ are two morphisms $X \to Y$. Let $I$ be the set of all the morphisms of $\mathcal{C}$, and let $Y^I = \prod_{i \in I} Y$. For each subset $T \subseteq I$, let $u_T \colon X \to Y^I$ be the morphism whose component at $i$ is $f$ when $i \in T$ and $g$ when $i \notin T$. Different subsets give different components, so $T \mapsto u_T$ is one to one, by the uniqueness in @def:lim-product. Each $u_T$ is a morphism of $\mathcal{C}$, so this gives a one to one map $j \colon \mathcal{P}(I) \to I$. The map $I \to \mathcal{P}(I)$ that sends $j(T)$ to $T$ and each other element to $\varnothing$ is surjective, which contradicts @thm:cantor-power-set.
:::

::: lean thm:aft-freyd-preorder
:::

So the weakly initial set in @thm:aft-initial cannot be all the objects, except in a preorder. A complete category that is not a preorder has a proper class of objects, and the theorem needs a set among them that receives morphisms to everything. In $\mathsf{Ord}^{\mathrm{op}}$ there is no such set: a set $W$ of ordinals has the upper bound $\gamma = \bigcup W$, and the ordinal $\gamma + 1$ receives no morphism from $W$ in $\mathsf{Ord}^{\mathrm{op}}$.

## The finite preorder case

In a preorder each endomorphism is an identity, so the equalizer step of @thm:aft-initial changes nothing. The initial object is the greatest lower bound of $W$, if it exists. The package `aft` finds it in a finite poset.

::: algorithm alg:aft-initial (Initial object of a finite poset from a weakly initial set)
1. for each $x \in P$
2. | if no $w \in W$ has $w \le x$, stop: $W$ is not weakly initial
3. let $m$ be the greatest lower bound of $W$; if it does not exist, stop
4. if some $x \in P$ has $m \not\le x$, stop
5. return $m$
:::

::: lean alg:aft-initial
:::

When $W$ is weakly initial and $m$ exists, each $x$ lies above some $w \in W$, and so above $m$. So step 4 never stops, but the program checks it. Step 2 takes $O(|P| \, |W|)$ comparisons, and the function `Meet` takes $O(|P| \, |W|)$ more. Here is the loop.

```go file=examples/F6/aft/aft.go region=initial
for x := 0; x < P.N; x++ { // W must be weakly initial
    hit := false
    for _, w := range W {
        if P.Leq[w][x] {
            hit = true
            break
        }
    }
    if !hit {
        return -1, false
    }
}
m, ok := Meet(P, W) // the product of W in the preorder
if !ok {
    return -1, false
}
for x := 0; x < P.N; x++ {
    if !P.Leq[m][x] {
        return -1, false
    }
}
```

::: check chk:aft-initial
1. In the poset of the divisors of $12$, ordered by divisibility, is $\{2, 3\}$ weakly initial? Is $\{1\}$?
2. In the category $\mathcal{E}$, is $\{(\mathbb{Z}/6, 1)\}$ weakly initial? Is $\{(\mathbb{Z}/2, 1), (\mathbb{Z}/3, 1)\}$?
3. In the proof of @thm:aft-initial, why is the joint equalizer of all the endomorphisms of $P$ a limit of a small diagram?
:::
