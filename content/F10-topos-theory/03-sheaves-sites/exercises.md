---
title: Exercises
---

::: exercise exr:shfs-one-step-glue {level=1}
On the discrete space $X = \{p, q\}$, let $P(\varnothing) = \{0, 1\}$, and let $P$ have one element at $\{p\}$, at $\{q\}$ and at $X$. Show that $P$ is not separated and that $P^+$ is a sheaf.
:::

::: exercise exr:shfs-chain-two {level=1}
Let $\mathcal{C}$ be the chain $0 < 1$, and let $P$ be a presheaf with $P(0) = \{a, b\}$, $P(1) = \{u, v, w\}$ and the restriction $u, v \mapsto a$, $w \mapsto b$. For each of the four topologies $J_X$ of @thm:gtop-finite-poset, find $\mathbf{a} P$ and its sizes at $(0, 1)$.
:::

::: exercise exr:shfs-epi-extreme {level=1}
Find the epis of sheaves for the trivial topology and for the topology in which every sieve covers.
:::

::: exercise exr:shfs-closed-all {level=1}
Let every sieve cover. Find the closed sieves and the sheaf $\Omega_J$. Compare with the sheaves of @exr:gtop-all-cover.
:::

::: exercise exr:shfs-irreducible {level=2}
Let $X$ be a space and $A$ a set with at least two elements. Let $P(U) = A$ for each nonempty open $U$, let $P(\varnothing)$ have one element, and let the restrictions between nonempty sets be identities. Show that $P$ is separated. Show that $P$ is a sheaf if and only if any two nonempty open sets of $X$ meet. What goes wrong if $P(\varnothing) = A$?
:::

::: exercise exr:shfs-roots-of-unity {level=2}
On the Zariski site, let $\mu_2(R) = \{ x \in R : x^2 = 1 \}$, and let $U(R)$ be the set of units, as in @exr:gtop-units. Show that $\mu_2$ is representable, so a sheaf. Use the ring $\mathbb{F}_3 = \mathbb{Z}/(3)$ to show that $u \mapsto u^2$ is not an epi $U \to U$ of sheaves.
:::

::: exercise exr:shfs-connected-sum {level=2}
Let $F$ and $G$ be sheaves on a space $X$. For open $U$ let $Q(U)$ be the set of the triples $(V, s, t)$ with $V$ open and closed in $U$, $s \in F(V)$ and $t \in G(U \setminus V)$. Show that $Q$ is the coproduct of $F$ and $G$ in $\mathsf{Sh}(X)$. Deduce that its global sections are $F(X) \sqcup G(X)$ if $X$ is connected and not empty.
:::

::: exercise exr:shfs-omega-two-points {level=2}
For each of the three topologies on the set $\{p, q\}$ up to homeomorphism (discrete, Sierpiński and indiscrete), find the number of elements of $\Omega_J$ at each open set.
:::

::: exercise exr:shfs-square-roots {level=2}
On the circle $S^1 \subseteq \mathbb{C}$, let $F(U)$ be the set of the continuous maps $g \colon U \to \mathbb{C}$ with $g(z)^2 = z$ for each $z \in U$. Show that $F$ is a sheaf, that $F \to 1$ is an epi of sheaves, and that $F(S^1)$ is empty.
:::

::: exercise exr:shfs-finite-space {level=2}
Let $X$ be a finite space. For $x \in X$ let $U_x$ be the intersection of the open sets that contain $x$. Show that the sets $U_x$ form a base, and that the induced topology on the full subposet of $\mathsf{Open}(X)$ that they form is the trivial topology. Deduce that $\mathsf{Sh}(X)$ is equivalent to the presheaves on a finite poset. Find this poset for the Sierpiński space.
:::

::: exercise exr:shfs-nonempty-fininj {level=2}
Let $\mathcal{C}$ be the full subcategory of $\mathsf{FinInj}^{\mathrm{op}}$ on the nonempty finite sets, as in @ex:gtop-fininj.

1. Show that $\mathcal{C}$ has no terminal object.
2. Show that $\mathcal{C}$ satisfies the condition on squares.
3. Find the terminal object of $\mathsf{Sh}(\mathcal{C}, J)$ for the atomic topology $J$, and show that it is not representable.
4. Show that $\mathsf{Sh}(\mathcal{C}, J)$ is equivalent to $\mathsf{Sh}(\mathsf{FinInj}^{\mathrm{op}}, J)$, and find the sheaf that corresponds to the terminal sheaf.
:::

::: exercise exr:shfs-padic {level=2}
Give the additive group $\mathbb{Z}$ the $p$-adic topology, in which the cosets of the subgroups $p^j \mathbb{Z}$ form a base. Find the open subgroups and the transitive continuous $\mathbb{Z}$-sets. Describe a continuous $\mathbb{Z}$-set as a set with a permutation. Count the arrows from $\mathbb{Z}/p^j$ to $\mathbb{Z}/p^i$ in $\mathcal{O}_{\mathbb{Z}}$.
:::

::: exercise exr:shfs-groupoid {level=2}
Let $J$ be a topology on a small groupoid $\mathcal{C}$. Show that $P^+$ is a sheaf for each presheaf $P$, so that one step is always enough. Describe $\mathbf{a} P$.
:::

::: exercise exr:shfs-lean-epi {level=2 lean=true}
In Lean with Mathlib, prove that a map $\varphi$ of sheaves of types is an epi if, for each element $s$ at each object, the sieve `Presheaf.imageSieve φ.hom s` covers. Use the theorem `Sheaf.epi_of_isLocallySurjective'` of the file `Sites/LocallySurjective`.
:::

::: exercise exr:shfs-image {level=3}
Let $\varphi \colon F \to G$ be a map of sheaves, and let $\varphi(F) \subseteq G$ be its image at each stage.

1. Show that $\varphi$ factors as $F \to \overline{\varphi(F)} \to G$, an epi followed by a mono, and that $\overline{\varphi(F)}$ is the smallest subsheaf of $G$ through which $\varphi$ factors.
2. Let $u_1, u_2 \colon G \to Q$ be the two maps into the pushout $Q$ of $\varphi$ with itself in $\mathsf{Sh}(\mathcal{C}, J)$. Show that their equalizer is $\overline{\varphi(F)}$.
:::

::: exercise exr:shfs-products {level=3}
Let $\mathcal{C}$ be the poset $\mathbb{N}$ with the reversed order, so that there is an arrow $n \to m$ if $n \ge m$.

1. Show that $\mathcal{C}$ satisfies the condition on squares. For its atomic topology, show that $\mathbf{a} P(m) \cong \operatorname{colim}_{k} P(k)$ for each $m$, and that $F \mapsto F(0)$ is an equivalence $\mathsf{Sh}(\mathcal{C}, J) \to \mathsf{Set}$.
2. For $i \in \mathbb{N}$ let $P_i(n) = \{0, 1\}$ if $n < i$, and let $P_i(n)$ have one element if $n \ge i$. Show that $\prod_i \mathbf{a} P_i$ has one element at each stage, and that $\mathbf{a} \bigl( \prod_i P_i \bigr)$ does not.
:::

::: exercise exr:shfs-not-full {level=3}
Let $\mathcal{C}$ be the group $\mathbb{Z}/2$ as a category with one object, with the trivial topology. Let $\mathcal{D}$ have the same object and only its identity arrow. Define $\mathcal{D}_c$ and $J_{\mathcal{D}}$ by the formulas of @def:shfs-dense-subsite. Show that $\mathcal{D}_c$ covers, that $J_{\mathcal{D}}$ is a topology, and that restriction $\mathsf{Sh}(\mathcal{C}, J) \to \mathsf{Sh}(\mathcal{D}, J_{\mathcal{D}})$ is not an equivalence. Which of the two facts before @thm:shfs-comparison fails?
:::

::: exercise exr:shfs-one-step {level=4}
This exercise builds $\mathbf{a} P$ in one step. Let $P$ be a presheaf on a site $(\mathcal{C}, J)$. Say that $x, x' \in P(d)$ are *locally equal* if they agree on a covering sieve of $d$. A *local family* on $c$ is a pair $(S, x)$ of a covering sieve $S$ and elements $x_f \in P(\operatorname{dom} f)$ for $f \in S$, such that $x_f \cdot g$ and $x_{fg}$ are locally equal for all $f \in S$ and all $g$. Let $(S, x) \approx (R, y)$ if $x_f$ and $y_f$ are locally equal for each $f$ in some covering sieve $T \subseteq S \cap R$. Let $L(c)$ be the set of the classes.

1. Show that $\approx$ is an equivalence relation, and that $[S, x] \cdot h = [h^* S, (x_{hg})_g]$ makes $L$ a presheaf.
2. Show that $\lambda [S, x] = [S, (\eta(x_f))_f]$ is a well defined map $L \to P^{++}$.
3. Show that $\lambda$ is a bijection at each stage. For surjectivity, write an element of $P^{++}(c)$ as $[S, z]$ with $z_f = [R_f, w^f]$, and choose for each $h$ in $T = \{ fg : f \in S, g \in R_f \}$ one such factorization $h = fg$.

The sieves on which two members are locally equal act as a second level of covers. Hypercoverings (Tag 01FX of the Stacks project [@stacksproject2026]) extend this idea to all degrees.
:::

## Talk about it

1. *Teach it.* Explain to a friend why sheafification takes two steps. Use the presheaf of @ex:shfs-two-points, and say which fault each step repairs.
2. An epi of sheaves need not be surjective at each stage. Is the word "surjective" wrong for sheaves, or do the stages mislead? Discuss with the exponential map of @ex:shfs-exp and the square roots of @exr:shfs-square-roots.
3. Project: extend the package `examples/F10/sheafify` to compute the exponential $F^P$ of two finite sheaves by the formula of @prop:shfs-exponential. Check on the four topologies of the graph site that it is a sheaf and that it has the universal property.
