---
title: Pushouts
---

A pushout glues two types along a third. It is the type version of the double mapping cylinder of topology: take $B$ and $C$, and join $f(a)$ to $g(a)$ by a path for each $a : A$. This section states its rules, proves its universal property in two forms, and shows that the pushout depends only on the span up to equivalence. The last part defines the coequalizer of two maps as a pushout. Two tools on Σ-types come first.

## Two tools on Σ-types

Reordering the components of an iterated Σ-type is an equivalence. For example $(x, (y, z)) \mapsto (y, (x, z))$ maps $\sum_{x : A} \sum_{y : B} C(x, y)$ to $\sum_{y : B} \sum_{x : A} C(x, y)$, and the same formula maps back. The two composites are homotopic to the identity by induction on the pairs. We use such steps without a name.

::: lemma lem:hits-contract-base (Sums over a contractible base) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
1. Let $X$ be contractible with the center $x_0$, and let $R : X \to \mathcal{U}$. Then the map $r \mapsto (x_0, r)$ is an equivalence $R(x_0) \simeq \sum_{x : X} R(x)$.
2. Let $Y : E \to \mathcal{U}$ and $u : \prod_{e : E} Y(e)$. Then the type $\sum_{k : \prod_{e : E} Y(e)} \prod_{e : E} (u(e) = k(e))$ is contractible, with the center $(u, \lambda e.\, \mathrm{refl}_{u(e)})$. This part uses function extensionality.
:::

::: proof
Part 1. Let $K$ be the contraction, so $K(x) : x_0 = x$. Put $K'(x) := K(x_0)^{-1} \bullet K(x)$. Then $K'(x) : x_0 = x$, and the inverse law gives a path $\omega : K'(x_0) = \mathrm{refl}_{x_0}$. Define $\theta(x, r) := \mathrm{transport}^R(K'(x)^{-1}, r)$, a map from the Σ-type to $R(x_0)$. For $r : R(x_0)$ we have $\theta(x_0, r) = \mathrm{transport}^R(\mathrm{refl}^{-1}, r) \equiv r$, by $\mathrm{ap}$ of the function $q \mapsto \mathrm{transport}^R(q^{-1}, r)$ on $\omega$. For $(x, r)$ in the Σ-type, the path $K'(x)$ and the second law of @prop:pths-transport-laws give a pair of paths, and @thm:pths-sigma-paths turns it into a path $(x_0, \theta(x, r)) = (x, r)$. So $\theta$ is an inverse with two homotopies, and part 2 of @lem:eqvt-biinv-inverse ends the proof.

Part 2. By @prop:uafe-choice the type is equivalent to $\prod_{e : E} \sum_{y : Y(e)} (u(e) = y)$. Each factor is a singleton, contractible by @prop:eqvt-singleton. By @thm:uafe-weak-funext the product is contractible. A type equivalent to a contractible type is a retract of it, so it is contractible by @prop:eqvt-retract-contractible. In a contractible type each element $x_0$ is a center: if $K$ is a contraction, then $x \mapsto K(x_0)^{-1} \bullet K(x)$ is a family of paths $x_0 = x$. So we may take $(u, \lambda e.\, \mathrm{refl}_{u(e)})$ as the center.
:::

## The rules

A *span* is a diagram $B \xleftarrow{f} A \xrightarrow{g} C$ of types and maps. Section 1.7 wrote it with other letters. Here $A$ is the type along which we glue.

::: definition def:hits-pushout (The pushout) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $A, B, C : \mathcal{U}_i$, $f : A \to B$ and $g : A \to C$. The **homotopy pushout** of the span is a type $B \sqcup^A C$ of $\mathcal{U}_i$ with these rules.

1. Constructors: points $\mathrm{inl}(b)$ for $b : B$ and $\mathrm{inr}(c)$ for $c : C$, and a path $\mathrm{glue}(a) : \mathrm{inl}(f(a)) = \mathrm{inr}(g(a))$ for each $a : A$.
2. Induction: let $P : B \sqcup^A C \to \mathcal{U}_j$ for any universe $\mathcal{U}_j$. Let $h : \prod_{b : B} P(\mathrm{inl}(b))$ and $k : \prod_{c : C} P(\mathrm{inr}(c))$, and let $G(a) : h(f(a)) =^P_{\mathrm{glue}(a)} k(g(a))$ for each $a : A$. Then there is a function $\mathrm{ind}_{\sqcup}(h, k, G) : \prod_{x : B \sqcup^A C} P(x)$.
3. Computation: with $s := \mathrm{ind}_{\sqcup}(h, k, G)$, we have $s(\mathrm{inl}(b)) \equiv h(b)$ and $s(\mathrm{inr}(c)) \equiv k(c)$ by judgements, and there is a path $\beta_{\sqcup}(a) : \mathrm{apd}_s(\mathrm{glue}(a)) = G(a)$ for each $a$.
:::

We call it the pushout for short. When the maps matter we write $B \sqcup^A_{f, g} C$. @fig:hits-pushout draws it. As for the circle, the constant family $P(x) := Y$ gives the rule for maps into $Y$. A *cocone* under the span with vertex $Y$ is an element of
$$ \mathrm{cocone}(Y) := \sum_{h : B \to Y} \sum_{k : C \to Y} \prod_{a : A} \bigl(h(f(a)) = k(g(a))\bigr). $$
For each cocone $(h, k, G)$ there is a map $\mathrm{rec}_{\sqcup}(h, k, G) : B \sqcup^A C \to Y$ that sends $\mathrm{inl}(b)$ to $h(b)$ and $\mathrm{inr}(c)$ to $k(c)$ by judgements, with a path $\beta'_{\sqcup}(a) : \mathrm{ap}_{\mathrm{rec}_{\sqcup}(h, k, G)}(\mathrm{glue}(a)) = G(a)$. The proof is that of @lem:hits-circle-rec, with $c_{\mathrm{glue}(a)}$ in place of $c_{\mathrm{loop}}$.

::: figure fig:hits-pushout {fig=f11-hits-pushout width=0.85}
The pushout of $B \xleftarrow{f} A \xrightarrow{g} C$. The type $B$ is on the left and $C$ on the right. For each $a$ in $A$ the path $\mathrm{glue}(a)$ runs from $\mathrm{inl}(f(a))$ to $\mathrm{inr}(g(a))$. Together these paths form a tube over $A$ that joins the two types.
:::

## The universal property

::: theorem thm:hits-pushout-universal (Maps out of a pushout) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $A, B, C : \mathcal{U}_i$ with $f : A \to B$ and $g : A \to C$. Let $P : B \sqcup^A C \to \mathcal{U}_j$ and $Y : \mathcal{U}_j$.

1. The map $\Phi(s) := (s \circ \mathrm{inl}, s \circ \mathrm{inr}, \lambda a.\, \mathrm{apd}_s(\mathrm{glue}(a)))$ is an equivalence from $\prod_{x : B \sqcup^A C} P(x)$ to
$$ \sum_{h : \prod_{b : B} P(\mathrm{inl}(b))} \ \sum_{k : \prod_{c : C} P(\mathrm{inr}(c))} \ \prod_{a : A} \Bigl( h(f(a)) =^P_{\mathrm{glue}(a)} k(g(a)) \Bigr). $$
2. The map $\varphi(t) := (t \circ \mathrm{inl}, t \circ \mathrm{inr}, \lambda a.\, \mathrm{ap}_t(\mathrm{glue}(a)))$ is an equivalence $(B \sqcup^A C \to Y) \simeq \mathrm{cocone}(Y)$, and $\mathrm{rec}_{\sqcup}$ is homotopic to its inverse.

Both parts use function extensionality, from the axiom for $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
Part 1. Let $\Psi(h, k, G) := \mathrm{ind}_{\sqcup}(h, k, G)$. By the rules on points and the η-rule of functions, $\Phi(\Psi(h, k, G)) \equiv (h, k, \lambda a.\, \mathrm{apd}_{\Psi(h, k, G)}(\mathrm{glue}(a)))$. Function extensionality turns the family $\beta_{\sqcup}$ into a path from the third component to $G$, and @thm:pths-sigma-paths gives a path $\Phi(\Psi(h, k, G)) = (h, k, G)$.

Let $s$ be a section and put $s' := \Psi(\Phi(s))$. We prove $s'(x) = s(x)$ by induction in the family $Q(x) := (s'(x) = s(x))$. On $\mathrm{inl}(b)$ and on $\mathrm{inr}(c)$ both sides agree by a judgement, and we take $\mathrm{refl}$. Over $\mathrm{glue}(a)$ we need a path $\mathrm{transport}^Q(\mathrm{glue}(a), \mathrm{refl}) = \mathrm{refl}$. @lem:hits-transport-sections reduces the left side to $\mathrm{apd}_{s'}(\mathrm{glue}(a))^{-1} \bullet \mathrm{apd}_s(\mathrm{glue}(a))$. The path $\beta_{\sqcup}(a)$ for $s'$ is a path $\mathrm{apd}_{s'}(\mathrm{glue}(a)) = \mathrm{apd}_s(\mathrm{glue}(a))$, and the inverse law ends this step. So we have a homotopy $s' \sim s$, and @thm:uafe-funext gives $s' = s$. Part 2 of @lem:eqvt-biinv-inverse ends part 1.

Part 2. Take the constant family $P(x) := Y$. For $h : B \to Y$ and $k : C \to Y$ let $\zeta_{h, k}$ send $G : \prod_{a : A} (h(f(a)) = k(g(a)))$ to the family $a \mapsto c_{\mathrm{glue}(a)}(h(f(a))) \bullet G(a)$. Each concatenation with a fixed path is an equivalence, as in the proof of @thm:hits-circle-universal. So @cor:uafe-pi-fibrewise makes $\zeta_{h, k}$ an equivalence, and part 1 of @thm:eqvt-total makes the map $\mathrm{tot}(\zeta)$ on the Σ-types an equivalence. The family of paths $\delta_t(\mathrm{glue}(a))$ and function extensionality give a homotopy $\Phi \sim \mathrm{tot}(\zeta) \circ \varphi$. As in part 2 of @thm:hits-circle-universal, @lem:eqvt-homotopic-equivalence and @prop:eqvt-two-of-three make $\varphi$ an equivalence. Finally, the paths $\beta'_{\sqcup}(a)$ and function extensionality give $\varphi(\mathrm{rec}_{\sqcup}(h, k, G)) = (h, k, G)$, so $\mathrm{rec}_{\sqcup}$ is homotopic to the inverse of $\varphi$.
:::

Part 2 says that a map out of a pushout is the same as a cocone. To compare two maps out we need the paths in $\mathrm{cocone}(Y)$.

::: proposition prop:hits-cocone-paths (Paths between cocones) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $(h, k, G)$ and $(h', k', G')$ be cocones with vertex $Y$. The type $(h, k, G) = (h', k', G')$ is equivalent to
$$ \sum_{H : h \sim h'} \ \sum_{K : k \sim k'} \ \prod_{a : A} \Bigl( G(a) \bullet K(g(a)) = H(f(a)) \bullet G'(a) \Bigr). $$
The equivalence sends $\mathrm{refl}$ to the triple of $\lambda b.\, \mathrm{refl}$, $\lambda c.\, \mathrm{refl}$ and $\lambda a.\, \mathrm{lu}_{G(a)}^{-1}$. The proof uses function extensionality.
:::

::: proof
Call the displayed type $R(h', k', G')$. Then $R(h, k, G)$ contains the triple of the statement, because $G(a) \bullet \mathrm{refl} \equiv G(a)$. By @thm:eqvt-fundamental-identity, from statement 2 to statement 1, it is enough to prove that the type of all $((h', k', G'), r)$ with $r : R(h', k', G')$ is contractible. Reorder its components:
$$ \sum_{(h', H)} \ \sum_{(k', K)} \ \sum_{G'} \ \prod_{a : A} \bigl( G(a) \bullet K(g(a)) = H(f(a)) \bullet G'(a) \bigr), $$
where $(h', H)$ runs over $\sum_{h'} (h \sim h')$ and $(k', K)$ over $\sum_{k'} (k \sim k')$. These two types are contractible with the centers $(h, \lambda b.\, \mathrm{refl})$ and $(k, \lambda c.\, \mathrm{refl})$, by part 2 of @lem:hits-contract-base. By part 1 of that lemma, used twice, the type is equivalent to
$$ \sum_{G'} \ \prod_{a : A} \bigl( G(a) = \mathrm{refl} \bullet G'(a) \bigr). $$
Concatenation with $\mathrm{lu}_{G'(a)}$ is an equivalence for each $a$, so by @cor:uafe-pi-fibrewise and @thm:eqvt-total this type is equivalent to $\sum_{G'} \prod_{a : A} (G(a) = G'(a))$. That type is contractible by part 2 of @lem:hits-contract-base. A type equivalent to a contractible type is contractible.
:::

With part 2 of @thm:hits-pushout-universal and @thm:eqvt-ap-equivalence, this gives a test for two maps $t, t'$ out of a pushout to be equal. It is enough to give $H(b) : t(\mathrm{inl}(b)) = t'(\mathrm{inl}(b))$, $K(c) : t(\mathrm{inr}(c)) = t'(\mathrm{inr}(c))$ and, for each $a$, a path $\mathrm{ap}_t(\mathrm{glue}(a)) \bullet K(g(a)) = H(f(a)) \bullet \mathrm{ap}_{t'}(\mathrm{glue}(a))$. A homotopy $t \sim t'$ needs the same data. Here is why. By induction, a homotopy is given by $H$, $K$ and paths over $\mathrm{glue}(a)$ in the family $x \mapsto t(x) = t'(x)$. By part 1 of @thm:pths-transport-paths such a path over $\mathrm{glue}(a)$ is a path $\mathrm{ap}_t(\mathrm{glue}(a))^{-1} \bullet H(f(a)) \bullet \mathrm{ap}_{t'}(\mathrm{glue}(a)) = K(g(a))$, and the inverse laws turn it into the square above. Later proofs use this form of induction for homotopies.

::: example ex:hits-two-poles (Two paths from pole to pole)
Take $A := \mathbf{2}$ and $B := C := \mathbf{1}$, with the only maps $\mathbf{2} \to \mathbf{1}$. The pushout $\mathbf{1} \sqcup^{\mathbf{2}} \mathbf{1}$ has two points $n := \mathrm{inl}(\star)$ and $s := \mathrm{inr}(\star)$, and two paths $\mathrm{glue}(0_{\mathbf{2}}), \mathrm{glue}(1_{\mathbf{2}}) : n = s$. So it is the ring glued from two sticks of @sec:hits-opening. The concatenation $\mathrm{glue}(1_{\mathbf{2}}) \bullet \mathrm{glue}(0_{\mathbf{2}})^{-1}$ is a loop at $n$. A map $h : \mathbf{1} \to Y$ is a point of $Y$ by part 2 of @prop:uafe-universal, and a family of paths over $\mathbf{2}$ is a pair of paths. So the theorem gives
$$ (\mathbf{1} \sqcup^{\mathbf{2}} \mathbf{1} \to Y) \ \simeq \ \sum_{y_1 : Y} \sum_{y_2 : Y} \bigl( (y_1 = y_2) \times (y_1 = y_2) \bigr). $$
A map out is two points with two paths between them. @thm:hits-circle-suspension shows that this type is the circle.
:::

## Equivalent spans

An equivalence of spans from $B \xleftarrow{f} A \xrightarrow{g} C$ to $B' \xleftarrow{f'} A' \xrightarrow{g'} C'$ consists of three equivalences $\alpha : A \simeq A'$, $\beta : B \simeq B'$ and $\gamma : C \simeq C'$, and two homotopies
$$ H : \prod_{a : A} \beta(f(a)) = f'(\alpha(a)), \qquad K : \prod_{a : A} \gamma(g(a)) = g'(\alpha(a)). $$
The homotopies say that the two squares of the diagram commute up to paths.

::: proposition prop:hits-pushout-equivalence (Equivalent spans have equivalent pushouts) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $(\alpha, \beta, \gamma, H, K)$ be an equivalence of spans between spans of $\mathcal{U}_i$. Then there is an equivalence $B \sqcup^A_{f, g} C \simeq B' \sqcup^{A'}_{f', g'} C'$. The proof uses the axiom for $\mathcal{U}_i$.
:::

::: proof
We fix the first span and prove the statement for all second spans, by three equivalence inductions and two inductions on homotopies.

Let $M(A', \alpha)$ be the type of functions that take $B', \beta, C', \gamma, f', g', H, K$ as above and give an equivalence of the two pushouts. It is a type of $\mathcal{U}_{i+1}$, since it quantifies over $B', C' : \mathcal{U}_i$. By @thm:uafe-equivalence-induction for $A : \mathcal{U}_i$, with the motive $M$ in $\mathcal{U}_{i+1}$, it is enough to give an element of $M(A, \mathrm{id}_A)$. In the same way, equivalence induction on $\beta$ and then on $\gamma$ reduces the task to $\beta := \mathrm{id}_B$ and $\gamma := \mathrm{id}_C$. Each use needs the axiom for $\mathcal{U}_i$.

Now $\mathrm{id}_B(f(a)) \equiv f(a)$ and $f'(\mathrm{id}_A(a)) \equiv f'(a)$. So $H$ is a homotopy $f \sim f'$ between maps $A \to B$, and $K$ is a homotopy $g \sim g'$. The type $\sum_{f' : A \to B} (f \sim f')$ is contractible by part 2 of @lem:hits-contract-base, with the center $(f, \lambda a.\, \mathrm{refl})$. So statement 3 of @thm:eqvt-fundamental-identity gives induction on the pair $(f', H)$: it is enough to treat $f' :\equiv f$ and $H :\equiv \lambda a.\, \mathrm{refl}$. The same holds for $(g', K)$. In this last case the two spans are the same, and the identity of $B \sqcup^A_{f, g} C$ is the equivalence we need.
:::

The proof gives an equivalence, but its values are known only up to paths. When the formula matters, we give the map by recursion, as in @sec:hits-join-spheres.

## Coequalizers

Let $f, g : E \to A$. Their coequalizer adds to $A$ a path from $f(e)$ to $g(e)$ for each $e : E$. It is a pushout. Let $[f, g] : E + E \to A$ be the map with $[f, g](\mathrm{inl}(e)) := f(e)$ and $[f, g](\mathrm{inr}(e)) := g(e)$, and let $\nabla : E + E \to E$ be the fold map, with $\nabla(\mathrm{inl}(e)) := e$ and $\nabla(\mathrm{inr}(e)) := e$.

::: definition def:hits-coequalizer (The coequalizer) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
The coequalizer of $f, g : E \to A$ is the pushout of the span
$$ A \xleftarrow{[f, g]} E + E \xrightarrow{\nabla} E. $$
We write it $\mathrm{coeq}(f, g)$, put $\iota := \mathrm{inl} : A \to \mathrm{coeq}(f, g)$, and let $\kappa(e) := \mathrm{glue}(\mathrm{inl}(e)) \bullet \mathrm{glue}(\mathrm{inr}(e))^{-1}$, a path $\iota(f(e)) = \iota(g(e))$.
:::

::: proposition prop:hits-coequalizer-universal (Maps out of a coequalizer) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
For $Y : \mathcal{U}_j$ the map $t \mapsto (t \circ \iota, \lambda e.\, \mathrm{ap}_t(\kappa(e)))$ is an equivalence
$$ (\mathrm{coeq}(f, g) \to Y) \ \simeq \ \sum_{h : A \to Y} \prod_{e : E} \bigl( h(f(e)) = h(g(e)) \bigr). $$
:::

::: proof
Call the map $\chi$ and the right side $D_0(Y)$. Define $\rho : D_0(Y) \to \mathrm{cocone}(Y)$ by $\rho(h, w) := (h, h \circ g, G_w)$, where $G_w(\mathrm{inl}(e)) := w(e)$ and $G_w(\mathrm{inr}(e)) := \mathrm{refl}_{h(g(e))}$. We prove that $\rho$ is an equivalence and that $\rho \circ \chi$ is homotopic to the map $\varphi$ of part 2 of @thm:hits-pushout-universal. Then @lem:eqvt-homotopic-equivalence and @prop:eqvt-two-of-three make $\chi$ an equivalence.

First, $\rho$. By @cor:uafe-universal-dependent a family of paths over $E + E$ is a pair of families over $E$. So $\mathrm{cocone}(Y)$ is equivalent to the type of $(h, k, w, v)$ with $w : \prod_e (h(f(e)) = k(e))$ and $v : \prod_e (h(g(e)) = k(e))$. Under this equivalence $\rho(h, w)$ goes to $(h, h \circ g, w, \lambda e.\, \mathrm{refl})$. For a fixed $h$, the pairs $(k, v)$ form a contractible type with the center $(h \circ g, \lambda e.\, \mathrm{refl})$, by part 2 of @lem:hits-contract-base. So part 1 of the lemma says that inserting this center is an equivalence, and with @thm:eqvt-total over $h$ the map $\rho$ is an equivalence.

Second, the homotopy. Let $t : \mathrm{coeq}(f, g) \to Y$. We compare $\rho(\chi(t)) = (t \circ \iota, t \circ \iota \circ g, G)$ with $\varphi(t) = (t \circ \iota, t \circ \mathrm{inr}, \lambda z.\, \mathrm{ap}_t(\mathrm{glue}(z)))$ by @prop:hits-cocone-paths. Take $H(a) := \mathrm{refl}$ and $K(e) := \mathrm{ap}_t(\mathrm{glue}(\mathrm{inr}(e)))$. At $z \equiv \mathrm{inr}(e)$ the square asks for $\mathrm{refl} \bullet K(e) = \mathrm{refl} \bullet K(e)$, and $\mathrm{refl}$ is such a path. At $z \equiv \mathrm{inl}(e)$ it asks for
$$ \mathrm{ap}_t(\kappa(e)) \bullet \mathrm{ap}_t(\mathrm{glue}(\mathrm{inr}(e))) = \mathrm{refl} \bullet \mathrm{ap}_t(\mathrm{glue}(\mathrm{inl}(e))). $$
Parts 1 and 2 of @prop:pths-ap-laws, the inverse law and $\mathrm{lu}$ give this path.
:::

So a map out of $\mathrm{coeq}(f, g)$ is a map $h$ out of $A$ with a path $h(f(e)) = h(g(e))$ for each $e$. @sec:hits-flattening uses the coequalizer of $\mathrm{id}_X$ and an equivalence $X \simeq X$.

::: corollary cor:hits-coequalizer-induction (Induction on a coequalizer) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $P : \mathrm{coeq}(f, g) \to \mathcal{U}_j$, let $b : \prod_{a : A} P(\iota(a))$, and let $\ell(e) : b(f(e)) =^P_{\kappa(e)} b(g(e))$ for each $e : E$. Then there is a section $s$ of $P$ with $s(\iota(a)) \equiv b(a)$.
:::

::: proof
For $e : E$ write $p := \mathrm{glue}(\mathrm{inl}(e))$ and $q := \mathrm{glue}(\mathrm{inr}(e))$. Then $p : \iota(f(e)) = \mathrm{inr}(e)$, $q : \iota(g(e)) = \mathrm{inr}(e)$ and $\kappa(e) \equiv p \bullet q^{-1}$. We use induction on the pushout. On $\mathrm{inl}(a)$ take $b(a)$, and on $\mathrm{inr}(e)$ take $\mathrm{transport}^P(q, b(g(e)))$. We give the family of paths over $E + E$ by cases. Over $q$ we need a path $\mathrm{transport}^P(q, b(g(e))) = \mathrm{transport}^P(q, b(g(e)))$, and we take $\mathrm{refl}$.

Over $p$ we need a path $\mathrm{transport}^P(p, b(f(e))) = \mathrm{transport}^P(q, b(g(e)))$. The groupoid laws give a path $p = \kappa(e) \bullet q$, since $p \bullet q^{-1} \bullet q = p$. Apply $\mathrm{ap}$ of the function $r \mapsto \mathrm{transport}^P(r, b(f(e)))$ to it. This gives a path from the left side to $\mathrm{transport}^P(\kappa(e) \bullet q, b(f(e)))$. Part 1 of @prop:pths-transport-laws takes this to $\mathrm{transport}^P(q, \mathrm{transport}^P(\kappa(e), b(f(e))))$. Last, $\mathrm{ap}$ of $\mathrm{transport}^P(q, -)$ on $\ell(e)$ gives a path to the right side. The section $s$ from the induction sends $\iota(a) \equiv \mathrm{inl}(a)$ to $b(a)$ by a judgement.
:::

::: check chk:hits-pushouts

1. Write the cocone type for the span $\mathbf{1} \leftarrow A \rightarrow \mathbf{1}$, and simplify it with @prop:uafe-universal.
2. In @prop:hits-cocone-paths, why is the square $G(a) \bullet K(g(a)) = H(f(a)) \bullet G'(a)$, and not $G(a) = G'(a)$?
3. Let $E := \mathbf{1}$ and $f, g : \mathbf{1} \to A$ pick the points $a_1$ and $a_2$. What does a map out of $\mathrm{coeq}(f, g)$ consist of?
:::
