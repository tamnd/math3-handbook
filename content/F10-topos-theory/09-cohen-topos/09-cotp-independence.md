---
title: Independence from the axioms of ETCS
---

We now have two toposes with choice: one where $\mathsf{ICH}$ holds and one where it fails. Filterquotients turn them into models of ETCS. One gap remains. Soundness of first-order logic needs models that are sets, and a topos of sheaves has a proper class of objects. We cut each topos down to a small logical part first.

## Reading a sentence in a well-pointed topos

The axioms of a topos and the four conditions of @def:etop-etcs are first-order sentences in the language of categories. This language has one sort of arrows, with domain, codomain and composition. We call this set of sentences ETCS. A small category that satisfies them is a structure for this language, a model of ETCS.

Let $\mathcal{M}$ be a model. Write the Kripke-Joyal clauses of @thm:intl-kripke-joyal at the stage $1$ and for global elements $a$. Since $\mathcal{M}$ is well-pointed, the clauses become the clauses of Tarski, with the variables ranging over global elements.

1. For $\vee$: if $[p_1, p_2] \colon V_1 + V_2 \to 1$ is an epi, the images of $V_1$ and $V_2$ in $\operatorname{Sub}(1) = \{0, 1\}$ have join $1$. So one of them is $1$, say that of $V_1$. Then $V_1$ is not initial, and it has a global element $v$ by @prop:etop-well-pointed. Restriction along $v$ gives $1 \Vdash \phi(a)$.
2. For $\exists$: an epi $V \to 1$ has $V$ not initial, and a global element $v$ of $V$ turns $V \Vdash \phi(a e, b)$ into $1 \Vdash \phi(a, b v)$.
3. For $\forall$: suppose that $1 \Vdash \phi(a, b)$ for each global element $b$ of $B$. The subobject of $B$ defined by $\phi(a, y)$ contains each global element, so its complement has none. The complement is initial by @prop:etop-well-pointed, so the subobject is $B$, and $1 \Vdash \forall y \, \phi(a)$ by part 8 of @thm:intl-kripke-joyal.
4. For $\Rightarrow$: an initial $V$ forces each formula. So let $V \Vdash \phi(a \, !_V)$ with $V$ not initial. A global element of $V$ shows that $a^{-1} [\![ \phi ]\!] \in \operatorname{Sub}(1)$ is not $0$, so it is $1$ and $1 \Vdash \phi(a)$. If $1 \Vdash \psi(a)$ follows, restriction gives $V \Vdash \psi(a \, !_V)$.

The converse direction of each clause is clear, and $1 \not\Vdash \bot$ since $1 \not\cong 0$. So a sentence $\phi$ of the internal language is valid in $\mathcal{M}$ exactly when its Tarski reading over global elements is true. This reading is a first-order sentence about $\mathcal{M}$.

Let $\sigma_{\mathsf{ICH}}$ say this: for each natural numbers object $N$ and each choice of the power objects and products, the Tarski reading of $\mathsf{ICH}$ holds. All these objects are unique up to isomorphism, and the reading does not change under isomorphism. So $\mathcal{M} \models \sigma_{\mathsf{ICH}}$ exactly when $\mathsf{ICH}$ is valid in $\mathcal{M}$.

## The theorem

::: corollary cor:cotp-independence (Independence from ETCS) {lean="none: this chapter has no Lean ties"}
In $\mathsf{Set}$ there are two models of ETCS, one that satisfies $\sigma_{\mathsf{ICH}}$ and one that satisfies $\neg \sigma_{\mathsf{ICH}}$. So neither $\sigma_{\mathsf{ICH}}$ nor $\neg \sigma_{\mathsf{ICH}}$ is derivable from ETCS.
:::

::: proof
Let $B = \mathcal{P}(\mathcal{P}(\mathbb{N}))$, so that $\lvert B \rvert = \beth_2 > 2^{\aleph_0}$ (@def:crd-beth). Let $\mathcal{E}$ be the Cohen topos of $B$ or the collapse topos, and $P$ its poset. In both cases $\lvert P \rvert \le \beth_2$. For a sheaf $F$ let $\lVert F \rVert = \sum_{p} \lvert F(p) \rvert$.

*A logical part.* Let $\mathcal{E}_1$ be the full subcategory of the sheaves $F$ with $\lVert F \rVert < \beth_\omega$, that is, $\lVert F \rVert \le \beth_n$ for some $n$. It contains $1$, and each subsheaf of a member. It is closed under products, by @thm:crd-hessenberg. For power objects, Yoneda (@thm:yon-lemma) and @thm:shfs-sheafification give $PF(p) \cong \operatorname{Sub}(\mathbf{a} \mathsf{y} p \times F)$. A subsheaf is fixed by its set of elements, and $\mathbf{a} \mathsf{y} p$ is subterminal. So $\lvert PF(p) \rvert \le 2^{\lVert F \rVert}$, and $\lVert PF \rVert \le \lvert P \rvert \cdot 2^{\lVert F \rVert} \le \beth_{n+1}$ when $\lvert P \rvert, \lVert F \rVert \le \beth_n$. So $\mathcal{E}_1$ is a topos, and its inclusion into $\mathcal{E}$ is logical. Images in $\mathcal{E}$ are subsheaves, so they lie in $\mathcal{E}_1$, and they are also the images in $\mathcal{E}_1$. So an epi of $\mathcal{E}_1$ is an epi of $\mathcal{E}$, and its section in $\mathcal{E}$ lies in $\mathcal{E}_1$. By part 1 of @prop:cotp-constant, an element of $\hat{S}(p)$ is a class of pairs $(D, f)$, so $\lVert \hat{S} \rVert \le \lvert P \rvert \cdot 2^{\lvert P \rvert} \cdot \lvert S \rvert^{\lvert P \rvert}$. So $\hat{\mathbb{N}}$, $\widehat{\mathcal{P}(\mathbb{N})}$, $\hat{B}$ and $\hat{\omega}_1$ lie in $\mathcal{E}_1$, and $\hat{\mathbb{N}}$ is a natural numbers object there. The inclusion keeps finite limits, power objects and images, and $\forall$ is an equalizer, as in the proof of @thm:cotp-filterquotient. So it keeps the meaning of each formula. So $\mathsf{ICH}$ is valid in $\mathcal{E}_1$ exactly when it is valid in $\mathcal{E}$.

*A small part.* By @prop:cum-stage-sizes, $\lvert V_{\omega + \omega} \rvert = \beth_\omega$. Let $\mathcal{E}_0 \subseteq \mathcal{E}_1$ be the full subcategory of the sheaves whose values $F(p)$ are subsets of $V_{\omega + \omega}$. Its sheaves form a set. Each $F$ in $\mathcal{E}_1$ is isomorphic to a sheaf in $\mathcal{E}_0$. Move the elements along an injection of the disjoint union of the $F(p)$ into $V_{\omega + \omega}$. So $\mathcal{E}_0$ is equivalent to $\mathcal{E}_1$. It is a topos with choice, a natural numbers object and the same valid sentences.

*The models.* $\mathcal{E}_0$ is Boolean, so $\operatorname{Sub}(1)$ is a Boolean algebra, and $\{1\}$ lies in an ultrafilter $\mathcal{F}$ by @thm:bool-ultrafilter-lemma. By @thm:cotp-well-pointed, $(\mathcal{E}_0)_{\mathcal{F}}$ is a model of ETCS, and it is small. By part 5 of @thm:cotp-filterquotient, it makes valid each sentence that is valid in $\mathcal{E}_0$. For the collapse topos this gives a model of $\sigma_{\mathsf{ICH}}$, by @thm:cotp-ch-holds. For the Cohen topos it gives a model of $\neg \sigma_{\mathsf{ICH}}$, by @thm:cotp-ch-fails. If ETCS derived $\sigma_{\mathsf{ICH}}$ or its negation, @thm:fnd-soundness would make it true in both models.
:::

The corollary is a theorem of ZFC about ETCS: we built both models in $\mathsf{Set}$. It does not say that the continuum hypothesis is independent of ZFC, which is a statement about the theory ZFC itself. F9 proves that statement with forcing over models of ZFC. Fourman builds models of a set theory with a membership relation inside a topos [@fourman1980].

## The dictionary

The proofs of this chapter run parallel to the forcing proofs of F9. The table gives the translation.

| Forcing over a model of set theory | Sheaves on a poset |
| --- | --- |
| names for new sets | elements of sheaves at a condition |
| conditions | objects of the site $P$, the stages |
| generic filter | generic subobject, such as $g$ of @thm:cotp-generic |
| forcing relation $p \Vdash \phi$ | membership in the meaning, @prop:cotp-truth |
| Boolean-valued model over regular open sets | the Boolean topos $\mathsf{Sh}_{\neg\neg}(P)$ |

In the topos no generic filter is needed: the generic object exists inside the topos from the start. F3 states the hypothesis itself, and F9 gives the forcing proofs, the cofinality limits on $2^{\aleph_0}$ and iterated forcing. Section 12.7 describes what Lean has of forcing.

::: check chk:cotp-independence
Why do the proofs of this section need an ultrafilter? What goes wrong if we apply @thm:fnd-soundness to the Cohen topos itself?
:::
