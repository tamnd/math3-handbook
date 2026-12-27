---
title: One size decides
---

In three rows of the table at the start of this chapter each uncountable size has exactly one model. For a set its size decides everything. For a vector space over $\mathbb{Q}$ and for an algebraically closed field of characteristic $0$ a dimension decides, and an uncountable model has only one possible dimension: its own size. This section checks the whole table and plans the proof that all uncountable sizes agree.

**The standing hypothesis.** In this chapter $\mathcal{L}$ is a countable language and $T$ is a complete $\mathcal{L}$-theory with infinite models, if we do not say otherwise. Since $T$ is complete, it has no finite models. By @cor:mstr-each-size it has a model of each infinite size.

::: example ex:mcat-size-table (Five theories in five sizes)
Let $I(T, \kappa)$ be the number of the models of $T$ of size $\kappa$ up to isomorphism.

1. *Infinite sets.* A set is determined by its size, so each entry is $1$.
2. *Vector spaces over $\mathbb{Q}$, not $0$.* Let $V$ have dimension $d \geq 1$. If $d$ is finite or $\aleph_0$, then $\lvert V \rvert = \aleph_0$. If $d$ is uncountable, then $\lvert V \rvert = d$. So the size $\aleph_0$ has the dimensions $1, 2, 3, \dots, \aleph_0$, and each uncountable size $\kappa$ has the one dimension $\kappa$.
3. *Algebraically closed fields of characteristic $0$.* The count is the same with the transcendence degree $0, 1, 2, \dots, \aleph_0$ in the place of the dimension (@prop:mstr-spectra).
4. *Two infinite classes.* Let $E$ be an equivalence relation with exactly two classes, both infinite. A model is determined by the sizes $\lambda \leq \mu$ of its classes, and its own size is $\mu$. So $I(T, \aleph_0) = 1$ and $I(T, \aleph_1) = 2$. For $\mu = \aleph_n$ the cardinal $\lambda$ is one of $\aleph_0, \dots, \aleph_n$, which gives $n + 1$ models. For $\mu = \aleph_\omega$ there are $\aleph_0$ possibilities. The theory is complete by @thm:mstr-vaught, since it is $\aleph_0$-categorical and has no finite models.
5. *Dense orders without endpoints.* There is one countable model by Cantor's theorem. For $\kappa = \aleph_1$ there are $2^{\aleph_1}$ models (@exr:mstr-many-orders). The solution of that exercise puts blocks $D_\alpha$ for $\alpha < \omega_1$ one after the other, and in each block it makes one of two choices. With one block for each ordinal $\alpha < \kappa$ the same proof gives $2^\kappa$ models of size $\kappa$, for every uncountable $\kappa$. There are no more, since a countable language has at most $2^\kappa$ structures with the universe $\kappa$.
:::

In the first three rows all uncountable entries are $1$, and in the last two rows none of them is. The theory of row 4 is $\aleph_0$-categorical, and this does not help in the uncountable sizes.

::: definition def:mcat-uncountably-categorical (Uncountably categorical theory)
An **uncountably categorical theory** is a complete theory with infinite models in a countable language that is $\kappa$-categorical for each uncountable cardinal $\kappa$.
:::

In 1954 Łoś asked if a complete theory in a countable language that is categorical in one uncountable size is categorical in all of them [@los1954]. Morley proved it in his thesis of 1962, and the paper appeared in 1965 [@morley1965]. We shall prove more. The next two properties do not speak about categoricity, and together they are equivalent to it. The first is that $T$ is ω-stable. The second is that no infinite definable set stays the same while the model around it grows.

## The plan of the proof

@fig:mcat-plan shows the four steps. Let $T$ be categorical in one uncountable size $\kappa$.

::: figure fig:mcat-plan {fig=f8-mcat-plan width=0.95}
The four steps of the proof and the results that each step uses. The first step and the third step use that $T$ is categorical in one uncountable size. The other two steps use only the results of the steps above them. The picture leaves out the results of earlier chapters except for one in each step.
:::

1. *Few types.* An indiscernible sequence of order type $\kappa$ generates a model of size $\kappa$ that realizes only countably many types over each countable set. If $T$ is not ω-stable, there is also a model of size $\kappa$ that realizes uncountably many. So $T$ is ω-stable.
2. *Prime models.* In an ω-stable theory each subset $A$ of a model has a prime model over it. It is built in steps, and each step adds an element with an isolated type. A map defined on $A$ extends along the steps.
3. *No two sizes.* Suppose that some infinite definable set stays the same in a larger model. Then we build a model of size $\kappa$ in which this set is countable. But there is also a model of size $\kappa$ in which each infinite definable set has size $\kappa$. So this cannot happen.
4. *A dimension.* From the two properties we find a strongly minimal formula $\varphi(x, a)$ with parameters from the prime model. Let $\mathfrak{M}$ have size $\lambda > \aleph_0$. By step 3 the set $\varphi(\mathfrak{M}, a)$ has size $\lambda$, and so has a basis of it. By step 3 again, $\mathfrak{M}$ is prime over this set. So a bijection of two bases extends to an isomorphism of the models.

Step 4 does not use the size $\kappa$ any more. It works for each uncountable $\lambda$, and this is why one size decides about all others.

::: example ex:mcat-plan-fields (The steps in a known case)
For $\operatorname{ACF}_0$ each step is familiar.

1. The theory is ω-stable, by a count of prime ideals (@ex:morr-stable-examples).
2. The prime model over a subset $A$ of a field $K$ is the algebraic closure of $\mathbb{Q}(A)$ in $K$. This is @ex:mcat-acf-prime.
3. Each infinite definable subset of $K$ is cofinite (@cor:acfm-line), so it grows when $K$ grows.
4. The formula $x = x$ is strongly minimal and needs no parameters. A basis is a transcendence basis.

In this case $K$ is equal to its strongly minimal set. In general the model is larger than the set, as in @ex:mcat-group-four, and step 2 closes the gap.
:::

::: check chk:mcat-opening

1. Let $T$ be the theory of an equivalence relation with exactly three classes, all infinite. Find $I(T, \aleph_0)$ and $I(T, \aleph_1)$.
2. Why does the size $\aleph_0$ have many entries in the row of the vector spaces over $\mathbb{Q}$, but $\aleph_1$ has one?
3. Which of the four steps use that $T$ is categorical in some uncountable size?
:::
