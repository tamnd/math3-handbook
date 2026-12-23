---
title: Limits of a diagram
---

Products, equalizers, pullbacks and terminal objects have one shape in common. Each starts from some objects and morphisms, and asks for the best object with morphisms to all of them that agree with the given morphisms. This section states that shape once, for any small category of indices.

## Diagrams and cones

::: definition def:lim-diagram (Diagram)
Let $\mathcal{C}$ be a category and $J$ a small category. A **diagram in a category** $\mathcal{C}$ of shape $J$ is a functor $D \colon J \to \mathcal{C}$. It is finite when $J$ has finitely many morphisms.
:::

::: lean def:lim-diagram
:::

The shape says which objects and morphisms the diagram has, and the functor $D$ draws them in $\mathcal{C}$. Here are the shapes of the earlier sections.

1. The empty category: the empty diagram.
2. A [[discrete-category|discrete category]] on a set $I$: a family $(X_i)_{i \in I}$ of objects, with no morphisms but the identities.
3. The parallel pair $0 \rightrightarrows 1$ (@ex:cat-finite): two morphisms $f, g \colon X \to Y$.
4. The cospan $0 \to 2 \leftarrow 1$: two morphisms $f \colon X \to Z$ and $g \colon Y \to Z$.
5. The span $1 \leftarrow 0 \to 2$: two morphisms $f \colon A \to B$ and $g \colon A \to C$.
6. The poset $\mathbb{N}$, or its opposite: a chain $X_0 \to X_1 \to X_2 \to \cdots$, or a tower $\cdots \to X_2 \to X_1 \to X_0$.

::: definition def:lim-cone (Cone and cocone)
Let $D \colon J \to \mathcal{C}$ be a diagram. A **cone over a diagram** $D$ is an object $T$, the apex, with a morphism $t_i \colon T \to D(i)$ for each object $i$ of $J$, such that $D(u) \circ t_i = t_j$ for each morphism $u \colon i \to j$ of $J$. A morphism of cones from $(T, t)$ to $(T', t')$ is a morphism $m \colon T \to T'$ with $t'_i \circ m = t_i$ for each $i$.

A **cocone over a diagram** $D$ is an object $S$ with morphisms $s_i \colon D(i) \to S$ such that $s_j \circ D(u) = s_i$ for each $u \colon i \to j$.
:::

::: lean def:lim-cone
:::

The cones over $D$ and their morphisms form a category, with the composition of $\mathcal{C}$. A cone over a diagram $D \colon J \to \mathcal{C}$ is a cocone over the diagram $D^{\mathrm{op}} \colon J^{\mathrm{op}} \to \mathcal{C}^{\mathrm{op}}$.

A cone with apex $T$ is a natural transformation. Let $\Delta T \colon J \to \mathcal{C}$ be the constant functor, with $\Delta T(i) = T$ and $\Delta T(u) = 1_T$. A natural transformation $t \colon \Delta T \Rightarrow D$ has components $t_i \colon T \to D(i)$, and its square for $u \colon i \to j$ reads $D(u) \circ t_i = t_j \circ 1_T$. This is the condition of a cone.

## Limits

::: definition def:lim-limit (Limit and colimit)
A **limit of a diagram** $D \colon J \to \mathcal{C}$ is a cone $(L, p)$ over $D$ such that for each cone $(T, t)$ over $D$ there is exactly one morphism $u \colon T \to L$ with $p_i \circ u = t_i$ for every object $i$ of $J$. A **colimit of a diagram** $D$ is a cocone $(S, s)$ such that for each cocone $(T, t)$ there is exactly one $v \colon S \to T$ with $v \circ s_i = t_i$ for every $i$.
:::

::: lean def:lim-limit
:::

So a limit is a terminal object of the category of cones over $D$, and a colimit is an initial object of the category of cocones. We write $\lim D$ for the apex of a limit, and $\operatorname{colim} D$ for the apex of a colimit. The morphisms $p_i$ are the projections of the limit, and the $s_i$ are the inclusions of the colimit, even when they are not projections or inclusions of sets. @fig:lim-cone draws a cone, a limit and the factorization for the cospan shape.

::: figure fig:lim-cone {fig=f6-lim-cone width=0.7}
A cone over a diagram of the shape $\bullet \to \bullet \leftarrow \bullet$ and its factorization. The diagram is $f \colon X \to Z \leftarrow Y \colon g$. A cone with apex $T$ has legs to $X$, $Y$ and $Z$, and the triangles commute. The leg to $Z$ is $f \circ t_X = g \circ t_Y$, so the drawing omits it for $T$ and draws $p_Z$ muted for $L$. Every cone factors through the limit $L$ by exactly one map, dashed. The program takes $X = \{0, 1, 2, 3\}$, $Y = \{0, 1, 2\}$, $Z = \{0, 1\}$, and $f$ and $g$ the remainders mod $2$. It computes $L$ as the compatible families $(x, y, z)$, finds $6$ of them, and checks that each of the $43$ cones with an apex of at most two elements factors through $L$ by exactly one map.
:::

The earlier sections are cases of @def:lim-limit. A cone over a discrete diagram $(X_i)$ is a family of morphisms $T \to X_i$, with no condition, so a limit is a product (@def:lim-product). A cone over the parallel pair is a pair $t_0 \colon T \to X$, $t_1 \colon T \to Y$ with $f \circ t_0 = t_1$ and $g \circ t_0 = t_1$. It is fixed by $t_0$, which must satisfy $f \circ t_0 = g \circ t_0$, so a limit is an equalizer (@def:lim-equalizer). In the same way a limit of a cospan is a pullback, and a limit of the empty diagram is a terminal object. The colimits of these shapes are the coproducts, the coequalizers, the pushouts and the initial objects.

::: theorem thm:lim-unique (Limits are unique)
Let $(L, p)$ and $(L', p')$ be limits of one diagram $D$. There is exactly one morphism $m \colon L' \to L$ with $p_i \circ m = p'_i$ for all $i$, and $m$ is an isomorphism. The same holds for two colimits.
:::

::: proof
The two limits are terminal objects of the category of cones over $D$. By @prop:lim-terminal-unique, there is exactly one morphism of cones $m \colon (L', p') \to (L, p)$, and it is an isomorphism of cones. Its inverse is a morphism of cones, so it is an isomorphism of $\mathcal{C}$. The case of colimits is the dual statement.
:::

::: lean thm:lim-unique
:::

The theorem does not say that two limits are equal, and it does not say that $L$ and $L'$ have only one isomorphism between them. It says that one isomorphism respects the projections, and only one. For a product $X \times X$ of a set $X$ with two or more elements, the swap of the two coordinates is an isomorphism of $X \times X$ that does not respect the projections.

## Limits as representations

Chapter 4 gave a second proof of uniqueness for all universal properties, by representations. Limits are an example. For an object $T$, let $\operatorname{Cone}(T, D)$ be the set of the cones over $D$ with apex $T$. A morphism $h \colon T' \to T$ sends a cone $(T, t)$ to the cone $(T', t \circ h)$, with legs $t_i \circ h$. This makes $\operatorname{Cone}(-, D)$ a presheaf on $\mathcal{C}$, when $\mathcal{C}$ is locally small.

::: proposition prop:lim-representation (A limit represents the cones)
Let $\mathcal{C}$ be a locally small category, and let $D \colon J \to \mathcal{C}$ be a diagram. A cone $(L, p)$ is a limit of $D$ exactly when it is a universal element of the presheaf $\operatorname{Cone}(-, D)$. Then the maps $u \mapsto p \circ u$ form a natural isomorphism $\operatorname{Hom}(-, L) \cong \operatorname{Cone}(-, D)$.
:::

::: proof
A universal element of $\operatorname{Cone}(-, D)$ is an object $L$ and an element $p \in \operatorname{Cone}(L, D)$ such that each element $t \in \operatorname{Cone}(T, D)$ is $\operatorname{Cone}(u, D)(p) = p \circ u$ for exactly one $u \colon T \to L$ (@def:yon-universal-element). This is the condition of @def:lim-limit. By @prop:yon-universal, a universal element gives the natural isomorphism $u \mapsto p \circ u$.
:::

::: lean prop:lim-representation
:::

With this proposition, @thm:lim-unique is a case of @thm:yon-unique. The proposition also says that $\operatorname{Hom}(T, \lim D)$ is the set of the cones with apex $T$. In this sense the limit is the object of all cones.

## Limits of sets

In $\mathsf{Set}$, a cone with apex $\{\ast\}$ is a family of elements $x_i = t_i(\ast) \in D(i)$, one for each object, with $D(u)(x_i) = x_j$ for each $u \colon i \to j$. Call such a family compatible. By @prop:lim-representation, these families must be the elements of the limit.

::: proposition prop:lim-set (Limits and colimits of sets)
Let $D \colon J \to \mathsf{Set}$ be a diagram, with $J$ small.

1. The set $L$ of the compatible families $(x_i) \in \prod_i D(i)$, with the projections $p_i(x) = x_i$, is a limit of $D$.
2. Let $\sim$ be the equivalence relation on the disjoint union $\coprod_i D(i)$ generated by $(i, x) \sim (j, D(u)(x))$ for each $u \colon i \to j$ and $x \in D(i)$. The quotient $\coprod_i D(i) / {\sim}$, with $s_i(x) = [(i, x)]$, is a colimit of $D$.
:::

::: proof
1. Each $p_i$ is a map, and $D(u) \circ p_i = p_j$ is the condition of compatibility, so $(L, p)$ is a cone. Let $(T, t)$ be a cone. For $\tau \in T$, the family $(t_i(\tau))_i$ is compatible, since $D(u)(t_i(\tau)) = t_j(\tau)$. So $m(\tau) = (t_i(\tau))_i$ is a map $T \to L$ with $p_i \circ m = t_i$. It is the only one, since these equations fix each coordinate of $m(\tau)$.
2. The maps $s_i$ form a cocone, since $(i, x) \sim (j, D(u)(x))$. Let $(T, t)$ be a cocone. The relation $t_i(x) = t_j(y)$ on pairs $(i, x)$ and $(j, y)$ is an equivalence relation, and it contains the generating pairs, since $t_j(D(u)(x)) = t_i(x)$. So $v([(i, x)]) = t_i(x)$ is well defined, with $v \circ s_i = t_i$. It is the only such map, since every class is some $s_i(x)$.
:::

::: lean prop:lim-set
:::

For a cospan this gives the fibre product of @ex:lim-pullbacks, and for a parallel pair it gives the equalizer and the coequalizer of @ex:lim-equalizers and @ex:lim-coequalizers.

## Computing limits of finite sets

The package `finlim` stores a diagram of finite sets as a functor from a finite category of the package `fincat` of Chapter 1. The set at the object $i$ is $\{0, \dots, n_i - 1\}$, and each morphism has the table of its map. The function `Limit` lists the compatible families by a search. It fixes the entries one object at a time, in the order $0, 1, 2, \dots$, and drops a partial family as soon as one morphism between fixed objects fails.

::: algorithm alg:lim-finset (Limit of a finite diagram of finite sets)
1. to fill the entry at the object $k$, with $x_0, \dots, x_{k-1}$ fixed and compatible
2. | if all entries are fixed, keep the family and return
3. | for each $v$ in $D(k)$
4. | | set $x_k = v$
5. | | if each morphism $u \colon i \to j$ with $i, j \le k$ and $k \in \{i, j\}$ has $D(u)(x_i) = x_j$
6. | | | fill the entry at $k + 1$
:::

::: lean alg:lim-finset
:::

```go file=examples/F6/finlim/finlim.go region=limit
var fill func(k int)
fill = func(k int) { // the entries x_0, ..., x_{k-1} are fixed and compatible
    if k == C.Objects {
        out = append(out, append([]int{}, x...))
        return
    }
    for v := 0; v < d.Size[k]; v++ {
        x[k] = v
        ok := true
        for f := range C.Src { // test each morphism between fixed objects
            i, j := C.Src[f], C.Tgt[f]
            if i <= k && j <= k && (i == k || j == k) && d.Map[f][x[i]] != x[j] {
                ok = false
                break
            }
        }
        if ok {
            fill(k + 1)
        }
    }
}
fill(0)
```

Each morphism is tested once, when the later of its two ends gets its entry. So the search keeps exactly the compatible families of @prop:lim-set. The function `Colimit` computes the colimit of @prop:lim-set by union-find, as `Coequalizer` does in @sec:lim-equalizers.

The search uses @prop:lim-set, so its answer still needs a check against @def:lim-limit. The function `IsLimitCone` takes a cone $(L, p)$ and a size $t$. It lists every cone with the apex $\{0, \dots, t - 1\}$, and every map from this apex to $L$, and counts the factorizations of each cone.

::: algorithm alg:lim-check (Check the property of a limit cone)
1. for each cone $q$ over $D$ with the apex $\{0, \dots, t - 1\}$
2. | count the maps $u$ from the apex to $L$ with $p_i \circ u = q_i$ for each object $i$
3. | if the count is not $1$, report that $(L, p)$ is not a limit
:::

::: lean alg:lim-check
:::

```go file=examples/F6/finlim/finlim.go region=check
for _, q := range d.Cones(t) {
    found := 0
    for _, u := range us { // count the maps u with p_i ∘ u = q_i for each i
        ok := true
        for i := range q {
            for a := range u {
                if p[i][u[a]] != q[i][a] {
                    ok = false
                }
            }
        }
        if ok {
            found++
        }
    }
    if found != 1 {
        return false, fmt.Sprintf("a cone factors in %d ways", found)
    }
}
```

The check is exhaustive and slow: for a limit of size $n$ there are $n^t$ maps $u$. It is a test of the definition, not of the formula. The test `TestProductOfTwoAndThree` computes the product of sets of sizes $2$ and $3$, and `IsLimitCone` accepts it for each apex size up to $3$. It rejects a cone with $5$ elements that misses a pair, and a cone with $6$ elements that repeats the pair $(1, 1)$. The test `TestPullback` finds $6$ families for the cospan $\{0, 1\} \to \{\ast\} \leftarrow \{0, 1, 2\}$, a product over a point, and checks the parity fibre product of @fig:lim-pullback for apex sizes up to $2$.

## Towers and chains

Limits of towers build new objects from old ones. Fix a prime $p$, and let $D(n) = \mathbb{Z}/p^n$ for $n \ge 1$, with the reduction maps $\mathbb{Z}/p^{n+1} \to \mathbb{Z}/p^n$. By @prop:lim-set, the limit in $\mathsf{Set}$ is the set of the sequences $(x_n)$ with $x_n \in \mathbb{Z}/p^n$ and $x_{n+1} \equiv x_n \pmod{p^n}$. @fig:lim-padic draws the first three sets of the tower for $p = 2$.

::: figure fig:lim-padic {fig=f6-lim-padic width=0.7}
The tower $\mathbb{Z}/8 \to \mathbb{Z}/4 \to \mathbb{Z}/2$ and a compatible family. Each residue has a line to its remainder in the next column. A compatible family picks one residue in each column, joined by lines. The accent family is $(7, 3, 1)$, the image of $-1$, whose binary digits are all $1$. The program checks that the tower has exactly $8$ compatible families, one for each residue mod $8$. For the tower up to $\mathbb{Z}/2^{10}$ it checks that the family of $-1$ is $(2^n - 1)_n$.
:::

The sequences can be added and multiplied term by term, since the reductions are ring homomorphisms. With these operations the limit is a ring, and @sec:lim-preservation shows that it is the limit in $\mathsf{Ring}$. A compatible sequence has base-$p$ digits $c_0, c_1, \dots$, with $x_n = c_0 + c_1 p + \dots + c_{n-1} p^{n-1}$ mod $p^n$. These are the digits of the [[p-adic-number|p-adic integers]] $\mathbb{Z}_p$ of N3 (@def:cmpl-p-adic-numbers), whose partial sums are the $x_n$. So the limit is a copy of $\mathbb{Z}_p$, built with no distance. The integer $-1$ gives the family $x_n = p^n - 1$, with all digits $p - 1$, as in @fig:lim-padic. The test `TestTwoAdic` computes the limit of the tower up to $\mathbb{Z}/64$: it has $64$ families, one for each element of $\mathbb{Z}/64$, and the family of $-1$ is $(2^n - 1)_n$.

A finite tower $D(N) \to \dots \to D(1)$ has the limit $D(N)$, its first term. The tower of all $n$ has a limit larger than each $D(n)$, and in fact uncountable, since each sequence of digits gives a family.

Colimits of chains are unions. Let $X_0 \subseteq X_1 \subseteq X_2 \subseteq \cdots$ be sets, with the inclusions as maps. By @prop:lim-set, the colimit is the disjoint union of the $X_n$, with each $x \in X_n$ identified with its copy in $X_{n+1}$. So it is the union $\bigcup_n X_n$, with the inclusions as the maps $s_n$. The test `TestChainColimit` computes the colimit of $\{0\} \subseteq \{0, 1\} \subseteq \{0, 1, 2\}$ and finds $3$ classes. @sec:lim-filtered studies these colimits in groups.

::: check chk:lim-general
1. What is a cone over a diagram of shape $\mathsf{2}$, with one morphism $f \colon X \to Y$? Show that $(X, 1_X, f)$ is a limit.
2. Find the limit in $\mathsf{Set}$ of the tower $\mathbb{Z}/9 \to \mathbb{Z}/3$, and the compatible family of the integer $5$ in the tower of all $\mathbb{Z}/3^n$.
3. Let $J$ have one object and the morphisms of a group $G$, so that a diagram $D \colon J \to \mathsf{Set}$ is an action of $G$ on a set $X$. Show that $\lim D$ is the set of the fixed points, and $\operatorname{colim} D$ is the set of the orbits.
:::
