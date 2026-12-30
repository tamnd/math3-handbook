---
title: Three families of classifying toposes
---

The syntactic site is large and hard to see. For many theories a smaller site gives the same topos, by the uniqueness part of @thm:clto-classifying-topos. This section treats algebraic theories, local rings, and the theory of a site.

## Algebraic theories

A theory is *algebraic* if it has one sort, no relation symbols, and only axioms $\top \vdash_{\vec{x}} s = t$. Its models in $\mathsf{Set}$ form a category $\mathbb{T}\text{-}\mathsf{mod}$. Let $F(n)$ be the free model on $x_1, \dots, x_n$, the terms modulo the provable equations. A model is *finitely presented* if it is isomorphic to a model $\langle \vec{x} \mid \vec{s} = \vec{t} \rangle = F(n)/{\sim}$, for finitely many equations $s_i = t_i$, where $\sim$ is the congruence that they generate. We take these presentations as the objects of $\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}}$. In it, $F(n)$ is the sum of $n$ copies of $F(1)$, and $\langle \vec{x} \mid \vec{s} = \vec{t} \rangle$ is the coequalizer of the two maps $F(k) \rightrightarrows F(n)$ that send $y_i$ to $s_i$ and to $t_i$. So $\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}}$ has finite colimits. For rings this category is $\mathsf{CRing}_{\mathrm{fp}}$.

::: theorem thm:clto-algebraic (Classifying toposes of algebraic theories) {lean="none: this chapter has no Lean ties"}
Let $\mathbb{T}$ be algebraic. Then $\mathsf{Set}[\mathbb{T}] \simeq [\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}}, \mathsf{Set}]$. The generic model is the functor $U$ that sends a model to its set, with the operations of the models.
:::

::: proof
*Plan.* As in Section 10.1, we show that $\mathsf{PSh}(\mathcal{D})$ classifies $\mathbb{T}$, for $\mathcal{D} = (\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}})^{\mathrm{op}}$. The category $\mathcal{D}$ has finite limits. By @thm:gmor-diaconescu and @thm:gmor-lex-extension it is enough to prove $\mathsf{Lex}(\mathcal{D}, \mathcal{E}) \simeq \mathsf{Mod}_{\mathbb{T}}(\mathcal{E})$, naturally in $\mathcal{E}$.

*From lex functors to models.* Let $A \colon \mathcal{D} \to \mathcal{E}$ preserve finite limits, and put $R = A(F(1))$. Then $A(F(n)) \cong R^n$. A term $t$ in $x_1, \dots, x_n$ is an element of $F(n)$, that is, a map $F(1) \to F(n)$, or an arrow $F(n) \to F(1)$ of $\mathcal{D}$. So $A$ gives an arrow $A(t) \colon R^n \to R$, and the symbols give a $\Sigma$-structure $M_A$ on $R$. Substitution of terms is composition in $\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}}$, so $[\![ t ]\!]_{M_A} = A(t)$ by induction on $t$. An axiom $s = t$ makes $s$ and $t$ one element of $F(n)$, so $A(s) = A(t)$, and $M_A$ is a model. For each presentation $P = \langle \vec{x} \mid \vec{s} = \vec{t} \rangle$, the arrow $P \to F(n)$ of $\mathcal{D}$ is the equalizer of the two arrows to $F(k)$, and $A$ preserves it. So $A(P) \cong [\![ \vec{x} . \bigwedge_i s_i = t_i ]\!]_{M_A}$.

*From models to lex functors.* Let $M$ be a model in $\mathcal{E}$. Send $P$ to $\{\vec{x} . \bigwedge_i s_i = t_i\}$ in $\mathcal{C}_{\mathbb{T}}$. A map $Q = \langle \vec{y} \mid \dots \rangle \to P$ of models sends each $y_j$ to the class of a term $u_j(\vec{x})$. It gives the arrow $\bigwedge_i s_i = t_i \wedge \vec{y} = \vec{u}$ of $\mathcal{C}_{\mathbb{T}}$. Its properties hold because the equations of $Q$, with $\vec{u}$ for $\vec{y}$, follow from those of $P$ by the equality rules. This is a functor $\iota \colon \mathcal{D} \to \mathcal{C}_{\mathbb{T}}$. It preserves products and equalizers, by part 1 of @prop:clto-syntactic-structure. Let $A_M = F_M \iota$, with $F_M$ from @thm:clto-models-functors. Then $A_M(F(1)) = M$ and $A_M(t) = [\![ t ]\!]_M$.

*The equivalence.* Each object of $\mathcal{D}$ is an equalizer of two arrows between powers of $F(1)$, and these arrows are tuples of terms. So a lex functor is fixed up to isomorphism by $M_A$, and $A_{M_A} \cong A$. A transformation $\alpha \colon A \Rightarrow B$ is fixed by $\alpha_{F(1)}$, by the projections and since equalizers are monos. Naturality at the arrows $A(t)$ says that $\alpha_{F(1)}$ is a homomorphism. Conversely a homomorphism $h$ gives $\alpha_{F(n)} = h^n$, and $h^n$ maps each equalizer into the equalizer. The generic model corresponds to the Yoneda functor at $F(1)$, which is $\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}}(F(1), -) \cong U$.
:::

## Local rings

By @thm:clto-algebraic, the theory of commutative rings has the classifying topos $[\mathsf{CRing}_{\mathrm{fp}}, \mathsf{Set}] = \mathsf{PSh}(\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}})$. Its generic model is the ring $U$, with $U(B) = B$. The theory of local rings adds the two coherent axioms $0 = 1 \vdash_{()} \bot$ and $\top \vdash_{x} \exists y \, (x y = 1) \vee \exists y \, ((1 - x) y = 1)$.

::: theorem thm:clto-local-rings (The Zariski topos) {lean="none: this chapter has no Lean ties"}
The topos $\mathsf{Sh}(\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}}, J_{\mathrm{Zar}})$ of sheaves on the Zariski site (@def:gtop-zariski) classifies local rings. Its generic model is $U$.
:::

This topos is the **Zariski topos**. A homomorphism of local rings here is a homomorphism of rings. It need not reflect units, since the signature has no symbol for "unit".

::: proof
*Plan.* By the proof of @thm:clto-algebraic, a ring $R$ in $\mathcal{E}$ is a lex functor $A \colon \mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}} \to \mathcal{E}$. By @thm:gmor-continuous, it is enough to show that $R$ is local if and only if $A$ is continuous. The Zariski covers form a basis (@prop:gtop-zariski-basis), so continuity is needed only for them.

Let $B = \langle \vec{x} \mid \vec{p} = 0 \rangle$ and $f \in B$, written as a term $f(\vec{x})$. Then $B[1/f] = \langle \vec{x}, y \mid \vec{p} = 0, \, y f = 1 \rangle$. So $A(B[1/f])$ is $[\![ \vec{x}, y . \vec{p} = 0 \wedge y f = 1 ]\!]_R$. An inverse is unique, so its projection to $A(B) = [\![ \vec{x} . \vec{p} = 0 ]\!]_R$ is mono, with the image $[\![ \vec{p} = 0 \wedge \exists y \, (y f = 1) ]\!]_R$. A Zariski cover $(f_1, \dots, f_n)$ of $B$ goes to a jointly epic family if and only if
$$ [\![ \vec{p} = 0 ]\!]_R = \textstyle\bigvee_{i = 1}^{n} [\![ \vec{p} = 0 \wedge \exists y \, (y f_i = 1) ]\!]_R . $$

*Continuous gives local.* The empty family covers $\mathbb{Z}/(1) = \langle \; \mid 1 = 0 \rangle$, so $[\![ 0 = 1 ]\!]_R = 0$, which is the first axiom. The family $(x, 1 - x)$ covers $\mathbb{Z}[x]$, since $x + (1 - x) = 1$. This gives the second axiom.

*Local gives continuous.* First, local rings satisfy $\exists z \, (z (a_1 + \dots + a_n) = 1) \vdash_{\vec{a}} \bigvee_{i} \exists y \, (y a_i = 1)$ for each $n \ge 0$. For $n = 0$, the sum is $0$, and $z \cdot 0 = 1$ gives $0 = 1$, then $\bot$. For $n = 1$ the two formulas are the same. For $n \ge 2$, $z a_1 + z (a_2 + \dots + a_n) = 1$. The second axiom with $x = z a_1$ makes $z a_1$ or $1 - z a_1$ a unit. In the first case $a_1$ is a unit, and in the second case $a_2 + \dots + a_n$ is a unit, and induction applies. Now let $\sum_i g_i f_i = 1$ in $B$. The ring axioms prove $\vec{p} = 0 \vdash \sum_i g_i f_i = 1$. So on $[\![ \vec{p} = 0 ]\!]_R$ some $g_i f_i$ is a unit, and then $f_i$ is a unit. This is the displayed equation, by @thm:clto-soundness.
:::

::: example ex:clto-continuous-functions (Units of a ring of functions)
Let $X$ be a space and $\mathcal{C}_X$ the sheaf of continuous real functions, a ring in $\mathsf{Sh}(X)$. By @cor:intl-site-forcing, a section $f$ over $V$ lies in $[\![ x . \exists y \, (x y = 1) ]\!]$ when $V$ has a cover on each part of which $f$ has an inverse. Inverses are unique and glue, so this means that $f$ has no zero on $V$. The sets where $f \ne 0$ and where $1 - f \ne 0$ are open and cover $V$, since $f$ and $1 - f$ have no common zero. And $0 = 1$ holds only over $\varnothing$. So $\mathcal{C}_X$ is a local ring, classified by a geometric morphism from $\mathsf{Sh}(X)$ to the Zariski topos. @fig:clto-local-ring draws the cover.
:::

::: figure fig:clto-local-ring {fig=f10-clto-local-ring width=0.85}
The graphs of a function $f$ on $[0, 1]$ and of $1 - f$. Below them, the open set where $f \ne 0$ and the open set where $1 - f \ne 0$. The two sets cover the interval, so on each piece $f$ or $1 - f$ has an inverse. The program finds the zeros of $f$ and of $1 - f$ on a fine grid and checks that no point is a zero of both.
:::

## Every topos classifies a theory

::: theorem thm:clto-every-topos (Each Grothendieck topos classifies a theory) {lean="none: this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a small site. There is a geometric theory $\mathbb{T}_{\mathcal{C}, J}$ with $\mathsf{Set}[\mathbb{T}_{\mathcal{C}, J}] \simeq \mathsf{Sh}(\mathcal{C}, J)$. So each Grothendieck topos is a classifying topos.
:::

::: proof
The theory has one sort for each object $c$, and a function symbol $u \colon d \to c$ for each arrow $u \colon d \to c$. Its axioms are these.

1. $\top \vdash_{x : c} 1_c(x) = x$, and $\top \vdash_{x : e} (u v)(x) = u(v(x))$ for composable $u$ and $v$.
2. (F1) $\top \vdash_{()} \bigvee_{c} \exists x \colon c \, \top$.
3. (F2) $\top \vdash_{x : c, \, x' : c'} \bigvee \exists z \colon e \, (u(z) = x \wedge u'(z) = x')$, over all pairs $u \colon e \to c$, $u' \colon e \to c'$.
4. (F3) $f(x) = g(x) \vdash_{x : c} \bigvee \exists z \colon e \, (h(z) = x)$, for $f, g \colon c \to c'$, over all $h \colon e \to c$ with $f h = g h$.
5. (Continuity) $\top \vdash_{x : c} \bigvee_{g \in S} \exists y \, (g(y) = x)$, for each $S \in J(c)$.

The joins are over sets, since $\mathcal{C}$ is small. A structure that satisfies the axioms in group 1 is a functor $A \colon \mathcal{C} \to \mathcal{E}$, and a homomorphism is a natural transformation. In a topos a family of maps into $X$ is jointly epic if and only if the join of their images is $X$. So the axioms (F1) to (F3) say that the families of @def:gmor-filtering are jointly epic, and the last group says that $A$ is continuous. By @thm:gmor-filtering, the models are the continuous flat functors. By @thm:gmor-continuous, $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E}) \simeq \mathsf{Geom}(\mathcal{E}, \mathsf{Sh}(\mathcal{C}, J))$, naturally in $\mathcal{E}$. Let $N$ be the model that corresponds to the identity of $\mathsf{Sh}(\mathcal{C}, J)$. By naturality, the model of $f$ is $f^\ast N$. So the uniqueness part of @thm:clto-classifying-topos gives the claim.
:::

A topos can classify many theories. The theory $\mathbb{T}_{\mathcal{C}, J}$ depends on the site, and Section 10.9 returns to this.

::: check chk:clto-examples
1. Which ring does the geometric morphism $\mathsf{Set} \to [\mathsf{CRing}_{\mathrm{fp}}, \mathsf{Set}]$ with inverse image $\operatorname{ev}_{\mathbb{Z}[x]}$ classify?
2. For the site with one object and only the identity, and the topology with only the maximal sieve, what are the models of $\mathbb{T}_{\mathcal{C}, J}$ in $\mathsf{Set}$?
:::
