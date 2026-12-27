---
title: The big model
---

Many arguments need a model that contains all the small models of a theory and has many automorphisms. This section builds such a model and fixes a convention for its use. Then definable and algebraic closure become questions about automorphisms.

## A model with many automorphisms

::: theorem thm:mtyp-big-model (The big model)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure and $\kappa \geq \lvert \mathcal{L} \rvert$ a cardinal. There is an elementary extension $\mathfrak{U}$ of $\mathfrak{M}$ with three properties.

1. $\mathfrak{U}$ is $\kappa^+$-saturated.
2. Each partial elementary map $f \colon A \to U$ from $\mathfrak{U}$ to $\mathfrak{U}$ with $\lvert A \rvert \leq \kappa$ extends to an automorphism of $\mathfrak{U}$.
3. Each $\mathfrak{N} \equiv \mathfrak{M}$ with $\lvert N \rvert \leq \kappa$ has an elementary embedding into $\mathfrak{U}$.
:::

::: proof
*The chain.* If $M$ is finite, take $\mathfrak{U} = \mathfrak{M}$. Let $M$ be infinite. By recursion let $\mathfrak{M}_0 = \mathfrak{M}$, let $\mathfrak{M}_{\alpha + 1}$ be a $\lvert M_\alpha \rvert^+$-saturated elementary extension of $\mathfrak{M}_\alpha$, and take unions at limits, for $\alpha < \kappa^+$. The successor step exists by @thm:mtyp-saturated-exists with the cardinal $\lvert M_\alpha \rvert + \lvert \mathcal{L} \rvert$. Let $\mathfrak{U}$ be the union. It is an elementary extension of each $\mathfrak{M}_\alpha$ (@thm:mstr-elementary-chain). A subset of $U$ of size at most $\kappa$ lies in some $M_\alpha$, since $\kappa^+$ is regular (@thm:cof-successor-regular).

*Property 1.* Let $A \subseteq U$ with $\lvert A \rvert \leq \kappa$, and $p \in S_1(A)$. Then $A \subseteq M_\alpha$ for some $\alpha$, and $\lvert A \rvert < \lvert M_\alpha \rvert^+$. By @rem:mtyp-extension-types, $p$ is a type in $\mathfrak{M}_\alpha$, so $\mathfrak{M}_{\alpha + 1}$ realizes it.

*Property 2.* Choose $\beta_0 < \kappa^+$ with $A \cup f(A) \subseteq M_{\beta_0}$. For $\eta < \kappa^+$ let $\beta_{\eta + 1} = \beta_\eta + 2$, and for a limit $\eta$ let $\beta_\eta$ be the supremum of the earlier ones; it is below $\kappa^+$ by regularity. We build partial elementary maps $f_\eta$ from $\mathfrak{U}$ to $\mathfrak{U}$, each extending the earlier ones, with domain and range in $M_{\beta_\eta}$. Let $f_0 = f$, and take unions at limits. Since $\mathfrak{M}_\beta \preccurlyeq \mathfrak{U}$ for each $\beta$, a map between subsets of the $M_\beta$ is partial elementary in $\mathfrak{U}$ exactly when it is partial elementary between the $\mathfrak{M}_\beta$.

Given $f_\eta$, let $\beta = \beta_\eta$. Its domain has size at most $\lvert M_\beta \rvert$, and $\mathfrak{M}_{\beta + 1}$ is $\lvert M_\beta \rvert^+$-saturated. By @lem:mtyp-extend-many, $f_\eta$ extends to a partial elementary $g \colon M_\beta \to M_{\beta + 1}$. In the same way $g^{-1}$ extends to a partial elementary $h \colon M_{\beta + 1} \to M_{\beta + 2}$. Let $f_{\eta + 1} = h^{-1}$. Its domain contains $M_\beta$, its range is $M_{\beta + 1} \supseteq M_\beta$, and both lie in $M_{\beta_{\eta + 1}}$. Since $\beta_\eta \geq \eta$, each $M_\alpha$ lies in some $M_{\beta_\eta}$. So the union of all $f_\eta$ is partial elementary from $U$ onto $U$, an automorphism.

*Property 3.* The empty map from $\mathfrak{N}$ to $\mathfrak{U}$ is partial elementary, since $\mathfrak{N} \equiv \mathfrak{M} \equiv \mathfrak{U}$. Apply @lem:mtyp-extend-many with the cardinal $\kappa^+$.
:::

::: definition def:mtyp-big-model (The big model convention)
Fix a complete theory $T$ with infinite models and a cardinal $\kappa \geq \lvert \mathcal{L} \rvert$ that is at least the size of each set that the argument needs. A **big model** of $T$ is a model $\mathbb{U}$ with the properties of @thm:mtyp-big-model for $\kappa$. A set is *small* if its size is at most $\kappa$. A *model* is a small elementary substructure of $\mathbb{U}$, and parameter sets are small subsets of $U$.
:::

By property 3 each model of $T$ of size at most $\kappa$ is isomorphic to a model in this sense. Inside $\mathbb{U}$ each type over a small set is realized, and two tuples with the same type over a small set $A$ are moved one to the other by an automorphism over $A$. The convention forbids a few steps. The set $U$ is not small, so we take no types over $U$ and do not ask $\mathbb{U}$ to realize them. Let $p$ be a type over a small set, and let each formula of $p$ have infinitely many solutions. The set $R$ of all realizations of $p$ is not small either: otherwise $p \cup \{x \neq r : r \in R\}$ would be realized. If an argument needs a larger set, it needs a larger $\kappa$, chosen at the start. Chapter 12 uses the convention from Section 12.5 on, and so does the planned volume F19.

## Closure and automorphisms

Let $\operatorname{Aut}(\mathbb{U}/A)$ be the group of the automorphisms of $\mathbb{U}$ that fix each element of $A$. The *orbit* of a tuple $b$ over $A$ is the set of the images $\sigma(b)$ with $\sigma \in \operatorname{Aut}(\mathbb{U}/A)$.

::: theorem thm:mtyp-automorphisms (Closure by automorphisms)
Let $A \subseteq U$ be small and $b$ a tuple in $\mathbb{U}$.

1. The orbit of $b$ over $A$ is the set of the realizations of $\operatorname{tp}(b/A)$ in $\mathbb{U}$.
2. An element $b$ lies in $\operatorname{dcl}(A)$ if and only if each $\sigma \in \operatorname{Aut}(\mathbb{U}/A)$ fixes it.
3. An element $b$ lies in $\operatorname{acl}(A)$ if and only if its orbit over $A$ is finite.
4. Let $X \subseteq U^n$ be definable with parameters, and $\sigma(X) = X$ for each $\sigma \in \operatorname{Aut}(\mathbb{U}/A)$. Then $X$ is definable over $A$. Conversely, each such $\sigma$ maps a set definable over $A$ onto itself.
:::

::: proof
1. An automorphism over $A$ keeps the formulas over $A$, so $\sigma(b)$ realizes $\operatorname{tp}(b/A)$. Conversely, if $c$ realizes it, then the identity on $A$ with $b \mapsto c$ is partial elementary by @prop:mtyp-same-type. Its domain is small, so it extends to an automorphism by property 2.

2. If $b$ is the only solution of $\varphi(x, a)$ with $a$ in $A$, then $\sigma(b)$ is a solution too, so $\sigma(b) = b$. Conversely, let $b \notin \operatorname{dcl}(A)$, and let $\Sigma(x) = \operatorname{tp}(b/A) \cup \{x \neq b\}$. A finite part follows from $\{\varphi, x \neq b\}$ for some $\varphi \in \operatorname{tp}(b/A)$. Since $\varphi$ does not define $\{b\}$, it has another solution. So $\Sigma$ is a partial type over the small set $A \cup \{b\}$, and some $c$ realizes it (@lem:mtyp-one-variable). By part 1 some $\sigma$ maps $b$ to $c \neq b$.

3. If $b$ lies in a finite set defined by $\varphi(x, a)$ over $A$, then its orbit lies in that set. Conversely, let $b \notin \operatorname{acl}(A)$ and $m \geq 1$. Let $\Sigma_m(x_1, \dots, x_m)$ say that each $x_i$ realizes $\operatorname{tp}(b/A)$ and that the $x_i$ are different. A finite part involves one $\varphi \in \operatorname{tp}(b/A)$, and $\varphi$ has infinitely many solutions, since $b \notin \operatorname{acl}(A)$. So $\Sigma_m$ is a partial type over $A$, and it is realized. Thus $\operatorname{tp}(b/A)$ has at least $m$ realizations for each $m$, and the orbit is infinite by part 1.

4. The converse holds, since $\sigma$ and $\sigma^{-1}$ keep the formulas over $A$. Let $X$ be defined by $\varphi(x, e)$. If $a \in X$ and $a'$ realizes $\operatorname{tp}(a/A)$, then $a' = \sigma(a)$ for some $\sigma \in \operatorname{Aut}(\mathbb{U}/A)$ by part 1, so $a' \in X$. Hence for $a \in X$ the set $\operatorname{tp}(a/A) \cup \{\neg \varphi(x, e)\}$ is not realized. Its parameters form a small set, so by @lem:mtyp-one-variable it is not a partial type. So some $\theta_a \in \operatorname{tp}(a/A)$ implies $\varphi(x, e)$ in $\mathbb{U}$. Now the set $\{\varphi(x, e)\} \cup \{\neg \theta_a : a \in X\}$ is not realized: a realization $c$ lies in $X$ and satisfies $\neg \theta_c$, but $\theta_c \in \operatorname{tp}(c/A)$. Again it is not a partial type. So there are $a_1, \dots, a_k \in X$ such that $\varphi(x, e)$ implies $\theta_{a_1} \vee \dots \vee \theta_{a_k}$. This formula over $A$ defines $X$.
:::

The proof of part 4 is the proof of @thm:mtyp-separation inside $\mathbb{U}$. @fig:mtyp-orbits shows the orbits of part 1.

::: figure fig:mtyp-orbits {fig=f8-mtyp-orbits width=0.8}
A small set $A$ and some orbits of $\operatorname{Aut}(\mathbb{U}/A)$. A point of $\operatorname{dcl}(A)$ is an orbit of one element, a point of $\operatorname{acl}(A)$ lies in a finite orbit, and the other orbits are infinite. A set definable over $A$ is a union of orbits. The picture draws finitely many points of each infinite orbit.
:::

::: example ex:mtyp-root-two-closure (The square root of two in two fields)
*The ordered field $\mathbb{R}$.* The number $\sqrt{2}$ is the only solution of $x \cdot x = 1 + 1 \wedge 0 < x$, so $\sqrt{2} \in \operatorname{dcl}(\emptyset)$. Each automorphism of a model of $\operatorname{RCF}$ fixes it.

*The field $\mathbb{C}$.* By @ex:mtyp-square-root, $\operatorname{tp}(\sqrt{2}) = \operatorname{tp}(-\sqrt{2})$. A formula over $\emptyset$ that $\sqrt{2}$ satisfies is satisfied by $-\sqrt{2}$ too, so no formula defines $\{\sqrt{2}\}$, and $\sqrt{2} \notin \operatorname{dcl}(\emptyset)$. It lies in $\operatorname{acl}(\emptyset)$, as a solution of $x \cdot x = 1 + 1$. In a big model of $\operatorname{ACF}_0$ the orbit of $\sqrt{2}$ over $\emptyset$ is $\{\sqrt{2}, -\sqrt{2}\}$.
:::

Chapter 12 also uses imaginary elements, classes of definable equivalence relations. Automorphisms of $\mathbb{U}$ act on them. Parts 2 and 3 hold for the class of $b$ under $E$ too: in the proofs replace $x \neq b$ by $\neg E(x, b)$ and $x_i \neq x_j$ by $\neg E(x_i, x_j)$.

::: check chk:mtyp-big-model

1. Why is the set $U$ itself not a parameter set in the convention?
2. In a big model of $T_\infty$, what is the orbit of an element $b \notin A$ over a small set $A$?
3. In the proof of property 2, why does the chain of the $\beta_\eta$ go up by $2$ at each step?
:::
