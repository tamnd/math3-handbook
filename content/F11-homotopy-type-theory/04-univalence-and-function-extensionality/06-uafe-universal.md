---
title: Choice and universal properties
---

Chapters 1 and 3 built many pairs of maps whose composites were the identity up to a homotopy, not up to a path. Function extensionality turns each such pair into an equivalence. This section does it for the choice map and for the universal properties of the type formers and of pullbacks. In each proof we give both maps and say at which composite extensionality enters.

## The choice map

::: proposition prop:uafe-choice (Choice is an equivalence) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Let $A$ be a type, $B$ a family over $A$, and $R(x, y)$ a family over $x : A$ and $y : B(x)$. The maps $\mathrm{ac}$ and $\mathrm{back}$ of @thm:mltt-choice-map are inverse equivalences
$$ \prod_{x : A} \sum_{y : B(x)} R(x, y) \ \simeq \ \sum_{f : \prod_{x : A} B(x)} \prod_{x : A} R(x, f(x)). $$
:::

::: proof
@thm:mltt-choice-map gives a path $\mathrm{ac}(\mathrm{back}(w)) = w$ for each $w$. It gives only a pointwise path $\mathrm{back}(\mathrm{ac}(g))(x) = g(x)$ for each $g$ and $x$. Here extensionality enters: @thm:uafe-funext turns these pointwise paths into a path $\mathrm{back}(\mathrm{ac}(g)) = g$. So $\mathrm{back}$ is an inverse of $\mathrm{ac}$ with two homotopies, and part 2 of @lem:eqvt-biinv-inverse gives $\mathrm{biinv}(\mathrm{ac})$.
:::

The left side says: for each $x$ there is a $y$ with $R(x, y)$. The right side says: there is a function $f$ that chooses such a $y$ for each $x$. In this volume a proof of existence gives an element, so the two sides carry the same data. @fig:uafe-choice draws them. This is not the axiom of choice of set theory. Chapter 7 states that axiom with a weaker form of existence, and there it is a hypothesis with content.

::: figure fig:uafe-choice {fig=f11-uafe-choice width=0.8}
A family of columns $B(x)$ over the points $x$ of $A$. An element of $\prod_{x : A} \sum_{y : B(x)} R(x, y)$ marks one point $y$ in each column, with a witness of $R(x, y)$. Read along the marked points, the same data give a function $f$ through the columns and a witness of $R(x, f(x))$ at each $x$.
:::

## Maps out of the type formers

The rules of a type former say how to build a map out of it. The next result says that each map out of it arises in this way, once and up to a path.

::: proposition prop:uafe-universal (Maps out of the type formers) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Let $A$, $B$ and $C$ be types, and let $D$ be a family over $A$.

1. The type $\mathbf{0} \to C$ is contractible.
2. The map $f \mapsto f(\star)$ is an equivalence $(\mathbf{1} \to C) \simeq C$.
3. The map $f \mapsto (f \circ \mathrm{inl}, f \circ \mathrm{inr})$ is an equivalence $(A + B \to C) \simeq (A \to C) \times (B \to C)$.
4. The map $f \mapsto \lambda x.\, \lambda u.\, f((x, u))$ is an equivalence $\bigl(\sum_{x : A} D(x) \to C\bigr) \simeq \prod_{x : A} (D(x) \to C)$.
:::

::: proof
In each part we name the map $\varphi$ and its inverse $\psi$. One composite is the identity by computation. For the other one we construct a pointwise path by the induction principle of the type former, and @thm:uafe-funext turns it into a path. Part 2 of @lem:eqvt-biinv-inverse then gives $\mathrm{biinv}(\varphi)$.

Part 1. The eliminator of $\mathbf{0}$ gives $a : \mathbf{0} \to C$, the center. For $f : \mathbf{0} \to C$ the eliminator of $\mathbf{0}$ also gives an element of $\prod_{x : \mathbf{0}} (a(x) = f(x))$, since there is no case to treat. Extensionality enters here: @thm:uafe-funext gives a path $a = f$, and this is the contraction.

Part 2. Put $\psi(c) := \lambda t.\, c$. Then $\varphi(\psi(c)) \equiv c$ by β. Next, $\psi(\varphi(f)) \equiv \lambda t.\, f(\star)$. A path $f(\star) = f(t)$ for each $t : \mathbf{1}$ comes from $\mathbf{1}$-induction, with $\mathrm{refl}$ at $\star$. Extensionality enters at this composite.

Part 3. Put $\psi(g, h) := \lambda z.\, \mathrm{ind}_+(g, h, z)$, the map with $\mathrm{inl}(x) \mapsto g(x)$ and $\mathrm{inr}(y) \mapsto h(y)$. Then $\varphi(\psi(g, h)) \equiv (\lambda x.\, g(x), \lambda y.\, h(y)) \equiv (g, h)$ by the computation rules of $+$ and η. For a general element of the product we use Σ-induction, with $\mathrm{refl}$ at each pair. Next, $\psi(\varphi(f))(\mathrm{inl}(x)) \equiv f(\mathrm{inl}(x))$ and $\psi(\varphi(f))(\mathrm{inr}(y)) \equiv f(\mathrm{inr}(y))$. So $+$-induction gives a pointwise path, with $\mathrm{refl}$ in each case. Extensionality enters at this composite.

Part 4. Put $\psi(g) := \lambda w.\, g(\mathrm{pr}_1(w))(\mathrm{pr}_2(w))$. Then $\varphi(\psi(g)) \equiv \lambda x.\, \lambda u.\, g(x)(u) \equiv g$ by β, the rules of the projections and η twice. Next, $\psi(\varphi(f))(w) \equiv f((\mathrm{pr}_1(w), \mathrm{pr}_2(w)))$, and Σ-induction gives a pointwise path to $f(w)$, with $\mathrm{refl}$ at each pair $(x, u)$. Extensionality enters at this composite.
:::

In part 1, an element of $\mathbf{0}$ is never needed: two maps out of $\mathbf{0}$ agree at each point for a trivial reason. Part 3 is the rule "a map out of a sum is a pair of maps". For $A := B := \mathbf{1}$ it gives $(\mathbf{1} + \mathbf{1} \to C) \simeq C \times C$, and @exr:uafe-two-maps asks for the form with $\mathbf{2}$.

Later chapters need the same results for dependent functions, with a family $C$ over the type former. Two of the proofs above do not carry over. In part 4, $\psi(g)(w)$ lies in $C((\mathrm{pr}_1(w), \mathrm{pr}_2(w)))$, and not in $C(w)$. In part 2, $\lambda t.\, c$ has no type $\prod_{t : \mathbf{1}} C(t)$ when $C$ varies. So we take the eliminators themselves as the inverses.

::: corollary cor:uafe-universal-dependent (Dependent maps out of the type formers) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Let $A$ and $B$ be types, and let $D$ be a family over $A$.

1. For a family $C$ over $\mathbf{0}$, the type $\prod_{x : \mathbf{0}} C(x)$ is contractible.
2. For a family $C$ over $\mathbf{1}$, the map $\varphi(f) := f(\star)$ is an equivalence $\prod_{t : \mathbf{1}} C(t) \simeq C(\star)$.
3. For a family $C$ over $A + B$, the map $\varphi(f) := (\lambda a.\, f(\mathrm{inl}(a)), \lambda b.\, f(\mathrm{inr}(b)))$ is an equivalence
$$ \prod_{z : A + B} C(z) \simeq \prod_{a : A} C(\mathrm{inl}(a)) \times \prod_{b : B} C(\mathrm{inr}(b)). $$
4. For a family $C$ over $\sum_{x : A} D(x)$, the map $\varphi(f) := \lambda x.\, \lambda u.\, f((x, u))$ is an equivalence
$$ \prod_{w : \sum_{x : A} D(x)} C(w) \simeq \prod_{x : A} \prod_{u : D(x)} C((x, u)). $$
:::

::: proof
In parts 2 to 4 the inverse $\psi$ is the eliminator of the type former with the motive $C$ (@sec:mltt-data, @sec:mltt-pi-sigma). The composite $\varphi \circ \psi$ is the identity by the computation rules, at least on each constructor. The composite $\psi \circ \varphi$ agrees with the identity only at each point. We construct this pointwise path with the eliminator again, and @thm:uafe-funext turns it into a path. Part 2 of @lem:eqvt-biinv-inverse then gives $\mathrm{biinv}(\varphi)$.

Part 1. Put $c := \mathrm{ind}_{\mathbf{0}}(C)$, the center. Let $f : \prod_{x : \mathbf{0}} C(x)$. The eliminator of $\mathbf{0}$ with the motive $x \mapsto (c(x) = f(x))$ gives an element of $\prod_{x : \mathbf{0}} (c(x) = f(x))$, with no case to treat. @thm:uafe-funext turns it into a path $c = f$, and this is the contraction. No judgement enters, since $\mathbf{0}$ has no computation rule.

Part 2. Put $\psi(c) := \mathrm{ind}_{\mathbf{1}}(C, c)$ for $c : C(\star)$. Then $\varphi(\psi(c)) \equiv \mathrm{ind}_{\mathbf{1}}(C, c, \star) \equiv c$ by the computation rule of $\mathbf{1}$. So $c \mapsto \mathrm{refl}_c$ is the homotopy $\varphi \circ \psi \sim \mathrm{id}$, by a judgement at each $c$. Next, let $f : \prod_{t : \mathbf{1}} C(t)$. Then $\psi(\varphi(f)) \equiv \mathrm{ind}_{\mathbf{1}}(C, f(\star))$, and for each $t : \mathbf{1}$ we need a path $\mathrm{ind}_{\mathbf{1}}(C, f(\star), t) = f(t)$ in $C(t)$. The eliminator of $\mathbf{1}$ with the motive $t \mapsto (\mathrm{ind}_{\mathbf{1}}(C, f(\star), t) = f(t))$ gives it. Its case at $\star$ is $\mathrm{refl}_{f(\star)}$, since the left side computes to $f(\star)$ there. This is only a path at each point, and @thm:uafe-funext turns it into a path $\psi(\varphi(f)) = f$.

Part 3. Put $\psi(y) := \mathrm{ind}_{+}(C, \mathrm{pr}_1(y), \mathrm{pr}_2(y))$. At a pair, $\psi((g, h)) \equiv \mathrm{ind}_{+}(C, g, h)$ by the rules of the projections. So $\varphi(\psi((g, h)))$ is the pair of $\lambda a.\, \mathrm{ind}_{+}(C, g, h, \mathrm{inl}(a))$ and $\lambda b.\, \mathrm{ind}_{+}(C, g, h, \mathrm{inr}(b))$. By the computation rules of $+$ and by η, this is $(g, h)$. This is a judgement at each pair, but not at a variable $y$. So Σ-induction on $y$, with $\mathrm{refl}$ at each pair, gives the homotopy $\varphi \circ \psi \sim \mathrm{id}$. Next, let $f : \prod_{z : A + B} C(z)$. Then
$$ \psi(\varphi(f))(z) \equiv \mathrm{ind}_{+}\bigl(C, \lambda a.\, f(\mathrm{inl}(a)), \lambda b.\, f(\mathrm{inr}(b)), z\bigr). $$
The eliminator of $+$ with the motive $z \mapsto (\psi(\varphi(f))(z) = f(z))$ gives a path at each $z$. At $\mathrm{inl}(a)$ the left side computes to $f(\mathrm{inl}(a))$, and the case is $\mathrm{refl}$. The case $\mathrm{inr}(b)$ is the same. @thm:uafe-funext turns these paths into a path $\psi(\varphi(f)) = f$.

Part 4. Put $\psi(g) := \mathrm{ind}_{\Sigma}(C, g)$, the map $\mathrm{unc}$ of @sec:mltt-pi-sigma. Then
$$ \varphi(\psi(g)) \equiv \lambda x.\, \lambda u.\, \mathrm{ind}_{\Sigma}(C, g, (x, u)) \equiv \lambda x.\, \lambda u.\, g(x, u) \equiv g $$
by β, the computation rule @eq:mltt-sigma-rule and η twice. This is a judgement for every $g$. Next, let $f : \prod_{w} C(w)$. Then $\psi(\varphi(f))(w) \equiv \mathrm{ind}_{\Sigma}(C, \lambda x.\, \lambda u.\, f((x, u)), w)$. Σ-induction with the motive $w \mapsto (\psi(\varphi(f))(w) = f(w))$ gives a path at each $w$. At a pair $(x, u)$ both sides compute to $f((x, u))$, and the case is $\mathrm{refl}$. @thm:uafe-funext turns these paths into a path $\psi(\varphi(f)) = f$. This is the step that @sec:mltt-pi-sigma left open.
:::

For a constant family $C$ the corollary gives @prop:uafe-universal again, with the eliminators as the inverses.

## Maps into a pullback

Let $f : A \to C$ and $g : B \to C$, with the pullback $A \times_C B$ and its maps $\pi_1$, $\pi_2$ and $\pi$ of @def:eqvt-pullback. A cone over a type $T$ is a triple $(p_1, p_2, K)$ with $p_1 : T \to A$, $p_2 : T \to B$ and $K : f \circ p_1 \sim g \circ p_2$. Chapter 3 announced that a pullback square has the universal property of F6 for maps into it. We prove it now.

::: proposition prop:uafe-pullback-universal (Maps into a pullback) {lean="none: the statement is about path types, and Lean's Eq is a Prop with proof irrelevance"}
Let $A$, $B$, $C$ and $T$ be types of one universe, with $f : A \to C$ and $g : B \to C$.

1. The map $\varphi(h) := (\pi_1 \circ h, \pi_2 \circ h, \pi \circ h)$ is an equivalence
$$ (T \to A \times_C B) \simeq \sum_{p_1 : T \to A} \ \sum_{p_2 : T \to B} \ (f \circ p_1 \sim g \circ p_2). $$
2. Let $(X, q_1, q_2, L)$ be a pullback square over $f$ and $g$. Then $k \mapsto (q_1 \circ k, q_2 \circ k, L \circ k)$ is an equivalence from $T \to X$ to the type of cones over $T$.
:::

::: proof
Part 1. The third component of $\varphi(h)$ is well typed, since $\pi(h(t)) : f(\pi_1(h(t))) = g(\pi_2(h(t)))$. The inverse is the gap map: $\psi(p_1, p_2, K) := \lambda t.\, (p_1(t), p_2(t), K(t))$. Then $\varphi(\psi(p_1, p_2, K)) \equiv (\lambda t.\, p_1(t), \lambda t.\, p_2(t), \lambda t.\, K(t))$ by the rules of the projections, and this is $(p_1, p_2, K)$ by η. Σ-induction extends this to all cones, with $\mathrm{refl}$ at each triple. Next, $\psi(\varphi(h))(t) \equiv (\pi_1(h(t)), \pi_2(h(t)), \pi(h(t)))$, and @prop:mltt-sigma-eta, used twice, gives a path from it to $h(t)$. Extensionality enters here: @thm:uafe-funext turns these paths into a path $\psi(\varphi(h)) = h$. Part 2 of @lem:eqvt-biinv-inverse gives $\mathrm{biinv}(\varphi)$.

Part 2. The gap map $\mathrm{gap}_L : X \to A \times_C B$ is an equivalence by the definition of a pullback square. By @lem:uafe-postcompose, $\mathrm{gap}_L \circ -$ is an equivalence from $T \to X$ to $T \to A \times_C B$. Its composite with $\varphi$ of part 1 sends $k$ to
$$ \varphi(\mathrm{gap}_L \circ k) \equiv (\lambda t.\, q_1(k(t)), \lambda t.\, q_2(k(t)), \lambda t.\, L(k(t))), $$
which is the map of the statement. A composite of two equivalences is an equivalence (@sec:eqvt-calculus).
:::

In F6 a cone is a commuting square, with an equation $f \circ p_1 = g \circ p_2$. With @thm:uafe-funext the homotopy $K$ is the same as a path $f \circ p_1 = g \circ p_2$. So part 2 is the universal property of F6, with the data of paths kept. For $T := \mathbf{1}$ this is the definition of a pullback square: the gap map is an equivalence from $X$ to the type of triples $(a, b, r)$ with $r : f(a) = g(b)$. The cones over $\mathbf{1}$ are these triples too. Part 1 gives an equivalence from the cones over $\mathbf{1}$ to $\mathbf{1} \to A \times_C B$, and part 2 of @prop:uafe-universal continues it to $A \times_C B$. The composite sends $(p_1, p_2, K)$ to $(p_1(\star), p_2(\star), K(\star))$.

::: check chk:uafe-universal

1. Which composite in part 3 of @prop:uafe-universal is the identity by computation, and which one needs @thm:uafe-funext?
2. Write the center of $\mathbf{0} \to C$ for $C := \mathbb{N}$. Why is there no choice to make?
3. In @prop:uafe-choice, take $R(x, y) := \mathbf{1}$. Which equivalence do you get?
:::
