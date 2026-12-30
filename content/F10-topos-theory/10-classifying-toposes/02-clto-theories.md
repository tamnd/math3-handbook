---
title: Geometric theories
---

The theories of this chapter are many-sorted, and they use a restricted set of connectives. With these connectives, the meaning of a formula moves along the inverse image of each geometric morphism. This section defines the formulas, the theories and their models in a Grothendieck topos.

## Signatures and structures

A *signature* $\Sigma$ has three parts.

1. A set of *sorts* $A, B, \dots$.
2. A set of *function symbols* $f \colon A_1 \cdots A_n \to B$, each with a list of sorts and one sort. If $n = 0$, the symbol is a *constant* of sort $B$.
3. A set of *relation symbols* $R \subseteq A_1 \cdots A_n$, each with a list of sorts.

For each sort there are infinitely many variables $x \colon A$. Terms are built from variables with the function symbols, as in F2 (@def:fol-term) but with sorts. A *context* is a list $\vec{x} = (x_1 \colon A_1, \dots, x_n \colon A_n)$ of distinct variables, as in Chapter 6. A term in context $\vec{x}$ has all its variables in $\vec{x}$.

Let $\mathcal{E}$ be a Grothendieck topos. A *$\Sigma$-structure* $M$ in $\mathcal{E}$ gives an object $MA$ for each sort $A$, an arrow $Mf \colon MA_1 \times \dots \times MA_n \to MB$ for each function symbol, and a subobject $MR \rightarrowtail MA_1 \times \dots \times MA_n$ for each relation symbol. For a context $\vec{x}$, write $M\vec{x} = MA_1 \times \dots \times MA_n$, with $M() = 1$. A *homomorphism* $h \colon M \to N$ is a family of arrows $h_A \colon MA \to NA$ that commutes with each $Mf$ and $Nf$, such that $MR \le (h_{A_1} \times \dots \times h_{A_n})^{-1}(NR)$ for each $R$.

## Geometric formulas

::: definition def:clto-geometric-formula (Geometric formula) {lean="none: this chapter has no Lean ties"}
Let $\Sigma$ be a signature. The **geometric formulas** in a context $\vec{x}$ are defined by the following rules.

1. If $s$ and $t$ are terms of one sort in context $\vec{x}$, then $s = t$ is a geometric formula. If $R \subseteq A_1 \cdots A_n$ and $t_1, \dots, t_n$ are terms of these sorts, then $R(t_1, \dots, t_n)$ is a geometric formula. These are the *atomic* formulas.
2. $\top$ is a geometric formula, and if $\varphi$ and $\psi$ are, then $\varphi \wedge \psi$ is.
3. If $I$ is a set and each $\varphi_i$, $i \in I$, is a geometric formula in context $\vec{x}$, then $\bigvee_{i \in I} \varphi_i$ is a geometric formula. For $I = \varnothing$ we write $\bot$.
4. If $\varphi$ is a geometric formula in context $\vec{x}, y$, then $\exists y \, \varphi$ is a geometric formula in context $\vec{x}$.

A geometric formula is *coherent* if each join in it is finite, and *regular* if it has no joins.
:::

There is no $\Rightarrow$, no $\forall$ and no $\neg$. We write $\{\vec{x} . \varphi\}$ for the formula $\varphi$ in context $\vec{x}$. Rule 3 allows a join over each set, so the geometric formulas in one context form a proper class. Section 10.3 proves that up to provable equivalence they form a set (@lem:clto-normal-form). @fig:clto-fragments shows the fragments of geometric logic.

::: figure fig:clto-fragments {fig=f10-clto-fragments width=0.85}
Four nested fragments of geometric logic, with the connectives that each one adds: algebraic (equations), regular ($\top$, $\wedge$, $\exists$), coherent (finite $\bigvee$ with $\bot$) and geometric ($\bigvee$ over each set). Next to each fragment there is a theory whose axioms need it: groups, onto maps, local rings and torsion groups. The program checks that each sample axiom uses only the connectives of its fragment and that it does not lie in the next smaller fragment.
:::

Let $M$ be a $\Sigma$-structure in $\mathcal{E}$. A formula $\{\vec{x} . \varphi\}$ gets a subobject $[\![ \vec{x} . \varphi ]\!]_M$ of $M\vec{x}$. Translate $\varphi$ into the internal language of $\mathcal{E}$ (@def:intl-language): the sort $A$ becomes the type $MA$, the symbol $f$ becomes the arrow $Mf$, and $R(\vec{t})$ becomes $\vec{t} \in MR$. Then @def:intl-interpretation gives the meaning of $\top$, $\wedge$, $=$ and $\exists$. By @prop:intl-substitution, $R(\vec{t})$ means $[\![ \vec{t} ]\!]^{-1}(MR)$. Only $\bigvee$ is new. It means the join in $\operatorname{Sub}(M\vec{x})$:
$$ [\![ \vec{x} . \textstyle\bigvee_i \varphi_i ]\!]_M = \operatorname{im} \Bigl( \coprod_{i} [\![ \vec{x} . \varphi_i ]\!]_M \to M\vec{x} \Bigr) . $$
This image is the least upper bound of the $[\![ \vec{x} . \varphi_i ]\!]_M$. Indeed, a subobject $B$ that contains each of them receives the map from the coproduct, so it contains the image. For a finite join this agrees with $\vee$ in Chapter 6. We write $[\![ \varphi ]\!]$ when $M$ and $\vec{x}$ are clear.

## Theories and models

::: definition def:clto-geometric-theory (Geometric theory) {lean="none: this chapter has no Lean ties"}
Let $\Sigma$ be a signature. A *geometric sequent* is an expression $\varphi \vdash_{\vec{x}} \psi$, where $\varphi$ and $\psi$ are geometric formulas in the context $\vec{x}$. A **geometric theory** $\mathbb{T}$ over $\Sigma$ is a set of geometric sequents, its *axioms*. It is a **coherent theory** if each formula in its axioms is coherent.

A sequent $\varphi \vdash_{\vec{x}} \psi$ is *valid* in a $\Sigma$-structure $M$ if $[\![ \vec{x} . \varphi ]\!]_M \le [\![ \vec{x} . \psi ]\!]_M$ in $\operatorname{Sub}(M\vec{x})$. A **model of $\mathbb{T}$ in $\mathcal{E}$** is a $\Sigma$-structure in which each axiom is valid. The models and their homomorphisms form the category $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E})$.
:::

A sequent says "for all $\vec{x}$, if $\varphi$ then $\psi$". So one implication and one block of universal quantifiers stand at the outside, and nowhere inside. In $\mathsf{Set}$, a model of a coherent theory with one sort and a nonempty carrier is a model in the sense of F2 (@def:fol-model) of the sentences $\forall \vec{x} \, (\varphi \to \psi)$. The word "model" in this chapter always means a model of a geometric theory in a topos.

Each sequent carries its context, and sorts may be empty. Take one sort $A$. The sequent $\top \vdash_{x} \bot$ says that $MA$ is an initial object. The sequent $\top \vdash_{()} \bot$ says that $1 \le 0$ in $\operatorname{Sub}(1)$, so the topos is trivial. The first sequent does not give the second: the empty set is a model of the first one in $\mathsf{Set}$. So the rules of Section 10.3 do not let us drop a variable from a context. A variable leaves only by substitution or under $\exists$, as in Chapter 6 (@def:intl-deduction).

The table gives five theories. In each one, the variables of an axiom form its context.

| Theory | Signature | Axioms beyond the evident ones |
| --- | --- | --- |
| groups | one sort, $m$, $e$, $i$ | the group equations, such as $\top \vdash_{x} m(x, i(x)) = e$ |
| torsion groups | as for groups | $\top \vdash_{x} \bigvee_{n \ge 1} x^n = e$ |
| local rings | one sort, $0$, $1$, $+$, $-$, $\cdot$ | the ring equations; $0 = 1 \vdash_{()} \bot$; $\top \vdash_{x} \exists y \, (x y = 1) \vee \exists y \, ((1 - x) y = 1)$ |
| linear orders | one sort, $\le$ | reflexive, transitive; $x \le y \wedge y \le x \vdash_{x, y} x = y$; $\top \vdash_{x, y} x \le y \vee y \le x$ |
| infinite decidable sets | one sort, $\#$ | $x \# x \vdash_{x} \bot$; $\top \vdash_{x, y} x = y \vee x \# y$; for each $n \ge 0$, $\top \vdash_{x_1, \dots, x_n} \exists y \, \bigwedge_{i} y \# x_i$ |

Here $x^n$ is the term $m(x, m(x, \dots))$ with $n$ copies of $x$. Groups are algebraic. Local rings and linear orders are coherent. Torsion groups need an infinite join. The last theory is coherent, but it has infinitely many axioms. In $\mathsf{Set}$ its models are the infinite sets with $\#$ as inequality. Section 10.9 classifies it.

## Inverse images keep models

Let $f \colon \mathcal{F} \to \mathcal{E}$ be a geometric morphism, and let $M$ be a $\Sigma$-structure in $\mathcal{E}$. The functor $f^\ast$ preserves finite products and monos, so $f^\ast M$ is a $\Sigma$-structure in $\mathcal{F}$, with $(f^\ast M) A = f^\ast(MA)$. We identify $f^\ast(M\vec{x})$ with $(f^\ast M)\vec{x}$.

::: proposition prop:clto-inverse-image (Inverse images of models) {lean="none: this chapter has no Lean ties"}
Let $f \colon \mathcal{F} \to \mathcal{E}$ be a geometric morphism and let $M$ be a $\Sigma$-structure in $\mathcal{E}$. For each geometric formula $\{\vec{x} . \varphi\}$, the subobject $[\![ \vec{x} . \varphi ]\!]_{f^\ast M}$ is $f^\ast [\![ \vec{x} . \varphi ]\!]_M$. So $f^\ast$ sends the models of a geometric theory $\mathbb{T}$ to models, and it gives a functor $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E}) \to \mathsf{Mod}_{\mathbb{T}}(\mathcal{F})$.
:::

::: proof
*Plan.* The functor $f^\ast$ is a left adjoint that preserves finite limits. So it preserves finite limits, all colimits, monos and epis. Each clause of the meaning is one of these constructions.

The meaning of a term is built from projections, products of arrows and the arrows $Mf$, so $f^\ast$ sends it to the meaning in $f^\ast M$. An equation means an equalizer, and $R(\vec{t})$ means a pullback of $MR$. Both are finite limits. The formula $\top$ means the top subobject, and $\wedge$ means a pullback. For $\exists$ and for $\bigvee$, the meaning is the image of an arrow, of a projection or of a map out of a coproduct. The functor $f^\ast$ preserves products and coproducts. It also preserves image factorizations, since it sends epis to epis and monos to monos. An induction on the formula now gives the first claim.

Let $\varphi \vdash_{\vec{x}} \psi$ be valid in $M$. The functor $f^\ast$ preserves the order of subobjects, so $f^\ast[\![ \varphi ]\!] \le f^\ast[\![ \psi ]\!]$, and the sequent is valid in $f^\ast M$. A homomorphism $h$ gives $f^\ast h$. It commutes with the arrows $f^\ast(Mf)$, and $f^\ast$ keeps the inequality $MR \le h^{-1}(NR)$, since it preserves pullbacks.
:::

The direct image does not keep models. Let $\mathbb{T}$ have one sort and the axiom $\top \vdash_{()} \exists x \, \top$, which says "the sort is inhabited". Let $G = \mathbb{Z}/2$, and let $\mathsf{B}G$ be the topos of $G$-sets (@def:shfs-continuous-g-set, with the discrete topology). The set $G$ with the action by left multiplication is a model, since $G \to 1$ is a surjection and so an epi in $\mathsf{B}G$. The direct image of $\gamma \colon \mathsf{B}G \to \mathsf{Set}$ is $\gamma_\ast X = \mathsf{B}G(1, X)$, the set of fixed points. The action on $G$ has no fixed point, so $\gamma_\ast G = \varnothing$, which is not a model.

## Complete orders are not geometric

A substructure of a $\Sigma$-structure $M$ in $\mathsf{Set}$ is a family of subsets closed under the functions, with the relations restricted.

::: lemma lem:clto-directed-unions (Directed unions of models) {lean="none: this chapter has no Lean ties"}
Let $\mathbb{T}$ be a geometric theory and $M$ a $\Sigma$-structure in $\mathsf{Set}$. Let $(M_i)_{i \in I}$ be substructures, with $I$ a nonempty directed set, $M_i \subseteq M_j$ for $i \le j$, and $M = \bigcup_i M_i$. If each $M_i$ is a model of $\mathbb{T}$, then $M$ is a model.
:::

::: proof
*Step 1.* Let $N \subseteq N'$ be substructures of $M$, and let $\vec{a}$ lie in $N$. If $N \models \varphi(\vec{a})$, then $N' \models \varphi(\vec{a})$. A term has the same value in $N$ and in $N'$, so this holds for atomic formulas. Each of $\top$, $\wedge$, $\bigvee$ and $\exists$ keeps it, since a witness in $N$ is a witness in $N'$.

*Step 2.* We prove by induction on $\varphi$ that $M \models \varphi(\vec{a})$ gives $M_i \models \varphi(\vec{a})$ for some $i$ with $\vec{a}$ in $M_i$. Finitely many elements lie in a common $M_i$, as $I$ is directed and nonempty. This gives the claim for atomic formulas and $\top$. For $\varphi \wedge \psi$, take an upper bound $k$ of the two indices and use step 1 for $M_i \subseteq M_k$. For $\bigvee$, use one true disjunct. For $\exists y \, \varphi$, pick a witness $b$ in $M$, and use the induction for $\varphi(\vec{a}, b)$.

*Step 3.* Let $\varphi \vdash_{\vec{x}} \psi$ be an axiom and $M \models \varphi(\vec{a})$. By step 2, $M_i \models \varphi(\vec{a})$ for some $i$. So $M_i \models \psi(\vec{a})$, and $M \models \psi(\vec{a})$ by step 1.
:::

A linear order is *complete* if each subset has a least upper bound. A nonempty finite linear order is complete, and the empty subset has the least element as its bound. The orders $\{0, \dots, n\}$ form a chain of substructures with the union $\mathbb{N}$, and $\mathbb{N}$ itself has no upper bound. So by @lem:clto-directed-unions, no geometric theory over the signature $\{\le\}$ has the complete linear orders as its models in $\mathsf{Set}$.

::: check chk:clto-theories
1. Give a geometric sequent that says that a map $f \colon A \to B$ of a two-sorted signature is surjective.
2. Is the theory of fields with the axiom $\top \vdash_{x} x = 0 \vee \exists y \, (x y = 1)$ geometric? Is it coherent?
:::
