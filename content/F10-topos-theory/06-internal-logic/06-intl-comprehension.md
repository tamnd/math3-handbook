---
title: Sets, functions and one-element subsets
---

With soundness we can prove facts about a topos as we prove facts about sets, with elements, as long as each step is intuitionistic. This section adds the two axioms of set theory that hold in each topos and then proves again some facts of Chapter 5. Write $\exists ! y \, \phi$ for $\exists y \, \phi \wedge \forall y \, \forall y' \, (\phi \wedge \phi[y'/y] \Rightarrow y = y')$.

::: proposition prop:intl-comprehension (Comprehension and extensionality) {lean="none: this chapter has no Lean ties"}
In each topos, for each formula $\phi$ in the context $\vec{x}, y \colon B$:

1. $y \in \{ y \mid \phi \} \vdash_{\vec{x}, y} \phi$ and $\phi \vdash_{\vec{x}, y} y \in \{ y \mid \phi \}$ hold.
2. $\forall y \colon B \, (y \in u \Leftrightarrow y \in v) \vdash_{u, v \colon PB} u = v$ holds.
3. The sentence $\forall \vec{x} \; \exists ! u \colon PB \; \forall y \, (y \in u \Leftrightarrow \phi)$ is valid.
:::

::: proof
*1.* Let $\rho \colon X \to PB$ be the meaning of $\{ y \mid \phi \}$, with $X = [\![ \vec{x} ]\!]$. The formula $y \in \{ y \mid \phi \}$ means $(\rho \pi_1, \pi_2)^{-1}(\in_B) = (\rho \times 1_B)^{-1}(\in_B)$, and this is $[\![ \phi ]\!]$ by the definition of the name $\rho$.

*2.* Let $e = (e_1, e_2) \colon E \rightarrowtail PB \times PB$ be the meaning of the hypothesis. By part 8 of @thm:intl-kripke-joyal, $E \times B$ forces $y \in u \Leftrightarrow y \in v$ at $(e \pi_1, \pi_2)$. So the subobjects $(e_1 \times 1_B)^{-1}(\in_B)$ and $(e_2 \times 1_B)^{-1}(\in_B)$ of $E \times B$ are equal. These are the relations named by $e_1$ and $e_2$, and names are unique. So $e_1 = e_2$, and $E$ lies in the equalizer of the two projections, which is the meaning of $u = v$.

*3.* By part 1 and rule 6, the term $\{ y \mid \phi \}$ is a witness for $u$. Two witnesses $u$ and $u'$ satisfy $\forall y \, (y \in u \Leftrightarrow y \in u')$, and part 2 gives $u = u'$.
:::

## Total relations that are single-valued

In sets, a relation $R \subseteq A \times B$ in which each $x$ has exactly one partner is the graph of a function. In a topos this holds in the internal form, and so the internal language may define arrows by formulas.

::: theorem thm:intl-unique-choice (Unique choice) {lean="none: this chapter has no Lean ties"}
Let $R \rightarrowtail A \times B$ be a subobject with $\top \vdash_{x \colon A} \exists ! y \colon B \; \langle x, y \rangle \in R$. Then there is exactly one arrow $f \colon A \to B$ with $\top \vdash_x \langle x, f(x) \rangle \in R$, and $R$ is the graph $\Gamma_f$.
:::

::: proof
*Plan.* We show that the projection $m \colon R \to A$ is an epi and a mono. Then it is an isomorphism, and Chapter 5 turns $R$ into a graph.

The meaning of $\exists y \, \langle x, y \rangle \in R$ is the image of $m$. It is all of $A$, so $m$ is an epi. For the uniqueness part, the meaning of $\langle x, y \rangle \in R \wedge \langle x, y' \rangle \in R$ in the context $x, y, y'$ is the pullback $K = R \times_A R$, the kernel pair of $m$. The hypothesis puts $K$ below the meaning of $y = y'$. So the two projections $K \to R$ have the same component in $B$. They have the same component in $A$ by the definition of $K$. As $R \rightarrowtail A \times B$ is a mono, the two projections are equal.

Now let $m u = m v$ for arrows $u, v \colon T \to R$. Then $(u, v)$ factors through $K$, whose projections are equal, so $u = v$. So $m$ is a mono, and an isomorphism by @prop:etop-balanced. By part 3 of @lem:etop-singleton, $R = \Gamma_f$ for exactly one $f$. Then $\langle x, f(x) \rangle \in R$ means $(1_A, f)^{-1}(\Gamma_f) = A$. Any $g$ with this property has $\Gamma_g \leq \Gamma_f$, and two graphs with $\Gamma_g \leq \Gamma_f$ are equal, as both project isomorphically onto $A$. So $g = f$.
:::

## Monos, epis and isomorphisms

::: proposition prop:intl-mono-epi (Mono, epi and iso by formulas) {lean="none: this chapter has no Lean ties"}
Let $f \colon X \to Y$ be an arrow of a topos.

1. $f$ is a mono if and only if $\forall x \, \forall x' \, (f(x) = f(x') \Rightarrow x = x')$ is valid.
2. $f$ is an epi if and only if $\forall y \, \exists x \; f(x) = y$ is valid.
3. $f$ is an isomorphism if and only if $\forall y \, \exists ! x \; f(x) = y$ is valid.
:::

::: proof
*1.* The meaning of $f(x) = f(x')$ is the kernel pair $K$ of $f$, and $x = x'$ means the diagonal. The formula is valid exactly when $K$ lies below the diagonal, that is, when the two projections of $K$ are equal. As in the proof of @thm:intl-unique-choice, this holds exactly when $f$ is a mono.

*2.* The meaning of $f(x) = y$ is the graph $\{ (x, y) : f(x) = y \} \rightarrowtail X \times Y$, which is isomorphic to $X$ by $(1_X, f)$. Its image under the projection to $Y$ is the image of $f$. So the formula is valid exactly when the image of $f$ is $Y$. By @thm:etop-image and @prop:etop-balanced, this holds exactly when $f$ is an epi.

*3.* If $f$ has an inverse, parts 1 and 2 give the formula. Conversely, apply @thm:intl-unique-choice to the relation $\{ (y, x) : f(x) = y \}$. It gives $g \colon Y \to X$ with $f(g(y)) = y$ valid, so $f g = 1_Y$. For each $x$ the pair $(f(x), x)$ lies in the relation, which is the graph of $g$, so $x = g(f(x))$, and $g f = 1_X$.
:::

@fig:intl-mono-epi sets the two formulas beside their pictures in sets. In a topos the second formula asks for a preimage after an epi, which is a cover, and not at each stage.

::: figure fig:intl-mono-epi {fig=f10-intl-mono-epi width=0.9}
Left: a mono, with the formula "$f(x) = f(x')$ implies $x = x'$". Two points of $X$ never meet in $Y$. Right: an epi, with the formula "for all $y$ there is $x$ with $f(x) = y$". Each point of $Y$ is hit. The program draws two finite maps and checks that the left one is injective and the right one surjective.
:::

::: example ex:intl-mono-epi-iso (A mono that is an epi, in two ways)
*In the language.* Let $f$ satisfy the formulas of parts 1 and 2. The formula $\exists ! x \, f(x) = y$ asks also for $f(x) = y \wedge f(x') = y \vdash_{y, x, x'} x = x'$. The rules for equality give $f(x) = f(x')$ from the two hypotheses, and part 1 gives $x = x'$. So part 3 applies, and $f$ is an isomorphism. This is the internal form of @prop:etop-balanced, which the proof of part 3 uses.

*By covers.* In $\mathsf{Sh}(\mathcal{C}, J)$ the same steps read as follows. Let $y \in Y(c)$. As $f$ is an epi, there are a covering sieve $S$ and elements $x_g \in X(d)$ with $f(x_g) = y \cdot g$ for $g \colon d \to c$ in $S$. As $f$ is injective at each stage (@thm:shfs-epi), the $x_g$ are a matching family. They glue to $x \in X(c)$. Then $f(x)$ and $y$ agree on the cover, so $f(x) = y$, as $Y$ is separated. So $f$ is bijective at each stage. The gluing is the step that the language hides in rule 6.
:::

## Quotients

Let $R \rightarrowtail X \times X$ be an equivalence relation, that is, the sequents of reflexivity, symmetry and transitivity hold for $R(x, x')$, short for $\langle x, x' \rangle \in R$. Let $[x]$ be the term $\{ x' \mid R(x, x') \} \colon PX$, and let $Q$ be the image of the arrow $q \colon X \to PX$ that it defines. We prove in the language that $[x] = [x'] \Leftrightarrow R(x, x')$. If $R(x, x')$, then symmetry and transitivity give $R(x, z) \Leftrightarrow R(x', z)$ for all $z$, and extensionality gives $[x] = [x']$. If $[x] = [x']$, then $x' \in [x']$ by reflexivity, so $x' \in [x]$, which is $R(x, x')$. So $R$ is the kernel pair of the epi $X \twoheadrightarrow Q$. Epis are effective (@prop:etop-exactness), so $Q$ is the quotient $X / R$, and $X / R$ is a subobject of $PX$.

::: pitfall
@thm:intl-unique-choice needs "exactly one". If each $x$ has a partner and the partner is not unique, there need not be an arrow that picks one, even after a cover. Section 6.9 shows this.
:::

::: check chk:intl-comprehension
1. In $\mathsf{Set}$, compute the term $\{ y \colon \mathbb{N} \mid y < x \}$ as a function $\mathbb{N} \to P \mathbb{N}$.
2. Prove in the language that the composite of two monos is a mono.
3. In @ex:intl-square-roots, is the map $y \mapsto y y$ from $G$ to $G$ an epi? Is it an isomorphism?
:::
