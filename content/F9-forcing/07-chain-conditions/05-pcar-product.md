---
title: Products
---

In Chapter 6 one poset adds many reals at once. We could also add them one after the other: first a generic real $c_0$ over $M$, then a real $c_1$ that is generic over $M[c_0]$. Is this the same? And does the order matter?

::: definition def:pcar-product (Product of posets)
Let $\mathbb{P}$ and $\mathbb{Q}$ be forcing posets. Their *product* $\mathbb{P} \times \mathbb{Q}$ is the set of all pairs $(p, q)$ with $p \in \mathbb{P}$ and $q \in \mathbb{Q}$, with the order
$$ (p, q) \le (p', q') \iff p \le p' \text{ and } q \le q' $$
and the largest element $(\mathbb{1}, \mathbb{1})$. To force with a product is called **product forcing**.
:::

Two pairs $(p, q)$ and $(p', q')$ are compatible if and only if $p$ and $p'$ are compatible and $q$ and $q'$ are compatible. If $G$ is a filter on $\mathbb{P}$ and $H$ is a filter on $\mathbb{Q}$, then $G \times H$ is a filter on $\mathbb{P} \times \mathbb{Q}$. Each filter $K$ on the product has this form. Let
$$ G = \{p : (p, \mathbb{1}) \in K\} , \qquad H = \{q : (\mathbb{1}, q) \in K\} . $$
If $(p, q) \in K$, then $(p, \mathbb{1})$ and $(\mathbb{1}, q)$ are larger, so $p \in G$ and $q \in H$. Conversely, let $p \in G$ and $q \in H$. Then $(p, \mathbb{1})$ and $(\mathbb{1}, q)$ have a common extension in $K$. It is below $(p, q)$, so $(p, q) \in K$.

::: theorem thm:pcar-product (Product theorem)
Let $\mathbb{P}, \mathbb{Q} \in M$ be forcing posets, and let $G \subseteq \mathbb{P}$ and $H \subseteq \mathbb{Q}$.

1. The following are equivalent.
   - $G \times H$ is generic on $\mathbb{P} \times \mathbb{Q}$ over $M$.
   - $G$ is generic on $\mathbb{P}$ over $M$, and $H$ is generic on $\mathbb{Q}$ over $M[G]$.
   - $H$ is generic on $\mathbb{Q}$ over $M$, and $G$ is generic on $\mathbb{P}$ over $M[H]$.
2. In this case $M[G \times H] = M[G][H] = M[H][G]$.
3. In this case $M[G] \cap M[H] = M$.
:::

::: proof
For the step from the product to $M[G]$ we use a name for a dense set. For the way back we take the second coordinates of a dense set. Part 3 looks at a new set of least rank.

*Part 1, from the product to two steps.* Let $G \times H$ be generic over $M$. Then $G$ and $H$ are filters. If $D \in M$ is dense in $\mathbb{P}$, then $D \times \mathbb{Q}$ is dense in the product and in $M$. So $G \times H$ meets it, and $G$ meets $D$. So $G$ is generic over $M$.

Let $D \in M[G]$ be dense in $\mathbb{Q}$, and let $\dot{D}$ be a name for $D$. Some $p_0 \in G$ forces that $\dot{D}$ is dense in $\check{\mathbb{Q}}$. In $M$ let
$$ E = \{(p, q) : p \le p_0 \text{ and } p \Vdash \check{q} \in \dot{D}\} . $$
We claim that $E$ is dense below $(p_0, \mathbb{1})$. Let $p_1 \le p_0$ and $q_1 \in \mathbb{Q}$. Then $p_1$ forces that some element of $\dot{D}$ is below $\check{q}_1$. By @lem:fnam-maximum and @lem:fnam-decide there are a $p_2 \le p_1$ and a $q_2 \le q_1$ in $\mathbb{Q}$ with $p_2 \Vdash \check{q}_2 \in \dot{D}$. So $(p_2, q_2) \in E$. By @prop:fpos-dense-below there is a pair $(p, q) \in E$ with $p \in G$ and $q \in H$. Then $q \in D$. So $H$ meets $D$.

*Part 1, from two steps to the product.* Let $G$ be generic over $M$ and $H$ generic over $M[G]$. Let $D \in M$ be dense in $\mathbb{P} \times \mathbb{Q}$. In $M[G]$ let
$$ D^* = \{q \in \mathbb{Q} : (p, q) \in D \text{ for some } p \in G\} . $$
It is dense in $\mathbb{Q}$. Let $q_0 \in \mathbb{Q}$. The set of the $p \in \mathbb{P}$ for which there is a $q \le q_0$ with $(p, q) \in D$ is in $M$, and it is dense in $\mathbb{P}$. So $G$ has such an element $p$, and the $q$ is in $D^*$. Now $H$ meets $D^*$ in some $q$. There is a $p \in G$ with $(p, q) \in D$. So $G \times H$ meets $D$.

This proves that the first two statements are equivalent. The map $(p, q) \mapsto (q, p)$ is an isomorphism from $\mathbb{P} \times \mathbb{Q}$ to $\mathbb{Q} \times \mathbb{P}$ in $M$. So the first and the third one are equivalent as well.

*Part 2.* The model $M[G][H]$ contains $M$ and $G \times H$, so $M[G \times H] \subseteq M[G][H]$ by @thm:fnam-extension. The model $M[G \times H]$ contains $M$ and $G$, so it contains $M[G]$. It also contains $H$. So $M[G][H] \subseteq M[G \times H]$. For $M[H][G]$ the proof is the same.

*Part 3.* Suppose that there is a set in $M[G] \cap M[H]$ that is not in $M$, and let $x$ be one of least rank. The elements of $x$ are also in both models, which are transitive, and they have a smaller rank. So $x \subseteq M$. Let $A \in M$ be the set of all sets of $M$ of rank less than the rank of $x$. Then $x \subseteq A$. Take $\sigma \in M^{\mathbb{P}}$ and $\tau \in M^{\mathbb{Q}}$ with $x = \sigma_G = \tau_H$.

The pairs $(p, \mathbb{1})$ and $(\mathbb{1}, q)$ turn names for $\mathbb{P}$ and for $\mathbb{Q}$ into names for the product, with the same values. So by @thm:fnam-truth there are a $p \in G$ and a $q \in H$ such that $\sigma_{G'} = \tau_{H'}$ for each generic filter $G' \times H'$ over $M$ that contains $(p, q)$.

We claim that $p$ decides $\check{a} \in \sigma$ for each $a \in A$. If not, then there are $p_1, p_2 \le p$ with $p_1 \Vdash \check{a} \in \sigma$ and $p_2 \Vdash \check{a} \notin \sigma$. Take a $q' \le q$ that decides $\check{a} \in \tau$. If $q'$ forces $\check{a} \in \tau$, let $G' \times H'$ be generic with $(p_2, q') \in G' \times H'$. Then $a \in \tau_{H'}$ and $a \notin \sigma_{G'}$. This contradicts $\sigma_{G'} = \tau_{H'}$. If $q'$ forces $\check{a} \notin \tau$, we use $(p_1, q')$ in the same way.

So $x = \{a \in A : p \Vdash \check{a} \in \sigma\}$. By @thm:fnam-definability this set is in $M$, a contradiction.
:::

@fig:pcar-product shows the models of the theorem.

::: figure fig:pcar-product {fig=f9-pcar-product width=0.7}
Four models. Each arrow is a generic extension, with the filter next to it. Both ways from $M$ to the top give the same model, and the two models in the middle have only the sets of $M$ in common.
:::

In the second step the word "over $M[G]$" matters. It is not enough that $H$ is generic over $M$.

::: pitfall
If $G$ is generic on an atomless poset $\mathbb{P}$ over $M$, then $G \times G$ is not generic on $\mathbb{P} \times \mathbb{P}$. The set $\{(p, q) : p \perp q\}$ is dense in $\mathbb{P} \times \mathbb{P}$, and $G$ is a filter, so $G \times G$ does not meet it. In the two-step form: $G$ is in $M[G]$, so it is not generic over $M[G]$ (@prop:fpos-not-in-model).
:::

There are even generic filters $G$ and $H$ over $M$ such that no generic extension of $M$ contains both. @exr:pcar-no-amalgam builds two of them.

## Splitting a poset of partial functions

Let $I = I_0 \cup I_1$ with disjoint $I_0, I_1$. The map $p \mapsto (p \restriction I_0, p \restriction I_1)$ is an isomorphism
$$ \operatorname{Fn}(I, J, \kappa) \cong \operatorname{Fn}(I_0, J, \kappa) \times \operatorname{Fn}(I_1, J, \kappa) . $$ {#eq:pcar-split}

::: example ex:pcar-two-cohen (Two Cohen reals in one)
Let $I = \omega$, let $I_0$ be the even numbers and $I_1$ the odd numbers. Let $c$ be a Cohen real over $M$: $c = \bigcup G$ for a generic filter $G$ on $\operatorname{Fn}(\omega, 2)$. Let $c_0(n) = c(2n)$ and $c_1(n) = c(2n + 1)$. For example, if $c$ starts with $0, 1, 1, 0, 1, 1, 0, 0$, then $c_0$ starts with $0, 1, 1, 0$ and $c_1$ starts with $1, 0, 1, 0$.

Each half of the product is isomorphic to $\operatorname{Fn}(\omega, 2)$. By @thm:pcar-product, $c_0$ is a Cohen real over $M$, and $c_1$ is a Cohen real over $M[c_0]$. It is also true that $c_0$ is a Cohen real over $M[c_1]$. Finally $M[c] = M[c_0][c_1]$ and $M[c_0] \cap M[c_1] = M$.

Now read this from the other side. If you add a Cohen real, and then a second one over the new model, then one Cohen real has done the work of both. After $M[c_0]$ there is always one more real to come: $M \subsetneq M[c_0] \subsetneq M[c]$.
:::

In the same way $\operatorname{Fn}(\omega_2 \times \omega, 2)$ splits at each $\alpha < \omega_2$ into the rows before $\alpha$ and the rest. So $M[G]$ is an extension of $M[G_\alpha]$, where $G_\alpha$ knows the first $\alpha$ rows, and the row $g_\alpha$ is a Cohen real over $M[G_\alpha]$. Chapters 8 and 11 use this again and again. A set in $M[G]$ is often already in the model of a small part, and the rest of the poset is a poset of the same kind.

::: check chk:pcar-product
1. Let $\mathbb{Q}$ have only the element $\mathbb{1}$. What does @thm:pcar-product say?
2. In @ex:pcar-two-cohen let $d(n) = c_0(n) + c_1(n)$ modulo $2$. Show that $d \notin M[c_0]$.
3. Is a product of two $\kappa$-closed posets $\kappa$-closed?
4. Let $c$ be a Cohen real, and let $c'(n) = 1 - c(n)$. Is $c'$ a Cohen real over $M$? Is it one over $M[c]$?
:::
