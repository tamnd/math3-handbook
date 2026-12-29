---
title: The filtering conditions
---

A flat functor was defined by a property of its tensor product. This section replaces that property by three conditions on the functor itself. For a functor to $\mathsf{Set}$ they say that its category of elements is cofiltered. In a topos of sheaves each condition holds only locally, after a cover. As in Section 7.3, $\mathcal{C}$ is small and $\mathcal{E} = \mathsf{Sh}(\mathcal{D}, K)$.

## Jointly epic families

A family of maps $g_i \colon X_i \to Y$ is *jointly epic* if two maps $Y \to Z$ that agree after each $g_i$ are equal. This holds exactly when the induced map $\coprod_i X_i \to Y$ is an epi.

::: lemma lem:gmor-jointly-epic (Jointly epic families of sheaves) {lean="none: this chapter has no Lean ties"}
A family of maps of sheaves $g_i \colon X_i \to Y$, indexed by a set, is jointly epic if and only if the following holds. For each $d$ and each $y \in Y(d)$ there is a covering sieve $S$ on $d$ such that for each $k \colon d' \to d$ in $S$ there are an index $i$ and an $x \in X_i(d')$ with $g_i(x) = y \cdot k$.
:::

::: proof
Let $Q(d) = \coprod_i X_i(d)$ be the sum of presheaves, and let $g' \colon Q \to Y$ be the induced map. The sum of sheaves is $\mathbf{a} Q$ (@prop:shfs-limits-colimits), and the induced map is the $g$ with $g \eta = g'$. The condition of the lemma says that $g'$ is locally surjective, since a larger sieve covers when a smaller one does (@prop:gtop-saturation). By @thm:shfs-epi, $g$ is an epi exactly when it is locally surjective. If $g'$ is locally surjective, so is $g$, since $g'(q) = g(\eta q)$. If $g$ is locally surjective, so is $g' = g \eta$ by @lem:shfs-unit-local, as $\eta$ is locally surjective.
:::

## Three conditions

::: definition def:gmor-filtering (Filtering functor) {lean="none: this chapter has no Lean ties"}
A functor $A \colon \mathcal{C} \to \mathcal{E}$ is a **filtering functor** if these three families are jointly epic.

1. (F1) The maps $A(c) \to 1$, for all objects $c$.
2. (F2) For objects $c$ and $c'$, the maps $(A(u), A(u')) \colon A(e) \to A(c) \times A(c')$, for all pairs of arrows $u \colon e \to c$ and $u' \colon e \to c'$.
3. (F3) For parallel arrows $f, g \colon c \to c'$, the maps $A(h) \colon A(e) \to \operatorname{Eq}(A f, A g)$, for all arrows $h \colon e \to c$ with $f h = g h$. Here $\operatorname{Eq}(A f, A g)$ is the equalizer of $A(f)$ and $A(g)$.
:::

In (F3), $A(h)$ maps into the equalizer since $A(f) A(h) = A(f h) = A(g h) = A(g) A(h)$. Limits of sheaves are computed at each stage, so @lem:gmor-jointly-epic turns each condition into a statement about elements.

1. (F1) Each stage $d$ has a covering sieve $S$ such that for each $k \colon d' \to d$ in $S$ some $A(c)(d')$ is not empty.
2. (F2) For $a \in A(c)(d)$ and $a' \in A(c')(d)$ there is a covering sieve $S$ on $d$ such that for each $k \colon d' \to d$ in $S$ there are $u \colon e \to c$, $u' \colon e \to c'$ and $b \in A(e)(d')$ with $A(u) b = a \cdot k$ and $A(u') b = a' \cdot k$.
3. (F3) For $f, g \colon c \to c'$ and $a \in A(c)(d)$ with $A(f) a = A(g) a$ there is a covering sieve $S$ on $d$ such that for each $k \colon d' \to d$ in $S$ there are $h \colon e \to c$ with $f h = g h$ and $b \in A(e)(d')$ with $A(h) b = a \cdot k$.

For $\mathcal{E} = \mathsf{Set} = \mathsf{Sh}(1, J)$ only the maximal sieve covers, and $k$ is the identity. Then (F1) says that $\operatorname{el}(A)$ is not empty, (F2) gives a span of arrows in $\operatorname{el}(A)$ from $(e, b)$ to two given objects, and (F3) equalizes two parallel arrows of $\operatorname{el}(A)$. So $A \colon \mathcal{C} \to \mathsf{Set}$ is filtering if and only if $\operatorname{el}(A)$ is cofiltered. @fig:gmor-filtering draws the three conditions and a test on $\mathbb{G}$. The function `Filtering` of `examples/F10/points` tests the three conditions for a functor to finite sets.

```go file=examples/F10/points/points.go region=filtering
// Filtering returns nil when the category of elements of A is cofiltered:
// (F1) some A(c) is not empty; (F2) two elements a of A(c) and a2 of A(c2)
// come from one element b of A(e) along arrows u: e -> c and u2: e -> c2;
// (F3) when f, g: c -> d are parallel and A(f)a = A(g)a, there are h: e -> c
// with fh = gh and b in A(e) with A(h)b = a. These are the conditions of
// Section 7.4 for the topos of sets.
func (C *Cat) Filtering(A Functor) error {
    nonempty := false
    for _, s := range A.Size {
        nonempty = nonempty || s > 0
    }
    if !nonempty {
        return errors.New("points: (F1) fails, all values are empty")
    }
    m := C.Arrows()
    for c := 0; c < C.Objects; c++ {
        for c2 := 0; c2 < C.Objects; c2++ {
            for a := 0; a < A.Size[c]; a++ {
                for a2 := 0; a2 < A.Size[c2]; a2++ {
                    if !C.cone(A, c, a, c2, a2) {
                        return fmt.Errorf("points: (F2) fails at %d in A(%d) and %d in A(%d)", a, c, a2, c2)
                    }
                }
            }
        }
    }
    for f := 0; f < m; f++ {
        for g := 0; g < m; g++ {
            if f == g || C.Dom[f] != C.Dom[g] || C.Cod[f] != C.Cod[g] {
                continue
            }
            for a := 0; a < A.Size[C.Dom[f]]; a++ {
                if A.Map[f][a] == A.Map[g][a] && !C.fork(A, f, g, a) {
                    return fmt.Errorf("points: (F3) fails at arrows %d, %d and element %d", f, g, a)
                }
            }
        }
    }
    return nil
}
```

::: figure fig:gmor-filtering {fig=f10-gmor-filtering width=0.9}
The three filtering conditions as pictures in the category of elements. (F1): there is an element. (F2): two elements come from one element $b$. (F3): two parallel arrows that agree on $a$ become equal after an arrow $h$ that reaches $a$. Below, the test on $\mathbb{G}$: the functor $\mathbb{G}(V, -)$ passes all three, and the constant functor $1$ fails (F3) at the pair $s, t$. The program runs the three tests on both functors.
:::

## The relation in the tensor product

For the converse we need to know when two elements of $P \otimes_{\mathcal{C}} A = \mathbf{a} T(P)$ are equal, with $T$ as in @eq:gmor-tensor-stage. Write $\eta \colon T(P) \to \mathbf{a} T(P)$, and $[x, a]$ for the element of $T(P)(d)$ given by $x \in P(c)$ and $a \in A(c)(d)$. Restriction along $k \colon d' \to d$ gives $[x, a] \cdot k = [x, a \cdot k]$.

::: lemma lem:gmor-local-relation (Equality in the tensor product) {lean="none: this chapter has no Lean ties"}
Let $A$ be filtering, and let $x \in P(c)$, $a \in A(c)(d)$, $x' \in P(c')$ and $a' \in A(c')(d)$. Write $(x, a) \approx (x', a')$ if there is a covering sieve $S$ on $d$ such that each $k \colon d' \to d$ in $S$ has a *witness*: arrows $u \colon e \to c$, $u' \colon e \to c'$ and an element $b \in A(e)(d')$ with
$$ x \cdot u = x' \cdot u' , \qquad A(u) b = a \cdot k , \qquad A(u') b = a' \cdot k . $$
Then $\eta [x, a] = \eta [x', a']$ if and only if $(x, a) \approx (x', a')$.
:::

::: proof
A witness $(u, u', b)$ for $k$ gives the witness $(u, u', b \cdot n)$ for $k n$. So we may replace $S$ by any covering sieve generated by arrows that have witnesses (@prop:gtop-saturation).

*The relation is local.* Suppose that $(x, a \cdot k) \approx (x', a' \cdot k)$ by a sieve $S_k$, for each $k$ in a covering sieve $S$. A witness for $l \in S_k$ is a witness for $k l$. The arrows $k l$ generate a covering sieve. So $(x, a) \approx (x', a')$.

*It is an equivalence relation that contains @eq:gmor-tensor-relation.* For reflexivity take $u = u' = 1_c$ and $b = a \cdot k$. For the pair $(x, A(f) a)$ and $(x \cdot f, a)$, with $f \colon c'' \to c$ and $a \in A(c'')(d)$, take $u = f$, $u' = 1$ and $b = a \cdot k$; then $A(f)(a \cdot k) = (A(f) a) \cdot k$ as $A(f)$ is a map of sheaves. Symmetry exchanges $u$ and $u'$. For transitivity let $(x, a) \approx (x', a')$ with witnesses $(u, u', b)$ and $(x', a') \approx (x'', a'')$ with witnesses $(v, v', b')$, for $k$ in a common covering sieve. Apply (F2) to $b$ and $b'$: after a cover of $d'$, by arrows $l$, there are $w \colon e'' \to e$, $w' \colon e'' \to e'$ and $\beta$ with $A(w) \beta = b \cdot l$ and $A(w') \beta = b' \cdot l$. Then
$$ A(u' w) \beta = a' \cdot k l = A(v w') \beta . $$
Apply (F3) to the pair $u' w, v w'$ and to $\beta$: after a cover by arrows $m$, there are $h$ with $u' w h = v w' h$ and $\gamma$ with $A(h) \gamma = \beta \cdot m$. Put $U = u w h$ and $U'' = v' w' h$. Then
$$ x \cdot U = x' \cdot u' w h = x' \cdot v w' h = x'' \cdot U'' , $$
and $A(U) \gamma = a \cdot k l m$, $A(U'') \gamma = a'' \cdot k l m$. The arrows $k l m$ generate a covering sieve, so $(x, a) \approx (x'', a'')$.

*The two directions.* By @lem:shfs-unit-local, $\eta$ is locally injective. As $\mathbf{a} T(P)$ is a sheaf, $\eta z = \eta z'$ holds if and only if $z \cdot k = z' \cdot k$ for all $k$ in a covering sieve. If $(x, a) \approx (x', a')$, then for each $k \in S$
$$ [x, a \cdot k] = [x, A(u) b] = [x \cdot u, b] = [x' \cdot u', b] = [x', a' \cdot k] . $$
Conversely, let $[x, a \cdot k] = [x', a' \cdot k]$ in $T(P)(d')$ for each $k$ in a covering sieve. This equality comes from a finite chain of instances of @eq:gmor-tensor-relation at the stage $d'$. The relation $\approx$ at $d'$ contains them and is transitive, so $(x, a \cdot k) \approx (x', a' \cdot k)$. As $\approx$ is local, $(x, a) \approx (x', a')$.
:::

Each element of $\mathbf{a} T(P)(d)$ is locally of the form $\eta [x, a]$, since $\eta$ is locally surjective. So a map $\varphi \colon \mathbf{a} T(P) \to Y$ of sheaves is a mono as soon as $\varphi \eta [x, a] = \varphi \eta [x', a']$ implies $(x, a) \approx (x', a')$. Indeed, two elements with the same image are, after a common cover, of the form $\eta [x, a]$ and $\eta [x', a']$, and these agree; a sheaf is separated. By @thm:shfs-epi, $\varphi$ is then a mono.

## The theorem

::: theorem thm:gmor-filtering (Flat means filtering) {lean="none: this chapter has no Lean ties"}
A functor $A \colon \mathcal{C} \to \mathcal{E}$ is flat if and only if it is filtering. In particular, $A \colon \mathcal{C} \to \mathsf{Set}$ is flat if and only if $\operatorname{el}(A)$ is cofiltered.
:::

::: proof
*Flat implies filtering.* The functor $L = - \otimes_{\mathcal{C}} A$ preserves finite limits and, as a left adjoint, sums and epis. So it preserves jointly epic families. We use three jointly epic families of presheaves and the isomorphism $L \mathsf{y} \cong A$ of @thm:kan-yoneda-extension. Under this isomorphism, $L(\hat{h})$ is $A(h)$ for each arrow $h$, since $\hat{h} = \mathsf{y}(h)$.

1. The maps $\mathsf{y}(c) \to 1$: the element of $1(c)$ comes from $1_c$. Apply $L$, with $L 1 = 1$, to get (F1).
2. The maps $(\hat{u}, \hat{u}') \colon \mathsf{y}(e) \to \mathsf{y}(c) \times \mathsf{y}(c')$ for all spans $(u, u')$: the element $(u, u')$ comes from $1_e$. As $L$ preserves the product, we get (F2).
3. For $f, g \colon c \to c'$, the equalizer $Q$ of $\mathsf{y}(f)$ and $\mathsf{y}(g)$ has $Q(e) = \{ h \colon f h = g h \}$. The maps $\hat{h} \colon \mathsf{y}(e) \to Q$ are jointly epic, as $h = \hat{h}(1_e)$. As $L$ preserves the equalizer, we get (F3).

*Filtering implies flat.* By @thm:lim-products-equalizers it is enough that $L$ preserves the terminal object, binary products and equalizers. In each case we show that the comparison map is a mono and an epi; it is then an isomorphism (@cor:shfs-balanced). For a mono we use the criterion after @lem:gmor-local-relation. For an epi we show that it is locally surjective (@thm:shfs-epi).

*Terminal object.* Let $\ast$ be the element of $1(c)$. By (F1), the element of $1(d)$ is, after a cover, the image of some $\eta [\ast, a]$. So $L 1 \to 1$ is an epi. For $a \in A(c)(d)$ and $a' \in A(c')(d)$, (F2) gives witnesses $(u, u', b)$ after a cover, and $\ast \cdot u = \ast \cdot u'$. So $(\ast, a) \approx (\ast, a')$, and $L 1 \to 1$ is a mono.

*Binary products.* The map $\varphi \colon L(P \times Q) \to L P \times L Q$ sends $\eta [(x, y), a]$ to $(\eta [x, a], \eta [y, a])$. For an epi, take an element of $L P \times L Q$ at $d$. After a cover it is $(\eta [x, a], \eta [y, a'])$ with $a \in A(c)(d)$ and $a' \in A(c')(d)$. By (F2), after a further cover, $a = A(u) b$ and $a' = A(u') b$. Then the element is $(\eta [x \cdot u, b], \eta [y \cdot u', b]) = \varphi \eta [(x \cdot u, y \cdot u'), b]$.

For a mono, let $\varphi \eta [(x, y), a] = \varphi \eta [(x', y'), a']$. By @lem:gmor-local-relation, $(x, a) \approx (x', a')$ with witnesses $(u, u', b)$ and $(y, a) \approx (y', a')$ with witnesses $(v, v', b')$, after a common cover. By (F2) there are $w$, $w'$ and $\beta$ with $A(w) \beta = b$ and $A(w') \beta = b'$, after a cover. Then $A(u w) \beta = a = A(v w') \beta$, and (F3) gives $h$ and $\gamma$ with $u w h = v w' h$ and $A(h) \gamma = \beta$. Also $A(u' w h) \gamma = a' = A(v' w' h) \gamma$, and (F3) gives $h'$ and $\delta$ with $u' w h h' = v' w' h h'$ and $A(h') \delta = \gamma$. Here each equation with an element holds after restriction along the arrows of the covers. Put $g = w h h'$ and $g' = w' h h'$. Then $u g = v g'$ and $u' g = v' g'$, so
$$ x \cdot u g = x' \cdot u' g , \qquad y \cdot u g = y \cdot v g' = y' \cdot v' g' = y' \cdot u' g . $$
So $(u g, u' g, \delta)$ is a witness for $((x, y), a) \approx ((x', y'), a')$.

*Equalizers.* Let $\alpha, \beta \colon P \to Q$ have the equalizer $E \subseteq P$, and let $\operatorname{Eq} \subseteq L P$ be the equalizer of $L \alpha$ and $L \beta$. The map $L E \to L P$ is a mono: if $x, x' \in E$ and $(x, a) \approx (x', a')$ in $P$, the witnesses satisfy $x \cdot u = x' \cdot u'$ with both sides in the subpresheaf $E$, so they are witnesses in $E$. Hence $\psi \colon L E \to \operatorname{Eq}$ is a mono. For an epi, let $z \in \operatorname{Eq}(d)$. After a cover $z = \eta [x, a]$, and $\eta [\alpha x, a] = \eta [\beta x, a]$. By @lem:gmor-local-relation there are witnesses $(u, u', b)$ with $(\alpha x) \cdot u = (\beta x) \cdot u'$ and $A(u) b = A(u') b = a$, after a cover. By (F3) for the pair $u, u'$, after a further cover there are $h$ with $u h = u' h$ and $\gamma$ with $A(h) \gamma = b$. Then $\alpha(x \cdot u h) = (\alpha x) \cdot u h = (\beta x) \cdot u' h = \beta(x \cdot u' h) = \beta(x \cdot u h)$, so $x \cdot u h \in E$. And $z$ restricts to $\eta [x, A(u h) \gamma] = \eta [x \cdot u h, \gamma] = \psi \eta [x \cdot u h, \gamma]$.

The case of $\mathsf{Set}$ follows from the remark after @def:gmor-filtering.
:::

::: check chk:gmor-filtering
On $\mathbb{G}$, @fig:gmor-filtering shows that the constant functor $1$ fails (F3) at the pair $s, t$. Explain why (F1) and (F2) hold for $1$, and why (F3) fails there. Then check all three conditions for $\mathbb{G}(E, -)$, which is empty at $V$.
:::
