---
title: How to work with names
---

Let $\mathbb{P} = \operatorname{Fn}(\omega, 2)$. We want a name that has the value $5$ if $0 \in c$ and the value $7$ if $0 \notin c$. The conditions $q_0 = \{(0, 1)\}$ and $q_1 = \{(0, 0)\}$ form a maximal antichain, so exactly one of them is in $G$. Take all entries of $\check{5}$ with $q_0$ in place of $\mathbb{1}$, and all entries of $\check{7}$ with $q_1$. This is one name, and it does what we want. This section makes two tools from this idea: names that are glued, and names in a normal form.

## Mixing

::: lemma lem:fnam-mixing (Mixing)
Let $A \in M$ be an antichain in $\mathbb{P}$, and let $(\nu_q)_{q \in A}$ be a family in $M$ of names in $M^{\mathbb{P}}$. Then there is a name $\pi \in M^{\mathbb{P}}$ with $q \Vdash \pi = \nu_q$ for each $q \in A$.
:::

::: proof
Let
$$ \pi = \{(\sigma, r) : \text{there are } q \in A \text{ and } s \text{ with } r \le q,\ r \le s \text{ and } (\sigma, s) \in \nu_q\} . $$
This name is in $M$. Let $q \in A$, and let $G$ be generic with $q \in G$. We show $\pi_G = (\nu_q)_G$.

Let $x \in \pi_G$, so $x = \sigma_G$ with $(\sigma, r) \in \pi$ and $r \in G$. Take $q' \in A$ and $s$ as in the definition. Since $r \le q'$, also $q' \in G$. Two members of $A$ in one filter are equal, so $q' = q$. From $r \le s$ we get $s \in G$. So $\sigma_G \in (\nu_q)_G$. Conversely, let $(\sigma, s) \in \nu_q$ with $s \in G$. The filter contains a common extension $r$ of $q$ and $s$. Then $(\sigma, r) \in \pi$, and $\sigma_G \in \pi_G$.
:::

@fig:fnam-mixing shows the picture. The parts of the poset below the members of $A$ do not meet, so in each part we can choose another name.

::: figure fig:fnam-mixing {fig=f9-fnam-mixing width=0.82}
Mixing over an antichain $\{q_0, q_1, q_2\}$. Below $q_i$ the name $\pi$ behaves as $\nu_{q_i}$. A generic filter contains at most one $q_i$, and then $\pi$ has the value of $\nu_{q_i}$.
:::

## The maximum principle

If $p \Vdash \exists x\, \varphi(x)$, then in each extension $M[G]$ with $p \in G$ there is a witness. Different filters can need different witnesses, and the rule in @cor:fnam-rules gives a name only for a dense set of conditions. With mixing we get one name for all. This is the **maximum principle of forcing**.

::: lemma lem:fnam-maximum (Maximum principle)
Let $p \in \mathbb{P}$, let $\varphi(x, \bar{y})$ be a formula and let $\bar{\tau}$ be names in $M^{\mathbb{P}}$. If $p \Vdash \exists x\, \varphi(x, \bar{\tau})$, then there is a name $\pi \in M^{\mathbb{P}}$ with $p \Vdash \varphi(\pi, \bar{\tau})$.
:::

::: proof
We work in $M$. By @thm:fnam-definability the set
$$ E = \{q \le p : q \Vdash \varphi(\nu, \bar{\tau}) \text{ for some name } \nu\} $$
is in $M$. By @cor:fnam-rules it is dense below $p$. By Zorn's lemma (@thm:cho-zorn) in $M$ there is an antichain $A \subseteq E$ that is maximal among the antichains contained in $E$. For each $q \in A$ choose a name $\nu_q$ with $q \Vdash \varphi(\nu_q, \bar{\tau})$. There may be a proper class of such names. So we first take, with replacement, a set of names that contains one for each $q \in A$, and then use choice in $M$. Let $\pi$ be the name of @lem:fnam-mixing for $A$ and $(\nu_q)_{q \in A}$.

Let $G$ be generic with $p \in G$. We claim that $G \cap A \ne \emptyset$. The set $A$ is predense below $p$: if $q \le p$, then some $e \le q$ is in $E$. By maximality $e$ is compatible with a member of $A$, or it is a member of $A$. So $q$ is compatible with a member of $A$. Hence no $q \in G$ is incompatible with all members of $A$: a common extension of $q$ and $p$ in $G$ would be too. By part 2 of @prop:fpos-dense-below the filter $G$ meets $A$. Take $q \in G \cap A$. Then $\pi_G = (\nu_q)_G$, and $\varphi((\nu_q)_G, \bar{\tau}_G)$ is true in $M[G]$. So $\varphi(\pi_G, \bar{\tau}_G)$ is true in $M[G]$.
:::

The proof uses choice in $M$ twice. This is not an accident: @exr:fnam-maximum-choice gets a form of choice back from the principle.

## A condition decides a value

Let $\tau$ be a name and $A \in M$ such that $p \Vdash \tau \in \check{A}$. In each extension with $p \in G$ the value $\tau_G$ is an element of $A$. So it is an old set, but which one depends on $G$.

::: lemma lem:fnam-decide (Deciding a value)
Let $A \in M$, let $\tau \in M^{\mathbb{P}}$ and let $p \Vdash \tau \in \check{A}$.

1. The set $\{q \le p : q \Vdash \tau = \check{x} \text{ for some } x \in A\}$ is in $M$ and dense below $p$.
2. If $q \Vdash \tau = \check{x}$ and $r \Vdash \tau = \check{y}$ with $x \ne y$, then $q \perp r$.
:::

::: proof
*Part 1.* The set is in $M$ by @thm:fnam-definability. Let $s \le p$, and let $G$ be generic with $s \in G$. Then $\tau_G \in A$. Let $x = \tau_G$. By @thm:fnam-truth some $t \in G$ forces $\tau = \check{x}$. A common extension $q$ of $s$ and $t$ is in the set.

*Part 2.* A common extension would force $\check{x} = \check{y}$, but this is false in every extension.
:::

So the person in $M$ can list all *possible values* of $\tau$ below $p$: they are the $x \in A$ for which some $q \le p$ forces $\tau = \check{x}$. Different possible values belong to incompatible conditions. If all antichains of $\mathbb{P}$ are small, then there are few possible values. This remark is the start of Section 6.3.

::: example ex:fnam-decide (The least element of the new set)
In $\operatorname{Fn}(\omega, 2)$ let $\dot{m}$ be a name with $\mathbb{1} \Vdash$ "$\dot{m}$ is the least element of $\dot{c}$". It exists by the maximum principle, since $\mathbb{1}$ forces $\dot{c} \ne \emptyset$. The condition $p = \{(0, 0), (2, 1)\}$ does not decide $\dot{m}$. It leaves two possible values: $p \cup \{(1, 1)\}$ forces $\dot{m} = \check{1}$, and $p \cup \{(1, 0)\}$ forces $\dot{m} = \check{2}$. Without $p$ each $n \in \omega$ is a possible value.
:::

## Nice names

Different names can have the same value, and $M^{\mathbb{P}}$ is a proper class for $M$. So we cannot count the subsets of $\omega$ in $M[G]$ by counting all names. We need a set of names that is small enough and that still gives every subset.

::: definition def:fnam-nice-name (Nice name)
Let $A \in M$. A **nice name** for a subset of $A$ is a name $\nu \in M^{\mathbb{P}}$ of the form
$$ \nu = \bigcup_{x \in A} \{\check{x}\} \times C_x , $$ {#eq:fnam-nice-name}
where each $C_x$ is an antichain in $\mathbb{P}$. The empty antichain is allowed.
:::

A nice name has one antichain for each element of $A$, as in @fig:fnam-nice-name. The element $x$ is in $\nu_G$ if and only if $G$ meets $C_x$. The name $\dot{c}$ of @ex:fnam-cohen-name is nice, with $C_n = \{\{(n, 1)\}\}$.

::: figure fig:fnam-nice-name {fig=f9-fnam-nice-name width=0.9}
A nice name for a subset of $\omega$: one antichain $C_n$ for each number $n$. The coloured path is a generic filter in the poset of the finite sequences. It meets $C_0$ and $C_2$, so $0$ and $2$ are in the value, and $1$ is not.
:::

::: proposition prop:fnam-nice-names (Nice names are enough)
Let $A \in M$ and $\tau \in M^{\mathbb{P}}$. There is a nice name $\nu \in M^{\mathbb{P}}$ for a subset of $A$ such that $\nu_G = \tau_G \cap A$ for each generic filter $G$ on $\mathbb{P}$ over $M$. In particular, each subset of $A$ in $M[G]$ is the value of a nice name.
:::

::: proof
In $M$ choose for each $x \in A$ an antichain $C_x$ that is maximal among the antichains contained in $E_x = \{p \in \mathbb{P} : p \Vdash \check{x} \in \tau\}$. The sets $E_x$ form a family in $M$ by @thm:fnam-definability, so choice in $M$ is enough. Let $\nu$ be the nice name with these antichains.

Let $G$ be generic. If $x \in \nu_G$, then $G$ meets $C_x \subseteq E_x$, so $x \in \tau_G$. Also $x \in A$. Now let $x \in \tau_G \cap A$. By @thm:fnam-truth there is a $p \in G \cap E_x$. Suppose that $G$ does not meet $C_x$. By part 2 of @prop:fpos-dense-below there is a $q \in G$ that is incompatible with all members of $C_x$. Let $r \in G$ be a common extension of $p$ and $q$. Then $r \in E_x$, and $r$ is incompatible with all members of $C_x$. So $C_x \cup \{r\}$ is a larger antichain in $E_x$. This is a contradiction. So $G$ meets $C_x$, and $x \in \nu_G$.

If $B \in M[G]$ and $B \subseteq A$, take a name $\tau$ with $\tau_G = B$.
:::

Note the order: the nice name depends on $\tau$ and not on $G$.

::: example ex:fnam-count (How many reals does one new real add?)
Let $\mathbb{P} = \operatorname{Fn}(\omega, 2)$. The poset is countable in $M$. So it has at most $(2^{\aleph_0})^M$ antichains in $M$, and there are at most
$$ \bigl( (2^{\aleph_0})^{\aleph_0} \bigr)^M = (2^{\aleph_0})^M $$
nice names for subsets of $\omega$. The map from the nice names to their values is in $M[G]$, and by the proposition it is onto $\mathcal{P}(\omega) \cap M[G]$. So $M[G]$ has at most as many subsets of $\omega$ as the ordinal $(2^{\aleph_0})^M$ has elements. In particular, if CH is true in $M$, then it is true in $M[G]$: a map from $\omega_1^M$ onto $\mathcal{P}(\omega)$ shows that the continuum of $M[G]$ is at most $\aleph_1$ there.
:::

So forcing with $\operatorname{Fn}(\omega, 2)$ does not destroy CH. Chapter 6 adds many reals.

::: check chk:fnam-working
1. Write the name that this section describes at the start, for $\operatorname{Fn}(\omega, 2)$ and the values $1$ and $2$ in place of $5$ and $7$.
2. What is the value of the name $\pi$ in the proof of @lem:fnam-mixing if $G$ does not meet $A$?
3. For $\mathbb{P} = \{\mathbb{1}, a, b\}$, list the antichains. How many nice names for a subset of $\{0\}$ are there?
4. Is $\{(\check{0}, \{(0, 1)\}), (\check{0}, \{(1, 1)\})\}$ a nice name for $\operatorname{Fn}(\omega, 2)$? Find a nice name with the same value.
:::
