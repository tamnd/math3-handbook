---
title: The flattening lemma
---

A family over a pushout is given by recursion into a universe. On the two sides it is a family of types, and along each glue path it is an equivalence of fibers. This section computes the total space of such a family. The answer is again a pushout, built from the fibers. The result is the **flattening lemma**. We prove it with the dependent universal property of @thm:hits-pushout-universal and the comparison of @cor:hits-yoneda-data.

Fix a span $B \xleftarrow{f} A \xrightarrow{g} C$ of types in $\mathcal{U}_i$. The data for a family over its pushout are two families and a family of equivalences:
$$ P_B : B \to \mathcal{U}_i, \qquad P_C : C \to \mathcal{U}_i, \qquad e_a : P_B(f(a)) \simeq P_C(g(a)) \ \text{ for } a : A. $$
The universe $\mathcal{U}_i$ is a type of $\mathcal{U}_{i+1}$, so recursion into it is allowed. Put
$$ P := \mathrm{rec}_{\sqcup}\bigl(P_B, P_C, \lambda a.\, \mathrm{ua}(e_a)\bigr) : B \sqcup^A C \to \mathcal{U}_i. $$
Then $P(\mathrm{inl}(b)) \equiv P_B(b)$ and $P(\mathrm{inr}(c)) \equiv P_C(c)$ by the rules on points. The rule on paths is the path $\pi(a) := \beta'_{\sqcup}(a) : \mathrm{ap}_P(\mathrm{glue}(a)) = \mathrm{ua}(e_a)$.

Transport in $P$ along $\mathrm{glue}(a)$ is $e_a$, but only up to a path. For $u : P_B(f(a))$ there are three paths
$$ \begin{aligned} \mathrm{transport}^P(\mathrm{glue}(a), u) &= \mathrm{transport}^{X \mapsto X}(\mathrm{ap}_P(\mathrm{glue}(a)), u) \\ &= \mathrm{transport}^{X \mapsto X}(\mathrm{ua}(e_a), u) = e_a(u). \end{aligned} $$
The first is part 3 of @prop:pths-transport-laws. The second is $\mathrm{ap}$ of the function $q \mapsto \mathrm{transport}^{X \mapsto X}(q, u)$ on $\pi(a)$. The third is part 1 of @lem:uafe-transport-ua. Let $\tau_a(u)$ be the concatenation of the three paths.

The fibers form a second span, the *total span*:
$$ \sum_{b : B} P_B(b) \ \xleftarrow{\ \tilde f\ } \ \sum_{a : A} P_B(f(a)) \ \xrightarrow{\ \tilde g\ } \ \sum_{c : C} P_C(c), $$
with $\tilde f((a, u)) := (f(a), u)$ and $\tilde g((a, u)) := (g(a), e_a(u))$. Let $Q$ be its pushout. @fig:hits-flattening shows both spans. All three types and $Q$ lie in $\mathcal{U}_i$.

::: figure fig:hits-flattening {fig=f11-hits-flattening width=0.9}
The flattening lemma. The lower row is the span and its pushout. Over each point sits a fiber of $P$, and along a glue path the fiber of $f(a)$ is carried to the fiber of $g(a)$ by $e_a$. The upper row is the total span. The total space of $P$ is the pushout of the upper row.
:::

One more fact is needed: paths over a path in a family of function types. It is the dependent form of part 4 of @prop:pths-transport-laws.

::: lemma lem:hits-over-functions (Paths over in a family of functions) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $P : X \to \mathcal{U}_i$, $Y : \mathcal{U}_i$ and $p : x = x'$ in $X$. Put $R(z) := P(z) \to Y$.

1. For $\varphi : R(x)$ and $\psi : R(x')$ there is an equivalence
$$ L_p : \bigl(\varphi =^R_p \psi\bigr) \simeq \prod_{u : P(x)} \varphi(u) = \psi(\mathrm{transport}^P(p, u)). $$
2. Let $s : \prod_{z : X} R(z)$, $Z : \mathcal{U}_i$ and $h : Y \to Z$, and put $h \circ s := \lambda z.\, h \circ s(z)$. For $u : P(x)$ there is a path
$$ L_p(\mathrm{apd}_{h \circ s}(p))(u) = \mathrm{ap}_h\bigl(L_p(\mathrm{apd}_s(p))(u)\bigr). $$

Part 1 uses function extensionality.
:::

::: proof
We define $L_p$ by based path induction on $p$. For $p \equiv \mathrm{refl}_x$ transport is the identity by computation, so the left side is $\varphi = \psi$ and the right side is $\prod_u \varphi(u) = \psi(u)$. Put $L_{\mathrm{refl}} := \mathrm{happly}$. This is an equivalence by @thm:uafe-funext. Based path induction on $p$, with the motive "$L_p$ is an equivalence", proves part 1.

Part 2 is also by based path induction on $p$. At $\mathrm{refl}_x$ we have $\mathrm{apd}(\mathrm{refl}) \equiv \mathrm{refl}$ and $\mathrm{happly}(\mathrm{refl}) \equiv \lambda u.\, \mathrm{refl}$. So both sides compute to $\mathrm{refl}$, and $\mathrm{refl}$ is the path.
:::

::: theorem thm:hits-flattening (The flattening lemma) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
With the span, $P_B$, $P_C$, $e$ and $P$ as above, there is an equivalence
$$ \sum_{x : B \sqcup^A C} P(x) \ \simeq \ \sum_{b : B} P_B(b) \ \sqcup^{\sum_{a : A} P_B(f(a))} \ \sum_{c : C} P_C(c). $$
The proof uses the univalence axiom for $\mathcal{U}_i$, and function extensionality.
:::

Write $T$ for the left side and $Q$ for the right side. The proof has four steps.

1. Define a type of data $D(Y)$ for each $Y : \mathcal{U}_i$: a cocone of the total span into $Y$, written with curried functions.
2. Show $(Q \to Y) \simeq D(Y)$ by part 2 of @thm:hits-pushout-universal.
3. Show $(T \to Y) \simeq D(Y)$ by currying, part 1 of @thm:hits-pushout-universal, @lem:hits-over-functions and $\tau$.
4. Check the two conditions of naturality, and apply @cor:hits-yoneda-data.

::: proof
Step 1. For $Y : \mathcal{U}_i$ let $D(Y)$ be the type of triples $(\varphi_B, \varphi_C, w)$ with
$$ \begin{aligned} &\varphi_B : \textstyle\prod_{b : B} (P_B(b) \to Y), \qquad \varphi_C : \textstyle\prod_{c : C} (P_C(c) \to Y), \\ &w : \textstyle\prod_{a : A} \prod_{u : P_B(f(a))} \bigl(\varphi_B(f(a))(u) = \varphi_C(g(a))(e_a(u))\bigr). \end{aligned} $$
For $h : Y \to Z$ put $D(h)(\varphi_B, \varphi_C, w) := (\lambda b.\, h \circ \varphi_B(b), \lambda c.\, h \circ \varphi_C(c), \lambda a.\, \lambda u.\, \mathrm{ap}_h(w(a)(u)))$.

Step 2. Let $\kappa$ send a cocone $(h_1, k_1, G)$ of the total span to its curried form $(\lambda b.\, \lambda u.\, h_1((b, u)), \lambda c.\, \lambda v.\, k_1((c, v)), \lambda a.\, \lambda u.\, G((a, u)))$. The type of the third component is right by computation. Part 4 of @prop:uafe-universal changes $h_1$ and $k_1$ by equivalences, and part 4 of @cor:uafe-universal-dependent changes $G$ by an equivalence. Part 1 of @prop:eqvt-type-formers, with @thm:eqvt-adjointify, once for $h_1$ and once for $k_1$, and @thm:eqvt-total make $\kappa$ an equivalence. Put $\alpha'_Y := \kappa \circ \varphi$, with $\varphi$ from part 2 of @thm:hits-pushout-universal for $Q$. For $t : Q \to Y$ this gives
$$ \alpha'_Y(t) \equiv \bigl(\lambda b.\, \lambda u.\, t(\mathrm{inl}((b, u))), \ \lambda c.\, \lambda v.\, t(\mathrm{inr}((c, v))), \ \lambda a.\, \lambda u.\, \mathrm{ap}_t(\mathrm{glue}((a, u)))\bigr). $$

Step 3. For $t : T \to Y$ put $s_t := \lambda x.\, \lambda u.\, t((x, u))$, an element of $\prod_x (P(x) \to Y)$. The map $t \mapsto s_t$ is an equivalence by part 4 of @prop:uafe-universal. The family $R(x) := P(x) \to Y$ lies in $\mathcal{U}_i$. Part 1 of @thm:hits-pushout-universal, for this family, sends $s_t$ to the triple of $s_t \circ \mathrm{inl}$, $s_t \circ \mathrm{inr}$ and $\lambda a.\, \mathrm{apd}_{s_t}(\mathrm{glue}(a))$. Apply $L_{\mathrm{glue}(a)}$ to the third component. Then concatenate with $\mathrm{ap}_{\varphi_C(g(a))}(\tau_a(u))$ at each $u$, where $\varphi_C := s_t \circ \mathrm{inr}$. This turns $\mathrm{transport}^P(\mathrm{glue}(a), u)$ into $e_a(u)$. The first change is an equivalence at each $a$, by part 1 of @lem:hits-over-functions. The second is an equivalence at each $a$ and $u$, since concatenation with the inverse path is an inverse, by the laws of @sec:pths-concatenation. By @cor:uafe-pi-fibrewise and @thm:eqvt-total they give equivalences of the triples. The composite is an equivalence $\alpha_Y : (T \to Y) \simeq D(Y)$, with
$$ \alpha_Y(t) = \bigl(s_t \circ \mathrm{inl}, \ s_t \circ \mathrm{inr}, \ \lambda a.\, \lambda u.\, L_{\mathrm{glue}(a)}(\mathrm{apd}_{s_t}(\mathrm{glue}(a)))(u) \bullet \mathrm{ap}_{s_t(\mathrm{inr}(g(a)))}(\tau_a(u))\bigr). $$

Step 4. Let $h : Y \to Z$. For $t : Q \to Y$ the first two components of $\alpha'_Z(h \circ t)$ and $D(h)(\alpha'_Y(t))$ agree by computation. In the third component, part 3 of @prop:pths-ap-laws gives $\mathrm{ap}_{h \circ t}(q) = \mathrm{ap}_h(\mathrm{ap}_t(q))$ at $q := \mathrm{glue}((a, u))$. Function extensionality over $a$ and $u$ and @thm:pths-sigma-paths give a path $\alpha'_Z(h \circ t) = D(h)(\alpha'_Y(t))$.

For $t : T \to Y$ we have $s_{h \circ t} \equiv h \circ s_t$, so again the first two components agree by computation. In the third component, at $a$ and $u$, part 2 of @lem:hits-over-functions handles the first factor. Part 3 of @prop:pths-ap-laws handles the second factor, and part 1 of @prop:pths-ap-laws joins the two under $\mathrm{ap}_h$. Function extensionality and @thm:pths-sigma-paths give a path $\alpha_Z(h \circ t) = D(h)(\alpha_Y(t))$.

Both $T$ and $Q$ lie in $\mathcal{U}_i$. So @cor:hits-yoneda-data gives $T \simeq Q$. Univalence entered only through $\mathrm{ua}(e_a)$ and @lem:uafe-transport-ua.
:::

A coequalizer is a pushout, so the theorem applies to it. The next corollary writes the result in terms of $\iota$ and $\kappa$ of @def:hits-coequalizer.

::: corollary cor:hits-flattening-coequalizer (Flattening for a coequalizer) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $f, g : E \to A$ be maps between types of $\mathcal{U}_i$. Let $P_A : A \to \mathcal{U}_i$, and let $e_x : P_A(f(x)) \simeq P_A(g(x))$ for each $x : E$. Then there is a family $P : \mathrm{coeq}(f, g) \to \mathcal{U}_i$ with $P(\iota(a)) \equiv P_A(a)$ and a path $\mathrm{ap}_P(\kappa(x)) = \mathrm{ua}(e_x)$ for each $x$. Its total space is equivalent to $\mathrm{coeq}(\hat f, \hat g)$ for the two maps
$$ \hat f, \hat g : \sum_{x : E} P_A(f(x)) \to \sum_{a : A} P_A(a), $$
with $\hat f((x, u)) := (f(x), u)$ and $\hat g((x, u)) := (g(x), e_x(u))$. The proof uses the univalence axiom for $\mathcal{U}_i$, and function extensionality.
:::

::: proof
Apply the construction above to the span of @def:hits-coequalizer. Take $P_B := P_A$ and $P_C(x) := P_A(g(x))$. Over $\mathrm{inl}(x)$ take the equivalence $e_x$, and over $\mathrm{inr}(x)$ take the identity of $P_A(g(x))$. This gives $P$ with $P(\iota(a)) \equiv P_A(a)$. Parts 1 and 2 of @prop:pths-ap-laws and $\beta'_{\sqcup}$ give
$$ \mathrm{ap}_P(\kappa(x)) = \mathrm{ua}(e_x) \bullet \mathrm{ua}(\mathrm{id})^{-1} = \mathrm{ua}(e_x). $$
The second path uses $\mathrm{ua}(\mathrm{id}) = \mathrm{refl}$, part 1 of @prop:uafe-ua-laws. Let $T$ be the total space of $P$ and $Q$ the pushout of the total span. The theorem gives $T \simeq Q$, and steps 2 and 4 of its proof give natural equivalences $\alpha'_Y : (Q \to Y) \simeq D(Y)$.

By @cor:uafe-universal-dependent, the component $w$ of a triple in $D(Y)$ is a pair of families. So $D(Y)$ is equivalent to the type of $(h, k, w_l, w_r)$ with $h : \prod_a (P_A(a) \to Y)$, $k : \prod_x (P_A(g(x)) \to Y)$ and paths
$$ w_l(x)(u) : h(f(x))(u) = k(x)(e_x(u)), \qquad w_r(x)(v) : h(g(x))(v) = k(x)(v). $$
Let $D_0(Y)$ be the type of pairs $(h, w_0)$ with $w_0(x)(u) : h(f(x))(u) = h(g(x))(e_x(u))$. For $t : Y \to Z$ let $D_0(t)$ apply $t$ to the values of $h$ and $\mathrm{ap}_t$ to the paths. Define $\rho_Y(h, w_0) := (h, \lambda x.\, h(g(x)), w)$, with $w(\mathrm{inl}(x)) := w_0(x)$ and $w(\mathrm{inr}(x)) := \lambda v.\, \mathrm{refl}$.

The map $\rho_Y$ is an equivalence. Fix $h$. By $\mathrm{happly}$ of @thm:uafe-funext, @cor:uafe-pi-fibrewise and @thm:eqvt-total, the type of pairs $(k, w_r)$ is equivalent to $\sum_k \prod_x (h(g(x)) = k(x))$. That type is contractible by part 2 of @lem:hits-contract-base, so the type of pairs $(k, w_r)$ is contractible. Each of its elements is a center, so we take $(\lambda x.\, h(g(x)), \lambda x.\, \lambda v.\, \mathrm{refl})$. After a reordering of components, part 1 of @lem:hits-contract-base inserts this center, and it is an equivalence. With @thm:eqvt-total over $h$, this composite is an equivalence, and it agrees with $\rho_Y$ after the split of $w$. So @prop:eqvt-two-of-three makes $\rho_Y$ an equivalence.

The map $\rho$ is natural. Let $t : Y \to Z$ and $d := (h, w_0)$. The first two components of $\rho_Z(D_0(t)(d))$ and $D(t)(\rho_Y(d))$ agree by computation. The third components agree at $\mathrm{inl}(x)$ by computation, and at $\mathrm{inr}(x)$ since $\mathrm{ap}_t(\mathrm{refl}) \equiv \mathrm{refl}$. Induction on $E + E$ gives a homotopy, and function extensionality and @thm:pths-sigma-paths give a path $\rho_Z(D_0(t)(d)) = D(t)(\rho_Y(d))$.

Let $c_Y$ be the map $\chi$ of @prop:hits-coequalizer-universal for $\mathrm{coeq}(\hat f, \hat g)$, followed by currying. It sends $t$ to the pair of $\lambda a.\, \lambda u.\, t(\iota((a, u)))$ and $\lambda x.\, \lambda u.\, \mathrm{ap}_t(\kappa((x, u)))$, an element of $D_0(Y)$. Currying is an equivalence by part 4 of @prop:uafe-universal and part 4 of @cor:uafe-universal-dependent, as in step 2 of the proof of the theorem. So $c_Y$ is an equivalence. It is natural by part 3 of @prop:pths-ap-laws, as in step 4.

Put $\alpha''_Y := \rho_Y \circ c_Y$, an equivalence $(\mathrm{coeq}(\hat f, \hat g) \to Y) \simeq D(Y)$. For $t : \mathrm{coeq}(\hat f, \hat g) \to Y$ and $t' : Y \to Z$ there is a chain of paths
$$ \rho_Z(c_Z(t' \circ t)) = \rho_Z(D_0(t')(c_Y(t))) = D(t')(\rho_Y(c_Y(t))). $$
The first path is $\mathrm{ap}_{\rho_Z}$ on the naturality of $c$, and the second is the naturality of $\rho$. All the types lie in $\mathcal{U}_i$. So @cor:hits-yoneda-data, with $\alpha''$ and $\alpha'$, gives $\mathrm{coeq}(\hat f, \hat g) \simeq Q$. With $T \simeq Q$ this gives $T \simeq \mathrm{coeq}(\hat f, \hat g)$.
:::

## The circle

The circle is not defined as a pushout, so the theorem does not apply to it as stated. Its proof applies, with the dependent universal property of the circle in place of that of the pushout. A family over $S^1$ is a type $X : \mathcal{U}_i$ with an equivalence $e : X \simeq X$, by
$$ P_{(X, e)} := \mathrm{rec}_{S^1}(X, \mathrm{ua}(e)) : S^1 \to \mathcal{U}_i. $$
The answer is the coequalizer of $\mathrm{id}_X$ and $e$, the pushout of the span
$$ X \xleftarrow{\ [\mathrm{id}_X, e]\ } X + X \xrightarrow{\ \nabla\ } X. $$

::: corollary cor:hits-flattening-circle (The total space of a family over the circle) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $X : \mathcal{U}_i$ and $e : X \simeq X$. Then $\sum_{z : S^1} P_{(X, e)}(z) \simeq \mathrm{coeq}(\mathrm{id}_X, e)$. The proof uses the univalence axiom for $\mathcal{U}_i$, and function extensionality.
:::

::: proof
Write $P := P_{(X, e)}$ and $T$ for its total space. For $Y : \mathcal{U}_i$ put $D(Y) := \sum_{h : X \to Y} \prod_{x : X} (h(x) = h(e(x)))$, and $D(k)(h, w) := (k \circ h, \lambda x.\, \mathrm{ap}_k(w(x)))$ for $k : Y \to Z$.

The map $\chi$ of @prop:hits-coequalizer-universal is an equivalence $\alpha'_Y : (\mathrm{coeq}(\mathrm{id}_X, e) \to Y) \simeq D(Y)$. Its naturality follows from part 3 of @prop:pths-ap-laws, as in step 4 above.

The path $\beta'_{S^1}(X, \mathrm{ua}(e)) : \mathrm{ap}_P(\mathrm{loop}) = \mathrm{ua}(e)$ of @lem:hits-circle-rec gives a path $\tau(u) : \mathrm{transport}^P(\mathrm{loop}, u) = e(u)$, by the same three steps as $\tau_a(u)$. For $t : T \to Y$ the map $t \mapsto s_t$, part 1 of @thm:hits-circle-universal for $R(z) := P(z) \to Y$, $L_{\mathrm{loop}}$ and concatenation with $\mathrm{ap}_{s_t(\mathrm{base})}(\tau(u))$ give an equivalence $\alpha_Y : (T \to Y) \simeq D(Y)$. Its naturality is step 4 above with $p := \mathrm{loop}$. @cor:hits-yoneda-data ends the proof.
:::

::: example ex:hits-two-cycles (A permutation with two cycles)
Let $X := \mathrm{Fin}(5)$ and let $\sigma$ be the permutation with $0 \mapsto 1 \mapsto 0$ and $2 \mapsto 3 \mapsto 4 \mapsto 2$. It is an equivalence, with the inverse permutation and homotopies by cases. By @cor:hits-flattening-circle the total space $T$ of $P_{(X, \sigma)}$ is $\mathrm{coeq}(\mathrm{id}, \sigma)$. A map $T \to Y$ is an element of $D(Y)$: five points $y_0, \ldots, y_4$ and five paths
$$ w_0 : y_0 = y_1, \quad w_1 : y_1 = y_0, \quad w_2 : y_2 = y_3, \quad w_3 : y_3 = y_4, \quad w_4 : y_4 = y_2. $$
Here we use @cor:uafe-universal-dependent and @prop:uafe-universal for the finite type $\mathrm{Fin}(5)$. The pair $(y_1, w_0)$ lies in a type of singletons, which is contractible by @prop:eqvt-singleton. After a reordering of components, part 1 of @lem:hits-contract-base puts its center $(y_0, \mathrm{refl})$ in its place, and then $w_1 : y_0 = y_0$. Do the same with $(y_3, w_2)$ and then $(y_4, w_3)$. The result is
$$ D(Y) \ \simeq \ \sum_{y_0 : Y} (y_0 = y_0) \ \times \ \sum_{y_2 : Y} (y_2 = y_2). $$
Now we check naturality. Call the right side $D'(Y)$, and for $h : Y \to Z$ let $D'(h)$ apply $h$ to the points and $\mathrm{ap}_h$ to the paths. Let $\rho_Y(y_0, p, y_2, q)$ be the element of $D(Y)$ with the points $y_0, y_0, y_2, y_2, y_2$ and the paths $\mathrm{refl}, p, \mathrm{refl}, \mathrm{refl}, q$, given by cases on $\mathrm{Fin}(5)$. Let $v_Y$ be the equivalence above from $D(Y)$ to the type of five points and five paths. It evaluates both components at $0, \ldots, 4$. By computation, $v_Y \circ \rho_Y$ sends $(y_0, p, y_2, q)$ to the listed points and paths. So it is homotopic to the composite of the insertions of centers above, and it is an equivalence by @lem:eqvt-homotopic-equivalence. By @prop:eqvt-two-of-three, $\rho_Y$ is an equivalence. For naturality, we compare $\rho_Z(D'(h)(d))$ and $D(h)(\rho_Y(d))$ after $v_Z$. There both have the same points and paths by computation, since $\mathrm{ap}_h(\mathrm{refl}) \equiv \mathrm{refl}$. So @thm:eqvt-ap-equivalence for $v_Z$ gives a path $\rho_Z(D'(h)(d)) = D(h)(\rho_Y(d))$.

Part 3 of @prop:uafe-universal and part 2 of @thm:hits-circle-universal give an equivalence $c_Y : (S^1 + S^1 \to Y) \simeq D'(Y)$. It sends $t$ to the points $t(\mathrm{inl}(\mathrm{base}))$ and $t(\mathrm{inr}(\mathrm{base}))$ with the loops $\mathrm{ap}_{t \circ \mathrm{inl}}(\mathrm{loop})$ and $\mathrm{ap}_{t \circ \mathrm{inr}}(\mathrm{loop})$. It is natural by part 3 of @prop:pths-ap-laws. So $\rho_Y \circ c_Y$ is natural, by $\mathrm{ap}_{\rho_Z}$ on the naturality of $c$ and then the naturality of $\rho$. The map $\chi$ of @prop:hits-coequalizer-universal for $\mathrm{coeq}(\mathrm{id}, \sigma)$ is natural, as in the proof of @cor:hits-flattening-circle. So @cor:hits-yoneda-data gives $\mathrm{coeq}(\mathrm{id}, \sigma) \simeq S^1 + S^1$, and $T \simeq S^1 + S^1$. @exr:hits-cycles asks which points of $T$ are joined by paths.
:::

In @fig:hits-mapping-torus, the cycles of $\sigma$ become the circles of $T$. In the picture, a cycle of length $m$ gives one circle, which runs $m$ times around the base circle.

::: figure fig:hits-mapping-torus {fig=f11-hits-mapping-torus width=0.9}
The total space of $P_{(X, e)}$ for $X := \mathrm{Fin}(5)$ and the permutation $\sigma$ of @ex:hits-two-cycles. The fiber over base is five points. Going once around the circle carries each point $x$ to $\sigma(x)$. The strands close up into two circles, one through $0, 1$ and one through $2, 3, 4$.
:::

::: check chk:hits-flattening

1. Why is $P$ defined by recursion into $\mathcal{U}_i$ allowed, though $\mathcal{U}_i$ is not a type of $\mathcal{U}_i$?
2. Write the three paths whose concatenation is $\tau_a(u)$, and name the rule behind each.
3. Let $X := \mathbf{2}$ and $e := \mathrm{exch}$. Use @cor:hits-flattening-circle to describe the total space of $P_{(\mathbf{2}, \mathrm{exch})}$ as a coequalizer.
:::
