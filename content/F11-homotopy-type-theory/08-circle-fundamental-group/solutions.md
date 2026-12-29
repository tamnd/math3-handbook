---
title: Solutions
---

## Check yourself

::: answer chk:scir-opening
1. One floor above the start: $2 - 2 + 1 = 1$.
2. Not always. One walk can stand still and the other can go one turn up and one turn down. Their shadows are different loops, but each deforms into the other. The chapter proves that in type theory two loops with the same floor are equal as paths.
3. The path $\mathrm{ua}(\mathrm{succ}) : \mathbb{Z} = \mathbb{Z}$, which univalence makes from the successor equivalence of @ex:eqvt-successor.
:::

::: answer chk:scir-homotopy-groups
1. The type $\pi_1(A, a)$ is $\lVert a = a \rVert_0$, and a $0$-truncation is a set by its constructor $\tau^0$ (@def:trnc-n), whatever $a = a$ is.
2. Only $\pi_1(A, a)$. For $k \ge 2$ the group $\pi_k(A, a)$ is trivial by part 1 of @prop:scir-vanishing with $n = 1$.
3. By @eq:scir-powers, $p^{\mathrm{neg}(1)} \equiv p^{\mathrm{neg}(0)} \bullet p^{-1} \equiv p^{-1} \bullet p^{-1}$. The groupoid law $(p \bullet q)^{-1} = q^{-1} \bullet p^{-1}$ of @exr:pths-inverse-concat, with $q \equiv p$, gives a path from $(p \bullet p)^{-1}$ to it.
:::

::: answer chk:scir-cover
1. It is $\mathbb{Z}$, by a judgement, since the recursion of the circle computes on $\mathrm{base}$ by a judgement.
2. $c(\mathrm{pos}(2)) \equiv (\kappa(\mathrm{zero}) \bullet \kappa(\mathrm{pos}(0))) \bullet \kappa(\mathrm{pos}(1))$, a path from $\iota(\mathrm{zero})$ to $\iota(\mathrm{pos}(2))$.
3. The swap family has the loop $\kappa(0_{\mathbf{2}}) \bullet \kappa(1_{\mathbf{2}})$ in its total space, since the swap returns to its start after two steps. The successor never returns to its start. So the total space of $\mathrm{code}$ is a line with no loop, and step 3 of the proof contracts it.
:::

::: answer chk:scir-encode
1. (E1) asks for $\mathrm{decode}(\mathrm{base}, \mathrm{zero}) = \mathrm{refl}$, and $\mathrm{loop}^{\mathrm{zero}} \equiv \mathrm{refl}$ by @eq:scir-powers. (E2) asks for a transport in $\mathrm{code}$ along $\mathrm{loop}^z$. That transport computes only up to the paths $\tau$ and $\tau'$, which come from univalence, so it needs @lem:scir-transport-powers.
2. Each $Q(x)$ is a proposition, since $\mathrm{code}(x)$ is a set. A family of propositions over $S^1$ has a section once it has an element at $\mathrm{base}$, by @lem:scir-prop-induction.
3. Both loops have the winding number $1$: $\mathrm{encode}$ sends the first to $\mathrm{pred}(\mathrm{succ}(\mathrm{zero}))$ followed by $\mathrm{succ}$, which is $\mathrm{pos}(0)$. Since $\mathrm{encode}(\mathrm{base}, -)$ is an equivalence, @thm:eqvt-ap-equivalence gives a path between the two loops. So they are equal.
:::

::: answer chk:scir-winding
1. The walk is $\mathrm{zero}$, $\mathrm{pos}(0)$, $\mathrm{zero}$, $\mathrm{neg}(0)$. So the winding number is $\mathrm{neg}(0)$, which is $-1$.
2. Part 3 gives $\mathrm{wind}(p) + \mathrm{wind}(p^{-1}) = \mathrm{wind}(p \bullet p^{-1}) = \mathrm{wind}(\mathrm{refl}) \equiv \mathrm{zero}$. So $\mathrm{wind}(p^{-1})$ is an inverse of $\mathrm{wind}(p)$ for the addition of @eq:scir-add, which is the negative.
3. No. The rule of the circle on $\mathrm{loop}$ is a path, and transport along $\mathrm{ua}(\mathrm{succ})$ is $\mathrm{succ}$ only up to the path of @lem:uafe-transport-ua. In cubical type theory both steps compute, as the section says.
:::

::: answer chk:scir-maps
1. The degree is $3 \cdot 2 = 6$. The map $m_2$ goes twice around, and $m_3$ turns each turn into three.
2. There is no family of paths $\prod_{x : S^1} (\mathrm{base} = x)$, by @pit:scir-conjugation. A path to each single $x$ exists only merely, and $\varphi_x$ must be a function with data.
3. Yes. The equivalence of @thm:scir-self-maps sends them to $(f(\mathrm{base}), \deg(f))$ and $(g(\mathrm{base}), \deg(g))$. These pairs are equal by @thm:pths-sigma-paths, with $\mathrm{refl}$ on the first component and the given path on the second. By @thm:eqvt-ap-equivalence we get a path $f = g$.
:::

::: answer chk:scir-bouquet
1. From the empty word: $b$, then $b a$, then $b$, then the empty word, then $a$. The reduced form is $a$.
2. In two places. The definition of $\sigma_x$ decides whether the last letter of $w$ is $\bar{x}$. The proof that $\mathrm{Red}(A)$ is a set uses the theorem of Hedberg, which needs decidable equality on words.
3. The empty word, the words $a^{+} \cdots a^{+}$ and the words $a^{-} \cdots a^{-}$. The word with $n + 1$ letters $a^{+}$ matches $\mathrm{pos}(n)$, the word with $n + 1$ letters $a^{-}$ matches $\mathrm{neg}(n)$, and the empty word matches $\mathrm{zero}$.
:::

::: answer chk:scir-classical
1. The real line with the map $x \mapsto (\cos 2\pi x, \sin 2\pi x)$, the helix of @fig:fgrp-helix. The total space of $\mathrm{code}$ plays the part of $\mathbb{R}$, and the fiber $\mathbb{Z}$ over $\mathrm{base}$ plays the part of the integers over $(1, 0)$.
2. It is a theorem about a space of points with a topology. The type $S^1$ is given by rules, and the theorem must hold in every model of the rules. No step of the topological proof applies to the paths of a type.
3. Part 2 of @thm:scir-bouquet: the bouquet $W_A$ would be a $1$-type for every set $A$, also without decidable equality.
:::

## Solutions

::: solution exr:scir-wind-example
By hand. The concatenation groups from the left, so part 3 of @prop:scir-winding, used twice, gives
$$ \mathrm{wind}(\mathrm{loop}^{3} \bullet \mathrm{loop}^{-5} \bullet \mathrm{loop}) = (\mathrm{pos}(2) + \mathrm{neg}(4)) + \mathrm{pos}(0), $$
with part 1 for each power. By @eq:scir-add, $\mathrm{pos}(2) + \mathrm{neg}(4)$ applies $\mathrm{pred}$ five times to $\mathrm{pos}(2)$: it passes $\mathrm{pos}(1)$, $\mathrm{pos}(0)$, $\mathrm{zero}$, $\mathrm{neg}(0)$ and ends at $\mathrm{neg}(1)$. Then $\mathrm{neg}(1) + \mathrm{pos}(0) \equiv \mathrm{succ}(\mathrm{neg}(1)) \equiv \mathrm{neg}(0)$, which is $-1$. Part 4 gives the same result as the walk $0, 1, 2, 3, 2, 1, 0, -1, -2, -1$ over nine letters.

By program. `Walk` lists the walk, and `Wind` takes its end. The test checks both:

```go file=examples/F11/winding/winding_test.go region=exone
func TestExerciseOne(t *testing.T) {
    word := []int{3, -5, 1} // loop^3 . loop^-5 . loop
    if got := Wind(word); got != -1 {
        t.Fatalf("Wind = %d, want -1", got)
    }
    want := []int{0, 1, 2, 3, 2, 1, 0, -1, -2, -1}
    if got := Walk(word); !reflect.DeepEqual(got, want) {
        t.Fatalf("Walk = %v, want %v", got, want)
    }
}
```
:::

::: solution exr:scir-product-groups
Part 1. The type $\lVert X \rVert_0 \times \lVert Y \rVert_0$ is a set by part 3 of @thm:ntyp-closure. Induction on $\lVert X \times Y \rVert_0$ gives $\alpha$ with $\alpha(\lvert (x, y) \rvert_0) \equiv (\lvert x \rvert_0, \lvert y \rvert_0)$. The type $\lVert Y \rVert_0 \to \lVert X \times Y \rVert_0$ is a set by part 4 of @thm:ntyp-closure. Induction into it on the first factor, and then on the second factor, gives $\beta$ with $\beta(\lvert x \rvert_0, \lvert y \rvert_0) \equiv \lvert (x, y) \rvert_0$. Both composites are homotopic to the identity by induction into paths, since the paths of a set are propositions. At the points both sides agree by a judgement. So $\alpha$ is an equivalence.

Part 2. The projections $\mathrm{pr}_1$ and $\mathrm{pr}_2$ of $A \times B$ are pointed maps, with $\mathrm{refl}$ at the point. For each $m$ let
$$ t_m : \Omega^m(A \times B, (a, b)) \to \Omega^m(A, a) \times \Omega^m(B, b) $$
have the components $\Omega^m(\mathrm{pr}_1)$ and $\Omega^m(\mathrm{pr}_2)$. We show by induction on $m$, for all pointed types, that $t_m$ is an equivalence. For $m = 0$ it is homotopic to the identity.

For the step, look at $t_1 : \Omega(A \times B) \to \Omega(A) \times \Omega(B)$. Up to the unit laws it is the map of @exr:pths-loop-product, so it is an equivalence. It sends $\mathrm{refl}$ to $(\mathrm{refl}, \mathrm{refl})$ by a judgement, and $\Omega(\mathrm{pr}_i) = \mathrm{pr}_i \circ t_1$ as pointed maps. The components of $t_{m+1}$ are $\Omega^m(\Omega(\mathrm{pr}_i)) = \Omega^m(\mathrm{pr}_i) \circ \Omega^m(t_1)$, by the proof of part 5 of @prop:scir-groups. So $t_{m+1}$ is $\Omega^m(t_1)$ followed by the map $t_m$ of the pointed types $\Omega(A)$ and $\Omega(B)$. For a pointed equivalence $(f, f_0)$ the map $\Omega(f)$ is an equivalence. Indeed $\mathrm{ap}_f$ is one by @thm:eqvt-ap-equivalence, and so are the concatenations with $f_0^{-1}$ and $f_0$. By induction $\Omega^m(t_1)$ is an equivalence, and $t_{m+1}$ is a composite of two equivalences.

Now put $m := k - 1$, $X := \Omega^m(A, a)$ and $Y := \Omega^m(B, b)$. Point $t_m$ by the pair of the base paths of its components. Then $\Omega^m(\mathrm{pr}_i) = \mathrm{pr}_i \circ t_m$ as pointed maps, so $\pi_1(\Omega^m(\mathrm{pr}_i)) = \pi_1(\mathrm{pr}_i) \circ \pi_1(t_m)$. The map $\pi_1(t_m)$ is an equivalence by part 3 of @lem:trnc-functor, since $\Omega(t_m)$ is one. The map $\pi_1(X \times Y) \to \pi_1(X) \times \pi_1(Y)$ with the components $\pi_1(\mathrm{pr}_1)$ and $\pi_1(\mathrm{pr}_2)$ is the truncation of $t_1$ for $X$ and $Y$, followed by the map $\alpha$ of part 1. So it is an equivalence too. Hence the maps $\pi_1(\Omega^m(\mathrm{pr}_1))$ and $\pi_1(\Omega^m(\mathrm{pr}_2))$ together give an equivalence, and both are homomorphisms. By part 5 of @prop:scir-groups, $\pi_k(\mathrm{pr}_1)$ and $\pi_k(\mathrm{pr}_2)$ give an isomorphism of groups $\pi_k(A \times B, (a, b)) \cong \pi_k(A, a) \times \pi_k(B, b)$.

Part 3. By @cor:scir-circle-groups, $\pi_1(S^1 \times S^1) \cong \mathbb{Z} \times \mathbb{Z}$, and $\pi_k(S^1 \times S^1)$ is trivial for $k \ge 2$. @cor:fgrp-torus of Volume G5 gives $\mathbb{Z}^2$ for the topological torus, which is also a product of two circles.
:::

::: solution exr:scir-set-groups
Let $A$ be a set. Then $a = a$ is a proposition with the element $\mathrm{refl}_a$, so $\Omega(A, a)$ has a contractible underlying type. Paths in a contractible type are contractible (@prop:ntyp-cumulative with $n = -2$). By @lem:scir-loop-shift and induction on $k$, the underlying type of $\Omega^k(A, a)$ is contractible for each $k \ge 1$. A contractible type is a set, so $\pi_k(A, a) \simeq \Omega^k(A, a)$ by @cor:trnc-of-ntype, and $\pi_k(A, a)$ is trivial.

For $\mathcal{U}_0$, the group $\pi_1(\mathcal{U}_0, \mathbf{2}) \equiv \lVert \mathbf{2} = \mathbf{2} \rVert_0$ has the elements $\lvert \mathrm{refl} \rvert_0$ and $\lvert \mathrm{ua}(\mathrm{exch}) \rvert_0$. If they were equal, @thm:trnc-paths at $n = -1$ would give an element of $\lVert \mathrm{refl} = \mathrm{ua}(\mathrm{exch}) \rVert$. @prop:uafe-universe-not-set gives $(\mathrm{refl} = \mathrm{ua}(\mathrm{exch})) \to \mathbf{0}$, and @cor:trnc-recursion extends it to the truncation. So the two elements differ. The first part fails because $\mathcal{U}_0$ is not a set, which is what @prop:uafe-universe-not-set says.
:::

::: solution exr:scir-degree-product
Part 1, the negative. For $z \equiv \mathrm{zero}$ both sides are $\mathrm{refl}$, since $\mathrm{refl}^{-1} \equiv \mathrm{refl}$. For $z \equiv \mathrm{pos}(n)$ we show $p^{\mathrm{neg}(n)} = (p^{\mathrm{pos}(n)})^{-1}$ by induction on $n$. The case $0$ is $p^{-1} \equiv p^{-1}$. For $n + 1$,
$$ \begin{aligned} p^{\mathrm{neg}(n+1)} &\equiv p^{\mathrm{neg}(n)} \bullet p^{-1} = (p^{\mathrm{pos}(n)})^{-1} \bullet p^{-1} = (p \bullet p^{\mathrm{pos}(n)})^{-1} \\ &= (p^{\mathrm{pos}(n)} \bullet p)^{-1} \equiv (p^{\mathrm{pos}(n+1)})^{-1} , \end{aligned} $$
by the hypothesis, the law $(q \bullet r)^{-1} = r^{-1} \bullet q^{-1}$ of @exr:pths-inverse-concat, and part 3 of @lem:scir-powers. For $z \equiv \mathrm{neg}(n)$ invert the case $\mathrm{pos}(n)$, and use $(q^{-1})^{-1} = q$.

Part 1, the power of a power. We use induction on $w$. The cases $\mathrm{zero}$ and $\mathrm{pos}(0)$ hold by computation. For $\mathrm{pos}(n+1)$, part 2 of @lem:scir-powers gives
$$ (p^z)^{\mathrm{pos}(n+1)} \equiv (p^z)^{\mathrm{pos}(n)} \bullet p^z = p^{z \cdot \mathrm{pos}(n)} \bullet p^z = p^{z \cdot \mathrm{pos}(n) + z} \equiv p^{z \cdot \mathrm{pos}(n+1)} . $$
For $\mathrm{neg}(0)$, $(p^z)^{\mathrm{neg}(0)} \equiv (p^z)^{-1} = p^{-z} \equiv p^{z \cdot \mathrm{neg}(0)}$ by the first claim. The case $\mathrm{neg}(n+1)$ is the case $\mathrm{pos}(n+1)$ with $(p^z)^{-1} = p^{-z}$ in place of $p^z$.

Part 2. Since $f(\mathrm{base}) \equiv \mathrm{base}$ and $\varphi_{\mathrm{base}} \equiv \mathrm{wind}$, we have $\deg(f) \equiv \mathrm{wind}(\mathrm{ap}_f(\mathrm{loop}))$, and the same for $g$ and $g \circ f$. Put $d := \deg(f)$ and $e := \deg(g)$. Part 1 of @prop:scir-winding gives $\mathrm{ap}_f(\mathrm{loop}) = \mathrm{loop}^d$ and $\mathrm{ap}_g(\mathrm{loop}) = \mathrm{loop}^e$. Then
$$ \mathrm{ap}_{g \circ f}(\mathrm{loop}) = \mathrm{ap}_g(\mathrm{loop}^d) = \mathrm{ap}_g(\mathrm{loop})^d = (\mathrm{loop}^e)^d = \mathrm{loop}^{e \cdot d} , $$
by part 3 of @prop:pths-ap-laws, part 4 of @lem:scir-powers and part 1. Apply $\mathrm{wind}$ and part 1 of @prop:scir-winding: $\deg(g \circ f) = e \cdot d$.

Part 3. Both maps fix $\mathrm{base}$ by a judgement. By @ex:scir-degrees and part 2, $\deg(m_3 \circ m_2) = \mathrm{pos}(2) \cdot \mathrm{pos}(1) \equiv \mathrm{pos}(2) + \mathrm{pos}(2)$, which computes to $\mathrm{pos}(5)$, the integer $6$.
:::

::: solution exr:scir-double-circle
Let $D(Y) := \sum_{n : Y} \sum_{s : Y} (n = s) \times (n = s)$ and $D(h)(n, s, p, q) := (h(n), h(s), \mathrm{ap}_h(p), \mathrm{ap}_h(q))$.

The maps out of $\Sigma \mathbf{2}$. Part 2 of @prop:hits-suspension-maps gives $(\Sigma \mathbf{2} \to Y) \simeq \sum_{n} \sum_{s} (\mathbf{2} \to (n = s))$. The map $k \mapsto (k(0_{\mathbf{2}}), k(1_{\mathbf{2}}))$ is an equivalence $(\mathbf{2} \to C) \simeq C \times C$, with inverse by the induction of $\mathbf{2}$ and homotopies by function extensionality. This gives $\alpha'_Y$, which sends $t$ to $(t(\mathrm{N}), t(\mathrm{S}), \mathrm{ap}_t(\mathrm{merid}(0_{\mathbf{2}})), \mathrm{ap}_t(\mathrm{merid}(1_{\mathbf{2}})))$.

The maps out of the coequalizer. By @prop:hits-coequalizer-universal, a map out is $h : \mathbf{2} \to Y$ with paths $h(e) = h(\mathrm{exch}(e))$ for each $e$. As above, this is two points $y_0, y_1$ with $p : y_0 = y_1$ and $q : y_1 = y_0$. The map $(y_0, y_1, p, q) \mapsto (y_0, y_1, p, q^{-1})$ is an equivalence onto $D(Y)$. The composite is $\alpha_Y$, and it sends $t$ to $(t(\iota 0_{\mathbf{2}}), t(\iota 1_{\mathbf{2}}), \mathrm{ap}_t(\kappa 0_{\mathbf{2}}), \mathrm{ap}_t(\kappa 1_{\mathbf{2}})^{-1})$.

Naturality. For $h : Y \to Z$, part 3 of @prop:pths-ap-laws gives $\mathrm{ap}_{h \circ t} = \mathrm{ap}_h \circ \mathrm{ap}_t$, and part 2 moves $\mathrm{ap}_h$ past the inverse. So both families satisfy the condition of @cor:hits-yoneda-data, which gives $\mathrm{coeq}(\mathrm{id}_{\mathbf{2}}, \mathrm{exch}) \simeq \Sigma \mathbf{2}$. Last, $\Sigma \mathbf{2} \simeq S^1$ by @thm:hits-circle-suspension.
:::

::: solution exr:scir-cyclic
Write the elements of $\mathrm{Fin}(n)$ by their names $0, \dots, n - 1$, so $c(k)$ has the name $k + 1$ for $k < n - 1$, and $c(n - 1) = 0$. By @cor:hits-flattening-circle the total space is $\mathrm{coeq}(\mathrm{id}, c)$. We compare maps out with @cor:hits-yoneda-data and $D(Y) := \sum_{y : Y} (y = y)$, with $D(h)(y, l) := (h(y), \mathrm{ap}_h(l))$. Part 2 of @thm:hits-circle-universal gives $\alpha'_Y : (S^1 \to Y) \simeq D(Y)$.

We use @prop:hits-coequalizer-universal, and parts 2 and 3 of @prop:uafe-universal along the recursion $\mathrm{Fin}(n+1) \equiv \mathrm{Fin}(n) + \mathbf{1}$. So a map out of $\mathrm{coeq}(\mathrm{id}, c)$ is a list of points with paths
$$ y_0, \dots, y_{n-1} : Y, \qquad p_k : y_k = y_{k+1} \ (k < n - 1), \qquad p_{n-1} : y_{n-1} = y_0 . $$
Let $E(Y)$ be the type of these lists, and let $\chi_Y : (\mathrm{coeq}(\mathrm{id}, c) \to Y) \simeq E(Y)$ be the equivalence described above. For $h : Y \to Z$ let $E(h)$ apply $h$ to the points and $\mathrm{ap}_h$ to the paths. Then $\chi_Z(h \circ t) = E(h)(\chi_Y(t))$ by part 3 of @prop:pths-ap-laws.

Define $\rho_Y : D(Y) \to E(Y)$ by $\rho_Y(y, l) := (y, \dots, y;\ \mathrm{refl}, \dots, \mathrm{refl}, l)$. Fix $y_0$. The tuples $(y_1, p_0, \dots, y_{n-1}, p_{n-2})$ form a contractible type. Its center has all points $y_0$ and all paths $\mathrm{refl}$. This follows by $n - 1$ uses of @prop:eqvt-singleton and part 1 of @lem:hits-contract-base. The same part 1, with this center, puts the loop $l : y_0 = y_0$ in the place of $p_{n-1}$. So $\rho_Y$ is an equivalence over each $y_0$, and it is an equivalence by @thm:eqvt-total.

The map $\rho$ is natural: $E(h)(\rho_Y(y, l)) = \rho_Z(D(h)(y, l))$, since $\mathrm{ap}_h(\mathrm{refl}) \equiv \mathrm{refl}$. Put $\alpha_Y := \rho_Y^{-1} \circ \chi_Y$. Then
$$ \begin{aligned} \rho_Z(\alpha_Z(h \circ t)) &= \chi_Z(h \circ t) = E(h)(\chi_Y(t)) \\ &= E(h)(\rho_Y(\alpha_Y(t))) = \rho_Z(D(h)(\alpha_Y(t))) . \end{aligned} $$
Since $\rho_Z$ is an equivalence, $\alpha_Z(h \circ t) = D(h)(\alpha_Y(t))$. The map $\alpha'$ is natural by part 3 of @prop:pths-ap-laws. So @cor:hits-yoneda-data shows that the total space is equivalent to $S^1$.

For $n = 4$ the total space is a square: four points, joined in a cycle by $\kappa(0), \dots, \kappa(3)$. If $c$ has two cycles, the type $\mathrm{Fin}(n)$ splits into two parts that $c$ preserves. Then the total space is the sum of two circles, one for each cycle, as in @ex:hits-two-cycles. The function `Components` of the program counts these parts.
:::

::: solution exr:scir-auto
Let $F : S^1 \times \mathbb{Z} \to (S^1 \to S^1)$ be the inverse of the equivalence of @thm:scir-self-maps. Then
$$ (S^1 \simeq S^1) \equiv \sum_{f} \mathrm{isEquiv}(f) \simeq \sum_{(x, d) : S^1 \times \mathbb{Z}} \mathrm{isEquiv}(F(x, d)) . $$
Each $\mathrm{isEquiv}(F(x, d))$ is a proposition by @thm:uafe-equivalence-property.

Step 1: the point does not matter. Fix $d$. The type of pairs of implications between $\mathrm{isEquiv}(F(x, d))$ and $\mathrm{isEquiv}(F(\mathrm{base}, d))$ is a proposition for each $x$, by parts 3 and 4 of @thm:ntyp-closure. For $x \equiv \mathrm{base}$ it has the pair of identity maps. So @lem:scir-prop-induction gives the implications for each $x$. Two propositions that imply each other are equivalent.

Step 2: the maps $m_d$. By @ex:scir-degrees, $m_d$ goes to $(\mathrm{base}, d)$, so $F(\mathrm{base}, d) = m_d$. Suppose $m_d$ is an equivalence. Since $m_d(\mathrm{base}) \equiv \mathrm{base}$, @thm:eqvt-ap-equivalence makes $\mathrm{ap}_{m_d}$ an equivalence on $\mathrm{base} = \mathrm{base}$. So $\mathrm{ap}_{m_d}(u) = \mathrm{loop}$ for some $u$, and $u = \mathrm{loop}^z$ with $z := \mathrm{wind}(u)$. As in @exr:scir-degree-product, $\mathrm{ap}_{m_d}(\mathrm{loop}^z) = (\mathrm{loop}^d)^z = \mathrm{loop}^{d \cdot z}$. Apply $\mathrm{wind}$: $d \cdot z = 1$, so $d = 1$ or $d = -1$. Conversely, $m_1 = \mathrm{id}$, since both go to $(\mathrm{base}, 1)$ by @ex:scir-degrees. The map $m_{-1} \circ m_{-1}$ fixes $\mathrm{base}$ and has degree $(-1) \cdot (-1) = 1$ by @exr:scir-degree-product, so it is equal to $\mathrm{id}$ as in @chk:scir-maps. So $m_{-1}$ is its own inverse.

Step 3. The type $(d = 1) + (d = -1)$ is a proposition, since $\mathbb{Z}$ is a set and $1 \ne -1$. By steps 1 and 2 it is equivalent to $\mathrm{isEquiv}(F(x, d))$ for each $x$. So
$$ (S^1 \simeq S^1) \simeq S^1 \times \sum_{d : \mathbb{Z}} \bigl((d = 1) + (d = -1)\bigr) \simeq S^1 \times (\mathbf{1} + \mathbf{1}) \simeq S^1 + S^1 , $$
since the Σ-type splits into two singleton types, each contractible by @prop:eqvt-singleton. The two copies of $S^1$ are the rotations and the reflections.
:::

::: solution exr:scir-pi-loops
Let $P(x) := (x = x)$. Part 1 of @thm:hits-circle-universal gives $\prod_{x} P(x) \simeq \sum_{u : \mathrm{base} = \mathrm{base}} (u =^P_{\mathrm{loop}} u)$. The type $u =^P_{\mathrm{loop}} u$ is $\mathrm{transport}^P(\mathrm{loop}, u) = u$. In the proof of @lem:scir-loops-everywhere we built a path $c_u : \mathrm{transport}^P(\mathrm{loop}, u) = u$ from part 4 of @thm:pths-transport-paths and part 3 of @lem:scir-powers. Concatenation with $c_u^{-1}$ is an equivalence from this type to $u = u$. The type $\mathrm{base} = \mathrm{base}$ is a set by @cor:scir-circle-groups, so $u = u$ is a proposition with the element $\mathrm{refl}$, and it is contractible. By @prop:eqvt-fibre-projection and part 2 of @thm:eqvt-contractible-fibres, the first projection of a Σ-type with contractible fibers is an equivalence. So
$$ \prod_{x : S^1} (x = x) \simeq (\mathrm{base} = \mathrm{base}) \simeq \mathbb{Z} . $$
The section that matches $1$ has the value $\mathrm{loop}$ at $\mathrm{base}$. At each point $x$ it is the loop $\varphi_x^{-1}(1)$, which goes once around from $x$. Indeed each type $x = x$ is a set, so by @lem:scir-prop-induction it is enough to compare the values at $\mathrm{base}$. There both are $\mathrm{loop}$.
:::

::: solution exr:scir-sphere-maps
Part 2 of @thm:hits-suspension-loops with $n = 2$ gives $(S^2 \to_\bullet (S^1, \mathrm{base})) \simeq \Omega^2(S^1, \mathrm{base})$. The underlying type of $\Omega^2(S^1, \mathrm{base})$ is $\mathrm{refl}_{\mathrm{base}} = \mathrm{refl}_{\mathrm{base}}$, a path type in the set $\mathrm{base} = \mathrm{base}$. So it is a proposition with the element $\mathrm{refl}$, and it is contractible. A type equivalent to a contractible type is contractible, by part 2 of @thm:ntyp-closure. This computes $\pi_2(S^1, \mathrm{base})$ as trivial, as in part 3 of @cor:scir-circle-groups. It says more: the type of pointed maps itself is contractible, not only its set of components.
:::

::: solution exr:scir-not-retract
Part 1. If $A$ is contractible, then $S^1$ is a retract of a contractible type, so it is contractible by @prop:eqvt-retract-contractible. Then any two paths in $S^1$ with the same endpoints are equal, so $\mathrm{loop} = \mathrm{refl}$, against @prop:hits-loop-nontrivial.

Part 2. If $A$ is a set, then $S^1$ is a set by part 1 of @thm:ntyp-closure with $n = 0$. Again $\mathrm{loop} = \mathrm{refl}$, against @prop:hits-loop-nontrivial.

Part 3. Take $s(x) := (x, \mathrm{base})$ and $r := \mathrm{pr}_1$. Then $r \circ s \equiv \mathrm{id}$. This agrees with parts 1 and 2, by which $S^1 \times S^1$ is neither contractible nor a set. Indeed it has the loop $(\mathrm{loop}, \mathrm{refl})$, which is not $\mathrm{refl}$.
:::

::: solution exr:scir-figure-eight
By hand. Let $G : W_{\mathbf{2}} \to \mathcal{U}_0$ be the family from part 1 of @lem:scir-coeq-rules with $h(\star) := \mathrm{Fin}(3)$, $w(a) := \mathrm{ua}(t_a)$ and $w(b) := \mathrm{ua}(t_b)$. As for $\tau_x$ in @sec:scir-bouquet, transport along $\ell_a$ is $t_a$ and along $\ell_b$ is $t_b$, up to paths. By part 1 of @prop:pths-transport-laws,
$$ \begin{aligned} \mathrm{transport}^G(\ell_a \bullet \ell_b, 0) &= t_b(t_a(0)) = t_b(1) = 2, \\ \mathrm{transport}^G(\ell_b \bullet \ell_a, 0) &= t_a(t_b(0)) = t_a(0) = 1 . \end{aligned} $$
A path $\ell_a \bullet \ell_b = \ell_b \bullet \ell_a$ would give a path between the two transports, by $\mathrm{ap}$ of $q \mapsto \mathrm{transport}^G(q, 0)$, and so a path $2 = 1$ in $\mathrm{Fin}(3)$. The elements $1 \equiv \mathrm{inl}(\mathrm{inr}(\star))$ and $2 \equiv \mathrm{inr}(\star)$ differ by @thm:pths-coproduct. So the two loops differ. The proof uses univalence for $\mathcal{U}_0$ and no decidable equality.

By program. `Transport` acts by permutations from left to right:

```go file=examples/F11/winding/winding_test.go region=transpositions
func TestTranspositionsDoNotCommute(t *testing.T) {
    perms := [][]int{{1, 0, 2}, {0, 2, 1}} // the transpositions (0 1) and (1 2) of Fin 3
    a, b := Letter{0, false}, Letter{1, false}
    ab := Transport(perms, []Letter{a, b}, 0)
    ba := Transport(perms, []Letter{b, a}, 0)
    if ab != 2 || ba != 1 {
        t.Fatalf("0 goes to %d along ab and to %d along ba, want 2 and 1", ab, ba)
    }
    if Components(perms, 3) != 1 {
        t.Fatalf("the total space should be connected")
    }
}
```
:::

::: solution exr:scir-count-reduced
By hand. The first letter is one of the $4$ letters. Each later letter can be any letter except the partner of the letter before it, so it has $3$ choices. This gives $4 \cdot 3^{n-1}$ words. For a type $A$ with $k$ elements there are $2k$ letters, and the same count gives $2k (2k - 1)^{n-1}$ reduced words of length $n \ge 1$. For $k = 1$ this is $2$: the powers $a^{n}$ and $a^{-n}$.

By program. `CountReduced` lists the reduced words, and `Reduce` applies the maps $\sigma_x$ of @sec:scir-bouquet in turn:

```go file=examples/F11/winding/winding_test.go region=reduced
func TestReduceExample(t *testing.T) {
    a, b := Letter{0, false}, Letter{1, false}
    word := []Letter{a, b, b.Partner(), a.Partner(), b} // a b b^-1 a^-1 b
    got, steps := Reduce(word)
    if !reflect.DeepEqual(got, []Letter{b}) {
        t.Fatalf("Reduce = %v, want [b]", got)
    }
    lengths := []int{}
    for _, s := range steps {
        lengths = append(lengths, len(s))
    }
    if !reflect.DeepEqual(lengths, []int{0, 1, 2, 1, 0, 1}) {
        t.Fatalf("step lengths %v", lengths)
    }
}

func TestCountReduced(t *testing.T) {
    want := []int{1, 4, 12, 36, 108}
    for n, w := range want {
        if got := CountReduced(2, n); got != w {
            t.Fatalf("length %d: %d reduced words, want %d", n, got, w)
        }
    }
    if got := CountReduced(1, 5); got != 2 {
        t.Fatalf("one loop, length 5: %d, want 2", got)
    }
}
```
:::

::: solution exr:scir-bouquet-suspension
Part 1. Let $D(Y) := \sum_{y : Y} (A \to (y = y))$, with $D(h)(y, l) := (h(y), \mathrm{ap}_h \circ l)$. By @prop:hits-coequalizer-universal and part 2 of @prop:uafe-universal, $(W_A \to Y) \simeq D(Y)$, by $t \mapsto (t(\mathrm{pt}), \lambda a.\, \mathrm{ap}_t(\ell_a))$. For the suspension, part 2 of @prop:hits-suspension-maps and parts 2 and 3 of @prop:uafe-universal give
$$ (\Sigma(A + \mathbf{1}) \to Y) \simeq \sum_{n : Y} \ \sum_{(s, q) : \sum_{s : Y} n = s} \bigl(A \to (n = s)\bigr) . $$
The pair $(s, q)$ lies in a singleton type, so @prop:eqvt-singleton contracts it to $(n, \mathrm{refl})$, and we get $D(Y)$. This composite sends $t$ to $(t(\mathrm{N}), \lambda a.\, \mathrm{ap}_t(\mathrm{merid}(\mathrm{inl}\, a)) \bullet \mathrm{ap}_t(\mathrm{merid}(\mathrm{inr}\, \star))^{-1})$, up to a path. Both families commute with $D(h)$ by the laws of @prop:pths-ap-laws, so @cor:hits-yoneda-data gives an equivalence $s : W_A \simeq \Sigma(A + \mathbf{1})$.

The proof of @lem:hits-yoneda takes for $s$ the map that corresponds to $\mathrm{id}_{\Sigma(A + \mathbf{1})}$. Its data is the data of the identity, whose first component is $\mathrm{N}$. The first component of the data of $s$ is $s(\mathrm{pt})$, so there is a path $s(\mathrm{pt}) = \mathrm{N}$.

Part 2. By the definition of $\mathrm{Fin}$, $\Sigma \mathrm{Fin}(n+1) \equiv \Sigma(\mathrm{Fin}(n) + \mathbf{1})$. Part 1 and conjugation with the path $s(\mathrm{pt}) = \mathrm{N}$ give $\Omega(W_{\mathrm{Fin}(n)}, \mathrm{pt}) \simeq \Omega(\Sigma \mathrm{Fin}(n+1), \mathrm{N})$. The type $\mathrm{Fin}(n)$ has decidable equality by @lem:ntyp-decidable-closure, so @thm:scir-bouquet applies.

Part 3. For $n = 1$ we get $\Omega(\Sigma \mathbf{2}, \mathrm{N}) \simeq \mathrm{Red}(\mathbf{1}) \simeq \mathbb{Z}$. With @thm:hits-circle-suspension this is @thm:scir-loops.
:::

::: solution exr:scir-random-words
Each letter becomes $7$ edges on the unit circle. Each edge turns by $2\pi/7$ around $0$, counterclockwise for $\mathrm{loop}$ and clockwise for $\mathrm{loop}^{-1}$. This angle is less than $\pi$, so the angle that `TurningNumber` takes in $(-\pi, \pi]$ is exactly $\pm 2\pi/7$. So each letter adds $\pm 1$ to the turning number, and the total is the end of the walk of part 4 of @prop:scir-winding. The same idea computes the degree of a polygon loop in @sec:fgrp-circle of Volume G5.

```go file=examples/F11/winding/winding_test.go region=random
func TestRandomWordsAgainstAngles(t *testing.T) {
    r := rand.New(rand.NewPCG(8, 2026))
    for i := 0; i < 200; i++ {
        word := make([]int, 1+r.IntN(12))
        for j := range word {
            e := 1 + r.IntN(4)
            if r.IntN(2) == 0 {
                e = -e
            }
            word[j] = e
        }
        turn := TurningNumber(Polygon(word, 7))
        if math.Abs(turn-float64(Wind(word))) > 1e-9 {
            t.Fatalf("word %v: angle sum %v, winding number %d", word, turn, Wind(word))
        }
    }
}
```

The test uses a fixed seed, so it draws the same $200$ words in each run. The words have up to $12$ powers, each of exponent at most $4$ in absolute value.
:::

::: solution exr:scir-total-contractible
Write $T(X, e)$ for the total space of $P_{(X, e)}$.

If merely. The type $\mathrm{isContr}(T(X, e))$ is a proposition by part 5 of @thm:ntyp-closure. So by @cor:trnc-recursion we may assume a path $q : (X, e) = (\mathbb{Z}, \mathrm{succ})$. Transport along $q^{-1}$ in the family $(Y, f) \mapsto \mathrm{isContr}(T(Y, f))$ moves @prop:scir-cover-contractible to $(X, e)$, since $\mathrm{code} \equiv P_{(\mathbb{Z}, \mathrm{succ})}$.

Only if. Let $T(X, e)$ be contractible with the center $(x_0, u_0)$. The goal is a proposition, and there merely is a path $r : x_0 = \mathrm{base}$, by @ex:trnc-circle-truncations and @thm:trnc-paths. So we may use $r$. Put $u := \mathrm{transport}(r, u_0) : X$. By @thm:eqvt-fundamental-identity, the map $p \mapsto \mathrm{transport}^{P}(p, u)$ is an equivalence $(\mathrm{base} = \mathrm{base}) \simeq X$. With @thm:scir-loops we get $G : \mathbb{Z} \simeq X$, $G(z) := \mathrm{transport}^P(\mathrm{loop}^z, u)$. By part 1 of @lem:scir-powers and part 1 of @prop:pths-transport-laws,
$$ G(\mathrm{succ}(z)) = \mathrm{transport}^P(\mathrm{loop}, G(z)) = e(G(z)) , $$
where the second path is the computation of $P_{(X, e)}$ along $\mathrm{loop}$, as for $\tau$ in @eq:scir-tau. By @thm:pths-sigma-paths, a path $(\mathbb{Z}, \mathrm{succ}) = (X, e)$ is a path $\mathrm{ua}(G)$ with a path from the transport of $\mathrm{succ}$ to $e$. By @lem:uafe-transport-ua and @prop:pths-transport-functions the transport has the underlying map $G \circ \mathrm{succ} \circ G^{-1}$. The paths above give $G \circ \mathrm{succ} \circ G^{-1} \sim e$. Function extensionality and @thm:uafe-equivalence-property turn this into a path of equivalences.

Why "merely". Let $C$ be the type of pairs $(X, e)$ with a contractible total space, and let $c_0$ be the pair $(\mathbb{Z}, \mathrm{succ})$. Suppose $k$ gives a path $(X, e) = (\mathbb{Z}, \mathrm{succ})$ for each element of $C$. Contractibility is a proposition, so $k$ lifts to paths in $C$, and $C$ is contractible with the center $c_0$. Then its loop type at $c_0$ is contractible. By the same remark it is equivalent to the loop type of $(\mathbb{Z}, \mathrm{succ})$ in $\sum_{Y} (Y \simeq Y)$. But the construction above with $G := \mathrm{succ}$ gives a loop there with the first component $\mathrm{ua}(\mathrm{succ})$. If it were $\mathrm{refl}$, transport along $\mathrm{ua}(\mathrm{succ})$ would be the identity, so $\mathrm{pos}(0) = \mathrm{zero}$. The map $\mathbb{Z} \to \mathbf{2}$ that sends $\mathrm{zero}$ to $0_{\mathbf{2}}$ and all other integers to $1_{\mathbf{2}}$ turns this into $1_{\mathbf{2}} = 0_{\mathbf{2}}$, against @prop:mltt-true-false. So the loop type is not contractible, and no such $k$ exists. The choice of $u$ in the proof is the reason. The pair $(X, e)$ has many paths to $(\mathbb{Z}, \mathrm{succ})$, one for each $u$, and none is better than the others.
:::

::: solution exr:scir-free-hom
Part 1. First, $\mathrm{red}(u v) = \sigma_v(\mathrm{red}(u))$ for all words $u$ and $v$, by induction on $v$, since $\mathrm{red}(u v x) \equiv \sigma_x(\mathrm{red}(u v))$. For a reduced word $u$ this says $\mathrm{red}(u v) = \sigma_v(u)$.

We prove $\sigma_{\mathrm{red}(v)}(u) = \sigma_v(u)$ by induction on $v$. For $\varnothing$ both sides are $u$. For $v x$ put $w := \mathrm{red}(v)$, so $\mathrm{red}(v x) \equiv \sigma_x(w)$. If $w \equiv w' \bar{x}$, then $\sigma_x(w) = w'$, and
$$ \sigma_x(\sigma_w(u)) \equiv \sigma_x(\sigma_{\bar{x}}(\sigma_{w'}(u))) = \sigma_{w'}(u) , $$
since $\sigma_x$ and $\sigma_{\bar{x}}$ are inverse to each other. Otherwise $\sigma_x(w) = w x$, and $\sigma_{w x}(u) \equiv \sigma_x(\sigma_w(u))$. So in both cases $\sigma_{\mathrm{red}(v x)}(u) = \sigma_x(\sigma_w(u))$. By the hypothesis this is $\sigma_x(\sigma_v(u)) \equiv \sigma_{v x}(u)$.

Now let $u$, $v$ and $w$ be reduced. Then $(u \cdot v) \cdot w = \sigma_w(\sigma_v(u))$. On the other side,
$$ u \cdot (v \cdot w) = \sigma_{\mathrm{red}(v w)}(u) = \sigma_{v w}(u) = \sigma_w(\sigma_v(u)) , $$
where the last path is by induction on $w$.

Part 2. For letters put $h(a^{+}) := h(a)$ and $h(a^{-}) := h(a)^{-1}$, so $h(\bar{x})\, h(x) = 1$. For words put $M(\varnothing) := 1$ and $M(v x) := M(v)\, h(x)$. Then $M(u v) = M(u)\, M(v)$ by induction on $v$. For a reduced word $w$ we have $M(\sigma_x(w)) = M(w)\, h(x)$. If $w \equiv w' \bar{x}$, then the right side is $M(w')\, h(\bar{x})\, h(x) = M(w')$, and otherwise the two sides agree by a judgement. So $M(\mathrm{red}(v)) = M(v)$ by induction on $v$. Let $H$ be $M$ on reduced words. Then $H(u \cdot v) = M(\mathrm{red}(u v)) = M(u v) = H(u)\, H(v)$, and $H(a^{+}) = h(a)$.

Let $H'$ be another such homomorphism. It sends $\varnothing$ to $1$. Since $a^{+} \cdot a^{-} = \varnothing$, it sends $a^{-}$ to $h(a)^{-1}$. If $v x$ is reduced, then $v \cdot x = \sigma_x(v) = v x$, so $H'(v x) = H'(v)\, h(x)$. By induction on the length $H'(u) = H(u)$ for each reduced word $u$. A path of homomorphisms follows by function extensionality, since $G$ is a set. This is the universal property of @thm:pres-universal in Volume A3.

Part 3. In part 1 the work is the case distinction for $\sigma_x(w)$. It shows that reducing $v$ first does not change the reduced form of $u v$. In @thm:scir-bouquet the work is the equivalence of part 1. Then associativity comes for free, from the associativity of concatenation. Volume A3 has a third proof in @prop:pres-free-is-group, with the uniqueness of reduced forms of @thm:pres-reduced-unique.
:::

::: solution exr:scir-lean
```lean
import Mathlib.Topology.Covering.FundamentalGroupCircle

instance : Fact ((0 : ℝ) < 1) := ⟨one_pos⟩

/-- The loop that goes around the circle `AddCircle 1` three times backward. -/
example : AddCircle.windingNumber (x := ((0 : ℝ) : AddCircle (1 : ℝ)))
    (.of (.mk (AddCircle.zsmulLoop 1 0 (-3)))) = -3 :=
  AddCircle.windingNumber_zsmulLoop 0 (-3)

/-- The winding number of a product of two classes is the sum. -/
example (γ δ : FundamentalGroup (AddCircle (1 : ℝ)) ((0 : ℝ) : AddCircle (1 : ℝ))) :
    AddCircle.windingNumber (γ * δ) =
      AddCircle.windingNumber γ + AddCircle.windingNumber δ := by
  simp [AddCircle.windingNumber, map_mul]
```

Checked with Lean 4.36.0 and Mathlib on our test machine.

The first claim is the lemma `AddCircle.windingNumber_zsmulLoop` of Mathlib. The second holds because Mathlib builds the winding number as a homomorphism, so `simp` with `map_mul` proves it. This matches part 3 of @prop:scir-winding. Mathlib defines the winding number by lifting loops to the real line, as in @thm:fgrp-circle of Volume G5. In this chapter the lift is a transport in the family $\mathrm{code}$.
:::
