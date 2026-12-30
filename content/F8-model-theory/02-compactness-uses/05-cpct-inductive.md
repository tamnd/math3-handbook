---
title: Chains and "for all there is"
---

The union of a chain of dense orders is dense: two points lie in one member, and this member has a point between them. The union of the chain in @ex:mstr-halved-steps loses the neighbors that each member had. This section finds the axioms that survive the step to the union.

## Which sentences survive

A *$\forall\exists$-sentence* has the form $\forall x \, \exists y \, \theta(x, y)$, where $x$ and $y$ are finite tuples of variables and $\theta$ has no quantifiers. One of the tuples can be empty. So universal and existential sentences belong to this class.

::: definition def:cpct-inductive-theory (Inductive theory)
An **inductive theory** is a theory that has the same models as some set of $\forall\exists$-sentences.
:::

::: lean def:cpct-inductive-theory
:::

Most axioms of algebra have this form. "Each element has an inverse", "each polynomial of degree 3 has a root" and "between two points there is a third one" are examples. So the theories of groups, of fields, of algebraically closed fields and of dense orders are inductive.

::: theorem thm:cpct-chang-los-suszko (Chang, Łoś and Suszko)
For an $\mathcal{L}$-theory $T$ the following are equivalent.

1. $T$ is inductive.
2. The union of each chain $(\mathfrak{M}_i)_{i \in I}$ of models of $T$, with any nonempty linear order $I$, is a model of $T$.
3. The union of each chain $\mathfrak{M}_0 \subseteq \mathfrak{M}_1 \subseteq \mathfrak{M}_2 \subseteq \cdots$ of models of $T$ is a model of $T$.
:::

::: lean thm:cpct-chang-los-suszko
:::

The members of the chains are only substructures of each other. If they were elementary substructures, the union of a chain of models of $T$ would be a model of $T$ for each theory $T$ (@thm:mstr-elementary-chain).

The proof of the hard direction needs two extensions, one after the other, as in @fig:cpct-sandwich. Let $T_{\forall\exists}$ be the set of all $\forall\exists$-sentences that follow from $T$.

::: lemma lem:cpct-sandwich (Between two copies)
Let $\mathfrak{M}$ be a model of $T_{\forall\exists}$. Then there are a model $\mathfrak{N}$ of $T$ and a structure $\mathfrak{M}'$ with $\mathfrak{M} \subseteq \mathfrak{N} \subseteq \mathfrak{M}'$ and $\mathfrak{M} \preccurlyeq \mathfrak{M}'$.
:::

::: proof
*The structure $\mathfrak{N}$.* Take names for the elements of $M$. Let $\Sigma$ consist of $T$ and of all universal sentences of $\mathcal{L}(M)$ that are true in $\mathfrak{M}_M$. In a finite part of $\Sigma$, the sentences of the second kind are together equivalent to one sentence $\psi(m)$ with a universal formula $\psi(x)$ and a tuple $m$ of different elements. If $T \cup \{\psi(m)\}$ had no model, then $T \models \forall x \, \neg \psi(x)$ by @lem:mstr-new-constants. This is equivalent to a $\forall\exists$-sentence, so it would be true in $\mathfrak{M}$. But $\mathfrak{M} \models \psi(m)$. By compactness $\Sigma$ has a model. A sentence without quantifiers is equivalent to a universal one, so the atomic diagram of $\mathfrak{M}$ is true in this model. By @prop:mstr-diagram we can take it as an extension $\mathfrak{N}$ of $\mathfrak{M}$.

*The structure $\mathfrak{M}'$.* Take names for the elements of $N$, and let $\Sigma'$ be $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M}) \cup \operatorname{Diag}(\mathfrak{N})$, where an element of $M$ has the same name in both sets. The sentences of $\operatorname{Diag}(\mathfrak{N})$ in a finite part have a conjunction $\theta(m, n)$ without quantifiers, where $m$ is a tuple in $M$ and $n$ is a tuple of different elements of $N \setminus M$. So $\mathfrak{N} \models \exists y \, \theta(m, y)$. If this were false in $\mathfrak{M}$, then the universal sentence $\forall y \, \neg \theta(m, y)$ would be in $\Sigma$, and it would be true in $\mathfrak{N}$, a contradiction. So $\mathfrak{M} \models \exists y \, \theta(m, y)$, and there is a tuple $n'$ in $M$ with $\mathfrak{M} \models \theta(m, n')$. Give the names of $n$ the values $n'$. Then $\mathfrak{M}$ satisfies the finite part. By compactness $\Sigma'$ has a model. By @prop:mstr-diagram, applied to $\mathfrak{N}$, we can take it as an extension $\mathfrak{M}'$ of $\mathfrak{N}$ in which each name has its own element as value. The elementary diagram of $\mathfrak{M}$ is true in it, so $\mathfrak{M} \preccurlyeq \mathfrak{M}'$.
:::

::: lean lem:cpct-sandwich
:::

::: figure fig:cpct-sandwich {fig=f8-cpct-sandwich width=0.95}
The two chains in the proof. The inclusions in the zigzag are ordinary ones. In the upper row each structure is an elementary substructure of the next one. In the lower row all structures are models of $T$. Both chains go on without end, and they have the same union.
:::

::: proof {of=thm:cpct-chang-los-suszko}
*From 1 to 2.* Let $\forall x \, \exists y \, \theta$ be an axiom, $\mathfrak{M}$ the union and $a$ a tuple in $M$. Some $M_i$ contains $a$. There is a tuple $b$ in $M_i$ with $\mathfrak{M}_i \models \theta(a, b)$, and so $\mathfrak{M} \models \theta(a, b)$ by @prop:fol-substructure-qf.

*From 2 to 3.* This is the case $I = \mathbb{N}$.

*From 3 to 1.* We show that each model $\mathfrak{M}$ of $T_{\forall\exists}$ is a model of $T$. Let $\mathfrak{M}_0 = \mathfrak{M}$. Given a model $\mathfrak{M}_i$ of $T_{\forall\exists}$, take $\mathfrak{M}_i \subseteq \mathfrak{N}_i \subseteq \mathfrak{M}_{i + 1}$ from @lem:cpct-sandwich, with $\mathfrak{N}_i \models T$ and $\mathfrak{M}_i \preccurlyeq \mathfrak{M}_{i + 1}$. Then $\mathfrak{M}_{i + 1}$ is a model of $T_{\forall\exists}$ too, and we can go on. The two chains have the same union $\mathfrak{K}$. By 3, $\mathfrak{K}$ is a model of $T$, because it is the union of the $\mathfrak{N}_i$. By @thm:mstr-elementary-chain we have $\mathfrak{M} \preccurlyeq \mathfrak{K}$, because $\mathfrak{K}$ is the union of the $\mathfrak{M}_i$. So $\mathfrak{M}$ is a model of $T$.
:::

## Two kinds of orders

::: example ex:cpct-discrete (Dense and discrete orders)
The axioms of $\operatorname{DLO}$ in @def:dfn-dlo are universal sentences or $\forall\exists$-sentences. So unions of chains of dense orders without endpoints are dense orders without endpoints.

Let $T$ be the theory of $(\mathbb{Z}, <)$. In $\mathbb{Z}$ each point has a next one, and the usual axiom for this is
$$ \forall x \, \exists y \, \bigl( x < y \wedge \forall z \, \neg (x < z \wedge z < y) \bigr) . $$
It has a third block of quantifiers. Can we do better? By @ex:mstr-halved-steps the orders $2^{-n} \mathbb{Z}$ form a chain of models of $T$, and their union is dense. So the union is no model of $T$, and by the theorem $T$ is not inductive. The same chain shows that no set of $\forall\exists$-sentences in the language $\{<\}$ has the discrete orders without endpoints as its models.
:::

Add a function symbol $S$ for the next element. Now the axiom says $\forall x \, \forall z \, (x < S(x) \wedge \neg (x < z \wedge z < S(x)))$, and it is universal. There is no contradiction with the chain. For $x \in \mathbb{Z}$ the next element in $\frac{1}{2} \mathbb{Z}$ is $x + \frac{1}{2}$ and not $x + 1$. So with $S$ in the language $\mathbb{Z}$ is not a substructure of $\frac{1}{2} \mathbb{Z}$.

::: check chk:cpct-inductive

1. Which of these can be written as a $\forall\exists$-sentence in a suitable language: "there is a least element", "each element has finitely many predecessors", "each element is a square"?
2. Where does the proof use that $\mathfrak{N}$ satisfies the universal sentences with parameters from $M$, and not only the atomic diagram?
3. Is the theory of a finite structure inductive?
:::
