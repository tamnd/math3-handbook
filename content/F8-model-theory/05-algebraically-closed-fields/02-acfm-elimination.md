---
title: Elimination
---

This section proves that the theory $\operatorname{ACF}$ eliminates quantifiers. One proof covers all characteristics. The tool is the test of Chapter 4, and the algebra is the uniqueness of the algebraic closure.

## The theorem

::: theorem thm:acfm-elimination (Elimination for algebraically closed fields)
The theory $\operatorname{ACF}$ eliminates quantifiers. So for each $\mathcal{L}_{\mathrm{ring}}$-formula $\varphi(x)$ there is a quantifier-free formula $\theta(x)$ such that $\operatorname{ACF} \models \forall x \, (\varphi(x) \leftrightarrow \theta(x))$.
:::

We use condition 2 of @thm:qelm-test. Let $\mathfrak{M}$ and $\mathfrak{N}$ be algebraically closed fields with a common substructure $\mathfrak{A}$. Let $\varphi(x, a)$ be a conjunction of literals in one variable $x$, with a tuple $a$ in $A$. We must show that a solution in $M$ gives a solution in $N$. The language has the constants $0$ and $1$, so $A$ is not empty, and $A$ is a domain.

The domain $A$ already fixes the characteristic. The sentence $\chi_n$ has no quantifiers, so it has the same truth in $\mathfrak{A}$, in $\mathfrak{M}$ and in $\mathfrak{N}$ (@prop:fol-substructure-qf). So $M$ and $N$ have the same characteristic, although $\operatorname{ACF}$ does not decide it.

As Chapter 4 remarks after @thm:qelm-test, we may enlarge $\mathfrak{A}$ if $M$ and $N$ contain copies of the larger structure over $A$. We enlarge it twice, as @fig:acfm-test shows.

::: figure fig:acfm-test {fig=f8-acfm-test width=0.95}
The two fields of the test. Each contains the domain $A$, its field of fractions $k$ and the algebraic closure $C$ of $k$, and the two copies of $C$ are identified. A solution $b$ of a nontrivial equation lies in $C$. A solution of a system with no equation can lie outside $C$, and then $N$ has another one. The picture leaves out the sizes: $M$ and $N$ can be of any infinite size.
:::

::: lemma lem:acfm-common-closure (A common algebraically closed subfield)
Let $M$ and $N$ be algebraically closed fields with a common subring $A$. Then there are a subfield $C$ of $M$ and an embedding $\tau \colon C \to N$ with $\tau(c) = c$ for $c \in A$, such that $C$ is algebraically closed and each element of $M$ that is algebraic over $A$ lies in $C$.
:::

::: proof
Let $k_M$ be the set of quotients $u / v$ in $M$ with $u, v \in A$ and $v \neq 0$, and let $k_N$ be the same set in $N$. By @cor:idom-smallest-field both are subfields, and the maps $\operatorname{Frac} A \to k_M$ and $\operatorname{Frac} A \to k_N$ of @thm:idom-universal are isomorphisms. So there is an isomorphism $\sigma \colon k_M \to k_N$ with $\sigma(u / v) = u / v$.

Let $C$ be the set of the elements of $M$ that are algebraic over $k_M$, and let $C'$ be the same set in $N$ over $k_N$. By @prop:aclo-qbar-closed both are algebraically closed fields. So $C$ is an algebraic closure of $k_M$, and $C'$ is an algebraic closure of $k_N$. By @thm:aclo-uniqueness the isomorphism $\sigma$ extends to an isomorphism $\tau \colon C \to C'$. An element of $M$ that is algebraic over $A$ is algebraic over $k_M$, so it lies in $C$.
:::

::: proof (Proof of @thm:acfm-elimination)
By the lemma we may rename the elements of $C'$ and assume that $C$ is a subfield of both $M$ and $N$ that contains $A$. Each literal of $\varphi(x, a)$ is equivalent to $g(x) = 0$ or to $g(x) \neq 0$, with $g \in A[x]$. We drop the equations in which $g$ is the zero polynomial, since they hold for all $x$. Let $b \in M$ be a solution.

*Case 1: some equation $g(x) = 0$ remains.* Then $g$ is a nonzero polynomial with coefficients in $A$, and $g(b) = 0$. So $b$ is algebraic over $A$, and $b \in C$. A conjunction of literals with parameters in $C$ has the same truth in $C$, in $M$ and in $N$. So $b$ is a solution in $N$.

*Case 2: only inequations $g_1(x) \neq 0, \dots, g_s(x) \neq 0$ remain.* No $g_j$ is the zero polynomial, since $g_j(b) \neq 0$. A nonzero polynomial has finitely many roots in the domain $N$ (@prop:idom-roots). The field $N$ is infinite, since a finite field $\{c_1, \dots, c_n\}$ is not algebraically closed: $(x - c_1) \cdots (x - c_n) + 1$ has no root. So some element of $N$ is a root of no $g_j$, and it is a solution in $N$.

So condition 2 of @thm:qelm-test holds, and $\operatorname{ACF}$ eliminates quantifiers.
:::

The proof needs no elementary extension of $N$. The solution in $N$ is $b$ itself in Case 1, and any element outside finitely many roots in Case 2. If there are no literals at all, Case 2 applies with $s = 0$.

::: example ex:acfm-small-eliminations (Three eliminations)
In each algebraically closed field these equivalences hold for all $a, b, c, d$.

1. $\exists x \, (a x = 1)$ is equivalent to $a \neq 0$.
2. $\exists x \, (x^2 = a)$ is equivalent to $0 = 0$.
3. $\exists x \, (x^2 + ax + b = 0 \wedge x^2 + cx + d = 0)$ is equivalent to $R(a, b, c, d) = 0$, by @prop:acfm-common-root.

The first one holds in each field. The second one fails in $\mathbb{R}$ for $a = -1$, and in $\mathbb{F}_3$ for $a = 2$.
:::

## Consequences

::: corollary cor:acfm-complete (Completeness and model completeness)
1. For $p = 0$ and for each prime $p$, the theory $\operatorname{ACF}_p$ eliminates quantifiers and is complete.
2. The theory $\operatorname{ACF}$ is model complete. If $K \subseteq L$ are algebraically closed fields, then $K \preccurlyeq L$.
3. $\operatorname{ACF}$ is a model companion of the theory of fields. A field is existentially closed for the theory of fields if and only if it is algebraically closed.
:::

::: proof
1. A model of $\operatorname{ACF}_p$ is a model of $\operatorname{ACF}$. So each equivalence of @thm:acfm-elimination holds modulo $\operatorname{ACF}_p$, and $\operatorname{ACF}_p$ eliminates quantifiers. It has a model, an algebraic closure of $\mathbb{F}_p$ or of $\mathbb{Q}$ (@thm:aclo-existence). For a prime $p$ the field $\mathbb{F}_p$ embeds into each field of characteristic $p$. For $p = 0$ the ring $\mathbb{Z}$, as an $\mathcal{L}_{\mathrm{ring}}$-structure, embeds into each field of characteristic $0$. So $\operatorname{ACF}_p$ is complete by part 1 of @prop:qelm-complete.

2. This is part 2 of @prop:qelm-elementary, with the definition @def:qelm-model-complete.

3. We check @def:qelm-model-companion. $\operatorname{ACF}$ is model complete by part 2. Each field lies in an algebraically closed field (@thm:aclo-existence). Each algebraically closed field is a field. The theory of fields is inductive (@def:cpct-inductive-theory), since its axioms are $\forall\exists$-sentences. So by part 2 of @thm:qelm-companion the models of $\operatorname{ACF}$ are exactly the existentially closed fields.
:::

Part 1 is a second proof of @prop:dfn-acf-complete. That proof counted models: it took from algebra that two algebraically closed fields of the same characteristic and the same uncountable size are isomorphic, and then it used the test of Vaught. The proof here uses less. It needs the uniqueness of the algebraic closure, and no transcendence bases.

Part 3 completes @exr:qelm-fields of Chapter 4, which proves the direction from existentially closed to algebraically closed. In words: if a system of polynomial equations and inequations with coefficients in an algebraically closed field $K$ has a solution in some larger field, then it has a solution in $K$. Section 5.4 uses this.

::: pitfall pit:acfm-not-complete (Elimination without completeness)
A theory that eliminates quantifiers need not be complete. For $\operatorname{ACF}$ a sentence $\sigma$ is equivalent to a quantifier-free sentence. Such a sentence is built from equations between closed terms, and these say $n \cdot 1 = m \cdot 1$ for integers $n$ and $m$. So $\sigma$ is equivalent to a Boolean combination of the sentences $\chi_n$. Its truth depends on the characteristic, and only on it.
:::

::: check chk:acfm-elimination
1. In the proof, why is $b \in C$ in Case 1? Which property of $C$ do you use?
2. Find a quantifier-free formula that is equivalent in $\operatorname{ACF}$ to $\exists x \, (x^2 = a \wedge x \neq 0)$.
3. Is $\overline{\mathbb{Q}}$ an elementary substructure of $\mathbb{C}$? Is $\mathbb{Q}$ one?
:::
