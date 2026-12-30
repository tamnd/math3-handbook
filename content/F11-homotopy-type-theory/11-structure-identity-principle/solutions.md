---
title: Solutions
---

## Check yourself

::: answer chk:sipr-opening

1. In $T_2$ the inverse of $i$ is $-i$, since $i \cdot (-i) = 1$. In $T_3$ the inverse of $3$ is $3$, since $3 \cdot 3 = 9 \equiv 1 \pmod 8$.
2. The element $3$. Yes: $0 \mapsto 1$, $1 \mapsto -i$, $2 \mapsto -1$, $3 \mapsto i$ also respects the tables.
3. No. Their elements have different names. They are the same only up to a renaming.
:::

::: answer chk:sipr-precategories

1. A morphism $x \le y$ is an isomorphism exactly when $y \le x$ also holds. The two paths of $\mathrm{isIso}$ are then automatic, since each $\mathrm{hom}$ is a proposition.
2. The chain $g = g \circ (f \circ g') = \dots$ uses $f \circ g' = 1_b$, a right inverse. Left inverses need not be unique: the inclusion $\mathrm{Fin}(2) \to \mathrm{Fin}(3)$ has two of them.
3. There are two isomorphisms, the identity and the exchange. There is one path, $\mathrm{refl}_2$, since $\mathbb{N}$ is a set.
:::

::: answer chk:sipr-univalent

1. Six. The loops form a set equivalent to $\mathrm{Fin}(3) \cong \mathrm{Fin}(3)$, and there are $3! = 6$ bijections of $\mathrm{Fin}(3)$.
2. Part 1 with $q := p^{-1}$ gives $\mathrm{idtoiso}(p^{-1}) \circ \mathrm{idtoiso}(p) = \mathrm{idtoiso}(p \bullet p^{-1}) = \mathrm{idtoiso}(\mathrm{refl}) = 1_a$, and the other composite in the same way. An inverse is unique by part 1 of @prop:sipr-isomorphism-property.
3. $\mathrm{isotoid}(g \circ f) = \mathrm{isotoid}(f) \bullet \mathrm{isotoid}(g)$. Apply $\mathrm{idtoiso}$ to both sides and use part 1 of @lem:sipr-idtoiso-laws; then $\mathrm{idtoiso}$ is injective.
:::

::: answer chk:sipr-principle

1. Here $H_{ab}(f) := (f(a) = b)$. Part 2: it is a proposition, since $Y$ is a set. Part 3: $\mathrm{refl}_a$, and $g(f(a)) = g(b) = c$ by $\mathrm{ap}_g$ and concatenation. Part 4: $H_{ab}(\mathrm{id}) \equiv (a = b)$ itself.
2. Both sides must be propositions for @lem:ntyp-logical-equivalence. The left side is a path type in $P(y)$, so it is a proposition because $P(y)$ is a set.
3. Its objects $\sum_x \mathbf{1}$ and morphisms $\sum_f \mathbf{1}$ are equivalent to those of $\mathcal{A}$. So it is $\mathcal{A}$ again, up to these equivalences.
:::

::: answer chk:sipr-algebra

1. Only $H_{\alpha\beta}(\mathrm{id}_X)$, one of the two hypotheses. The other one was not needed.
2. $Q(G) := \sum_{g : X_G} \neg (m(g, g) = e)$. In $\mathbb{Z}/4$ take $g := 1$. In $V_4$ each square is $e$.
3. The two orders $0 \le 1$ and $1 \le 0$ are isomorphic by the exchange. The discrete order has two loops, and each of the other two has one loop.
:::

::: answer chk:sipr-functors

1. A functor is a set $X$ with an action $F(g) : X \to X$ of $G$. A natural transformation $F \Rightarrow F'$ is one map $\gamma_\star : X \to X'$ with $F'(g) \circ \gamma_\star = \gamma_\star \circ F(g)$ for all $g$.
2. A path $F = G$ consists of a path $F_0 = G_0$ of maps into $\mathcal{B}_0$ and a path of morphism data. No path in $\mathcal{A}_0$ occurs, and only $\mathrm{isotoid}$ of $\mathcal{B}$ is used.
3. In the construction of $\mathrm{isotoid}(\gamma)$, for the path $\gamma_b \circ F(f) \circ \gamma_a^{-1} = G(f)$.
:::

::: answer chk:sipr-equivalences

1. $\mathrm{isotoid}$ needs an isomorphism. The morphism $F^{-1}_{a,a'}(h'^{-1} \circ h)$ is one, since a fully faithful functor reflects isomorphisms.
2. Loops at $X$ correspond to the bijections of $X$. So each set with two or more elements has a loop other than $\mathrm{refl}$, and the sets with $0$ or $1$ elements have none.
3. No. It uses only the single map $\varepsilon_{\mathbf{2}}$. So no family of isomorphisms exists, natural or not.
:::

::: answer chk:sipr-rezk

1. Take $\mathcal{A} := \mathbf{B}G$ for a group $G$ with two or more elements. Then $\mathcal{A}_0 \equiv \mathbf{1}$ has one loop, but $I(\star)$ has one loop for each element of $G$.
2. That $I$ is an equivalence of precategories, since $I$ is fully faithful and essentially surjective. @exr:sipr-equivalence-path gives more: $I_0$ is an equivalence.
3. $\widehat{\mathbf{B}G}$ is univalent, so the loop gives an isomorphism $\mathsf{y}(\star) \cong \mathsf{y}(\star)$. By part 2 of @lem:sipr-yoneda, it is $\mathsf{y}(g)$ for exactly one $g : \mathrm{hom}(\star, \star)$, an element of $G$.
:::

::: answer chk:sipr-known

1. A structure in this sense is a set with an element of a set $P(X)$. A precategory has a type of objects, which need not be a set, and a family of sets of morphisms over pairs of objects.
2. Two, one for each element of $\mathbb{Z}/2$.
3. In Lean $G = H$ is a proposition, so it has at most one element. A type with two elements is not equivalent to it.
:::

## Exercises

::: solution exr:sipr-inverse-laws
The first path is
$$ (f^{-1} \circ g^{-1}) \circ (g \circ f) = f^{-1} \circ ((g^{-1} \circ g) \circ f) = f^{-1} \circ (1_b \circ f) = f^{-1} \circ f = 1_a, $$
by associativity twice, the law $g^{-1} \circ g = 1_b$, the left unit law and $f^{-1} \circ f = 1_a$. The path $(g \circ f) \circ (f^{-1} \circ g^{-1}) = 1_c$ is the same with the roles exchanged. The isomorphism $f^{-1}$ is $(f^{-1}, f, \varepsilon, \eta)$, so its inverse has the morphism $f$. Part 2 of @prop:sipr-isomorphism-property gives $(f^{-1})^{-1} = f$.
:::

::: solution exr:sipr-opening-iso
An isomorphism sends $0$ to $1$ and the element $1$ of order 4 to an element of order 4, $i$ or $-i$; then $f(k) = f(1)^k$. This gives the renaming of the text and $0 \mapsto 1$, $1 \mapsto -i$, $2 \mapsto -1$, $3 \mapsto i$. In $T_3$ and $T_4$ the product of two different elements other than the unit is the third one, for instance $3 \cdot 5 = 15 \equiv 7$. So each of the six bijections with $1 \mapsto e$ is an isomorphism, for instance $3 \mapsto b$, $5 \mapsto a$, $7 \mapsto c$.
:::

::: solution exr:sipr-commutative
$Q(G)$ is a product of path types in the set $X$, a proposition by part 4 of @thm:ntyp-closure. The first proof is $\mathrm{transport}^Q(p, -)$ for the path $p$ that @cor:sipr-groups gives to $\varphi$. By hand, let $f$ be the map of $\varphi$ and $a, b : Y$. Put $x := f^{-1}(a)$ and $y := f^{-1}(b)$. Then
$$ m'(a, b) = m'(f x, f y) = f(m(x, y)) = f(m(y, x)) = m'(f y, f x) = m'(b, a). $$
Only the first proof uses the univalence axiom.
:::

::: solution exr:sipr-thin
Each $a \cong b$ is a proposition, as a $\Sigma$-type of propositions. Then $a = b$ is a proposition too, through the equivalence $\mathrm{idtoiso}$, so $\mathcal{A}_0$ is a set. The relation is reflexive by $1_a$ and transitive by composition. Antisymmetry: let $f : a \le b$ and $g : b \le a$. Then $g \circ f = 1_a$ and $f \circ g = 1_b$, since $\mathrm{hom}(a, a)$ and $\mathrm{hom}(b, b)$ are propositions. So $f$ is an isomorphism, and $\mathrm{isotoid}(f) : a = b$.
:::

::: solution exr:sipr-groupoid
The types $x = y$ are sets, since $X$ is a 1-type. The laws are $\mathrm{refl} \bullet p = p$, $p \bullet \mathrm{refl} = p$ and associativity of $\bullet$, the groupoid laws of @sec:pths-concatenation. By path induction, $\mathrm{idtoiso}(\mathrm{refl}) \equiv 1_x \equiv \mathrm{refl}_x$, so the morphism of $\mathrm{idtoiso}(p)$ is $p$. Each $p$ is an isomorphism with inverse $p^{-1}$. So $f \mapsto \mathrm{pr}_1(f)$ is an inverse of $\mathrm{idtoiso}$: one homotopy is the path above, and the other is part 2 of @prop:sipr-isomorphism-property. Part 2 of @lem:eqvt-biinv-inverse finishes.
:::

::: solution exr:sipr-given-equivalence
Write a group as $((X, u), \alpha)$ with $\alpha : \mathrm{Grp}(X)$, and put $T(X) := \mathrm{isSet}(X) \times \mathrm{Grp}(X)$. Reordering the components and the univalence axiom for $\mathcal{U}_0$, with part 1 of @thm:eqvt-total, give
$$ W \simeq \sum_{X : \mathcal{U}_0} (X \simeq \mathrm{Fin}(4)) \times T(X) \simeq \sum_{X : \mathcal{U}_0} (X = \mathrm{Fin}(4)) \times T(X). $$
The last type is the fiber over $\mathrm{Fin}(4)$ of the first projection $\sum_X T(X) \to \mathcal{U}_0$, after reordering. By @prop:eqvt-fibre-projection it is equivalent to $T(\mathrm{Fin}(4))$. This is equivalent to $\mathrm{Grp}(\mathrm{Fin}(4))$, since $\mathrm{isSet}(\mathrm{Fin}(4))$ is a proposition with an element. The unit and the inverses are determined by the product, by Step 2 of the proof of @cor:sipr-groups. So the elements correspond to the group tables, and @exr:sipr-sixteen counts 16. The proof uses the univalence axiom for $\mathcal{U}_0$.
:::

::: solution exr:sipr-two-element
The family $X \mapsto \| X \simeq \mathbf{2} \|$ consists of propositions. So $\mathcal{T}$ is univalent by @thm:sipr-sets-univalent and @lem:sipr-full-subcategory, with the axiom for $\mathcal{U}_0$. For objects $X, Y$ the goal $\| X = Y \|$ is a proposition. So by @cor:trnc-recursion we may take $e : X \simeq \mathbf{2}$ and $e' : Y \simeq \mathbf{2}$. Then $e'^{-1} \circ e$ gives an isomorphism, and $\mathrm{isotoid}$ a path. The loops at $\mathbf{2}$ form a set equivalent to $\mathbf{2} \cong \mathbf{2}$, by part 3 of @prop:sipr-isomorphism-property. By function extensionality there are four maps $\mathbf{2} \to \mathbf{2}$. The two constant maps are not injective, and the identity and the exchange differ by @prop:mltt-true-false.
:::

::: solution exr:sipr-injections
Let $\mathrm{inj}(f) := \prod_{x, x'} (f x = f x') \to (x = x')$, a proposition by part 4 of @thm:ntyp-closure. So $\mathrm{hom}(X, Y) := \sum_f \mathrm{inj}(f)$ is a set, and the laws hold by @prop:ntyp-subtype-paths. If $f$ has the inverse $g$ in $\mathsf{Set}_i$, then $g$ is injective: $g y = g y'$ gives $y = f(g y) = f(g y') = y'$. In the same way $f$ is injective. So $(f, s) \mapsto f$ gives an equivalence $\Psi$ from the isomorphisms of $\mathsf{Inj}_i$ to those of $\mathsf{Set}_i$. By path induction, $\Psi \circ \mathrm{idtoiso}_{\mathsf{Inj}} \sim \mathrm{idtoiso}_{\mathsf{Set}}$. @thm:sipr-sets-univalent, @lem:eqvt-homotopic-equivalence and part 2 of @prop:eqvt-two-of-three finish. The proof uses the axiom for $\mathcal{U}_i$.
:::

::: solution exr:sipr-pointed
With $P(X) := X$ and $H_{xy}(f) := (f(x) = y)$, @cor:sipr-principle-sets gives
$$ \bigl((X, x) = (Y, y)\bigr) \simeq \sum_{f : X \cong Y} (f(x) = y) \times (f^{-1}(y) = x). $$
The second factor follows from the first, as $f^{-1}(y) = f^{-1}(f(x)) = x$, so @lem:ntyp-logical-equivalence and part 1 of @thm:eqvt-total drop it. The loops at $(\mathrm{Fin}(3), 0)$ are the bijections that fix $0$: the identity and the exchange of $1$ and $2$. So there are two.
:::

::: solution exr:sipr-topology
Write a topology on $X$ as $\alpha : (X \to \mathrm{hProp}_{\mathcal{U}_i}) \to \mathrm{hProp}_{\mathcal{U}_i}$ with its closure laws, and put $H_{\alpha\beta}(f) := \prod_{V} \beta(V) \to \alpha(V \circ f)$. Part 2: a product of maps into propositions is a proposition, with function extensionality for $\mathcal{U}_{i+1}$. Part 3: $V \circ \mathrm{id} \equiv V$, and $(W \circ g) \circ f \equiv W \circ (g \circ f)$. Part 4: the hypotheses give $\alpha(V) \leftrightarrow \beta(V)$ for all $V$. Propositional extensionality, with the axiom for $\mathcal{U}_i$, gives $\alpha(V) = \beta(V)$. Function extensionality for $\mathcal{U}_{i+1}$ gives $\alpha = \beta$, and the laws are propositions. So the proof uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$.
:::

::: solution exr:sipr-two-operations
The hypothesis is $m(x, y) = m'(x, y)$ for all $x, y$. Function extensionality, used twice, gives $m = m'$. For the orders, let $\le_d$ be the discrete order and $\le$ the order with $0 \le 1$. Then $\mathrm{id}$ is monotone from $\le_d$ to $\le$, but not back, since $0 \le 1$ and not $0 \le_d 1$.
:::

::: solution exr:sipr-opposite-product
An isomorphism $a \cong b$ in $\mathcal{A}^{\mathrm{op}}$ is $(f, g, \eta, \varepsilon)$ with $f : \mathrm{hom}_{\mathcal{A}}(b, a)$, $g : \mathrm{hom}_{\mathcal{A}}(a, b)$, $f \circ_{\mathcal{A}} g = 1_a$ and $g \circ_{\mathcal{A}} f = 1_b$. So $\Psi(f, g, \eta, \varepsilon) := (g, f, \eta, \varepsilon)$ is an isomorphism $a \cong b$ in $\mathcal{A}$, and $\Psi$ is an equivalence. So the isomorphisms are those of $\mathcal{A}$, read in the other direction. By path induction $\Psi \circ \mathrm{idtoiso}_{\mathcal{A}^{\mathrm{op}}} \sim \mathrm{idtoiso}_{\mathcal{A}}$, so @lem:eqvt-homotopic-equivalence and part 2 of @prop:eqvt-two-of-three make $\mathrm{idtoiso}_{\mathcal{A}^{\mathrm{op}}}$ an equivalence. For $\mathcal{A} \times \mathcal{B}$, paths of pairs are pairs of paths, by @thm:pths-sigma-paths with a constant family. In the same way, a pair $(f, g)$ is an isomorphism exactly when $f$ and $g$ are. These equivalences and $\mathrm{idtoiso}_{\mathcal{A}} \times \mathrm{idtoiso}_{\mathcal{B}}$ agree with $\mathrm{idtoiso}$ at $\mathrm{refl}$, so @prop:eqvt-two-of-three and @lem:eqvt-homotopic-equivalence finish.
:::

::: solution exr:sipr-magma-count
The tests `TestMagmaClasses` and `TestOrbitStabilizer` of `examples/F11/structures` confirm all the numbers. Burnside's lemma (@thm:act-burnside) for $S_3$ goes as follows. A transposition fixing $0$ moves the $9$ pairs $(x, y)$ in $4$ orbits of size 2 and fixes $(0, 0)$. A fixed table needs $m(0, 0) = 0$, so $3^4 = 81$ tables are fixed. A $3$-cycle has $3$ orbits of size 3 on the pairs and fixes $3^3 = 27$ tables. So the count is
$$ (19683 + 3 \cdot 81 + 2 \cdot 27)/6 = 19980/6 = 3330. $$
The class of a table has $|S_n|/|\mathrm{Aut}|$ elements, by @thm:act-orbit-stabilizer. Summing over the classes gives $\sum |S_n|/|\mathrm{Aut}| = n^{n^2}$, so $\sum 1/|\mathrm{Aut}|$ is $16/2 = 8$ and $19683/6 = 6561/2$.
:::

::: solution exr:sipr-sixteen
A group table on $\mathrm{Fin}(4)$ is cyclic or Klein, by the proof of part 1 of @ex:sipr-order-four. A cyclic table has exactly one element $d$ of order 2, the square of each generator $g$. The unit $e$ and $d$ fix the table: $g^2 = d$, $g d = g^{-1}$, $d^2 = e$, and the two generators play the same role. There are $4 \cdot 3 = 12$ choices, and each choice gives a group, a renamed copy of $\mathbb{Z}/4$. In a Klein table all squares are $e$, and the product of two different elements other than $e$ is the third. So $e$ fixes the table, and there are $4$ of them. Cyclic and Klein tables differ, so $12 + 4 = 16$.
:::

::: solution exr:sipr-groups-direct
For $G = ((X, u), \alpha)$ and $G' = ((Y, v), \beta)$ we give the chain
$$ (G = G') \simeq \sum_{p} \bigl(\mathrm{transport}(p, \alpha) = \beta\bigr) \simeq \sum_{p} H_{\alpha\beta}(\mathrm{idtoiso}(p)) \simeq \sum_{f : X \cong Y} H_{\alpha\beta}(f), $$
where $p$ runs over $(X, u) = (Y, v)$. The first step is @thm:pths-sigma-paths. For the second, by based path induction take $p \equiv \mathrm{refl}$. Then the two sides are $\alpha = \beta$ and $H_{\alpha\beta}(\mathrm{id})$. Maps both ways come from Step 2 of the proof of @cor:sipr-groups and from $\mathrm{refl}$. Both sides are propositions, since $\mathrm{Grp}(X)$ is a set by @thm:ntyp-relation-set. The third step is @thm:sipr-sets-univalent with part 1 of @prop:eqvt-type-formers. By Step 3 of the proof of @cor:sipr-groups and part 3 of @lem:sipr-structures-set, the last type is equivalent to the isomorphisms of the precategory of groups. The composite sends $\mathrm{refl}$ to the identity, and @lem:eqvt-homotopic-equivalence finishes as in Step 4 of @thm:sipr-sets-univalent.
:::

::: solution exr:sipr-equivalence-path
For $b : \mathcal{B}_0$ the fiber $\sum_a (F(a) = b)$ is equivalent to $E(b) := \sum_a (F(a) \cong b)$, by the univalence of $\mathcal{B}$ and part 1 of @thm:eqvt-total. Steps 1 and 2 of the proof of @thm:sipr-fully-faithful show that $E(b)$ is a proposition with an element. So each fiber of $F_0$ is contractible, and $F_0$ is an equivalence by part 2 of @thm:eqvt-contractible-fibres.

For the path, we prove more: for all $\mathcal{B}$ and $e : \mathcal{A}_0 \simeq \mathcal{B}_0$, each fully faithful $F$ with $F_0 = e$ gives $\mathcal{A} = \mathcal{B}$. By @thm:uafe-equivalence-induction, with the axiom for $\mathcal{U}_i$, take $\mathcal{B}_0 \equiv \mathcal{A}_0$ and $e \equiv \mathrm{id}$. Then $F_0 = \mathrm{id}$, and by path induction $F_0 \equiv \mathrm{id}$. The equivalences $F_{a,a'}$ give paths $\mathrm{hom}_{\mathcal{A}}(a, a') = \mathrm{hom}_{\mathcal{B}}(a, a')$ by the axiom for $\mathcal{U}_j$. Function extensionality, used twice, joins them into a path $h$ of the two families. Transport along $h$ carries $1_a$ to $F(1_a) = 1_a$ and $\circ_{\mathcal{A}}$ to $\circ_{\mathcal{B}}$, by @lem:uafe-transport-ua and @prop:pths-transport-functions. The laws are propositions, so @thm:pths-sigma-paths gives the path. The families lie in $\mathcal{U}_{\max(i, j+1)}$, so the proof uses the univalence axioms for $\mathcal{U}_i$, $\mathcal{U}_j$ and $\mathcal{U}_{\max(i, j+1)}$.
:::

::: solution exr:sipr-lean
Pull the goal back along `e.symm`, which is injective. Then `map_mul` splits both sides, and `hG` exchanges the factors.

```lean
import Mathlib.Algebra.Group.Equiv.Defs

example {G H : Type} [Mul G] [Mul H] (e : G ≃* H)
    (hG : ∀ a b : G, a * b = b * a) : ∀ x y : H, x * y = y * x := by
  intro x y
  apply e.symm.injective
  rw [map_mul, map_mul, hG]
```

Checked with Lean 4.36.0 and Mathlib on our test machine.

This is the proof by hand of @exr:sipr-commutative: Lean has no transport along a path $G = H$.
:::
