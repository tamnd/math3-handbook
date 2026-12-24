---
title: Names and their values
---

A person in $M$ wants to describe the set $\{0, 1\}$ or the filter $G$ itself by a list of pairs. This section shows how, and it collects the values of all names in one set $M[G]$.

## Names

::: definition def:fnam-name (Names)
Let $\mathbb{P}$ be a forcing poset. The $\mathbb{P}$-names are defined by recursion on the rank. A set $\tau$ is a $\mathbb{P}$-*name*, or a **name in forcing**, if each element of $\tau$ is an ordered pair $(\sigma, p)$ where $\sigma$ is a $\mathbb{P}$-name and $p \in \mathbb{P}$. The *domain* of a name is $\operatorname{dom}(\tau) = \{\sigma : (\sigma, p) \in \tau \text{ for some } p \in \mathbb{P}\}$.

If $M$ is a transitive model of ZFC with $\mathbb{P} \in M$, then $M^{\mathbb{P}}$ is the set of all $\mathbb{P}$-names that are elements of $M$.
:::

The recursion is allowed: if $(\sigma, p) \in \tau$, then $\sigma$ has smaller rank than $\tau$. A name can contain the pair $(\sigma, p)$ with several conditions $p$ for the same $\sigma$. The definition does not use the order of $\mathbb{P}$. In particular, we do not ask that with $(\sigma, p)$ also $(\sigma, q)$ is in $\tau$ for the stronger conditions $q \le p$.

*Who decides what a name is?* The function that is $1$ for names and $0$ for all other sets is defined by recursion along the relation "$\sigma$ is the first part of a pair in $\tau$". The rank goes down along this relation, and all notions in the definition are absolute. So by @thm:absm-recursion "$\tau$ is a $\mathbb{P}$-name" is absolute for $M$. The person in $M$ and we agree, and $M^{\mathbb{P}} = \{\tau \in M : \tau \text{ is a } \mathbb{P}\text{-name}\}$. For $M$ this is not a set but a class.

The *level* of a name says how many steps the recursion takes. The empty name has level $0$, and $\operatorname{level}(\tau)$ is the least ordinal larger than $\operatorname{level}(\sigma)$ for each $\sigma \in \operatorname{dom}(\tau)$. The 8 names of Section 5.1 are the names of level at most $1$ over $\{\mathbb{1}, a, b\}$. The level is at most the rank of the set $\tau$. It is often smaller, since the rank also counts the pairs and the conditions.

@fig:fnam-name-tree shows a name of level $2$.

::: figure fig:fnam-name-tree {fig=f9-fnam-name-tree width=0.8}
The name $\rho = \{(\sigma, \mathbb{1}), (\emptyset, a), (\nu, b)\}$ with $\sigma = \{(\emptyset, a)\}$ and $\nu = \{(\emptyset, \mathbb{1})\}$, as a tree. Each edge goes from a name to a name in its domain, and the condition stands at the edge.
:::

## Values

::: definition def:fnam-value (Values and the generic extension)
Let $M$ be a transitive model of ZFC with $\mathbb{P} \in M$, and let $G \subseteq \mathbb{P}$. The *value* of a $\mathbb{P}$-name $\tau$ is defined by recursion:
$$ \tau_G = \{\sigma_G : (\sigma, p) \in \tau \text{ for some } p \in G\} . $$ {#eq:fnam-value}
If $G$ is a generic filter on $\mathbb{P}$ over $M$, then the set $M[G] = \{\tau_G : \tau \in M^{\mathbb{P}}\}$ is the **generic extension** of $M$ by $G$.
:::

::: example ex:fnam-level-two (Two names that nobody can tell apart)
Take the name $\rho$ of @fig:fnam-name-tree. For the filter $G_a = \{\mathbb{1}, a\}$ the entries with $\mathbb{1}$ and $a$ count, and $\sigma_{G_a} = \{\emptyset\} = 1$. So $\rho_{G_a} = \{1, 0\} = 2$. For $G_b = \{\mathbb{1}, b\}$ the entries with $\mathbb{1}$ and $b$ count. Now $\sigma_{G_b} = \emptyset = 0$ and $\nu_{G_b} = 1$, so $\rho_{G_b} = \{0, 1\} = 2$. The left part and the right part of @fig:fnam-evaluation show the two computations.

The name $\{(\emptyset, \mathbb{1}), (\nu, \mathbb{1})\}$ has the value $\{0, 1\} = 2$ for both filters too. So it is a different name with the same value for each generic filter.
:::

::: figure fig:fnam-evaluation {fig=f9-fnam-evaluation width=0.95}
The name of @fig:fnam-name-tree for the two filters. The edges whose condition is not in the filter are cut. The value of a node is the set of the values at the ends of the edges that are left.
:::

## Names for the sets of the model

Which name has the value $2$ for each filter? Take only pairs with the largest condition $\mathbb{1}$, since $\mathbb{1}$ is in every filter. For a set $x$ let
$$ \check{x} = \{(\check{y}, \mathbb{1}) : y \in x\} . $$
This is again a recursion along $\in$. The name $\check{x}$ is the **canonical name** of $x$. The notation is read "$x$ check". For example, $\check{0} = \emptyset$ and $\check{1} = \{(\emptyset, \mathbb{1})\}$.

There is also a name for the filter. Let $\dot{G} = \{(\check{p}, p) : p \in \mathbb{P}\}$. The entry for $p$ says: "$p$ is an element if $p$ is in the filter".

::: lemma lem:fnam-check (Names for old sets and for the filter)
Let $\mathbb{P} \in M$, and let $G \subseteq \mathbb{P}$ with $\mathbb{1} \in G$.

1. For each $x \in M$ we have $\check{x} \in M^{\mathbb{P}}$ and $\check{x}_G = x$.
2. $\dot{G} \in M^{\mathbb{P}}$ and $\dot{G}_G = G$.
:::

::: proof
*Part 1.* The function $x \mapsto \check{x}$ is defined by recursion from absolute notions with the parameter $\mathbb{1}$. So by @thm:absm-recursion it is absolute, and $\check{x} \in M$ for $x \in M$. The value is found by induction along $\in$. Suppose that $\check{y}_G = y$ for all $y \in x$. Since $\mathbb{1} \in G$, all entries of $\check{x}$ count, and $\check{x}_G = \{\check{y}_G : y \in x\} = x$.

*Part 2.* $\dot{G}$ is in $M$ by replacement in $M$ for the function $p \mapsto (\check{p}, p)$. Its value is $\{\check{p}_G : p \in G\} = \{p : p \in G\} = G$.
:::

The largest condition does its work here. Without a condition that is in every filter, there would be no simple entry that always counts.

Pairs of new sets need names too. For names $\sigma$ and $\tau$ let
$$ \operatorname{up}(\sigma, \tau) = \{(\sigma, \mathbb{1}), (\tau, \mathbb{1})\} , \qquad \operatorname{op}(\sigma, \tau) = \operatorname{up}(\operatorname{up}(\sigma, \sigma), \operatorname{up}(\sigma, \tau)) . $$ {#eq:fnam-pairs}
If $\mathbb{1} \in G$, then $\operatorname{up}(\sigma, \tau)_G = \{\sigma_G, \tau_G\}$. So $\operatorname{op}(\sigma, \tau)_G = \{\{\sigma_G\}, \{\sigma_G, \tau_G\}\}$, which is the ordered pair $(\sigma_G, \tau_G)$.

::: example ex:fnam-cohen-name (A name for the new real)
Let $\mathbb{P} = \operatorname{Fn}(\omega, 2)$. A generic filter $G$ gives the function $g = \bigcup G$ from $\omega$ to $2$, and the set $c = \{n \in \omega : g(n) = 1\}$ is not in $M$ (@prop:fpos-generic-function). Which name has the value $c$? The number $n$ is in $c$ exactly when the condition $\{(n, 1)\}$ is in $G$. So the name is
$$ \dot{c} = \{(\check{n}, \{(n, 1)\}) : n \in \omega\} . $$
The function has the name $\dot{g} = \{(\operatorname{op}(\check{n}, \check{i}), \{(n, i)\}) : n \in \omega,\ i < 2\}$.

Both names are in $M$, and their values are not. The person in $M$ sees all entries of $\dot{c}$, one for each $n$. What is missing is the knowledge which entries count.
:::

We write a dot on a letter, as in $\dot{c}$, for a name whose value has the name $c$ in the text. It is a habit and not an operation.

## The generic extension

::: theorem thm:fnam-extension (The generic extension)
Let $M$ be a countable transitive model of ZFC, let $\mathbb{P} \in M$ be a forcing poset, and let $G$ be generic on $\mathbb{P}$ over $M$.

1. $M \subseteq M[G]$ and $G \in M[G]$.
2. $M[G]$ is countable and transitive.
3. $M[G]$ and $M$ have the same ordinals.
4. If $N$ is a transitive model of ZF with $M \subseteq N$ and $G \in N$, then $M[G] \subseteq N$.
:::

@fig:fnam-extension shows the result. The extension is wider than $M$ and not higher.

::: figure fig:fnam-extension {fig=f9-fnam-extension width=0.62}
The model $M$ inside its generic extension $M[G]$. The new sets are in the coloured part. Both models have the same ordinals, so they have the same height. The filter $G$ is new if each condition has two incompatible extensions.
:::

::: proof
*Part 1.* This is @lem:fnam-check.

*Part 2.* The map $\tau \mapsto \tau_G$ sends the countable set $M^{\mathbb{P}}$ onto $M[G]$, so $M[G]$ is countable. Let $y \in x \in M[G]$ and $x = \tau_G$ with $\tau \in M^{\mathbb{P}}$. By @eq:fnam-value we have $y = \sigma_G$ for some $\sigma \in \operatorname{dom}(\tau)$. Since $M$ is transitive and $\tau \in M$, also $\sigma \in M$. So $y \in M[G]$.

*Part 3.* First, $\operatorname{rank}(\tau_G) \le \operatorname{rank}(\tau)$ for each name. This is an induction: each element of $\tau_G$ is $\sigma_G$ with $\sigma \in \operatorname{dom}(\tau)$, and $\operatorname{rank}(\sigma_G) \le \operatorname{rank}(\sigma) < \operatorname{rank}(\tau)$. Now let $\alpha \in M[G]$ be an ordinal, $\alpha = \tau_G$ with $\tau \in M^{\mathbb{P}}$. Then $\alpha = \operatorname{rank}(\alpha) \le \operatorname{rank}(\tau)$. The rank is absolute by @prop:absm-recursive-notions, so $\operatorname{rank}(\tau) \in M$. Since $M$ is transitive, $\alpha \in M$. The other direction is part 1.

*Part 4.* The function $\tau \mapsto \tau_G$ is defined by recursion from absolute notions with the parameter $G$. The set $N$ is a transitive model of ZF with $G \in N$. So by @thm:absm-recursion $N$ computes the values of the names correctly. For $\tau \in M^{\mathbb{P}}$ we have $\tau \in M \subseteq N$, hence $\tau_G \in N$.
:::

So $M[G]$ is the least candidate for a model that contains $M$ and $G$. The proof does not use that $G$ meets dense sets. It needs only $\mathbb{1} \in G$, and the theorem says nothing yet about the axioms in $M[G]$. Genericity enters in Section 5.5.

::: pitfall
The name $\tau$ is in $M$, and the value $\tau_G$ is in $M[G]$. The person in $M$ knows $\tau$ and does not know $\tau_G$. So "the set $\dot{c}$ is infinite" is a true sentence about the name, since it has infinitely many entries. The sentence says nothing about the value: the name $\{(\check{n}, a) : n \in \omega\}$ is infinite, and its value for $G_b$ is empty.
:::

::: check chk:fnam-names
1. Write the name $\check{3}$ with the help of $\check{0}$, $\check{1}$ and $\check{2}$. What is its level?
2. Let $\mathbb{P} = \{\mathbb{1}, a, b\}$. List the entries of $\dot{G}$, and find the value of $\dot{G}$ for $G_a$ from the definition.
3. Change $\dot{c}$ to a name for the complement $\omega \setminus c$.
4. Where does the proof of @thm:fnam-extension use that $M$ is transitive?
:::
