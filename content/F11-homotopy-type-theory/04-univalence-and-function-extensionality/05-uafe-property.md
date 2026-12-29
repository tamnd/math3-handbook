---
title: Being an equivalence is a property
---

Chapter 3 gave three kinds of data that make a map $f : A \to B$ an equivalence: $\mathrm{biinv}(f)$, $\mathrm{isHAE}(f)$ and $\mathrm{isContrMap}(f)$ (@sec:eqvt-adjoint). From each one we built the other two, but we did not show that the maps between them are inverse to each other. With function extensionality we prove now that each of the three types has at most one element up to paths. Two elements of the same type then carry the same information, and "$f$ is an equivalence" says nothing beyond $f$.

"At most one element" has an exact form here. A type $X$ has this property if $X \to \mathrm{isContr}(X)$ has an element: as soon as an element of $X$ is given, $X$ is contractible. Then any two elements $x, x' : X$ are equal, since $x$ makes $X$ contractible and a contractible type has a path between any two elements (@sec:eqvt-contractible). Chapter 5 gives these types a name. In this section all types lie in one universe $\mathcal{U}$, as in Chapter 3, and the axiom for $\mathcal{U}$ is used.

## Contractibility is a property

::: proposition prop:uafe-contractible-property (Contractibility has at most one proof) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Let $A : \mathcal{U}$. If $\mathrm{isContr}(A)$ has an element, then $\mathrm{isContr}(A)$ is contractible. In particular, any two elements of $\mathrm{isContr}(A)$ are equal.
:::

::: proof
Let $(a, k) : \mathrm{isContr}(A)$, so $A$ is contractible. The type $\mathrm{isContr}(A) \equiv \sum_{c : A} \prod_{x : A} (c = x)$ is a Σ-type over $A$. For each $c$ and $x$ the path type $c = x$ is contractible, since $A$ is (@sec:eqvt-contractible). By @thm:uafe-weak-funext each $\prod_{x : A} (c = x)$ is contractible. Then @prop:eqvt-sigma-contractible shows that the Σ-type is contractible.
:::

## The three kinds of data

For $f : A \to B$ we split $\mathrm{biinv}(f) \equiv \mathrm{linv}(f) \times \mathrm{rinv}(f)$ into the left and the right inverses:

$$ \mathrm{linv}(f) := \sum_{g : B \to A} (g \circ f \sim \mathrm{id}_A), \qquad \mathrm{rinv}(f) := \sum_{h : B \to A} (f \circ h \sim \mathrm{id}_B). $$

::: theorem thm:uafe-equivalence-property (Being an equivalence is a property) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Let $f : A \to B$ with $A, B : \mathcal{U}$.

1. If $\mathrm{isContrMap}(f)$ has an element, then it is contractible.
2. If $f$ is an equivalence, then $\mathrm{linv}(f)$ and $\mathrm{rinv}(f)$ are contractible. So if $\mathrm{biinv}(f)$ has an element, then it is contractible.
3. If $\mathrm{isHAE}(f)$ has an element, then it is contractible.
4. Each map between two of the types $\mathrm{biinv}(f)$, $\mathrm{isHAE}(f)$ and $\mathrm{isContrMap}(f)$ is an equivalence.
:::

The plan: part 1 follows from @prop:uafe-contractible-property and weak function extensionality. For part 2 we turn homotopies into paths. A right inverse is then a point of a fiber of $f \circ -$ over $\mathrm{id}_B$, and $f \circ -$ is an equivalence, so its fibers are contractible. Left inverses work the same way with $- \circ f$. For part 3 we reorder the data of $\mathrm{isHAE}(f)$. A right inverse comes first, and the rest is a product of fibers of $\mathrm{ap}_f$. Part 4 follows from parts 1 to 3.

::: proof
Part 1. Let $\mathrm{isContrMap}(f) \equiv \prod_{b : B} \mathrm{isContr}(\mathrm{fib}_f(b))$ have an element. Then each $\mathrm{fib}_f(b)$ is contractible, so each $\mathrm{isContr}(\mathrm{fib}_f(b))$ is contractible by @prop:uafe-contractible-property. By @thm:uafe-weak-funext the product is contractible.

Part 2. Let $e$ be the equivalence $f$ with its data. For each $h : B \to A$, @thm:uafe-funext gives an equivalence $\mathrm{happly} : (f \circ h = \mathrm{id}_B) \to (f \circ h \sim \mathrm{id}_B)$. By part 1 of @thm:eqvt-total, these maps give an equivalence
$$ \sum_{h : B \to A} (f \circ h = \mathrm{id}_B) \to \mathrm{rinv}(f). $$
The domain is the fiber of $f \circ - : (B \to A) \to (B \to B)$ over $\mathrm{id}_B$. By @lem:uafe-postcompose with $X := B$, the map $f \circ -$ is an equivalence. @lem:eqvt-biinv-inverse, @thm:eqvt-adjointify and part 1 of @thm:eqvt-contractible-fibres show that its fibers are contractible. A right inverse of the displayed equivalence makes $\mathrm{rinv}(f)$ a retract of the domain, so $\mathrm{rinv}(f)$ is contractible by @prop:eqvt-retract-contractible. For $\mathrm{linv}(f)$ we argue in the same way with the fiber of $- \circ f : (B \to A) \to (A \to A)$ over $\mathrm{id}_A$. This map is an equivalence by @cor:uafe-precompose, for the constant family $A$ over $B$. A product of two contractible types is contractible (@sec:eqvt-contractible). If $\mathrm{biinv}(f)$ has an element, then $f$ is an equivalence, and so $\mathrm{biinv}(f)$ is contractible.

Part 3. Let $(g_0, \eta_0, \varepsilon_0, \tau_0) : \mathrm{isHAE}(f)$. Forget $\tau_0$ and apply part 2 of @lem:eqvt-biinv-inverse: $f$ is an equivalence. The map $(g, \eta, \varepsilon, \tau) \mapsto ((g, \varepsilon), \eta, \tau)$ goes from $\mathrm{isHAE}(f)$ to
$$ D := \sum_{(g, \varepsilon) : \mathrm{rinv}(f)} \ \sum_{\eta : g \circ f \sim \mathrm{id}_A} \ \prod_{x : A} \bigl(\mathrm{ap}_f(\eta(x)) = \varepsilon(f(x))\bigr). $$
The map $((g, \varepsilon), \eta, \tau) \mapsto (g, \eta, \varepsilon, \tau)$ goes back. Both composites are the identity on tuples, so Σ-induction gives the two homotopies with $\mathrm{refl}$ at each tuple. So it is enough to show that $D$ is contractible. Its base $\mathrm{rinv}(f)$ is contractible by part 2. Fix $(g, \varepsilon)$. @thm:mltt-choice-map, with $B(x) := (g(f(x)) = x)$ and $R(x, u) := (\mathrm{ap}_f(u) = \varepsilon(f(x)))$, makes the fiber of $D$ over $(g, \varepsilon)$ a retract of
$$ \prod_{x : A} \ \sum_{u : g(f(x)) = x} \bigl(\mathrm{ap}_f(u) = \varepsilon(f(x))\bigr) \equiv \prod_{x : A} \mathrm{fib}_{\mathrm{ap}_f}\bigl(\varepsilon(f(x))\bigr), $$
with section $\mathrm{back}$ and retraction $\mathrm{ac}$, as in the proof of @thm:uafe-funext. Here $\mathrm{ap}_f : (g(f(x)) = x) \to (f(g(f(x))) = f(x))$. It is an equivalence by @thm:eqvt-ap-equivalence, so its fibers are contractible, as in part 2. By @thm:uafe-weak-funext the product is contractible, and so is its retract. Now @prop:eqvt-sigma-contractible shows that $D$ is contractible.

Part 4. Let $X$ and $Y$ be two of the three types, with maps $u : X \to Y$ and $v : Y \to X$. Chapter 3 gives such maps (@sec:eqvt-adjoint). Let $x : X$. Then $X$ is contractible by parts 1 to 3, so there is a path $v(u(x)) = x$. In the same way each $y : Y$ makes $Y$ contractible and gives $u(v(y)) = y$. So $v$ is an inverse of $u$ with two homotopies, and part 2 of @lem:eqvt-biinv-inverse gives $\mathrm{biinv}(u)$.
:::

So the maps between these three types in @sec:eqvt-adjoint are equivalences, as Chapter 3 announced. The type of inverses with two homotopies, which that section passes through, is not one of the three (@rem:uafe-qinv). Part 2 has a consequence that we use often: an equivalence is fixed by its values.

::: corollary cor:uafe-equal-maps (Equivalences with the same values) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Let $e, e' : A \simeq B$ with a path $e(x) = e'(x)$ for each $x : A$. Then $e = e'$.
:::

::: proof
By Σ-induction on $e$ and $e'$ we may write $e = (f, w)$ and $e' = (f', w')$, with $w : \mathrm{biinv}(f)$ and $w' : \mathrm{biinv}(f')$. @thm:uafe-funext turns the given homotopy into a path $q : f = f'$. Transport along $q$ in the family $\mathrm{biinv}$ over $A \to B$ sends $w$ to an element of $\mathrm{biinv}(f')$. By part 2 of @thm:uafe-equivalence-property, $\mathrm{biinv}(f')$ is contractible, since it has the element $w'$. So there is a path from $\mathrm{transport}^{\mathrm{biinv}}(q, w)$ to $w'$. @thm:pths-sigma-paths joins $q$ and this path into a path $(f, w) = (f', w')$.
:::

::: remark rem:uafe-qinv (Inverses with two homotopies)
The type of inverses with two homotopies, $\sum_{g} \sum_{\eta : g \circ f \sim \mathrm{id}_A} (f \circ g \sim \mathrm{id}_B)$, is not among the three. @exr:eqvt-qinv-id computed it for $f := \mathrm{id}_A$, with function extensionality as a hypothesis, which is now a theorem. It is equivalent to $\prod_{x : A} (x = x)$. The 2013 book gives a type $A$ for which this type has two different elements, with the truncation of Chapter 7 [@hottbook2013, Section 4.1]. So this type can have two different elements, and the half adjoint law of @def:eqvt-half-adjoint is the extra datum that repairs it.
:::

::: example ex:uafe-two-matchings (The two matchings of 2)
We prove that $\mathbf{2} \simeq \mathbf{2}$ is equivalent to $\mathbf{2}$. Send $e$ to $e(0_{\mathbf{2}})$. Back, send $0_{\mathbf{2}}$ to $\mathrm{id}_{\mathbf{2}}$ and $1_{\mathbf{2}}$ to $\mathrm{exch}$, by $\mathbf{2}$-induction. The composite on $\mathbf{2}$ computes to the identity at $0_{\mathbf{2}}$ and at $1_{\mathbf{2}}$. For the other composite, let $e = (f, w)$ with inverse map $g$. By $\mathbf{2}$-induction each $b : \mathbf{2}$ has a path $b = 0_{\mathbf{2}}$ or a path $b = 1_{\mathbf{2}}$. A path $f(0_{\mathbf{2}}) = f(1_{\mathbf{2}})$ would give $0_{\mathbf{2}} = g(f(0_{\mathbf{2}})) = g(f(1_{\mathbf{2}})) = 1_{\mathbf{2}}$, which @prop:mltt-true-false excludes. So either $f(0_{\mathbf{2}}) = 0_{\mathbf{2}}$ and $f(1_{\mathbf{2}}) = 1_{\mathbf{2}}$, or $f(0_{\mathbf{2}}) = 1_{\mathbf{2}}$ and $f(1_{\mathbf{2}}) = 0_{\mathbf{2}}$. In the first case $\mathbf{2}$-induction gives $f \sim \mathrm{id}$, and in the second case $f \sim \mathrm{exch}$. @cor:uafe-equal-maps gives $e = \mathrm{id}_{\mathbf{2}}$ in the first case and $e = \mathrm{exch}$ in the second case. In each case we apply the back map to the path $f(0_{\mathbf{2}}) = 0_{\mathbf{2}}$, or to $f(0_{\mathbf{2}}) = 1_{\mathbf{2}}$. This shows that the composite sends $e$ to $e$ up to a path. With the axiom, $(\mathbf{2} = \mathbf{2}) \simeq (\mathbf{2} \simeq \mathbf{2}) \simeq \mathbf{2}$, and the two elements $\mathrm{refl}_{\mathbf{2}}$ and $\mathrm{ua}(\mathrm{exch})$ of @prop:uafe-universe-not-set are all of $\mathbf{2} = \mathbf{2}$ up to paths.
:::

::: check chk:uafe-property

1. Why does part 2 of @thm:uafe-equivalence-property assume that $f$ is an equivalence, and not only that $\mathrm{rinv}(f)$ has an element?
2. In part 3, why do we put $\varepsilon$ before $\eta$ in $D$?
3. Give two elements of $\prod_{x : \mathbf{2}} (x = x)$. Are they equal?
:::
