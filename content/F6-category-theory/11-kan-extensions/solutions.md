---
title: Solutions
---

## Check yourself

::: answer chk:kan-induced
1. By @eq:kan-counts, $|G \times_H X| = [G : H] \, |X| = 2 \cdot 2 = 4$. Here $X$ is $H$ acting on itself, so $[g, h] \mapsto g + h$ is an isomorphism onto $G$ acting on itself, and there is $1$ orbit.
2. The relation $(g h, x) \sim (g, h \cdot x)$ keeps $x$ in $X$ or in $X'$, so each class lies in $G \times X$ or in $G \times X'$. The map that sends the class of $(g, x)$ to the same class in $G \times_H X$ or in $G \times_H X'$ is a bijection, and it commutes with the action of $G$.
3. For $H = \{e\}$, the condition $\varphi(h g) = h \cdot \varphi(g)$ holds for all maps. So $\operatorname{Hom}_H(G, X)$ is the set of all maps $G \to X$, with $2^3 = 8$ elements.
:::

::: answer chk:kan-definition
1. A transformation $\alpha \colon F \Rightarrow S K$ gives $\beta = \alpha K^{-1} \colon F K^{-1} \Rightarrow S$, and $\beta K = \alpha$. Conversely $\beta K = \alpha$ forces $\beta = \alpha K^{-1}$. So $\beta \mapsto \beta K$ is a bijection, which is @eq:kan-left with $\eta = 1$. The right Kan extension is dual.
2. There is exactly one transformation from the empty functor to $S \circ K$. There is exactly one transformation from the constant functor $0$ to $S$, since each component $0 \to S(d)$ is unique. So both sides of @eq:kan-left have one element.
3. By the dual of @eq:kan-pointwise, $(\operatorname{Ran}_K F)(0)$ is the limit over $(0 \downarrow K)$, which has one object, so it is $1$. No morphism $1 \to 0$ exists in $\mathsf{2}$, so $(1 \downarrow K)$ is empty, and $(\operatorname{Ran}_K F)(1)$ is the terminal object $2$. So $\operatorname{Ran}_K F$ sends $0 \to 1$ to $1 \le 2$.
:::

::: answer chk:kan-pointwise
1. Since $0 \le K(c)$ for each $c$, the objects are $x$, $y$ and $z$, each with the unique morphism $0 \to K(c)$. The morphisms are the $3$ identities and $x \to z$ and $y \to z$. The limit is the set of the triples $(a, b, c)$ with $a = c$ and $b = c$, so it has $2$ elements.
2. The category $(K \downarrow d)$ is empty, so $(\operatorname{Lan}_K F)(d)$ is an initial object of $\mathcal{E}$.
3. The category $(i \downarrow \ast)$ is the discrete category on the $2$ elements of $G$, so $(\operatorname{Lan}_i X)(\ast) = G \times X$ has $6$ elements. Dually, $(\operatorname{Ran}_i X)(\ast)$ is the product of $2$ copies of $X$, with $3^2 = 9$ elements.
:::

::: answer chk:kan-adjoints
1. The category $(4 \downarrow G)$ is $\{y : 4 \le 3 y\} = \{2\}$, and its limit in $Q$ is its least element $2$. So $(\operatorname{Ran}_G 1_Q)(4) = 2 = \lceil 4/3 \rceil = F(4)$.
2. By @thm:kan-adjoints with $F = \Delta$ and $G$ the product functor, $(A, B) \mapsto A \times B$ is $\operatorname{Lan}_{\Delta} 1_{\mathsf{Set}}$. The unit $X \to X \times X$ is the diagonal map $x \mapsto (x, x)$.
3. By @eq:kan-pointwise, $(\operatorname{Lan}_c \{\ast\})(d)$ is the coproduct of one point for each morphism $1 \to d$. So it is $\varnothing$ at $0$ and one point at $1$, which is $\operatorname{Hom}(1, -)$.
:::

::: answer chk:kan-density
1. The objects are $(0, b)$, $(1, a)$ and $(1, a')$. Since $P(u)(a) = P(u)(a') = b$, the morphisms that are not identities are $u \colon (0, b) \to (1, a)$ and $u \colon (0, b) \to (1, a')$.
2. The category of elements has the objects $(0, v)$ and $(1, e)$, and the morphisms $s, t \colon (0, v) \to (1, e)$. So the colimit glues both ends of one interval to one point, and the result is a circle.
3. An edge from $x$ to $x$ is a path $\gamma \colon [0, 1] \to X$ with $\gamma(0) = \gamma(1) = x$, that is a loop at $x$.
:::

::: answer chk:kan-coends
1. The group $\mathbb{Z}/3$ is abelian, so each conjugacy class has one element, and the center is the whole group. The coend and the end both have $3$ elements.
2. The coend is $\{1_0, 1_1\}$ up to the relation for $u \colon 0 \to 1$, which uses the elements of $\mathcal{C}(1, 0) = \varnothing$. So the coend has $2$ elements. The end is the families $(x_0, x_1)$ with $x_c = 1_c$, and the condition for $u$ reads $u = u$, so the end has $1$ element, the identity transformation.
3. The map $[a, h] \mapsto a h$ is well defined, since $(a h', h)$ and $(a, h' h)$ both go to $a h' h$. The map $a \mapsto [a, e]$ is its inverse, since $[a, h] = [a h, e]$.
:::

::: answer chk:kan-compute
1. Each object $c$ of the chain has one morphism $c \to 2$, and $(K \downarrow 2)$ is the chain itself, with $3$ objects and $6$ morphisms.
2. The coequalizer of $(0, 1)$ and $(1, 2)$ joins $0$ with $1$ and $1$ with $2$. So Lan has $1$ element at the cone point.
3. For $g \colon d \to e$ and an object $(c, a)$ of $(e \downarrow K)$, the morphism $a \colon e \to K(c)$ composes with $g$ only on the right. So $a \circ g \colon d \to K(c)$ is an object of $(d \downarrow K)$, and $g \circ a$ is not defined.
:::

## Exercises

::: solution exr:kan-restriction-functor
The components of $\beta K$ are $\beta_{K(c)}$, and they are natural since $\beta$ is natural at the morphisms $K(f)$. Then $(\beta' \circ \beta) K = \beta' K \circ \beta K$ and $1_S K = 1_{S K}$, at each component. A $G$-set is a functor $\mathsf{B}G \to \mathsf{Set}$ by @prop:fnt-actions, and an equivariant map is a transformation. So the restriction is $i^\ast$ for $i \colon \mathsf{B}H \to \mathsf{B}G$, and it is a functor.
:::

::: solution exr:kan-colimit-point
By @prop:kan-limits, $\operatorname{Lan}_{!} F$ is the coproduct, with $2 + 3 + 4 = 9$ elements, and the unit is the three coprojections. The right Kan extension is the product, with $2 \cdot 3 \cdot 4 = 24$ elements, and the counit is the three projections.
:::

::: solution exr:kan-trivial-induced
The map $[g, x] \mapsto (g H, x)$ is well defined, since $(g h, x)$ and $(g, h \cdot x) = (g, x)$ go to $(g H, x)$. The map $(g H, x) \mapsto [g, x]$ is well defined, since $[g h, x] = [g, h \cdot x] = [g, x]$, and it is the inverse. Both commute with the action of $G$. For $|X| = 3$, the $G$-set has $3 \cdot 3 = 9$ elements, in $3$ orbits $G/H \times \{x\}$ of $3$ elements each.
:::

::: solution exr:kan-comma-identity
An object of $(1_{\mathcal{D}} \downarrow d)$ is a pair $(c, a)$ with $a \colon c \to d$. A morphism $(c, a) \to (d, 1_d)$ is an $h$ with $1_d \circ h = a$, so $h = a$ is the only one. So $(d, 1_d)$ is terminal. A colimit over a category with a terminal object $t$ is the value at $t$, so @eq:kan-pointwise gives $(\operatorname{Lan}_{1} F)(d) = F(d)$, with $\eta$ the identity. In the same way, $(d, 1_d)$ is initial in $(d \downarrow 1_{\mathcal{D}})$, and the limit is $F(d)$.
:::

::: solution exr:kan-induced-orbits
The relation $(g h, x) \sim (g, h \cdot x)$ is already an equivalence relation, since $H$ is a group. So $[g, x] = [e, x']$ exactly when $g \in H$ and $x' = g \cdot x$. Each class $[g, x] = g \cdot [e, x]$ lies in the orbit of $[e, x]$. The orbits of $[e, x]$ and $[e, x']$ meet exactly when $[e, x'] = [g, x]$ for some $g$, that is when $x' \in H x$. This gives the bijection of orbits. Also $g \cdot [e, x] = [e, x]$ exactly when $g \in H$ and $g \cdot x = x$, so the stabilizer is $H_x$. By the orbit-stabilizer bijection, the orbit of $[e, x]$ is isomorphic to $G/H_x$. So $|G \times_H X| = \sum [G : H_x] = [G : H] \sum [H : H_x] = [G : H] \, |X|$, with one term for each $H$-orbit $H x$, since $[H : H_x] = |H x|$.
:::

::: solution exr:kan-coinduced
Let $s = (1\,2)$ and $t = (1\,2\,3)$. The right cosets of $H$ are $H$, $H t$ and $H t^2$. A map $\varphi$ is fixed by the values $(\varphi(e), \varphi(t), \varphi(t^2)) \in \{0, 1\}^3$, and then $\varphi(s g) = 1 - \varphi(g)$. So there are $8$ maps. The group acts by $(g' \cdot \varphi)(g) = \varphi(g g')$. The two maps that are constant on $\{e, t, t^2\}$ are fixed by $t$, and they form one orbit of $2$ elements. The other $6$ maps form one orbit, on which $S_3$ acts freely.
:::

::: solution exr:kan-discrete-inclusion
The category $(K \downarrow 0)$ has the one object $(0, 1_0)$, so $(\operatorname{Lan}_K F)(0) = A$. The category $(K \downarrow 1)$ is discrete, with the objects $(0, u)$ and $(1, 1_1)$, so $(\operatorname{Lan}_K F)(1) = A \sqcup B$, and the map on $u$ is the inclusion of $A$. Dually, $(0 \downarrow K)$ is discrete with two objects and $(1 \downarrow K)$ has one, so $\operatorname{Ran}_K F$ is the projection $A \times B \to B$. The sizes are $2$ and $5$ for Lan, and $6$ and $3$ for Ran.
:::

::: solution exr:kan-discrete-presheaf
A morphism of $\operatorname{el}(P)$ is a morphism of $\mathcal{C}$, so it is an identity, and $\operatorname{el}(P)$ is discrete. A colimit over a discrete category is a coproduct. So @eq:kan-density reads $P \cong \coprod_c \coprod_{p \in P(c)} \mathsf{y}(c)$, with $|P(c)|$ copies of $\mathsf{y}(c)$.
:::

::: solution exr:kan-end-nat-compute
The product has $2^2 \cdot 2 = 8$ families $(\alpha_0, \alpha_1)$. The condition for $u$ is $G(u) \circ \alpha_0 = \alpha_1 \circ F(u)$, that is $\alpha_0(x) = \alpha_1(0)$ for both $x$. So $\alpha_0$ is constant with the value $\alpha_1(0)$, and the end has $2$ families.
:::

::: solution exr:kan-adjoint-pointwise
Choose the colimits of @thm:kan-pointwise for each $F$, and let $(\operatorname{Lan}_K F, \eta^F)$ be the result. For $\tau \colon F \Rightarrow F'$, @eq:kan-left gives exactly one $\operatorname{Lan}_K \tau$ with $(\operatorname{Lan}_K \tau) K \circ \eta^F = \eta^{F'} \circ \tau$. The uniqueness gives $\operatorname{Lan}_K(\tau' \circ \tau) = \operatorname{Lan}_K \tau' \circ \operatorname{Lan}_K \tau$ and $\operatorname{Lan}_K 1 = 1$. Each $(\operatorname{Lan}_K F, \eta^F)$ is a universal arrow from $F$ to $K^\ast$, so @thm:adj-universal-arrows gives $\operatorname{Lan}_K \dashv K^\ast$, with the unit $\eta$.
:::

::: solution exr:kan-ran-pointwise
For each $d$, let $(R(d), \rho^d)$ be a limit of $F \circ P_d$ over $(d \downarrow K)$. For $g \colon d \to d'$, the family $\rho^d_{(c, a \circ g)}$ over the objects $(c, a)$ of $(d' \downarrow K)$ is a cone, and $R(g) \colon R(d) \to R(d')$ is the unique morphism with $\rho^{d'}_{(c, a)} \circ R(g) = \rho^d_{(c, a \circ g)}$. Uniqueness makes $R$ a functor. Put $\varepsilon_c = \rho^{K(c)}_{(c, 1_{K(c)})}$. Given $S$ and $\alpha \colon S K \Rightarrow F$, the morphisms $\alpha_c \circ S(a) \colon S(d) \to F(c)$ form a cone, since $F(h) \circ \alpha_c \circ S(a) = \alpha_{c'} \circ S(K(h) \circ a)$. So there is exactly one $\beta_d$ with $\rho^d_{(c, a)} \circ \beta_d = \alpha_c \circ S(a)$. Both $R(g) \circ \beta_d$ and $\beta_{d'} \circ S(g)$ give $\alpha_c \circ S(a \circ g)$ after each $\rho^{d'}_{(c, a)}$, so $\beta$ is natural. At $(c, 1_{K(c)})$ we get $\varepsilon_c \circ \beta_{K(c)} = \alpha_c$. Conversely, each $\beta$ with $\varepsilon \circ \beta K = \alpha$ satisfies $\rho^d_{(c, a)} \circ \beta_d = \varepsilon_c \circ R(a) \circ \beta_d = \varepsilon_c \circ \beta_{K(c)} \circ S(a)$, so it is the one above.
:::

::: solution exr:kan-density-covariant
The functor $F$ is a presheaf on $\mathcal{C}^{\mathrm{op}}$. For it, a morphism $(c', p') \to (c, p)$ of the category of elements is a morphism $f \colon c \to c'$ of $\mathcal{C}$ with $F(f)(p) = p'$. This is a morphism $(c, p) \to (c', p')$ of $\operatorname{el}(F)$ in the sense of @def:yon-elements, so the indexing category is $\operatorname{el}(F)^{\mathrm{op}}$. The representable presheaf of $c$ on $\mathcal{C}^{\mathrm{op}}$ is $\operatorname{Hom}_{\mathcal{C}}(c, -)$. So @thm:kan-density for $\mathcal{C}^{\mathrm{op}}$ gives $F \cong \operatorname{colim} \operatorname{Hom}(c, -)$ over $\operatorname{el}(F)^{\mathrm{op}}$. The coprojection at $(c, p)$ is the transformation $f \mapsto F(f)(p)$ of @cor:yon-covariant.
:::

::: solution exr:kan-yoneda-unique
For part 2, a morphism from the colimit @eq:kan-realization to $e$ is a cocone. It is a family $\varphi_{(c, p)} \in \mathcal{E}(F(c), e) = R(e)(c)$ with $\varphi_{(c', p')} \circ F(f) = \varphi_{(c, p)}$ for each $f \colon (c, p) \to (c', p')$. The condition says $R(e)(f)(\varphi_{(c', p')}) = \varphi_{(c, p)}$ when $P(f)(p') = p$. So the family $p \mapsto \varphi_{(c, p)}$ is a natural transformation $P \Rightarrow R(e)$, and each transformation gives one cocone. The bijection is natural in $P$ and $e$.

Now put $\Phi(F) = \operatorname{Lan}_{\mathsf{y}} F$, a functor of $F$ by the uniqueness in @eq:kan-left, as in @exr:kan-adjoint-pointwise. It preserves colimits, since it is a left adjoint by @thm:kan-yoneda-extension. Put $\Psi(L) = L \circ \mathsf{y}$. The unit gives $F \cong \Psi \Phi(F)$, natural in $F$, by part 1. Part 3 gives $\Phi \Psi(L) \cong L$. This isomorphism comes from @eq:kan-left applied to the isomorphism $L \circ \mathsf{y} \cong L \circ \mathsf{y}$, so it is natural in $L$. The functors that preserve colimits form a full subcategory, so $\Phi$ and $\Psi$ are inverse equivalences.
:::

::: solution exr:kan-prove-adjoints
The map $\beta_Y$ goes from $A G(Y)$ to $S(Y)$, and it is natural in $Y$ as a composite of natural transformations. The naturality of $\alpha$ at $\eta_X$ and the triangle identity $\varepsilon_{F(X)} \circ F(\eta_X) = 1$ of @thm:adj-unit-counit give
$$ \beta_{F(X)} \circ A(\eta_X) = S(\varepsilon_{F(X)}) \circ S F(\eta_X) \circ \alpha_X = \alpha_X . $$
So $\beta F \circ A \eta = \alpha$. Conversely, let $\beta'$ be any transformation with $\beta' F \circ A \eta = \alpha$. The other triangle identity $G(\varepsilon_Y) \circ \eta_{G(Y)} = 1$ and the naturality of $\beta'$ at $\varepsilon_Y$ give
$$ \beta'_Y = \beta'_Y \circ A G(\varepsilon_Y) \circ A(\eta_{G(Y)}) = S(\varepsilon_Y) \circ \beta'_{F G(Y)} \circ A(\eta_{G(Y)}) = S(\varepsilon_Y) \circ \alpha_{G(Y)} . $$
So $\beta' = \beta$.
:::

::: solution exr:kan-realization
Let $F$ send $[n]$ to the standard simplex $\Delta^n = \{t \in \mathbb{R}^{n+1} : t_i \ge 0, \sum t_i = 1\}$, and a monotone map to the affine map on the vertices. By @eq:kan-realization, the realization of a simplicial set $X$ is the colimit of the simplices $\Delta^n$, one for each $n$-simplex $x$ of $X$, glued along the faces and the degeneracies. For $X = \mathsf{y}([n])$, the category of elements has the terminal object $([n], 1_{[n]})$, so the colimit is $\Delta^n$. By part 2 of @thm:kan-yoneda-extension, the right adjoint sends a space $T$ to the simplicial set with the $n$-simplices $\operatorname{Hom}(\Delta^n, T)$, the singular complex.
:::

::: solution exr:kan-nerve
By part 2 of @thm:kan-yoneda-extension, $R(\mathcal{A})([n]) = \operatorname{Hom}([n], \mathcal{A})$, the strings of $n$ composable morphisms of $\mathcal{A}$. This is the nerve. A map of nerves sends objects to objects and morphisms to morphisms, and the $2$-simplices force it to keep composites. An $n$-simplex is fixed by its $n$ edges, so the map comes from exactly one functor, and the nerve is fully faithful. The left adjoint is the colimit of the chains $[n]$ over the simplices of $X$. Each chain $[n]$ is generated by its edges $i \to i + 1$. So the colimit is the category generated by the $1$-simplices, with $h = g \circ f$ for each $2$-simplex with the edges $f$, $g$ and $h$, and with each degenerate $1$-simplex an identity.
:::

::: solution exr:kan-compute
A program builds $K$ and the random maps as in the test `TestCoequalizerAsLan`, calls `Lan` and `Ran`, and compares `L.Size[2]` with the count from `finlim.Coequalizer`. No morphism goes from $2$ to $0$ or to $1$, so $(2 \downarrow K)$ is empty. The limit over the empty category is a terminal object, so Ran at $2$ has one element.
:::

::: solution exr:kan-lean
The adjunction is `L.lanAdjunction H`:

```lean
import Mathlib.CategoryTheory.Functor.KanExtension.Adjunction
open CategoryTheory

example {C D H : Type*} [Category C] [Category D] [Category H] (L : C ⥤ D)
    [∀ F : C ⥤ H, L.HasLeftKanExtension F] :
    Nonempty (L.lan ⊣ (Functor.whiskeringLeft C D H).obj L) :=
  ⟨L.lanAdjunction H⟩
```

The statement uses `Nonempty`, since an adjunction is data and `lanAdjunction` is not computable.

:::
