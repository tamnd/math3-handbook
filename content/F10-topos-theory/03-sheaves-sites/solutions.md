---
title: Solutions
---

## Check yourself

::: answer chk:shfs-opening
1. No. The function $1/x$ is not bounded on $(0, 1)$. On each interval $(1/n, 1)$ with $n \ge 2$ it is bounded by $n$, and these intervals cover $(0, 1)$.
2. Yes, $[\sin x] = 0$, since $\sin$ is bounded. In $Q((0, 1))$ both $x^2$ and $x$ are bounded, so $[x^2] = 0 = [x]$. In $Q(\mathbb{R})$ the difference $x^2 - x$ is not bounded, so $[x^2] \neq [x]$.
3. An amalgamation of the empty family is any element of $P(\varnothing)$, so there are two. This is the fault of a section too many: $P$ is not separated.
:::

::: answer chk:shfs-plus
1. The empty sieve covers $c$, and $\operatorname{Match}(\varnothing, P)$ has one element. Each pair $(S, x)$ agrees with the empty pair on the empty sieve. So $P^+(c)$ has one element.
2. Here $J(c) = \{\top_c\}$. A family on $\top_c$ is $(x \cdot f)_f$ for $x = x_{1_c}$, so $\eta_c$ is surjective. Two pairs are equal only if they agree on $\top_c$, so $\eta_c$ is injective.
3. A family on $M_X$ has one value $x_\varnothing = x_{\{p\}} = x_{\{q\}}$. So the two elements are $[M_X, (0, 0, 0)]$ and $[M_X, (1, 1, 1)]$. The map $\eta_X$ sends $0$ to the first and $1$ to the second, and it is a bijection.
4. Let $fg \in T$ with $g \in S_f$, and let $k$ be an arrow into the domain of $g$. Then $gk \in S_f$, since $S_f$ is a sieve, so $fgk \in T$.
:::

::: answer chk:shfs-sheafification
1. By the first check question of Section 3.2, $P^+ = 1$. So $\mathbf{a} P = 1^+ = 1$.
2. For topology 2, only the maximal sieve covers $V$, and the least covering sieve of $E$ is $\{s, t\}$. A map that is bijective on vertices is locally surjective, since each edge of the target has its two ends in the image. It is locally injective, since two edges with the same image have the same ends. So the inclusion of the graph with two vertices and no edges into the graph with two vertices and all four edges is an example.
3. Yes. Each continuous function is bounded on a neighborhood of each point, so its restrictions along a covering sieve are bounded. The inclusion is also injective. By @prop:shfs-local-iso, $\mathbf{a} B \cong \mathbf{a} C = C$.
4. The map $\varphi$ is only locally injective. Two elements $x$ and $x'$ with $\varphi(x) = \varphi(x') = y \cdot f$ agree only on a covering sieve, and so do $\gamma(x)$ and $\gamma(x')$. Separation makes them equal, so $z_f$ is well defined.
:::

::: answer chk:shfs-structure
1. Each presheaf is a sheaf and $\mathbf{a}$ is the identity. So limits and colimits of presheaves are formed at each stage, colimits of presheaves are stable under pullback, and finite limits commute with filtered colimits at each stage.
2. Each sheaf has one element at each stage, so it is terminal. The coproduct of two sheaves and $F^P$ are both the sheaf $1$.
3. Yes. By @exr:shfs-connected-sum with $F = G = 1$, an element of $(1 \sqcup 1)(U)$ is an open and closed $V \subseteq U$. That is a locally constant map $U \to \{0, 1\}$, with the value $0$ on $V$.
:::

::: answer chk:shfs-epis
1. Only $\top_c$ covers, so $\varphi$ is locally surjective if and only if each $y$ lies in the image. The epis are the maps that are surjective at each stage.
2. Yes. An open arc $U \neq X$ is homeomorphic to an open interval. On an interval, the local logarithms of @ex:shfs-exp can be adjusted one after another by constants in $2 \pi i \mathbb{Z}$. This works because two logarithms of one function on a connected set differ by such a constant. It is not injective on any nonempty $U$, since $f$ and $f + 2 \pi i$ have the same image.
3. The map $\exp$ is not a mono, since it is not injective.
:::

::: answer chk:shfs-classifier
1. Here $f^* S$ covers only if $f^* S = \top$, that is, if $f \in S$. So $\overline{S} = S$ for each $S$, each sieve is closed, and $\Omega_J = \Omega$.
2. By @ex:shfs-closed-spaces, the closed sieves on $X$ correspond to the four open sets $W \subseteq X$: they are $\{\varnothing\}$, $\{\varnothing, \{p\}\}$, $\{\varnothing, \{q\}\}$ and $\top_X$. On $\varnothing$ only $\top_\varnothing = \{\varnothing\}$ is closed, since the empty sieve covers $\varnothing$. The empty sieve on $X$ is not closed, since its closure contains $\varnothing$.
3. At each stage, $\chi_A(*) = \{ f : * \cdot f \in \varnothing \} = \varnothing$. So $\chi_A$ is the constant map with the value $\varnothing$, the false sieve.
:::

::: answer chk:shfs-subsheaves
1. Each sieve is closed, so $\overline{A} = A$, and the join of subsheaves is their union.
2. $A \wedge B = A \cap B$ has one element at $\varnothing$ and none elsewhere. This is $\overline{\varnothing}$, the least subsheaf, since the empty sieve covers $\varnothing$. The implication $\neg A$ is the largest subsheaf $C$ with $C \wedge A = \overline{\varnothing}$, and this is $B$.
3. $\forall_\varphi(A)(c) = \{*\}$ if $A(d) = F(d)$ for each $d$ with an arrow $d \to c$, and it is empty otherwise.
:::

::: answer chk:shfs-comparison
1. For $X = \mathcal{C}$, only the maximal sieves cover, so $J_X$ is the trivial topology. The lemma says $\mathsf{PSh}(\mathcal{C}) \simeq \mathsf{PSh}(\mathcal{C})$, by the identity.
2. Yes. Each sieve contains $\varnothing$, so each sieve covers, and $\mathcal{D}_p = \varnothing$ covers. So $\mathsf{Sh}(\mathcal{C}, J_\varnothing) \simeq \mathsf{PSh}(\varnothing)$, the category with one object: each sheaf is isomorphic to $1$.
3. Yes. It is a full subposet, and each open set is the union of the open intervals inside it, so $\mathcal{D}_U$ covers $U$.
:::

::: answer chk:shfs-continuous-actions
1. The only open subgroup is $G$. So each element of $G$ acts as the identity on each continuous $G$-set, and $\mathsf{B} G \simeq \mathsf{Set}$. The site $\mathcal{O}_G$ has one object $G/G$ and one arrow, so $\mathsf{Sh}(\mathcal{O}_G, J) = \mathsf{Set}$.
2. No. A subset $A$ has an open stabilizer if and only if $A$ is finite or has a finite complement. If $G_F$ fixes $A$ for a finite $F$, then $A \setminus F$ is empty or all of $\mathbb{N}_{>0} \setminus F$, since $G_F$ moves each point outside $F$ to each other point outside $F$. The finite and the cofinite sets form the largest continuous part.
3. The arrow $k$ with the element $t$ must exist, and it needs $t^{-1} W t \subseteq V$. For $W = V \cap t V t^{-1}$ this holds, but $t^{-1} V t \subseteq V$ can fail.
:::

## Solutions

::: solution exr:shfs-one-step-glue
At $\varnothing$ the empty sieve covers. The two elements of $P(\varnothing)$ agree on it, so $P$ is not separated. Compute $P^+$ with $M_c$, as in Section 3.2. At $\varnothing$ there is one family on the empty sieve. At $\{p\}$ and at $\{q\}$, $P^+ = P$ has one element. At $X$, a family on $M_X = \{\varnothing, \{p\}, \{q\}\}$ has one value at $\{p\}$ and at $\{q\}$, and its value at $\varnothing$ is their restriction. The two restrictions agree, since both are the restriction of the one element of $P(X)$. So there is one family. Thus $P^+ = 1$, which is a sheaf. Unlike @ex:shfs-two-points, no section is missing above the extra one.
:::

::: solution exr:shfs-chain-two
By @ex:shfs-poset-dense, a sheaf for $J_X$ is fixed by its values on $X$.

1. $X = \{0, 1\}$. Only the maximal sieves cover, and $\mathbf{a} P = P$, with sizes $(2, 3)$.
2. $X = \{1\}$. The empty sieve covers $0$, and only $\top_1$ covers $1$. So $\mathbf{a} P(0)$ has one element and $\mathbf{a} P(1) = P(1)$: sizes $(1, 3)$.
3. $X = \{0\}$. The sieve $\{0\}$ covers $1$, and $\mathbf{a} P(1) = \operatorname{Match}(\{0\}, P) = P(0)$. The sheaf has $\mathbf{a} P(1) \to \mathbf{a} P(0)$ the identity of $\{a, b\}$, and $\eta_1$ sends $u, v \mapsto a$, $w \mapsto b$: sizes $(2, 2)$.
4. $X = \varnothing$. All sieves cover, and $\mathbf{a} P = 1$: sizes $(1, 1)$.

The test `TestChainTwo` of the package checks the four rows.
:::

::: solution exr:shfs-epi-extreme
For the trivial topology the sheaves are all presheaves, and by @thm:shfs-epi the epis are the locally surjective maps. Only $\top_c$ covers, so these are the maps that are surjective at each stage, as in @prop:pshf-mono-epi. If every sieve covers, each sheaf has one element at each stage. Each map of sheaves is then an isomorphism, so each map is an epi.
:::

::: solution exr:shfs-closed-all
Each $f^* S$ covers, so $\overline{S} = \top_c$ for each $S$. The only closed sieve on $c$ is $\top_c$, and $\Omega_J = 1$. This agrees with @thm:shfs-classifier: by @exr:gtop-all-cover each sheaf is $1$, and $1$ has one subsheaf.
:::

::: solution exr:shfs-irreducible
*Separated.* Let $x, x' \in P(U)$ agree on a covering sieve $S$ of $U$. If $U = \varnothing$, then $x = x'$. If $U \ne \varnothing$, some member $V$ of $S$ is not empty, and restriction to $V$ is the identity of $A$, so $x = x'$.

*Sheaf.* Let any two nonempty open sets meet, and let $S$ cover $U \neq \varnothing$. Let $(x_V)_{V \in S}$ be a matching family. For nonempty $V, V' \in S$, the set $V \cap V'$ is a nonempty member of $S$, so $x_V = x_{V \cap V'} = x_{V'}$. So all $x_V$ with $V \neq \varnothing$ are one $a \in A$, and $a \in P(U)$ is the only amalgamation. At $U = \varnothing$ each family has the one element of $P(\varnothing)$ as its only amalgamation.

Conversely, let $V_1$ and $V_2$ be nonempty disjoint open sets, and let $a \neq b$ in $A$. The sieve of the open subsets of $V_1$ or of $V_2$ covers $U = V_1 \cup V_2$. The family with the value $a$ on the nonempty subsets of $V_1$ and $b$ on those of $V_2$ is matching, since a nonempty open set does not lie in both. An amalgamation $x \in A$ restricts to $x$ on each nonempty member, so $x = a$ and $x = b$. So there is none.

If $P(\varnothing) = A$, the empty sieve covers $\varnothing$, and two elements of $A$ agree on it. So $P$ is not separated.
:::

::: solution exr:shfs-roots-of-unity
A ring map $\mathbb{Z}[x]/(x^2 - 1) \to R$ is fixed by the image of $x$, which can be any $r$ with $r^2 = 1$. So $\mu_2(R) \cong \operatorname{Hom}(\mathbb{Z}[x]/(x^2 - 1), R)$, naturally in $R$. In the site, this is the presheaf represented by $\mathbb{Z}[x]/(x^2 - 1)$, and it is a sheaf since the Zariski site is subcanonical (@thm:gtop-zariski-subcanonical).

The map $\sigma(u) = u^2$ is natural, so it is a map of sheaves $U \to U$. Suppose that it is an epi. By @thm:shfs-epi it is locally surjective. Take $R = \mathbb{F}_3$ and $u = -1$. A Zariski cover $(u_i \colon \mathbb{F}_3 \to A_i)$ has $(f_1, \dots, f_n) = \mathbb{F}_3$, so some $f_i$ is a unit and $u_i$ is an isomorphism. So each covering sieve of $\mathbb{F}_3$ contains an isomorphism, and it is maximal. Local surjectivity then says that $-1$ is a square in $\mathbb{F}_3$. The squares in $\mathbb{F}_3$ are $0$ and $1$, a contradiction. The kernel of $\sigma$, the equalizer of $\sigma$ and the constant map $1$, is $\mu_2$.
:::

::: solution exr:shfs-connected-sum
*$Q$ is a sheaf.* Restriction along $W \subseteq U$ is $(V, s, t) \mapsto (V \cap W, s|_{V \cap W}, t|_{W \setminus V})$. Let $(U_i)$ cover $U$ and let $(V_i, s_i, t_i)$ match. Then $V_i \cap U_j = V_j \cap U_i$. Let $V = \bigcup_i V_i$. Its complement in $U$ is $\bigcup_i (U_i \setminus V_i)$, which is open, so $V$ is open and closed in $U$, and $V \cap U_i = V_i$. The $s_i$ match on the cover $(V_i)$ of $V$, and the $t_i$ on the cover $(U_i \setminus V_i)$ of $U \setminus V$. Glue them to $s$ and $t$. Then $(V, s, t)$ is an amalgamation, and it is the only one, since $V$, $s$ and $t$ are fixed by their restrictions.

*$Q$ is the coproduct.* Let $P = F \sqcup G$ in presheaves, and let $\varphi \colon P \to Q$ send $s \in F(U)$ to $(U, s, *)$ and $t \in G(U)$ to $(\varnothing, *, t)$. Here $*$ is the element of $F(\varnothing)$ or $G(\varnothing)$. The map $\varphi$ is injective at each $U \neq \varnothing$. At $\varnothing$ it identifies two elements, which agree on the empty sieve. So $\varphi$ is locally injective. It is locally surjective: $(V, s, t)$ restricts to $\varphi(s)$ on $V$ and to $\varphi(t)$ on $U \setminus V$. By @prop:shfs-local-iso, $\mathbf{a} \varphi$ is an isomorphism, so $Q \cong \mathbf{a} P$, which is the coproduct by @prop:shfs-limits-colimits.

If $X$ is connected and not empty, then $V = X$ or $V = \varnothing$, and these two cases differ. So $Q(X) = F(X) \sqcup G(X)$.
:::

::: solution exr:shfs-omega-two-points
By @ex:shfs-closed-spaces, $\Omega_J(U)$ is in bijection with the open subsets of $U$. In the order $\varnothing$, $\{p\}$, $\{q\}$, $X$ the counts are:

1. discrete: $1, 2, 2, 4$;
2. Sierpiński, with the open sets $\varnothing$, $\{p\}$, $X$: $1, 2, 3$;
3. indiscrete, with the open sets $\varnothing$, $X$: $1, 2$.

The test `TestTwoPointSpaces` of the package checks these counts from @def:shfs-closed-sieve.
:::

::: solution exr:shfs-square-roots
$F$ is a subpresheaf of the sheaf of continuous functions, given by a condition at each point. A glued function satisfies the condition, so $F$ is a sheaf.

*Epi.* By @thm:shfs-epi it is enough that $F \to 1$ is locally surjective, that is, each point has an open neighborhood $V$ with $F(V) \neq \varnothing$. For $z_0 = e^{i\alpha}$ take $V = \{ e^{i\theta} : \alpha - \pi < \theta < \alpha + \pi \}$ and $g(e^{i\theta}) = e^{i\theta/2}$. This is well defined and continuous on $V$, and $g(z)^2 = z$.

*No global section.* Let $g \in F(S^1)$, and let $k(t) = g(e^{it}) e^{-it/2}$ for $t \in [0, 2\pi]$. Then $k(t)^2 = 1$, so $k$ is a continuous map into $\{1, -1\}$, and it is constant. But $k(2\pi) = g(1) e^{-i\pi} = -k(0)$, a contradiction.
:::

::: solution exr:shfs-finite-space
$U_x$ is a finite intersection of open sets, so it is open, and it is the least open set that contains $x$. An open $U$ is the union of the $U_x$ with $x \in U$. So the sets $U_x$ form a base, and the full subposet $\mathcal{D}$ on them is dense. Let $S$ be a sieve on $U_x$ in $\mathcal{D}$ whose members have the union $U_x$. Then $x \in U_y$ for some member $U_y$. So $U_x \subseteq U_y \subseteq U_x$, and $U_x \in S$. Thus only maximal sieves cover, and the induced topology is trivial. By @thm:shfs-comparison and @ex:shfs-base, $\mathsf{Sh}(X) \simeq \mathsf{PSh}(\mathcal{D})$, where $\mathcal{D}$ is a finite poset.

For the Sierpiński space with the open sets $\varnothing$, $\{p\}$, $X$, we have $U_p = \{p\}$ and $U_q = X$. So $\mathcal{D}$ is the chain $\{p\} \subset X$, and a sheaf is a map of sets $F(X) \to F(\{p\})$.
:::

::: solution exr:shfs-nonempty-fininj
1. A terminal object of $\mathcal{C}$ is a nonempty $c$ with exactly one injection $c \to d$ for each nonempty $d$. If $c$ has two elements or more, there is no injection into a set with one element. If $c$ has one element, there are two injections into a set with two elements.
2. Let $i \colon c \to d$ and $j \colon c \to e$ be injections with $c$ nonempty. The construction of @ex:gtop-fininj gives injections into a set $b$ that contains a copy of $d$, so $b$ is nonempty and lies in $\mathcal{C}$.
3. The presheaf $1$ is a sheaf for each topology: a matching family has the amalgamation $*$, and only this one. It is terminal among presheaves, so among sheaves. It is not representable. For $\lvert c \rvert \ge 2$, $\mathsf{y}(c)$ is empty at a set with one element. For $\lvert c \rvert = 1$, $\mathsf{y}(c)$ has two elements at a set with two elements. The test `TestInjOp` checks this on the sets with at most three elements. It also checks that $\mathsf{y}(c) \to 1$ is locally surjective for $\lvert c \rvert = 1$, so $1$ is a quotient of $\mathsf{y}(c)$. For $\lvert c \rvert = 1$, $\mathsf{y}(c)$ is a sheaf. Let an injection $i \colon e \to d$ lie in a nonempty sieve on $e$, and let $x_i \in d$ be its value in a matching family. The two inclusions of $d$ into $d \sqcup_e d$ agree on $e$, so they agree at $x_i$, and $x_i$ lies in $i(e)$. Its preimage in $e$ is the amalgamation, and by the squares of the topology it does not depend on $i$.
4. $\mathcal{C}$ is a full subcategory of $\mathsf{FinInj}^{\mathrm{op}}$. For the atomic topology there, $\mathcal{D}_\varnothing$ contains the arrows into $\varnothing$ from nonempty sets, so it is nonempty and covers. For $c \ne \varnothing$, $\mathcal{D}_c \ni 1_c$. So $\mathcal{C}$ is dense. A sieve $S$ in $\mathcal{C}$ covers in the induced topology if and only if $\langle S \rangle$ is nonempty, that is, if $S$ is nonempty. So the induced topology is the atomic topology of $\mathcal{C}$, and @thm:shfs-comparison gives the equivalence. In $\mathsf{FinInj}^{\mathrm{op}}$ the empty set is terminal, and $\mathsf{y}(\varnothing)$ is $1$. So the terminal sheaf on $\mathcal{C}$ is the restriction of the representable sheaf $\mathsf{y}(\varnothing)$: the site $\mathcal{C}$ lost the object that represents it.
:::

::: solution exr:shfs-padic
The sets $a + p^j \mathbb{Z}$ form a base, since two of them meet in one of them or not at all. Addition sends $(a + p^j \mathbb{Z}) + (b + p^j \mathbb{Z})$ into $a + b + p^j \mathbb{Z}$, and negation sends $a + p^j \mathbb{Z}$ to $-a + p^j \mathbb{Z}$. So $\mathbb{Z}$ is a topological group.

A subgroup is open if and only if it contains some $p^j \mathbb{Z}$. A subgroup is $n \mathbb{Z}$ with $n \ge 0$, and $n \mathbb{Z} \supseteq p^j \mathbb{Z}$ if and only if $n$ divides $p^j$. So the open subgroups are the $p^i \mathbb{Z}$ with $i \ge 0$, and the transitive continuous $\mathbb{Z}$-sets are the $\mathbb{Z}/p^i$.

A $\mathbb{Z}$-set is a set $X$ with the permutation $\sigma(x) = 1 \cdot x$. The stabilizer of $x$ is $n \mathbb{Z}$, where $n$ is the size of the orbit of $x$, or $n = 0$ if the orbit is infinite. So $X$ is continuous if and only if each orbit of $\sigma$ is finite, with a power of $p$ as its size.

The group is abelian, so the condition $g^{-1} V g \subseteq U$ of Section 3.9 is $V \subseteq U$. For $V = p^j \mathbb{Z}$ and $U = p^i \mathbb{Z}$ this holds if and only if $i \le j$. Then each coset $g + U$ gives one map. So there are $p^i$ arrows $\mathbb{Z}/p^j \to \mathbb{Z}/p^i$ if $i \le j$, and none if $i > j$.
:::

::: solution exr:shfs-groupoid
A nonempty sieve $S$ on $c$ contains some $f$, and then $1_c = f f^{-1} \in S$, so $S = \top_c$. So $J(c)$ is $\{\top_c\}$ or $\{\top_c, \varnothing\}$.

If $J(c) = \{\top_c\}$, then $P^+(c) \cong P(c)$, by the second check question of Section 3.2. If $\varnothing \in J(c)$, then each pair $(S, x)$ agrees with the empty pair on the empty sieve, so $P^+(c)$ has one element. Now $P^+$ is a sheaf. At a $c$ with $J(c) = \{\top_c\}$, each family on $\top_c$ has exactly one amalgamation in any presheaf. At a $c$ with $\varnothing \in J(c)$, the set $P^+(c)$ has one element, which is the only amalgamation of each family.

So $\mathbf{a} P \cong P^+$ by part 3 of @thm:shfs-plus. It is $P$ on the objects where the empty sieve does not cover, and it has one element on the others. These others form a union of components, since $\varnothing \in J(c)$ gives $\varnothing = f^* \varnothing \in J(d)$ for each $f \colon d \to c$. The test `TestGroupoid` checks for random presheaves on a groupoid that $P^+$ is a sheaf.
:::

::: solution exr:shfs-lean-epi
The hypothesis says that $\varphi$ is locally surjective. Mathlib packs this as the class `Sheaf.IsLocallySurjective`, whose only field is the condition on the image sieves. The theorem `Sheaf.epi_of_isLocallySurjective'` then gives the epi.

```lean
import Mathlib.CategoryTheory.Sites.LocallySurjective

open CategoryTheory

variable {C : Type*} [Category C] {J : GrothendieckTopology C}

/-- A map of sheaves of sets is an epi if each element of the target lies,
on some covering sieve, in the image. -/
example {F G : Sheaf J (Type _)} (φ : F ⟶ G)
    (h : ∀ {U : C} (s : G.obj.obj (Opposite.op U)),
      Presheaf.imageSieve φ.hom s ∈ J U) :
    Epi φ := by
  have : Sheaf.IsLocallySurjective φ := ⟨h⟩
  exact Sheaf.epi_of_isLocallySurjective' φ
```

The converse is part of `Sheaf.isLocallySurjective_iff_epi`, which asks for the class `HasSheafify J (Type w)`. In Mathlib a site need not be small, so sheafification is a hypothesis there. We checked this file with Lean and Mathlib on our test machine.
:::

::: solution exr:shfs-image
1. Let $I = \overline{\varphi(F)}$. By @prop:shfs-subsheaves it is a subsheaf, and it contains $\varphi(F)$, so $\varphi$ factors through it. The inclusion $I \to G$ is injective, so it is a mono by @thm:shfs-epi. The map $F \to I$ is locally surjective: for $y \in I(c)$ the sieve $\{ f : y \cdot f \in \varphi(F) \}$ covers by the definition of the closure. So it is an epi by @thm:shfs-epi. If $\varphi$ factors through a subsheaf $B$, then $\varphi(F) \subseteq B$, and $I \subseteq B$ since $I$ is the smallest subsheaf that contains $\varphi(F)$.
2. By @prop:shfs-limits-colimits the pushout in sheaves is $\mathbf{a}$ of the pushout in presheaves. Its maps are $\eta \iota_1$ and $\eta \iota_2$, since $\eta \iota_k = \mathbf{a}(\iota_k) \, \eta_G$ and $\eta_G$ is an isomorphism. At each stage the pushout of sets $G(c) \sqcup_{F(c)} G(c)$ identifies $\iota_1 \varphi(x)$ with $\iota_2 \varphi(x)$. This is the pushout $G(c) \sqcup_{A(c)} G(c)$ along the inclusion of $A = \varphi(F)$. So $Q = \mathbf{a}(G \sqcup_A G)$, and the maps are those of @lem:shfs-glue-two. Equalizers of sheaves are formed at each stage, and the lemma says that $u_1(y) = u_2(y)$ if and only if $\{ f : y \cdot f \in A \}$ covers $c$. That is $y \in \overline{A}$.

So the two ways give the same subsheaf: the image is the closure of the image at each stage, and it is the equalizer of the two maps into the pushout.
:::

::: solution exr:shfs-products
1. For $n \ge m$ and $n' \ge m$, the element $\max(n, n')$ completes the square. A sieve on $m$ is a set $S$ of $n \ge m$ with $n \in S$ and $n' \ge n$ implying $n' \in S$. So a nonempty sieve is $S_k = \{ n : n \ge k \}$ for $k = \min S$. A matching family on $S_k$ is fixed by its value at $k$, so $\operatorname{Match}(S_k, P) \cong P(k)$. The covering sieves of $m$, in reverse inclusion, form the chain $S_m \supseteq S_{m+1} \supseteq \cdots$. So
$$ P^+(m) \cong \operatorname*{colim}_{k \ge m} P(k) = \operatorname*{colim}_k P(k) , $$
the colimit of the sequence $P(0) \to P(1) \to \cdots$ of restrictions. Restriction from $P^+(m)$ to $P^+(n)$ is the identity of this colimit. A presheaf $F$ is a sheaf if and only if restriction $F(m) \to F(k)$ is bijective for all $k \ge m$, since an amalgamation on $S_k$ is an $x \in F(m)$ with a given restriction to $F(k)$. So $P^+$ is a sheaf, and $\mathbf{a} P \cong P^+$ by part 3 of @thm:shfs-plus. A sheaf is isomorphic to the constant presheaf with the value $F(0)$, and a map of sheaves is fixed by its component at $0$. So $F \mapsto F(0)$ is an equivalence.
2. The sequence of $P_i$ ends in one element, so $\mathbf{a} P_i \cong 1$, and $\prod_i \mathbf{a} P_i = 1$ by @prop:shfs-limits-colimits. Now let $P = \prod_i P_i$, a product at each stage. Then $P(n)$ is the set of the sequences $(x_i)_{i > n}$ with $x_i \in \{0, 1\}$, and restriction to $P(n')$ drops the terms with $i \le n'$. By part 1, $\mathbf{a} P(0)$ is the set of the sequences in $\{0, 1\}$ modulo equality from some index on. This set is infinite: the sequences that are $1$ exactly at the multiples of $k$, for $k \ge 1$, are pairwise different modulo this relation. So $\mathbf{a}$ does not preserve this product.
:::

::: solution exr:shfs-not-full
Let $\sigma$ be the arrow of $\mathcal{C}$ that is not the identity. Each arrow of $\mathcal{C}$ has its domain in $\mathcal{D}$, so $\mathcal{D}_c = \top_c$, which covers. The sieves of $\mathcal{D}$ on its object are $\varnothing$ and $\{1\}$. We have $\langle \{1\} \rangle = \{1, \sigma\} = \top$, which covers, and $\langle \varnothing \rangle = \varnothing$, which does not. So $J_{\mathcal{D}}$ is the trivial topology of $\mathcal{D}$.

The sheaves on $\mathcal{C}$ are the sets with an action of $\mathbb{Z}/2$, and the sheaves on $\mathcal{D}$ are the sets. Restriction forgets the action. It is not full. Let $X = \{0, 1\}$ with $\sigma$ the swap. A map of $\mathbb{Z}/2$-sets $1 \to X$ is a fixed point, and $X$ has none. In sets there are two maps $1 \to X$. So restriction is not an equivalence.

Fact 1 holds, but fact 2 fails: for $S = \{1\}$, the set $\langle S \rangle_{\mathcal{D}}$ of the arrows of $\langle S \rangle$ with domain in $\mathcal{D}$ is $\{1, \sigma\} \neq S$. The proof of the lemma uses fact 2, and the fullness of $\mathcal{D}$, in each step.
:::

::: solution exr:shfs-one-step
We use two facts on $\eta \colon P \to P^+$. First, $\eta(x) = \eta(x')$ if and only if $x$ and $x'$ are locally equal, by part 2 of @lem:shfs-plus-presheaf with $S = R = \top$. Second, if $z = [R, w] \in P^+(d)$ and $g \in R$, then $z \cdot g = \eta(w_g)$, by part 3 of the same lemma. Local equality is an equivalence relation, since two covering sieves meet in a covering sieve (@prop:gtop-saturation).

1. The relation $\approx$ is reflexive with $T = S$ and symmetric. If $T_1$ gives $(S, x) \approx (R, y)$ and $T_2$ gives $(R, y) \approx (Q, z)$, then $T_1 \cap T_2$ covers and gives $(S, x) \approx (Q, z)$. For $h \colon d \to c$, the pair $(h^* S, (x_{hg})_g)$ is a local family, since $hg \in S$ for $g \in h^* S$. If $T$ gives $(S, x) \approx (R, y)$, then $h^* T$ gives the relation for the restrictions. So restriction is well defined, and $([S, x] \cdot h) \cdot h' = [S, x] \cdot hh'$ holds, since $(hh')^* S = h'^* h^* S$.
2. By naturality and the first fact, $\eta(x_f) \cdot g = \eta(x_f \cdot g) = \eta(x_{fg})$. So $(\eta(x_f))_{f \in S}$ is a matching family for $P^+$, and $\lambda [S, x]$ lies in $P^{++}(c)$. If $T$ gives $(S, x) \approx (R, y)$, then $\eta(x_f) = \eta(y_f)$ for $f \in T$, so the two images are equal in $P^{++}(c)$. The map $\lambda$ commutes with restriction, by the formulas for restriction in $L$ and in $P^{++}$.
3. *Injective.* Let $\lambda [S, x] = \lambda [R, y]$. Then there is a covering $T \subseteq S \cap R$ with $\eta(x_f) = \eta(y_f)$ for $f \in T$. By the first fact, $x_f$ and $y_f$ are locally equal for $f \in T$, so $(S, x) \approx (R, y)$.

   *Surjective.* Let $[S, z] \in P^{++}(c)$, and write $z_f = [R_f, w^f]$ for $f \in S$. The sieve $T$ covers $c$ by part 3 of @prop:gtop-saturation, and $T \subseteq S$. For $h \in T$ choose $h = f_h g_h$ with $f_h \in S$ and $g_h \in R_{f_h}$, and let $x_h = w^{f_h}_{g_h}$. Let $h = fg$ be any factorization with $f \in S$ and $g \in R_f$. By the second fact and the matching of $z$, $\eta(w^f_g) = z_f \cdot g = z_h$. In particular $\eta(x_h) = z_h$, so $x_h$ and $w^f_g$ are locally equal.

   The pair $(T, x)$ is a local family. Let $h \in T$ and let $k$ be an arrow into the domain of $h$. Then $hk = f_h (g_h k)$ with $g_h k \in R_{f_h}$. So $x_{hk}$ is locally equal to $w^{f_h}_{g_h k} = w^{f_h}_{g_h} \cdot k = x_h \cdot k$. Finally $\lambda [T, x] = [T, (z_h)_{h \in T}] = [S, z]$, since the two families agree on $T$.

So $\lambda$ is an isomorphism $L \cong P^{++} = \mathbf{a} P$. The choices in the surjectivity step do not matter, since local families allow local equality on overlaps.
:::
