---
title: A type is known by its maps out
---

A higher inductive type is described by its maps out. So to compare two such types it is natural to compare their maps out. This section proves that two types with the same maps out, in a way that respects composition, are equivalent. It is a form of the lemma of Yoneda from category theory, here for the functions between types of one universe.

::: lemma lem:hits-yoneda (A type is known by its maps out) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $X, X' : \mathcal{U}_i$. For each $Y : \mathcal{U}_i$ let $e_Y : (X \to Y) \simeq (X' \to Y)$ be an equivalence. For all $Y, Z : \mathcal{U}_i$, $f : X \to Y$ and $h : Y \to Z$ let there be a path
$$ \nu(h, f) : h \circ e_Y(f) = e_Z(h \circ f). $$
Then $X \simeq X'$. The proof uses no axiom.
:::

The paths $\nu(h, f)$ are the condition of naturality. It is one path for each $f$ and each $h$, and no condition on these paths is needed. The universe $\mathcal{U}_i$ over which $Y$ runs must contain $X$ and $X'$, since the proof takes $Y := X$ and $Y := X'$.

::: proof
Put $r := e_X(\mathrm{id}_X) : X' \to X$. Let $e'$ be an inverse of $e_{X'}$, with $\varepsilon(u) : e_{X'}(e'(u)) = u$, and put $s := e'(\mathrm{id}_{X'}) : X \to X'$. Then $\varepsilon(\mathrm{id}_{X'}) : e_{X'}(s) = \mathrm{id}_{X'}$. We show that both composites of $r$ and $s$ are equal to the identity.

The composite $s \circ r$. Take $f := \mathrm{id}_X$ and $h := s$, with $Y := X$ and $Z := X'$. Since $s \circ \mathrm{id}_X \equiv s$ by the η-rule, naturality gives
$$ s \circ r \equiv s \circ e_X(\mathrm{id}_X) = e_{X'}(s \circ \mathrm{id}_X) \equiv e_{X'}(s) = \mathrm{id}_{X'}, $$
with the paths $\nu(s, \mathrm{id}_X)$ and $\varepsilon(\mathrm{id}_{X'})$.

The composite $r \circ s$. Take $f := s$ and $h := r$, with $Y := X'$ and $Z := X$. Naturality gives $\nu(r, s) : r \circ e_{X'}(s) = e_X(r \circ s)$. The left side is equal to $r \circ \mathrm{id}_{X'} \equiv r \equiv e_X(\mathrm{id}_X)$, by $\mathrm{ap}$ of $u \mapsto r \circ u$ on $\varepsilon(\mathrm{id}_{X'})$. So we have a path $e_X(\mathrm{id}_X) = e_X(r \circ s)$. Since $e_X$ is an equivalence, $\mathrm{ap}_{e_X}$ is an equivalence by @thm:eqvt-ap-equivalence, and its inverse gives a path $\mathrm{id}_X = r \circ s$.

Each path $q$ between functions gives the homotopy $\mathrm{happly}(q)$. So $r$ is an inverse of $s$ with two homotopies, and $s$ is an equivalence by part 2 of @lem:eqvt-biinv-inverse.
:::

In the uses below, $e_Y$ is a composite through a type of data $D(Y)$, such as the type of cocones. The next corollary checks the naturality once for such a composite.

::: corollary cor:hits-yoneda-data (Comparison through data) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $X, X' : \mathcal{U}_i$. For each $Y : \mathcal{U}_i$ let $D(Y)$ be a type, and for each $h : Y \to Z$ let $D(h) : D(Y) \to D(Z)$ be a function. Let $\alpha_Y : (X \to Y) \simeq D(Y)$ and $\alpha'_Y : (X' \to Y) \simeq D(Y)$ be equivalences with paths
$$ \alpha_Z(h \circ f) = D(h)(\alpha_Y(f)), \qquad \alpha'_Z(h \circ f') = D(h)(\alpha'_Y(f')) $$
for all $h : Y \to Z$, $f : X \to Y$ and $f' : X' \to Y$. Then $X \simeq X'$.
:::

::: proof
Let $\gamma_Y$ be an inverse of $\alpha'_Y$, with $\varepsilon_Y : \alpha'_Y \circ \gamma_Y \sim \mathrm{id}$, and put $e_Y := \gamma_Y \circ \alpha_Y$. It is an equivalence by @prop:eqvt-two-of-three. For $f : X \to Y$ and $h : Y \to Z$ there is a chain of paths
$$ \begin{aligned} \alpha'_Z(h \circ e_Y(f)) &= D(h)(\alpha'_Y(e_Y(f))) = D(h)(\alpha_Y(f)) \\ &= \alpha_Z(h \circ f) = \alpha'_Z(e_Z(h \circ f)). \end{aligned} $$
The first path is the condition on $\alpha'$ with $f' := e_Y(f)$. The second is $\mathrm{ap}_{D(h)}$ on $\varepsilon_Y(\alpha_Y(f))$. The third is the condition on $\alpha$, inverted. The fourth is $\varepsilon_Z(\alpha_Z(h \circ f))$, inverted. Since $\alpha'_Z$ is an equivalence, @thm:eqvt-ap-equivalence turns the chain into a path $\nu(h, f) : h \circ e_Y(f) = e_Z(h \circ f)$. Now @lem:hits-yoneda applies.
:::

The function $D(h)$ need not respect identities or composites, and no path between the given paths is used. In each use we define $D(h)$, give the two families of paths, and say which rule gives each path.

::: check chk:hits-yoneda

1. In the proof of @lem:hits-yoneda, write the types of $r$, $s$, $s \circ r$ and $r \circ s$.
2. Why can the universe of $Y$ not be smaller than a universe that contains $X$ and $X'$?
3. Let $D(Y) := Y \times Y$ and $D(h)(y_1, y_2) := (h(y_1), h(y_2))$. Find a type $X$ with an equivalence $(X \to Y) \simeq D(Y)$ that satisfies the condition of @cor:hits-yoneda-data.
:::
