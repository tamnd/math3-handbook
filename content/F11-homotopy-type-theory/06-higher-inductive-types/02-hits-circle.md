---
title: The circle
---

The circle is the simplest type with a path that is not $\mathrm{refl}$. Section 1.7 listed its rules among the schemes of the volume. Here we state them in full and derive the rule for maps into a fixed type. We prove that a map out of the circle is the same as a point with a loop. Then we show that the loop is not $\mathrm{refl}$.

## The rules

A **higher inductive type** is a type given by constructors of two kinds. A **point constructor** gives elements of the type, as $0$ and $\mathrm{succ}$ give elements of $\mathbb{N}$. A **path constructor** gives paths between elements of the type. The induction rule of such a type goes into each family over it, with values in any universe. Its data are one element for each point constructor and one path over each path constructor. It computes on a point constructor by a judgement, and on a path constructor only up to a named path. We add each higher inductive type to the theory as a new rule. No theorem builds it from the rules of Chapter 1, and @sec:hits-known names the models where the rules hold.

::: definition def:hits-circle (The circle) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
The **circle type** $S^1$, or the circle, is a type of $\mathcal{U}_0$ with these rules.

1. Constructors: a point $\mathrm{base} : S^1$ and a path $\mathrm{loop} : \mathrm{base} = \mathrm{base}$.
2. Induction: let $P : S^1 \to \mathcal{U}_j$ for any universe $\mathcal{U}_j$, let $b : P(\mathrm{base})$, and let $\ell : b =^P_{\mathrm{loop}} b$. Then there is a function $\mathrm{ind}_{S^1}(b, \ell) : \prod_{x : S^1} P(x)$.
3. Computation: $\mathrm{ind}_{S^1}(b, \ell)(\mathrm{base}) \equiv b$ by a judgement, and there is a path
$$ \beta_{S^1}(b, \ell) : \mathrm{apd}_{\mathrm{ind}_{S^1}(b, \ell)}(\mathrm{loop}) = \ell. $$
:::

The type of $\beta_{S^1}(b, \ell)$ is correct because of the first rule of computation. With $s := \mathrm{ind}_{S^1}(b, \ell)$, the path $\mathrm{apd}_s(\mathrm{loop})$ of @def:pths-apd has the type $\mathrm{transport}^P(\mathrm{loop}, s(\mathrm{base})) = s(\mathrm{base})$, and $s(\mathrm{base}) \equiv b$. So it lies in $b =^P_{\mathrm{loop}} b$, the type of $\ell$. In words, a section of $P$ is given by a point over $\mathrm{base}$ and a path over $\mathrm{loop}$ from this point to itself.

::: pitfall pit:hits-loop-rule (The rule on loop is a path)
A proof may replace $\mathrm{ind}_{S^1}(b, \ell)(\mathrm{base})$ with $b$ anywhere, since the two terms are the same by a judgement. It may not replace $\mathrm{apd}_{\mathrm{ind}_{S^1}(b, \ell)}(\mathrm{loop})$ with $\ell$ without a step. It must use the path $\beta_{S^1}(b, \ell)$, for example by transport along it or by $\mathrm{ap}$ of a function. In this chapter every such step names the path. @sec:hits-known says where the second rule is also a judgement.
:::

## Maps into a fixed type

The rule for a constant family $P(x) := A$ is the rule for maps $S^1 \to A$. A path over $\mathrm{loop}$ in a constant family is a path $\mathrm{transport}^{x \mapsto A}(\mathrm{loop}, a) = a$, and transport in a constant family does nothing, up to a path. For $q : x = y$ in any type and $a : A$, let
$$ c_q(a) : \mathrm{transport}^{z \mapsto A}(q, a) = a $$
be defined by based path induction on $q$, with $c_{\mathrm{refl}}(a) := \mathrm{refl}_a$, as in @exr:pths-transport-const. For a function $f$ into $A$ there is then a path
$$ \delta_f(q) : \mathrm{apd}_f(q) = c_q(f(x)) \bullet \mathrm{ap}_f(q). $$
It is defined by based path induction on $q$: for $q \equiv \mathrm{refl}_x$ both sides are $\mathrm{refl}$, since $\mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$, and we put $\delta_f(\mathrm{refl}) := \mathrm{refl}$.

::: lemma lem:hits-circle-rec (Recursion on the circle) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $A : \mathcal{U}_j$, $a : A$ and $p : a = a$. There is a function $\mathrm{rec}_{S^1}(a, p) : S^1 \to A$ with $\mathrm{rec}_{S^1}(a, p)(\mathrm{base}) \equiv a$ and a path
$$ \beta'_{S^1}(a, p) : \mathrm{ap}_{\mathrm{rec}_{S^1}(a, p)}(\mathrm{loop}) = p. $$
:::

::: proof
Take the constant family $P(x) := A$, the point $b := a$ and the path $\ell := c_{\mathrm{loop}}(a) \bullet p$ over $\mathrm{loop}$. Put $f := \mathrm{ind}_{S^1}(a, \ell)$ and $\mathrm{rec}_{S^1}(a, p) := f$. The first rule of computation gives $f(\mathrm{base}) \equiv a$. The path $\beta_{S^1}(a, \ell)$ and the path $\delta_f(\mathrm{loop})$ together give
$$ c_{\mathrm{loop}}(a) \bullet \mathrm{ap}_f(\mathrm{loop}) = \mathrm{apd}_f(\mathrm{loop}) = c_{\mathrm{loop}}(a) \bullet p. $$
Part 1 of @prop:pths-cancel removes $c_{\mathrm{loop}}(a)$ on the left and gives the path $\beta'_{S^1}(a, p)$.
:::

So a map $S^1 \to A$ is given by a point $a$ and a loop $p$ at $a$. The map sends $\mathrm{base}$ to $a$ by a judgement, and it sends $\mathrm{loop}$ to $p$ up to the path $\beta'_{S^1}(a, p)$. @fig:hits-circle draws the two constructors and such a map.

::: figure fig:hits-circle {fig=f11-hits-circle width=0.85}
On the left, the circle with its point constructor $\mathrm{base}$ and its path constructor $\mathrm{loop}$. On the right, a type $A$ with a point $a$ and a loop $p$ at $a$. The map $\mathrm{rec}_{S^1}(a, p)$ sends $\mathrm{base}$ to $a$ by a judgement and $\mathrm{loop}$ to $p$ up to a path.
:::

## The universal property

Two sections of a family that agree on the constructors should agree everywhere. To prove this we need transport in a family of paths between two sections. @thm:pths-transport-paths does this for two functions into a fixed type, and the next lemma does it for sections.

::: lemma lem:hits-transport-sections (Transport between two sections) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $P : A \to \mathcal{U}$, let $t, s : \prod_{x : A} P(x)$, let $p : x = y$ in $A$ and let $u : t(x) = s(x)$. Write $T_p := \mathrm{transport}^P(p, -)$. Then there is a path
$$ \mathrm{transport}^{z \mapsto t(z) = s(z)}(p, u) = \mathrm{apd}_t(p)^{-1} \bullet \mathrm{ap}_{T_p}(u) \bullet \mathrm{apd}_s(p). $$
:::

::: proof
The right side is well typed: $\mathrm{apd}_t(p)^{-1} : t(y) = T_p(t(x))$, then $\mathrm{ap}_{T_p}(u) : T_p(t(x)) = T_p(s(x))$, and $\mathrm{apd}_s(p) : T_p(s(x)) = s(y)$. We use based path induction on $p$, for all $u$. For $p \equiv \mathrm{refl}_x$ the left side is $u$. On the right, $\mathrm{apd}$ of $\mathrm{refl}$ is $\mathrm{refl}$, $\mathrm{refl}^{-1} \equiv \mathrm{refl}$, and $T_{\mathrm{refl}} \equiv \lambda v.\, v \equiv \mathrm{id}_{P(x)}$. So the right side is $\mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(u) \bullet \mathrm{refl} \equiv \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(u)$. The path $\mathrm{lu}$ of @sec:pths-concatenation and part 4 of @prop:pths-ap-laws take it to $u$.
:::

In a concatenation of three paths we leave out the brackets. They group to the left, and the associativity path of @sec:pths-concatenation moves between the two groupings.

::: theorem thm:hits-circle-universal (Maps out of the circle) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $P : S^1 \to \mathcal{U}_j$ and $A : \mathcal{U}_j$.

1. The map $\Phi(s) := (s(\mathrm{base}), \mathrm{apd}_s(\mathrm{loop}))$ is an equivalence
$$ \prod_{x : S^1} P(x) \ \simeq \ \sum_{b : P(\mathrm{base})} \bigl(b =^P_{\mathrm{loop}} b\bigr). $$
2. The map $\varphi(f) := (f(\mathrm{base}), \mathrm{ap}_f(\mathrm{loop}))$ is an equivalence
$$ (S^1 \to A) \ \simeq \ \sum_{a : A} (a = a), $$
and $(a, p) \mapsto \mathrm{rec}_{S^1}(a, p)$ is homotopic to its inverse.

Both parts use function extensionality, from the axiom for $\mathcal{U}_j$.
:::

::: proof
Part 1. Let $\Psi(b, \ell) := \mathrm{ind}_{S^1}(b, \ell)$. We give two homotopies and then use part 2 of @lem:eqvt-biinv-inverse.

First, $\Phi(\Psi(b, \ell)) \equiv (b, \mathrm{apd}_{\Psi(b, \ell)}(\mathrm{loop}))$ by the rule $\Psi(b, \ell)(\mathrm{base}) \equiv b$. The two pairs have the same first component. So by @thm:pths-sigma-paths the path $\mathrm{pair}^=(\mathrm{refl}_b, \beta_{S^1}(b, \ell))$ connects $\Phi(\Psi(b, \ell))$ with $(b, \ell)$.

Second, let $s : \prod_{x : S^1} P(x)$ and put $g := \Psi(\Phi(s)) = \mathrm{ind}_{S^1}(s(\mathrm{base}), \mathrm{apd}_s(\mathrm{loop}))$. We prove $g(x) = s(x)$ for all $x$ by circle induction in the family $Q(x) := (g(x) = s(x))$ of $\mathcal{U}_j$. Over $\mathrm{base}$ we have $g(\mathrm{base}) \equiv s(\mathrm{base})$, and we take $\mathrm{refl}$. Over $\mathrm{loop}$ we need a path $\mathrm{transport}^Q(\mathrm{loop}, \mathrm{refl}) = \mathrm{refl}$. @lem:hits-transport-sections gives
$$ \mathrm{transport}^Q(\mathrm{loop}, \mathrm{refl}) = \mathrm{apd}_g(\mathrm{loop})^{-1} \bullet \mathrm{ap}_{T}(\mathrm{refl}) \bullet \mathrm{apd}_s(\mathrm{loop}), $$
and the right side is $\mathrm{apd}_g(\mathrm{loop})^{-1} \bullet \mathrm{apd}_s(\mathrm{loop})$ by a judgement, since $\mathrm{ap}$ of $\mathrm{refl}$ is $\mathrm{refl}$. The rule $\beta_{S^1}$ for $g$ is a path $\mathrm{apd}_g(\mathrm{loop}) = \mathrm{apd}_s(\mathrm{loop})$. With it the right side is equal to $\mathrm{apd}_s(\mathrm{loop})^{-1} \bullet \mathrm{apd}_s(\mathrm{loop})$, which is equal to $\mathrm{refl}$ by the inverse law. Circle induction gives $H : \prod_{x : S^1} (g(x) = s(x))$. Then @thm:uafe-funext turns $H$ into a path $g = s$. The axiom it uses is that of $\mathcal{U}_{\max(0, j)} = \mathcal{U}_j$.

So $\Psi$ is an inverse of $\Phi$ with two homotopies, and $\Phi$ is an equivalence.

Part 2. Take the constant family $P(x) := A$. For $q : a = a$ let $\zeta_a(q) := c_{\mathrm{loop}}(a) \bullet q$. This map has the inverse $r \mapsto c_{\mathrm{loop}}(a)^{-1} \bullet r$, with homotopies from the associativity and inverse laws. So $\zeta_a$ is an equivalence from $a = a$ to $a =^P_{\mathrm{loop}} a$, and by part 1 of @thm:eqvt-total the map $\mathrm{tot}(\zeta)$ on the Σ-types is an equivalence. For $f : S^1 \to A$ we have
$$ \mathrm{tot}(\zeta)(\varphi(f)) \equiv (f(\mathrm{base}), c_{\mathrm{loop}}(f(\mathrm{base})) \bullet \mathrm{ap}_f(\mathrm{loop})), $$
and the paths $\mathrm{pair}^=(\mathrm{refl}, \delta_f(\mathrm{loop}))$ give a homotopy $\Phi \sim \mathrm{tot}(\zeta) \circ \varphi$. By part 1 and @lem:eqvt-homotopic-equivalence the composite $\mathrm{tot}(\zeta) \circ \varphi$ is an equivalence. Then @prop:eqvt-two-of-three makes $\varphi$ an equivalence. Let $\psi$ be an inverse of $\varphi$. The path $\mathrm{pair}^=(\mathrm{refl}_a, \beta'_{S^1}(a, p))$ connects $\varphi(\mathrm{rec}_{S^1}(a, p))$ with $(a, p)$. Apply $\psi$ to it and use the homotopy $\psi \circ \varphi \sim \mathrm{id}$. This gives $\mathrm{rec}_{S^1}(a, p) = \psi(a, p)$.
:::

The first part is the form that later sections use. The second part says that the pair of a point and a loop determines a map out of the circle, and that two maps with equal pairs are equal.

## The loop is not refl

Nothing in the rules says that $\mathrm{loop}$ differs from $\mathrm{refl}_{\mathrm{base}}$. We prove it with a map into the universe.

::: proposition prop:hits-loop-nontrivial (The loop is not refl) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
There is a function $(\mathrm{loop} = \mathrm{refl}_{\mathrm{base}}) \to \mathbf{0}$. The proof uses the axiom for $\mathcal{U}_0$ and recursion from $S^1$ into the type $\mathcal{U}_0$ of $\mathcal{U}_1$.
:::

::: proof
Let $h : \mathrm{loop} = \mathrm{refl}_{\mathrm{base}}$. The universe $\mathcal{U}_0$ is a type of $\mathcal{U}_1$, with the point $\mathbf{2}$ and the loop $\mathrm{ua}(\mathrm{exch}) : \mathbf{2} = \mathbf{2}$ of @ex:uafe-exchange. Put $f := \mathrm{rec}_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch})) : S^1 \to \mathcal{U}_0$, by @lem:hits-circle-rec with $j := 1$. Apply the function $q \mapsto \mathrm{ap}_f(q)$ to $h$. This gives a path $\mathrm{ap}_f(\mathrm{loop}) = \mathrm{ap}_f(\mathrm{refl}_{\mathrm{base}})$, and $\mathrm{ap}_f(\mathrm{refl}_{\mathrm{base}}) \equiv \mathrm{refl}_{\mathbf{2}}$. Its inverse, followed by $\beta'_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch}))$, is a path $\mathrm{refl}_{\mathbf{2}} = \mathrm{ua}(\mathrm{exch})$. @prop:uafe-universe-not-set turns this path into an element of $\mathbf{0}$.
:::

The same steps with any type $A$, point $a$ and loop $p$ show more. If $\mathrm{loop} = \mathrm{refl}$, then $p = \mathrm{refl}_a$ for every loop $p$ in every type. Then any two paths $p, q : x = y$ are equal, because $p \bullet q^{-1}$ is a loop, and part 3 of @prop:pths-cancel with the inverse laws gives $p = q$. So every type would be a set in the sense of Chapter 5, and $\mathcal{U}_0$ is not one. Chapter 8 proves more: the type $\mathrm{base} = \mathrm{base}$ is equivalent to $\mathbb{Z}$, and $\mathrm{loop}$ corresponds to $1$.

::: example ex:hits-circle-swap (The circle acts on 2 by the swap)
Let $f := \mathrm{rec}_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch})) : S^1 \to \mathcal{U}_0$, as in the proof above. It is a family of types over the circle, with the fiber $f(\mathrm{base}) \equiv \mathbf{2}$. We compute transport along $\mathrm{loop}$ in this family. The family is the composite of $f$ with the family $X \mapsto X$ over $\mathcal{U}_0$. So for $x : \mathbf{2}$ there are paths
$$ \begin{aligned} \mathrm{transport}^{f}(\mathrm{loop}, x) &= \mathrm{transport}^{X \mapsto X}(\mathrm{ap}_f(\mathrm{loop}), x) \\ &= \mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{exch}), x). \end{aligned} $$
The first path is part 3 of @prop:pths-transport-laws. The second is $\mathrm{ap}$ of the function $q \mapsto \mathrm{transport}^{X \mapsto X}(q, x)$ on the path $\beta'_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch}))$. By @ex:uafe-exchange the result is $1_{\mathbf{2}}$ for $x \equiv 0_{\mathbf{2}}$ and $0_{\mathbf{2}}$ for $x \equiv 1_{\mathbf{2}}$. So a trip around the circle exchanges the two points of the fiber.

This gives a second proof of @prop:hits-loop-nontrivial. If $h : \mathrm{loop} = \mathrm{refl}$, then $\mathrm{ap}$ of $q \mapsto \mathrm{transport}^f(q, 0_{\mathbf{2}})$ on $h$ gives $\mathrm{transport}^f(\mathrm{loop}, 0_{\mathbf{2}}) = 0_{\mathbf{2}}$. With the paths above we get $1_{\mathbf{2}} = 0_{\mathbf{2}}$, against @prop:mltt-true-false. @sec:hits-flattening describes the total space of this family as a coequalizer.
:::

::: check chk:hits-circle

1. Write the type of $\beta_{S^1}(b, \ell)$ for the constant family $P(x) := \mathbf{2}$, $b := 0_{\mathbf{2}}$ and $\ell := c_{\mathrm{loop}}(0_{\mathbf{2}})$.
2. Let $f := \mathrm{rec}_{S^1}(\mathrm{base}, \mathrm{refl}_{\mathrm{base}})$. Use @thm:hits-circle-universal to give a path from $f$ to the constant function with value $\mathrm{base}$.
3. Why does the proof of @prop:hits-loop-nontrivial need a map into a universe, and not into $\mathbf{2}$?
:::
