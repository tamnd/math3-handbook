---
title: Joins, wedges and cofibers
---

Three more constructions of topology are pushouts. The join of two types joins each point of the first to each point of the second by a path. The wedge of two pointed types glues them at their base points. The cofiber of a map collapses its image to a point. For each we give the span and the maps out. Then we prove that the join with $\mathbf{2}$ is the suspension.

## Three pushouts

::: definition def:hits-join-wedge-cofiber (Join, wedge and cofiber) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $A, B : \mathcal{U}_i$.

1. The **join** $A * B$ is the pushout of $A \xleftarrow{\mathrm{pr}_1} A \times B \xrightarrow{\mathrm{pr}_2} B$. It has points $\mathrm{inl}(a)$ and $\mathrm{inr}(b)$, and a path $\mathrm{glue}(a, b) : \mathrm{inl}(a) = \mathrm{inr}(b)$ for each $a$ and $b$.
2. Let $(A, a_0)$ and $(B, b_0)$ be pointed. Their **wedge** $A \vee B$ is the pushout of $A \leftarrow \mathbf{1} \rightarrow B$, with the maps $\star \mapsto a_0$ and $\star \mapsto b_0$. It is pointed at $\mathrm{inl}(a_0)$, and $\mathrm{glue}(\star) : \mathrm{inl}(a_0) = \mathrm{inr}(b_0)$.
3. Let $f : A \to B$. The **cofiber** $C_f$ is the pushout of $\mathbf{1} \leftarrow A \xrightarrow{f} B$. It has the point $\mathrm{inl}(\star)$, the points $\mathrm{inr}(b)$ and a path $\mathrm{glue}(a) : \mathrm{inl}(\star) = \mathrm{inr}(f(a))$ for each $a$.
:::

All three are types of $\mathcal{U}_i$ by @def:hits-pushout. In the cofiber the point $\mathrm{inl}(\star)$ is the tip of a cone on $A$, and the cone is glued to $B$ along $f$. So $C_f$ is the mapping cone of topology.

::: proposition prop:hits-joins-maps (Maps out of joins, wedges and cofibers) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $Y : \mathcal{U}_j$. These maps are equivalences, and each uses function extensionality from the axiom for $\mathcal{U}_{\max(i, j)}$.

1. The map $t \mapsto (t \circ \mathrm{inl}, t \circ \mathrm{inr}, \lambda a.\, \lambda b.\, \mathrm{ap}_t(\mathrm{glue}(a, b)))$ from $A * B \to Y$ to
$$ \sum_{h : A \to Y} \ \sum_{k : B \to Y} \ \prod_{a : A} \prod_{b : B} \bigl( h(a) = k(b) \bigr). $$
2. The map $t \mapsto (t \circ \mathrm{inl}, t \circ \mathrm{inr}, \mathrm{ap}_t(\mathrm{glue}(\star)))$ from $A \vee B \to Y$ to
$$ \sum_{h : A \to Y} \ \sum_{k : B \to Y} \bigl( h(a_0) = k(b_0) \bigr). $$
3. The map $t \mapsto (t(\mathrm{inl}(\star)), t \circ \mathrm{inr}, \lambda a.\, \mathrm{ap}_t(\mathrm{glue}(a)))$ from $C_f \to Y$ to
$$ \sum_{y : Y} \ \sum_{k : B \to Y} \ \prod_{a : A} \bigl( y = k(f(a)) \bigr). $$
:::

::: proof
Each map is the map $\varphi$ of part 2 of @thm:hits-pushout-universal, followed by an equivalence of cocone types. In part 1 that equivalence is currying, $\prod_{z : A \times B} Q(z) \simeq \prod_{a : A} \prod_{b : B} Q((a, b))$, by @cor:uafe-universal-dependent. In part 2 it is the equivalence $\prod_{z : \mathbf{1}} Q(z) \simeq Q(\star)$ of the same corollary. In part 3 it is $h \mapsto h(\star)$ on the first component, with part 2 of @prop:uafe-universal and part 1 of @prop:eqvt-type-formers, as in the proof of @prop:hits-suspension-maps.
:::

Pointed maps out of a wedge are pairs of pointed maps (@exr:hits-wedge-maps), and the cofiber of $A \to \mathbf{1}$ is the suspension (@exr:hits-cofiber-unit).

::: example ex:hits-join-fin (The join of Fin 2 and Fin 3)
The join $\mathrm{Fin}(2) * \mathrm{Fin}(3)$ has the five points $\mathrm{inl}(0)$, $\mathrm{inl}(1)$, $\mathrm{inr}(0)$, $\mathrm{inr}(1)$ and $\mathrm{inr}(2)$. It has the six paths $\mathrm{glue}(i, j)$, one from $\mathrm{inl}(i)$ to $\mathrm{inr}(j)$ for each pair. @fig:hits-join draws these data as a graph with 5 vertices and 6 edges, the complete bipartite graph $K_{2, 3}$. The loop
$$ \mathrm{glue}(0, 0) \bullet \mathrm{glue}(1, 0)^{-1} \bullet \mathrm{glue}(1, 1) \bullet \mathrm{glue}(0, 1)^{-1} $$
at $\mathrm{inl}(0)$ goes once around a square of the graph. A graph with 5 vertices and 6 edges that is connected has $6 - 5 + 1 = 2$ independent cycles. This count is about the picture. It is not a theorem about the type. Chapter 8 develops the tools that compute the loops of such a type, and @exr:hits-join-graph counts the cycles for $\mathrm{Fin}(m) * \mathrm{Fin}(n)$ with the program of the chapter.
:::

::: figure fig:hits-join {fig=f11-hits-join width=0.8}
The join $\mathrm{Fin}(2) * \mathrm{Fin}(3)$ drawn as a graph. The two points $\mathrm{inl}(0)$ and $\mathrm{inl}(1)$ are on the left, and the three points $\mathrm{inr}(0)$, $\mathrm{inr}(1)$ and $\mathrm{inr}(2)$ on the right. Each of the six paths $\mathrm{glue}(i, j)$ is an edge from $\mathrm{inl}(i)$ to $\mathrm{inr}(j)$. The square through $\mathrm{inl}(0)$, $\mathrm{inr}(0)$, $\mathrm{inl}(1)$ and $\mathrm{inr}(1)$ is marked.
:::

## The join with 2

The join $\mathbf{2} * A$ has two points $\mathrm{inl}(0_{\mathbf{2}})$ and $\mathrm{inl}(1_{\mathbf{2}})$ on one side, and each point $\mathrm{inr}(a)$ is joined to both of them. A path through $\mathrm{inr}(a)$ goes from $\mathrm{inl}(0_{\mathbf{2}})$ to $\mathrm{inl}(1_{\mathbf{2}})$, as a meridian goes from $\mathrm{N}$ to $\mathrm{S}$.

::: proposition prop:hits-join-two (The join with 2 is the suspension) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $A : \mathcal{U}_i$. There is an equivalence $\alpha : \Sigma A \simeq \mathbf{2} * A$ with $\alpha(\mathrm{N}) \equiv \mathrm{inl}(0_{\mathbf{2}})$, $\alpha(\mathrm{S}) \equiv \mathrm{inl}(1_{\mathbf{2}})$ and paths
$$ \mathrm{ap}_\alpha(\mathrm{merid}(a)) = \mathrm{glue}(0_{\mathbf{2}}, a) \bullet \mathrm{glue}(1_{\mathbf{2}}, a)^{-1}. $$
The proof uses no axiom.
:::

::: proof
Let $\alpha$ be given by recursion on $\Sigma A$, with $\mathrm{N} \mapsto \mathrm{inl}(0_{\mathbf{2}})$, $\mathrm{S} \mapsto \mathrm{inl}(1_{\mathbf{2}})$ and the paths of the statement. The paths $\beta'_{\sqcup}$ give the equations on $\mathrm{merid}(a)$. Let $\beta$ be given by recursion on $\mathbf{2} * A$. It sends $\mathrm{inl}(t)$ to $\mathrm{N}$ for $t \equiv 0_{\mathbf{2}}$ and to $\mathrm{S}$ for $t \equiv 1_{\mathbf{2}}$, by induction on $t$. It sends $\mathrm{inr}(a)$ to $\mathrm{N}$. On $\mathrm{glue}(t, a)$ it takes the path $G(0_{\mathbf{2}}, a) := \mathrm{refl}_{\mathrm{N}}$ or $G(1_{\mathbf{2}}, a) := \mathrm{merid}(a)^{-1}$, by induction on $t$. We give two homotopies. Each uses the form of induction for homotopies after @prop:hits-cocone-paths in @sec:hits-pushouts.

First, $\beta(\alpha(x)) = x$ for $x : \Sigma A$. On $\mathrm{N}$ and on $\mathrm{S}$ both sides agree by a judgement, and we take $\mathrm{refl}$. On $\mathrm{merid}(a)$ we need a path $\mathrm{ap}_{\beta \circ \alpha}(\mathrm{merid}(a)) \bullet \mathrm{refl} = \mathrm{refl} \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{merid}(a))$. By parts 1 to 3 of @prop:pths-ap-laws and the paths $\beta'_{\sqcup}$ for $\alpha$ and $\beta$,
$$ \mathrm{ap}_{\beta \circ \alpha}(\mathrm{merid}(a)) = \mathrm{refl} \bullet (\mathrm{merid}(a)^{-1})^{-1}, $$
and $\mathrm{lu}$ with the law $(q^{-1})^{-1} = q$ makes it $\mathrm{merid}(a)$. Part 4 of @prop:pths-ap-laws and $\mathrm{lu}$ make the right side $\mathrm{merid}(a)$ too.

Second, $\alpha(\beta(y)) = y$ for $y : \mathbf{2} * A$. On $\mathrm{inl}(t)$ we use induction on $t$: in both cases the two sides agree by a judgement, and the path $H(t)$ is $\mathrm{refl}$. On $\mathrm{inr}(a)$ the left side is $\alpha(\mathrm{N}) \equiv \mathrm{inl}(0_{\mathbf{2}})$, and we take $K(a) := \mathrm{glue}(0_{\mathbf{2}}, a)$. On $\mathrm{glue}(t, a)$ we need a path
$$ \mathrm{ap}_{\alpha \circ \beta}(\mathrm{glue}(t, a)) \bullet \mathrm{glue}(0_{\mathbf{2}}, a) = H(t) \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{glue}(t, a)), $$
and we use induction on $t$. For $t \equiv 0_{\mathbf{2}}$ the first factor is equal to $\mathrm{ap}_\alpha(\mathrm{refl}) \equiv \mathrm{refl}$, and both sides are equal to $\mathrm{glue}(0_{\mathbf{2}}, a)$ by $\mathrm{lu}$ and part 4 of @prop:pths-ap-laws. For $t \equiv 1_{\mathbf{2}}$ the first factor is equal to $\mathrm{ap}_\alpha(\mathrm{merid}(a))^{-1}$, which is equal to $\mathrm{glue}(1_{\mathbf{2}}, a) \bullet \mathrm{glue}(0_{\mathbf{2}}, a)^{-1}$ by @exr:pths-inverse-concat. So the left side is equal to $\mathrm{glue}(1_{\mathbf{2}}, a)$ by the associativity and inverse laws, and so is the right side.

Part 2 of @lem:eqvt-biinv-inverse ends the proof.
:::

The proof follows the pattern of @thm:hits-circle-suspension. One point goes to a pole by $\mathrm{refl}$, and the other path carries the meridian. With @thm:hits-circle-suspension we get $S^1 \simeq \Sigma \mathbf{2} \simeq \mathbf{2} * \mathbf{2}$: the circle is also the join of two copies of $\mathbf{2}$, a square with four vertices and four edges.

::: check chk:hits-joins

1. List the points and paths of $\mathbf{2} * \mathbf{2}$, and draw them as a graph.
2. Write the cocone type of the wedge $A \vee B$ before the use of @cor:uafe-universal-dependent.
3. What are the points and paths of the cofiber of $\mathrm{id}_A$? Guess whether it is contractible.
:::
