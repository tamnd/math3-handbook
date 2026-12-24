---
title: Two steps
---

We now want a model of Martin's axiom. The plan is to add one filter after another. In each step the poset is an element of the extension that we have reached, and the first model does not know it. This section shows that two such steps are one step with a poset of the first model.

Throughout, $M$ is a countable transitive model of ZFC, and $\mathbb{P} \in M$ is a forcing poset.

## A second poset that is not in M

A product $\mathbb{P} \times \mathbb{Q}$ needs both posets in $M$ (@thm:pcar-product). Here is a second poset that does not exist in $M$.

::: example ex:itma-second-poset (The first step chooses the second poset)
For each $n \in \omega$ let $C_n$ be a small poset with $n + 3$ elements: an element $a_n$ and below it $n + 2$ pairwise incompatible elements. Put all $C_n$ side by side, and put one largest element $\mathbb{1}$ above them.

Let $\mathbb{P} = \operatorname{Fn}(\omega, 2)$, let $G$ be generic on $\mathbb{P}$ over $M$, and let $c = \bigcup G$ be the new real. In $M[G]$ let $\mathbb{Q}$ consist of $\mathbb{1}$ and of the components $C_n$ with $c(n) = 1$.

No poset in $M$ is isomorphic to $\mathbb{Q}$. For suppose that $S \in M$ is isomorphic to $\mathbb{Q}$. Then $c(n) = 1$ if and only if some element of $S$ has exactly $n + 2$ elements strictly below it. So $M$ could compute $c$ from $S$. But $c \notin M$ (@lem:cnch-rows).

Yet $M$ has a *name* for $\mathbb{Q}$, namely
$$ \dot{\mathbb{Q}} = \{(\check{\mathbb{1}}, \emptyset)\} \cup \{(\check{x}, p) : p \in \mathbb{P} \text{ and there is an } n \in \operatorname{dom}(p) \text{ with } p(n) = 1 \text{ and } x \in C_n\} . $$ {#eq:itma-second-name}
Let $p = \{(0, 1), (2, 0)\}$. Then $p$ knows that $a_0$ is in the second poset and that $a_2$ is not in it. It does not decide the question for $a_1$. The stronger condition $p \cup \{(1, 1)\}$ knows that $a_1$ is in it.
:::

The example shows what a condition for both steps has to be. It is a pair $(p, \dot{q})$, where $p$ *knows* that $\dot{q}$ names an element of the second poset.

## The two-step poset

Let $\dot{\mathbb{Q}}$, $\dot{\le}$ and $\dot{\mathbb{1}}$ be names in $M^{\mathbb{P}}$ such that $\mathbb{1}$ forces that $(\dot{\mathbb{Q}}, \dot{\le}, \dot{\mathbb{1}})$ is a forcing poset. We say in short that $\dot{\mathbb{Q}}$ is a *name for a poset*. We assume that $\dot{\mathbb{1}} \in \operatorname{dom}(\dot{\mathbb{Q}})$. This is no loss: we can add the pair $(\dot{\mathbb{1}}, \mathbb{1})$ to the name $\dot{\mathbb{Q}}$ without a change of its values.

::: definition def:itma-two-step (Two-step iteration)
The **two-step iteration** $\mathbb{P} * \dot{\mathbb{Q}}$ is the set of all pairs $(p, \dot{q})$ with
$$ p \in \mathbb{P}, \qquad \dot{q} \in \operatorname{dom}(\dot{\mathbb{Q}}), \qquad p \Vdash \dot{q} \in \dot{\mathbb{Q}} . $$ {#eq:itma-pairs}
The order is: $(p', \dot{q}') \le (p, \dot{q})$ if $p' \le p$ and $p' \Vdash \dot{q}' \mathrel{\dot{\le}} \dot{q}$. The largest element is $(\mathbb{1}, \dot{\mathbb{1}})$.
:::

The names $\dot{q}$ come from the set $\operatorname{dom}(\dot{\mathbb{Q}})$. All names for elements of $\dot{\mathbb{Q}}$ together would be a proper class. The relation $\Vdash$ is definable in $M$ (@thm:fnam-definability), so the new poset is an element of $M$. The relation $\le$ is transitive: if $p'' \le p' \le p$, then $p''$ forces all that $p'$ forces.

In @fig:itma-two-step a condition is a point of a column. The column is over $p$, and in it we see the elements that $p$ knows.

::: figure fig:itma-two-step {fig=f9-itma-two-step width=0.95}
Three conditions of the first poset and, over each of them, the elements $a_0, a_1, a_2$ of the second poset. Filled points are conditions $(p, \check{a}_n)$. An open circle is an open question, and a cross is an element that will never be there.
:::

The set of names is large enough in the following sense.

::: lemma lem:itma-names (Enough names)
If $p \Vdash \rho \in \dot{\mathbb{Q}}$ for a name $\rho \in M^{\mathbb{P}}$, then there are a $p' \le p$ and a $\dot{q} \in \operatorname{dom}(\dot{\mathbb{Q}})$ with $p' \Vdash \rho = \dot{q}$.
:::

::: proof
Let $G$ be generic with $p \in G$. Then $\rho_G \in \dot{\mathbb{Q}}_G$, so $\rho_G = \dot{q}_G$ for some $\dot{q}$ in the domain of the name $\dot{\mathbb{Q}}$. By @thm:fnam-truth some condition in $G$ forces $\rho = \dot{q}$. A common extension $p' \in G$ of it and $p$ is as required.
:::

## Two filters are one filter

Let $G$ be generic on $\mathbb{P}$ over $M$, and let $H$ be generic on $\dot{\mathbb{Q}}_G$ over $M[G]$. We write
$$ G * H = \{(p, \dot{q}) \in \mathbb{P} * \dot{\mathbb{Q}} : p \in G \text{ and } \dot{q}_G \in H\} . $$ {#eq:itma-star}

::: theorem thm:itma-two-step (Two steps in one)
1. If $G$ is generic on $\mathbb{P}$ over $M$ and $H$ is generic on $\dot{\mathbb{Q}}_G$ over $M[G]$, then $G * H$ is generic on $\mathbb{P} * \dot{\mathbb{Q}}$ over $M$.
2. Each generic filter $K$ on $\mathbb{P} * \dot{\mathbb{Q}}$ over $M$ has this form. Here $G = \{p : (p, \dot{\mathbb{1}}) \in K\}$, and $H$ is the set of all $\dot{q}_G$ with $(p, \dot{q}) \in K$ for some $p$.
3. In both cases $M[K] = M[G][H]$ for $K = G * H$.
:::

::: proof
*Part 1.* The set $K = G * H$ contains the largest condition. It contains each condition $(p_0, \dot{q}_0)$ above an element $(p, \dot{q})$ of $K$: we have $p_0 \in G$, and $p \in G$ forces $\dot{q} \mathrel{\dot{\le}} \dot{q}_0$, so the value of $\dot{q}_0$ is above the value of $\dot{q}$ and is in $H$. Now let $(p, \dot{q})$ and $(p', \dot{q}')$ be in $K$. There is an $h \in H$ below both values, and $h = \rho_G$ for some $\rho \in \operatorname{dom}(\dot{\mathbb{Q}})$. By @thm:fnam-truth there is an $r \in G$ below $p$ and $p'$ that forces $\rho \in \dot{\mathbb{Q}}$, $\rho \mathrel{\dot{\le}} \dot{q}$ and $\rho \mathrel{\dot{\le}} \dot{q}'$. So $(r, \rho) \in K$ is a common extension. Hence $K$ is a filter.

Let $D \in M$ be dense in $\mathbb{P} * \dot{\mathbb{Q}}$. In $M[G]$ let
$$ D' = \{\dot{q}_G : (p, \dot{q}) \in D \text{ for some } p \in G\} . $$
We claim that $D'$ is dense in $\dot{\mathbb{Q}}_G$. Let $h$ be an element of $\dot{\mathbb{Q}}_G$. Write $h = \rho_G$ with $\rho \in \operatorname{dom}(\dot{\mathbb{Q}})$, and take $p_0 \in G$ with $p_0 \Vdash \rho \in \dot{\mathbb{Q}}$. Let $E$ be the set of all $p$ such that some $(p, \dot{q}) \in D$ extends $(p_0, \rho)$. For each $p_1 \le p_0$ the pair $(p_1, \rho)$ is a condition, and it has an extension in $D$. So $E$ is dense below $p_0$, and $E \in M$. By @prop:fpos-dense-below there is a $p \in G \cap E$. This gives a $\dot{q}$ with $(p, \dot{q}) \in D$ and $\dot{q}_G \le h$. So $D'$ is dense, and $H$ meets it. That is, $\dot{q}_G \in H$ for some $(p, \dot{q}) \in D$ with $p \in G$. So $K$ meets $D$.

*Part 2, the filter $G$.* The map $i(p) = (p, \dot{\mathbb{1}})$ is a complete embedding (@def:fpos-embedding). It keeps the order. If $(r, \dot{q})$ is a common extension of $i(p)$ and $i(p')$, then $r$ is one of $p$ and $p'$. And $p$ is a reduction of $(p, \dot{q})$: for $r \le p$ the condition $(r, \dot{q})$ extends $i(r)$ and $(p, \dot{q})$. So $G = i^{-1}[K]$ is generic on $\mathbb{P}$ over $M$ by part 1 of @lem:fpos-dense-embedding. If $(p, \dot{q}) \in K$, then $p \in G$, since $(p, \dot{\mathbb{1}})$ is above $(p, \dot{q})$. So $\dot{q}_G \in \dot{\mathbb{Q}}_G$.

*The filter $H$.* We first show:

> (∗) If $(p, \dot{q}) \in K$, $(p', \dot{q}') \in \mathbb{P} * \dot{\mathbb{Q}}$, $p' \in G$ and $\dot{q}_G \le \dot{q}'_G$, then $(p', \dot{q}') \in K$.

Some $r \in G$ with $r \le p'$ forces $\dot{q} \mathrel{\dot{\le}} \dot{q}'$. The filter $K$ contains $(r, \dot{\mathbb{1}})$, so it contains a common extension $(s, \sigma)$ of $(p, \dot{q})$ and $(r, \dot{\mathbb{1}})$. Then $s$ forces $\sigma \mathrel{\dot{\le}} \dot{q} \mathrel{\dot{\le}} \dot{q}'$. So $(s, \sigma) \le (p', \dot{q}')$, and $(p', \dot{q}') \in K$.

By (∗) the set $H$ contains with an element all larger elements of $\dot{\mathbb{Q}}_G$. Two elements of $K$ have a common extension $(s, \sigma) \in K$, and $s \in G$. So $\sigma_G \in H$ is below the two values. Hence $H$ is a filter. Now let $D \in M[G]$ be dense in $\dot{\mathbb{Q}}_G$. Let $\delta$ be a name for $D$, and let $p_0 \in G$ force that $\delta$ is a dense subset of $\dot{\mathbb{Q}}$. Let $E \in M$ be the set of all conditions $(p, \dot{q})$ with $p \Vdash \dot{q} \in \delta$. It is dense below $(p_0, \dot{\mathbb{1}})$. For let $(p, \dot{q}) \le (p_0, \dot{\mathbb{1}})$. Then $p$ forces that $\delta$ has an element below $\dot{q}$. By @lem:fnam-maximum there is a name for it, and by @lem:itma-names a $p' \le p$ forces it equal to some $\dot{q}' \in \operatorname{dom}(\dot{\mathbb{Q}})$. So $(p', \dot{q}') \in E$ extends $(p, \dot{q})$. Since $(p_0, \dot{\mathbb{1}}) \in K$, there is a $(p, \dot{q}) \in K \cap E$. Since $p \in G$, we have $\dot{q}_G \in D \cap H$.

*The form of $K$.* By the definition of $G$ and $H$ we have $K \subseteq G * H$. Conversely let $(p', \dot{q}') \in G * H$. Then $\dot{q}'_G = \dot{q}_G$ for some $(p, \dot{q}) \in K$, and (∗) gives $(p', \dot{q}') \in K$.

*Part 3.* The set $K = G * H$ can be computed from $G$, $H$ and sets of $M$. So $K \in M[G][H]$, and $M[K] \subseteq M[G][H]$ by part 4 of @thm:fnam-extension. The filters $G$ and $H$ can be computed from $K$ as in part 2. So $M[G] \subseteq M[K]$ and $H \in M[K]$. The same theorem with $M[G]$ in place of $M$ gives $M[G][H] \subseteq M[K]$.
:::

If $\mathbb{Q} \in M$, then $\mathbb{P} * \check{\mathbb{Q}}$ gives the same extensions as the product $\mathbb{P} \times \mathbb{Q}$ (@exr:itma-check-product).

## The chain condition

A product of two ccc posets need not have the ccc. A two-step iteration behaves better, because we ask for the ccc of the second poset in $M[G]$ and not in $M$.

::: theorem thm:itma-ccc-two-step (The ccc for two steps)
Let $\mathbb{P}$ have the ccc in $M$, and let $\mathbb{1}$ force that $\dot{\mathbb{Q}}$ has the ccc. Then $\mathbb{P} * \dot{\mathbb{Q}}$ has the ccc in $M$.
:::

::: proof
Suppose that $(p_\alpha, \dot{q}_\alpha)$ with $\alpha < \omega_1^M$ is a family in $M$ of pairwise incompatible conditions. We apply @lem:itma-often in $M$ and get a $\beta$ such that each $q \le p_\beta$ is compatible with $p_\alpha$ for uncountably many $\alpha$. So for each $\gamma < \omega_1^M$ the conditions that extend some $p_\alpha$ with $\alpha \ge \gamma$ are dense below $p_\beta$.

Let $G$ be generic on $\mathbb{P}$ over $M$ with $p_\beta \in G$, and let $K = \{\alpha < \omega_1^M : p_\alpha \in G\}$. Then $K \in M[G]$ is unbounded in $\omega_1^M$. Since $\mathbb{P}$ has the ccc, this ordinal is still the first uncountable cardinal in $M[G]$ (@thm:cnch-ccc-cardinals). So $K$ is uncountable in $M[G]$. The poset $\dot{\mathbb{Q}}_G$ has the ccc in $M[G]$. So there are $\alpha \ne \alpha'$ in $K$ for which the values of $\dot{q}_\alpha$ and $\dot{q}_{\alpha'}$ are equal or compatible. In both cases some value $\sigma_G$ with $\sigma \in \operatorname{dom}(\dot{\mathbb{Q}})$ is below both. Some $r \in G$ below $p_\alpha$ and $p_{\alpha'}$ forces this. Then $(r, \sigma)$ is a common extension of $(p_\alpha, \dot{q}_\alpha)$ and $(p_{\alpha'}, \dot{q}_{\alpha'})$. This is a contradiction.
:::

::: pitfall
In the theorem it is not enough that $\mathbb{Q} \in M$ has the ccc in $M$. If $T$ is a normal Suslin tree of $M$, then $\mathbb{P}_T$ has the ccc in $M$, and $\mathbb{P}_T * \check{\mathbb{P}}_T$ does not (@prop:pcar-suslin-square). The first step adds an uncountable branch, and then $\mathbb{P}_T$ has an uncountable antichain in the extension.
:::

::: check chk:itma-two-step
1. In @ex:itma-second-poset let $p = \{(0, 1), (2, 0)\}$. Which of the pairs $(p, \check{a}_0)$, $(p, \check{a}_1)$ and $(p, \check{a}_2)$ are conditions?
2. Are the conditions $(\{(0, 1)\}, \check{a}_0)$ and $(\{(1, 1)\}, \check{a}_1)$ of that example compatible?
3. Where does the proof of @thm:itma-ccc-two-step use that $\mathbb{P}$ has the ccc? There are two places.
4. Why must $\dot{q}$ be in the domain of $\dot{\mathbb{Q}}$ in the definition?
:::
