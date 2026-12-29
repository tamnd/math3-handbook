---
title: Maps
---

Let $h \colon L \to M$ be a bounded homomorphism of bounded distributive lattices. For $G \in X(M)$ put
$$ h^*(G) = h^{-1}(G) = \{a \in L : h(a) \in G\} . $$ {#eq:prd-dual-map}
Then $\chi_{h^*(G)} = \chi_G \circ h$ is a bounded homomorphism $L \to \mathbf{2}$. So $h^*(G)$ is a prime filter of $L$, and $h^*$ maps $X(M)$ to $X(L)$. This step uses the bounds, as @sec:prd-dual-space showed.

::: example ex:prd-maps-example (A homomorphism and its dual map)
Let $h \colon \mathbf{3} \to \mathbf{2} \times \mathbf{2}$ send $0 \mapsto 0$, $a \mapsto b$ and $1 \mapsto 1$. A map from a chain that keeps the order keeps meets and joins, since these are the smaller and the larger element. So $h$ is a bounded homomorphism. Its dual map sends
$$ h^*(\mathord{\uparrow} b) = \{a, 1\} = \mathord{\uparrow} a , \quad h^*(\mathord{\uparrow} c) = \{1\} = \mathord{\uparrow} 1 . $$
So $h^*$ is a bijection of two points that are not comparable onto the chain $\mathord{\uparrow} 1 \subseteq \mathord{\uparrow} a$. It keeps the order, but it is not an order embedding. Here $h$ is injective and not onto, and @fig:prd-maps shows the pair.
:::

::: figure fig:prd-maps {fig=a14-prd-maps width=0.85}
Top: the homomorphism $h$ from $\mathbf{3}$ to $\mathbf{2} \times \mathbf{2}$ with $a \mapsto b$. Bottom: its dual map $h^*$, in the opposite direction. It sends the two points $\mathord{\uparrow} b$ and $\mathord{\uparrow} c$ to the points $\mathord{\uparrow} a$ and $\mathord{\uparrow} 1$ of a chain.
:::

::: theorem thm:prd-maps (Homomorphisms and maps) {lean="none: Mathlib has BddDistLat and ContinuousOrderHom, documented as Priestley homomorphisms, at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch04Priestley.lean"}
Let $L$, $M$ and $N$ be bounded distributive lattices.

1. For each bounded homomorphism $h \colon L \to M$, the map $h^*$ of @eq:prd-dual-map is a continuous map $X(M) \to X(L)$ that keeps the order. For each $a \in L$, $(h^*)^{-1}(\widehat{a}) = \widehat{h(a)}$.
2. Each continuous map $f \colon X(M) \to X(L)$ that keeps the order is $h^*$ for exactly one bounded homomorphism $h \colon L \to M$.
3. For bounded homomorphisms $h \colon L \to M$ and $g \colon M \to N$, $(g \circ h)^* = h^* \circ g^*$. The identity of $L$ gives the identity of $X(L)$.
4. A bounded homomorphism $h$ is injective exactly when $h^*$ is onto. If $h$ is onto, then $h^*$ is an order embedding and a homeomorphism of $X(M)$ onto a closed subspace of $X(L)$.
:::

::: proof
(1) If $G \subseteq G'$, then $h^{-1}(G) \subseteq h^{-1}(G')$. For $a \in L$ we have $a \in h^*(G)$ exactly when $G \in \widehat{h(a)}$. This proves the equation, and the complements of the two sets correspond in the same way. These sets are open, so $h^*$ is continuous by @prop:tmap-subbasis-test.

(2) Let $a \in L$. The set $f^{-1}(\widehat{a})$ is clopen, as the inverse image of a clopen set. It is an up-set, since $f$ keeps the order. By @thm:prd-recover (1) it equals $\widehat{c}$ for exactly one $c \in M$; put $h(a) = c$. Inverse images keep $\cap$, $\cup$, $\varnothing$ and the whole space. With @thm:prd-recover (1) on both sides, for example
$$ \widehat{h(a \wedge b)} = f^{-1}(\widehat{a} \cap \widehat{b}) = \widehat{h(a)} \cap \widehat{h(b)} = \widehat{h(a) \wedge h(b)} . $$
So $h(a \wedge b) = h(a) \wedge h(b)$, and in the same way $h$ keeps joins and bounds. For $G \in X(M)$, $a \in h^*(G)$ exactly when $G \in \widehat{h(a)} = f^{-1}(\widehat{a})$, that is, when $a \in f(G)$. So $h^* = f$. If also $k^* = f$, then $\widehat{k(a)} = f^{-1}(\widehat{a}) = \widehat{h(a)}$ by (1), so $k = h$.

(3) We have $(g \circ h)^{-1}(H) = h^{-1}(g^{-1}(H))$ for each $H \in X(N)$.

(4) Let $h$ be injective, and let $F \in X(L)$. Let $F'$ be the set of the $b \in M$ with $b \ge h(a)$ for some $a \in F$. It is a filter, since $h(a) \wedge h(a') = h(a \wedge a')$. Let $I$ be the set of the $b$ with $b \le h(c)$ for some $c \notin F$. It is an ideal, since $L \setminus F$ is an ideal (@lem:mdi-prime-complement). Suppose that $h(a) \le b \le h(c)$ with $a \in F$ and $c \notin F$. Then $h(a \wedge c) = h(a)$, so $a \wedge c = a$ by injectivity. This gives $a \le c$ and $c \in F$, which is false. So $F' \cap I = \varnothing$. By @thm:mdi-prime-ideal and @lem:mdi-prime-complement there is a prime filter $G \supseteq F'$ that misses $I$. It contains $h(F)$ and misses $h(L \setminus F)$, so $h^*(G) = F$.

Conversely, let $h^*$ be onto, and let $a \ne b$. By @thm:prd-recover (1) some $F$ lies in exactly one of $\widehat{a}$ and $\widehat{b}$, say in $\widehat{a}$. Write $F = h^*(G)$. Then $h(a) \in G$ and $h(b) \notin G$, so $h(a) \ne h(b)$.

Let $h$ be onto, and let $h^*(G) \subseteq h^*(G')$. For $b \in G$ choose $a$ with $h(a) = b$. Then $a \in h^*(G) \subseteq h^*(G')$, so $b \in G'$. Thus $G \subseteq G'$, and $h^*$ is an order embedding, in particular injective. The space $X(M)$ is compact and $X(L)$ is Hausdorff, so $h^*$ is a closed map by @thm:tcpt-homeomorphism. Its image is closed, and $h^*$ is a homeomorphism onto it.
:::

@thm:prd-recover and @thm:prd-maps together are **Priestley duality**. Bounded distributive lattices with bounded homomorphisms correspond to Priestley spaces with continuous maps that keep the order, and all arrows turn around. @exr:prd-onto proves the converse of the last claim of (4).

::: example ex:prd-maps-onto (A surjective homomorphism)
Let $g \colon \mathbf{3} \to \mathbf{2}$ send $0 \mapsto 0$ and $a, 1 \mapsto 1$. It keeps the order, so it is a bounded homomorphism, and it is onto. The only prime filter of $\mathbf{2}$ is $\{1\}$, and $g^*(\{1\}) = \{a, 1\} = \mathord{\uparrow} a$. So $g^*$ maps the one point of $X(\mathbf{2})$ to the point $\mathord{\uparrow} a$ of the chain $X(\mathbf{3})$. It is an order embedding, and it is not onto, since $g$ is not injective.

The same happens for the chain $C$ of @ex:prd-omega-dual. Let $k \colon C \to \mathbf{3}$ send $0 \mapsto 0$, each number $n \ge 1$ to $a$, and $\omega \mapsto 1$. It keeps the order and is onto. Then $k^*(\mathord{\uparrow} a) = \mathord{\uparrow} 1$ and $k^*(\mathord{\uparrow} 1) = \mathord{\uparrow} \omega$. The image is the closed set of the first point and the limit of the sequence.
:::

The package `examples/A14/priestley` computes dual maps of finite lattices. It stores a prime filter as a set of bits, and $h$ as the list of its values.

```go file=examples/A14/priestley/priestley.go region=dual-map
index := map[uint]int{}
for i, f := range pl {
    index[f] = i
}
out := make([]int, len(pm))
for k, g := range pm {
    var f uint // the set of the a with h(a) in g
    for a, ha := range h {
        if g>>ha&1 == 1 {
            f |= 1 << a
        }
    }
    i, ok := index[f]
    if !ok {
        i = -1
    }
    out[k] = i
}
return out
```

Its test runs through all 373 bounded homomorphisms between the distributive lattices with two to five elements. It checks (4) and the fact that each $h^*$ keeps the order.

For a finite lattice the duality is Birkhoff's theorem. Let $J(L)$ be the set of the join-irreducible elements of $L$, as in @sec:mdi-representation.

::: proposition prop:prd-finite (Finite lattices) {lean="none: Mathlib has OrderIso.lowerSetSupIrred at commit fc4f59e577f; the tie waits for Math3/A14/Ch04Priestley.lean"}
Let $L$ be a finite distributive lattice.

1. The space $X(L)$ is finite and discrete. The map $j \mapsto \mathord{\uparrow} j$ is an order isomorphism of $J(L)$ with the reversed order onto $X(L)$.
2. Under this map, $\widehat{a}$ corresponds to the down-set $\{j \in J(L) : j \le a\}$ of $J(L)$. So @thm:prd-recover (1) gives @prop:mdi-finite-birkhoff again.
:::

::: proof
The set $X(L)$ is finite, and it is Hausdorff by @prop:prd-hausdorff. So each point is closed, each subset is closed, and the space is discrete. The proof of @prop:mdi-finite-birkhoff shows that $j \mapsto \mathord{\uparrow} j$ is a bijection of $J(L)$ onto the prime filters. Also $\mathord{\uparrow} j \subseteq \mathord{\uparrow} k$ exactly when $k \le j$, so the map reverses the order. This proves (1). The filter $\mathord{\uparrow} j$ contains $a$ exactly when $j \le a$, which gives the first claim of (2). Under the map, the up-sets of $X(L)$ become the down-sets of $J(L)$, and all of them are clopen. So $a \mapsto \widehat{a}$ becomes the map of @prop:mdi-finite-birkhoff.
:::

Conversely, a finite poset $P$ with the discrete topology is a Priestley space, and $\operatorname{ClopUp} P$ is the lattice of its up-sets. By @thm:prd-recover (2), $P$ is isomorphic to $X(\operatorname{ClopUp} P)$. So the finite distributive lattices and the finite posets determine each other.

::: check chk:prd-maps

1. Let $h \colon \mathbf{2} \to \mathbf{3}$ send $0 \mapsto 0$ and $1 \mapsto 1$. Find $h^*$.
2. Use @prop:prd-finite to find the dual space of the lattice of the divisors of $12$.
:::
