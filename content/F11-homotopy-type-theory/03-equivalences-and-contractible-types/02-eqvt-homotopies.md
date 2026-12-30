---
title: Homotopies and inverses
---

A homotopy $H : f \sim g$ is a family of paths $H(x) : f(x) = g(x)$, one at each point (@def:pths-homotopy). It is not a path in the function type, and no rule of this chapter turns it into one. This section composes homotopies with maps, recalls how a homotopy to the identity acts on itself, and states the first notion of an inverse. Then it shows why this notion carries too much data.

## Homotopies and maps

Start with an example on $\mathbb{Z}$. By @prop:mltt-int-successor there is a path $H(z) : \mathrm{pred}(\mathrm{succ}(z)) = z$ for each $z$, so $H : \mathrm{pred} \circ \mathrm{succ} \sim \mathrm{id}_{\mathbb{Z}}$. Apply $\mathrm{succ}$ to each of these paths. We get $\mathrm{ap}_{\mathrm{succ}}(H(z)) : \mathrm{succ}(\mathrm{pred}(\mathrm{succ}(z))) = \mathrm{succ}(z)$, a homotopy $\mathrm{succ} \circ \mathrm{pred} \circ \mathrm{succ} \sim \mathrm{succ}$. Or put $\mathrm{pred}(z)$ in place of $z$. We get $H(\mathrm{pred}(z)) : \mathrm{pred}(\mathrm{succ}(\mathrm{pred}(z))) = \mathrm{pred}(z)$, a homotopy $\mathrm{pred} \circ \mathrm{succ} \circ \mathrm{pred} \sim \mathrm{pred}$.

In general, let $f, g : A \to B$ and $H : f \sim g$. For a map $h : B \to C$ and a map $k : D \to A$ we have two new homotopies,
$$(\mathrm{ap}_h \circ H)(x) := \mathrm{ap}_h(H(x)), \qquad (H \circ k)(w) := H(k(w)).$$
The first is a homotopy $h \circ f \sim h \circ g$, and the second is a homotopy $f \circ k \sim g \circ k$. Together with the operations of Chapter 2, $x \mapsto \mathrm{refl}_{f(x)}$, $x \mapsto H(x)^{-1}$ and $x \mapsto H(x) \bullet K(x)$, these are all the operations on homotopies that this chapter needs.

A homotopy to the identity has one more property. Let $f : A \to A$ and $H : f \sim \mathrm{id}_A$. Then $H \circ f$ and $\mathrm{ap}_f \circ H$ are two homotopies $f \circ f \sim f$, and @cor:pths-homotopy-id gives a path $H(f(x)) = \mathrm{ap}_f(H(x))$ for each $x$. Take $f := \mathrm{pred} \circ \mathrm{succ}$ and the homotopy $H$ above, at the closed integer $z := \mathrm{pos}(2)$. Both sides compute: $f(z) \equiv z$, the path $H(z)$ is $\mathrm{refl}$ by the proof of @prop:mltt-int-successor, and $\mathrm{ap}_f(\mathrm{refl}) \equiv \mathrm{refl}$. So both sides are $\mathrm{refl}$. For a variable $z$ neither side computes. For $\mathbb{Z}$ a case split on $z$ also gives the path. A general type $A$ has no such cases, and the corollary gives the path there. @sec:eqvt-adjoint uses it for this reason.

## An inverse with two homotopies

Let $f : A \to B$. An *inverse with two homotopies* for $f$ is a triple $(g, \eta, \varepsilon)$ with $g : B \to A$, $\eta : g \circ f \sim \mathrm{id}_A$ and $\varepsilon : f \circ g \sim \mathrm{id}_B$. The type of these triples is
$$\sum_{g : B \to A} \bigl((g \circ f \sim \mathrm{id}_A) \times (f \circ g \sim \mathrm{id}_B)\bigr).$$
It is the direct copy of a homotopy equivalence of spaces. @sec:eqvt-opening asked whether it is the right notion, and the answer is no. We use it only as a step between the right notions.

::: example ex:eqvt-successor (The successor of the integers)
Let $\mathrm{succ}, \mathrm{pred} : \mathbb{Z} \to \mathbb{Z}$ be the maps of @eq:mltt-int-succ. @prop:mltt-int-successor gives paths $\eta(z) : \mathrm{pred}(\mathrm{succ}(z)) = z$ and $\varepsilon(z) : \mathrm{succ}(\mathrm{pred}(z)) = z$ for each $z$. So $(\mathrm{pred}, \eta, \varepsilon)$ is an inverse with two homotopies for $\mathrm{succ}$, and the pair $((\mathrm{pred}, \eta), (\mathrm{pred}, \varepsilon))$ is an element of $\mathrm{biinv}(\mathrm{succ})$. So $\mathrm{succ}$ is an equivalence $\mathbb{Z} \simeq \mathbb{Z}$. On each closed integer, such as $\mathrm{neg}(3)$, both paths are $\mathrm{refl}$, because the case analysis that defines them computes. On a variable $z$ they are stuck, as the terms $\mathrm{pred}(\mathrm{succ}(z))$ and $\mathrm{succ}(\mathrm{pred}(z))$ are.
:::

A bi-invertible map has a left inverse $g$ and a right inverse $h$ (@def:idty-equivalence). They agree up to a homotopy, and one of them is then a two-sided inverse.

::: lemma lem:eqvt-biinv-inverse (One inverse from two) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $f : A \to B$.

1. Let $((g, \eta), (h, \varepsilon)) : \mathrm{biinv}(f)$. Put $\gamma(y) := \mathrm{ap}_g(\varepsilon(y))^{-1} \bullet \eta(h(y))$ and $\varepsilon'(y) := \mathrm{ap}_f(\gamma(y)) \bullet \varepsilon(y)$. Then $\gamma : g \sim h$, and $(g, \eta, \varepsilon')$ is an inverse with two homotopies for $f$.
2. Let $(g, \eta, \varepsilon)$ be an inverse with two homotopies for $f$. Then $((g, \eta), (g, \varepsilon)) : \mathrm{biinv}(f)$.
:::

::: proof
Part 1. We check the types. For $y : B$ we have $\varepsilon(y) : f(h(y)) = y$, so $\mathrm{ap}_g(\varepsilon(y)) : g(f(h(y))) = g(y)$ and its inverse goes from $g(y)$ to $g(f(h(y)))$. Next $\eta(h(y)) : g(f(h(y))) = h(y)$. The concatenation $\gamma(y)$ is a path $g(y) = h(y)$, so $\gamma : g \sim h$. Then $\mathrm{ap}_f(\gamma(y)) : f(g(y)) = f(h(y))$, and with $\varepsilon(y) : f(h(y)) = y$ we get $\varepsilon'(y) : f(g(y)) = y$. So $\varepsilon' : f \circ g \sim \mathrm{id}_B$, and $\eta : g \circ f \sim \mathrm{id}_A$ is unchanged.

Part 2. The pair $(g, \eta)$ is a left inverse and the pair $(g, \varepsilon)$ is a right inverse, as the two factors of $\mathrm{biinv}(f)$ ask.
:::

So the two kinds of data give each other. The two maps of the lemma are not inverse to each other. Start with $(g, \eta, \varepsilon)$, go to $\mathrm{biinv}(f)$ by part 2, and come back by part 1. The result is $(g, \eta, \varepsilon'')$ with $\varepsilon''(y) = \mathrm{ap}_f(\mathrm{ap}_g(\varepsilon(y))^{-1} \bullet \eta(g(y))) \bullet \varepsilon(y)$, and in general this path is not $\varepsilon(y)$. For an example take $f := g := \mathrm{id}_A$ and two families of loops $\eta := \ell$ and $\varepsilon := \ell'$ in $\prod_{x : A} (x = x)$. Then the path is equal to $\ell(y)$, and not to $\ell'(y)$ in general. By part 4 of @prop:pths-ap-laws it is $(\ell'(y)^{-1} \bullet \ell(y)) \bullet \ell'(y)$, and @prop:pths-naturality for $\ell$ at the loop $\ell'(y)$ gives $\ell(y) \bullet \ell'(y) = \ell'(y) \bullet \ell(y)$, so it cancels to $\ell(y)$. @sec:eqvt-adjoint shows that this change of $\varepsilon$ has a use.

## Too much data

@sec:eqvt-opening found a copy of $\prod_{x : A} (x = x)$ in the data for $\mathrm{id}_A$. We now say this more precisely. Fix $g := \mathrm{id}_A$. Then $\eta$ and $\varepsilon$ are two elements of $\mathrm{id}_A \sim \mathrm{id}_A$, which is the type $\prod_{x : A} (x = x)$ by the definition of $\sim$. So each pair $(\ell, \ell')$ of families of loops gives an inverse with two homotopies $(\mathrm{id}_A, \ell, \ell')$ for $\mathrm{id}_A$.

The left inverses behave differently. A left inverse of $\mathrm{id}_A$ is a pair $(g, \eta)$ with $\eta : g \sim \mathrm{id}_A$. If homotopies were paths, this would be a pair $(g, e)$ with $e : g = \mathrm{id}_A$, and the next section shows, from @prop:eqvt-singleton and @prop:eqvt-retract-contractible, that the type of such pairs is contractible. Function extensionality makes this argument work, and Chapter 4 proves that $\mathrm{biinv}(f)$ has at most one element up to paths. For the type of inverses with two homotopies of $\mathrm{id}_A$, @exr:eqvt-qinv-id does the computation with function extensionality as a named hypothesis. The answer is $\prod_{x : A} (x = x)$, and this type can have many elements.

::: check chk:eqvt-homotopies

1. Let $H : f \sim g$ with $f, g : A \to B$, and let $h : B \to C$. Write the type of $(\mathrm{ap}_h \circ H)(x)$.
2. In @lem:eqvt-biinv-inverse, why do we need $\mathrm{ap}_g$ and not $\varepsilon(y)$ itself to compare $g(y)$ with $h(y)$?
3. For $f := \mathrm{id}_A$ and $((\mathrm{id}_A, \ell), (\mathrm{id}_A, \ell')) : \mathrm{biinv}(\mathrm{id}_A)$, compute $\gamma$ and $\varepsilon'$ of @lem:eqvt-biinv-inverse.
:::
