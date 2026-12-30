---
title: Sets inside the realizability topos
---

The category of sets sits inside $\mathsf{RT}(\mathbb{A})$ as the sheaves for double negation. Yet $\mathsf{RT}(\mathbb{A})$ is not a Grothendieck topos: it lacks large sums. As before, $\mathbb{A}$ is a nontrivial partial combinatory algebra.

For an object $(X, \delta)$ let $X^+ = \{ x : E(x) \ne \varnothing \}$, and let $x \sim x'$ when $\delta(x, x') \ne \varnothing$. This is an equivalence relation on $X^+$, and we put $q(X, \delta) = X^+ / {\sim}$. For a set $Y$ we write $\nabla Y$ also for the object $I(\nabla Y)$, whose equality is $\mathbb{A}$ on the diagonal and $\varnothing$ off it.

::: lemma lem:eftp-global (Maps into a constant object) {lean="none: this chapter has no Lean ties"}
For each object $X$ and set $Y$, maps $X \to \nabla Y$ in $\mathsf{RT}(\mathbb{A})$ correspond to functions $q X \to Y$, naturally in $X$ and $Y$. So $q$ is a functor and a left adjoint of $\nabla$. Also $q \nabla Y = Y$, and the counit is the identity.
:::

::: proof
Let $F : X \to \nabla Y$ be functional. Single-valuedness says that $F(x, y)$ and $F(x, y')$ are both nonempty only if $y = y'$. Totality gives, for $x \in X^+$, some $y$ with $F(x, y) \ne \varnothing$. Extensionality moves this along $\sim$. So $F$ gives a function $g : q X \to Y$ with $F(x, y) \ne \varnothing$ exactly when $x \in X^+$ and $y = g[x]$.

Conversely, for $g : q X \to Y$ let $F_g(x, y) = E(x)$ if $x \in X^+$ and $y = g[x]$, and $\varnothing$ if not. This is functional: $\lambda^* a . \, \mathsf{p} \, a \, a$ realizes strictness, a realizer of $\delta(x, x') \vdash E(x)$ gives extensionality, $\mathsf{k} \, \mathsf{k}$ realizes single-valuedness, and $\mathsf{i}$ realizes totality. The function of $F_g$ is $g$. If $F$ gives $g$, then strictness realizes $F \vdash F_g$, and totality realizes $F_g \vdash F$, since $\exists y \, F(x, y)$ is $F(x, g[x])$. So the two passages are inverse. Composites act on nonempty cells as composites of functions, which gives naturality. Finally, $\nabla Y$ has $E(y) = \mathbb{A}$ and the diagonal equality, so $q \nabla Y = Y$.
:::

By @thm:adj-reflective, $\nabla : \mathsf{Set} \to \mathsf{RT}(\mathbb{A})$ is full and faithful. The functor $q$ forgets the realizers and keeps only which elements exist and which are equal.

::: theorem thm:eftp-double-negation (Sets are the double negation sheaves) {lean="none: this chapter has no Lean ties"}
An object of $\mathsf{RT}(\mathbb{A})$ is a sheaf for the topology $\neg\neg$ exactly when it is iso to $\nabla Y$ for a set $Y$. So $\nabla$ is an equivalence of $\mathsf{Set}$ with $\mathsf{Sh}_{\neg\neg}(\mathsf{RT}(\mathbb{A}))$, and the associated sheaf functor is iso to $\nabla q$.
:::

::: proof
*Dense monos.* Let $m_\phi$ be a subobject of $(X, \delta)$. By @lem:eftp-logic its closure is $E \wedge \neg\neg\phi$. So $m_\phi$ is dense exactly when $E \vdash \neg\neg\phi$, that is, when $\phi(x) \ne \varnothing$ for each $x \in X^+$. Then $X_\phi$ has the same elements that exist and the same equal pairs as $X$, so $q(m_\phi)$ is the identity of $q X$.

*Each $\nabla Y$ is a sheaf.* Let $m_\phi$ be dense in $X$. By @lem:eftp-global and naturality, restriction of maps $X \to \nabla Y$ along $m_\phi$ is composition of functions $q X \to Y$ with $q(m_\phi)$, which is the identity. So restriction is a bijection, as @def:lawt-sheaf asks.

*Each sheaf is iso to some $\nabla Y$.* Let $F$ be a sheaf. It is separated, so by @prop:eftp-assemblies-embed $F \cong I A$ for an assembly $A$. Let $\iota : I A \to \nabla |A|$ be $I$ of the identity function. It is a mono by part 1 of @lem:eftp-subobjects, since $F_\iota(a, b) \wedge F_\iota(a', b)$ is empty unless $a = a' = b$. It is dense, since its predicate $E_A(a)$ is nonempty for each $a$. As $I A$ is a sheaf, the identity of $I A$ extends along $\iota$ to some $r$ with $r \iota = 1$. Then $\iota r$ and $1$ agree on the dense $\iota$, and $\nabla |A|$ is a sheaf, so $\iota r = 1$. Thus $\iota$ is an iso.

So $\nabla$ is full and faithful with image the sheaves, up to iso. That makes it an equivalence onto $\mathsf{Sh}_{\neg\neg}(\mathsf{RT}(\mathbb{A}))$. Both $q$ and the associated sheaf functor of @thm:lawt-associated-sheaf are left adjoints of this inclusion, up to the equivalence. By @thm:adj-unique they are iso. No step uses the axiom of choice.
:::

By @thm:lawt-double-negation the sheaves form a Boolean topos, which agrees with $\mathsf{Set}$. By @prop:lawt-dense the subtopos is dense, since $\neg\neg$ is the largest dense topology. So $\mathsf{Set}$ is the smallest dense subtopos of $\mathsf{RT}(\mathbb{A})$. The realizers live in the part of $\mathsf{RT}(\mathbb{A})$ that double negation erases.

::: proposition prop:eftp-not-grothendieck (Not a Grothendieck topos) {lean="none: this chapter has no Lean ties"}
The family of $\mathcal{P}(\mathbb{A})$ copies of $1$ has no sum in $\mathsf{RT}(\mathbb{A})$. So $\mathsf{RT}(\mathbb{A})$ is not a Grothendieck topos.
:::

::: proof
Let $J = \mathcal{P}(\mathbb{A})$, and assume that $S$ with maps $\iota_j : 1 \to S$ is a sum of the copies of $1$. The functor $S \times {-}$ has a right adjoint by @thm:etop-ccc, so it keeps sums, by the dual of @thm:adj-preserves-limits. Applied twice, this makes $S \times S$ a sum of copies of $1$, with the maps $(\iota_i, \iota_j)$ for $(i, j) \in J \times J$.

Let $2 = I(2)$ for the assembly $2$ of @sec:eftp-assemblies. Its two points come from the elements $0$ and $1$. By the universal property there is $D : S \times S \to 2$ with $D (\iota_i, \iota_j)$ the point $0$ if $i = j$ and the point $1$ if not. Let $D$ also denote a functional relation for it, with $s$ realizing strictness and $t$ realizing totality.

Write $S = (X, \delta)$. The relation of $\iota_j$ is nonempty at some $x$, by totality. For each $j \in J$ choose such an $x_j$ and some $e_j \in E(x_j)$, by strictness; this uses the axiom of choice in the metatheory. Then $D((x_i, x_j), b) \ne \varnothing$ only for the point $b$ of $D (\iota_i, \iota_j)$, since the relation of $D (\iota_i, \iota_j)$ is nonempty at $b$ whenever $D((x_i, x_j), b)$ is. The element $t \, (\mathsf{p} \, e_i \, e_j)$ realizes $D((x_i, x_j), b)$ for some $b$. So $s$ sends it to a pair whose second part realizes $E_2(b)$. Thus $c = \lambda^* u . \, \mathsf{p}_1 (s \, (t \, u))$ has
$$ c \, (\mathsf{p} \, e_i \, e_j) = \mathsf{tt} \text{ if } i = j , \qquad c \, (\mathsf{p} \, e_i \, e_j) = \mathsf{ff} \text{ if } i \ne j . $$
If $e_i = e_j$ for $i \ne j$, then $\mathsf{tt} = c \, (\mathsf{p} \, e_i \, e_i) = c \, (\mathsf{p} \, e_i \, e_j) = \mathsf{ff}$, against @lem:eftp-nontrivial. So $j \mapsto e_j$ is an injection $\mathcal{P}(\mathbb{A}) \to \mathbb{A}$, against Cantor's theorem.

A Grothendieck topos is equivalent to some $\mathsf{Sh}(C, J)$ by @def:shfs-grothendieck-topos, and that category has all small sums by @prop:gira-sums. An equivalence keeps sums. So $\mathsf{RT}(\mathbb{A})$ is not a Grothendieck topos.
:::

The proof uses only two facts about $J$: it is larger than $\mathbb{A}$, and its equality is a function $J \times J \to \{0, 1\}$. So the obstacle is size, and it holds for the graph model as well as for $\mathcal{K}_1$.

::: check chk:eftp-sets-inside
Compute $q N$, $q U$, $q \nabla Y$ and $q \Omega$. Then explain why $N \to \nabla \mathbb{N}$, the map of @ex:eftp-nabla-not-iso, becomes an iso after $q$.
:::
