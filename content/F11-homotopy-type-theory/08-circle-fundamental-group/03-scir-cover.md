---
title: The universal cover
---

The spiral stair of @sec:scir-opening becomes a family of types over the circle. Its fiber over $\mathrm{base}$ is $\mathbb{Z}$, and transport along $\mathrm{loop}$ is the successor. By the flattening lemma of Chapter 6 its total space is a coequalizer. We show that this coequalizer is contractible: the stair, seen as a type, is a line. First we need the rules of a coequalizer in a form that computes on points.

## Rules for coequalizers

Let $f, g : E \to V$ be maps in $\mathcal{U}_i$, and let $\iota$ and $\kappa$ be as in @def:hits-coequalizer. So $\mathrm{coeq}(f, g)$ is the pushout of $V \xleftarrow{[f, g]} E + E \xrightarrow{\nabla} E$, and $\kappa(e) \equiv \mathrm{glue}(\mathrm{inl}(e)) \bullet \mathrm{glue}(\mathrm{inr}(e))^{-1}$.

::: lemma lem:scir-coeq-rules (Recursion and induction for a coequalizer) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $Q := \mathrm{coeq}(f, g)$.

1. Let $Y : \mathcal{U}_j$, $h : V \to Y$ and $w : \prod_{e : E} h(f(e)) = h(g(e))$. There is $t : Q \to Y$ with $t(\iota(v)) \equiv h(v)$ and a path $\mathrm{ap}_t(\kappa(e)) = w(e)$ for each $e$.
2. Let $P : Q \to \mathcal{U}_j$, $h : \prod_{v : V} P(\iota(v))$ and $d : \prod_{e : E} h(f(e)) =^P_{\kappa(e)} h(g(e))$. There is $s : \prod_{x : Q} P(x)$ with $s(\iota(v)) \equiv h(v)$.
:::

::: proof
Part 2. Put $k(e) := \mathrm{transport}^P(\mathrm{glue}(\mathrm{inl}(e)), h(f(e)))$, an element of $P(\mathrm{inr}(e))$. We give the paths over the two kinds of glue for @def:hits-pushout. Over $\mathrm{glue}(\mathrm{inl}(e))$ we need $\mathrm{transport}^P(\mathrm{glue}(\mathrm{inl}(e)), h(f(e))) = k(e)$, and $\mathrm{refl}$ is such a path. Over $\mathrm{glue}(\mathrm{inr}(e))$ we need a path
$$ \mathrm{transport}^P(\mathrm{glue}(\mathrm{inr}(e)), h(g(e))) = \mathrm{transport}^P(\mathrm{glue}(\mathrm{inl}(e)), h(f(e))) . $$
Write $a := \mathrm{glue}(\mathrm{inl}(e))$ and $b := \mathrm{glue}(\mathrm{inr}(e))$. Apply $\mathrm{transport}^P(b, -)$ to $d(e)^{-1}$. This gives a path from the left side to $\mathrm{transport}^P(b, \mathrm{transport}^P(a \bullet b^{-1}, h(f(e))))$. By part 1 of @prop:pths-transport-laws this is $\mathrm{transport}^P((a \bullet b^{-1}) \bullet b, h(f(e)))$. The groupoid laws give $(a \bullet b^{-1}) \bullet b = a$, and $\mathrm{ap}$ of $r \mapsto \mathrm{transport}^P(r, h(f(e)))$ on this path ends at the right side. Pushout induction with $h$ on $\mathrm{inl}$, $k$ on $\mathrm{inr}$ and these two paths gives $s$, and $s(\mathrm{inl}(v)) \equiv h(v)$.

Part 1. Pushout recursion with $h$ on $\mathrm{inl}$, with $e \mapsto h(f(e))$ on $\mathrm{inr}$, with $\mathrm{refl}$ on $\mathrm{glue}(\mathrm{inl}(e))$ and with $w(e)^{-1}$ on $\mathrm{glue}(\mathrm{inr}(e))$ gives $t$, and $t(\iota(v)) \equiv h(v)$. Part 1 of @prop:pths-ap-laws, part 2 of the same proposition and the computation paths on glue give
$$ \mathrm{ap}_t(\kappa(e)) = \mathrm{ap}_t(a) \bullet \mathrm{ap}_t(b)^{-1} = \mathrm{refl} \bullet (w(e)^{-1})^{-1} = w(e) . $$
:::

## The cover

By @ex:eqvt-successor, $\mathrm{succ}$ is an equivalence $\mathbb{Z} \simeq \mathbb{Z}$. We use the family $P_{(X, e)}$ of @sec:hits-flattening with $X := \mathbb{Z}$ and $e := \mathrm{succ}$.

::: definition def:scir-cover (The universal cover) {lean="none: Lean has no higher inductive types and no univalence, so this family has no counterpart there"}
The **universal cover of the circle type** is the family
$$ \mathrm{code} := P_{(\mathbb{Z}, \mathrm{succ})} \equiv \mathrm{rec}_{S^1}(\mathbb{Z}, \mathrm{ua}(\mathrm{succ})) : S^1 \to \mathcal{U}_0 . $$
Its fiber over $\mathrm{base}$ is $\mathrm{code}(\mathrm{base}) \equiv \mathbb{Z}$.
:::

Transport along $\mathrm{loop}$ is the successor, up to a path. As in @ex:hits-circle-swap, for $z : \mathbb{Z}$ there are paths
$$ \begin{aligned} \mathrm{transport}^{\mathrm{code}}(\mathrm{loop}, z) &= \mathrm{transport}^{X \mapsto X}(\mathrm{ap}_{\mathrm{code}}(\mathrm{loop}), z) \\ &= \mathrm{transport}^{X \mapsto X}(\mathrm{ua}(\mathrm{succ}), z) = \mathrm{succ}(z) . \end{aligned} $$
They come from part 3 of @prop:pths-transport-laws, from $\beta'_{S^1}(\mathbb{Z}, \mathrm{ua}(\mathrm{succ}))$ and from @lem:uafe-transport-ua. Let $\tau(z)$ be their concatenation. For the inverse loop there is a path $\tau'(z)$:
$$ \begin{aligned} & \mathrm{transport}^{\mathrm{code}}(\mathrm{loop}^{-1}, z) \\ &\quad = \mathrm{transport}^{\mathrm{code}}\bigl(\mathrm{loop}^{-1}, \mathrm{transport}^{\mathrm{code}}(\mathrm{loop}, \mathrm{pred}(z))\bigr) = \mathrm{pred}(z) . \end{aligned} $$ {#eq:scir-tau}
The first step applies $\mathrm{transport}^{\mathrm{code}}(\mathrm{loop}^{-1}, -)$ to the path $z = \mathrm{succ}(\mathrm{pred}(z))$ of @prop:mltt-int-successor and to $\tau(\mathrm{pred}(z))^{-1}$. The second step is part 2 of @prop:pths-transport-laws.

The name comes from topology. In Volume G5 the universal cover of the circle is the map $\mathbb{R} \to S^1$ that wraps the line around the circle. Its fiber over a point is a copy of $\mathbb{Z}$. Moving once around the circle shifts the fiber by one. In type theory the cover is a family, not a map, and the total space plays the part of $\mathbb{R}$.

::: proposition prop:scir-cover-contractible (The total space is contractible) {lean="none: Lean has no higher inductive types and no univalence, so this family has no counterpart there"}
The type $\sum_{x : S^1} \mathrm{code}(x)$ is contractible. The proof uses the univalence axiom for $\mathcal{U}_0$ and function extensionality.
:::

::: proof
By @cor:hits-flattening-circle the total space is equivalent to $L := \mathrm{coeq}(\mathrm{id}_{\mathbb{Z}}, \mathrm{succ})$. A type equivalent to a contractible type is contractible by part 2 of @thm:ntyp-closure. So we show that $L$ is contractible, with the center $\iota(\mathrm{zero})$. Here $\kappa(z) : \iota(z) = \iota(\mathrm{succ}(z))$.

Step 1. We define paths $c(z) : \iota(\mathrm{zero}) = \iota(z)$ by the eliminator of $\mathbb{Z}$, with recursion on $\mathbb{N}$ inside:
$$ \begin{aligned} c(\mathrm{zero}) &:= \mathrm{refl}, & c(\mathrm{pos}(0)) &:= \kappa(\mathrm{zero}), & c(\mathrm{pos}(n+1)) &:= c(\mathrm{pos}(n)) \bullet \kappa(\mathrm{pos}(n)), \\ & & c(\mathrm{neg}(0)) &:= \kappa(\mathrm{neg}(0))^{-1}, & c(\mathrm{neg}(n+1)) &:= c(\mathrm{neg}(n)) \bullet \kappa(\mathrm{neg}(n+1))^{-1} . \end{aligned} $$
The types fit by @eq:mltt-int-succ. For example $\kappa(\mathrm{neg}(n+1))$ goes from $\iota(\mathrm{neg}(n+1))$ to $\iota(\mathrm{succ}(\mathrm{neg}(n+1))) \equiv \iota(\mathrm{neg}(n))$, so its inverse continues $c(\mathrm{neg}(n))$.

Step 2. We show $c(\mathrm{succ}(z)) = c(z) \bullet \kappa(z)$ for each $z$, by four cases.

- $z \equiv \mathrm{zero}$: the left side is $\kappa(\mathrm{zero})$, and the right side is $\mathrm{refl} \bullet \kappa(\mathrm{zero}) = \kappa(\mathrm{zero})$.
- $z \equiv \mathrm{pos}(n)$: both sides are $c(\mathrm{pos}(n)) \bullet \kappa(\mathrm{pos}(n))$ by computation.
- $z \equiv \mathrm{neg}(0)$: the left side is $c(\mathrm{zero}) \equiv \mathrm{refl}$, and the right side is $\kappa(\mathrm{neg}(0))^{-1} \bullet \kappa(\mathrm{neg}(0)) = \mathrm{refl}$.
- $z \equiv \mathrm{neg}(n+1)$: the left side is $c(\mathrm{neg}(n))$, and the right side is $(c(\mathrm{neg}(n)) \bullet \kappa(\mathrm{neg}(n+1))^{-1}) \bullet \kappa(\mathrm{neg}(n+1))$, which is $c(\mathrm{neg}(n))$ by the groupoid laws.

Step 3. Let $P(x) := (\iota(\mathrm{zero}) = x)$ for $x : L$. Part 2 of @thm:pths-transport-paths gives $\mathrm{transport}^P(\kappa(z), c(z)) \equiv c(z) \bullet \kappa(z)$. So the inverse of the path of step 2 is a path $c(z) =^P_{\kappa(z)} c(\mathrm{succ}(z))$. Part 2 of @lem:scir-coeq-rules with $h := c$ gives $s : \prod_{x : L} \iota(\mathrm{zero}) = x$. The pair $(\iota(\mathrm{zero}), s)$ is an element of $\mathrm{isContr}(L)$.
:::

The type $L$ is the integers with a path from each $z$ to $z + 1$. It is a line, like $\mathbb{R}$ with the integers marked on it, and the book calls it the homotopical reals [@hottbook2013, Section 8.1.5]. This proof is the type-theoretic form of the classical proof that lifts loops to $\mathbb{R}$.

::: example ex:scir-double (A cover that goes around twice)
Let $f := \mathrm{rec}_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch}))$ be the family of @ex:hits-circle-swap. Transport along $\mathrm{loop}$ swaps the two points of the fiber. By @cor:hits-flattening-circle its total space is $\mathrm{coeq}(\mathrm{id}_{\mathbf{2}}, \mathrm{exch})$. This type has two points $\iota(0_{\mathbf{2}})$ and $\iota(1_{\mathbf{2}})$, a path $\kappa(0_{\mathbf{2}})$ from the first to the second, and a path $\kappa(1_{\mathbf{2}})$ back. Two points with two paths between them make a circle, as the two sticks of Chapter 6 make a ring. @exr:scir-double-circle proves that the total space is equivalent to $S^1$.

The first projection goes once around $S^1$ along each of the two paths. So the loop $\kappa(0_{\mathbf{2}}) \bullet \kappa(1_{\mathbf{2}})$ of the total space maps to a loop that goes twice around. @fig:scir-double shows the picture. It is the double cover $z \mapsto z^2$ of the unit circle in $\mathbb{C}$. Unlike $\mathrm{code}$, this cover is not contractible, since it is a circle.
:::

::: figure fig:scir-double {fig=f11-scir-double width=0.8}
The total space of the family with fiber $\mathbf{2}$ and the swap. Above the circle are two points over $\mathrm{base}$. Over one trip around the circle, a path goes from $0$ to $1$. Over a second trip, a path goes from $1$ back to $0$. Together they form one circle that goes twice around the circle below.
:::

::: check chk:scir-cover

1. What is $\mathrm{code}(\mathrm{base})$, and is this a judgement or a path?
2. Give the path $c(\mathrm{pos}(2))$ of step 1 as a concatenation of paths $\kappa(z)$.
3. Why does the total space of the swap family in @ex:scir-double fail to be contractible, while the total space of $\mathrm{code}$ is contractible?
:::
