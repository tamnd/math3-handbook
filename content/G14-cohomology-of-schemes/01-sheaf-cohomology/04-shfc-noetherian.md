---
title: Direct limits on a Noetherian space
---

Many sheaves are unions of small pieces. A [[quasi-coherent-sheaf|quasi-coherent sheaf]] on a Noetherian scheme is the union of its coherent submodules, and any sheaf of groups is the union of the subsheaves that finitely many sections generate. Can you compute the cohomology of the union from the pieces? On a [[noetherian-space|Noetherian space]] you can. The proof needs a resolution that is a functor, so we build this first.

## A resolution without choices

An injective resolution needs choices, and it does not move with the sheaf. Godement found a flasque resolution with no choice at all [@godement1958].

For a sheaf $\mathcal{F}$ on a space $X$ the **sheaf of discontinuous sections** $\mathcal{C}^0(\mathcal{F})$ has the sections
$$ \mathcal{C}^0(\mathcal{F})(V) = \prod_{x \in V} \mathcal{F}_x , $$ {#eq:shfc-discontinuous}
and the restriction maps forget the factors outside the smaller set. A section over $V$ is any family of germs, one for each point of $V$, with no condition between different points. In the notation of Section 1.2 it is $\prod_{x \in X} x_\ast\mathcal{F}_x$. A section $s \in \mathcal{F}(V)$ gives the family $(s_x)_{x \in V}$ of its germs. This is a morphism $\mathcal{F} \to \mathcal{C}^0(\mathcal{F})$, and it is a monomorphism since a section with all germs $0$ is $0$.

Now repeat this. Let $\mathcal{Z}^1$ be the cokernel of $\mathcal{F} \to \mathcal{C}^0(\mathcal{F})$, and let $\mathcal{C}^1(\mathcal{F}) = \mathcal{C}^0(\mathcal{Z}^1)$. Let $\mathcal{Z}^2$ be the cokernel of $\mathcal{Z}^1 \to \mathcal{C}^1(\mathcal{F})$, and so on. The result is the *Godement resolution*
$$ 0 \to \mathcal{F} \to \mathcal{C}^0(\mathcal{F}) \to \mathcal{C}^1(\mathcal{F}) \to \mathcal{C}^2(\mathcal{F}) \to \cdots . $$ {#eq:shfc-godement}

::: proposition prop:shfc-godement (The Godement resolution) {lean="none: the statement is left to a later pass, with the results that use it"}
Let $\mathcal{F}$ be a sheaf of abelian groups on a space $X$.

1. The sequence @eq:shfc-godement is exact, and all $\mathcal{C}^n(\mathcal{F})$ are flasque. So $H^i(X, \mathcal{F})$ is the cohomology of the complex $\Gamma(X, \mathcal{C}^\bullet(\mathcal{F}))$ in degree $i$.
2. A morphism $\mathcal{F} \to \mathcal{G}$ induces a morphism $\mathcal{C}^\bullet(\mathcal{F}) \to \mathcal{C}^\bullet(\mathcal{G})$ of complexes, and this is a functor. It is exact: a short exact sequence of sheaves gives a short exact sequence of the $\mathcal{C}^n$ for each $n$.
3. If $\mathcal{F}$ is a module over a sheaf of rings $\mathcal{O}_X$, then the $\mathcal{C}^n(\mathcal{F})$ are $\mathcal{O}_X$-modules and the maps are linear.
:::

::: proof
1. The sequence is exact by its construction, since each $\mathcal{Z}^n \to \mathcal{C}^n(\mathcal{F})$ is a monomorphism with the cokernel $\mathcal{Z}^{n+1}$. For $U \subseteq V$ the projection $\prod_{x \in V} \to \prod_{x \in U}$ is onto. So sheaves of the form $\mathcal{C}^0(\mathcal{G})$ are flasque, and @thm:drvf-flasque applies.
2. A morphism acts on the germs, so $\mathcal{C}^0$ is a functor and $\mathcal{F} \to \mathcal{C}^0(\mathcal{F})$ is natural. Hence the cokernel $\mathcal{Z}^1$ is a functor, and we repeat the step. Let $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ be exact. Then the stalks form exact sequences, and so do their products over the points of $V$. So $\mathcal{C}^0$ is exact on each open set. By the nine lemma, on the stalks, the cokernels $\mathcal{Z}^1$ form an exact sequence too. Induction on $n$ gives the claim.
3. A function on $V$ acts on $\mathcal{F}_x$ by its germ at $x$. All constructions keep this action.
:::

The sheaf $\mathcal{C}^0(\mathcal{F})$ is too large for a computation by hand. It serves proofs. On a finite space it is small enough for a program, and the program of this chapter uses it.

## Colimits of sheaves

Let $J$ be a small filtered category and $j \mapsto \mathcal{F}_j$ a functor from $J$ to the sheaves on $X$. The colimit $\operatorname{colim} \mathcal{F}_j$ in the category of sheaves is the sheaf associated with the presheaf $V \mapsto \operatorname{colim} \mathcal{F}_j(V)$. On a Noetherian space the second step does nothing.

::: lemma lem:shfc-colimit-sheaf (The colimit is a sheaf already) {lean="none: the statement is left to a later pass, with the results that use it"}
Let $X$ be a Noetherian space, $J$ a small filtered category and $j \mapsto \mathcal{F}_j$ a functor to the sheaves of abelian groups on $X$.

1. The presheaf $P(V) = \operatorname{colim} \mathcal{F}_j(V)$ is a sheaf. So $(\operatorname{colim} \mathcal{F}_j)(V) = \operatorname{colim} \mathcal{F}_j(V)$ for each open set $V$.
2. If all $\mathcal{F}_j$ are flasque, then $\operatorname{colim} \mathcal{F}_j$ is flasque.
:::

::: proof
1. *Finite covers.* Let $V = V_1 \cup \dots \cup V_n$ be an open cover with $n \geq 0$. The sheaf condition for $\mathcal{F}_j$ says that the sequence
$$ 0 \to \mathcal{F}_j(V) \to \bigoplus_{a} \mathcal{F}_j(V_a) \to \bigoplus_{a < b} \mathcal{F}_j(V_a \cap V_b) $$ {#eq:shfc-finite-cover}
is exact, where the last map is $(s_a) \mapsto (s_b - s_a)$. The products are finite, so they are direct sums and commute with the colimit. Filtered colimits of groups are exact (@prop:lexh-filtered). So the same sequence with $P$ is exact, and $P$ satisfies the sheaf condition for finite covers. The case $n = 0$ gives $P(\varnothing) = 0$.

   *All covers.* Let $V = \bigcup_{a \in A} V_a$. Each open subset of a Noetherian space is quasi-compact, so there is a finite set $A_0 \subseteq A$ with $V = \bigcup_{a \in A_0} V_a$. A section of $P$ over $V$ that is $0$ on all $V_a$ is $0$, by the cover with $A_0$. Let $s_a \in P(V_a)$ agree on all intersections. By the finite case there is an $s \in P(V)$ with $s|_{V_a} = s_a$ for $a \in A_0$. Let $b \in A$. On each $V_b \cap V_a$ with $a \in A_0$ the sections $s|_{V_b}$ and $s_b$ agree with $s_a$. These sets are a finite cover of $V_b$, so $s|_{V_b} = s_b$.
2. A filtered colimit of the surjective maps $\mathcal{F}_j(X) \to \mathcal{F}_j(U)$ is surjective. By part 1 it is the restriction map of the colimit.
:::

::: theorem thm:shfc-colimit (Cohomology and filtered colimits) {lean="none: the statement is left to a later pass, with the results that use it"}
Let $X$ be a Noetherian space, $J$ a small filtered category and $j \mapsto \mathcal{F}_j$ a functor to the sheaves of abelian groups on $X$. For every $i \geq 0$ the canonical map
$$ \operatorname{colim} H^i(X, \mathcal{F}_j) \to H^i(X, \operatorname{colim} \mathcal{F}_j) $$ {#eq:shfc-colimit}
is an isomorphism. In particular $H^i(X, \bigoplus_a \mathcal{F}_a) = \bigoplus_a H^i(X, \mathcal{F}_a)$ for every family of sheaves.
:::

::: proof
Let $\mathcal{F} = \operatorname{colim} \mathcal{F}_j$ and $\mathcal{G}^n = \operatorname{colim} \mathcal{C}^n(\mathcal{F}_j)$. The $\mathcal{G}^n$ exist since the Godement resolution is a functor. They are flasque by @lem:shfc-colimit-sheaf. The sequence $0 \to \mathcal{F} \to \mathcal{G}^0 \to \mathcal{G}^1 \to \cdots$ is exact, because over each open set and at each point the colimits are filtered colimits of groups. So $\mathcal{G}^\bullet$ is a flasque resolution of $\mathcal{F}$, and
$$ H^i(X, \mathcal{F}) = H^i(\Gamma(X, \mathcal{G}^\bullet)) = H^i(\operatorname{colim} \Gamma(X, \mathcal{C}^\bullet(\mathcal{F}_j))) = \operatorname{colim} H^i(X, \mathcal{F}_j) . $$
The second equality is @lem:shfc-colimit-sheaf for $V = X$, and the third is part 2 of @prop:lexh-filtered. The morphisms of resolutions $\mathcal{C}^\bullet(\mathcal{F}_j) \to \mathcal{G}^\bullet$ lie over $\mathcal{F}_j \to \mathcal{F}$, so the isomorphism is the canonical map. A direct sum is the filtered colimit of its finite partial sums, and $H^i(X, -)$ commutes with finite sums.
:::

::: example ex:shfc-rational-circle (From integers to rational numbers)
Let $X$ be the space with four points of @ex:drvf-finite-circle. It is Noetherian, and $H^1(X, \underline{\mathbb{Z}}) = \mathbb{Z}$. The constant sheaf $\underline{\mathbb{Z}[1/2]}$ is the colimit of the sequence
$$ \underline{\mathbb{Z}} \xrightarrow{\ 2\ } \underline{\mathbb{Z}} \xrightarrow{\ 2\ } \underline{\mathbb{Z}} \xrightarrow{\ 2\ } \cdots . $$ {#eq:shfc-halves}
Multiplication by $2$ on the sheaf gives multiplication by $2$ on $H^1$. So $H^1(X, \underline{\mathbb{Z}[1/2]})$ is the colimit of $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{2} \cdots$, and this is $\mathbb{Z}[1/2]$. The groups $H^0$ behave in the same way.
:::

The example is a localization. Let $X$ be a scheme whose space is Noetherian, $\mathcal{F}$ an $\mathcal{O}_X$-module and $f \in \Gamma(X, \mathcal{O}_X)$. The colimit $\mathcal{F}_f$ of $\mathcal{F} \xrightarrow{f} \mathcal{F} \xrightarrow{f} \cdots$ has $H^i(X, \mathcal{F}_f) = H^i(X, \mathcal{F})_f$, by the same steps.

The hypothesis on $X$ is needed. On the infinite discrete space $\mathbb{N}$ let $\mathcal{F}_n$ be the skyscraper sheaf $\mathbb{Z}$ at $n$. The sheaf $\bigoplus \mathcal{F}_n$ has the stalk $\mathbb{Z}$ at each point, and its global sections are the product $\prod_n \mathbb{Z}$. The direct sum of the groups $\Gamma(\mathbb{N}, \mathcal{F}_n)$ is smaller. An exercise moves this fault to $H^1$.

::: check chk:shfc-noetherian
1. Let $X = \{\eta, s\}$ be the space of @ex:shfc-two-point and $\mathcal{F} = (A_s \to A_\eta)$. Compute $\mathcal{C}^0(\mathcal{F})$ and $\mathcal{C}^1(\mathcal{F})$ as homomorphisms. When does the resolution stop with $\mathcal{C}^0(\mathcal{F})$?
2. Where does the proof of @lem:shfc-colimit-sheaf fail for the cover of $\mathbb{N}$ by its points?
3. Let $X$ be a Noetherian space and $\mathcal{F}$ a sheaf of abelian groups with $H^i(X, \mathcal{F}') = 0$ for one $i$ and all subsheaves $\mathcal{F}' \subseteq \mathcal{F}$ that finitely many sections generate. Show that $H^i(X, \mathcal{F}) = 0$.
:::
