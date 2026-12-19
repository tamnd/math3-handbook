---
title: Categoricity and Vaught's test
---

A theory with an infinite model has models of each infinite size (@cor:lsk-no-fixed-size), so it cannot describe one infinite structure up to isomorphism. It may still describe the models of one size up to isomorphism. This section shows that this weaker property is enough to make a theory complete.

## Dense linear orders

::: definition def:dfn-dlo (Dense linear order without endpoints)
Let $\mathcal{L} = \{<\}$. A **dense linear order** without endpoints is a linear order that satisfies
$$
\forall x \, \forall y \, (x < y \to \exists z \, (x < z \wedge z < y)) , \qquad \forall x \, \exists y \, (y < x) , \qquad \forall x \, \exists y \, (x < y) .
$$
The first sentence says that the order is *dense*, and the other two say that there is no least and no greatest element. Let $\mathrm{DLO}$ be the theory axiomatized by these three sentences and the three axioms of linear orders.
:::

::: lean def:dfn-dlo
:::

The rationals $(\mathbb{Q}, <)$ and the reals $(\mathbb{R}, <)$ are models of $\mathrm{DLO}$, and so is each open interval of them. The order $(\mathbb{Z}, <)$ is not dense, since no integer lies between $0$ and $1$. A model of $\mathrm{DLO}$ is infinite: from one element $a$, the axioms give $b > a$, then $c > b$, and so on.

## Cantor's theorem

The proof of the next theorem builds an isomorphism from finite pieces. A *finite partial isomorphism* from $(A, <)$ to $(B, <)$ is a map $p$ from a finite set $D \subseteq A$ to $B$ such that $a < a'$ implies $p(a) < p(a')$ for all $a, a' \in D$. Such a $p$ is injective, since $a \neq a'$ in a linear order gives $a < a'$ or $a' < a$.

::: lemma lem:dfn-extension (One step of back and forth)
Let $(A, <)$ and $(B, <)$ be models of $\mathrm{DLO}$, and let $p$ be a finite partial isomorphism from $A$ to $B$. For each $a \in A$ there is $b \in B$ such that $p \cup \{(a, b)\}$ is a finite partial isomorphism. For each $b \in B$ there is $a \in A$ such that $p \cup \{(a, b)\}$ is a finite partial isomorphism.
:::

::: proof
Let the domain of $p$ be $\{c_1, \dots, c_k\}$ with $c_1 < \dots < c_k$, so that $p(c_1) < \dots < p(c_k)$. If $a = c_i$ for some $i$, let $b = p(c_i)$. Otherwise $a$ lies in one of the gaps: below $c_1$, between $c_i$ and $c_{i + 1}$, or above $c_k$. Choose $b$ in the matching gap of $B$: below $p(c_1)$, which exists since $B$ has no least element; strictly between $p(c_i)$ and $p(c_{i + 1})$, which exists since $B$ is dense; or above $p(c_k)$. If $k = 0$, any $b$ will do. Then $b$ has the same position relative to the $p(c_i)$ as $a$ relative to the $c_i$, so the extended map keeps the order. The second claim follows by the same argument with $A$ and $B$ exchanged, applied to $p^{-1}$.
:::

::: theorem thm:dfn-cantor (Cantor's theorem on countable dense orders)
Any two countable models of $\mathrm{DLO}$ are isomorphic. So each countable dense linear order without endpoints is isomorphic to $(\mathbb{Q}, <)$.
:::

::: proof
Let $(A, <)$ and $(B, <)$ be countable models. They are infinite, so we can list them as $A = \{a_0, a_1, a_2, \dots\}$ and $B = \{b_0, b_1, b_2, \dots\}$. We build finite partial isomorphisms $p_0 \subseteq p_1 \subseteq p_2 \subseteq \cdots$, starting with the empty map $p_0$.

- *Forth.* At step $2n + 1$, let $a$ be the first element of the list of $A$ that is not in the domain of $p_{2n}$. By @lem:dfn-extension choose $b$ with $p_{2n + 1} = p_{2n} \cup \{(a, b)\}$ a finite partial isomorphism.
- *Back.* At step $2n + 2$, let $b$ be the first element of the list of $B$ that is not in the range of $p_{2n + 1}$. Choose $a$ with $p_{2n + 2} = p_{2n + 1} \cup \{(a, b)\}$ a finite partial isomorphism.

Let $p$ be the union of all $p_k$. It is a map, since the $p_k$ extend each other. It keeps the order, since any two points of its domain lie in the domain of one $p_k$. The forth steps put $a_0, \dots, a_n$ into the domain by step $2n + 1$, since each forth step takes the first missing element. So the domain is $A$, and by the back steps the range is $B$. So $p$ is a bijection from $A$ onto $B$ that keeps the order. Its inverse keeps the order too: if $p(a) < p(a')$, then $a' < a$ and $a' = a$ are impossible. So $p$ is an isomorphism.
:::

::: lean thm:dfn-cantor
:::

@fig:dfn-back-and-forth shows one forth step and one back step. The method is called **back and forth**. A proof that uses only forth steps gives a map defined on all of $A$ that keeps the order, but it may miss points of $B$. The back steps make the map onto.

::: figure fig:dfn-back-and-forth {fig=f2-dfn-back-and-forth width=0.95}
Two steps of the proof of @thm:dfn-cantor, with two pairs matched before. Forth: the new point $a$ of $A$ lies between the first and the second matched point, so its partner $b$ is chosen between their partners in $B$, which is possible since $B$ is dense. Back: the new point $b'$ of $B$ lies above all matched points, so its partner $a'$ is chosen above all matched points of $A$, which is possible since $A$ has no greatest element.
:::

## Categorical theories

::: definition def:dfn-categorical (Categorical theory)
Let $K$ be an infinite set. A theory $T$ is **categorical** in the size of $K$ when $T$ has a model whose universe is in bijection with $K$, and any two such models are isomorphic. It is *countably categorical* when this holds for $K = \mathbb{N}$.
:::

::: lean def:dfn-categorical
:::

By @thm:dfn-cantor, $\mathrm{DLO}$ is countably categorical. It is not categorical in the size of $\mathbb{R}$. The orders $(\mathbb{R}, <)$ and $\mathbb{R} \setminus \{0\}$ with the usual order are both models, and both have the size of $\mathbb{R}$. In $(\mathbb{R}, <)$ each nonempty set with an upper bound has a least upper bound. In the second order the set of negative numbers has the upper bound $1$ but no least upper bound. An isomorphism keeps least upper bounds, so the two orders are not isomorphic.

::: theorem thm:dfn-vaught (Vaught's test)
Let $\mathcal{L}$ be countable, and let $T$ be a theory in $\mathcal{L}$ with a model, with no finite models, and categorical in the size of some infinite set $K$. Then $T$ is complete.
:::

::: proof
Suppose that $T$ is not complete. Then there is a sentence $\sigma$ with $T \not\models \sigma$ and $T \not\models \neg \sigma$. So $T \cup \{\neg \sigma\}$ and $T \cup \{\sigma\}$ both have models, and these models are infinite, since $T$ has no finite models. By @cor:lsk-no-fixed-size each of the two theories has a model whose universe is in bijection with $K$. Both models are models of $T$, so they are isomorphic. But one satisfies $\sigma$ and the other does not, which contradicts @thm:fol-isomorphism-invariance.
:::

::: lean thm:dfn-vaught
:::

::: proposition prop:dfn-dlo-complete (DLO is complete)
The theory $\mathrm{DLO}$ is complete. So $\operatorname{Th}(\mathbb{Q}, <) = \operatorname{Th}(\mathbb{R}, <) = \mathrm{DLO}$, and $(\mathbb{Q}, <) \equiv (\mathbb{R}, <)$.
:::

::: proof
The theory $\mathrm{DLO}$ has the model $(\mathbb{Q}, <)$, it has no finite models, and it is countably categorical by @thm:dfn-cantor. By @thm:dfn-vaught it is complete. The rest follows from @prop:dfn-complete-iff-equivalent.
:::

::: lean prop:dfn-dlo-complete
:::

So the sentences of $\{<\}$ that are true in $(\mathbb{Q}, <)$ are exactly those that follow from six axioms. To decide whether $(\mathbb{Q}, <)$ satisfies $\sigma$, we may look at any model of $\mathrm{DLO}$, of any size. @sec:dfn-quantifier-elimination gives a second proof of @prop:dfn-dlo-complete that also gives an algorithm.

## Algebraically closed fields

The same test applies to fields. We state the algebraic part without proof. It needs the transcendence bases of field theory, which the algebra volumes treat.

::: proposition prop:dfn-acf-complete (ACF is complete)
Let $p$ be $0$ or a prime. Any two algebraically closed fields of characteristic $p$ whose universes are in bijection with an uncountable set are isomorphic. So $\mathrm{ACF}_p$ is categorical in each uncountable size, and $\mathrm{ACF}_p$ is complete.
:::

::: proof
We take the first claim from algebra. For the second, $\mathrm{ACF}_p$ has a model: for $p = 0$ the field $\mathbb{C}$, and for a prime $p$ an algebraic closure of $\mathbb{F}_p$. It has no finite model. If $K = \{c_1, \dots, c_n\}$ is a finite field, then the polynomial $(x - c_1) \cdots (x - c_n) + 1$ takes the value $1$ at each element, so it has no root in $K$. The language $\mathcal{L}_{\mathrm{ring}}$ is countable. By @thm:dfn-vaught, $\mathrm{ACF}_p$ is complete.
:::

::: lean prop:dfn-acf-complete
:::

$\mathrm{ACF}_0$ is not countably categorical. The field of the complex numbers that are roots of polynomials with rational coefficients is countable and algebraically closed. An algebraic closure of the field of rational functions $\mathbb{Q}(t)$ is also countable, and it contains the element $t$, which is not a root of any such polynomial. An isomorphism of fields is the identity on $\mathbb{Q}$, so it keeps this property, and the two fields are not isomorphic.

::: check chk:dfn-categoricity
1. Find two elements of $(\mathbb{Z}, <)$ with nothing between them. Which axiom of $\mathrm{DLO}$ fails?
2. Are $(\mathbb{Q}, <)$ and the rationals in the interval $(0, 1)$ with their order isomorphic?
3. Let $\mathcal{L} = \emptyset$, with equality as the only symbol, and $T = \operatorname{Cn}(\emptyset)$. Show that $T$ is categorical in each infinite size but not complete. Which hypothesis of @thm:dfn-vaught fails?
:::
