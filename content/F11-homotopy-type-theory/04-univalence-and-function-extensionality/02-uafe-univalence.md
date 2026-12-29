---
title: The axiom
---

A path between two types gives an equivalence between them, by path induction. The univalence axiom says that this map from paths to equivalences is itself an equivalence. This section states the axiom for each universe, names the inverse map $\mathrm{ua}$, and proves its first laws. The results here use only the axiom and Chapters 1 to 3, and none of their proofs uses function extensionality.

## Paths in a universe

Fix a universe $\mathcal{U}_i$ and types $A, B : \mathcal{U}_i$. F7 defined a map

$$ \mathrm{idtoeqv} : (A = B) \to (A \simeq B) $$

by path induction (@def:idty-univalence). On $\mathrm{refl}_A$ it is the identity equivalence of @def:idty-equivalence:

$$ \mathrm{idtoeqv}(\mathrm{refl}_A) := \mathrm{id}_A := \bigl(\lambda x.\, x, ((\lambda x.\, x, \lambda x.\, \mathrm{refl}_x), (\lambda x.\, x, \lambda x.\, \mathrm{refl}_x))\bigr). $$

For an equivalence $e$ we write $e(x)$ for $\mathrm{pr}_1(e)(x)$, as in Chapter 3. The first component of $\mathrm{idtoeqv}(p)$ is transport in the family $X \mapsto X$ over $\mathcal{U}_i$, up to a path. Here $X \mapsto X$ is the family $\lambda X.\, X$, whose fiber over a type is the type itself.

::: lemma lem:uafe-idtoeqv-transport (idtoeqv is transport) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
For each $p : A = B$ there is a path $\mathrm{pr}_1(\mathrm{idtoeqv}(p)) = \lambda x.\, \mathrm{transport}^{X \mapsto X}(p, x)$ in $A \to B$. Hence for each $x : A$ there is a path $\mathrm{idtoeqv}(p)(x) = \mathrm{transport}^{X \mapsto X}(p, x)$.
:::

::: proof
By path induction on $p$ it is enough to treat $p \equiv \mathrm{refl}_A$. The left side is $\mathrm{pr}_1(\mathrm{id}_A) \equiv \lambda x.\, x$. On the right, $\mathrm{transport}^{X \mapsto X}(\mathrm{refl}_A, x) \equiv x$ by the computation rule of transport (@sec:pths-transport), so the right side is $\lambda x.\, x$ as well. So $\mathrm{refl}_{\lambda x.\, x}$ is the path. For the second statement apply $\mathrm{ap}_{\mathrm{ev}_x}$ to the first path, with $\mathrm{ev}_x(k) := k(x)$, and use β on both ends.
:::

## The axiom and the map ua

The univalence axiom of F7 (@def:idty-univalence), for the universe $\mathcal{U}_i$, is a constant of the type

$$ \prod_{A, B : \mathcal{U}_i} \mathrm{biinv}\bigl(\mathrm{idtoeqv} : (A = B) \to (A \simeq B)\bigr). $$

The volume assumes one such constant for each universe $\mathcal{U}_0, \mathcal{U}_1, \dots$ (@sec:mltt-axioms). An argument about types of $\mathcal{U}_i$ uses the axiom for $\mathcal{U}_i$, and we say so where it matters.

Fix $A, B : \mathcal{U}_i$. The axiom gives a left inverse $(g, \eta)$ and a right inverse $(h, \varepsilon)$ of $\mathrm{idtoeqv}$. Part 1 of @lem:eqvt-biinv-inverse turns them into an inverse with two homotopies $(g, \eta, \varepsilon')$ with the same map $g$. We put $\mathrm{ua} := g$, and we write $\theta$ and $\omega$ for the two homotopies:

$$ \mathrm{ua} : (A \simeq B) \to (A = B), \qquad \theta_p : \mathrm{ua}(\mathrm{idtoeqv}(p)) = p, \qquad \omega_e : \mathrm{idtoeqv}(\mathrm{ua}(e)) = e. $$

No rule computes $\mathrm{ua}(e)$. Each fact about $\mathrm{ua}(e)$ below is a path, which we build from $\theta$ and $\omega$. The first fact is the one that the name promises: transport along $\mathrm{ua}(e)$ is $e$.

For $e = (f, ((g, \eta), (h, \varepsilon))) : A \simeq B$ we write $e^{-1}(b) := g(b)$ for the left inverse map. Part 1 of @lem:eqvt-biinv-inverse gives a homotopy $\varepsilon' : f \circ g \sim \mathrm{id}_B$ with the same map $g$.

::: lemma lem:uafe-transport-ua (Transport along ua) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Let $e : A \simeq B$.

1. For $x : A$ there is a path $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(e), x) = e(x)$.
2. For $b : B$ there is a path $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(e)^{-1}, b) = e^{-1}(b)$.
:::

::: proof
@lem:uafe-idtoeqv-transport at $p := \mathrm{ua}(e)$ gives a path from $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(e), x)$ to $\mathrm{idtoeqv}(\mathrm{ua}(e))(x)$, after inversion. Apply the function $k \mapsto \mathrm{pr}_1(k)(x)$ on $A \simeq B$ to $\omega_e$. This gives a path from $\mathrm{idtoeqv}(\mathrm{ua}(e))(x)$ to $e(x)$. The concatenation of the two paths is part 1.

Part 2. Write $p := \mathrm{ua}(e)$ and $t(v) := \mathrm{transport}^{X \mapsto X}(p, v)$. Part 1 at $x := e^{-1}(b)$, followed by $\varepsilon'(b)$, gives a path $r : t(e^{-1}(b)) = b$. Apply the function $\mathrm{transport}^{X \mapsto X}(p^{-1}, -)$ to $r$. This gives a path from $\mathrm{transport}^{X \mapsto X}(p^{-1}, t(e^{-1}(b)))$ to $\mathrm{transport}^{X \mapsto X}(p^{-1}, b)$. The first line of part 2 of @prop:pths-transport-laws, with $u := e^{-1}(b)$, gives a path from the same start to $e^{-1}(b)$. So the inverse of this second path, followed by the first path, goes from $e^{-1}(b)$ to $\mathrm{transport}^{X \mapsto X}(p^{-1}, b)$. Its inverse is part 2.
:::

::: example ex:uafe-exchange (The exchange as a path)
The exchange has the inverse $\mathrm{exch}$ with the homotopy $\eta(0_{\mathbf{2}}) := \mathrm{refl}$, $\eta(1_{\mathbf{2}}) := \mathrm{refl}$ twice, as in @ex:eqvt-swap. Part 2 of @lem:eqvt-biinv-inverse makes this an element of $\mathbf{2} \simeq \mathbf{2}$, and we call this element $\mathrm{exch}$ too. The axiom for $\mathcal{U}_0$ gives the path $\mathrm{ua}(\mathrm{exch}) : \mathbf{2} = \mathbf{2}$. By part 1 of @lem:uafe-transport-ua,
$$ \mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}), 0_{\mathbf{2}}) = 1_{\mathbf{2}}, \qquad \mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}), 1_{\mathbf{2}}) = 0_{\mathbf{2}}. $$
These are the paths that @sec:mltt-axioms promised. The left sides are closed terms of $\mathbf{2}$ that compute to no constructor, and the axiom gives the paths.
:::

## Two laws of ua

To compose equivalences we use explicit data. Let $e = (f, ((g, \eta), (h, \varepsilon))) : A \simeq B$ and $e' = (f', ((g', \eta'), (h', \varepsilon'))) : B \simeq C$. Put

$$ \begin{aligned} e' \circ e := \bigl(f' \circ f, \bigl(&(g \circ g', \ x \mapsto \mathrm{ap}_g(\eta'(f(x))) \bullet \eta(x)), \\ &(h \circ h', \ z \mapsto \mathrm{ap}_{f'}(\varepsilon(h'(z))) \bullet \varepsilon'(z))\bigr)\bigr). \end{aligned} $$

The path $\eta'(f(x))$ goes from $g'(f'(f(x)))$ to $f(x)$, so the first homotopy goes from $g(g'(f'(f(x))))$ to $x$. In the same way the second one goes from $f'(f(h(h'(z))))$ to $z$. This is part 1 of @prop:eqvt-two-of-three, written for bi-invertible data. For $e \equiv e' \equiv \mathrm{id}_A$ we get $\mathrm{id}_A \circ \mathrm{id}_A \equiv \mathrm{id}_A$. Indeed $\mathrm{ap}_{\lambda x. x}(\mathrm{refl}_x) \equiv \mathrm{refl}_x$, and $\mathrm{refl}_x \bullet \mathrm{refl}_x \equiv \mathrm{refl}_x$ since concatenation computes on its second path (@def:pths-concatenation).

::: proposition prop:uafe-ua-laws (Laws of ua) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Let $A, B, C : \mathcal{U}_i$.

1. There is a path $\mathrm{ua}(\mathrm{id}_A) = \mathrm{refl}_A$.
2. For $p : A = B$ and $q : B = C$ there is a path $\mathrm{idtoeqv}(p \bullet q) = \mathrm{idtoeqv}(q) \circ \mathrm{idtoeqv}(p)$.
3. For $e : A \simeq B$ and $e' : B \simeq C$ there is a path $\mathrm{ua}(e) \bullet \mathrm{ua}(e') = \mathrm{ua}(e' \circ e)$.
:::

::: proof
Part 1. By definition $\mathrm{id}_A \equiv \mathrm{idtoeqv}(\mathrm{refl}_A)$, so $\theta_{\mathrm{refl}_A} : \mathrm{ua}(\mathrm{id}_A) = \mathrm{refl}_A$.

Part 2. Fix $p$. We use based path induction on $q$ (@thm:mltt-based-induction). For $q \equiv \mathrm{refl}_B$ the left side is $\mathrm{idtoeqv}(p)$, since $p \bullet \mathrm{refl}_B \equiv p$. The right side is $\mathrm{id}_B \circ \mathrm{idtoeqv}(p)$. We prove $\mathrm{idtoeqv}(p) = \mathrm{id}_B \circ \mathrm{idtoeqv}(p)$ for all $B$ and $p$ by path induction on $p$. For $p \equiv \mathrm{refl}_A$ both sides are $\mathrm{id}_A$ judgmentally, by the computation above, and $\mathrm{refl}$ is the path.

Part 3. Put $p := \mathrm{ua}(e)$ and $q := \mathrm{ua}(e')$. Part 2 and the paths $\omega_e$, $\omega_{e'}$ give
$$ \mathrm{idtoeqv}(p \bullet q) = \mathrm{idtoeqv}(q) \circ \mathrm{idtoeqv}(p) = e' \circ \mathrm{idtoeqv}(p) = e' \circ e. $$
The second path is $\mathrm{ap}_{k \mapsto k \circ \mathrm{idtoeqv}(p)}(\omega_{e'})$, and the third is $\mathrm{ap}_{k \mapsto e' \circ k}(\omega_e)$. Call the composite path $r$. Then $\theta_{p \bullet q}^{-1} \bullet \mathrm{ap}_{\mathrm{ua}}(r)$ goes from $p \bullet q$ to $\mathrm{ua}(e' \circ e)$.
:::

Part 3 keeps the order of the work. The path $\mathrm{ua}(e) \bullet \mathrm{ua}(e')$ follows $e$ first and $e'$ next, and the composite $e' \circ e$ also applies $e$ first. Part 1 says that the trivial equivalence gives the trivial path. A path $\mathrm{ua}(e)$ is not $\mathrm{refl}$ in general, as we show now.

::: proposition prop:uafe-universe-not-set (A loop of the universe that is not refl) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
In $\mathcal{U}_0$ the type $\mathbf{2} = \mathbf{2}$ has the two elements $\mathrm{refl}_{\mathbf{2}}$ and $\mathrm{ua}(\mathrm{exch})$, and there is a function $(\mathrm{refl}_{\mathbf{2}} = \mathrm{ua}(\mathrm{exch})) \to \mathbf{0}$.
:::

::: proof
Let $r : \mathrm{refl}_{\mathbf{2}} = \mathrm{ua}(\mathrm{exch})$. Apply the function $p \mapsto \mathrm{transport}^{X \mapsto X}(p, 0_{\mathbf{2}})$ to $r$. This gives a path from $\mathrm{transport}^{X \mapsto X}(\mathrm{refl}_{\mathbf{2}}, 0_{\mathbf{2}}) \equiv 0_{\mathbf{2}}$ to $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}), 0_{\mathbf{2}})$. @ex:uafe-exchange continues it to $1_{\mathbf{2}}$. So we have a path $0_{\mathbf{2}} = 1_{\mathbf{2}}$, and @prop:mltt-true-false turns it into an element of $\mathbf{0}$.
:::

So the universe $\mathcal{U}_0$ has two paths with the same ends that are not equal. Chapter 5 gives a name to the types in which any two parallel paths are equal, and $\mathcal{U}_0$ is not such a type. @fig:uafe-two-loops draws the two loops. The axiom also gives $(\mathbf{2} = \mathbf{2}) \simeq (\mathbf{2} \simeq \mathbf{2})$. @ex:uafe-two-matchings in @sec:uafe-property proves that $\mathbf{2} \simeq \mathbf{2}$ has exactly the two elements $\mathrm{id}_{\mathbf{2}}$ and $\mathrm{exch}$, up to paths. This answers the question of Chapter 1.

## The loops at Fin 3

::: example ex:uafe-fin3 (Loops of the universe at Fin 3)
Write $0, 1, 2$ for the elements of $\mathrm{Fin}(3)$ (@def:mltt-finite-types). A permutation $\sigma$ is a map with an inverse map. The inverse with the homotopies by cases gives an element of $\mathrm{Fin}(3) \simeq \mathrm{Fin}(3)$, as for the exchange. There are six permutations, and each gives a loop $\mathrm{ua}(\sigma)$ of $\mathcal{U}_0$ at $\mathrm{Fin}(3)$. The six loops are different from each other. Let $\sigma(k)$ and $\tau(k)$ be different elements. A path $\mathrm{ua}(\sigma) = \mathrm{ua}(\tau)$ gives a path $\sigma(k) = \tau(k)$, by transport at $k$ as in the proof of @prop:uafe-universe-not-set. This path gives an element of $\mathbf{0}$ by a family as in @prop:mltt-true-false.

By part 3 of @prop:uafe-ua-laws, concatenation of loops is composition of permutations: $\mathrm{ua}(\sigma) \bullet \mathrm{ua}(\tau) = \mathrm{ua}(\tau \circ \sigma)$, first $\sigma$ and then $\tau$. Take the cycle $\sigma$ with $0 \mapsto 1 \mapsto 2 \mapsto 0$ and the transposition $\tau$ of $0$ and $1$. Then $\tau \circ \sigma$ sends $0, 1, 2$ to $0, 2, 1$, and $\sigma \circ \tau$ sends them to $2, 1, 0$. So $\mathrm{ua}(\sigma) \bullet \mathrm{ua}(\tau)$ and $\mathrm{ua}(\tau) \bullet \mathrm{ua}(\sigma)$ are different loops, and the loop space of @def:pths-loops at $\mathrm{Fin}(3)$ is not commutative. For this, transport at $0$ as above is enough. @fig:uafe-fin3 shows the six loops.

Here $\tau \circ \sigma$ carries the data of a composite, and not the data by cases. Two equivalences with the same values are equal, as @cor:uafe-equal-maps proves later with function extensionality. So $\mathrm{ua}(\tau \circ \sigma)$ is equal to the loop of the permutation $(0, 2, 1)$ with the data by cases.
:::

::: figure fig:uafe-fin3 {fig=f11-uafe-fin3 width=0.8}
The six loops of $\mathcal{U}_0$ at $\mathrm{Fin}(3)$, one for each permutation. Each loop carries the permutation in the form $(\sigma(0), \sigma(1), \sigma(2))$. The loop $(0, 1, 2)$ is equal to $\mathrm{ua}(\mathrm{id}_{\mathrm{Fin}(3)})$ by @cor:uafe-equal-maps, so it is $\mathrm{refl}$ up to a path. Concatenation of two loops gives the loop of the composite permutation, the first one applied first.
:::

The program of `examples/F11/univalence` lists the permutations of $\mathrm{Fin}(n)$ and checks that there are $n!$ of them for $n \le 6$, with $6$ for $n = 3$. It also checks the two composites above. A finite model shows these examples. It proves no theorem of type theory, and the loops themselves exist only by the axiom.

::: check chk:uafe-univalence

1. Why is $\mathrm{ua}(\mathrm{id}_A) \equiv \mathrm{refl}_A$ not a judgmental equality? Which path replaces it?
2. Compute $\mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}) \bullet \mathrm{ua}(\mathrm{exch}), 0_{\mathbf{2}})$ up to a path, with part 1 of @prop:pths-transport-laws.
3. In @ex:uafe-fin3, which permutation corresponds to $\mathrm{ua}(\tau) \bullet \mathrm{ua}(\tau)$, up to a path? You may use @cor:uafe-equal-maps of @sec:uafe-property.
:::
