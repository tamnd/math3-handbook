---
title: Injective modules on a ringed space
---

A10 works with sheaves of abelian groups. On a scheme $X$ our sheaves are modules over $\mathcal{O}_X$, and we want $H^i(X, \mathcal{F})$ to be a module over the functions on $X$. In this section $(X, \mathcal{O}_X)$ is any [[ringed-space|ringed space]] with a sheaf of commutative rings. Sheaves of abelian groups are the case in which $\mathcal{O}_X$ is the constant sheaf $\underline{\mathbb{Z}}$. For an open set $U$ we write $\mathcal{O}_U = \mathcal{O}_X|_U$.

## Extension by zero

A section of a sheaf over an open set $U$ need not extend to $X$. But we can make a new sheaf in which $U$ is all that counts.

::: definition def:shfc-extension-zero (Extension by zero) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $j : U \to X$ be the inclusion of an open set and $\mathcal{F}$ an $\mathcal{O}_U$-module. The **extension by zero** $j_!\mathcal{F}$ is the sheaf associated with the presheaf $P$ on $X$ with
$$ P(V) = \mathcal{F}(V) \ \text{ if } V \subseteq U, \qquad P(V) = 0 \ \text{ if } V \not\subseteq U . $$ {#eq:shfc-extension-zero}
The restriction maps are those of $\mathcal{F}$ inside $U$, and $0$ otherwise.
:::

Each $P(V)$ is a module over $\mathcal{O}_X(V)$, so $j_!\mathcal{F}$ is an $\mathcal{O}_X$-module. The empty set lies in $U$, and $P(\varnothing) = \mathcal{F}(\varnothing) = 0$. For $U = \varnothing$ we get $j_!\mathcal{F} = 0$. The *support of a section* $s \in \mathcal{F}(W)$ is the set $\operatorname{Supp} s$ of the points $x \in W$ with $s_x \neq 0$. It is closed in $W$.

::: proposition prop:shfc-extension-zero (Rules for the extension by zero) {lean="none: the statement uses the extension by zero, which this library has not stated yet"}
Let $j : U \to X$ be the inclusion of an open set, $\mathcal{F}$ an $\mathcal{O}_U$-module and $\mathcal{G}$ an $\mathcal{O}_X$-module.

1. The stalk of $j_!\mathcal{F}$ at $x$ is $\mathcal{F}_x$ for $x \in U$, and it is $0$ for $x \notin U$. Moreover $(j_!\mathcal{F})|_U = \mathcal{F}$.
2. For each open set $V$ the group $(j_!\mathcal{F})(V)$ is the group of the sections $s \in \mathcal{F}(U \cap V)$ whose support is closed in $V$.
3. The map $\operatorname{Hom}_{\mathcal{O}_X}(j_!\mathcal{O}_U, \mathcal{G}) \to \mathcal{G}(U)$, $\varphi \mapsto \varphi(1)$, is bijective. Here $1$ is the section $1 \in \mathcal{O}_U(U) = (j_!\mathcal{O}_U)(U)$.
4. Let $i : Z \to X$ be the inclusion of the complement of $U$, and $\mathcal{G}|_Z = i^{-1}\mathcal{G}$. The sequence of sheaves
$$ 0 \to j_!(\mathcal{G}|_U) \to \mathcal{G} \to i_\ast(\mathcal{G}|_Z) \to 0 $$ {#eq:shfc-open-closed}
is exact.
:::

::: proof
1. Sheafification does not change stalks. For $x \in U$ the open sets $V \subseteq U$ with $x \in V$ are enough to compute the stalk of $P$, and it is $\mathcal{F}_x$. If $x \notin U$, then no open set around $x$ lies in $U$, and $P_x = 0$. On the open subsets of $U$ the presheaf $P$ is the sheaf $\mathcal{F}$ already.
2. Let $Q(V)$ be the group in the statement. The condition on the support can be tested on an open cover of $V$. So $Q$ is a subsheaf of $V \mapsto \mathcal{F}(U \cap V)$. For $V \subseteq U$ we have $Q(V) = \mathcal{F}(V)$. So there is a morphism $P \to Q$, and it is an isomorphism on the stalks at the points of $U$. Let $x \notin U$ and $s \in Q(V)$ with $x \in V$. The set $S = \operatorname{Supp} s$ is closed in $V$ and does not contain $x$. The restriction of $s$ to $V \setminus S$ is $0$, so the germ of $s$ at $x$ is $0$. Hence $Q_x = 0 = P_x$. The morphism $j_!\mathcal{F} \to Q$ is an isomorphism on all stalks, and so it is an isomorphism (@thm:shv-stalks-iso).
3. A morphism from $j_!\mathcal{O}_U$ to the sheaf $\mathcal{G}$ is a morphism of presheaves from $P$ to $\mathcal{G}$. It is linear on $P(U) = \mathcal{O}_U(U)$, so it is determined on each $V \subseteq U$ by the image $s$ of $1$, as $a \mapsto a\,s|_V$. For $V \not\subseteq U$ there is no choice. Conversely each $s \in \mathcal{G}(U)$ gives a morphism by this formula.
4. The first map sends a section with closed support to its extension by $0$. We check the stalks. At $x \in U$ the sequence is $0 \to \mathcal{G}_x \to \mathcal{G}_x \to 0 \to 0$, and at $x \in Z$ it is $0 \to 0 \to \mathcal{G}_x \to \mathcal{G}_x \to 0$.
:::

@fig:shfc-flasque shows part 2. The section $s$ on the left can be continued by $0$ over $V$, because $V$ is covered by $U \cap V$ and the open set $V \setminus \operatorname{Supp} s$. On the right this fails.

::: figure fig:shfc-flasque {fig=g14-shfc-flasque width=0.95}
Two open sets $U$ and $V$, with a section $s$ of a sheaf over $U \cap V$. The dark set is the support of $s$. Left: the support is closed in $V$, so $s$ extends by $0$ to all of $V$, and it is a section of $j_!\mathcal{F}$ over $V$. Right: the support reaches the boundary of $U$ inside $V$. It is not closed in $V$, and $s$ is no section of $j_!\mathcal{F}$ over $V$.
:::

By part 3 a section $s \in \mathcal{G}(U)$ is the same as a morphism $j_!\mathcal{O}_U \to \mathcal{G}$. So the sheaves $j_!\mathcal{O}_U$ for all $U$ do the work that the free module $R$ does for $R$-modules. For each $\mathcal{G}$ the sum of these morphisms, over all pairs $(U, s)$ with $s \in \mathcal{G}(U)$, is an epimorphism $\bigoplus j_!\mathcal{O}_U \to \mathcal{G}$.

::: example ex:shfc-two-point (A space with two points)
Let $X = \{\eta, s\}$ with the open sets $\varnothing$, $\{\eta\}$ and $X$. This is the space of $\operatorname{Spec}$ of a discrete valuation ring. A sheaf of abelian groups on $X$ is a homomorphism $A_s \to A_\eta$, where $A_s = \mathcal{F}(X)$ and $A_\eta = \mathcal{F}(\{\eta\})$. For $U = \{\eta\}$ and a group $A$ on $U$ the sheaf $j_!A$ is $0 \to A$.

The global sections are the stalk at $s$. So $\Gamma(X, -)$ is exact, and $H^i(X, \mathcal{F}) = 0$ for all $\mathcal{F}$ and all $i > 0$ (@ex:drvf-one-point). A sheaf is [[flasque-sheaf|flasque]] when $A_s \to A_\eta$ is onto. So $j_!A$ with $A \neq 0$ is acyclic for $\Gamma(X, -)$ and not flasque. A flasque resolution of it is
$$ 0 \to (0 \to A) \to (A \xrightarrow{1} A) \to (A \to 0) \to 0 . $$ {#eq:shfc-two-point-resolution}
Its global sections $A \xrightarrow{1} A$ have no cohomology, in degree $0$ or in degree $1$.
:::

## Injective sheaves of modules

An **injective sheaf of modules** on $X$ is an [[injective-object|injective object]] of the category $\mathsf{Mod}(\mathcal{O}_X)$ of all $\mathcal{O}_X$-modules. To find many of them we put injective modules at points. For $x \in X$ and an $\mathcal{O}_{X, x}$-module $E$ let $x_\ast E$ be the [[skyscraper-sheaf|skyscraper sheaf]], with $(x_\ast E)(V) = E$ for $x \in V$ and $0$ for $x \notin V$. A function $a \in \mathcal{O}_X(V)$ acts by its germ at $x$. As in @eq:resl-skyscraper-adjoint, the germs at $x$ give a bijection
$$ \operatorname{Hom}_{\mathcal{O}_X}(\mathcal{F}, x_\ast E) \to \operatorname{Hom}_{\mathcal{O}_{X, x}}(\mathcal{F}_x, E) . $$ {#eq:shfc-skyscraper-adjoint}
The inverse sends $u : \mathcal{F}_x \to E$ to the morphism $s \mapsto u(s_x)$ on the open sets $V$ with $x \in V$.

::: theorem thm:shfc-injectives (Enough injective modules) {lean="none: Mathlib has it for sheaves of modules on a site as the class EnoughInjectives of a Grothendieck abelian category, in another form"}
Let $(X, \mathcal{O}_X)$ be a ringed space. Each $\mathcal{O}_X$-module $\mathcal{F}$ has a monomorphism into an injective sheaf of modules $\prod_{x \in X} x_\ast E_x$, where each $E_x$ is an injective $\mathcal{O}_{X, x}$-module.
:::

::: proof
Let $E$ be an injective $\mathcal{O}_{X, x}$-module. Passing to the stalk at $x$ is exact. By @eq:shfc-skyscraper-adjoint the functor $E \mapsto x_\ast E$ is right adjoint to this exact functor. So $x_\ast E$ is injective in $\mathsf{Mod}(\mathcal{O}_X)$ (@prop:resl-adjoint). A product of modules is formed on each open set, and a product of injective objects is injective (@exr:resl-product).

For each $x$ choose an injective $\mathcal{O}_{X, x}$-module $E_x$ that contains $\mathcal{F}_x$. It exists over every ring (@thm:injf-enough-injectives). The inclusions $\mathcal{F}_x \to E_x$ give a morphism $\mathcal{F} \to \prod_x x_\ast E_x$. It sends a section $s$ to the family of its germs. A section with all germs $0$ is $0$, so the morphism is a monomorphism.
:::

So $\mathsf{Mod}(\mathcal{O}_X)$ has enough injective objects, and left exact functors on it have right derived functors. Now there are two ways to define cohomology: with injective modules, or with injective sheaves of abelian groups. These are different sheaves. Let $X$ be one point with the ring $\mathbb{F}_p$. Then $\mathbb{F}_p$ is injective as a module over itself, but it is no injective abelian group, since it is not divisible. What the two kinds have in common is the next lemma.

::: lemma lem:shfc-injective-flasque (Injective modules are flasque) {lean="none: Mathlib has no statement that connects injective sheaves of modules with flasque sheaves"}
Each injective sheaf of modules $\mathcal{I}$ on $X$ is flasque.
:::

::: proof
Let $j : U \to X$ be the inclusion of an open set. By part 4 of @prop:shfc-extension-zero the morphism $j_!\mathcal{O}_U \to \mathcal{O}_X$ is a monomorphism. So the map
$$ \operatorname{Hom}_{\mathcal{O}_X}(\mathcal{O}_X, \mathcal{I}) \to \operatorname{Hom}_{\mathcal{O}_X}(j_!\mathcal{O}_U, \mathcal{I}) $$
is onto. By part 3, applied to $X$ and to $U$, this is the restriction map $\mathcal{I}(X) \to \mathcal{I}(U)$.
:::

::: theorem thm:shfc-compare (Two ways to compute cohomology) {lean="none: the statement compares derived functors on sheaves of modules with those on sheaves of abelian groups, which Mathlib does not have"}
Let $(X, \mathcal{O}_X)$ be a ringed space and $R = \Gamma(X, \mathcal{O}_X)$. For $\mathcal{O}_X$-modules $\mathcal{F}$ let $H^i_{\mathrm{mod}}(X, \mathcal{F})$ be the right derived functors of $\Gamma(X, -) : \mathsf{Mod}(\mathcal{O}_X) \to \mathsf{Mod}_R$.

1. The abelian group of the $R$-module $H^i_{\mathrm{mod}}(X, \mathcal{F})$ is naturally isomorphic to the [[sheaf-cohomology|sheaf cohomology]] $H^i(X, \mathcal{F})$. These isomorphisms commute with the connecting maps, and they are the identity for $i = 0$.
2. With the structure of an $R$-module from part 1, the maps $H^i(X, \mathcal{F}) \to H^i(X, \mathcal{G})$ of a morphism of $\mathcal{O}_X$-modules are $R$-linear. So are the connecting maps of a short exact sequence of $\mathcal{O}_X$-modules. An element $a \in R$ acts on $H^i(X, \mathcal{F})$ as the map that is induced by $a : \mathcal{F} \to \mathcal{F}$.
3. Let $\mathcal{F} \to \mathcal{G}^\bullet$ be a resolution by $\mathcal{O}_X$-modules that are flasque. Then $H^i(X, \mathcal{F})$ is the $R$-module $H^i(\Gamma(X, \mathcal{G}^\bullet))$.
:::

::: proof
1. Let $\varphi : \mathsf{Mod}(\mathcal{O}_X) \to \mathsf{Sh}(X, \mathsf{Ab})$ and $\psi : \mathsf{Mod}_R \to \mathsf{Ab}$ be the functors that forget the module structure. Both are exact, the first by @prop:qcoh-abelian. We use @prop:drvf-exact-composite twice. First $\psi$ is exact, so $\psi H^i_{\mathrm{mod}}(X, -)$ is the derived functor of $\mathcal{F} \mapsto \psi\Gamma(X, \mathcal{F}) = \Gamma(X, \varphi\mathcal{F})$. Second, $\varphi$ is exact, and it sends injective modules to flasque sheaves (@lem:shfc-injective-flasque). These are acyclic (@thm:drvf-flasque). So the derived functor of $\mathcal{F} \mapsto \Gamma(X, \varphi\mathcal{F})$ is $H^i(X, \varphi\mathcal{F})$.
2. The functors $H^i_{\mathrm{mod}}$ and their connecting maps have values in $R$-modules and $R$-linear maps. For the last claim let $\mathcal{F} \to \mathcal{I}^\bullet$ be an injective resolution in $\mathsf{Mod}(\mathcal{O}_X)$. The multiplication by $a$ on all $\mathcal{I}^n$ is a morphism of complexes that extends $a : \mathcal{F} \to \mathcal{F}$. On $\Gamma(X, \mathcal{I}^\bullet)$ it is the action of $a$.
3. By part 1 the sheaves $\mathcal{G}^n$ are acyclic for $\Gamma(X, -) : \mathsf{Mod}(\mathcal{O}_X) \to \mathsf{Mod}_R$. So @thm:drvf-acyclic applies to this functor.
:::

From now on we write $H^i(X, \mathcal{F})$ for both. For an open set $U$ the group $H^i(U, \mathcal{F})$ is a module over $\Gamma(U, \mathcal{O}_X)$. For $V \subseteq U$ the restriction $H^i(U, \mathcal{F}) \to H^i(V, \mathcal{F})$ is linear over $\Gamma(U, \mathcal{O}_X)$. You see this on a resolution by flasque modules, where it is the restriction of sections. In particular, for a scheme $X$ over a field $k$ all these groups are vector spaces over $k$, and all maps of the long exact sequences are $k$-linear.

One consequence is used again and again. If $a \in \Gamma(X, \mathcal{O}_X)$ satisfies $a\mathcal{F} = 0$, then $aH^i(X, \mathcal{F}) = 0$ for all $i$. In the sequence @eq:shfc-two-long all maps are $k$-linear, so it makes sense to count dimensions there.

::: check chk:shfc-modules
1. Let $X = \operatorname{Spec} R$ for a discrete valuation ring $R$ with the field of fractions $K$, and let $U = \{\eta\}$. Write the sheaves $\mathcal{O}_X$, $j_!\mathcal{O}_U$ and $j_\ast\mathcal{O}_U$ as homomorphisms $A_s \to A_\eta$. Which of them are flasque?
2. Let $U$ and $V$ be open sets with $U \cap V = \varnothing$. Compute $\operatorname{Hom}(j_!\mathcal{O}_U, i_!\mathcal{O}_V)$ for the inclusions $j$ of $U$ and $i$ of $V$.
3. Let $n \geq 1$ be an integer and let $\mathcal{F}$ be a sheaf of abelian groups with $n\mathcal{F} = 0$. Show in two ways that $n$ kills every $H^i(X, \mathcal{F})$.
4. Where does the proof of @lem:shfc-injective-flasque use $\mathcal{O}_X$-modules of the form $j_!\mathcal{O}_U$ that need not be quasi-coherent?
:::
