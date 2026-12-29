---
title: Solutions
---

## Check yourself

::: answer chk:trnc-opening
1. The number of socks does not depend on the sock that you take out. But it is not a question about $\lVert A \rVert$. Up to paths, that type has one point as soon as the drawer has a sock in it, so it cannot tell two socks from six.
2. Two points $\lvert x \rvert_0$ and $\lvert y \rvert_0$ are equal when there merely is a path $x = y$. The two socks of a pair are joined by a path, so they give one point. Socks of different pairs are not joined, so the pairs give three different points.
3. None. The type $\mathbf{0}$ is a proposition and so an $n$-type for each $n \ge -1$. Induction for the constant family $\mathbf{0}$, with the empty map on $A$, gives maps $\lVert A \rVert_0 \to \mathbf{0}$ and $\lVert A \rVert \to \mathbf{0}$.
:::

::: answer chk:trnc-propositional
1. The corollary needs a proof that $B$ is a proposition, and $B$ is not one. Indeed no map $\lVert B \rVert \to B$ can come from a uniform rule for all types, by @prop:trnc-no-global-choice.
2. The type $\lVert \mathbf{2} \rVert$ is a proposition by the constructor $\tau_{\mathbf{2}}$. So any two of its points are equal, and $\tau_{\mathbf{2}}(\lvert 1_{\mathbf{2}} \rvert, \lvert 0_{\mathbf{2}} \rvert)$ is a path.
3. It is a proposition, by $\tau$. There is no such map. It would send the equal points $\lvert w_7 \rvert$ and $\lvert w_{13} \rvert$ to $7$ and $13$, and @prop:pths-nat-codes refutes $7 = 13$.
:::

::: answer chk:trnc-n
1. In step 1 the two functions agree by a judgement, and $\mathrm{refl}$ is a path between them. In step 2 induction into paths gives only a path at each point, that is, a homotopy. A path between the two functions needs function extensionality.
2. $\lVert \mathbf{0} \rVert_{-2} \equiv \mathbf{1}$ by definition. The map $\mathbf{0} \to \mathbf{1}$ is not an equivalence: an inverse would send $\star$ to an element of $\mathbf{0}$.
3. No. Each $\lVert \mathbf{1} \rVert_{-1}$ is contractible, so the sum is equivalent to $\mathbf{1} + \mathbf{1}$, and this to $\mathbf{2}$ by a case split. The type $\mathbf{2}$ is not a proposition, since $0_{\mathbf{2}} \ne 1_{\mathbf{2}}$ by @prop:mltt-true-false.
:::

::: answer chk:trnc-paths
1. It says $(\lvert 2 \rvert_0 = \lvert 3 \rvert_0) \simeq \lVert 2 = 3 \rVert_{-1}$. The type $2 = 3$ maps to $\mathbf{0}$ by @prop:pths-nat-codes, and @cor:trnc-recursion extends this map to $\lVert 2 = 3 \rVert$. So $\lvert 2 \rvert_0 \ne \lvert 3 \rvert_0$.
2. The induction rule of $T = \lVert A \rVert_{n+1}$ accepts only families of $(n+1)$-types. The constant family must be an $(n+1)$-type. The universe $\mathcal{U}_i$ is not one, but $\mathcal{U}_i^{\le n}$ is, by @thm:ntyp-type-of-types.
3. It says $\Omega(\lVert A \rVert_0, \lvert a \rvert_0) \simeq \lVert \Omega(A, a) \rVert_{-1}$. The right side is a proposition with the element $\lvert \mathrm{refl}_a \rvert$, so it is contractible. This fits: the loops of a set are contractible.
:::

::: answer chk:trnc-connected
1. Its fiber over $\star$ is equivalent to $\mathbf{0}$, and $\lVert \mathbf{0} \rVert$ is empty, so it is not contractible. So the map is not $(-1)$-connected. Every map is $(-2)$-connected.
2. The map $f$ is $(-1)$-connected by @lem:trnc-unit-connected, but $\mathbf{2}$ is a set and not a proposition. A map $s : \lVert \mathbf{2} \rVert \to \mathbf{2}$ has $s(\lvert 0_{\mathbf{2}} \rvert) = s(\lvert 1_{\mathbf{2}} \rvert)$ by $\mathrm{ap}_s$ of a path from $\tau$. So $s \circ f$ is never the identity of $\mathbf{2}$, and $\mathrm{pre}_f$ is not an equivalence.
3. Such a map is $1$-connected in this volume and $2$-connected in the classical indexing.
:::

::: answer chk:trnc-images
1. It is a surjection: its fiber over $\star$ is equivalent to $\mathbf{2}$, and $\lvert 0_{\mathbf{2}} \rvert$ is an element of $\lVert \mathbf{2} \rVert$. It is not an embedding: the fiber is not a proposition, and @cor:ntyp-embedding-fibres needs propositions as fibers.
2. $\mathrm{im}_{-2}(f) \equiv \sum_{b : B} \mathbf{1}$, which is equivalent to $B$ by $\mathrm{pr}_1$, and $h_f(a) \equiv (f(a), \star)$. A map is $(-2)$-truncated when its fibers are contractible, and this holds exactly for equivalences, by @thm:eqvt-contractible-fibres.
3. The type $Y$ is an $n$-type by part 2 of @thm:ntyp-closure, so $\mathrm{isTrunc}_n(Y)$ has an element. It is a proposition by part 5 of @thm:ntyp-closure. A proposition with an element is contractible.
:::

::: answer chk:trnc-quotients
1. $A / R$ is contractible, with center $[0_{\mathbf{2}}]$. The family $x \mapsto ([0_{\mathbf{2}}] = x)$ is a family of propositions, so part 1 of @prop:trnc-quotient-induction reduces it to $x \equiv [a]$. There $q(0_{\mathbf{2}}, a, \star)$ is the path.
2. In steps 2 and 3. Step 2 uses $\theta$ to show that $h_a$ respects $R$, and step 3 uses it to show that $k$ respects $R$.
3. $A / R$ is a set by the constructor $\tau^0$ of the $0$-truncation. The path types of a set are propositions.
:::

::: answer chk:trnc-connectivity
1. With $A := \mathbf{1}$ it says that $\mathbf{1} * B$ is $(n + m + 2)$-connected for every $n$, if $B$ is $m$-connected. Since $m \ge -2$, the type $\mathbf{1} * B$ is $k$-connected for every $k$. The theorem by itself does not say that $\mathbf{1} * B$ is contractible.
2. At level $n - n - 2 = -2$. So $\mathrm{pre}_f$ has contractible fibers and is an equivalence, which is part 1 of @thm:trnc-connected-induction.
3. The circle is defined by $\mathrm{base}$ and $\mathrm{loop}$, not as $\Sigma \mathbf{2}$, and $S^{n+1} \equiv \Sigma S^n$ holds only for $n \ge 1$ in @def:hits-spheres. Part 1 gives the connectivity of $\Sigma \mathbf{2}$, and the equivalence carries it to $S^1$.
:::

::: answer chk:trnc-known
1. The factorization of a map into an $n$-connected map and an $n$-truncated map, as in @thm:trnc-image-factorization. It belongs to the $n$-truncation as a modality.
2. The map $s \circ \lvert \cdot \rvert$. For $x, y : X$, $\mathrm{ap}_s$ of the path $\tau_X(\lvert x \rvert, \lvert y \rvert)$ is a path $s(\lvert x \rvert) = s(\lvert y \rvert)$.
3. It is a $0$-truncation, and $\lVert \Omega^k(A, a) \rVert_0$ is a set by the constructor $\tau^0$.
:::

## Exercises

::: solution exr:trnc-inhabited
The type $\lVert A \rVert$ is a proposition by $\tau_A$, and $\lvert a \rvert$ is an element. A proposition with an element is contractible, by @prop:ntyp-prop-characterization. The center is $\lvert a \rvert$, and $z \mapsto \tau_A(\lvert a \rvert, z)$ is a contraction. The proof uses no axiom.
:::

::: solution exr:trnc-prop-itself
Apply @cor:trnc-recursion to $B := P$ and $f := \mathrm{id}_P$. It gives $r : \lVert P \rVert \to P$ with $r(\lvert p \rvert) \equiv p$. Both $P$ and $\lVert P \rVert$ are propositions, the second by $\tau_P$. So @lem:ntyp-logical-equivalence makes $\lvert \cdot \rvert$ an equivalence with inverse $r$. The proof uses no axiom.
:::

::: solution exr:trnc-surjective-fin
By @thm:pths-coproduct, used several times, a path type between two elements of $\mathrm{Fin}(k)$ is contractible if the names agree and maps to $\mathbf{0}$ if they differ.

1. The map $f$ is a surjection. A case split on $b : \mathrm{Fin}(3)$ gives the element of $\lVert \mathrm{fib}_f(b) \rVert$: take $\lvert (0, \mathrm{refl}) \rvert$, $\lvert (1, \mathrm{refl}) \rvert$ and $\lvert (2, \mathrm{refl}) \rvert$ for $b = 0, 1, 2$.
2. The map $g$ is not. Let $(a, p) : \mathrm{fib}_g(2)$. A case split on $a$ makes $p$ a path $0 = 2$ or $1 = 2$ in $\mathrm{Fin}(3)$, and each maps to $\mathbf{0}$. So there is a map $\mathrm{fib}_g(2) \to \mathbf{0}$, and @cor:trnc-recursion extends it to $\lVert \mathrm{fib}_g(2) \rVert \to \mathbf{0}$. An element of $\prod_b \lVert \mathrm{fib}_g(b) \rVert$ would give an element of $\mathbf{0}$ at $b = 2$.
3. The comparison. Up to paths, $\mathrm{fib}_f(0)$ has one element $(0, \mathrm{refl})$ and $\mathrm{fib}_f(2)$ has one element $(2, \mathrm{refl})$. The fiber $\mathrm{fib}_f(1)$ has two, $(1, \mathrm{refl})$ and $(3, \mathrm{refl})$, and they differ, since $\mathrm{ap}_{\mathrm{pr}_1}$ would give $1 = 3$. A section $s$ of $\mathrm{fib}_f$ is fixed up to paths by $s(0)$, $s(1)$ and $s(2)$, by a case split on $\mathrm{Fin}(3)$ and function extensionality. So $\prod_b \mathrm{fib}_f(b)$ has two elements: the two sections of $f$. The type $\prod_b \lVert \mathrm{fib}_f(b) \rVert$ is a proposition by part 4 of @thm:ntyp-closure, so it has one element up to paths.

The truncation forgets which of the two points $1$ and $3$ a section picks over $1$. A surjection says that each fiber is merely inhabited, and it chooses no section.
:::

::: solution exr:trnc-join-examples
By part 2 of @cor:trnc-spheres, $S^1$, $S^2$ and $S^3$ are $0$-, $1$- and $2$-connected. All spheres lie in $\mathcal{U}_0$.

1. $S^1 * S^1$ is $(0 + 0 + 2)$-connected, that is, $2$-connected, by @thm:trnc-join-connectivity.
2. $S^2 * S^3$ is $(1 + 2 + 2)$-connected, that is, $5$-connected.
3. $S^2 * S^2$ is $4$-connected, so $\Sigma(S^2 * S^2)$ is $5$-connected by part 1 of @cor:trnc-spheres.

Now the check. By @cor:hits-join-of-spheres, $S^1 * S^1 \simeq S^3$ and $S^2 * S^3 \simeq S^6$. Also $S^2 * S^2 \simeq S^5$, and the suspension respects equivalences, by the first paragraph of the proof of @cor:hits-join-circles. So $\Sigma(S^2 * S^2) \simeq \Sigma S^5 \equiv S^6$. By @cor:trnc-spheres, $S^3$ is $2$-connected and $S^6$ is $5$-connected. Part 3 of @lem:trnc-functor and part 2 of @thm:ntyp-closure carry connectivity along an equivalence. So both routes give $2$, $5$ and $5$. The second route uses the univalence axiom for $\mathcal{U}_0$.
:::

::: solution exr:trnc-product
For $n = -2$ the map is $\star \mapsto (\star, \star)$ from $\mathbf{1}$ to $\mathbf{1} \times \mathbf{1}$. Both types are contractible, and a map between contractible types is an equivalence. Let $n \ge -1$, and put $L := \lVert A \times B \rVert_n$ and $M := \lVert A \rVert_n \times \lVert B \rVert_n$. Both are $n$-types, $M$ by part 3 of @thm:ntyp-closure.

1. The map $\varphi : L \to M$ comes from induction for the constant family $M$, with $d((a, b)) := (\lvert a \rvert_n, \lvert b \rvert_n)$ by induction on pairs.
2. The map $\psi : M \to L$. The type $\lVert B \rVert_n \to L$ is an $n$-type by part 4 of @thm:ntyp-closure, which uses function extensionality for $\mathcal{U}_i$. Induction on $u : \lVert A \rVert_n$ into it, with $\lvert a \rvert_n \mapsto \mathrm{ind}_n(\lvert b \rvert_n \mapsto \lvert (a, b) \rvert_n)$, gives $\psi_0 : \lVert A \rVert_n \to (\lVert B \rVert_n \to L)$. Put $\psi((u, v)) := \psi_0(u)(v)$. Then $\psi((\lvert a \rvert_n, \lvert b \rvert_n)) \equiv \lvert (a, b) \rvert_n$.
3. $\psi \circ \varphi \sim \mathrm{id}_L$ by induction into paths. At $\lvert (a, b) \rvert_n$ both sides are $\lvert (a, b) \rvert_n$.
4. $\varphi \circ \psi \sim \mathrm{id}_M$. Induction on pairs gives $(u, v)$. For fixed $v$, the family $u \mapsto (\varphi(\psi((u, v))) = (u, v))$ is a family of path types in the $n$-type $M$, so induction reduces it to $u \equiv \lvert a \rvert_n$. Induction on $v$ in the same way gives $v \equiv \lvert b \rvert_n$. There both sides are $(\lvert a \rvert_n, \lvert b \rvert_n)$.

Part 2 of @lem:eqvt-biinv-inverse gives the equivalence. Function extensionality is used only in step 2, to make a function type an $n$-type. Unlike @cor:trnc-sum, no outer truncation is needed, since a product of $n$-types is an $n$-type.
:::

::: solution exr:trnc-image-least
Both sides are propositions, by part 4 of @thm:ntyp-closure, which uses function extensionality. So by @lem:ntyp-logical-equivalence it is enough to give maps both ways.

1. Let $d : \prod_a S(f(a))$, and fix $b$. The type $S(b)$ is a proposition, so @cor:trnc-recursion turns the map $(a, p) \mapsto \mathrm{transport}^S(p, d(a))$ on $\mathrm{fib}_f(b)$ into a map $\lVert \mathrm{fib}_f(b) \rVert \to S(b)$.
2. Let $e : \prod_b (\lVert \mathrm{fib}_f(b) \rVert \to S(b))$. Put $d(a) := e(f(a))(\lvert (a, \mathrm{refl}_{f(a)}) \rvert)$.

A subtype of $B$ is a family $S$ of propositions, with the map $\mathrm{pr}_1 : \sum_b S(b) \to B$. A map $h : A \to \sum_b S(b)$ with $\mathrm{pr}_1 \circ h \sim f$ is the same as an element of $\prod_a S(f(a))$, by step 2 of the proof of @thm:trnc-image-factorization. So the left side says that $f$ factors through $S$. The right side says that each point of $\mathrm{im}(f)$ lies in $S$. Since $f \equiv g_f \circ h_f$ factors through $\mathrm{im}(f)$ itself, $\mathrm{im}(f)$ is the least subtype through which $f$ factors.
:::

::: solution exr:trnc-constant-maps
Let $c$ be the center of the contractible type $\lVert A \rVert_0$.

1. The map $\kappa(y) := \lambda w.\, y$ is an equivalence $B \simeq (\lVert A \rVert_0 \to B)$. Its inverse is $g \mapsto g(c)$. One composite is $\mathrm{id}_B$ by a judgement. For the other, $\mathrm{ap}_g$ of a path $c = w$ gives $g(c) = g(w)$ for each $w$, and function extensionality gives $\lambda w.\, g(c) = g$.
2. Precomposition with $\lvert \cdot \rvert_0$ is an equivalence $(\lVert A \rVert_0 \to B) \simeq (A \to B)$, by part 2 of @prop:trnc-universal, since $B$ is a set.

The composite of the two maps sends $y$ to $\lambda a.\, y \equiv \mathrm{const}(y)$. A composite of equivalences is an equivalence, by @prop:eqvt-two-of-three. The proof uses function extensionality for $\mathcal{U}_{\max(i, j)}$, and the same proof works at each level $n$.
:::

::: solution exr:trnc-circle-not-simply
Let $Y := \mathcal{U}_0^{\le 0} \equiv \sum_{X : \mathcal{U}_0} \mathrm{isTrunc}_0(X)$, a type of $\mathcal{U}_1$. It is a $1$-type by @thm:ntyp-type-of-types, with the axiom for $\mathcal{U}_0$. Suppose that $S^1$ is $1$-connected. Then @cor:trnc-connected-constant with $j := 1$ makes $\mathrm{const} : Y \to (S^1 \to Y)$ an equivalence, with function extensionality for $\mathcal{U}_1$.

1. The map. Let $u : \mathrm{isTrunc}_0(\mathbf{2})$, from @thm:ntyp-hedberg. Each $\mathrm{isTrunc}_0(X)$ is a proposition by part 5 of @thm:ntyp-closure. So by @prop:ntyp-subtype-paths there is $\ell : (\mathbf{2}, u) = (\mathbf{2}, u)$ with $\mathrm{ap}_{\mathrm{pr}_1}(\ell) = \mathrm{ua}(\mathrm{exch})$. Let $t := \mathrm{rec}((\mathbf{2}, u), \ell) : S^1 \to Y$, as in @lem:hits-circle-rec. Then $\mathrm{ap}_t(\mathrm{loop}) = \ell$.
2. The map is constant. Put $y := \mathrm{const}^{-1}(t)$. Then $\mathrm{const}(y) = t$, and $\mathrm{happly}$ of this path gives $H : \prod_x y = t(x)$. By @prop:pths-naturality for $\mathrm{loop}$, $H(\mathrm{base}) \bullet \mathrm{ap}_t(\mathrm{loop}) = \mathrm{ap}_{\mathrm{const}(y)}(\mathrm{loop}) \bullet H(\mathrm{base})$. The map $\mathrm{const}(y)$ is constant, so $\mathrm{ap}_{\mathrm{const}(y)}(\mathrm{loop}) = \mathrm{refl}$: by based path induction, a constant map sends every path to $\mathrm{refl}$. Cancel $H(\mathrm{base})$ with @thm:idty-groupoid. So $\ell = \mathrm{ap}_t(\mathrm{loop}) = \mathrm{refl}$.
3. The contradiction. Apply $\mathrm{ap}_{\mathrm{pr}_1}$: $\mathrm{ua}(\mathrm{exch}) = \mathrm{refl}_{\mathbf{2}}$. Transport $0_{\mathbf{2}}$ along both sides in the family $X \mapsto X$. Part 1 of @lem:uafe-transport-ua gives $\mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$ on the left, and the right gives $0_{\mathbf{2}}$. So $1_{\mathbf{2}} = 0_{\mathbf{2}}$, against @prop:mltt-true-false.

This proof uses no truncation of a path type, unlike @ex:trnc-circle-truncations. It uses the universe $\mathcal{U}_1$ in place of the codes of @prop:hits-loop-nontrivial.
:::

::: solution exr:trnc-connected-compose
For a family $P$ over $C$ we have $\mathrm{pre}_{g \circ f} \equiv \mathrm{pre}_f \circ \mathrm{pre}_g$, where $\mathrm{pre}_g : \prod_c P(c) \to \prod_b P(g(b))$ and $\mathrm{pre}_f : \prod_b P(g(b)) \to \prod_a P(g(f(a)))$. If $P$ is a family of $n$-types, so is $P \circ g$.

1. Let $f$ and $g$ be $n$-connected, and let $P : C \to \mathcal{U}_i$ be a family of $n$-types. By part 1 of @thm:trnc-connected-induction, $\mathrm{pre}_g$ and $\mathrm{pre}_f$ are equivalences, so their composite is one. Its inverse gives, for each $d$, a section $s$ with a path $s \circ g \circ f = d$, and $\mathrm{happly}$ turns it into a homotopy. Part 2 of @thm:trnc-connected-induction makes $g \circ f$ $n$-connected.
2. Let $f$ and $g \circ f$ be $n$-connected. Then $\mathrm{pre}_f$ and $\mathrm{pre}_{g \circ f}$ are equivalences, so $\mathrm{pre}_g$ is one by @prop:eqvt-two-of-three. Part 2 of the theorem makes $g$ $n$-connected, as in step 1.

Both parts use function extensionality for $\mathcal{U}_i$, through part 1 of the theorem.
:::

::: solution exr:trnc-base-point
The type $\lVert \mathbf{1} \rVert_0$ is contractible by @cor:trnc-of-ntype, and $\lVert S^1 \rVert_0$ is contractible by @ex:trnc-circle-truncations. A map between contractible types is an equivalence, so $\lVert \hat b \rVert_0$ is one.

By @prop:trnc-point-connected with $n := 1$, $S^1$ is $1$-connected exactly when $\hat b$ is $0$-connected. By @ex:trnc-circle-truncations, $S^1$ is not $1$-connected. So $\hat b$ is not $0$-connected. This step uses the univalence axioms for $\mathcal{U}_0$ and $\mathcal{U}_1$.

For the last claim, let $g : S^1 \to \mathbf{1}$. It is $0$-connected, since $S^1$ is $0$-connected, by the low case 3 after @def:trnc-connected. The composite $g \circ \hat b : \mathbf{1} \to \mathbf{1}$ has contractible fibers, so it is $n$-connected for each $n$. But $\hat b$ is not $0$-connected. So $g \circ \hat b$ and $g$ are $0$-connected while $\hat b$ is not. Also, a map that is an equivalence on $\lVert \cdot \rVert_0$ need not be $0$-connected.
:::

::: solution exr:trnc-suspension-prop
For $p : P$ let $e_p : \mathbf{1} \simeq P$ be the map $\star \mapsto p$. It is an equivalence, since both types are contractible.

1. Codes. Define $\mathrm{code} : \Sigma P \to \mathcal{U}_i$ by the induction of @def:hits-pushout for the constant family $\mathcal{U}_i$, with $\mathrm{code}(\mathrm{N}) \equiv \mathbf{1}$ and $\mathrm{code}(\mathrm{S}) \equiv P$. Over $\mathrm{merid}(p)$ we need a path from the transport of $\mathbf{1}$ to $P$. Transport in a constant family is the identity up to a path, by based path induction, and we follow this path by $\mathrm{ua}(e_p)$.
2. Each $\mathrm{code}(x)$ is a proposition. The family $x \mapsto \mathrm{isProp}(\mathrm{code}(x))$ is a family of propositions, by part 5 of @thm:ntyp-closure. Induction on $\Sigma P$ into it needs a value at $\mathrm{N}$ and at $\mathrm{S}$, since a path over $\mathrm{merid}(p)$ in a family of propositions always exists. Both $\mathbf{1}$ and $P$ are propositions.
3. Encode. For $q : \mathrm{N} = x$ put $\mathrm{encode}_x(q) := \mathrm{transport}^{\mathrm{code}}(q, \star)$.
4. Decode. Let $F(x) := (\mathrm{code}(x) \to (\mathrm{N} = x))$. Put $d_{\mathrm{N}}(c) := \mathrm{refl}_{\mathrm{N}}$ and $d_{\mathrm{S}}(v) := \mathrm{merid}(v)$. Over $\mathrm{merid}(p)$ we need $\mathrm{transport}^F(\mathrm{merid}(p), d_{\mathrm{N}}) = d_{\mathrm{S}}$. By @prop:pths-transport-functions the left side is $\lambda v.\, \mathrm{transport}^{\mathrm{N} = -}(\mathrm{merid}(p), \mathrm{refl}_{\mathrm{N}})$, since $d_{\mathrm{N}}$ is constant. By based path induction, $\mathrm{transport}^{\mathrm{N} = -}(r, \mathrm{refl}) = r$ for each path $r$ from $\mathrm{N}$. For $v : P$ we have $p = v$, since $P$ is a proposition, so $\mathrm{merid}(p) = \mathrm{merid}(v)$. Function extensionality gives the path. The induction gives $\mathrm{decode}_x : F(x)$ with $\mathrm{decode}_{\mathrm{N}} \equiv d_{\mathrm{N}}$.
5. The composites. For $c : \mathrm{code}(x)$ the path $\mathrm{encode}_x(\mathrm{decode}_x(c)) = c$ exists, since $\mathrm{code}(x)$ is a proposition. For $q : \mathrm{N} = x$, based path induction on $q$ with $x$ free reduces $\mathrm{decode}_x(\mathrm{encode}_x(q)) = q$ to $\mathrm{decode}_{\mathrm{N}}(\star) \equiv \mathrm{refl}_{\mathrm{N}}$.

So $(\mathrm{N} = x) \simeq \mathrm{code}(x)$ for each $x$, by part 2 of @lem:eqvt-biinv-inverse. At $x \equiv \mathrm{S}$ this is $(\mathrm{N} = \mathrm{S}) \simeq P$.

Now $\Sigma P$ is a set. The family $x \mapsto \prod_y \mathrm{isProp}(x = y)$ is a family of propositions, by parts 4 and 5 of @thm:ntyp-closure. So induction on $x$ reduces the claim to $x \equiv \mathrm{N}$ and $x \equiv \mathrm{S}$. For $\mathrm{N}$, each $\mathrm{N} = y$ is equivalent to the proposition $\mathrm{code}(y)$, so it is a proposition by part 2 of @thm:ntyp-closure. For $\mathrm{S}$, repeat the proof with $\mathrm{N}$ and $\mathrm{S}$ exchanged: use $\mathrm{code}'(\mathrm{N}) \equiv P$, $\mathrm{code}'(\mathrm{S}) \equiv \mathbf{1}$, the path $\mathrm{ua}(e_p)^{-1}$ over $\mathrm{merid}(p)$, and $\mathrm{merid}(v)^{-1}$ in place of $\mathrm{merid}(v)$. The new step is the path over $\mathrm{merid}(p)$ for decode. The transport of $v \mapsto \mathrm{merid}(v)^{-1}$ is a function on $\mathbf{1}$. It sends $c$ to $\mathrm{merid}(p')^{-1} \bullet \mathrm{merid}(p)$ for some $p' : P$. Since $p' = p$, this is equal to $\mathrm{refl}_{\mathrm{S}}$, the value of the decoding at $\mathrm{S}$. The proof gives $(\mathrm{S} = y) \simeq \mathrm{code}'(y)$. The proof uses the univalence axiom for $\mathcal{U}_i$.
:::

::: solution exr:trnc-diaconescu
Assume $\mathrm{AC}_{i, i}$, and let $P : \mathcal{U}_i$ be a proposition. We prove $P + \neg P$.

1. The goal is a proposition. The type $\neg P \equiv (P \to \mathbf{0})$ is a proposition by part 4 of @thm:ntyp-closure. A pair in $P \times \neg P$ gives an element of $\mathbf{0}$. So $P + \neg P$ is a proposition by @exr:ntyp-sum-prop.
2. The data. $X := \Sigma P$ is a set in $\mathcal{U}_i$, by @exr:trnc-suspension-prop. Put $Y(x) := \mathrm{fib}_f(x)$. Each $Y(x)$ is a set, by part 3 of @thm:ntyp-closure, since $\mathbf{2}$ and $\Sigma P$ are sets.
3. $f$ is a surjection. The family $x \mapsto \lVert \mathrm{fib}_f(x) \rVert$ is a family of propositions. So induction on $\Sigma P$ needs only the values $\lvert (0_{\mathbf{2}}, \mathrm{refl}) \rvert$ at $\mathrm{N}$ and $\lvert (1_{\mathbf{2}}, \mathrm{refl}) \rvert$ at $\mathrm{S}$.
4. Choice. $\mathrm{AC}_{i, i}$ gives an element of $\lVert \prod_x \mathrm{fib}_f(x) \rVert$. By step 1 and @cor:trnc-recursion we may assume a section $s : \prod_x \mathrm{fib}_f(x)$. Write $s(x) \equiv (g(x), w(x))$ with $w(x) : f(g(x)) = x$.
5. Cases. The type $\mathbf{2}$ has decidable equality, by @lem:ntyp-decidable-closure. So we have an element of $(g(\mathrm{N}) = g(\mathrm{S})) + \neg(g(\mathrm{N}) = g(\mathrm{S}))$. In the first case let $e : g(\mathrm{N}) = g(\mathrm{S})$. Then $w(\mathrm{N})^{-1} \bullet \mathrm{ap}_f(e) \bullet w(\mathrm{S})$ is a path $\mathrm{N} = \mathrm{S}$, and @exr:trnc-suspension-prop turns it into an element of $P$. In the second case let $m : \neg(g(\mathrm{N}) = g(\mathrm{S}))$. For $p : P$ we have $\mathrm{ap}_g(\mathrm{merid}(p)) : g(\mathrm{N}) = g(\mathrm{S})$, so $m(\mathrm{ap}_g(\mathrm{merid}(p))) : \mathbf{0}$. This gives $\neg P$.

The proof uses the univalence axiom for $\mathcal{U}_i$, through @exr:trnc-suspension-prop, and function extensionality. The set $\Sigma P$ plays the part of the quotient of $\mathbf{2}$ that identifies $0_{\mathbf{2}}$ and $1_{\mathbf{2}}$ exactly when $P$ holds. F7 proves the same implication in the type theory of Lean (@thm:lkern-diaconescu). There choice is the axiom `Classical.choice`, which picks an element of any nonempty type, and the proof uses predicates on `Prop` in place of $\Sigma P$.
:::

::: solution exr:trnc-weakly-constant
The proof follows Kraus, Escardó, Coquand and Altenkirch, with the proof of part 1 due to Sattler [@krausescardocoquandaltenkirch2017, Lemma 4.1]. They write $\mathrm{Fix}(f)$ with the path $x = f(x)$, and we use $f(x) = x$.

Part 1. By @prop:ntyp-prop-characterization it is enough to give a map $\mathrm{Fix}(f) \to \mathrm{isContr}(\mathrm{Fix}(f))$. Let $(x_0, p_0) : \mathrm{Fix}(f)$. For $x : X$ the map $q \mapsto c(x_0, x) \bullet q$ goes from $f(x) = x$ to $f(x_0) = x$. It is an equivalence, with inverse $q' \mapsto c(x_0, x)^{-1} \bullet q'$, by @thm:idty-groupoid. By part 1 of @thm:eqvt-total,
$$ \mathrm{Fix}(f) \simeq \sum_{x : X} \bigl(f(x_0) = x\bigr) \equiv \mathrm{singl}(f(x_0)). $$
The right side is contractible by @prop:eqvt-singleton, so $\mathrm{Fix}(f)$ is contractible by part 2 of @thm:ntyp-closure. Only the point $x_0$ is used, and not the path $p_0$.

Part 2. Let $s : \lVert X \rVert \to X$. Then $s \circ \lvert \cdot \rvert$ is weakly constant, with $c(x, y) := \mathrm{ap}_s(\tau_X(\lvert x \rvert, \lvert y \rvert))$. Conversely, let $f$ be weakly constant with $c$. The map $x \mapsto (f(x), c(f(x), x))$ goes from $X$ to $\mathrm{Fix}(f)$, since $c(f(x), x) : f(f(x)) = f(x)$. By part 1 and @cor:trnc-recursion it extends to $\lVert X \rVert \to \mathrm{Fix}(f)$. Follow it by $\mathrm{pr}_1$.

No axiom is used. The theorem shows a surprise: a map $\lVert X \rVert \to X$ needs only a weakly constant endomap, not a choice of a point [@krausescardocoquandaltenkirch2017, Theorem 4.5].
:::

::: solution exr:trnc-integers
Each $R(x, y)$ is a path type of the set $\mathbb{N}$ (@ex:ntyp-nat-hedberg), so a proposition. We use the laws of addition on $\mathbb{N}$: associativity, commutativity, and cancellation $m + k = n + k \to m = n$. Each follows by induction on the last variable, and cancellation uses $(\mathrm{succ}(m) = \mathrm{succ}(n)) \simeq (m = n)$ of @prop:pths-nat-codes. With them, $R$ is reflexive, symmetric and transitive.

1. Representatives. Let $\mathrm{rep}(\mathrm{zero}) := (0, 0)$, $\mathrm{rep}(\mathrm{pos}(n)) := (n + 1, 0)$ and $\mathrm{rep}(\mathrm{neg}(n)) := (0, n + 1)$. If $R(\mathrm{rep}(z), \mathrm{rep}(z'))$, then $z = z'$. Check the nine cases: for example $R((n + 1, 0), (0, m + 1))$ says $n + 1 + m + 1 = 0$, which maps to $\mathbf{0}$ by @prop:pths-nat-codes, and $R((n + 1, 0), (m + 1, 0))$ gives $n = m$.
2. The map down. Define $h : \mathbb{N} \times \mathbb{N} \to \mathbb{Z}$ by $h(0, 0) := \mathrm{zero}$, $h(0, b + 1) := \mathrm{neg}(b)$, $h(a + 1, 0) := \mathrm{pos}(a)$ and $h(a + 1, b + 1) := h(a, b)$. Then $h(\mathrm{rep}(z)) \equiv z$ in each case.
3. Each pair is related to its representative: $R(x, \mathrm{rep}(h(x)))$. By induction on $a$ for all $b$: the first three cases are reflexivity. In the case $(a + 1, b + 1)$, put $(c, d) := \mathrm{rep}(h(a, b))$. The hypothesis gives $a + d = c + b$. Apply $\mathrm{succ}$ to both sides, and use the laws of addition to get $(a + 1) + d = c + (b + 1)$.
4. $h$ respects $R$. If $R(x, y)$, then symmetry and transitivity with step 3 give $R(\mathrm{rep}(h(x)), \mathrm{rep}(h(y)))$, and step 1 gives $h(x) = h(y)$.

The type $\mathbb{Z}$ is a set by the remark after @ex:ntyp-nat-hedberg. Part 2 of @prop:trnc-quotient-induction gives $\bar h : (\mathbb{N} \times \mathbb{N}) / R \to \mathbb{Z}$ with paths $\bar h([x]) = h(x)$. Put $\psi(z) := [\mathrm{rep}(z)]$. Then $\bar h(\psi(z)) = h(\mathrm{rep}(z)) \equiv z$. For $\psi(\bar h(u)) = u$, the family is a family of propositions, since the quotient is a set. Part 1 of @prop:trnc-quotient-induction reduces it to $u \equiv [x]$. There $\mathrm{ap}_\psi$ of the path $\bar h([x]) = h(x)$, followed by $q$ applied to the symmetric form of step 3, gives $\psi(\bar h([x])) = [x]$. Part 2 of @lem:eqvt-biinv-inverse gives the equivalence. The proof uses function extensionality for $\mathcal{U}_0$ and no univalence.
:::

::: solution exr:trnc-generated-relation
Each $\tilde R(a, b)$ is a proposition by $\tau$. Since $\tilde R$ and the path types of a set quotient are propositions, @cor:trnc-recursion lets each proof below start from an element of some $Z_k(a, b)$.

1. Reflexivity: $\lvert (0, \mathrm{refl}_a) \rvert$.
2. Transitivity. A map $Z_k(a, b) \times Z_l(b, c) \to Z_{k + l}(a, c)$ comes from induction on $l$. For $l = 0$ transport along the path $b = c$. For $l + 1$ the element is $(c', z, w)$ with $z : Z_l(b, c')$ and $w$ a step from $c'$ to $c$. The hypothesis of induction applied to $z$ gives $Z_{k + l}(a, c')$, and $w$ extends it to $Z_{k + l + 1}(a, c)$.
3. Symmetry. A map $Z_k(a, b) \to Z_k(b, a)$ comes from induction on $k$. For $k = 0$ invert the path. For $k + 1$ the element is $(c, z, w)$. The step $w$ with its two sides exchanged lies in $Z_1(b, c)$. The hypothesis gives $Z_k(c, a)$, and transitivity gives $Z_{1 + k}(b, a)$. The path $1 + k = k + 1$ carries it to $Z_{k + 1}(b, a)$.

Now the two quotients. The map $\alpha$ comes from part 2 of @prop:trnc-quotient-induction applied to $a \mapsto [a]_{\tilde R}$. It respects $R$, since $r : R(a, b)$ gives $\lvert (1, (a, \mathrm{refl}_a, \mathrm{inl}(r))) \rvert : \tilde R(a, b)$, and $q$ gives $[a]_{\tilde R} = [b]_{\tilde R}$. The map $\beta$ comes from $a \mapsto [a]_R$. It respects $\tilde R$: from $Z_k(a, b)$, induction on $k$ gives $[a]_R = [b]_R$. For $k = 0$ take $\mathrm{ap}$ of the path. For $k + 1$, follow the path $[a]_R = [c]_R$ from the hypothesis by $q(c, b, r)$ or by $q(b, c, r)^{-1}$.

For $\beta(\alpha(x)) = x$ the family is a family of propositions, so part 1 of @prop:trnc-quotient-induction reduces it to $x \equiv [a]_R$. There $\mathrm{ap}_\beta$ of the path $\alpha([a]_R) = [a]_{\tilde R}$, followed by the path $\beta([a]_{\tilde R}) = [a]_R$, gives the claim. The other composite is the same. Part 2 of @lem:eqvt-biinv-inverse gives the equivalence, and it sends $[a]$ to $[a]$ up to a path. Both quotients use function extensionality, and the proof uses no univalence.
:::

::: solution exr:trnc-image-count
A map $\mathrm{Fin}(3) \to \mathrm{Fin}(4)$ is a list of three values, so there are $4^3 = 64$ maps. A map with image exactly a set $S$ of $s$ points is a surjection onto $S$. There are $\binom{4}{s}$ choices of $S$.

1. $s = 1$: one surjection onto each point, so $4$ maps.
2. $s = 2$: there are $2^3 - 2 = 6$ surjections onto a set of two points, so $6 \cdot 6 = 36$ maps.
3. $s = 3$: the surjections from three points onto three points are the $3! = 6$ bijections, so $4 \cdot 6 = 24$ maps.

The sum is $4 + 36 + 24 = 64$. The image of $f$ contains every value of $f$, and every subset that contains every value of $f$ contains the image. This is @exr:trnc-image-least for finite sets.

The program lists all maps from $n$ points to $k$ points. For each map it computes the image, counts the maps by the size of the image, and checks that the image is the least subset through which the map factors. The test compares the counts with $\binom{k}{s}$ times the number of surjections onto $s$ points, for $n, k \le 4$.

```go file=examples/F11/truncation/truncation.go region=images
// Image returns the sorted list of the values of the map f from the points
// 0 to len(f)-1 to the points 0 to k-1.
func Image(f []int, k int) []int {
    in := make([]bool, k)
    for _, b := range f {
        in[b] = true
    }
    var im []int
    for b, ok := range in {
        if ok {
            im = append(im, b)
        }
    }
    return im
}

// ImageCounts returns a list c with c[s] the number of maps from n points
// to k points whose image has s points.
func ImageCounts(n, k int) []int {
    counts := make([]int, k+1)
    if k == 0 {
        if n == 0 {
            counts[0] = 1
        }
        return counts
    }
    f := make([]int, n)
    for {
        counts[len(Image(f, k))]++
        i := 0
        for i < n && f[i] == k-1 {
            f[i] = 0
            i++
        }
        if i == n {
            return counts
        }
        f[i]++
    }
}

// LeastSubset reports whether the image of f is the least subset of the
// points 0 to k-1 through which f factors. A subset is a bit mask, and f
// factors through it if the mask contains every value of f.
func LeastSubset(f []int, k int) bool {
    im := 0
    for _, b := range Image(f, k) {
        im |= 1 << b
    }
    for s := 0; s < 1<<k; s++ {
        factors := true
        for _, b := range f {
            if s&(1<<b) == 0 {
                factors = false
            }
        }
        if s == im && !factors {
            return false
        }
        if factors && im&^s != 0 {
            return false
        }
    }
    return true
}
```

The check covers maps between finite sets. Here each $\lVert \mathrm{fib}_f(b) \rVert$ is contractible or empty, as in @ex:trnc-image-fin, so $\mathrm{im}(f)$ is a subset in the usual sense. The program checks nothing about types with nontrivial paths.
:::

::: solution exr:trnc-lean-range
```lean
import Mathlib.Data.Set.Image

example {α β : Type} (f : α → β) :
    Function.Surjective (Set.rangeFactorization f) ∧
    Function.Injective (Subtype.val : Set.range f → β) ∧
    Subtype.val ∘ Set.rangeFactorization f = f ∧
    ∀ S : Set β, (∀ a, f a ∈ S) → Set.range f ⊆ S := by
  refine ⟨Set.rangeFactorization_surjective, Subtype.val_injective, rfl, ?_⟩
  intro S hS
  exact Set.range_subset_iff.mpr hS
```

Checked with Lean 4.36.0 on our test machine.

In Lean, `Set.range f` is a subset of `β` with membership in `Prop`, the counterpart of $\mathrm{im}(f)$. The proof of surjectivity in Mathlib unpacks an element of `∃ a, f a = b`, a proposition, to name a preimage. This is the step that @def:trnc-image makes explicit with $\lVert \mathrm{fib}_f(b) \rVert$. The factorization holds by `rfl`, as $g_f \circ h_f \equiv f$ holds by a judgement in @sec:trnc-images. Lean has no counterpart of the $n$-image for $n \ge 0$, since its equality is proof irrelevant.
:::
