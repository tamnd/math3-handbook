---
title: Joins of spheres
---

The join of two circles is the three-dimensional sphere. In this section we prove it in type theory. The main step is an equivalence $(\Sigma A) * B \simeq \Sigma(A * B)$: a suspension can move out of a join. We compare the maps out of both sides with @cor:hits-yoneda-data. The comparison needs one lemma about the squares that glue paths make.

::: lemma lem:hits-glue-square (Squares from a family of paths) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $j : W \to V$, $y : V$, $\gamma : \prod_{x : W} (j(x) = y)$ and $p : x = x'$ in $W$.

1. For $u : j(x) = y$ and $v : j(x') = y$ there is an equivalence
$$ \mathrm{conv}_p : \bigl(u =^{z \mapsto j(z) = y}_p v\bigr) \simeq \bigl(\mathrm{ap}_j(p) = u \bullet v^{-1}\bigr). $$
Put $\omega(\gamma, p) := \mathrm{conv}_p(\mathrm{apd}_\gamma(p)) : \mathrm{ap}_j(p) = \gamma(x) \bullet \gamma(x')^{-1}$.
2. Let $t : V \to Y$, and write $t\gamma := \lambda x.\, \mathrm{ap}_t(\gamma(x))$, a family of paths $t(j(x)) = t(y)$. Let $H : \mathrm{ap}_{t \circ j}(p) = \mathrm{ap}_t(\mathrm{ap}_j(p))$ be part 3 of @prop:pths-ap-laws, inverted, and let $K : \mathrm{ap}_t(\gamma(x)) \bullet \mathrm{ap}_t(\gamma(x'))^{-1} = \mathrm{ap}_t(\gamma(x) \bullet \gamma(x')^{-1})$ come from parts 1 and 2, inverted. Then there is a path
$$ \omega(t\gamma, p) \bullet K = H \bullet \mathrm{ap}_{\mathrm{ap}_t}(\omega(\gamma, p)). $$
:::

::: proof
Part 1, by based path induction on $p$. At $\mathrm{refl}_x$ the left type is $u = v$ and the right type is $\mathrm{refl} = u \bullet v^{-1}$. Let $\kappa_u : \mathrm{refl} = u \bullet u^{-1}$ be the inverse law, inverted, and put $\mathrm{conv}_{\mathrm{refl}}(e) := \kappa_u \bullet \mathrm{ap}_{w \mapsto u \bullet w^{-1}}(e)$. The map $w \mapsto u \bullet w^{-1}$ has the inverse $w' \mapsto (u^{-1} \bullet w')^{-1}$, by the groupoid laws of @sec:pths-concatenation. So its $\mathrm{ap}$ is an equivalence by @thm:eqvt-ap-equivalence. Concatenation with $\kappa_u$ is an equivalence too.

Part 2, by based path induction on $p$. At $\mathrm{refl}_x$ both terms $\mathrm{apd}(\mathrm{refl})$ are $\mathrm{refl}$, so the path to build is $\kappa_{\mathrm{ap}_t(q)} \bullet K = \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{ap}_t}(\kappa_q)$ with $q := \gamma(x)$. We prove it for every $q : j(x) = y$ with $y$ free, by based path induction on $q$. Each law of @sec:pths-concatenation and @prop:pths-ap-laws is defined by path induction with $\mathrm{refl}$ in the base case. So at $q \equiv \mathrm{refl}$ both sides compute to $\mathrm{refl}$, and $\mathrm{refl}$ is the path.
:::

Now fix $A, B : \mathcal{U}_i$. The data for both sides is a pair of points, two families of paths, and a family of paths between paths. For $Y : \mathcal{U}_i$ let $D(Y)$ be the type of tuples $(n, s, m, q, r)$ with
$$ n, s : Y, \quad m : A \to (n = s), \quad q : B \to (n = s), \quad r : \prod_{a : A} \prod_{b : B} \bigl(m(a) = q(b)\bigr). $$
The last three components form a map out of $A * B$ into $n = s$, by part 1 of @prop:hits-joins-maps. There is no base point: $n$ and $s$ are any points of $Y$. For $h : Y \to Z$ put
$$ D(h)(n, s, m, q, r) := \bigl(h(n), h(s), \mathrm{ap}_h \circ m, \mathrm{ap}_h \circ q, \lambda a.\, \lambda b.\, \mathrm{ap}_{\mathrm{ap}_h}(r(a)(b))\bigr). $$
To give a path between two tuples with the same $n$ and $s$, it is enough to give $H : m \sim m'$, $K : q \sim q'$ and paths $r(a)(b) \bullet K(b) = H(a) \bullet r'(a)(b)$. This is @prop:hits-cocone-paths for the span $A \leftarrow A \times B \rightarrow B$, since currying turns its cocones into these triples by judgements on pairs.

::: proposition prop:hits-join-suspension (A suspension moves out of a join) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $A, B : \mathcal{U}_i$. Then $(\Sigma A) * B \simeq \Sigma(A * B)$. The proof uses function extensionality, and no univalence.
:::

The proof has four steps.

1. Prove that $D$ respects composites: $D(h \circ t)(d) = D(h)(D(t)(d))$.
2. Choose a tuple $d_0$ in $D(\Sigma(A * B))$ and a tuple $d'_0$ in $D((\Sigma A) * B)$. Then the maps $t \mapsto D(t)(d_0)$ and $t \mapsto D(t)(d'_0)$ satisfy the conditions of naturality by step 1.
3. Prove that the map for $\Sigma(A * B)$ is an equivalence.
4. Prove that the map for $(\Sigma A) * B$ is an equivalence.

::: proof
Step 1. Let $t : Y \to Y'$, $h : Y' \to Z$ and $d := (n, s, m, q, r)$. Both sides have the first components $h(t(n))$ and $h(t(s))$. Let $\lambda(p) : \mathrm{ap}_{h \circ t}(p) = \mathrm{ap}_h(\mathrm{ap}_t(p))$ be part 3 of @prop:pths-ap-laws, inverted. Take $H := \lambda \circ m$ and $K := \lambda \circ q$. The square at $a, b$ asks for
$$ \mathrm{ap}_{\mathrm{ap}_{h \circ t}}(r(a)(b)) \bullet \lambda(q(b)) = \lambda(m(a)) \bullet \mathrm{ap}_{\mathrm{ap}_h}(\mathrm{ap}_{\mathrm{ap}_t}(r(a)(b))). $$
Based path induction on $r(a)(b)$, with its end $q(b)$ free, reduces this to $\mathrm{refl} \bullet \lambda(p) = \lambda(p)$, which is $\mathrm{lu}$.

Step 2. Put $\gamma_b := \lambda x.\, \mathrm{glue}(x, b)$, a family of paths $\mathrm{inl}(x) = \mathrm{inr}(b)$ in $(\Sigma A) * B$. Define
$$ \begin{aligned} d_0 &:= \bigl(\mathrm{N}, \mathrm{S}, \lambda a.\, \mathrm{merid}(\mathrm{inl}(a)), \lambda b.\, \mathrm{merid}(\mathrm{inr}(b)), \lambda a.\, \lambda b.\, \mathrm{ap}_{\mathrm{merid}}(\mathrm{glue}(a, b))\bigr), \\ d'_0 &:= \bigl(\mathrm{inl}(\mathrm{N}), \mathrm{inl}(\mathrm{S}), \mathrm{ap}_{\mathrm{inl}} \circ \mathrm{merid}, \lambda b.\, \gamma_b(\mathrm{N}) \bullet \gamma_b(\mathrm{S})^{-1}, \lambda a.\, \lambda b.\, \omega(\gamma_b, \mathrm{merid}(a))\bigr). \end{aligned} $$
In $d'_0$ the last component comes from part 1 of @lem:hits-glue-square with $j := \mathrm{inl}$ and $y := \mathrm{inr}(b)$. Put $\alpha_Y(t) := D(t)(d_0)$ and $\alpha'_Y(t) := D(t)(d'_0)$. Then $\alpha_Z(h \circ t) \equiv D(h \circ t)(d_0)$, and step 1 gives a path to $D(h)(\alpha_Y(t))$. The same holds for $\alpha'$.

Step 3. Let $G : \Sigma(A * B) \to Y$ and put $M_G := \lambda z.\, \mathrm{ap}_G(\mathrm{merid}(z))$. Part 2 of @prop:hits-suspension-maps sends $G$ to $(G(\mathrm{N}), G(\mathrm{S}), M_G)$. Part 1 of @prop:hits-joins-maps, for maps into $G(\mathrm{N}) = G(\mathrm{S})$, sends $M_G$ to $(M_G \circ \mathrm{inl}, M_G \circ \mathrm{inr}, \lambda a.\, \lambda b.\, \mathrm{ap}_{M_G}(\mathrm{glue}(a, b)))$. With @thm:eqvt-total the composite is an equivalence $(\Sigma(A * B) \to Y) \simeq D(Y)$. It agrees with $\alpha_Y(G)$ in the first four components by computation. In the last one, part 3 of @prop:pths-ap-laws gives $\mathrm{ap}_{M_G}(\mathrm{glue}(a, b)) = \mathrm{ap}_{\mathrm{ap}_G}(\mathrm{ap}_{\mathrm{merid}}(\mathrm{glue}(a, b)))$, since $M_G \equiv \mathrm{ap}_G \circ \mathrm{merid}$. So $\alpha_Y$ is homotopic to an equivalence, and @lem:eqvt-homotopic-equivalence makes it one.

Step 4. Let $E(Y)$ be the type of tuples $(n, s, m, k, u, v, c)$ with $n, s : Y$, $m : A \to (n = s)$, $k : B \to Y$ and
$$ u : \prod_{b : B} n = k(b), \quad v : \prod_{b : B} s = k(b), \quad c : \prod_{a : A} \prod_{b : B} \bigl(m(a) = u(b) \bullet v(b)^{-1}\bigr). $$
For $t : (\Sigma A) * B \to Y$ put $k_1 := t \circ \mathrm{inl}$ and define
$$ \begin{aligned} F(t) := \bigl(&t(\mathrm{inl}(\mathrm{N})), t(\mathrm{inl}(\mathrm{S})), \lambda a.\, \mathrm{ap}_{k_1}(\mathrm{merid}(a)), t \circ \mathrm{inr}, \\ &\lambda b.\, \mathrm{ap}_t(\gamma_b(\mathrm{N})), \lambda b.\, \mathrm{ap}_t(\gamma_b(\mathrm{S})), \lambda a.\, \lambda b.\, \omega(t\gamma_b, \mathrm{merid}(a))\bigr). \end{aligned} $$
The map $F$ is a composite of equivalences. First, part 1 of @prop:hits-joins-maps sends $t$ to $(k_1, t \circ \mathrm{inr}, \lambda x.\, \lambda b.\, \mathrm{ap}_t(\gamma_b(x)))$; exchange the order of $x$ and $b$. Second, for each $b$, part 1 of @prop:hits-suspension-maps turns $t\gamma_b$ into two paths and a family of paths over $\mathrm{merid}(a)$. Part 1 of @lem:hits-glue-square, with $j := k_1$, turns each path over into a path. @cor:uafe-pi-fibrewise and @thm:eqvt-total apply at each stage. Third, @prop:uafe-choice twice moves $\prod_b$ inside the two sums, and we exchange the order of $a$ and $b$ in the last component. Last, the remaining data depend on $k_1$ only through $k_1(\mathrm{N})$, $k_1(\mathrm{S})$ and $\mathrm{ap}_{k_1} \circ \mathrm{merid}$. Part 2 of @prop:hits-suspension-maps says that this change of $k_1$ is an equivalence. Part 1 of @prop:eqvt-type-formers, with @thm:eqvt-adjointify, carries it through the sum.

Next, compare $E(Y)$ with $D(Y)$. Put $\pi(n, s, m, k, u, v, c) := (n, s, m, \lambda b.\, u(b) \bullet v(b)^{-1}, c)$ and $\iota(n, s, m, q, r) := (n, s, m, \lambda b.\, s, q, \lambda b.\, \mathrm{refl}_s, r)$. The type of $r$ is right, since $q(b) \bullet \mathrm{refl}^{-1} \equiv q(b)$. For fixed $n, s, m$, the pairs $(k, v)$ form a contractible type with the center $(\lambda b.\, s, \lambda b.\, \mathrm{refl}_s)$, by part 2 of @lem:hits-contract-base. Part 1 of that lemma and @thm:eqvt-total make $\iota$ an equivalence. Σ-induction gives $\pi \circ \iota \sim \mathrm{id}$, with $\mathrm{refl}$ on tuples. So $\pi$ is homotopic to an inverse of $\iota$, and it is an equivalence.

Last, $\pi(F(t)) = \alpha'_Y(t)$. Both have the first components $t(\mathrm{inl}(\mathrm{N}))$ and $t(\mathrm{inl}(\mathrm{S}))$. The other components are
$$ \begin{aligned} \pi(F(t)) &: \ \mathrm{ap}_{t \circ \mathrm{inl}}(\mathrm{merid}(a)), \ \ \mathrm{ap}_t(\gamma_b(\mathrm{N})) \bullet \mathrm{ap}_t(\gamma_b(\mathrm{S}))^{-1}, \ \ \omega(t\gamma_b, \mathrm{merid}(a)), \\ \alpha'_Y(t) &: \ \mathrm{ap}_t(\mathrm{ap}_{\mathrm{inl}}(\mathrm{merid}(a))), \ \ \mathrm{ap}_t(\gamma_b(\mathrm{N}) \bullet \gamma_b(\mathrm{S})^{-1}), \ \ \mathrm{ap}_{\mathrm{ap}_t}(\omega(\gamma_b, \mathrm{merid}(a))). \end{aligned} $$
Take $H(a)$ and $K(b)$ from @prop:pths-ap-laws as in @lem:hits-glue-square. The square is part 2 of that lemma, with $j := \mathrm{inl}$, $y := \mathrm{inr}(b)$, $\gamma := \gamma_b$ and $p := \mathrm{merid}(a)$. So $\alpha'_Y$ is homotopic to the equivalence $\pi \circ F$, and it is an equivalence.

Both types lie in $\mathcal{U}_i$, and @cor:hits-yoneda-data gives $(\Sigma A) * B \simeq \Sigma(A * B)$.
:::

The proof never builds a map between the two types by hand. A direct map and its inverse exist, but the homotopies between them need paths between paths between paths. The comparison of maps out moves this work into @lem:hits-glue-square, where path induction does it.

::: corollary cor:hits-join-circles (The join of two circles) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
There is an equivalence $S^1 * S^1 \simeq S^3$. The proof uses the univalence axiom for $\mathcal{U}_0$.
:::

::: proof
The join and the suspension respect equivalences. If $e : X \simeq X'$, then $e$, $e \times \mathrm{id}_B$ and $\mathrm{id}_B$ form an equivalence from the span $X \leftarrow X \times B \rightarrow B$ to the span $X' \leftarrow X' \times B \rightarrow B$, with $\mathrm{refl}$ as the two homotopies. So $X * B \simeq X' * B$ by @prop:hits-pushout-equivalence. In the same way $e$ gives an equivalence of the spans $\mathbf{1} \leftarrow X \rightarrow \mathbf{1}$ and $\mathbf{1} \leftarrow X' \rightarrow \mathbf{1}$, so $\Sigma X \simeq \Sigma X'$. Now
$$ S^1 * S^1 \ \simeq \ (\Sigma \mathbf{2}) * S^1 \ \simeq \ \Sigma(\mathbf{2} * S^1) \ \simeq \ \Sigma(\Sigma S^1) \ \equiv \ S^3. $$
The first step is @thm:hits-circle-suspension under the action of the join on equivalences in the first factor. The second is @prop:hits-join-suspension with $A := \mathbf{2}$ and $B := S^1$. The third is @prop:hits-join-two, inverted, under the action of the suspension on equivalences. The last is @def:hits-spheres. All types lie in $\mathcal{U}_0$, and @prop:hits-pushout-equivalence uses the axiom for $\mathcal{U}_0$.
:::

The same chain, with induction on the first sphere, gives the join of any two spheres.

::: corollary cor:hits-join-of-spheres (Joins of spheres) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
For all $n, m \ge 0$ there is an equivalence $S^n * S^m \simeq S^{n+m+1}$. The proof uses the univalence axiom for $\mathcal{U}_0$.
:::

::: proof
For each $k \ge 0$ there is an equivalence $\Sigma S^k \simeq S^{k+1}$. For $k = 0$ it is the inverse of @thm:hits-circle-suspension, and for $k \ge 1$ it is the identity, since $S^{k+1} \equiv \Sigma S^k$ by @def:hits-spheres. Fix $m$. We use induction on $n$. Some sums, such as $0 + m$ and $m$, are equal only by a path in $\mathbb{N}$. There, transport in the family $k \mapsto S^k$ gives the change of index.

For $n = 0$ we have $S^0 \equiv \mathbf{2}$, and @prop:hits-join-two with $A := S^m$, inverted, gives $\mathbf{2} * S^m \simeq \Sigma S^m$. Then $\Sigma S^m \simeq S^{m+1}$.

For the step, assume $S^n * S^m \simeq S^{n+m+1}$. Then
$$ S^{n+1} * S^m \ \simeq \ (\Sigma S^n) * S^m \ \simeq \ \Sigma(S^n * S^m) \ \simeq \ \Sigma S^{n+m+1} \ \simeq \ S^{n+m+2}. $$
The first step is $\Sigma S^n \simeq S^{n+1}$, inverted, under the action of the join on equivalences in the first factor. The second is @prop:hits-join-suspension with $A := S^n$ and $B := S^m$. The third is the induction hypothesis under the action of the suspension on equivalences. The last is the identity, since $n + m + 1 \ge 1$. The first paragraph of the proof of @cor:hits-join-circles gives both actions, by @prop:hits-pushout-equivalence. All types lie in $\mathcal{U}_0$, so that proposition uses the axiom for $\mathcal{U}_0$.
:::

For $n = m = 1$ this gives @cor:hits-join-circles again. @exr:hits-join-assoc proves that the join is symmetric and associative, and the corollary does not need these facts.

::: check chk:hits-join-spheres

1. In @lem:hits-glue-square, why must the end $y$ be free in the second induction?
2. Write the five components of $d_0$ and give the type of each.
3. Which step of the proof of @cor:hits-join-circles uses univalence, and why?
:::
