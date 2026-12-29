---
title: The long exact sequence
---

The fiber sequence of @fig:hfib-sequence is a chain of types. Apply $\lVert \cdot \rVert_0$ to each type and each map, and the chain becomes a chain of pointed sets and groups. This section shows that it is exact: at each place, the elements that go to the base point are the elements in the image of the previous map. We first state this for degree $0$, and then move it up with loop spaces.

## Pointed sets and exactness

For a pointed type $(X, x_0)$ and $k \ge 0$ put $\pi_k(X) := \lVert \Omega^k(X, x_0) \rVert_0$, pointed at the class of the base point of $\Omega^k(X, x_0)$. For a pointed map $g$ put $\pi_k(g) := \lVert \Omega^k(g) \rVert_0$, pointed by $\mathrm{ap}_{\lvert \cdot \rvert_0}$ of the path that points $\Omega^k(g)$. For $k \ge 1$ these are the groups and homomorphisms of @def:scir-homotopy-group and @prop:scir-groups, up to the isomorphisms of part 2 of @prop:scir-groups. For maps this needs a reason, since part 5 there uses $\Omega(\Omega^{k-1}(g))$ and not $\Omega^k(g)$. The paths $\lambda_{k-1}$ of @lem:scir-loop-shift carry $\Omega^k(g)$ to $\Omega(\Omega^{k-1}(g))$, by induction on $k$ for all pointed maps. For $k = 1$ both are $\Omega(g)$. For the step, $\Omega^{k+1}(g) \equiv \Omega^k(\Omega(g))$ and $\lambda_k(X) \equiv \lambda_{k-1}(\Omega X)$, so the hypothesis for $\Omega(g)$ is the claim. The set $\pi_0(X) \equiv \lVert X \rVert_0$ has no product. By @lem:hfib-pointed-maps and @lem:trnc-functor, $\pi_k$ sends composites to composites and pointed homotopic maps to equal maps, and it sends a pointed map that is an equivalence to a bijection.

Let $g : X \to Y$ and $h : Y \to Z$ be pointed maps of pointed sets. The pair is exact at $Y$ if, for each $y : Y$, $h(y) = z_0$ holds exactly when merely $y = g(x)$ for some $x : X$. In other words the kernel of $h$, the set of elements over $z_0$, is the image of $g$. For linear maps this is the exact sequence of @def:quo-exact-sequence in Volume A2. Here we use the same words for pointed sets and for groups.

::: lemma lem:hfib-exact-zero (Exactness in degree zero) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so the set truncation of a higher type has no counterpart there"}
Let $(g, g_0) : (X, x_0) \to (Y, y_0)$ be a pointed map, $G := \mathrm{fib}_g(y_0)$ and $j := \mathrm{pr}_1 : G \to X$. Then $\pi_0(G) \to \pi_0(X) \to \pi_0(Y)$, with the maps $\pi_0(j)$ and $\pi_0(g)$, is exact at $\pi_0(X)$. The proof uses the univalence axioms for the universe of $X$ and $Y$ and the next one.
:::

::: proof
Let $z : \pi_0(X)$. Both sides of the claim are propositions, so by truncation induction we may take $z \equiv \lvert x \rvert_0$. Then $\pi_0(g)(z) \equiv \lvert g(x) \rvert_0$, and @thm:trnc-paths with $n = -1$ gives $(\lvert g(x) \rvert_0 = \lvert y_0 \rvert_0) \simeq \lVert g(x) = y_0 \rVert_{-1}$. If merely $u : g(x) = y_0$, then $\lvert (x, u) \rvert_0$ goes to $z$ under $\pi_0(j)$. Conversely, let $w : \pi_0(G)$ with $\pi_0(j)(w) = z$. Merely $w = \lvert (x', u') \rvert_0$, and then $\lvert x' \rvert_0 = \lvert x \rvert_0$, so merely $x' = x$. Transport of $u' : g(x') = y_0$ along it gives merely a path $g(x) = y_0$.
:::

The next lemma moves the fiber inside the loop spaces. Write $\mathrm{refl}^k$ for the base point of $\Omega^k(Y, y_0)$.

::: lemma lem:hfib-loops-fibre (Loops of a fiber) {lean="none: Lean's Eq is a Prop with proof irrelevance, so loop spaces and homotopy fibers have no content there"}
Let $g$, $G$ and $j$ be as in @lem:hfib-exact-zero, and $k \ge 0$. There is a pointed map $\theta_k : \Omega^k(G) \to \mathrm{fib}_{\Omega^k(g)}(\mathrm{refl}^k)$ that is an equivalence, and a path $\mathrm{pr}_1 \circ \theta_k = \Omega^k(j)$ of pointed maps. The proof uses function extensionality.
:::

::: proof
Put $\theta_0 := \mathrm{id}$. We build $\theta_1$, and then go up by induction on $k$.

The case $k = 1$. Reduce to $g_0 \equiv \mathrm{refl}$, and let $P(x) := (g(x) = g(x_0))$. By @thm:pths-sigma-paths, $\mathrm{split}$ sends a loop $w$ at $(x_0, \mathrm{refl})$ in $G$ to a pair of $r : x_0 = x_0$ and $s : \mathrm{transport}^P(r, \mathrm{refl}) = \mathrm{refl}$. Based path induction gives $\kappa(r) : \mathrm{transport}^P(r, \mathrm{refl}) = \Omega(g)(r)^{-1}$ for each path $r$ from $x_0$, with $\kappa(\mathrm{refl}) \equiv \mathrm{refl}$. Concatenation with $\kappa(r)^{-1}$, then $\mathrm{ap}_{\mathrm{inv}}$ and the path $(t^{-1})^{-1} = t$ give an equivalence $e_r$ from the type of $s$ to $\Omega(g)(r) = \mathrm{refl}$, by @thm:eqvt-ap-equivalence. Put $\theta_1 := \mathrm{tot}(e) \circ \mathrm{split}$, an equivalence by @thm:eqvt-total. At $w \equiv \mathrm{refl}$ every path here is $\mathrm{refl}$, and the base point of $\mathrm{fib}_{\Omega(g)}(\mathrm{refl})$ is $(\mathrm{refl}, \mathrm{refl})$ for $g_0 \equiv \mathrm{refl}$. So $\theta_1$ is pointed by $\mathrm{refl}$. Finally $\mathrm{pr}_1(\theta_1(w)) \equiv \mathrm{pr}_1(\mathrm{split}(w))$, which is $\mathrm{ap}_j(w)$ by induction on $w$, and $\Omega(j)(w) \equiv \mathrm{refl} \bullet \mathrm{ap}_j(w)$. The homotopy is $\mathrm{refl}$ at $\mathrm{refl}$, so part 1 of @lem:hfib-pointed-maps gives the path $\mathrm{pr}_1 \circ \theta_1 = \Omega(j)$.

The step from $k$ to $k + 1$. Let $\theta^\Omega_k$ be the map $\theta_k$ for the pointed map $\Omega(g)$, whose fiber over $\mathrm{refl}$ is $\mathrm{fib}_{\Omega(g)}(\mathrm{refl})$. Put
$$ \theta_{k+1} := \theta^\Omega_k \circ \Omega^k(\theta_1) : \Omega^k(\Omega G) \to \mathrm{fib}_{\Omega^k(\Omega g)}(\mathrm{refl}^k) . $$
The source is $\Omega^{k+1}(G)$ and the target is $\mathrm{fib}_{\Omega^{k+1}(g)}(\mathrm{refl}^{k+1})$, by @def:pths-loops. The map is an equivalence by part 3 of @lem:hfib-pointed-maps. By the induction hypothesis and part 2 of the same lemma, $\mathrm{pr}_1 \circ \theta_{k+1} = \Omega^k(\mathrm{pr}_1) \circ \Omega^k(\theta_1) = \Omega^k(\mathrm{pr}_1 \circ \theta_1) = \Omega^{k+1}(j)$.
:::

## The theorem

Fix $(f, f_0) : (E, e_0) \to (B, b_0)$ with $F$, $i$ and $\delta$ as in @sec:hfib-fibres. Since $\Omega^{k+1}(B) \equiv \Omega^k(\Omega B)$, the map $\pi_k(\delta)$ goes from $\pi_{k+1}(B)$ to $\pi_k(F)$. We call it the connecting map $\partial_k := \pi_k(\delta)$. It sends $\lvert q \rvert_0$ to $\lvert \Omega^k(\delta)(q) \rvert_0$, and $\partial_0(\lvert q \rvert_0) = \lvert (e_0, f_0 \bullet q) \rvert_0$.

::: theorem thm:hfib-long-exact (The long exact sequence) {lean="none: Mathlib has exactness of maps as Function.Exact, but no homotopy groups of types; univalence is false in Lean"}
The **long exact sequence of a map** $f$ is the sequence
$$ \begin{aligned} \cdots & \to \pi_{k+1}(E) \to \pi_{k+1}(B) \to \pi_k(F) \to \pi_k(E) \to \pi_k(B) \to \cdots \\ \cdots & \to \pi_1(B) \to \pi_0(F) \to \pi_0(E) \to \pi_0(B) \end{aligned} $$
with the maps $\pi_k(f)$, $\partial_k$ and $\pi_k(i)$ (@fig:hfib-long-exact). It is exact at each place except $\pi_0(B)$. For $k \ge 1$ the maps $\pi_k(f)$, $\pi_k(i)$ and $\partial_k$ are homomorphisms of groups. The proof uses the univalence axioms for the universe of $E$ and $B$ and the next one, and function extensionality.
:::

::: proof
There are three kinds of places. We prove exactness at $\pi_k(E)$ for each pointed map, and get the other two kinds from the fiber sequences of @prop:hfib-fibre-of-fibre.

At $\pi_k(E)$. For $k = 0$ this is @lem:hfib-exact-zero for $f$. For $k \ge 1$ apply @lem:hfib-exact-zero to $\Omega^k(f)$. It says that the kernel of $\pi_k(f) \equiv \pi_0(\Omega^k(f))$ is the image of $\pi_0(\mathrm{pr}_1)$, where $\mathrm{pr}_1$ is the first projection of $\mathrm{fib}_{\Omega^k(f)}(\mathrm{refl}^k)$. By @lem:hfib-loops-fibre, $\pi_k(i) = \pi_0(\mathrm{pr}_1) \circ \pi_0(\theta_k)$, and $\pi_0(\theta_k)$ is a bijection. So the two maps have the same image.

At $\pi_k(F)$. Apply the first case to the pointed map $i$. The kernel of $\pi_k(i)$ is the image of $\pi_k(j)$, with $j : \mathrm{fib}_i(e_0) \to F$. By part 1 of @prop:hfib-fibre-of-fibre, $\pi_k(j) \circ \pi_k(\alpha) = \pi_k(\delta) = \partial_k$, and $\pi_k(\alpha)$ is a bijection. So the image of $\pi_k(j)$ is the image of $\partial_k$.

At $\pi_{k+1}(B)$. Apply the first case to the pointed map $j$: the kernel of $\pi_k(j)$ is the image of $\pi_k(j')$. Since $\pi_k(\alpha)$ is a bijection and $\partial_k = \pi_k(j) \circ \pi_k(\alpha)$, the kernel of $\partial_k$ is the preimage under $\pi_k(\alpha)$ of the image of $\pi_k(j')$. That image is the image of $\pi_k(j' \circ \alpha')$, since $\pi_k(\alpha')$ is a bijection, and by part 2 of @prop:hfib-fibre-of-fibre it is the image of $\pi_k(\alpha) \circ \pi_k(\mathrm{inv} \circ \Omega(f))$. So the kernel of $\partial_k$ is the image of $\pi_k(\mathrm{inv} \circ \Omega(f))$. It remains to remove the sign. The map $\mathrm{inv}_E$ on $\Omega(E, e_0)$ is an equivalence, and $\mathrm{inv} \circ \Omega(f) \circ \mathrm{inv}_E = \Omega(f)$ as pointed maps: $\Omega(f)(r^{-1}) = \Omega(f)(r)^{-1}$ by the groupoid laws, and the homotopy is pointed after we reduce to $f_0 \equiv \mathrm{refl}$. So the image of $\pi_k(\mathrm{inv} \circ \Omega(f))$ is the image of $\pi_k(\Omega(f)) \equiv \pi_{k+1}(f)$.

For $k \ge 1$, part 5 of @prop:scir-groups makes $\pi_k(f)$, $\pi_k(i)$ and $\pi_k(\delta)$ homomorphisms. The group $\pi_k(\Omega B)$ is the group $\pi_{k+1}(B)$, by part 2 of @prop:scir-groups and $\lambda_k(B) \equiv \lambda_{k-1}(\Omega B)$. So $\partial_k$ is a homomorphism.
:::

::: figure fig:hfib-long-exact {fig=f11-hfib-long-exact width=0.9}
The long exact sequence as a staircase. Each row holds $\pi_k(F)$, $\pi_k(E)$ and $\pi_k(B)$, and the connecting map $\partial_k$ goes from the end of row $k+1$ to the start of row $k$. Rows with $k \ge 1$ consist of groups. The bottom row consists of pointed sets, and the sequence stops at $\pi_0(B)$.
:::

::: pitfall pit:hfib-degree-zero (Kernels in degree zero)
In degree $0$ the kernel of $\pi_0(f)$ is the set of elements that go to the base point, not a subgroup, and $\partial_0$ is not a homomorphism. So exactness gives only the kernels, and a pointed map of sets with a trivial kernel need not be injective. For example, the pointed map $\mathrm{Fin}(3) \to \mathbf{2}$ that sends $0$ to $0_{\mathbf{2}}$ and both $1$ and $2$ to $1_{\mathbf{2}}$ has a trivial kernel, but it is not injective.

For $\partial_0$ the paths of $F$ give more than exactness: $\partial_0(g) = \partial_0(h)$ holds exactly when $h = c g$ for some $c$ in the image of $\pi_1(f)$. Indeed, by @thm:trnc-paths and @thm:pths-sigma-paths, $\partial_0(\lvert q \rvert_0) = \partial_0(\lvert q' \rvert_0)$ holds exactly when merely $q' = \Omega(f)(r)^{-1} \bullet q$ for some loop $r$ at $e_0$. So $\partial_0$ is injective if its kernel is trivial. For $\pi_0(f)$ there is no such rule.
:::

::: example ex:hfib-les-circle (The sequence of the universal cover of the circle)
Let $R := \sum_{x : S^1} \mathrm{code}(x)$, pointed at $(\mathrm{base}, \mathrm{zero})$, and let $\mathrm{pr}_1 : R \to S^1$, pointed by $\mathrm{refl}$. Its fiber over $\mathrm{base}$ is equivalent to $\mathrm{code}(\mathrm{base}) \equiv \mathbb{Z}$ by @prop:eqvt-fibre-projection, and $R$ is contractible by @prop:scir-cover-contractible. So $\pi_k(R)$ is trivial for each $k \ge 0$, and the sequence reads
$$ \cdots \to \mathbf{1} \to \pi_{k+1}(S^1) \to \pi_k(\mathbb{Z}) \to \mathbf{1} \to \cdots \to \mathbf{1} \to \pi_1(S^1) \to \pi_0(\mathbb{Z}) \to \mathbf{1} . $$
For $k \ge 1$, $\partial_k$ is a homomorphism with a trivial kernel, so it is injective, and it is surjective by exactness. So $\pi_{k+1}(S^1) \cong \pi_k(\mathbb{Z})$, which is trivial because $\mathbb{Z}$ is a set. In degree $0$, exactness at $\pi_0(\mathbb{Z})$ makes $\partial_0$ surjective, and exactness at $\pi_1(S^1)$ gives a trivial kernel. Exactness does not show that $\partial_0$ is injective (@pit:hfib-degree-zero). Under $\psi$ of @prop:eqvt-fibre-projection, $\partial_0(\lvert q \rvert_0)$ is $\mathrm{transport}^{\mathrm{code}}(q, \mathrm{zero}) = \mathrm{encode}(\mathrm{base}, q)$. So injectivity comes from @thm:scir-loops, or from the rule for $\partial_0$ in the pitfall.
:::

::: example ex:hfib-transitive (Connected total spaces)
Let $A$ be $0$-connected and pointed at $a_0$, let $P$ be a covering, and point $\sum_a P(a)$ at $(a_0, x_0)$. Then $\sum_a P(a)$ is $0$-connected exactly when the action of @thm:hfib-coverings on $P(a_0)$ is transitive, in the sense of @def:act-fixed-points with "merely there is $g$".

The fiber of $\mathrm{pr}_1$ over $a_0$ is $P(a_0)$, and $\pi_0(P(a_0)) \simeq P(a_0)$, since $P(a_0)$ is a set. The end of the sequence is $\pi_1(A) \to P(a_0) \to \pi_0(\sum_a P(a)) \to \pi_0(A)$, and $\pi_0(A)$ is contractible. Exactness at $\pi_0(\sum_a P(a))$ makes the map $x \mapsto \lvert (a_0, x) \rvert_0$ surjective. Exactness at $P(a_0)$ says that $\lvert (a_0, x) \rvert_0$ is the base point exactly when merely $x = \partial_0(g)$ for some $g$. Here $\partial_0(\lvert q \rvert_0) = \mathrm{transport}^P(q, x_0) = \lvert q \rvert_0^{-1} \cdot x_0$. So all of $\pi_0(\sum_a P(a))$ is the base point exactly when each $x$ is merely of the form $g \cdot x_0$, that is, when the action is transitive.
:::

## Connected maps

::: proposition prop:hfib-connected-map (Connected maps on homotopy groups) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so connected maps and homotopy groups of types have no counterpart there"}
Let $n \ge -1$ and let $f : E \to B$ be a pointed map that is $n$-connected.

1. For $0 \le k \le n$ the map $\pi_k(f)$ is a bijection, and an isomorphism of groups for $k \ge 1$.
2. The map $\pi_{n+1}(f)$ is surjective.

The proof uses the univalence axioms for the universe of $E$ and $B$ and the next one, and function extensionality.
:::

::: proof
The fiber $F$ is $n$-connected. By part 2 of @prop:scir-vanishing, $\pi_k(F)$ is trivial for $1 \le k \le n$. For $n \ge 0$, also $\pi_0(F) \equiv \lVert F \rVert_0$ is contractible, by @lem:trnc-connected-lower.

Part 1 for $k = 0$. The map $f$ is $0$-connected by @lem:trnc-connected-lower, so $\pi_0(f) \equiv \lVert f \rVert_0$ is an equivalence by @cor:trnc-connected-truncation.

Part 1 for $1 \le k \le n$. The kernel of $\pi_k(f)$ is the image of $\pi_k(F)$, which is trivial. A homomorphism with a trivial kernel is injective. The image of $\pi_k(f)$ is the kernel of $\partial_{k-1} : \pi_k(B) \to \pi_{k-1}(F)$. The target is trivial if $k \ge 2$ and contractible if $k = 1$, so this kernel is all of $\pi_k(B)$.

Part 2. If $n \ge 0$, the image of $\pi_{n+1}(f)$ is the kernel of $\partial_n$, whose target $\pi_n(F)$ is trivial or contractible, as in part 1. If $n = -1$, then $f$ is a surjection. For $z : \lVert B \rVert_0$, being in the image is a proposition, so we may take $z \equiv \lvert b \rvert_0$. Merely there is $(e, u) : \mathrm{fib}_f(b)$, and then $\pi_0(f)(\lvert e \rvert_0) = \lvert b \rvert_0$.
:::

In topology a map is often called $n$-connected when it gives isomorphisms below degree $n$ and a surjection in degree $n$. In this volume the index refers to the fibers, so the same map is $(n-1)$-connected here.

::: check chk:hfib-long-exact

1. In the sequence of @ex:hfib-les-circle, which two facts make $\partial_1 : \pi_2(S^1) \to \pi_1(\mathbb{Z})$ an isomorphism?
2. Why does exactness at $\pi_1(S^1)$ not show that $\partial_0$ is injective?
3. A pointed map is $1$-connected. In which degrees does the proposition give a bijection?
:::
