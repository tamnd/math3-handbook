---
title: The theorem
---

All parts are ready. This section puts them together. First we show that in an ω-stable theory without Vaughtian pairs the dimension of one definable set decides the whole model.

## The dimension of a model

For this subsection let $T$ be an ω-stable theory in a countable language without Vaughtian pairs. By @prop:mcat-minimal-formula there are a prime model $\mathfrak{M}_0$ and a strongly minimal formula $\varphi(x, a)$ with $a$ in $M_0$. We fix both.

*Copies of $a$.* Let $\mathfrak{M}$ be a model of $T$. There is an elementary embedding of $\mathfrak{M}_0$ into $\mathfrak{M}$. The image $a'$ of $a$ has the same type over $\emptyset$ as $a$. We call each tuple $a'$ in $M$ with this type a *copy* of $a$, and we write $D(\mathfrak{M}, a')$ for the set $\varphi(\mathfrak{M}, a')$. By part 3 of @prop:morr-sm-tests "$\varphi(x, a)$ is strongly minimal" is expressed by a set of formulas about $a$, one for each $\psi$. So $\varphi(x, a')$ is strongly minimal too. By @cor:morr-acl-pregeometry and @thm:morr-bases the set $D(\mathfrak{M}, a')$ has a basis over $a'$, and all bases have the same number of elements. We write $\dim(\mathfrak{M}, a')$ for this number.

::: lemma lem:mcat-dimension-decides (The dimension decides the model)
Let $T$, $\mathfrak{M}_0$ and $\varphi(x, a)$ be as above. Let $\mathfrak{M}$ and $\mathfrak{N}$ be models of $T$ with copies $a'$ in $M$ and $a''$ in $N$ of $a$.

1. No proper elementary substructure of $\mathfrak{M}$ contains $D(\mathfrak{M}, a')$ and $a'$.
2. If $\dim(\mathfrak{M}, a') = \dim(\mathfrak{N}, a'')$, then there is an isomorphism from $\mathfrak{M}$ to $\mathfrak{N}$ that maps $a'$ to $a''$.
3. If $\mathfrak{M}$ is uncountable, then $\dim(\mathfrak{M}, a') = \lvert M \rvert$.
:::

::: proof
1. Let $\mathfrak{M}_1 \preccurlyeq \mathfrak{M}$ contain both, and suppose that $M_1 \neq M$. Then $\varphi(\mathfrak{M}_1, a') = D(\mathfrak{M}, a') \cap M_1 = D(\mathfrak{M}, a')$, and this set is infinite. So $\mathfrak{M}_1 \preccurlyeq \mathfrak{M}$ is a Vaughtian pair, against the hypothesis.
2. The proof has three steps.

   *From the bases to the strongly minimal sets.* The map $a' \mapsto a''$ is partial elementary, since both tuples have the type of $a$. The dimensions are equal. So part 1 of @thm:morr-dimension-model gives a partial elementary map $F$ that maps $a'$ to $a''$ and restricts to a bijection from $D(\mathfrak{M}, a')$ to $D(\mathfrak{N}, a'')$. Let $A$ be the set of the elements of $D(\mathfrak{M}, a')$ and the entries of $a'$, and restrict $F$ to $A$.

   *From the strongly minimal set to the model.* By part 1 of @thm:mcat-prime-over some elementary substructure of $\mathfrak{M}$ contains $A$ and is constructed over $A$. By part 1 above it is $\mathfrak{M}$ itself. So $\mathfrak{M}$ is a prime model over $A$ (part 2 of @thm:mcat-prime-over). Hence $F \colon A \to N$ extends to an elementary embedding $G \colon \mathfrak{M} \to \mathfrak{N}$.

   *The map $G$ is onto.* The image $G(M)$ is the universe of an elementary substructure of $\mathfrak{N}$. It contains $F(A)$, that is, $D(\mathfrak{N}, a'')$ and $a''$. By part 1 for $\mathfrak{N}$ it is all of $N$.
3. Suppose first that $D(\mathfrak{M}, a')$ has fewer than $\lvert M \rvert$ elements. By @thm:mstr-downward there is an elementary substructure of $\mathfrak{M}$ that contains $D(\mathfrak{M}, a')$ and $a'$ and has at most $\lvert D(\mathfrak{M}, a') \rvert + \aleph_0 < \lvert M \rvert$ elements. This contradicts part 1. So $\lvert D(\mathfrak{M}, a') \rvert = \lvert M \rvert$. Let $B$ be a basis of $D(\mathfrak{M}, a')$ over $a'$. Then $D(\mathfrak{M}, a')$ lies in the algebraic closure of $B$ and $a'$, which has at most $\lvert B \rvert + \aleph_0$ elements by part 5 of @prop:mstr-closure-rules. Since $\lvert M \rvert > \aleph_0$, we get $\lvert B \rvert = \lvert M \rvert$.
:::

@fig:mcat-isomorphism shows part 2. Each row extends the map of the row below. The first extension uses algebraic closure in the strongly minimal set, and the second uses the prime model over a set.

::: figure fig:mcat-isomorphism {fig=f8-mcat-isomorphism width=0.9}
The isomorphism of two models with equal dimensions. The bijection $g$ of the bases extends to the map $F$ of the strongly minimal sets, and $F$ extends to the map $G$ of the models. The parameters $a'$ and $a''$, which belong to all three rows, are not shown.
:::

## Morley's theorem

::: theorem thm:mcat-baldwin-lachlan (Baldwin and Lachlan)
Let $T$ be a complete theory with infinite models in a countable language. These are equivalent.

1. $T$ is $\kappa$-categorical for some uncountable cardinal $\kappa$.
2. $T$ is ω-stable and has no Vaughtian pair.
3. $T$ is $\lambda$-categorical for each uncountable cardinal $\lambda$.
:::

::: proof
*1 implies 2.* By @thm:mcat-omega-stable the theory is ω-stable. By @cor:mcat-no-pair it has no Vaughtian pair.

*2 implies 3.* Let $\mathfrak{M}$ and $\mathfrak{N}$ be models of $T$ of the uncountable size $\lambda$. Choose copies $a'$ in $M$ and $a''$ in $N$ of $a$. By part 3 of @lem:mcat-dimension-decides both dimensions are $\lambda$. By part 2 the models are isomorphic. There is a model of size $\lambda$ by @cor:mstr-each-size.

*3 implies 1.* Take $\kappa = \aleph_1$.
:::

The equivalence of 1 and 3 is **Morley's categoricity theorem**.

::: theorem thm:mcat-morley (Morley's categoricity theorem)
Let $T$ be a complete theory in a countable language with infinite models. If $T$ is $\kappa$-categorical for one uncountable cardinal $\kappa$, then $T$ is $\lambda$-categorical for every uncountable cardinal $\lambda$.
:::

::: proof
This is "1 implies 3" of @thm:mcat-baldwin-lachlan.
:::

*Where the hypotheses are used.* The language is countable, and we used this for the number of types in @thm:mcat-few-types and in each count with $\aleph_0$. In Section 11.9 we state a version for larger languages. The word "uncountable" is needed on both sides. The theory of dense orders without endpoints is $\aleph_0$-categorical and has many models of size $\aleph_1$. The theory of algebraically closed fields of characteristic $0$ is categorical in all uncountable sizes and not in $\aleph_0$. The step from $\kappa$ to $\lambda$ went through part 2 of the theorem, in which no cardinal appears.

::: example ex:mcat-table-again (The table again)
Now each row of @fig:mcat-opening has a reason.

1. For infinite sets, for vector spaces over $\mathbb{Q}$ and for $\operatorname{ACF}_0$ the formula $x = x$ is strongly minimal over $\emptyset$, and $D(\mathfrak{M}) = M$. The dimension is the size of the set, the dimension of the space, and the transcendence degree.
2. The theory of two infinite classes is ω-stable and has a Vaughtian pair (@ex:mcat-pair-classes). So it is categorical in no uncountable size, as the entries $2, 3, 4$ and $\aleph_0$ show.
3. The theory of dense orders without endpoints is not ω-stable (@ex:mcat-not-stable). So it is categorical in no uncountable size.

In @ex:mcat-group-four the set $D$ is the subgroup $\{x : 2x = 0\}$, a vector space over $\mathbb{F}_2$, and its dimension is the size of a basis of the whole group. A model has the same size as its basis, so here the theory is categorical in $\aleph_0$ too.
:::

The theorem also gives a test in the other direction. To show that a complete theory in a countable language is not uncountably categorical, it is enough to find one Vaughtian pair, or uncountably many types over one countable set. No uncountable model has to be counted.

::: check chk:mcat-theorem

1. Where does the proof of @lem:mcat-dimension-decides use that there is no Vaughtian pair? Find all places.
2. Why is it not enough in the proof of "2 implies 3" that $\mathfrak{M}$ embeds elementarily into $\mathfrak{N}$ and $\mathfrak{N}$ into $\mathfrak{M}$?
3. Let $T$ be uncountably categorical and let $\mathfrak{M} \prec \mathfrak{N}$ be two models of size $\aleph_1$ with $M \neq N$. Are they isomorphic? Can $D(\mathfrak{M}, a')$ be equal to $D(\mathfrak{N}, a')$?
:::
