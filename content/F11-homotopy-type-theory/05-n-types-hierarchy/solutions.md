---
title: Solutions
---

## Check yourself

::: answer chk:ntyp-opening

1. A loop at a type $X$ in $\mathcal{U}_0$ is a path $X = X$, and by univalence these loops correspond to the equivalences $X \simeq X$. So the loops depend on $X$. At $\mathbf{2}$ there are two. At $\mathbf{2} \times \mathbf{2}$ the identity, the exchange in the first factor and the exchange in the second factor are three different equivalences, so they give three different loops. A row of the table describes one point, while the level is about all points.
2. The entry counts the paths from a point to a point. From $0_{\mathbf{2}}$ to itself there is one path, and from $0_{\mathbf{2}}$ to $1_{\mathbf{2}}$ there is none. So the count depends on the pair of points.
3. There is no path from $0_{\mathbf{2}}$ to $1_{\mathbf{2}}$, by @prop:mltt-true-false. So there is no pair of such paths, and the claim "between two parallel paths there is one path" has no case to check here.
:::

::: answer chk:ntyp-propositions

1. For $\mathbf{1}$ take $\lambda x.\, (\star, c)$, where $c : \prod_{y : \mathbf{1}} \star = y$ is defined by induction on $y$ with $c(\star) := \mathrm{refl}_\star$. For $\mathbf{0}$ take $\lambda z.\, \mathrm{ind}_{\mathbf{0}}(z)$.
2. The proof needs that $A$ is a set to get a path between the two paths $f(x, y)$ and $g(x, y)$. This is where @prop:ntyp-prop-characterization enters. Function extensionality is used twice for $\mathrm{isProp}(A)$, once for the variable $y$ and once for $x$. The axiom is that of $\mathcal{U}_i$.
3. $\mathrm{hProp}_{\mathcal{U}_0}$ is a type of $\mathcal{U}_1$, since it is a $\Sigma$-type over $\mathcal{U}_0 : \mathcal{U}_1$. Part 2 gives a path in $\mathcal{U}_0$, and it uses the axiom for $\mathcal{U}_0$.
:::

::: answer chk:ntyp-subtypes

1. Let $a : A$. If $\mathrm{pr}_1$ were an embedding, then $\mathrm{ap}_{\mathrm{pr}_1} : ((a, 0_{\mathbf{2}}) = (a, 1_{\mathbf{2}})) \to (a = a)$ would be an equivalence. Its inverse applied to $\mathrm{refl}_a$ gives a path $(a, 0_{\mathbf{2}}) = (a, 1_{\mathbf{2}})$. Then $\mathrm{ap}_{\mathrm{pr}_2}$ of it is a path $0_{\mathbf{2}} = 1_{\mathbf{2}}$, and @prop:mltt-true-false gives an element of $\mathbf{0}$.
2. By @thm:eqvt-ap-equivalence an equivalence $f$ makes each $\mathrm{ap}_f$ an equivalence. This is the definition of an embedding.
3. The second factor of $\mathrm{isPrime}(n)$ is a $\Pi$-type over $d$ of maps into a proposition. To show that it is a proposition, we use @thm:uafe-funext, since two such functions are equal only by their values.
:::

::: answer chk:ntyp-hedberg

1. The hypothesis that each $R(x, y)$ is a proposition. With $R(x, y) := (x = y)$ it says that $A$ is a set, which is the conclusion. For $A := \mathcal{U}_0$ it fails, by @prop:uafe-universe-not-set.
2. The decision $d$ defines $\kappa_{x, y}$, and the proof that $\kappa_{x, y}$ is constant goes by induction on the element $d(x, y)$ of the sum. Based path induction gives the path $p = \kappa_{x, x}(\mathrm{refl}_x)^{-1} \bullet \kappa_{x, y}(p)$.
3. A path $e : (x, u) = (y, v)$ gives a first component $p'$, which need not be the path $p$ that the decision on $A$ gave. The refutation $m$ is about $\mathrm{transport}^B(p, u) = v$. To use $m$, we must move $q'$ from $p'$ to $p$, and this needs a path $p' = p$. In a set such a path exists.
:::

::: answer chk:ntyp-hierarchy

1. A $1$-type has h-level $3$ in F7, and a type of h-level $1$ is a $(-1)$-type, a proposition. In general, level $n$ here is h-level $n + 2$ in F7.
2. The value $t(\mathrm{refl}_{s(x)})$ computes to $H(x)^{-1} \bullet H(x)$. The path $H(x)$ is part of the given data, and nothing makes it $\mathrm{refl}$. So the term does not compute to $\mathrm{refl}_x$. The law of @thm:idty-groupoid gives only a path.
3. Function extensionality turns $f = g$ into $\prod_{x : A} (f(x) = g(x))$, and the induction looks only at the values $f(x) = g(x)$. At $n = -2$, @thm:uafe-weak-funext holds for every $A$. So the type $A$ never enters the argument.
:::

::: answer chk:ntyp-universe

1. $\mathcal{U}_0^{\leq 1}$ is a type of $\mathcal{U}_1$, and @thm:ntyp-type-of-types makes it a $2$-type.
2. Each $f : \mathbf{1} \to \mathbf{1}$ is an equivalence, with itself as left and right inverse and homotopies by induction on $\mathbf{1}$. So each $\mathrm{biinv}(f)$ is contractible by part 2 of @thm:uafe-equivalence-property. The type $\mathbf{1} \to \mathbf{1}$ is contractible by @thm:uafe-weak-funext. So $\mathbf{1} \simeq \mathbf{1}$ is a $\Sigma$-type of contractible types, and it is contractible by @prop:eqvt-sigma-contractible. An element of $\mathbf{0} \simeq \mathbf{1}$ has an inverse $g : \mathbf{1} \to \mathbf{0}$, and $g(\star) : \mathbf{0}$. So $\mathbf{0} \simeq \mathbf{1}$ is empty, and it is not a $(-2)$-type, although $\mathbf{1}$ is.
3. Let $f$ be an embedding. Each $\mathrm{ap}_f$ is an equivalence. Part 1 of @lem:eqvt-biinv-inverse and @thm:eqvt-adjointify make it a half adjoint equivalence, so its fibers are contractible by part 1 of @thm:eqvt-contractible-fibres, and $\mathrm{ap}_f$ is $(-2)$-truncated. By @prop:ntyp-truncated-maps with $n = -1$, $f$ is $(-1)$-truncated.
:::

::: answer chk:ntyp-loops

1. A type $A$ is a $1$-type exactly when, for every point $a$, the type of $2$-loops at $\mathrm{refl}_a$ is contractible. These are the paths $\mathrm{refl}_a = \mathrm{refl}_a$ in $a = a$.
2. For $n = -2$ the lemma would say: $A$ is a proposition when each $a = a$ is contractible. The type $\mathbf{2}$ is a counterexample. Its loop types are contractible, since $\mathbf{2}$ is a set (@lem:ntyp-decidable-closure and @thm:ntyp-hedberg), but $0_{\mathbf{2}} = 1_{\mathbf{2}}$ is empty (@prop:mltt-true-false).
3. $\Omega^2(\mathcal{U}_0, \mathbf{2})$ is contractible, and $\Omega(\mathcal{U}_0, \mathbf{2})$ is not, since it has the two different elements $\mathrm{refl}_{\mathbf{2}}$ and $\mathrm{ua}(\mathrm{exch})$.
:::

::: answer chk:ntyp-logic

1. Step 4 gives a path that involves $f(\mathbf{2})$ at the transported element $\mathrm{transport}^{X \mapsto \neg\neg X}(p^{-1}, u)$, and not at $u$. Without a path between the two elements, the two values of $f(\mathbf{2})$ could differ, and we would not get a fixed point of $\mathrm{exch}$. Since $\neg\neg\mathbf{2}$ is a proposition, the transport does not matter.
2. $\mathrm{LEM}_i$ is a $\Pi$-type over $P : \mathcal{U}_i$. The domain $\mathcal{U}_i$ is a type of $\mathcal{U}_{i+1}$ and not of $\mathcal{U}_i$, so the $\Pi$-type lives in $\mathcal{U}_{i+1}$.
3. Yes. Let $l : \mathrm{LEM}_i$, let $P : \mathcal{U}_i$ with $s : \mathrm{isProp}(P)$, and let $w : \neg\neg P$. By cases on $l(P, s)$, take $p$ for $\mathrm{inl}(p)$ and $\mathrm{ind}_{\mathbf{0}}(w(n))$ for $\mathrm{inr}(n)$. This gives a function on propositions only, so @thm:ntyp-no-naive-negation does not apply to it.
:::

## Exercises

::: solution exr:ntyp-small-props
For $\mathbf{0}$, $\mathrm{isProp}(\mathbf{0})$ has the element $\lambda x\, y.\, \mathrm{ind}_{\mathbf{0}}(x)$. For $\mathbf{1}$, induction on both arguments reduces the goal to $\star = \star$, and $\mathrm{refl}_\star$ is such a path. If $\mathbf{2}$ were a proposition, we would get a path $0_{\mathbf{2}} = 1_{\mathbf{2}}$, and @prop:mltt-true-false would give an element of $\mathbf{0}$.

Only $\mathbf{1}$ is contractible. The type $\mathbf{0}$ has no center, and $\mathbf{2}$ is not a proposition, while every contractible type is one (@prop:ntyp-cumulative).
:::

::: solution exr:ntyp-product-prop
Let $(a, b)$ and $(a', b')$ be elements of $A \times B$. The hypotheses give $p : a = a'$ and $q : b = b'$. By based path induction on $p$ and then on $q$, there is a path $(a, b) = (a', b')$: for $p \equiv \mathrm{refl}$ and $q \equiv \mathrm{refl}$ it is $\mathrm{refl}_{(a, b)}$. Every pair has this form by the induction rule of the product. The proof uses no function extensionality.
:::

::: solution exr:ntyp-sum-prop
Let $A + B$ be a proposition, and let $(a, b) : A \times B$. Then there is a path $\mathrm{inl}(a) = \mathrm{inr}(b)$, and @thm:pths-coproduct maps it into $\mathbf{0}$.

Conversely, let $e : A \times B \to \mathbf{0}$. We construct a path $x = y$ for $x, y : A + B$ by cases. For $\mathrm{inl}(a)$ and $\mathrm{inl}(a')$, apply $\mathrm{ap}_{\mathrm{inl}}$ to a path $a = a'$. For $\mathrm{inr}(b)$ and $\mathrm{inr}(b')$, apply $\mathrm{ap}_{\mathrm{inr}}$ to a path $b = b'$. For $\mathrm{inl}(a)$ and $\mathrm{inr}(b)$, or the other way round, $e(a, b) : \mathbf{0}$ gives any type by $\mathrm{ind}_{\mathbf{0}}$.
:::

::: solution exr:ntyp-negation-prop
Let $f, g : A \to \mathbf{0}$. For $x : A$ we have $f(x) : \mathbf{0}$, so $\mathrm{ind}_{\mathbf{0}}(f(x))$ is a path $f(x) = g(x)$. This is a homotopy $f \sim g$, and @thm:uafe-funext turns it into a path $f = g$. Here $A : \mathcal{U}_i$ and $\mathbf{0} : \mathcal{U}_0$, so the proof uses the axiom for $\mathcal{U}_{\max(i, 0)} = \mathcal{U}_i$.
:::

::: solution exr:ntyp-retract-set
Let $s : A \to B$, $r : B \to A$ and $H : \prod_{x : A} r(s(x)) = x$. Let $x, y : A$ and $p, p' : x = y$. Define $t(q) := (H(x)^{-1} \bullet \mathrm{ap}_r(q)) \bullet H(y)$ for $q : s(x) = s(y)$. As in the proof of part 1 of @thm:ntyp-closure, there is a path $t(\mathrm{ap}_s(p)) = p$ for each $p$, by based path induction. Since $B$ is a set, there is a path $\theta : \mathrm{ap}_s(p) = \mathrm{ap}_s(p')$. Then
$$ p = t(\mathrm{ap}_s(p)) = t(\mathrm{ap}_s(p')) = p', $$
with $\mathrm{ap}_t(\theta)$ in the middle. So $x = y$ is a proposition.
:::

::: solution exr:ntyp-product-factor
Let $s(a) := (a, b)$ and $r := \mathrm{pr}_1 : A \times B \to A$. Then $r(s(a)) \equiv a$, so $H(a) := \mathrm{refl}_a$ is a homotopy. So $A$ is a retract of $A \times B$, and part 1 of @thm:ntyp-closure makes $A$ an $n$-type.

For the example, an element $(x, z)$ of $\mathbf{2} \times \mathbf{0}$ has $z : \mathbf{0}$, so $\mathbf{2} \times \mathbf{0}$ is a proposition by $\mathrm{ind}_{\mathbf{0}}$. But $\mathbf{2}$ is not a proposition (@exr:ntyp-small-props). Here $B := \mathbf{0}$ has no element.
:::

::: solution exr:ntyp-stable-set
Let $h$ be the given element, and let $R(x, y) := \neg\neg(x = y)$. Put $\rho(x) := \lambda n.\, n(\mathrm{refl}_x)$ and $f := h$. Each $R(x, y)$ is a proposition by @exr:ntyp-negation-prop, and this step uses @thm:uafe-funext. Now @thm:ntyp-relation-set shows that $A$ is a set.
:::

::: solution exr:ntyp-embedding-injective
Let $f$ be an embedding. For $x, y : A$ the map $\mathrm{ap}_f$ is an equivalence, and its left inverse is a map $(f(x) = f(y)) \to (x = y)$. Together these give an element of $\mathrm{inj}(f)$. This direction needs no hypothesis on $A$ and $B$.

Conversely, let $j : \mathrm{inj}(f)$. For $x, y : A$ the type $x = y$ is a proposition, since $A$ is a set, and $f(x) = f(y)$ is a proposition, since $B$ is a set. The maps $\mathrm{ap}_f$ and $j(x, y)$ go both ways between them. By @lem:ntyp-logical-equivalence, $\mathrm{ap}_f$ is an equivalence. So $f$ is an embedding.
:::

::: solution exr:ntyp-point-two

1. By induction on $x$ and $y$ in $\mathbf{1}$, it is enough to give a map $(f(\star) = f(\star)) \to (\star = \star)$. The constant map with value $\mathrm{refl}_\star$ is one.
2. Put $C := (\star = \star)$ and $Q(r) := (\mathrm{ap}_f(r) = q)$, so the fiber is $W := \sum_{r : C} Q(r)$. The type $C$ is contractible, since it is a path type of the proposition $\mathbf{1}$ (@prop:ntyp-prop-characterization). So each path type $r = \mathrm{refl}_\star$ in $C$ is contractible as well. The first projection from $\sum_{w : W} (\mathrm{pr}_1(w) = \mathrm{refl}_\star)$ to $W$ has these path types as fibers, by @prop:eqvt-fibre-projection. So it is an equivalence by part 2 of @thm:eqvt-contractible-fibres. Its domain is the fiber of $\mathrm{pr}_1 : W \to C$ over $\mathrm{refl}_\star$, which is equivalent to $Q(\mathrm{refl}_\star)$ by @prop:eqvt-fibre-projection. Since $\mathrm{ap}_f(\mathrm{refl}_\star) \equiv \mathrm{refl}_{\mathbf{2}}$, the fiber $W$ is equivalent to $\mathrm{refl}_{\mathbf{2}} = q$.
3. The type $\mathbf{2} = \mathbf{2}$ is equivalent to $\mathbf{2}$ by @ex:uafe-two-matchings, so it is a set (part 2 of @thm:ntyp-closure). Over $\mathrm{refl}_{\mathbf{2}}$ the fiber is $\mathrm{refl}_{\mathbf{2}} = \mathrm{refl}_{\mathbf{2}}$, a path type in a set with an element, so it is contractible. Over $\mathrm{ua}(\mathrm{exch})$ the fiber is $\mathrm{refl}_{\mathbf{2}} = \mathrm{ua}(\mathrm{exch})$, which is empty by @prop:uafe-universe-not-set. An equivalence has contractible fibers (part 1 of @lem:eqvt-biinv-inverse, @thm:eqvt-adjointify and part 1 of @thm:eqvt-contractible-fibres), so $\mathrm{ap}_f$ is not an equivalence, and $f$ is not an embedding.
:::

::: solution exr:ntyp-prop-type-set
Let $(A, u), (B, v) : \mathrm{hProp}_{\mathcal{U}_i}$. By the last claim of @prop:ntyp-prop-extensionality, the type $(A, u) = (B, v)$ is equivalent to $(A \to B) \times (B \to A)$. A function type into a proposition is a proposition, by part 4 of @thm:ntyp-closure, and a product of two propositions is a proposition (@exr:ntyp-product-prop). So $(A, u) = (B, v)$ is a proposition, by part 2 of @thm:ntyp-closure. This uses the axiom for $\mathcal{U}_i$.

The type $\mathrm{isProp}(X)$ is a proposition for each $X : \mathcal{U}_i$ (@lem:ntyp-isprop-prop). So @prop:ntyp-subtype-paths makes each $\mathrm{ap}_{\mathrm{pr}_1}$ an equivalence, and $\mathrm{pr}_1$ is an embedding.
:::

::: solution exr:ntyp-nat-order

1. Each $\mathrm{le}(m, n)$ is a proposition, by induction: it is $\mathbf{1}$, $\mathbf{0}$ or an earlier case (@exr:ntyp-small-props). So each $R(m, n)$ is a proposition (@exr:ntyp-product-prop). For reflexivity, $\mathrm{le}(m, m)$ has an element by induction on $m$: $\star$ at $0$, and the element for $m$ at $\mathrm{succ}(m)$. A map $f : R(m, n) \to (m = n)$ comes from double induction. At $(0, 0)$ give $\mathrm{refl}_0$. At $(0, \mathrm{succ}(n))$ the second factor $\mathrm{le}(\mathrm{succ}(n), 0)$ is $\mathbf{0}$, and $\mathrm{ind}_{\mathbf{0}}$ applies. The case $(\mathrm{succ}(m), 0)$ is the same with the first factor. At $(\mathrm{succ}(m), \mathrm{succ}(n))$ the type $R$ is $R(m, n)$, and we apply $\mathrm{ap}_{\mathrm{succ}}$ to the path for $(m, n)$. Now @thm:ntyp-relation-set shows that $\mathbb{N}$ is a set.
2. To use $(m \le n) \times (n \le m)$, we must show that $m \le n$ is a proposition. Its elements are pairs $(k, p)$ with $p : m + k = n$, so we must know that $m + k = n$ is a proposition. This is the statement that $\mathbb{N}$ is a set, which is what we want to prove. Codes for $\mathbb{N}$ (@prop:pths-nat-codes) would break the circle, but then the codes prove the result without the relation.
:::

::: solution exr:ntyp-truncated-compose
Define maps between $\mathrm{fib}_{g \circ f}(z)$ and $\sum_{w : \mathrm{fib}_g(z)} \mathrm{fib}_f(\mathrm{pr}_1(w))$:
$$ \begin{aligned} \alpha(a, p) &:= ((f(a), p), (a, \mathrm{refl}_{f(a)})), \\ \beta((b, q), (a, r)) &:= (a, \mathrm{ap}_g(r) \bullet q). \end{aligned} $$
Then $\beta(\alpha(a, p)) \equiv (a, \mathrm{refl} \bullet p)$, and $\mathrm{ap}$ of $s \mapsto (a, s)$ applied to $\mathrm{lu}_p$ gives a path to $(a, p)$. For the other composite we need $((f(a), \mathrm{ap}_g(r) \bullet q), (a, \mathrm{refl})) = ((b, q), (a, r))$ for all $b$, $q : g(b) = z$, $a$ and $r : f(a) = b$. By based path induction on $r$ we may take $b \equiv f(a)$ and $r \equiv \mathrm{refl}$. Then the goal is $((f(a), \mathrm{refl} \bullet q), (a, \mathrm{refl})) = ((f(a), q), (a, \mathrm{refl}))$, and $\mathrm{lu}_q$ gives it. By part 2 of @lem:eqvt-biinv-inverse, $\alpha$ is an equivalence.

Now $\mathrm{fib}_g(z)$ is an $n$-type, and each $\mathrm{fib}_f(\mathrm{pr}_1(w))$ is an $n$-type. Parts 3 and 2 of @thm:ntyp-closure make $\mathrm{fib}_{g \circ f}(z)$ an $n$-type.
:::

::: solution exr:ntyp-set-loop-spaces
Let $A$ be a set and $a : A$. Then $a = a$ is a proposition with the element $\mathrm{refl}_a$, so it is contractible by @prop:ntyp-prop-characterization. Conversely, let each $a = a$ be contractible with a center $c_a$ and a contraction $k_a : \prod_{p : a = a} c_a = p$. For $p : a = a$ the path $k_a(p)^{-1} \bullet k_a(\mathrm{refl}_a)$ goes from $p$ to $\mathrm{refl}_a$. By @lem:ntyp-set-loops, $A$ is a set. No step uses an axiom.

The loop criterion at $n = 0$ is one case of a general statement for all $n$, and the proof of that statement by induction uses the axiom at the steps $n \ge 0$. At the level of sets the direct argument above is enough.
:::

::: solution exr:ntyp-lem-two

1. Let $l : \mathrm{LEM}_i$. Define $\varphi : \mathrm{hProp}_{\mathcal{U}_i} \to \mathbf{2}$ by cases on $l(P, s)$: the value is $1_{\mathbf{2}}$ for $\mathrm{inl}$ and $0_{\mathbf{2}}$ for $\mathrm{inr}$. Define $\psi(0_{\mathbf{2}}) := (\mathbf{0}, s_0)$ and $\psi(1_{\mathbf{2}}) := (\mathbf{1}, s_1)$, with $s_0$ and $s_1$ from @exr:ntyp-small-props. For $\psi(\varphi(P, s)) = (P, s)$ we use induction on the element $l(P, s)$. If it is $\mathrm{inl}(p)$, the maps $\lambda x.\, p : \mathbf{1} \to P$ and $\lambda x.\, \star$ go both ways, and @prop:ntyp-prop-extensionality gives a path $(\mathbf{1}, s_1) = (P, s)$. If it is $\mathrm{inr}(n)$, the maps $\mathrm{ind}_{\mathbf{0}}$ and $n$ go both ways, and we get $(\mathbf{0}, s_0) = (P, s)$. For $\varphi(\psi(c)) = c$ we use induction on $c$ and then on the value of $l$ at $\psi(c)$. For $c \equiv 1_{\mathbf{2}}$ the case $\mathrm{inl}$ gives $1_{\mathbf{2}}$, and the case $\mathrm{inr}(n)$ gives $n(\star) : \mathbf{0}$. For $c \equiv 0_{\mathbf{2}}$ the case $\mathrm{inl}(z)$ gives $z : \mathbf{0}$, and the case $\mathrm{inr}$ gives $0_{\mathbf{2}}$. By part 2 of @lem:eqvt-biinv-inverse, $\varphi$ is an equivalence.
2. Let $l' : \mathrm{LEM}_{i+1}$. Then $l(P, s) := l'(P, s)$ defines an element $l$ of $\mathrm{LEM}_i$, by cumulativity. Part 1 gives equivalences $\varphi_i : \mathrm{hProp}_{\mathcal{U}_i} \simeq \mathbf{2}$ from $l$ and $\varphi_{i+1} : \mathrm{hProp}_{\mathcal{U}_{i+1}} \simeq \mathbf{2}$ from $l'$, with inverses $\psi_i$ and $\psi_{i+1}$. We construct a homotopy $\iota_i \sim \psi_{i+1} \circ \varphi_i$. Let $(P, s) : \mathrm{hProp}_{\mathcal{U}_i}$ and use induction on $l(P, s)$. In the case $\mathrm{inl}(p)$, the right side is $(\mathbf{1}, s_1)$, and maps both ways between $P$ and $\mathbf{1}$ give a path $(P, s) = (\mathbf{1}, s_1)$ in $\mathrm{hProp}_{\mathcal{U}_{i+1}}$. The case $\mathrm{inr}(n)$ is the same with $\mathbf{0}$. A composite of equivalences is an equivalence (@prop:eqvt-two-of-three), so @lem:eqvt-homotopic-equivalence makes $\iota_i$ an equivalence. This is an element of $\mathrm{PR}_i$.
3. Part 1 uses the axiom for $\mathcal{U}_i$, through @prop:ntyp-prop-extensionality. Part 2 uses the axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$, since it applies part 1 at both levels and builds paths in $\mathrm{hProp}_{\mathcal{U}_{i+1}}$.
:::

::: solution exr:ntyp-sets-groupoid
By @thm:ntyp-type-of-types with $n = 0$ and $i = 0$, the type $\mathrm{Set}_{\mathcal{U}_0}$ is a $1$-type. The type $\mathbf{2}$ is a set (@lem:ntyp-decidable-closure and @thm:ntyp-hedberg), so it gives an element $(\mathbf{2}, s)$ with $s : \mathrm{isTrunc}_0(\mathbf{2})$. Since each $\mathrm{isTrunc}_0(X)$ is a proposition (part 5 of @thm:ntyp-closure), @prop:ntyp-subtype-paths gives
$$ \bigl((\mathbf{2}, s) = (\mathbf{2}, s)\bigr) \simeq (\mathbf{2} = \mathbf{2}) \simeq \mathbf{2}, $$
with the last step from @ex:uafe-two-matchings. The type $\mathbf{2}$ is not a proposition. So this path type is not a proposition, and $\mathrm{Set}_{\mathcal{U}_0}$ is not a set.
:::

::: solution exr:ntyp-local-hedberg
For $x : A$ define $\kappa_x : (a = x) \to (a = x)$ by cases on $d(x)$, as in the second proof of @thm:ntyp-hedberg. The value is $q$ in the case $\mathrm{inl}(q)$ of $d(x)$, and $\mathrm{ind}_{\mathbf{0}}(n(p))$ in the case $\mathrm{inr}(n)$. The same induction on $d(x)$ shows that $\kappa_x$ is constant. For $x : A$ and $p : a = x$ there is a path $p = \kappa_a(\mathrm{refl}_a)^{-1} \bullet \kappa_x(p)$. Based path induction at the fixed point $a$ gives it, since the case $p \equiv \mathrm{refl}_a$ is the law $s^{-1} \bullet s = \mathrm{refl}$. For $p, p' : a = x$ the constancy of $\kappa_x$ then gives $p = p'$. No step needs decisions at other base points, since based path induction keeps $a$ fixed.

For an example take $A := \mathbf{1} + \mathcal{U}_0$ and $a := \mathrm{inl}(\star)$. By @thm:pths-coproduct, $\mathrm{inl}(\star) = \mathrm{inl}(\star)$ is equivalent to $\star = \star$, so it has an element. The type $\mathrm{inl}(\star) = \mathrm{inr}(X)$ is equivalent to $\mathbf{0}$, which gives a refutation. So $d$ exists. But $\mathrm{inr}(\mathbf{2}) = \mathrm{inr}(\mathbf{2})$ is equivalent to $\mathbf{2} = \mathbf{2}$, which is not a proposition. So $A$ is not a set.
:::

::: solution exr:ntyp-groupoid-levels
The program in `examples/F11/levels` stores a groupoid as a list of components, each with the count of its objects and a Cayley table. The function `Level` follows the rule of the exercise. A product has the pairs of components as components and the products of the loop groups as loop groups. The tests check the four groupoids of @fig:ntyp-groupoids, a product with the empty groupoid, and $1000$ random pairs. For each pair of nonempty groupoids the level of the product is the larger of the two levels. If one factor is empty, the product is empty and has level $-1$. The reason is the rule itself. A product has one component exactly when both factors have one. Its loop groups are trivial exactly when all loop groups of both factors are trivial.
:::

::: solution exr:ntyp-lean-subsingleton
Two proofs of a proposition in Lean are equal by definition, by the rule of proof irrelevance. So `rfl` proves `p = q` for any `p q : a = b`.

```lean
universe u

example {α : Sort u} (a b : α) : Subsingleton (a = b) :=
  ⟨fun _ _ => rfl⟩
```

In the terms of @def:ntyp-n-type, every path type of Lean is a proposition, so every type of Lean is a set, a $0$-type. By @prop:ntyp-cumulative every type of Lean is then an $n$-type for each $n \ge 0$, and the levels above $0$ do not separate any types. This is why the universe of Lean cannot satisfy univalence: by @prop:uafe-universe-not-set, a univalent universe is not a set.
:::
