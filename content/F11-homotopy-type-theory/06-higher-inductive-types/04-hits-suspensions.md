---
title: Suspensions and spheres
---

The suspension of a type has two poles and one meridian from the north pole to the south pole for each point of the type. It is the pushout of two copies of $\mathbf{1}$ along the type. Repeated suspension of $\mathbf{2}$ gives the spheres. This section proves that the suspension of $\mathbf{2}$ is the circle, and that pointed maps out of a suspension are pointed maps into a loop space.

## The suspension

::: definition def:hits-suspension (The suspension) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $A : \mathcal{U}_i$. The **suspension** of $A$ is the pushout $\Sigma A := \mathbf{1} \sqcup^A \mathbf{1}$ of the span $\mathbf{1} \leftarrow A \rightarrow \mathbf{1}$, a type of $\mathcal{U}_i$. Its poles are $\mathrm{N} := \mathrm{inl}(\star)$ and $\mathrm{S} := \mathrm{inr}(\star)$, and its meridians are the paths $\mathrm{merid}(a) := \mathrm{glue}(a) : \mathrm{N} = \mathrm{S}$. We point $\Sigma A$ at $\mathrm{N}$.
:::

The sign $\Sigma$ now has two uses. The suspension $\Sigma A$ has no variable after the sign. A type of pairs always has its variable, as in $\Sigma(x : A)\, B(x)$ or $\sum_{x : A} B(x)$. In a formula with both signs we put brackets around the type of pairs. @fig:hits-suspension draws a suspension.

::: figure fig:hits-suspension {fig=f11-hits-suspension width=0.7}
The suspension of a type $A$ with three marked points $a_1$, $a_2$ and $a_3$. The north pole $\mathrm{N}$ is at the top and the south pole $\mathrm{S}$ at the bottom. Each point $a_k$ gives a meridian $\mathrm{merid}(a_k)$ from $\mathrm{N}$ to $\mathrm{S}$. The two meridians $\mathrm{merid}(a_1)$ and $\mathrm{merid}(a_2)$ form the loop $\mathrm{merid}(a_1) \bullet \mathrm{merid}(a_2)^{-1}$ at $\mathrm{N}$.
:::

::: proposition prop:hits-suspension-maps (Maps out of a suspension) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $A : \mathcal{U}_i$, $P : \Sigma A \to \mathcal{U}_j$ and $Y : \mathcal{U}_j$.

1. The map $s \mapsto (s(\mathrm{N}), s(\mathrm{S}), \lambda a.\, \mathrm{apd}_s(\mathrm{merid}(a)))$ is an equivalence
$$ \prod_{x : \Sigma A} P(x) \ \simeq \ \sum_{n : P(\mathrm{N})} \sum_{s : P(\mathrm{S})} \prod_{a : A} \bigl( n =^P_{\mathrm{merid}(a)} s \bigr). $$
2. The map $t \mapsto (t(\mathrm{N}), t(\mathrm{S}), \lambda a.\, \mathrm{ap}_t(\mathrm{merid}(a)))$ is an equivalence
$$ (\Sigma A \to Y) \ \simeq \ \sum_{n : Y} \sum_{s : Y} \bigl( A \to (n = s) \bigr). $$

Both use function extensionality, from the axiom for $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
Part 2. By part 2 of @thm:hits-pushout-universal the map $t \mapsto (t \circ \mathrm{inl}, t \circ \mathrm{inr}, \lambda a.\, \mathrm{ap}_t(\mathrm{merid}(a)))$ is an equivalence onto $\mathrm{cocone}(Y)$. The maps $\mathbf{1} \to Y$ are points of $Y$ by part 2 of @prop:uafe-universal, through $h \mapsto h(\star)$. The family of the third component depends on $h$ and $k$ only through $h(\star)$ and $k(\star)$, since $A \to \mathbf{1}$ is constant. So part 1 of @prop:eqvt-type-formers, used for $h$ and then for $k$ with the half adjoint data of @thm:eqvt-adjointify, turns $\mathrm{cocone}(Y)$ into the type on the right. The composite is the map of the statement.

Part 1 is the same with part 1 of @thm:hits-pushout-universal, and @cor:uafe-universal-dependent for sections over $\mathbf{1}$.
:::

::: example ex:hits-suspension-small (Suspensions of 0 and 1)
For $A := \mathbf{0}$ the suspension has two poles and no meridian. A map out of $\Sigma \mathbf{0}$ is a pair of points, since $\mathbf{0} \to (n = s)$ is contractible. So $\Sigma \mathbf{0}$ has the maps out of $\mathbf{2}$, and @exr:hits-suspension-small proves $\Sigma \mathbf{0} \simeq \mathbf{2}$. For $A := \mathbf{1}$ there is one meridian, and a map out is a path $n = s$ with its two ends. @exr:hits-suspension-small proves that $\Sigma \mathbf{1}$ is contractible.
:::

## The circle is a suspension

::: theorem thm:hits-circle-suspension (The circle is the suspension of 2) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
There is an equivalence $\varphi : S^1 \simeq \Sigma \mathbf{2}$ with $\varphi(\mathrm{base}) \equiv \mathrm{N}$ and a path $\mathrm{ap}_\varphi(\mathrm{loop}) = \mathrm{merid}(0_{\mathbf{2}}) \bullet \mathrm{merid}(1_{\mathbf{2}})^{-1}$. The proof uses no axiom.
:::

::: proof
Let $\varphi := \mathrm{rec}_{S^1}(\mathrm{N}, \mathrm{merid}(0_{\mathbf{2}}) \bullet \mathrm{merid}(1_{\mathbf{2}})^{-1})$, by @lem:hits-circle-rec. It sends $\mathrm{base}$ to $\mathrm{N}$, and it sends $\mathrm{loop}$ to the loop $\mathrm{merid}(0_{\mathbf{2}}) \bullet \mathrm{merid}(1_{\mathbf{2}})^{-1}$ up to the path $\beta'_{S^1}$. Let $\psi : \Sigma \mathbf{2} \to S^1$ be given by recursion on the pushout, with $\mathrm{N} \mapsto \mathrm{base}$, $\mathrm{S} \mapsto \mathrm{base}$ and the paths $m(0_{\mathbf{2}}) := \mathrm{loop}$ and $m(1_{\mathbf{2}}) := \mathrm{refl}_{\mathrm{base}}$. So $\mathrm{ap}_\psi(\mathrm{merid}(t)) = m(t)$ by the path $\beta'_{\sqcup}(t)$. We give two homotopies.

First, $\psi(\varphi(x)) = x$, by circle induction in the family $x \mapsto \psi(\varphi(x)) = x$. Over $\mathrm{base}$ both sides are $\mathrm{base}$, and we take $\mathrm{refl}$. Over $\mathrm{loop}$ we need $\mathrm{transport}(\mathrm{loop}, \mathrm{refl}) = \mathrm{refl}$. By part 1 of @thm:pths-transport-paths the left side is equal to $\mathrm{ap}_{\psi \circ \varphi}(\mathrm{loop})^{-1} \bullet \mathrm{ap}_{\mathrm{id}}(\mathrm{loop})$. By parts 3, 1 and 2 of @prop:pths-ap-laws, $\beta'_{S^1}$ and $\beta'_{\sqcup}$ there are paths
$$ \mathrm{ap}_{\psi \circ \varphi}(\mathrm{loop}) = \mathrm{ap}_\psi(\mathrm{merid}(0_{\mathbf{2}}) \bullet \mathrm{merid}(1_{\mathbf{2}})^{-1}) = \mathrm{loop} \bullet \mathrm{refl}^{-1} \equiv \mathrm{loop}. $$
With part 4 of @prop:pths-ap-laws the left side becomes $\mathrm{loop}^{-1} \bullet \mathrm{loop}$, which is equal to $\mathrm{refl}$.

Second, $\varphi(\psi(y)) = y$, by induction on $\Sigma \mathbf{2}$ in the family $y \mapsto \varphi(\psi(y)) = y$. Over $\mathrm{N}$ we take $\mathrm{refl}_{\mathrm{N}}$. Over $\mathrm{S}$ we have $\varphi(\psi(\mathrm{S})) \equiv \mathrm{N}$, and we take $\mathrm{merid}(1_{\mathbf{2}}) : \mathrm{N} = \mathrm{S}$. Over $\mathrm{merid}(t)$ we need, by part 1 of @thm:pths-transport-paths and part 4 of @prop:pths-ap-laws, a path
$$ \mathrm{ap}_{\varphi \circ \psi}(\mathrm{merid}(t))^{-1} \bullet \mathrm{merid}(t) = \mathrm{merid}(1_{\mathbf{2}}). $$
We use induction on $t : \mathbf{2}$. For $t \equiv 0_{\mathbf{2}}$, part 3 of @prop:pths-ap-laws, $\beta'_{\sqcup}$ and $\beta'_{S^1}$ give $\mathrm{ap}_{\varphi \circ \psi}(\mathrm{merid}(0_{\mathbf{2}})) = \mathrm{ap}_\varphi(\mathrm{loop}) = \mathrm{merid}(0_{\mathbf{2}}) \bullet \mathrm{merid}(1_{\mathbf{2}})^{-1}$. Its inverse is $\mathrm{merid}(1_{\mathbf{2}}) \bullet \mathrm{merid}(0_{\mathbf{2}})^{-1}$, by @exr:pths-inverse-concat and the law $(q^{-1})^{-1} = q$. Then the left side is $\mathrm{merid}(1_{\mathbf{2}}) \bullet \mathrm{merid}(0_{\mathbf{2}})^{-1} \bullet \mathrm{merid}(0_{\mathbf{2}})$, which is equal to $\mathrm{merid}(1_{\mathbf{2}})$ by the associativity and inverse laws. For $t \equiv 1_{\mathbf{2}}$ we get $\mathrm{ap}_{\varphi \circ \psi}(\mathrm{merid}(1_{\mathbf{2}})) = \mathrm{ap}_\varphi(\mathrm{refl}) \equiv \mathrm{refl}$, so the left side is $\mathrm{refl} \bullet \mathrm{merid}(1_{\mathbf{2}})$, equal to $\mathrm{merid}(1_{\mathbf{2}})$ by $\mathrm{lu}$.

So $\psi$ is an inverse of $\varphi$ with two homotopies, and part 2 of @lem:eqvt-biinv-inverse ends the proof. No step uses function extensionality, since the homotopies are families of paths and not paths of functions.
:::

@ex:hits-two-poles found two points and two paths in $\Sigma \mathbf{2}$. The theorem says that they make one loop, the image of $\mathrm{loop}$.

## Spheres

::: definition def:hits-spheres (Spheres) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
The **sphere type** $S^n$, for $n \ge 0$, is a pointed type of $\mathcal{U}_0$ given by recursion on $n$:

1. $S^0 := \mathbf{2}$, pointed at $0_{\mathbf{2}}$;
2. $S^1$ is the circle of @def:hits-circle, pointed at $\mathrm{base}$;
3. $S^{n+1} := \Sigma S^n$ for $n \ge 1$, pointed at $\mathrm{N}$.
:::

A uniform rule $S^{n+1} := \Sigma S^n$ for all $n$ would make $S^1$ the type $\Sigma \mathbf{2}$, and the name $S^1$ would have two meanings. We keep $S^1$ for the circle, and @thm:hits-circle-suspension gives $S^1 \simeq \Sigma S^0$ as a pointed equivalence, since $\varphi(\mathrm{base}) \equiv \mathrm{N}$. So the rule $S^{n+1} \simeq \Sigma S^n$ holds for all $n \ge 0$, by a judgement for $n \ge 1$ and by the theorem for $n = 0$. In all later statements $S^1$ is the circle. @fig:hits-sphere-tower draws $S^0$, $S^1$ and $S^2$.

## Maps into a loop space

A pointed map $\Sigma A \to B$ sends both poles to points of $B$ and each meridian to a path between them. If we move both poles to the base point $b_0$, each meridian becomes a loop at $b_0$. The next theorem makes this precise. For a pointed type $(A, a_0)$ let
$$ \sigma(a) := \mathrm{merid}(a) \bullet \mathrm{merid}(a_0)^{-1} : \mathrm{N} = \mathrm{N}. $$
We write $X \to_\bullet Y$ for the type of pointed maps of @def:pths-pointed.

::: theorem thm:hits-suspension-loops (Suspension and loops) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Let $(A, a_0)$ be a pointed type of $\mathcal{U}_i$ and $(B, b_0)$ a pointed type of $\mathcal{U}_j$.

1. The map $\Psi(g, g_0) := (\mathrm{rec}_{\sqcup}(b_0, b_0, g), \mathrm{refl}_{b_0})$ is an equivalence
$$ \bigl( A \to_\bullet \Omega(B, b_0) \bigr) \ \simeq \ \bigl( \Sigma A \to_\bullet (B, b_0) \bigr). $$
The first component of its inverse sends $(f, f_0)$ to a function equal to $\Omega(f) \circ \sigma$, that is, to $a \mapsto f_0^{-1} \bullet \mathrm{ap}_f(\sigma(a)) \bullet f_0$.
2. For each $n \ge 0$ there is an equivalence $(S^n \to_\bullet (B, b_0)) \simeq \Omega^n(B, b_0)$ between the type of pointed maps and the underlying type of $\Omega^n(B, b_0)$.

Both parts use function extensionality, from the axiom for $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
Part 1. We compare $\Psi$ with a chain of equivalences, read from the left side of the statement to the right side.

Step 1. The left side is $\sum_{g : A \to (b_0 = b_0)} (g(a_0) = \mathrm{refl}_{b_0})$. The type $\sum_{s : B} (b_0 = s)$ is a singleton, contractible with the center $(b_0, \mathrm{refl})$ by @prop:eqvt-singleton. For $(s, q)$ in it let $R(s, q) := \sum_{g : A \to (b_0 = s)} (g(a_0) = q)$. Then $R(b_0, \mathrm{refl})$ is the left side, and part 1 of @lem:hits-contract-base gives an equivalence $(g, g_0) \mapsto ((b_0, \mathrm{refl}), (g, g_0))$ onto $\sum_{(s, q)} R(s, q)$.

Step 2. Reorder this type to $\sum_{s : B} \sum_{g : A \to (b_0 = s)} \sum_{q : b_0 = s} (g(a_0) = q)$. For each $s$ and $g$ the last two components form a singleton. The first projection of a Σ-type with contractible fibers is an equivalence, by @prop:eqvt-fibre-projection and part 2 of @thm:eqvt-contractible-fibres. So we get the equivalence $(s, g, q, r) \mapsto (s, g)$ onto $\sum_{s : B} (A \to (b_0 = s))$.

Step 3. The type $\sum_{n : B} (n = b_0)$ is contractible with the center $(b_0, \mathrm{refl})$. Indeed, path inversion is an equivalence $(n = b_0) \simeq (b_0 = n)$ for each $n$, so by @thm:eqvt-total this type is equivalent to a singleton. As in step 1, inserting the center is an equivalence $(s, g) \mapsto ((b_0, \mathrm{refl}), (s, g))$ onto $\sum_{(n, p)} \sum_{s : B} (A \to (n = s))$.

Step 4. Reorder to $T := \sum_{n} \sum_{s} \sum_{m : A \to (n = s)} (n = b_0)$. The map $E(f, f_0) := (f(\mathrm{N}), f(\mathrm{S}), \lambda a.\, \mathrm{ap}_f(\mathrm{merid}(a)), f_0)$ from the right side $\sum_{f : \Sigma A \to B} (f(\mathrm{N}) = b_0)$ to $T$ is an equivalence, by part 2 of @prop:hits-suspension-maps and part 1 of @prop:eqvt-type-formers.

Follow $(g, g_0)$ through steps 1 to 3 and the reordering: $((b_0, \mathrm{refl}), (g, g_0))$, then $(b_0, g)$, then $((b_0, \mathrm{refl}), (b_0, g))$, and last $(b_0, b_0, g, \mathrm{refl})$ in $T$. On the other side, $E(\Psi(g, g_0)) \equiv (b_0, b_0, \lambda a.\, \mathrm{ap}_{\mathrm{rec}_{\sqcup}(b_0, b_0, g)}(\mathrm{merid}(a)), \mathrm{refl})$, and the paths $\beta'_{\sqcup}(a)$ with function extensionality connect it with $(b_0, b_0, g, \mathrm{refl})$. So $E \circ \Psi$ is homotopic to a composite of equivalences, and it is an equivalence by @lem:eqvt-homotopic-equivalence. Since $E$ is an equivalence, @prop:eqvt-two-of-three makes $\Psi$ an equivalence.

Now the formula. Let $F(f, f_0) := \lambda a.\, f_0^{-1} \bullet \mathrm{ap}_f(\sigma(a)) \bullet f_0$. For $(f, f_0) := \Psi(g, g_0)$ we have $f_0 \equiv \mathrm{refl}$, so $F(f, f_0)(a) \equiv \mathrm{refl} \bullet \mathrm{ap}_f(\sigma(a))$. With $\mathrm{lu}$, parts 1 and 2 of @prop:pths-ap-laws and the paths $\beta'_{\sqcup}$, this is equal to $g(a) \bullet g(a_0)^{-1}$. With $g_0 : g(a_0) = \mathrm{refl}$ it is equal to $g(a) \bullet \mathrm{refl}^{-1} \equiv g(a)$. So $F(\Psi(g, g_0)) = g$ by function extensionality. Let $\Psi'$ be an inverse of $\Psi$. Then $F(f, f_0) = F(\Psi(\Psi'(f, f_0)))$ by the homotopy $\Psi \circ \Psi' \sim \mathrm{id}$, and this is equal to the first component of $\Psi'(f, f_0)$.

Part 2. We use induction on $n$, for all pointed types $(B, b_0)$ at once. For $n = 0$, a pointed map $S^0 \to_\bullet (B, b_0)$ is a map $f : \mathbf{2} \to B$ with $f(0_{\mathbf{2}}) = b_0$. A map $f$ out of $\mathbf{2}$ is given by the pair $(f(0_{\mathbf{2}}), f(1_{\mathbf{2}}))$, by induction on $\mathbf{2}$ and function extensionality, so the type is equivalent to $\sum_{x : B} \sum_{y : B} (x = b_0)$. Contract $(x, p)$ as in step 3. The result is $B$, the underlying type of $\Omega^0(B, b_0)$.

For $n = 1$, part 2 of @thm:hits-circle-universal and part 1 of @prop:eqvt-type-formers make the pointed maps $S^1 \to_\bullet (B, b_0)$ equivalent to $\sum_{a : B} \sum_{p : a = a} (a = b_0)$. Reorder and contract $(a, q)$ with $q : a = b_0$, as in step 3. The result is $b_0 = b_0$, which is the type of $\Omega(B, b_0) \equiv \Omega^1(B, b_0)$.

For $n \ge 1$, assume the statement for $n$ and all pointed types. Then
$$ \begin{aligned} \bigl( S^{n+1} \to_\bullet (B, b_0) \bigr) &\equiv \bigl( \Sigma S^n \to_\bullet (B, b_0) \bigr) \simeq \bigl( S^n \to_\bullet \Omega(B, b_0) \bigr) \\ &\simeq \Omega^n(\Omega(B, b_0)) \equiv \Omega^{n+1}(B, b_0). \end{aligned} $$
The first step is part 1 with $A := S^n$, the second is the assumption for the pointed type $\Omega(B, b_0)$, and the last is @def:pths-loops.
:::

The definition $\Omega^{n+1}(A, a) := \Omega^n(\Omega(A, a))$ of @def:pths-loops fits this induction. The other order also holds: there is a path $\Omega^n(\Omega X) = \Omega(\Omega^n X)$ in $\mathcal{U}_\bullet$ for each pointed type $X$. For $n = 0$ both sides are $\Omega X$, and $\mathrm{refl}$ is the path. For the step, $\Omega^{n+1}(\Omega X) \equiv \Omega^n(\Omega(\Omega X))$, the assumption for the pointed type $\Omega X$ gives a path to $\Omega(\Omega^n(\Omega X))$, and $\Omega^n(\Omega X) \equiv \Omega^{n+1} X$. So part 2 also gives pointed maps $S^n \to_\bullet X$ as the type of $\Omega(\Omega^{n-1} X)$ for $n \ge 1$. Chapter 8 computes $\Omega(S^1, \mathrm{base})$ in Section 8.4.

::: check chk:hits-suspensions

1. Write the image of $\mathrm{merid}(a)$ under the map $\Sigma A \to \mathbf{1}$, and the data of this map in part 2 of @prop:hits-suspension-maps.
2. In the proof of @thm:hits-circle-suspension, why does the case $t \equiv 1_{\mathbf{2}}$ need $\mathrm{lu}$, and the case $t \equiv 0_{\mathbf{2}}$ need associativity?
3. Let $(f, f_0) : \Sigma A \to_\bullet (B, b_0)$ with $f_0 \equiv \mathrm{refl}$. Compute the loop that @thm:hits-suspension-loops gives at $a_0$, up to paths.
:::
