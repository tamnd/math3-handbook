---
title: Solutions
---

## Check yourself

::: answer chk:uafe-opening
1. The table of "and" is $0_{\mathbf{2}}, 0_{\mathbf{2}}, 0_{\mathbf{2}}, 1_{\mathbf{2}}$ at the four pairs, in this order. Renaming sends an entry $(x, y) \mapsto z$ to $(\mathrm{exch}(x), \mathrm{exch}(y)) \mapsto \mathrm{exch}(z)$. This gives $(1, 1) \mapsto 1$, $(1, 0) \mapsto 1$, $(0, 1) \mapsto 1$ and $(0, 0) \mapsto 0$, which is the table of "or".
2. The identity matching changes no entry, so we get the table of "or" again.
3. Renaming sends $x \mapsto 0_{\mathbf{2}}$ to $\mathrm{exch}(x) \mapsto \mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$. Since $\mathrm{exch}(x)$ runs through all of $\mathbf{2}$, we get the constant function with value $1_{\mathbf{2}}$.
:::

::: answer chk:uafe-univalence
1. The term $\mathrm{ua}$ is a component of the element of $\mathrm{biinv}(\mathrm{idtoeqv})$ that the axiom gives. The axiom has no computation rule, so $\mathrm{ua}(\mathrm{id}_A)$ does not compute. The path $\theta_{\mathrm{refl}_A} : \mathrm{ua}(\mathrm{id}_A) = \mathrm{refl}_A$ replaces the judgement, since $\mathrm{idtoeqv}(\mathrm{refl}_A) \equiv \mathrm{id}_A$ (part 1 of @prop:uafe-ua-laws).
2. Part 1 of @prop:pths-transport-laws gives a path to $\mathrm{transport}(\mathrm{ua}(\mathrm{exch}), \mathrm{transport}(\mathrm{ua}(\mathrm{exch}), 0_{\mathbf{2}}))$. By @ex:uafe-exchange the inner transport is equal to $1_{\mathbf{2}}$, and then the outer one is equal to $0_{\mathbf{2}}$. So the result is $0_{\mathbf{2}}$ up to a path.
3. Part 3 of @prop:uafe-ua-laws gives $\mathrm{ua}(\tau) \bullet \mathrm{ua}(\tau) = \mathrm{ua}(\tau \circ \tau)$. The map of $\tau \circ \tau$ is the identity at each point, so $\tau \circ \tau = \mathrm{id}$ by @cor:uafe-equal-maps. The loop is $\mathrm{ua}(\mathrm{id}) = \mathrm{refl}$, the permutation $(0, 1, 2)$.
:::

::: answer chk:uafe-induction
1. It uses the axiom for $\mathcal{U}_i$, where $A$ lives: each map $\mathrm{idtoeqv} : (A = B) \to (A \simeq B)$ with $B : \mathcal{U}_i$ is an equivalence. Part 1 of @thm:eqvt-total then applies, with $\mathcal{U}_{i+1}$ as the universe of Chapter 3.
2. The path $K(c) : c = c$ need not be $\mathrm{refl}_c$. Transport along it would give $s(A, \mathrm{id}_A) = \mathrm{transport}^{\hat{P}}(K(c), d)$, and this need not be equal to $d$. The path $K'(c)$ is equal to $\mathrm{refl}_c$ by $\nu$, so the value at the center is $d$ up to a path.
3. Take $P(B, e) := (A \to A) \to (B \to B)$ and $d := \mathrm{id}_{A \to A}$. Equivalence induction gives the maps, and the map for $\mathrm{id}_A$ is equal to $\mathrm{id}_{A \to A}$.
:::

::: answer chk:uafe-funext
1. Five rules do it. They are β for the two λ-terms, the rules of $\mathrm{pr}_1$ and $\mathrm{pr}_2$, and $\mathrm{happly}(\mathrm{refl}) \equiv \lambda x.\, \mathrm{refl}$, since $\mathrm{ap}$ computes on $\mathrm{refl}$. The last two are the rule of transport along $\mathrm{refl}$ and the rule η for functions.
2. The proof is by equivalence induction, so only the case $e \equiv \mathrm{id}_A$ is needed. There $\mathrm{id}_A \circ h \equiv \lambda x.\, h(x) \equiv h$ by β and η, so the map is the identity map. Its data are the identity with the homotopies $\lambda h.\, \mathrm{refl}_h$, and these are paths in $X \to A$ that are $\mathrm{refl}$.
3. The axiom for $\mathcal{U}_2$, since $\max(0, 2) = 2$. The product $\prod_{x : A} P(x)$ lies in $\mathcal{U}_2$.
:::

::: answer chk:uafe-property
1. With only a right inverse the type $\mathrm{rinv}(f)$ can have two different elements. Take $f : \mathbf{2} \to \mathbf{1}$. For each $h : \mathbf{1} \to \mathbf{2}$ the type $\prod_{t : \mathbf{1}} (f(h(t)) = t)$ has an element, because paths in $\mathbf{1}$ come from $\mathbf{1}$-induction. So $h := \lambda t.\, 0_{\mathbf{2}}$ and $h := \lambda t.\, 1_{\mathbf{2}}$ give two right inverses, and they are different, since their values at $\star$ are different. The proof needs that $f \circ -$ is an equivalence, and @lem:uafe-postcompose gives this only for an equivalence $f$.
2. With $(g, \varepsilon)$ fixed, the pair $(\eta(x), \tau(x))$ is a point of the fiber of $\mathrm{ap}_f$ over the fixed path $\varepsilon(f(x))$. So the rest of the data is a product of fibers, and the choice map applies. With $\eta$ first, $\varepsilon$ would be a function on $B$, but $\tau$ is indexed by $x : A$. Then the data do not split into a product over $A$.
3. Two elements are $\lambda x.\, \mathrm{refl}_x$ and the function $k$ with $k(0_{\mathbf{2}}) := \mathrm{refl}$ and $k(1_{\mathbf{2}}) := \mathrm{refl}$, by $\mathbf{2}$-induction. They are equal: $\mathbf{2}$-induction gives a path between them at each point, with $\mathrm{refl}$ in each case, and @thm:uafe-funext gives a path between the functions. In fact the type is contractible. By the equivalence $\mathbf{2} \simeq \mathbf{1} + \mathbf{1}$ of @sec:uafe-known, @thm:eqvt-ap-equivalence and @thm:pths-coproduct, each $x = x$ is equivalent to a path type in $\mathbf{1}$. So it is contractible, and then @thm:uafe-weak-funext applies.
:::

::: answer chk:uafe-universal
1. The composite $\varphi \circ \psi$ is the identity by computation: $\varphi(\psi(g, h)) \equiv (g, h)$. The composite $\psi \circ \varphi$ needs @thm:uafe-funext, since $\psi(\varphi(f))$ agrees with $f$ only at each point, by induction on $A + B$.
2. The center is the function $\lambda x.\, \mathrm{ind}_{\mathbf{0}}(x)$ that the eliminator of $\mathbf{0}$ gives. No value has to be chosen, because the eliminator of $\mathbf{0}$ has no case.
3. We get $\prod_{x : A} \bigl(B(x) \times \mathbf{1}\bigr) \simeq \bigl(\prod_{x : A} B(x)\bigr) \times (A \to \mathbf{1})$. A function into pairs $(y, \star)$ corresponds to a function $f$ together with the function $\lambda x.\, \star$.
:::

::: answer chk:uafe-families
1. The universe $\mathcal{U}_i$ is an element of $\mathcal{U}_{i+1}$ and not of $\mathcal{U}_i$. The rule for Π puts $A \to \mathcal{U}_i$ in the larger of the universes of $A$ and of $\mathcal{U}_i$, which is $\mathcal{U}_{i+1}$.
2. The axiom for $\mathcal{U}_i$ turns each equivalence $\mathrm{fib}_{\mathrm{pr}_1}(a) \simeq P(a)$ into a path in $\mathcal{U}_i$. The axiom for $\mathcal{U}_{i+1}$ enters through @thm:uafe-funext, for the two functions $A \to \mathcal{U}_i$, whose codomain $\mathcal{U}_i$ lies in $\mathcal{U}_{i+1}$.
3. The family is $a \mapsto \sum_{x : \mathrm{Fin}(2)} (1 = a)$. At $a := 0$ and $a := 2$ the path type is empty by @thm:pths-coproduct, so these fibers are empty. At $a := 1$ the path type is contractible, so the fiber is equivalent to $\mathrm{Fin}(2)$. The sizes are $0, 2, 0$.
:::

::: answer chk:uafe-structure
1. Path induction proves a statement about a variable path with a free end. The term $\mathrm{ua}(e)$ is not a variable, and the goal mentions $e$, which is not a function of the path. To use path induction we must first write $e$ as $\mathrm{idtoeqv}$ of a path, by $\omega_e$. Equivalence induction does this step for us.
2. Put $T_{B, e}(u) := \lambda b.\, e(u(e^{-1}(b)))$. At the identity, $T_{A, \mathrm{id}_A}(u) \equiv \lambda b.\, u(b) \equiv u$ by β and η, so $t(u) := \mathrm{refl}_u$.
3. Here $T(m) \equiv \lambda b.\, \lambda b'.\, \mathrm{exch}(0_{\mathbf{2}}) \equiv \lambda b.\, \lambda b'.\, 1_{\mathbf{2}}$. So the transport is equal to the constant operation with value $1_{\mathbf{2}}$.
:::

::: answer chk:uafe-known
1. It used inverses with two homotopies. If the paths of a type have higher structure, one map can have several different data of this kind (@rem:uafe-qinv). So this type is not the right target for $\mathrm{idtoeqv}$. For types whose paths have no higher structure this makes no difference, and for other types the axiom in this form fails.
2. The model in higher toposes, in the preprint of Shulman, posted in April 2019 [@shulman2019].
3. @thm:uafe-funext assumes the full axiom: $\mathrm{idtoeqv}$ is an equivalence. Categorical univalence is a weaker statement. In the counter-model the universe satisfies the weaker statement and not the full axiom, so the theorem does not apply there.
:::

## Exercises

::: solution exr:uafe-ua-id
The homotopy $\eta : g \circ \mathrm{idtoeqv} \sim \mathrm{id}$ gives $\eta(\mathrm{refl}_A) : g(\mathrm{idtoeqv}(\mathrm{refl}_A)) = \mathrm{refl}_A$, that is, $g(\mathrm{id}_A) = \mathrm{refl}_A$. Part 1 of @lem:eqvt-biinv-inverse gives $\gamma(\mathrm{id}_A) : g(\mathrm{id}_A) = h(\mathrm{id}_A)$. So $\gamma(\mathrm{id}_A)^{-1} \bullet \eta(\mathrm{refl}_A)$ is a path $h(\mathrm{id}_A) = \mathrm{refl}_A$. The two choices of $\mathrm{ua}$ are equal at each point by $\gamma$, so the laws of the chapter hold for both.
:::

::: solution exr:uafe-ua-inverse
1. The map of $\mathrm{id}_A^{-1}$ is the left inverse map of $\mathrm{id}_A$, which is $\lambda x.\, x$. So $\mathrm{id}_A^{-1}$ and $\mathrm{id}_A$ have the same map. By @cor:uafe-equal-maps, two equivalences with the same map are equal.
2. Use based path induction on $p$, with $B$ free. For $p \equiv \mathrm{refl}_A$ we have $\mathrm{refl}_A^{-1} \equiv \mathrm{refl}_A$, so the left side is $\mathrm{idtoeqv}(\mathrm{refl}_A) \equiv \mathrm{id}_A$ and the right side is $\mathrm{id}_A^{-1}$. The inverse of the path of part 1 is the goal.
3. Take $p := \mathrm{ua}(e)$ in part 2. Then apply $k \mapsto k^{-1}$ to $\omega_e : \mathrm{idtoeqv}(\mathrm{ua}(e)) = e$. Together we get a path $\mathrm{idtoeqv}(\mathrm{ua}(e)^{-1}) = e^{-1}$. Apply $\mathrm{ua}$ to it, and put $\theta_{\mathrm{ua}(e)^{-1}}^{-1}$ in front:
$$ \mathrm{ua}(e)^{-1} = \mathrm{ua}\bigl(\mathrm{idtoeqv}(\mathrm{ua}(e)^{-1})\bigr) = \mathrm{ua}(e^{-1}). $$
The inverse of this path is the result.
:::

::: solution exr:uafe-transport-maps
Write $p := \mathrm{ua}(\mathrm{exch})$ and $t(v) := \mathrm{transport}^{X \mapsto X}(p, v)$. @prop:pths-transport-functions, with $P$ and $Q$ both the family $X \mapsto X$, gives a path from the transport of $f$ to
$$ \lambda v.\, t\bigl(f(\mathrm{transport}^{X \mapsto X}(p^{-1}, v))\bigr). $$
By part 1 of @lem:uafe-transport-ua, $t(v) = \mathrm{exch}(v)$ for each $v$. By part 2 of the same lemma, $\mathrm{transport}(p^{-1}, v) = \mathrm{exch}^{-1}(v)$, and $\mathrm{exch}^{-1}(v) \equiv \mathrm{exch}(v)$, since the left inverse map of $\mathrm{exch}$ is $\mathrm{exch}$ (@ex:uafe-exchange). With $\mathrm{ap}_f$ and $\mathrm{ap}_t$ we get, for each $v$, a path from the value at $v$ to $\mathrm{exch}(f(\mathrm{exch}(v)))$. @thm:uafe-funext gives the path of functions.

The four maps are $\mathrm{id}$, $\mathrm{exch}$ and the two constants $c_0$ and $c_1$. Compute $\mathrm{exch} \circ f \circ \mathrm{exch}$ at each point by cases. It is equal to $\mathrm{id}$ for $f := \mathrm{id}$, and to $\mathrm{exch}$ for $f := \mathrm{exch}$. For $f := c_0$ it is $\lambda v.\, \mathrm{exch}(0_{\mathbf{2}}) \equiv c_1$, and for $f := c_1$ it is $c_0$. So the transport fixes the two permutations and exchanges the two constants. The program of `examples/F11/univalence` checks this table.
:::

::: solution exr:uafe-zero-one
1. The eliminator of $\mathbf{0}$ gives $c : \prod_{x : \mathbf{0}} C(x)$, the center. For $f : \prod_{x : \mathbf{0}} C(x)$ the eliminator of $\mathbf{0}$ also gives an element of $\prod_{x : \mathbf{0}} (c(x) = f(x))$, with no case to treat. @thm:uafe-funext turns it into a path $c = f$.
2. The center is $\lambda x.\, \star$. For $f : A \to \mathbf{1}$ and $x : A$, $\mathbf{1}$-induction gives a path $\star = f(x)$, with $\mathrm{refl}_\star$ at $\star$. @thm:uafe-funext gives a path $\lambda x.\, \star = f$.
:::

::: solution exr:uafe-two-maps
Put $\varphi(h) := (h(0_{\mathbf{2}}), h(1_{\mathbf{2}}))$ and $\psi(a, b) := \lambda x.\, \mathrm{ind}_{\mathbf{2}}(a, b, x)$, the map with $0_{\mathbf{2}} \mapsto a$ and $1_{\mathbf{2}} \mapsto b$. Then $\varphi(\psi(a, b)) \equiv (a, b)$ by the computation rules of $\mathbf{2}$, and Σ-induction gives a path $\varphi(\psi(w)) = w$ with $\mathrm{refl}$ at each pair. Next, $\psi(\varphi(h))(x) = h(x)$ for each $x$ by $\mathbf{2}$-induction, with $\mathrm{refl}$ in both cases. This composite needs @thm:uafe-funext, which gives $\psi(\varphi(h)) = h$. Part 2 of @lem:eqvt-biinv-inverse gives $\mathrm{biinv}(\varphi)$.
:::

::: solution exr:uafe-fin3-loops
Let $p : \mathrm{Fin}(3) = \mathrm{Fin}(3)$, let $e := \mathrm{idtoeqv}(p)$ with map $f$ and left inverse $(g, \eta)$. Induction on $\mathrm{Fin}(3)$ gives, for each $b : \mathrm{Fin}(3)$, an element of $(b = 0) + (b = 1) + (b = 2)$. Apply this to $f(0)$, $f(1)$ and $f(2)$, and split into the $27$ cases.

In a case with $f(i) = f(j)$ for two different elements $i$ and $j$, we get
$$ i = g(f(i)) = g(f(j)) = j $$
from $\eta(i)^{-1}$, $\mathrm{ap}_g$ and $\eta(j)$. By @thm:pths-coproduct, used once or twice, the type $i = j$ is equivalent to $\mathbf{0}$. So this case gives an element of $\mathbf{0}$, and the eliminator of $\mathbf{0}$ ends it.

In the six other cases the values are three different elements, so they form a permutation $\sigma$ of @ex:uafe-fin3 with $f(k) = \sigma(k)$ for $k = 0, 1, 2$. Induction on $\mathrm{Fin}(3)$ turns these paths into a homotopy $f \sim \sigma$. By @cor:uafe-equal-maps, $e = \sigma$ as equivalences. Then
$$ p = \mathrm{ua}(\mathrm{idtoeqv}(p)) = \mathrm{ua}(\sigma), $$
by $\theta_p^{-1}$ and $\mathrm{ap}_{\mathrm{ua}}$. @ex:uafe-fin3 shows that the six loops $\mathrm{ua}(\sigma)$ are different. So the loops at $\mathrm{Fin}(3)$ are exactly six, up to paths.
:::

::: solution exr:uafe-weak-from-pointwise
Write $H$ for the given map. Let each $P(x)$ have the center $c_x$ and the contraction $k_x$. Put $c := \lambda x.\, c_x$. For $f : \prod_{x : A} P(x)$ the homotopy $x \mapsto k_x(f(x))$ goes from $c$ to $f$, so $H(c, f)$ of this homotopy is a path $c = f$. So the product is contractible with center $c$. No law of $H$ is used.

The proof of @thm:uafe-funext cites @thm:uafe-weak-funext, @thm:mltt-choice-map, @prop:eqvt-singleton, @prop:eqvt-retract-contractible and @thm:eqvt-fundamental-identity. Only the first one uses the axiom. Replace it by the result of the first paragraph, and the same proof shows that each $\mathrm{happly}$ is an equivalence. So a map in the direction from homotopies to paths, with no law, already gives full function extensionality.
:::

::: solution exr:uafe-function-types
*By equivalence induction.* Fix $A$ and $B$. Apply @thm:uafe-equivalence-induction on $(A', e)$ with the family
$$ P(A', e) := \prod_{B' : \mathcal{U}} \ \prod_{e' : B \simeq B'} \bigl((A \to B) \simeq (A' \to B')\bigr). $$
At $(A, \mathrm{id}_A)$ we need $(A \to B) \simeq (A \to B')$ for all $(B', e')$. Apply equivalence induction again, on $(B', e')$. At $(B, \mathrm{id}_B)$ take $\mathrm{id}_{A \to B}$.

*With function extensionality.* Let $f$ and $f'$ be the maps of $e$ and $e'$. Let $(g, \eta, \varepsilon)$ and $(g', \eta', \varepsilon')$ be inverses with two homotopies from part 1 of @lem:eqvt-biinv-inverse. Put $F(u) := f' \circ u \circ g$ and $G(v) := g' \circ v \circ f$. For $u : A \to B$ and $x : A$,
$$ G(F(u))(x) \equiv g'(f'(u(g(f(x))))) = u(g(f(x))) = u(x), $$
by $\eta'(u(g(f(x))))$ and $\mathrm{ap}_u(\eta(x))$. In the same way $F(G(v))(y) = v(y)$ by $\varepsilon'(v(f(g(y))))$ and $\mathrm{ap}_v(\varepsilon(y))$. @thm:uafe-funext turns both homotopies into paths, and part 2 of @lem:eqvt-biinv-inverse gives an element of $\mathrm{biinv}(F)$. This proof uses no $\mathrm{ua}$. It works in each type theory with function extensionality.
:::

::: solution exr:uafe-w-nat
Write $\mathrm{sup}(a, k)$ with $k : B(a) \to W$. Define $\mathit{to} : \mathbb{N} \to W$ by
$$ \mathit{to}(0) := \mathrm{sup}(0_{\mathbf{2}}, z), \qquad \mathit{to}(\mathrm{succ}(n)) := \mathrm{sup}(1_{\mathbf{2}}, \lambda t.\, \mathit{to}(n)), $$
where $z : \mathbf{0} \to W$ comes from the eliminator of $\mathbf{0}$. Define $\mathit{from} : W \to \mathbb{N}$ by recursion on $W$ and cases on the label: $\mathit{from}(\mathrm{sup}(0_{\mathbf{2}}, k)) := 0$ and $\mathit{from}(\mathrm{sup}(1_{\mathbf{2}}, k)) := \mathrm{succ}(\mathit{from}(k(\star)))$.

Induction on $n$ gives $\mathit{from}(\mathit{to}(n)) = n$. At $0$ both sides compute to $0$. At $\mathrm{succ}(n)$ the left side computes to $\mathrm{succ}(\mathit{from}(\mathit{to}(n)))$, and $\mathrm{ap}_{\mathrm{succ}}$ of the hypothesis is the path.

For the other composite use induction on $W$ into the family $w \mapsto (\mathit{to}(\mathit{from}(w)) = w)$. At $\mathrm{sup}(a, k)$ we have a hypothesis $h : \prod_{b : B(a)} (\mathit{to}(\mathit{from}(k(b))) = k(b))$, and we use $\mathbf{2}$-induction on $a$, for all $k$ and $h$.

- At $a \equiv 0_{\mathbf{2}}$ the left side computes to $\mathrm{sup}(0_{\mathbf{2}}, z)$. The maps $z$ and $k$ go out of $\mathbf{0}$, so $z = k$ by part 1 of @prop:uafe-universal. This is the first use of function extensionality. Apply $\mathrm{ap}_{\mathrm{sup}(0_{\mathbf{2}}, -)}$.
- At $a \equiv 1_{\mathbf{2}}$ the left side computes to $\mathrm{sup}(1_{\mathbf{2}}, \lambda t.\, \mathit{to}(\mathit{from}(k(\star))))$. At each $t : \mathbf{1}$, $\mathbf{1}$-induction and $h(\star)$ give a path to $k(t)$. @thm:uafe-funext gives a path of functions, the second use. Apply $\mathrm{ap}_{\mathrm{sup}(1_{\mathbf{2}}, -)}$.

Part 2 of @lem:eqvt-biinv-inverse gives $W \simeq \mathbb{N}$. @prop:indt-nat-w has the same two uses of function extensionality, in the type theory of Lean. There function extensionality is a theorem of Lean, and here it is @thm:uafe-funext.
:::

::: solution exr:uafe-sigma-to-a
Let $A : \mathcal{U}_i$. The maps $\mathrm{idtoeqv} : (X = A) \to (X \simeq A)$ form a family over $X : \mathcal{U}_i$, and each of them is an equivalence by the axiom for $\mathcal{U}_i$. Part 1 of @thm:eqvt-total, with $\mathcal{U}_{i+1}$ as the universe, gives an equivalence
$$ \sum_{X : \mathcal{U}_i} (X = A) \to \sum_{X : \mathcal{U}_i} (X \simeq A). $$
The maps $q \mapsto q^{-1}$ from $X = A$ to $A = X$ are equivalences, since $(q^{-1})^{-1} = q$ by a law of @sec:pths-concatenation, and in the same way back. Part 1 of @thm:eqvt-total again gives an equivalence from $\sum_{X} (A = X) \equiv \mathrm{singl}(A)$ to $\sum_X (X = A)$. The type $\mathrm{singl}(A)$ is contractible by @prop:eqvt-singleton. A type with an equivalence from a contractible type is a retract of it, by a right inverse. So @prop:eqvt-retract-contractible, used twice, shows that $\sum_{X : \mathcal{U}_i} (X \simeq A)$ is contractible.
:::

::: solution exr:uafe-natural-endo
Write $P(X) := X \to X$ and $p := \mathrm{ua}(\mathrm{exch})$. @def:pths-apd gives $\mathrm{apd}_g(p) : \mathrm{transport}^P(p, g(\mathbf{2})) = g(\mathbf{2})$. By @exr:uafe-transport-maps the left side is equal to $\mathrm{exch} \circ g(\mathbf{2}) \circ \mathrm{exch}$. Apply $\mathrm{happly}$ at $b$:
$$ \mathrm{exch}\bigl(g(\mathbf{2})(\mathrm{exch}(b))\bigr) = g(\mathbf{2})(b). $$
Apply $\mathrm{ap}_{\mathrm{exch}}$, and use the path $\mathrm{exch}(\mathrm{exch}(c)) = c$ from $\mathbf{2}$-induction. This gives $g(\mathbf{2})(\mathrm{exch}(b)) = \mathrm{exch}(g(\mathbf{2})(b))$.

Now $\mathbf{2}$-induction gives an element of $(c = 0_{\mathbf{2}}) + (c = 1_{\mathbf{2}})$ for $c := g(\mathbf{2})(0_{\mathbf{2}})$.

- If $g(\mathbf{2})(0_{\mathbf{2}}) = 0_{\mathbf{2}}$, then $g(\mathbf{2})(1_{\mathbf{2}}) \equiv g(\mathbf{2})(\mathrm{exch}(0_{\mathbf{2}})) = \mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$. So $g(\mathbf{2}) \sim \mathrm{id}_{\mathbf{2}}$, and @thm:uafe-funext gives $g(\mathbf{2}) = \mathrm{id}_{\mathbf{2}}$.
- If $g(\mathbf{2})(0_{\mathbf{2}}) = 1_{\mathbf{2}}$, the same computation gives $g(\mathbf{2})(1_{\mathbf{2}}) = 0_{\mathbf{2}}$, so $g(\mathbf{2}) = \mathrm{exch}$.

So we get an element of $(g(\mathbf{2}) = \mathrm{id}_{\mathbf{2}}) + (g(\mathbf{2}) = \mathrm{exch})$. The function $g := \lambda X.\, \mathrm{id}_X$ gives the first case. @exr:uafe-lem-exch shows that the second case can also occur, under a hypothesis.
:::

::: solution exr:uafe-monoids
*Laws have at most one proof.* Let $x, y : \mathbf{2}$. By the equivalence $\mathbf{2} \simeq \mathbf{1} + \mathbf{1}$ of @sec:uafe-known, @thm:eqvt-ap-equivalence and @thm:pths-coproduct, the type $x = y$ is equivalent to a path type in $\mathbf{1}$ or to $\mathbf{0}$. Paths in $\mathbf{1}$ form a contractible type, since $\mathbf{1}$ is contractible (@sec:eqvt-contractible). So any two elements of $x = y$ are equal. Each factor of $\mathrm{Laws}(m, u)$ is a product of such path types, over one or three variables. Two elements of a factor agree at each point, and @thm:uafe-funext, once for each variable, makes them equal. @thm:pths-sigma-paths then makes any two elements of $\mathrm{Laws}(m, u)$ equal.

*The path.* Write $L(X, m, u) := \mathrm{Laws}(m, u)$, a family over $\sum_{X : \mathcal{U}_0} S(X)$ with $S(X) := (X \to X \to X) \times X$. The map
$$ r\bigl((X, (m, u)), l\bigr) := (X, (m, (u, l))) $$
goes from $\sum_{w} L(w)$ to $\sum_{X : \mathcal{U}_0} \mathrm{Mon}(X)$. @ex:uafe-and-or gives a path $q : (\mathbf{2}, (\mathrm{and}, 1_{\mathbf{2}})) = (\mathbf{2}, (\mathrm{or}, 0_{\mathbf{2}}))$. The element $\mathrm{transport}^L(q, l)$ lies in $\mathrm{Laws}(\mathrm{or}, 0_{\mathbf{2}})$, so it is equal to $l'$ by the first paragraph. @thm:pths-sigma-paths gives a path from $((\mathbf{2}, (\mathrm{and}, 1_{\mathbf{2}})), l)$ to $((\mathbf{2}, (\mathrm{or}, 0_{\mathbf{2}})), l')$. Its image under $\mathrm{ap}_r$ is the path that we need.
:::

::: solution exr:uafe-count-maps
A map $f : \mathrm{Fin}(3) \to \mathrm{Fin}(2)$ is a choice of the fiber over $1$, a subset of $k$ of the three points. So the counts for $k = 0, 1, 2, 3$ are $1, 3, 3, 1$, with sum $8 = 2^3$. The map $f \circ \sigma$ has a fiber of the same size, and two maps with fibers of the same size differ by a permutation. So there are four classes, one for each $k$.

A permutation $\sigma$ has $f \circ \sigma = f$ when it maps the fiber over $1$ to itself, and so also the fiber over $0$. There are $k! \, (3 - k)!$ such permutations, that is $6, 2, 2, 6$. The sum of the inverses is
$$ \tfrac{1}{6} + \tfrac{1}{2} + \tfrac{1}{2} + \tfrac{1}{6} = \tfrac{4}{3} = \tfrac{8}{6} = \tfrac{2^3}{3!}. $$
This is no accident. A class with $s$ such permutations has $6 / s$ elements, so the sum of $1/s$ over the classes is the number of maps divided by $6$. The program of `examples/F11/univalence` checks the four counts and the sum.
:::

::: solution exr:uafe-lean-group
In `Equiv.group` the product on `α` is `e.symm (e x * e y)`. So `e (x * y)` is `e (e.symm (e x * e y))`, and `Equiv.apply_symm_apply` finishes the proof.

```lean
example {α β : Type} [Group β] (e : α ≃ β) :
    letI := e.group
    ∀ x y : α, e (x * y) = e x * e y := by
  intro x y
  exact e.apply_symm_apply _
```

Each theorem about all groups applies to the new group at once, since it is an instance of `Group`. A statement that links `α` with `β` must be proved by hand. Examples are that `e` sends `1` to `1`, and that `e` is an isomorphism of groups. A property of the particular group `β` must also be transferred by hand. For instance, commutativity of `β` needs a separate transfer to `α`. With the univalence axiom, @prop:uafe-transport-structure would carry each statement about `(β, *)` to `α` along one path. In Lean this is not possible: univalence is false there (@thm:idty-not-lean).
:::

::: solution exr:uafe-induction-gives-ua
1. Fix $A$. Apply the hypothesis with $P(B, e) := (A = B)$ and $d := \mathrm{refl}_A$. It gives $j : \prod_{B} \prod_{e : A \simeq B} (A = B)$ with a path $c : j(A, \mathrm{id}_A) = \mathrm{refl}_A$. We show that $j_B$ is an inverse of $\mathrm{idtoeqv}$ with two homotopies.

    - For $p : A = B$, based path induction on $p$ reduces $j(B, \mathrm{idtoeqv}(p)) = p$ to $j(A, \mathrm{id}_A) = \mathrm{refl}_A$, since $\mathrm{idtoeqv}(\mathrm{refl}_A) \equiv \mathrm{id}_A$. The path $c$ does it.
    - For $e : A \simeq B$, apply the hypothesis again, with $P(B, e) := (\mathrm{idtoeqv}(j(B, e)) = e)$. At the center we need $\mathrm{idtoeqv}(j(A, \mathrm{id}_A)) = \mathrm{id}_A$, and $\mathrm{ap}_{\mathrm{idtoeqv}}(c)$ is such a path.

    Part 2 of @lem:eqvt-biinv-inverse gives $\mathrm{biinv}(\mathrm{idtoeqv})$.
2. Apply @thm:eqvt-fundamental-identity at the point $A$, with the family $B \mapsto (A \simeq B)$ and the element $\mathrm{id}_A$, and with the universe above $\mathcal{U}$ as its universe. The maps $\mathrm{idtoeqv}$ send $\mathrm{refl}_A$ to $\mathrm{id}_A$ judgmentally. Statement 2 holds by the hypothesis, so statement 1 holds: each $\mathrm{idtoeqv}$ is an equivalence.

With @lem:uafe-equivalences-contractible and @thm:uafe-equivalence-induction, this shows that three statements give each other: the axiom, the contractibility of $\sum_B (A \simeq B)$, and equivalence induction.
:::

::: solution exr:uafe-lem-exch
Write $\mathrm{lem}(P, w) : P + \neg P$ for the hypothesis, where $w$ proves that any two elements of $P$ are equal. For $X : \mathcal{U}_0$ put
$$ F(X) := \sum_{f : X \to X} \ \prod_{x : X} \neg\bigl(f(x) = x\bigr), \qquad Q(X) := \mathrm{isContr}(F(X)). $$
Both lie in $\mathcal{U}_0$. Any two elements of $Q(X)$ are equal by @prop:uafe-contractible-property: the first one makes $Q(X)$ contractible. Call this proof $w_X$. Define $g(X)$ by cases on $\mathrm{lem}(Q(X), w_X)$. On $\mathrm{inl}(c)$ put $g(X) := \mathrm{pr}_1(\mathrm{pr}_1(c))$, the map of the center. On $\mathrm{inr}(n)$ put $g(X) := \mathrm{id}_X$. This definition decides, for each $X$, whether $F(X)$ is contractible.

*$F(\mathbf{2})$ is contractible.* By @prop:mltt-true-false, and inversion of paths for the second type, $0_{\mathbf{2}} = 1_{\mathbf{2}}$ and $1_{\mathbf{2}} = 0_{\mathbf{2}}$ are empty, so $\mathbf{2}$-induction gives $\nu : \prod_{x} \neg(\mathrm{exch}(x) = x)$. Take the center $(\mathrm{exch}, \nu)$. Let $(f, \mu) : F(\mathbf{2})$. If $f(0_{\mathbf{2}}) = 0_{\mathbf{2}}$, then $\mu(0_{\mathbf{2}})$ gives an element of $\mathbf{0}$. So by cases $f(0_{\mathbf{2}}) = 1_{\mathbf{2}}$, and in the same way $f(1_{\mathbf{2}}) = 0_{\mathbf{2}}$. @thm:uafe-funext gives a path $\mathrm{exch} = f$. Any two maps $Y \to \mathbf{0}$ are equal, since an element of $\mathbf{0}$ gives a path at each point, and @thm:uafe-funext applies. Hence any two elements of $\prod_x \neg(f(x) = x)$ are equal. @thm:pths-sigma-paths gives $(\mathrm{exch}, \nu) = (f, \mu)$. Call the resulting element $c_0 : Q(\mathbf{2})$.

*$g(\mathbf{2}) = \mathrm{exch}$.* We prove that the value of the cases is equal to $\mathrm{exch}$ for each $u : Q(\mathbf{2}) + \neg Q(\mathbf{2})$, by induction on $u$. For $u \equiv \mathrm{inl}(c)$, the contraction of $c_0$ gives $(\mathrm{exch}, \nu) = \mathrm{pr}_1(c)$, and $\mathrm{ap}_{\mathrm{pr}_1}$ gives $\mathrm{exch} = \mathrm{pr}_1(\mathrm{pr}_1(c))$. For $u \equiv \mathrm{inr}(n)$, the element $n(c_0)$ of $\mathbf{0}$ gives anything. Apply this to $u := \mathrm{lem}(Q(\mathbf{2}), w_{\mathbf{2}})$.
:::
