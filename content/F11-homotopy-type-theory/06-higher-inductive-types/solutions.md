---
title: Solutions
---

## Check yourself

::: answer chk:hits-opening
1. Take two points $x, y$ and two paths $p, q : x = y$. The loop $p \bullet q^{-1}$ at $x$ goes once around the ring: out along the first stick and back along the second.
2. The loops $a \bullet b$ and $b \bullet a$. They have the same pieces in the other order.
3. We give a point $a : A$ and a loop $p : a = a$. Then $f(\mathrm{base}) \equiv a$, and $\mathrm{ap}_f(\mathrm{loop})$ must be equal to $p$. This equality is a path, not a judgement.
:::

::: answer chk:hits-circle
1. Put $s := \mathrm{ind}_{S^1}(0_{\mathbf{2}}, c_{\mathrm{loop}}(0_{\mathbf{2}}))$. Then $\beta_{S^1}(0_{\mathbf{2}}, c_{\mathrm{loop}}(0_{\mathbf{2}})) : \mathrm{apd}_s(\mathrm{loop}) = c_{\mathrm{loop}}(0_{\mathbf{2}})$. Both sides lie in the type $\mathrm{transport}^{x \mapsto \mathbf{2}}(\mathrm{loop}, 0_{\mathbf{2}}) = 0_{\mathbf{2}}$.
2. Let $k := \lambda x.\, \mathrm{base}$. Then $\varphi(f) \equiv (\mathrm{base}, \mathrm{ap}_f(\mathrm{loop}))$ and $\varphi(k) \equiv (\mathrm{base}, \mathrm{ap}_k(\mathrm{loop}))$. The path $\beta'_{S^1}(\mathrm{base}, \mathrm{refl})$ and @exr:pths-ap-const connect both second components with $\mathrm{refl}_{\mathrm{base}}$. So @thm:pths-sigma-paths gives $\varphi(f) = \varphi(k)$. Since $\varphi$ is an equivalence, @thm:eqvt-ap-equivalence turns this into a path $f = k$.
3. In $\mathbf{2}$ every loop is equal to $\mathrm{refl}$, since $\mathbf{2}$ has decidable equality and so it is a set in the sense of Chapter 5. A map into $\mathbf{2}$ sends $\mathrm{loop}$ to a loop that is equal to $\mathrm{refl}$, so it cannot tell $\mathrm{loop}$ from $\mathrm{refl}$. The universe $\mathcal{U}_0$ has the loop $\mathrm{ua}(\mathrm{exch})$, which differs from $\mathrm{refl}$.
:::

::: answer chk:hits-pushouts
1. It is $\sum_{h : \mathbf{1} \to Y} \sum_{k : \mathbf{1} \to Y} \prod_{a : A} (h(\star) = k(\star))$. Part 2 of @prop:uafe-universal replaces $h$ and $k$ with points, and gives $\sum_{n : Y} \sum_{s : Y} (A \to (n = s))$. This is part 2 of @prop:hits-suspension-maps.
2. The paths $G(a) : h(f(a)) = k(g(a))$ and $G'(a) : h'(f(a)) = k'(g(a))$ have different ends, so the type $G(a) = G'(a)$ is not defined. The homotopies $H$ and $K$ connect the ends. Both sides of the square are paths $h(f(a)) = k'(g(a))$.
3. A map $h : A \to Y$ and one path $h(a_1) = h(a_2)$. A family of paths over $\mathbf{1}$ is one path, by @cor:uafe-universal-dependent. So $\mathrm{coeq}(f, g)$ adds to $A$ one path from $a_1$ to $a_2$.
:::

::: answer chk:hits-suspensions
1. Let $t := \mathrm{rec}_{\sqcup}(\lambda u.\, \star, \lambda u.\, \star, \lambda a.\, \mathrm{refl}_\star)$, a map $\Sigma A \to \mathbf{1}$. Then $\mathrm{merid}(a)$ goes to $\mathrm{ap}_t(\mathrm{merid}(a)) : \star = \star$, which is equal to $\mathrm{refl}_\star$ by $\beta'_{\sqcup}(a)$. The data are $(\star, \star, \lambda a.\, \mathrm{refl}_\star)$. Each map $\Sigma A \to \mathbf{1}$ has data equal to these, since $\mathbf{1}$ is contractible and its paths are equal to $\mathrm{refl}$.
2. Concatenation is defined by induction on its second path, so $p \bullet \mathrm{refl} \equiv p$, but $\mathrm{refl} \bullet p$ is not $p$ by a judgement. For $t \equiv 1_{\mathbf{2}}$ the term $\mathrm{refl}$ stands on the left, and $\mathrm{lu}$ removes it. For $t \equiv 0_{\mathbf{2}}$ the term $\mathrm{merid}(1_{\mathbf{2}}) \bullet \mathrm{merid}(0_{\mathbf{2}})^{-1} \bullet \mathrm{merid}(0_{\mathbf{2}})$ groups to the left. The inverse law applies to the last two factors, so we first regroup them by associativity.
3. The loop is $f_0^{-1} \bullet \mathrm{ap}_f(\sigma(a_0)) \bullet f_0 \equiv \mathrm{refl} \bullet \mathrm{ap}_f(\sigma(a_0))$. The inverse law gives $\sigma(a_0) = \mathrm{refl}_{\mathrm{N}}$, and $\mathrm{ap}_f$ of $\mathrm{refl}$ is $\mathrm{refl}$. With $\mathrm{lu}$ the loop is equal to $\mathrm{refl}_{b_0}$, as a pointed map into $\Omega(B, b_0)$ needs.
:::

::: answer chk:hits-joins
1. The points are $\mathrm{inl}(0_{\mathbf{2}})$, $\mathrm{inl}(1_{\mathbf{2}})$, $\mathrm{inr}(0_{\mathbf{2}})$ and $\mathrm{inr}(1_{\mathbf{2}})$. The four paths are $\mathrm{glue}(i, j) : \mathrm{inl}(i) = \mathrm{inr}(j)$. The graph is a square: each $\mathrm{inl}$ vertex is joined to both $\mathrm{inr}$ vertices.
2. It is $\sum_{h : A \to Y} \sum_{k : B \to Y} \prod_{z : \mathbf{1}} (h(a_0) = k(b_0))$. Here $h(f(z)) \equiv h(a_0)$, since $f$ is the constant map $\lambda z.\, a_0$.
3. The points are $\mathrm{inl}(\star)$ and $\mathrm{inr}(a)$ for $a : A$. The paths are $\mathrm{glue}(a) : \mathrm{inl}(\star) = \mathrm{inr}(a)$. This is a cone on $A$, and each point is joined to the tip. It is contractible, by @exr:hits-cofiber-unit.
:::

::: answer chk:hits-yoneda
1. $r : X' \to X$, $s : X \to X'$, $s \circ r : X' \to X'$ and $r \circ s : X \to X$.
2. The proof uses $e_Y$ for $Y := X$ to get $r := e_X(\mathrm{id}_X)$, and for $Y := X'$ to get $s$. If $Y$ runs over a universe that does not contain $X$ and $X'$, these two steps are not allowed.
3. Take $X := \mathbf{2}$ and $\alpha_Y(f) := (f(0_{\mathbf{2}}), f(1_{\mathbf{2}}))$. This is an equivalence: the inverse sends $(y_1, y_2)$ to the map given by induction on $\mathbf{2}$, and function extensionality gives one homotopy. Then $\alpha_Z(h \circ f) \equiv (h(f(0_{\mathbf{2}})), h(f(1_{\mathbf{2}}))) \equiv D(h)(\alpha_Y(f))$, so $\mathrm{refl}$ is the path of the condition.
:::

::: answer chk:hits-flattening
1. The rule of induction of a pushout allows families in any universe $\mathcal{U}_j$. A map into $\mathcal{U}_i$ is a section of the constant family with value $\mathcal{U}_i$, and $\mathcal{U}_i$ is a type of $\mathcal{U}_{i+1}$. So we use the rule with $j := i + 1$.
2. First $\mathrm{transport}^P(\mathrm{glue}(a), u) = \mathrm{transport}^{X \mapsto X}(\mathrm{ap}_P(\mathrm{glue}(a)), u)$, by part 3 of @prop:pths-transport-laws. Then $\mathrm{ap}$ of $q \mapsto \mathrm{transport}^{X \mapsto X}(q, u)$ on $\pi(a)$, the rule on paths $\beta'_{\sqcup}(a)$ of $P$. Last, $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(e_a), u) = e_a(u)$, the computation rule of univalence in part 1 of @lem:uafe-transport-ua.
3. The total space is equivalent to $\mathrm{coeq}(\mathrm{id}_{\mathbf{2}}, \mathrm{exch})$. It has the points $\iota(0_{\mathbf{2}})$ and $\iota(1_{\mathbf{2}})$, and the paths $\kappa(0_{\mathbf{2}}) : \iota(0_{\mathbf{2}}) = \iota(1_{\mathbf{2}})$ and $\kappa(1_{\mathbf{2}}) : \iota(1_{\mathbf{2}}) = \iota(0_{\mathbf{2}})$. So it is a ring glued from two sticks, as in @ex:hits-two-poles. In the picture it is a circle that runs twice around the base circle.
:::

::: answer chk:hits-join-spheres
1. Based path induction on $q : j(x) = y$ fixes the start $j(x)$, and the motive must hold for all ends with all paths to them. With $y$ fixed, $q$ cannot be replaced with $\mathrm{refl}$, since $j(x)$ and $y$ are different terms. The statement holds for all $y : V$, so we may let $y$ vary.
2. The components are $\mathrm{N} : \Sigma(A * B)$, $\mathrm{S} : \Sigma(A * B)$, $\lambda a.\, \mathrm{merid}(\mathrm{inl}(a)) : A \to (\mathrm{N} = \mathrm{S})$, $\lambda b.\, \mathrm{merid}(\mathrm{inr}(b)) : B \to (\mathrm{N} = \mathrm{S})$, and $\lambda a.\, \lambda b.\, \mathrm{ap}_{\mathrm{merid}}(\mathrm{glue}(a, b))$ of the type $\prod_{a : A} \prod_{b : B} (\mathrm{merid}(\mathrm{inl}(a)) = \mathrm{merid}(\mathrm{inr}(b)))$.
3. The first and the third steps use univalence, through @prop:hits-pushout-equivalence. The first moves $S^1 \simeq \Sigma \mathbf{2}$ into a join, and the third applies $\Sigma$ to $\Sigma S^1 \simeq \mathbf{2} * S^1$. That proposition uses equivalence induction, which needs the axiom for $\mathcal{U}_0$. The second step uses only function extensionality.
:::

::: answer chk:hits-known
1. The rule on $\mathrm{loop}$, the path $\beta_{S^1}(b, \ell)$ of @def:hits-circle. In cubical type theory $\mathrm{apd}_{\mathrm{ind}_{S^1}(b, \ell)}(\mathrm{loop}) \equiv \ell$ holds by a judgement.
2. It is a theorem about topological spaces, points and open sets. @thm:hits-circle-suspension is a theorem about types, maps and paths, proved from the rules. A model can read types as spaces, but a fact about one model gives no proof from the rules.
:::

## Exercises

::: solution exr:hits-circle-double
Put $d := \mathrm{rec}_{S^1}(\mathrm{base}, \mathrm{loop} \bullet \mathrm{loop})$, by @lem:hits-circle-rec. Then $d(\mathrm{base}) \equiv \mathrm{base}$, and $\beta'_{S^1}(\mathrm{base}, \mathrm{loop} \bullet \mathrm{loop}) : \mathrm{ap}_d(\mathrm{loop}) = \mathrm{loop} \bullet \mathrm{loop}$. Now there are paths
$$ \mathrm{ap}_d(\mathrm{loop}^{-1}) = \mathrm{ap}_d(\mathrm{loop})^{-1} = (\mathrm{loop} \bullet \mathrm{loop})^{-1} = \mathrm{loop}^{-1} \bullet \mathrm{loop}^{-1}. $$
The first is part 2 of @prop:pths-ap-laws. The second is $\mathrm{ap}$ of the function $q \mapsto q^{-1}$ on $\beta'_{S^1}$. The third is @exr:pths-inverse-concat.
:::

::: solution exr:hits-suspension-small
The type $\Sigma \mathbf{0}$. Define $\varphi : \Sigma \mathbf{0} \to \mathbf{2}$ by recursion, with $\mathrm{N} \mapsto 0_{\mathbf{2}}$ and $\mathrm{S} \mapsto 1_{\mathbf{2}}$. The family of paths over $\mathbf{0}$ is given by the eliminator of $\mathbf{0}$. Define $\psi : \mathbf{2} \to \Sigma \mathbf{0}$ by induction, with $0_{\mathbf{2}} \mapsto \mathrm{N}$ and $1_{\mathbf{2}} \mapsto \mathrm{S}$. Then $\varphi(\psi(t)) \equiv t$ in both cases of $t$, so induction on $t$ gives a homotopy with the value $\mathrm{refl}$. For $\psi(\varphi(x)) = x$ we use induction on $\Sigma \mathbf{0}$. On $\mathrm{N}$ and on $\mathrm{S}$ both sides agree by a judgement, and we take $\mathrm{refl}$. The paths over $\mathrm{merid}(a)$ for $a : \mathbf{0}$ come from the eliminator of $\mathbf{0}$. Part 2 of @lem:eqvt-biinv-inverse gives $\Sigma \mathbf{0} \simeq \mathbf{2}$.

The type $\Sigma \mathbf{1}$. The center is $\mathrm{N}$. We build $K : \prod_{x : \Sigma \mathbf{1}} (\mathrm{N} = x)$ by induction. Put $K(\mathrm{N}) := \mathrm{refl}_{\mathrm{N}}$ and $K(\mathrm{S}) := \mathrm{merid}(\star)$. Over $\mathrm{merid}(a)$ we need a path $\mathrm{transport}^{x \mapsto \mathrm{N} = x}(\mathrm{merid}(a), \mathrm{refl}) = \mathrm{merid}(\star)$, and by induction on $a : \mathbf{1}$ we may take $a \equiv \star$. The left side is $\mathrm{refl} \bullet \mathrm{merid}(\star)$ by part 2 of @thm:pths-transport-paths, and $\mathrm{lu}$ takes it to $\mathrm{merid}(\star)$.
:::

::: solution exr:hits-pushout-empty
Write $X$ for the pushout of $B \leftarrow \mathbf{0} \rightarrow C$. Define $\varphi : X \to B + C$ by recursion, with $\mathrm{inl}(b) \mapsto \mathrm{inl}(b)$ and $\mathrm{inr}(c) \mapsto \mathrm{inr}(c)$. The family of paths over $\mathbf{0}$ comes from the eliminator of $\mathbf{0}$. Define $\psi : B + C \to X$ by induction on the sum, with the same formulas. Then $\varphi(\psi(z)) \equiv z$ in both cases of $z$, so induction on $z$ gives a homotopy. For $\psi(\varphi(x)) = x$ we use induction on $X$. On $\mathrm{inl}(b)$ and on $\mathrm{inr}(c)$ both sides agree by a judgement, and we take $\mathrm{refl}$. The paths over $\mathrm{glue}(a)$ for $a : \mathbf{0}$ come from the eliminator of $\mathbf{0}$. Part 2 of @lem:eqvt-biinv-inverse ends the proof, which uses no axiom.
:::

::: solution exr:hits-pushout-identity
Write $X := B \sqcup^A_{f, \mathrm{id}} A$, a type of $\mathcal{U}_i$. For $Y : \mathcal{U}_i$ let $\rho_Y(t) := t \circ \mathrm{inl}$, a map $(X \to Y) \to (B \to Y)$. We first prove that $\rho_Y$ is an equivalence.

The map $\rho_Y$ is the map $\varphi$ of part 2 of @thm:hits-pushout-universal, followed by the projection $(h, k, G) \mapsto h$. Here
$$ \mathrm{cocone}(Y) \equiv \sum_{h : B \to Y} \ \sum_{k : A \to Y} \ \prod_{a : A} \bigl( h(f(a)) = k(a) \bigr). $$
For a fixed $h$, the pairs $(k, G)$ form a contractible type, by part 2 of @lem:hits-contract-base with $E := A$, the constant family with value $Y$ and $u := h \circ f$. The first projection of a Σ-type with contractible fibers is an equivalence, by @prop:eqvt-fibre-projection and part 2 of @thm:eqvt-contractible-fibres. So $\rho_Y$ is a composite of two equivalences.

Now apply @lem:hits-yoneda with $X' := B$ and $e_Y := \rho_Y$. Naturality holds by a judgement, since $h \circ \rho_Y(t) \equiv h \circ t \circ \mathrm{inl} \equiv \rho_Z(h \circ t)$. In the proof of the lemma, $r := e_X(\mathrm{id}_X) \equiv \mathrm{inl}$, and $r$ is an inverse of $s$ with two homotopies. So $\mathrm{inl}$ has an inverse with two homotopies, and it is an equivalence by part 2 of @lem:eqvt-biinv-inverse. The proof uses function extensionality for $\mathcal{U}_i$.
:::

::: solution exr:hits-join-small
The join $A * \mathbf{0}$ is the pushout of $A \leftarrow A \times \mathbf{0} \rightarrow \mathbf{0}$. Define $\varphi : A * \mathbf{0} \to A$ by recursion, with $\mathrm{inl}(a) \mapsto a$. The values on $\mathrm{inr}(z)$ and the paths over $\mathrm{glue}(a, z)$ come from the eliminator of $\mathbf{0}$ on $z$. Let $\psi := \mathrm{inl} : A \to A * \mathbf{0}$. Then $\varphi(\psi(a)) \equiv a$. For $\psi(\varphi(x)) = x$ we use induction on the join: $\mathrm{refl}$ on $\mathrm{inl}(a)$, and the eliminator of $\mathbf{0}$ on $\mathrm{inr}(z)$ and over $\mathrm{glue}(a, z)$. So $A * \mathbf{0} \simeq A$.

The join $A * \mathbf{1}$ has the center $\mathrm{inr}(\star)$. We build $K : \prod_x (\mathrm{inr}(\star) = x)$ by induction. Put $K(\mathrm{inl}(a)) := \mathrm{glue}(a, \star)^{-1}$, and $K(\mathrm{inr}(u)) := \mathrm{refl}$ by induction on $u : \mathbf{1}$. Over $\mathrm{glue}(a, u)$ we use induction on $u$, and we need
$$ \mathrm{transport}^{x \mapsto \mathrm{inr}(\star) = x}(\mathrm{glue}(a, \star), \mathrm{glue}(a, \star)^{-1}) = \mathrm{refl}. $$
By part 2 of @thm:pths-transport-paths the left side is $\mathrm{glue}(a, \star)^{-1} \bullet \mathrm{glue}(a, \star)$, and the inverse law ends the proof.
:::

::: solution exr:hits-cofiber-unit
The cofiber of $!_A$ is the pushout of the span $\mathbf{1} \leftarrow A \rightarrow \mathbf{1}$ with the map $!_A$ on both sides. This is the span of @def:hits-suspension, so $C_{!_A}$ and $\Sigma A$ are the same type by definition.

The cofiber of $\mathrm{id}_A$ is $\mathbf{1} \sqcup^A_{!_A, \mathrm{id}} A$. By @exr:hits-pushout-identity with $f := !_A$, the map $\mathrm{inl} : \mathbf{1} \to C_{\mathrm{id}_A}$ is an equivalence. So $C_{\mathrm{id}_A}$ is a retract of the contractible type $\mathbf{1}$, and it is contractible by @prop:eqvt-retract-contractible.
:::

::: solution exr:hits-wedge-maps
The left side is $\sum_{t : A \vee B \to C} (t(\mathrm{inl}(a_0)) = c_0)$. Part 2 of @prop:hits-joins-maps sends $t$ to $(h, k, G)$ with $h \equiv t \circ \mathrm{inl}$, so $t(\mathrm{inl}(a_0)) \equiv h(a_0)$. With part 1 of @prop:eqvt-type-formers and @thm:eqvt-adjointify the left side is equivalent to the type of tuples $(h, k, G, h_0)$ with
$$ h : A \to C, \quad k : B \to C, \quad G : h(a_0) = k(b_0), \quad h_0 : h(a_0) = c_0. $$
The right side is the type of pairs $((h, h_0), (k, k_0))$ with $k_0 : k(b_0) = c_0$. Define
$$ \mu(h, k, G, h_0) := \bigl((h, h_0), (k, G^{-1} \bullet h_0)\bigr), \qquad \nu((h, h_0), (k, k_0)) := (h, k, h_0 \bullet k_0^{-1}, h_0). $$
Then $\nu(\mu(h, k, G, h_0)) \equiv (h, k, h_0 \bullet (G^{-1} \bullet h_0)^{-1}, h_0)$. By @exr:pths-inverse-concat, the law $(q^{-1})^{-1} = q$, associativity and the inverse law, $h_0 \bullet (G^{-1} \bullet h_0)^{-1} = h_0 \bullet h_0^{-1} \bullet G = G$. In the same way $\mu(\nu(\ldots))$ has the last component $(h_0 \bullet k_0^{-1})^{-1} \bullet h_0 = k_0 \bullet h_0^{-1} \bullet h_0 = k_0$. With @thm:pths-sigma-paths these give two homotopies, and part 2 of @lem:eqvt-biinv-inverse ends the proof. It uses function extensionality, through @prop:hits-joins-maps.
:::

::: solution exr:hits-interval-funext
1. The type $I$ is the pushout of $\mathbf{1} \leftarrow \mathbf{1} \rightarrow \mathbf{1}$, which is $\Sigma \mathbf{1}$ by @def:hits-suspension, with $0 \equiv \mathrm{N}$, $1 \equiv \mathrm{S}$ and $\mathrm{seg} \equiv \mathrm{merid}(\star)$. It is contractible by @exr:hits-suspension-small.
2. For $x : A$ put $k_x := \mathrm{rec}_{\sqcup}(\lambda u.\, f(x), \lambda u.\, g(x), \lambda u.\, H(x)) : I \to B$. The rules on points give $k_x(0) \equiv f(x)$ and $k_x(1) \equiv g(x)$. Put $k(i) := \lambda x.\, k_x(i)$, a map $I \to (A \to B)$. Then $k(0) \equiv \lambda x.\, f(x) \equiv f$ by the η-rule, and $k(1) \equiv g$. So $\mathrm{ap}_k(\mathrm{seg})$ is a path $f = g$. The construction uses only the rules of $I$, so it needs no function extensionality and no univalence.

Its image under $\mathrm{happly}$ is $H$. Indeed $\mathrm{happly}(q)(x) = \mathrm{ap}_{\lambda h.\, h(x)}(q)$ by path induction on $q$. Part 3 of @prop:pths-ap-laws gives $\mathrm{ap}_{\lambda h.\, h(x)}(\mathrm{ap}_k(\mathrm{seg})) = \mathrm{ap}_{k_x}(\mathrm{seg})$, since the composite of $k$ and $\lambda h.\, h(x)$ is $k_x$ by judgements. Then $\beta'_{\sqcup}(\star)$ gives $H(x)$.
:::

::: solution exr:hits-pushout-cobase
Write $X := B \sqcup^A C$ in $\mathcal{U}_i$. For $Y : \mathcal{U}_i$ the map $t \mapsto t \circ \mathrm{inr}$ is $\varphi$ of part 2 of @thm:hits-pushout-universal, followed by the projection $(h, k, G) \mapsto k$ after a reordering. Fix $k : C \to Y$. The fiber is
$$ \sum_{h : B \to Y} \ \prod_{a : A} \bigl( h(f(a)) = k(g(a)) \bigr). $$
The map $h \mapsto h \circ f$ is an equivalence $(B \to Y) \simeq (A \to Y)$, by @cor:uafe-precompose with a constant family. By part 1 of @prop:eqvt-type-formers and @thm:eqvt-adjointify, the fiber is equivalent to $\sum_{h' : A \to Y} \prod_{a : A} (h'(a) = k(g(a)))$. Path inversion, @cor:uafe-pi-fibrewise and @thm:eqvt-total turn this into $\sum_{h'} \prod_{a} (k(g(a)) = h'(a))$. This type is contractible by part 2 of @lem:hits-contract-base with $u := k \circ g$. So the projection is an equivalence, and so is $t \mapsto t \circ \mathrm{inr}$.

The rest is the argument of @exr:hits-pushout-identity with $\mathrm{inr}$ in place of $\mathrm{inl}$. @lem:hits-yoneda with $X' := C$ and $e_Y(t) := t \circ \mathrm{inr}$ has naturality by a judgement, and its map $r$ is $\mathrm{inr}$. So $\mathrm{inr}$ is an equivalence. The proof uses function extensionality for $\mathcal{U}_i$.
:::

::: solution exr:hits-circle-families
First part. By part 2 of @thm:hits-circle-universal with $A := \mathcal{U}_i$ and $j := i + 1$, the map $F \mapsto (F(\mathrm{base}), \mathrm{ap}_F(\mathrm{loop}))$ is an equivalence $(S^1 \to \mathcal{U}_i) \simeq \sum_{X : \mathcal{U}_i} (X = X)$. The univalence axiom for $\mathcal{U}_i$ makes $\mathrm{ua}$ an equivalence $(X \simeq X) \to (X = X)$ for each $X$. By part 1 of @thm:eqvt-total, $\mathrm{tot}(\mathrm{ua})$ is an equivalence $\sum_X (X \simeq X) \simeq \sum_X (X = X)$. The composite of the first map with an inverse of $\mathrm{tot}(\mathrm{ua})$ is the equivalence we need. Its inverse sends $(X, e)$ to a map equal to $\mathrm{rec}_{S^1}(X, \mathrm{ua}(e)) \equiv P_{(X, e)}$.

Second part. Write $P := P_{(X, e)}$. By part 1 of @thm:hits-circle-universal the sections of $P$ are equivalent to $\sum_{x : X} (x =^P_{\mathrm{loop}} x)$, that is, to the pairs of $x$ and a path $\mathrm{transport}^P(\mathrm{loop}, x) = x$. As for $\tau_a(u)$ in @sec:hits-flattening, with $\beta'_{S^1}(X, \mathrm{ua}(e))$ in place of $\pi(a)$, there is a path $\tau(x) : \mathrm{transport}^P(\mathrm{loop}, x) = e(x)$. The map $q \mapsto \tau(x)^{-1} \bullet q$ is an equivalence $(\mathrm{transport}^P(\mathrm{loop}, x) = x) \simeq (e(x) = x)$, with the inverse $q' \mapsto \tau(x) \bullet q'$. Part 1 of @thm:eqvt-total ends the proof. It uses the univalence axiom for $\mathcal{U}_i$ and function extensionality.
:::

::: solution exr:hits-cycles
Write $P := P_{(\mathrm{Fin}(5), \sigma)}$ and let $\tau(x) : \mathrm{transport}^P(\mathrm{loop}, x) = \sigma(x)$ be the path of @exr:hits-circle-families.

Same cycle. By @thm:pths-sigma-paths, $\mathrm{pair}^=(\mathrm{loop}, \tau(x))$ is a path $(\mathrm{base}, x) = (\mathrm{base}, \sigma(x))$ in $T$. Concatenation gives paths from $(\mathrm{base}, 0)$ to $(\mathrm{base}, 1)$, and from $(\mathrm{base}, 2)$ to $(\mathrm{base}, 3)$ and to $(\mathrm{base}, 4)$. Inverses and concatenation then give a path for each $x$ and $y$ in the same cycle.

Different cycles. Let $h : \mathrm{Fin}(5) \to \mathbf{2}$ send $0$ and $1$ to $0_{\mathbf{2}}$, and $2$, $3$ and $4$ to $1_{\mathbf{2}}$. For each of the five closed elements $u$ we have $h(\sigma(u)) \equiv h(u)$. Put $R(z) := P(z) \to \mathbf{2}$. By cases on $u$ there is a family
$$ w(u) := \mathrm{ap}_h(\tau(u))^{-1} : h(u) = h(\mathrm{transport}^P(\mathrm{loop}, u)). $$
Part 1 of @lem:hits-over-functions turns $w$ into a path $\ell := L_{\mathrm{loop}}^{-1}(w) : h =^R_{\mathrm{loop}} h$. Put $s := \mathrm{ind}_{S^1}(h, \ell) : \prod_{z : S^1} R(z)$ and $c((z, u)) := s(z)(u)$, a map $T \to \mathbf{2}$. Then $c((\mathrm{base}, x)) \equiv h(x)$. A path $q : (\mathrm{base}, x) = (\mathrm{base}, y)$ gives $\mathrm{ap}_c(q) : h(x) = h(y)$. If $x \in \{0, 1\}$ and $y \in \{2, 3, 4\}$, this is a path $0_{\mathbf{2}} = 1_{\mathbf{2}}$, and @prop:mltt-true-false gives an element of $\mathbf{0}$. In the other order we invert the path first. The proof uses the univalence axiom for $\mathcal{U}_0$ and function extensionality.

The program builds the coequalizer of $\mathrm{id}$ and a permutation as a graph with $2n$ vertices and $2n$ edges, and computes its Betti numbers. It counts the cycles of the permutation and the components of the graph with an edge from $x$ to $p(x)$.

```go file=examples/F11/pushouts/pushouts.go region=torus
// Cycles returns the number of cycles of the permutation p, fixed points included.
func Cycles(p []int) int {
    seen := make([]bool, len(p))
    n := 0
    for i := range p {
        if seen[i] {
            continue
        }
        n++
        for j := i; !seen[j]; j = p[j] {
            seen[j] = true
        }
    }
    return n
}

// TorusComponents returns the number of components of the graph with the vertices {0..n-1} and an edge from x to
// p[x] for each x: the picture of the mapping torus of p, cut at the base point.
func TorusComponents(p []int) int {
    u := NewUnionFind(len(p))
    for x, y := range p {
        u.Union(x, y)
    }
    return u.Classes()
}

// Coequalizer returns the complex of the coequalizer of id and p on Fin(n), the pushout of
// Fin(n) <-[id, p]- Fin(n) + Fin(n) -fold-> Fin(n).
func Coequalizer(p []int) Complex {
    n := len(p)
    left := make([]int, 2*n)
    fold := make([]int, 2*n)
    for x := range n {
        left[x], left[n+x] = x, p[x]
        fold[x], fold[n+x] = x, x
    }
    return Pushout(DiscreteMap(left, n), DiscreteMap(fold, n))
}
```

The test draws 1000 random permutations of at most 8 points. For each it checks that the cycles, the components and both Betti numbers of the coequalizer agree.

```go file=examples/F11/pushouts/pushouts_test.go region=cycles
// Exercise exr:hits-cycles: the cycles of a permutation are the components of its mapping torus.
func TestCycles(t *testing.T) {
    sigma := []int{1, 0, 3, 4, 2}
    if Cycles(sigma) != 2 || TorusComponents(sigma) != 2 {
        t.Errorf("the permutation of ex:hits-two-cycles has %d cycles", Cycles(sigma))
    }
    r := rand.New(rand.NewPCG(6, 7))
    for trial := range 1000 {
        n := 1 + r.IntN(8)
        p := r.Perm(n)
        c := Cycles(p)
        b := Betti(Coequalizer(p))
        if TorusComponents(p) != c || !slices.Equal(b, []int{c, c}) {
            t.Fatalf("trial %d: p = %v has %d cycles, components %d, Betti %v", trial, p, c, TorusComponents(p), b)
        }
    }
}
```

The program counts only the picture. The proof above is the statement in type theory.
:::

::: solution exr:hits-join-graph
The vertices are $\mathrm{inl}(i)$ for $i < m$ and $\mathrm{inr}(j)$ for $j < n$, so there are $m + n$. The edges are $\mathrm{glue}(i, j)$, one for each pair, so there are $mn$. The graph is the complete bipartite graph $K_{m, n}$. For $m, n \ge 1$ it is connected: each $\mathrm{inl}(i)$ is joined to $\mathrm{inr}(0)$, and each $\mathrm{inr}(j)$ to $\mathrm{inl}(0)$. A connected graph with $V$ vertices and $E$ edges has $E - V + 1$ independent cycles: a spanning tree has $V - 1$ edges, and each other edge closes one cycle. Here $mn - m - n + 1 = (m - 1)(n - 1)$.

The program forms the join as the double mapping cylinder of the two projections. Its boundary rule is $\partial(e \times I) = (\partial e) \times I + (-1)^k (g(e) - f(e))$ for a $k$-cell $e$.

```go file=examples/F11/pushouts/pushouts.go region=cylinder
// Pushout returns the double mapping cylinder of B <-f- A -g-> C. Its cells are the cells of B, then the cells of
// C, then a (k+1)-cell e x I for each k-cell e of A, with the boundary (de) x I + (-1)^k (g(e) - f(e)).
func Pushout(f, g Map) Complex {
    a, b, c := f.From, f.To, g.To
    top := max(len(b.Dim), len(c.Dim), len(a.Dim)+1)
    p := Complex{Dim: make([]int, top), Bd: make([][][]int, top)}
    for k := range p.Dim {
        p.Dim[k] = b.dim(k) + c.dim(k) + a.dim(k-1)
    }
    for k := 1; k < top; k++ {
        m := zeros(p.Dim[k], p.Dim[k-1])
        bb, cb := b.bd(k), c.bd(k)
        for i := range b.dim(k) {
            copy(m[i][:b.dim(k-1)], bb[i])
        }
        for i := range c.dim(k) {
            copy(m[b.dim(k)+i][b.dim(k-1):b.dim(k-1)+c.dim(k-1)], cb[i])
        }
        sign := 1
        if (k-1)%2 == 1 {
            sign = -1
        }
        ab, fk, gk := a.bd(k-1), f.at(k-1), g.at(k-1)
        off := b.dim(k-1) + c.dim(k-1)
        for i := range a.dim(k - 1) {
            row := m[b.dim(k)+c.dim(k)+i]
            for j := range a.dim(k - 2) {
                row[off+j] += ab[i][j]
            }
            for j := range b.dim(k - 1) {
                row[j] -= sign * fk[i][j]
            }
            for j := range c.dim(k - 1) {
                row[b.dim(k-1)+j] += sign * gk[i][j]
            }
        }
        p.Bd[k] = m
    }
    return p
}
```

The Betti numbers come from the ranks of the boundary matrices over the rationals.

```go file=examples/F11/pushouts/pushouts.go region=betti
// Betti returns the rational Betti numbers b_k = dim C_k - rank d_k - rank d_(k+1), with trailing zeros removed.
func Betti(x Complex) []int {
    out := make([]int, len(x.Dim))
    for k := range x.Dim {
        out[k] = x.Dim[k] - Rank(x.bd(k)) - Rank(x.bd(k+1))
    }
    for len(out) > 1 && out[len(out)-1] == 0 {
        out = out[:len(out)-1]
    }
    return out
}
```

```go file=examples/F11/pushouts/pushouts_test.go region=joingraph
// Exercise exr:hits-join-graph: Fin(m) * Fin(n) has m+n vertices, mn edges and (m-1)(n-1) independent cycles.
func TestJoinGraph(t *testing.T) {
    for m := 1; m <= 5; m++ {
        for n := 1; n <= 5; n++ {
            j := Join(Discrete(m), Discrete(n))
            if !slices.Equal(j.Dim, []int{m + n, m * n}) {
                t.Errorf("cells of Fin(%d) * Fin(%d) = %v", m, n, j.Dim)
            }
            want := []int{1, (m - 1) * (n - 1)}
            if (m-1)*(n-1) == 0 {
                want = []int{1}
            }
            if got := Betti(j); !slices.Equal(got, want) {
                t.Errorf("Betti(Fin(%d) * Fin(%d)) = %v, want %v", m, n, got, want)
            }
        }
    }
}
```

All 25 cases pass.
:::

::: solution exr:hits-euler
Let $a_k$, $b_k$ and $c_k$ be the numbers of $k$-cells of $A$, $B$ and $C$. The double mapping cylinder has the cells of $B$, the cells of $C$, and a $(k + 1)$-cell $e \times (0, 1)$ for each $k$-cell $e$ of $A$. So it has $b_k + c_k + a_{k-1}$ cells of dimension $k$, and
$$ \chi(B \sqcup^A C) = \sum_k (-1)^k (b_k + c_k + a_{k-1}) = \chi(B) + \chi(C) - \chi(A). $$
For $\Sigma A$ take $B := C := \mathbf{1}$: then $\chi(\Sigma A) = 2 - \chi(A)$. A product of cells of dimensions $i$ and $j$ is a cell of dimension $i + j$, so $\chi(A \times B) = \chi(A) \chi(B)$. The join is the pushout of $A \leftarrow A \times B \rightarrow B$, so
$$ \chi(A * B) = \chi(A) + \chi(B) - \chi(A) \chi(B). $$
For spheres, $\chi(S^n) = 1 + (-1)^n$, and $2 - \chi(S^n) = 1 - (-1)^n = \chi(S^{n+1})$. Also $\chi(S^1 * S^1) = 0 = \chi(S^3)$. The test checks both formulas on several complexes. The formulas are about finite cell complexes. They prove no theorem of type theory.

```go file=examples/F11/pushouts/pushouts_test.go region=euler
// Exercise exr:hits-euler: chi of a homotopy pushout, of a suspension and of a join.
func TestEuler(t *testing.T) {
    spaces := []Complex{Point(), Discrete(2), Discrete(3), circle(), Sphere(2), Join(circle(), Discrete(2))}
    for _, a := range spaces {
        if got, want := Euler(Suspension(a)), 2-Euler(a); got != want {
            t.Errorf("chi(Sigma %v) = %d, want %d", a.Dim, got, want)
        }
        for _, b := range spaces {
            if got, want := Euler(Join(a, b)), Euler(a)+Euler(b)-Euler(a)*Euler(b); got != want {
                t.Errorf("chi(%v * %v) = %d, want %d", a.Dim, b.Dim, got, want)
            }
        }
    }
}
```
:::

::: solution exr:hits-join-assoc
Symmetry. Define $s : A * B \to B * A$ by recursion, with $\mathrm{inl}(a) \mapsto \mathrm{inr}(a)$, $\mathrm{inr}(b) \mapsto \mathrm{inl}(b)$ and $\mathrm{glue}(a, b) \mapsto \mathrm{glue}(b, a)^{-1}$. Define $s' : B * A \to A * B$ in the same way. For $s' \circ s \sim \mathrm{id}$ we use the form of induction for homotopies of @sec:hits-pushouts, with $\mathrm{refl}$ on $\mathrm{inl}(a)$ and on $\mathrm{inr}(b)$. The square asks for $\mathrm{ap}_{s' \circ s}(\mathrm{glue}(a, b)) \bullet \mathrm{refl} = \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{glue}(a, b))$. By parts 2 and 3 of @prop:pths-ap-laws and the paths $\beta'_{\sqcup}$,
$$ \mathrm{ap}_{s' \circ s}(\mathrm{glue}(a, b)) = \mathrm{ap}_{s'}(\mathrm{glue}(b, a)^{-1}) = (\mathrm{glue}(a, b)^{-1})^{-1} = \mathrm{glue}(a, b). $$
Part 4 of @prop:pths-ap-laws and $\mathrm{lu}$ give the right side. The other composite is the same with $A$ and $B$ exchanged. So $A * B \simeq B * A$, with no axiom.

Associativity. For $Y : \mathcal{U}_i$ let $D(Y)$ be the type of tuples $(h_A, h_B, h_C, p, q, r, \theta)$ with $h_A : A \to Y$, $h_B : B \to Y$, $h_C : C \to Y$ and
$$ \begin{aligned} &p : \prod_{a, b} h_A(a) = h_B(b), \quad q : \prod_{b, c} h_B(b) = h_C(c), \quad r : \prod_{a, c} h_A(a) = h_C(c), \\ &\theta : \prod_{a, b, c} p(a, b) \bullet q(b, c) = r(a, c). \end{aligned} $$
For $t : Y \to Z$ let $D(t)$ apply $t$ to the three maps and $\mathrm{ap}_t$ to $p$, $q$ and $r$. On $\theta$ it gives $\mu_t(p, q) \bullet \mathrm{ap}_{\mathrm{ap}_t}(\theta(a, b, c))$, where $\mu_t(p, q) : \mathrm{ap}_t(p) \bullet \mathrm{ap}_t(q) = \mathrm{ap}_t(p \bullet q)$ is part 1 of @prop:pths-ap-laws, inverted. Since part 1 is proved by based path induction on $q$, $\mu_t(p, \mathrm{refl})$ is $\mathrm{refl}$ by computation.

Maps out of $A * (B * C)$. Part 1 of @prop:hits-joins-maps, used twice, sends $t$ to $h_A$, $h_B$, $h_C$, the family $q$ for $t \circ \mathrm{inr}$, and the family $G(a)(v) := \mathrm{ap}_t(\mathrm{glue}(a, v))$. For a fixed $a$, $G(a)$ is a section of $v \mapsto h_A(a) = t(\mathrm{inr}(v))$. Part 1 of @thm:hits-pushout-universal turns it into $p(a, -)$, $r(a, -)$ and paths over $\mathrm{glue}(b, c)$. Let $j : W \to V$ and $y : V$. In the family $z \mapsto y = j(z)$, part 3 of @prop:pths-transport-laws and part 2 of @thm:pths-transport-paths give a path $T(p', u) : \mathrm{transport}(p', u) = u \bullet \mathrm{ap}_j(p')$. It is $\mathrm{refl}$ at $p' \equiv \mathrm{refl}$, since part 2 is a judgement. For $\delta : \prod_{v : W} (y = j(v))$ and $p' : v = v'$ put
$$ \omega'(\delta, p') := T(p', \delta(v))^{-1} \bullet \mathrm{apd}_\delta(p') : \delta(v) \bullet \mathrm{ap}_j(p') = \delta(v'). $$
Concatenation with $T^{-1}$ is an equivalence. So a path over $\mathrm{glue}(b, c)$ is a path $p(a, b) \bullet q(b, c) = r(a, c)$, since $q(b, c) \equiv \mathrm{ap}_{t \circ \mathrm{inr}}(\mathrm{glue}(b, c))$. Here $j := t \circ \mathrm{inr}$, and $\theta(a, b, c) := \omega'(G(a), \mathrm{glue}(b, c))$. The remaining data depend on $t \circ \mathrm{inr}$ only through $h_B$, $h_C$ and $q$. So part 1 of @prop:eqvt-type-formers, with @thm:eqvt-adjointify, carries this change through the sum. With @cor:uafe-pi-fibrewise, @thm:eqvt-total and @prop:uafe-choice this gives an equivalence onto $D(Y)$.

Maps out of $(A * B) * C$. In the same way $t$ gives $h_A$, $h_B$, $p$ and $h_C$, and for each $c$ a section of $w \mapsto t(\mathrm{inl}(w)) = h_C(c)$. Part 1 of @lem:hits-glue-square turns it into $r(-, c)$, $q(-, c)$ and paths $p(a, b) = r(a, c) \bullet q(b, c)^{-1}$. For paths $e_1 : y_0 = y_1$, $e_2 : y_1 = y_2$ and $e_3 : y_0 = y_2$ let
$$ \zeta_{e_2} : (e_1 = e_3 \bullet e_2^{-1}) \simeq (e_1 \bullet e_2 = e_3) $$
be defined by based path induction on $e_2$, with $e_3$ free. At $e_2 \equiv \mathrm{refl}$ both types are $e_1 = e_3$ by computation, and $\zeta_{\mathrm{refl}} := \mathrm{id}$. So these paths are equivalent to paths $p(a, b) \bullet q(b, c) = r(a, c)$, and again we get an equivalence onto $D(Y)$.

The comparison. As in step 2 of the proof of @prop:hits-join-suspension, take the tuples
$$ \begin{aligned} d_0 &:= \bigl(\mathrm{inl}, \mathrm{inr} \circ \mathrm{inl}, \mathrm{inr} \circ \mathrm{inr}, \lambda a.\, \lambda b.\, \mathrm{glue}(a, \mathrm{inl}(b)), \ldots\bigr) \ \text{ in } D(A * (B * C)), \\ d'_0 &:= \bigl(\mathrm{inl} \circ \mathrm{inl}, \mathrm{inl} \circ \mathrm{inr}, \mathrm{inr}, \lambda a.\, \lambda b.\, \mathrm{ap}_{\mathrm{inl}}(\mathrm{glue}(a, b)), \ldots\bigr) \ \text{ in } D((A * B) * C). \end{aligned} $$
In $d_0$ the rest is $q := \lambda b.\, \lambda c.\, \mathrm{ap}_{\mathrm{inr}}(\mathrm{glue}(b, c))$, $r := \lambda a.\, \lambda c.\, \mathrm{glue}(a, \mathrm{inr}(c))$, and $\theta := \omega'(\mathrm{glue}(a, -), \mathrm{glue}(b, c))$ with $j := \mathrm{inr}$. In $d'_0$ it is $q := \lambda b.\, \lambda c.\, \mathrm{glue}(\mathrm{inr}(b), c)$, $r := \lambda a.\, \lambda c.\, \mathrm{glue}(\mathrm{inl}(a), c)$, and $\theta := \zeta_{q(b, c)}(\omega(\gamma'_c, \mathrm{glue}(a, b)))$ with $\gamma'_c := \lambda w.\, \mathrm{glue}(w, c)$. Put $\alpha_Y(t) := D(t)(d_0)$ and $\alpha'_Y(t) := D(t)(d'_0)$.

Three checks remain, and each repeats a step of the proof of @prop:hits-join-suspension. Two tools come first. For $H : u = u'$ and $K : v = v'$, with $u, u' : y_0 = y_1$ and $v, v' : y_1 = y_2$, let $\mathrm{hc}(H, K) : u \bullet v = u' \bullet v'$ be defined by path induction on $H$ and $K$. Its value is $\mathrm{hc}(\mathrm{refl}, \mathrm{refl}) := \mathrm{refl}$. If $v \equiv v' \equiv \mathrm{refl}$, then $\mathrm{hc}(H, \mathrm{refl})$ has the type $u = u'$ of $H$. In this case path induction on $H$, with both ends free, gives $\mathrm{hc}(H, \mathrm{refl}) = H$. For maps $t_1 : V \to V'$ and $t_2 : V' \to Y$ write $\lambda(e) : \mathrm{ap}_{t_2 \circ t_1}(e) = \mathrm{ap}_{t_2}(\mathrm{ap}_{t_1}(e))$ for part 3 of @prop:pths-ap-laws, inverted. It is $\mathrm{refl}$ at $e \equiv \mathrm{refl}$.

To give a path between two tuples of $D(Y)$ with the same three maps, it is enough to give homotopies $H : p \sim p'$, $K : q \sim q'$, $M : r \sim r'$ and paths
$$ \theta(a, b, c) \bullet M(a, c) = \mathrm{hc}(H(a, b), K(b, c)) \bullet \theta'(a, b, c). $$
Here is why. After currying (part 4 of @cor:uafe-universal-dependent), part 2 of @lem:hits-contract-base with $E := A \times B$ makes the type of pairs $(p', H)$ contractible. In the same way the pairs $(q', K)$ and the pairs $(r', M)$ form contractible types. So induction on these pairs, as in the proof of @prop:hits-pushout-equivalence, reduces the claim to $H$, $K$ and $M$ constant at $\mathrm{refl}$. There the paths are $\theta(a, b, c) = \mathrm{refl} \bullet \theta'(a, b, c)$. With $\mathrm{lu}$ and function extensionality they give $\theta = \theta'$, and so a path of tuples.

First, $D(t' \circ t)(d) = D(t')(D(t)(d))$. The three maps agree by computation. Take $H := \lambda \circ p$, $K := \lambda \circ q$ and $M := \lambda \circ r$, with $t_1 := t$ and $t_2 := t'$. The square at $a, b, c$ involves only the paths $p(a, b)$, $q(b, c)$, $r(a, c)$ and $\theta(a, b, c)$, so we prove it for all paths of these types. Based path induction on $\theta(a, b, c)$, with $r(a, c)$ free, gives $r(a, c) \equiv p(a, b) \bullet q(b, c)$ and $\theta(a, b, c) \equiv \mathrm{refl}$. Then based path induction on $q(b, c)$ and then on $p(a, b)$, each with its end free, reduces both sides to $\mathrm{refl}$. As in step 2, this gives the conditions of @cor:hits-yoneda-data.

Second, $\alpha_Y$ is homotopic to the equivalence for $A * (B * C)$. Let $j : W \to V$, $\delta : \prod_{v : W} (y = j(v))$, $p' : v = v'$ and $t : V \to Y$. Put $t\delta := \lambda v.\, \mathrm{ap}_t(\delta(v))$, and take $\lambda$ with $t_1 := j$ and $t_2 := t$. Then there is a path
$$ \omega'(t\delta, p') = \mathrm{hc}(\mathrm{refl}, \lambda(p')) \bullet \bigl(\mu_t \bullet \mathrm{ap}_{\mathrm{ap}_t}(\omega'(\delta, p'))\bigr), $$
with $\mu_t := \mu_t(\delta(v), \mathrm{ap}_j(p'))$. We use based path induction on $p'$. At $p' \equiv \mathrm{refl}$ the paths $T$, $\lambda(p')$ and $\mu_t$ are $\mathrm{refl}$, and $\mathrm{apd}(\mathrm{refl}) \equiv \mathrm{refl}$. So both sides compute to $\mathrm{refl}$. Now take $j := \mathrm{inr}$, $\delta := \mathrm{glue}(a, -)$ and $p' := \mathrm{glue}(b, c)$. The two tuples agree on the three maps, on $p$ and on $r$ by computation. So the path is the square for $H$ and $M$ constant at $\mathrm{refl}$ and $K(b, c) := \lambda(\mathrm{glue}(b, c))$.

Third, $\alpha'_Y$ is homotopic to the equivalence for $(A * B) * C$. Part 2 of @lem:hits-glue-square, with $j := \mathrm{inl}$, $y := \mathrm{inr}(c)$, $\gamma := \gamma'_c$ and $p := \mathrm{glue}(a, b)$, gives
$$ \omega(t\gamma'_c, p) \bullet K_0 = \lambda(p) \bullet \mathrm{ap}_{\mathrm{ap}_t}(\omega(\gamma'_c, p)). $$
Here $K_0$ is the path $K$ of that lemma, and we need the same fact after $\zeta$. So let $e_1 : y_0 = y_1$, $e_2 : y_1 = y_2$ and $e_3 : y_0 = y_2$ be paths in $V$. Let $x : e_1 = e_3 \bullet e_2^{-1}$, $\hat e : t(y_0) = t(y_1)$ and $H : \hat e = \mathrm{ap}_t(e_1)$. Let $z : \hat e = \mathrm{ap}_t(e_3) \bullet \mathrm{ap}_t(e_2)^{-1}$ with $z \bullet K_0 = H \bullet \mathrm{ap}_{\mathrm{ap}_t}(x)$. Then
$$ \zeta_{\mathrm{ap}_t(e_2)}(z) = \mathrm{hc}(H, \mathrm{refl}) \bullet \bigl(\mu_t(e_1, e_2) \bullet \mathrm{ap}_{\mathrm{ap}_t}(\zeta_{e_2}(x))\bigr). $$
We use based path induction on $e_2$, for all $e_3$, $x$, $z$ and all paths of the assumption. So we take $e_2 \equiv \mathrm{refl}$. There $K_0$ and $\mu_t(e_1, \mathrm{refl})$ are $\mathrm{refl}$, since parts 1 and 2 of @prop:pths-ap-laws are $\mathrm{refl}$ at $\mathrm{refl}$. Both maps $\zeta$ are the identity. So the goal is $z = \mathrm{hc}(H, \mathrm{refl}) \bullet (\mathrm{refl} \bullet \mathrm{ap}_{\mathrm{ap}_t}(x))$. It follows from the assumption, from $\mathrm{hc}(H, \mathrm{refl}) = H$ and from $\mathrm{lu}$. Now take $e_1 := \mathrm{ap}_{\mathrm{inl}}(\mathrm{glue}(a, b))$, $e_2 := \mathrm{glue}(\mathrm{inr}(b), c)$, $e_3 := \mathrm{glue}(\mathrm{inl}(a), c)$ and $H := \lambda(\mathrm{glue}(a, b))$. This gives the square for $H$ and for $K$ and $M$ constant at $\mathrm{refl}$.

Then @cor:hits-yoneda-data gives $(A * B) * C \simeq A * (B * C)$. The proof uses function extensionality and no univalence.
:::

::: solution exr:hits-cofiber-wedge
Write $g := \mathrm{glue}(\star) : \mathrm{inl}(a_0) = \mathrm{inr}(b_0)$ in $A \vee B$, and $X$ for the cofiber of $\mathrm{inl}$. It has the points $\mathrm{inl}(\star)$ and $\mathrm{inr}(y)$ for $y : A \vee B$, and paths $\mathrm{glue}(a) : \mathrm{inl}(\star) = \mathrm{inr}(\mathrm{inl}(a))$.

Let $\rho : A \vee B \to B$ be given by recursion, with $\mathrm{inl}(a) \mapsto b_0$, $\mathrm{inr}(b) \mapsto b$ and $g \mapsto \mathrm{refl}_{b_0}$. Let $\mathrm{pr} : X \to B$ be given by recursion, with $\mathrm{inl}(\star) \mapsto b_0$, $\mathrm{inr}(y) \mapsto \rho(y)$ and $\mathrm{glue}(a) \mapsto \mathrm{refl}_{b_0}$. Let $j(b) := \mathrm{inr}(\mathrm{inr}(b))$. Then $\mathrm{pr}(j(b)) \equiv b$, so one homotopy is $\mathrm{refl}$.

For $j \circ \mathrm{pr} \sim \mathrm{id}$, first build $L(y) : \mathrm{inr}(\mathrm{inr}(\rho(y))) = \mathrm{inr}(y)$ for $y : A \vee B$, by the form of induction for homotopies:
$$ L(\mathrm{inl}(a)) := \bigl(\mathrm{glue}(a)^{-1} \bullet \mathrm{glue}(a_0) \bullet \mathrm{ap}_{\mathrm{inr}}(g)\bigr)^{-1}, \qquad L(\mathrm{inr}(b)) := \mathrm{refl}. $$
The square at $g$ asks for $\mathrm{ap}_{\mathrm{inr} \circ \mathrm{inr} \circ \rho}(g) \bullet \mathrm{refl} = L(\mathrm{inl}(a_0)) \bullet \mathrm{ap}_{\mathrm{inr}}(g)$. The left side is equal to $\mathrm{refl}$ by part 3 of @prop:pths-ap-laws and $\beta'_{\sqcup}$ for $\rho$. The right side is equal to $\mathrm{ap}_{\mathrm{inr}}(g)^{-1} \bullet \mathrm{ap}_{\mathrm{inr}}(g)$ by @exr:pths-inverse-concat and the inverse laws, and so to $\mathrm{refl}$.

Now define $K$ on $X$. Put $K(\mathrm{inl}(\star)) := (\mathrm{glue}(a_0) \bullet \mathrm{ap}_{\mathrm{inr}}(g))^{-1}$ and $K(\mathrm{inr}(y)) := L(y)$. The square at $\mathrm{glue}(a)$ asks for
$$ \mathrm{ap}_{j \circ \mathrm{pr}}(\mathrm{glue}(a)) \bullet L(\mathrm{inl}(a)) = K(\mathrm{inl}(\star)) \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{glue}(a)). $$
The first factor is equal to $\mathrm{refl}$, so the left side is equal to $\mathrm{ap}_{\mathrm{inr}}(g)^{-1} \bullet \mathrm{glue}(a_0)^{-1} \bullet \mathrm{glue}(a)$, by $\mathrm{lu}$ and @exr:pths-inverse-concat. The right side is equal to the same path, by part 4 of @prop:pths-ap-laws and @exr:pths-inverse-concat. Part 2 of @lem:eqvt-biinv-inverse gives $X \simeq B$, with no axiom.
:::

::: solution exr:hits-betti-joins
The cells are these. The circle has one $0$-cell and one $1$-cell with boundary $0$, and $\mathrm{Fin}(n)$ has $n$ cells of dimension $0$. The product has the products of cells, and the join is the double mapping cylinder of the two projections. For $S^1 * S^1$ the product has $1$, $2$ and $1$ cells in dimensions $0$, $1$ and $2$. So the join has $2$, $3$, $2$ and $1$ cells, and its Euler characteristic is $0$.

```go file=examples/F11/pushouts/pushouts_test.go region=bettijoins
// Exercise exr:hits-betti-joins.
func TestBettiJoins(t *testing.T) {
    cases := []struct {
        name string
        x    Complex
        want []int
    }{
        {"S1 * S1", Join(circle(), circle()), []int{1, 0, 0, 1}},
        {"S1 * 2", Join(circle(), Discrete(2)), []int{1, 0, 1}},
        {"S1 * Fin 3", Join(circle(), Discrete(3)), []int{1, 0, 2}},
    }
    for _, c := range cases {
        if !SquareZero(c.x) {
            t.Fatalf("%s: d d != 0", c.name)
        }
        if got := Betti(c.x); !slices.Equal(got, c.want) {
            t.Errorf("Betti(%s) = %v, want %v", c.name, got, c.want)
        }
    }
}
```

The test passes. The Betti numbers $1, 0, 0, 1$ are those of $S^3$, as @cor:hits-join-circles predicts. The numbers $1, 0, 1$ are those of $S^2$, as @prop:hits-join-two and the symmetry of @exr:hits-join-assoc predict: $S^1 * \mathbf{2} \simeq \mathbf{2} * S^1 \simeq \Sigma S^1 \equiv S^2$. For $\mathrm{Fin}(3)$ there are three cone points over the circle, and the numbers $1, 0, 2$ are those of two spheres $S^2$ glued at a point. The program computes invariants of a cell complex. It proves no theorem of type theory.
:::

::: solution exr:hits-lean-pushout
```lean
def r : Unit ⊕ Unit → Unit ⊕ Unit → Prop :=
  fun x y => ∃ _b : Bool, x = Sum.inl () ∧ y = Sum.inr ()

theorem allEq : ∀ p q : Quot r, p = q := by
  have key : Quot.mk r (Sum.inl ()) = Quot.mk r (Sum.inr ()) :=
    Quot.sound ⟨true, rfl, rfl⟩
  intro p q
  induction p using Quot.ind with
  | mk x =>
    induction q using Quot.ind with
    | mk y =>
      rcases x with ⟨⟩ | ⟨⟩ <;> rcases y with ⟨⟩ | ⟨⟩
      · rfl
      · exact key
      · exact key.symm
      · rfl
```

Checked with Lean 4.36.0 on our test machine.

The relation `r` relates the left point to the right point once for each `b : Bool`, as the span $\mathbf{1} \leftarrow \mathbf{2} \rightarrow \mathbf{1}$ glues once for each element of $\mathbf{2}$. In Lean, `Quot.sound` gives an equality of the two classes, and an equality is a proposition. So the two gluings give the same equality, and the quotient has one element. In type theory the two gluings are the paths $\mathrm{glue}(0_{\mathbf{2}})$ and $\mathrm{glue}(1_{\mathbf{2}})$ of @ex:hits-two-poles. Their loop is the image of $\mathrm{loop}$ under @thm:hits-circle-suspension, and @prop:hits-loop-nontrivial shows that it is not $\mathrm{refl}$. The program has the same contrast: the set pushout has one element, and the homotopy pushout has Betti numbers $1, 1$.

```go file=examples/F11/pushouts/pushouts.go region=sets
// SetPushout returns the number of elements of the pushout of the finite sets {0..nb-1} <-f- {0..na-1} -g-> {0..nc-1},
// the quotient of the disjoint union by f(a) ~ g(a). It has no paths: two glued points become one point.
func SetPushout(nb, nc int, f, g []int) int {
    u := NewUnionFind(nb + nc)
    for a := range f {
        u.Union(f[a], nb+g[a])
    }
    return u.Classes()
}
```
:::
