---
title: Solutions
---

## Check yourself

::: answer chk:strd-diagrams
1. The layers are $((), i, a)$ and $((), m, ())$. The words are $a$, then $a \, a$, then $a$.
2. The first layer has the source $a \, a \, a \, a$. The words are $a^4$, $a^3$, $a^2$ and $a$, so the source is $a^4$ and the target is $a$.
3. In the third list $k$ is the second layer and $f$ the last one, so there $k$ stands higher than $f$. In the first two lists $f$ stands higher.
:::

::: answer chk:strd-interchange
1. The diagrams are $((), f, b), (a, g, ())$ and $(a, g, ()), ((), f, b)$. The move has $u = v = w = ()$.
2. No. The word between the layers is $b \, a$, with $t(g) = b$ and $s(f) = a$. Only the first form of the move applies, with $g$ as the left box. It gives back $((), f, ())$, $((), g, ())$.
3. It uses $4 \cdot 5 = 20$ moves.
:::

::: answer chk:strd-value
1. One choice is $X_m \circ (1 \otimes X_i) \circ \rho^{-1} \colon X_a \to X_a \otimes I \to X_a \otimes X_a \to X_a$. It contains $\rho^{-1}$.
2. Yes: take $X_f = 1$. It does not follow, since a move keeps the number of layers, and the two diagrams have two layers and one layer.
3. The proof needs only the category $\mathcal{D}(\Sigma)$, which is strict. With fewer categories in the hypothesis the corollary says more.
:::

::: answer chk:strd-calculus
1. The first rule has two trees with three leaves. The other two have a strand that begins at $i$ and joins the strand $a$ from the left or from the right. Their right side is one straight strand.
2. On the left strand there are two boxes $z$, and the rule replaces them by one. So the composite is $z \otimes z$.
3. The mirror image, and the picture turned by a half turn. The picture itself and the one upside down have the scalar on the left.
:::

::: answer chk:strd-decide
1. The columns have 2, 1 and 1 boxes, so there are $4!/2! = 12$ diagrams.
2. The class has $3! = 6$ diagrams, one for each order, since each pair of neighbours can be exchanged. Part 2 does not apply, because the words are empty.
:::

::: answer chk:strd-functors
1. Between $R$ and $L$ lies $\mathcal{D}$, and outside lies $\mathcal{C}$.
2. The picture has the strands $L \, R$ above, and an arc of $\eta$ opens between them. The coassociative law $(\delta L R) \circ \delta = (L R \delta) \circ \delta$ is one interchange move of two copies of $\eta$.
:::

## Exercises

::: solution exr:strd-layers
$m \circ (m \otimes 1)$ has the layers $((), m, a)$, $((), m, ())$. The formula $m \circ (i \otimes m)$ has the layers $((), i, a \, a)$, $(a, m, ())$, $((), m, ())$. The formula $(m \otimes 1) \circ (1 \otimes i \otimes 1)$ has the layers $(a, i, a)$, $((), m, a)$. Only the second one has another list: $i$ and the first $m$ can be exchanged, and this gives $((), m, ())$, $((), i, a)$, $((), m, ())$. In the other two the second box uses a strand of the first one.
:::

::: solution exr:strd-formula
1. The words are $a$, $b \, b$, $b$, $a$. The formula is $h \circ (g \otimes 1) \circ f$.
2. The words are $a \, a$, $a \, b \, b$, $b \, b \, b \, b$, $b \, b \, b$. The formula is $(1 \otimes g \otimes 1 \otimes 1) \circ (f \otimes f)$.
3. The words are $b \, b$, $a \, b$, $a$, $b \, b$. The formula is $f \circ (h \otimes g)$.
:::

::: solution exr:strd-orders
1. There are $5!/(2! \, 3!) = 10$: LLRRR, LRLRR, LRRLR, LRRRL, RLLRR, RLRLR, RLRRL, RRLLR, RRLRL, RRRLL.
2. There are $4!/(1! \, 1! \, 2!) = 12$.
:::

::: solution exr:strd-equal
1 and 2 are equivalent by one move with $u = v = w = ()$. Also 5 and 6 are equivalent: in 5 the target of $e$ is empty, and the move with $u = v = w = ()$ gives $(a, f, ())$, $((), e, a)$. There are no other pairs. The diagrams 1 to 4 have the target $a \, a$, and 5 and 6 have the target $a$. The class of 1 is $\{1, 2\}$, since these two have no other move. The class of 3 has 3 and $(a, f, ()), ((), g, a)$. The diagram 4 has no move.
:::

::: solution exr:strd-floating
1. This is @lem:strd-exchange for the diagrams $s \colon () \to ()$ and $f \colon p \to q$: $(1_{()} \cdot f) \circ (s \cdot p) \sim (s \cdot q) \circ f$. With $s$ on the right we apply it to $f$ and $s$.
2. Both diagrams have one layer, so they have no moves. The layers $((), s, a)$ and $(a, s, ())$ are different.
3. If $q = ()$, then $s \cdot q = s = q \cdot s$, and both sides are the same list. If $p = ()$, then part 1 gives $(s \cdot q) \circ f \sim f \circ s$, and with $s$ on the right $(q \cdot s) \circ f \sim f \circ s$. So a scalar can go around a box that has no strands above it.
:::

::: solution exr:strd-subsets
1. In @eq:strd-move we have $s(f) = s(g) = ()$ and $t(f) = t(g) = a$. With $u = a^j$ and $v = a^l$ the numbers $(j, j + 1 + l)$ are replaced by $(j + l, j)$. So the rule is $(j, j') \leftrightarrow (j' - 1, j)$ for $j' > j$.
2. If two neighbours $(x, y)$ have $x \ge y$, then the rule replaces them by $(y, x + 1)$, and these are increasing. The sum of all numbers grows by 1. The numbers are at most $n - 1$, so the sum is bounded, and the process ends. At the end all neighbours increase.
3. The diagrams $a^m \to a^n$ with increasing numbers $j_1 < \dots < j_{n - m}$ belong to the subsets of $\{0, \dots, n - 1\}$ with $n - m$ elements. Each later box stands to the right of the earlier ones, so $j_1, \dots, j_{n - m}$ are the places of the new strands in the target, counted from 0. Each subset occurs: we have $j_i \le n - 1 - (n - m - i) = m + i - 1$, and this is the number of strands above the layer $i$. So there are at most $\binom{n}{n - m} = \binom{n}{m}$ classes. Two different subsets give different classes. For this take the category with the objects $0, 1, 2, \dots$ and the strictly increasing maps $\{1, \dots, m\} \to \{1, \dots, n\}$ as morphisms, with maps side by side as the product. It is strict. The assignment $X_a = 1$, with $X_i$ the empty map $\emptyset \to \{1\}$, sends a diagram to the map whose image is the set of old strands. This is the complement of the subset, if we count the places from 1.
:::

::: solution exr:strd-discrete
1. Without boxes there are no layers, so each diagram is some $1_p$. The objects are the words $a^n$, and $\mathcal{D}(\Sigma)$ is the monoid $(\mathbb{N}, +)$ as a monoidal category with identity morphisms only.
2. A move keeps the number of layers, so it is defined for a class, and the numbers add under composition. If $e \circ d \sim 1_p$, then the numbers of $d$ and $e$ have the sum 0. So both have no layers, and $d$ is an identity.
3. Take the letters $a$ and $b$, the boxes $f \colon a \to b$ and $g \colon b \to a$, and the rules $g \circ f = 1_a$ and $f \circ g = 1_b$.
:::

::: solution exr:strd-mirror
1. The mirror image of the associative law is the same law with its sides exchanged. The two unit rules change places.
2. By the unit rule and the rule for $z$ we have $z = z \circ m \circ (i \otimes 1) = m \circ (z \otimes 1) \circ (i \otimes 1) = m \circ (z i \otimes 1)$. The mirror image says: if $m \circ (1 \otimes z) = z \circ m$, then $z = m \circ (1 \otimes z i)$.
3. For a comonoid with $\delta \colon a \to a \, a$ and $e \colon a \to ()$: if $(z \otimes 1) \circ \delta = \delta \circ z$, then $z = (e z \otimes 1) \circ \delta$.
:::

::: solution exr:strd-functor-image
1. With $v = r(s(f))$ and $w = r(t(f))$ set $(FX)_f = \varphi_w^{-1} \circ F(X_f) \circ \varphi_v$.
2. It is enough to check a bracketed composite step by step. For a formal isomorphism $c$ the equation $\varphi_w \circ c(FX) = F(c(X)) \circ \varphi_v$ is a part of @thm:mlch-iterated. For a step $z[X_f]$ we use induction on the bracketed word $z$. For $z = \bullet$ it is the definition in part 1. For $z = z' \otimes y$ we have $\varphi_z = \varphi \circ (\varphi_{z'} \otimes \varphi_y)$, and the claim follows from the claim for $z'$ and the naturality of $\varphi$. The case $z = y \otimes z'$ is the same.
3. If $d_{v, w}(X) = e_{v, w}(X)$, then $\varphi_w \circ d_{v, w}(FX) = \varphi_w \circ e_{v, w}(FX)$ by part 2, and $\varphi_w$ is an isomorphism.
:::

::: solution exr:strd-composite
The picture starts with the strands $L' \, L$. On their right the arc of $\eta$ opens with $R \, L$ below it, and the arc of $\eta'$ opens inside it. Then $\varepsilon$ joins the first $L$ with $R$, and $\varepsilon'$ joins the first $L'$ with $R'$. In formulas the layers are
$$ L' L \eta , \quad L' L R \eta' L , \quad L' \varepsilon R' L' L , \quad \varepsilon' L' L . $$
The boxes $\eta'$ and $\varepsilon$ stand side by side, with $\varepsilon$ on the left. We exchange them:
$$ L' L \eta , \quad L' \varepsilon L , \quad L' \eta' L , \quad \varepsilon' L' L . $$
The first two layers are $L' \bigl( (\varepsilon L) \circ (L \eta) \bigr) = 1$. The last two are $\bigl( (\varepsilon' L') \circ (L' \eta') \bigr) L = 1$. The other zigzag equation follows in the same way.
:::

::: solution exr:strd-random
The Go package `strings` in the folder `examples/F14/strings` has the program, and its test makes these two runs with a fixed start of the random numbers. For 8 boxes with strands above and below, the smallest class had 1 diagram, the median was 77 and the largest was 888. This is far below $8! = 40320$. For 6 boxes with $() \to a$ and $a \to ()$ among them, the numbers were 6, 211 and 5670. The last one is larger than $6! = 720$. So with empty words one order of the boxes can belong to several diagrams, as in @ex:strd-cup. Your numbers will differ, but large classes should appear in the second run.
:::

::: solution exr:strd-lean
The lemma `whisker_exchange` is the interchange move. The rest is the rule that whiskering respects composites.

```lean
example {C : Type*} [Category C] [MonoidalCategory C] {A B D A' B' D' : C}
    (f : A ⟶ B) (g : B ⟶ D) (h : A' ⟶ B') (k : B' ⟶ D') :
    (f ▷ A' ≫ B ◁ h) ≫ (g ▷ B' ≫ D ◁ k) = (f ≫ g) ▷ A' ≫ D ◁ (h ≫ k) := by
  with_panel_widgets [Mathlib.Tactic.Widget.StringDiagram]
    simp only [comp_whiskerRight, MonoidalCategory.whiskerLeft_comp, Category.assoc]
    rw [← Category.assoc (B ◁ h), whisker_exchange, Category.assoc]
```
:::

::: solution exr:strd-mates
1. The picture has the strand $R'$ above. On its left the arc of $\eta$ opens with the strands $R$ and $L$ below it. The box $\theta$ changes $L$ to $L'$, and $\varepsilon'$ joins $L'$ and $R'$. For $\theta = 1_L$ this is the second zigzag.
2. The picture of $\hat\theta \circ \hat\theta'$ has the layers $\eta'$, $\theta'$, $\varepsilon''$, $\eta$, $\theta$, $\varepsilon'$. The boxes $\eta$ and $\theta$ stand to the left of the first three, so moves bring them to the top. Then $\varepsilon'$ stands to the left of $\theta'$ and $\varepsilon''$, so it moves above both. The new order is
$$ \eta R'' , \quad R \theta R'' , \quad R L' \eta' R'' , \quad R \varepsilon' L' R'' , \quad R \theta' R'' , \quad R \varepsilon'' . $$
The third and the fourth layer are $R \bigl( (\varepsilon' L') \circ (L' \eta') \bigr) R'' = 1$. What remains is the mate of $\theta' \circ \theta$.
3. For $\sigma \colon R' \Rightarrow R$ let $\check\sigma = (\varepsilon L') \circ (L \sigma L') \circ (L \eta') \colon L \Rightarrow L'$. If we insert $\sigma = \hat\theta$, then moves bring $\varepsilon$ to the turn of $\eta$, and one zigzag of $L$ and one zigzag of $L'$ remain. So $\check\sigma = \theta$, and in the same way $\hat\theta = \sigma$ for $\theta = \check\sigma$. If $R = R'$ with two left adjoints $L$ and $L'$, then the transformations that belong to $1_R$ are inverse to each other by parts 1 and 2.
:::

::: solution exr:strd-trees
Let $r_1 = 1_a$ and $r_{j + 1} = m \circ (r_j \otimes 1) \colon a^{j + 1} \to a$.

*Step 1: $m \circ (r_i \otimes r_j) = r_{i + j}$.* For $j = 1$ this is the definition. For the step from $j$ to $j + 1$,
$$ m \circ (r_i \otimes r_{j + 1}) = m \circ (1 \otimes m) \circ (r_i \otimes r_j \otimes 1) = m \circ (m \otimes 1) \circ (r_i \otimes r_j \otimes 1) = m \circ (r_{i + j} \otimes 1) = r_{i + j + 1} . $$

*Step 2: each morphism $a^k \to a^n$ is $r_{k_1} \otimes \dots \otimes r_{k_n}$ with $k_1 + \dots + k_n = k$ and all $k_i \ge 1$.* We use induction on the number of layers. Without layers all $k_i$ are 1. If the last layer is $(a^j, m, a^l)$, then the diagram above it is a product of this form with $n + 1$ factors. The box $m$ joins two neighbouring factors, and by step 1 they become one factor.

*Step 3: these morphisms are different.* Take the category with the objects $0, 1, 2, \dots$ and the surjective maps $\{1, \dots, k\} \to \{1, \dots, n\}$ that do not decrease, with maps side by side as the product. It is strict monoidal. The assignment $X_a = 1$, with $X_m$ the map $\{1, 2\} \to \{1\}$, satisfies the associative law. By @prop:strd-presentation it gives a functor. It sends $r_{k_1} \otimes \dots \otimes r_{k_n}$ to the map that takes each value $i$ exactly $k_i$ times. So the numbers $k_i$ are determined.

The number of ways to write $k = k_1 + \dots + k_n$ with $k_i \ge 1$ is $\binom{k - 1}{n - 1}$: we choose $n - 1$ of the $k - 1$ gaps between $k$ points.
:::

::: solution exr:strd-cancel
1. Each layer of $d \cdot a$ has the form $(u, f, v \, a)$, where the last letter belongs to the strand that we added. We show that a move keeps this form. In the first pair of @eq:strd-move the second layer is $(u \, t(f) \, v, g, w)$, so $w = w' a$. Then the layers of the second pair have the words $w' a$ and $v \, t(g) \, w' a$ on the right, and they have the form too. The other direction is the same. If we remove the last $a$ from all layers, then the move becomes the move with the words $u, v, w'$. So a sequence of moves from $d \cdot a$ to $e \cdot a$ gives one from $d$ to $e$.
2. Take $\mathsf{Set}$ with $\times$ and $A = \emptyset$. For two different maps $h, k \colon Y \to Z$ both $h \times 1_\emptyset$ and $k \times 1_\emptyset$ are the empty map.
:::

::: hint exr:strd-normal-form
In part 1 a path of strands runs from the upper line through each box to the lower line, since no source and no target is empty. Each other box lies on this path, on its left or on its right, and a move does not change this. So two boxes are exchanged at most once. Then show that two different moves on one diagram can be continued to a common diagram. The two pairs of layers are disjoint or share one layer. Part 2 is the main theorem of the source, and there the paths are missing.
:::
