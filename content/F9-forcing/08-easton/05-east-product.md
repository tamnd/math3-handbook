---
title: The Easton product
---

Now we take many cardinals at the same time. First we say exactly what a plan is.

::: definition def:east-function (Easton function)
An **Easton function** is a function $E$ with these properties.

- The domain of $E$ is a set of infinite regular cardinals, and the values of $E$ are cardinals.
- If $\kappa \le \mu$ are in the domain, then $E(\kappa) \le E(\mu)$.
- $\operatorname{cf}(E(\kappa)) > \kappa$ for each $\kappa \in \operatorname{dom}(E)$.
:::

The third property implies $E(\kappa) > \kappa$. When we force over $M$, we take $E \in M$, and all words of the definition are meant in $M$. The list $(3, 5, 5, 7)$ of Section 8.1 is the Easton function with the domain $\{\aleph_0, \aleph_1, \aleph_2, \aleph_3\}$ and the values $\aleph_3, \aleph_5, \aleph_5, \aleph_7$. Another example has the domain $\{\aleph_n : n \in \omega\}$ and the values $E(\aleph_n) = \aleph_{n + 2}$.

For each $\kappa$ in the domain we know a poset that makes $2^\kappa = E(\kappa)$. We want the product of all these posets. For two cardinals a condition is a pair. For infinitely many cardinals we must decide at how many places a condition can say something. The answer of Easton depends on the place.

::: definition def:east-product (Easton product)
Let $E$ be an Easton function. The *Easton product* $\mathbb{P}_E$ is the set of all functions $p$ with these properties.

- $\operatorname{dom}(p) \subseteq \operatorname{dom}(E)$, and $p(\kappa) \in \operatorname{Fn}(E(\kappa) \times \kappa, 2, \kappa)$ for each $\kappa \in \operatorname{dom}(p)$.
- $|\operatorname{dom}(p) \cap \theta| < \theta$ for each regular cardinal $\theta$.

The order is $p \le q$ if $\operatorname{dom}(p) \supseteq \operatorname{dom}(q)$ and $p(\kappa) \supseteq q(\kappa)$ for each $\kappa \in \operatorname{dom}(q)$. The set $\operatorname{dom}(p)$ is the support of $p$. A set of regular cardinals that satisfies the second condition is called an **Easton support**.
:::

The largest condition is the empty function. If $\kappa \notin \operatorname{dom}(p)$, then $p$ says nothing about the subsets of $\kappa$. So it means the same as $p(\kappa) = \emptyset$.

::: example ex:east-condition (Which supports are allowed?)
Let $\operatorname{dom}(E)$ be the set of all regular cardinals below some large cardinal, and let $X \subseteq \operatorname{dom}(E)$. When is $X$ an Easton support? We look at the regular cardinals $\theta$ in turn.

- $\theta = \omega$. There is no infinite cardinal below $\omega$, so $X \cap \omega = \emptyset$.
- $\theta = \aleph_{\alpha + 1}$. The infinite cardinals below $\theta$ are the $\aleph_\beta$ with $\beta \le \alpha$. There are $|\alpha + 1| \le \aleph_\alpha$ of them. So $|X \cap \theta| < \theta$ is true for each $X$.
- $\theta$ is an uncountable regular limit cardinal. There are $\theta$ regular cardinals below $\theta$. Now the condition says something: $X \cap \theta$ must have size less than $\theta$. Since $\theta$ is regular, this is true if and only if $X \cap \theta$ is bounded in $\theta$.

So $X = \{\aleph_n : n \in \omega\}$ is allowed, and so is the set of all $\aleph_{\alpha + 1}$ with $\alpha < \omega_1$. If there is no uncountable regular limit cardinal below $\sup \operatorname{dom}(E)$, then each condition can speak at all places. GCH makes each uncountable regular limit cardinal inaccessible, since it is then a strong limit cardinal. So under GCH the support condition speaks only about inaccessible cardinals.
:::

::: figure fig:east-support {fig=f9-east-support width=0.92}
A condition of the Easton product. The columns are regular cardinals, and a dark part is the piece $p(\kappa)$. Below the inaccessible cardinals $\theta_0$ and $\theta_1$ the support is bounded, so there is a last dark column and then an empty stretch. At $\theta_0$ itself the condition can speak again.
:::

## Cutting the product

Easton's lemma needs a product of two factors. For each regular $\lambda$ we cut $\mathbb{P}_E$ at $\lambda$. For $p \in \mathbb{P}_E$ let $p^{\le \lambda}$ be the restriction of $p$ to the cardinals $\kappa \le \lambda$, and let $p^{> \lambda}$ be the restriction to the cardinals $\kappa > \lambda$. Let
$$ \mathbb{P}_E^{\le \lambda} = \{p \in \mathbb{P}_E : \operatorname{dom}(p) \subseteq \lambda \cup \{\lambda\}\}, \qquad \mathbb{P}_E^{> \lambda} = \{p \in \mathbb{P}_E : \operatorname{dom}(p) \cap (\lambda \cup \{\lambda\}) = \emptyset\} . $$
These are the lower part and the upper part at $\lambda$. The coordinate $\lambda$ belongs to the lower part.

::: lemma lem:east-split (Cutting at λ)
Let GCH be true, let $E$ be an Easton function, and let $\lambda$ be an infinite regular cardinal.

1. The map $p \mapsto (p^{\le \lambda}, p^{> \lambda})$ is an isomorphism from $\mathbb{P}_E$ to $\mathbb{P}_E^{\le \lambda} \times \mathbb{P}_E^{> \lambda}$.
2. $\mathbb{P}_E^{> \lambda}$ is $\lambda^+$-closed.
3. $\mathbb{P}_E^{\le \lambda}$ has the $\lambda^+$-chain condition.
:::

::: proof
*Part 1.* The inverse map is $(p, q) \mapsto p \cup q$. The function $p \cup q$ satisfies the support condition, because the union of two sets of size less than $\theta$ has size less than $\theta$ for each infinite cardinal $\theta$. Both maps preserve the order.

*Part 2.* Let $(p_\xi)_{\xi < \beta}$ be a decreasing sequence in the upper part with $\beta < \lambda^+$. We take the union at each coordinate. Let $q$ have the domain $\bigcup_{\xi < \beta} \operatorname{dom}(p_\xi)$, and let $q(\kappa)$ be the union of the $p_\xi(\kappa)$ over all $\xi$ with $\kappa \in \operatorname{dom}(p_\xi)$. We check that $q$ is a condition.

- *Coordinates.* Let $\kappa \in \operatorname{dom}(q)$. The sets $p_\xi(\kappa)$ increase, so $q(\kappa)$ is a function. It is a union of at most $\lambda$ sets of size less than $\kappa$. Since $\kappa > \lambda$ is regular, $|q(\kappa)| < \kappa$.
- *Support.* Let $\theta$ be regular. If $\theta \le \lambda$, then $\operatorname{dom}(q) \cap \theta = \emptyset$. If $\theta > \lambda$, then $\operatorname{dom}(q) \cap \theta$ is a union of at most $\lambda$ sets of size less than $\theta$. So its size is less than $\theta$, because $\theta$ is regular.

So $q$ is in the upper part, and it is a lower bound of the sequence.

*Part 3.* We write a condition $p$ of the lower part as one function. Let $I$ be the set of all triples $(\kappa, \alpha, \xi)$ with $\kappa \in \operatorname{dom}(E)$, $\kappa \le \lambda$, $\alpha < E(\kappa)$ and $\xi < \kappa$. Let $\hat p$ be the function with $\hat p(\kappa, \alpha, \xi) = p(\kappa)(\alpha, \xi)$, whenever this is defined.

We show that $|\hat p| < \lambda$. The part at the coordinate $\lambda$ is $p(\lambda)$, and it has size less than $\lambda$. Below $\lambda$ there are $|\operatorname{dom}(p) \cap \lambda| < \lambda$ coordinates $\kappa$, by the support condition for $\theta = \lambda$. Each of them gives a set $p(\kappa)$ of size less than $\kappa$, hence less than $\lambda$. Since $\lambda$ is regular, the union of fewer than $\lambda$ sets of size less than $\lambda$ has size less than $\lambda$. So $\hat p \in \operatorname{Fn}(I, 2, \lambda)$.

If $\hat p \cup \hat q$ is a function, then $p$ and $q$ are compatible: the condition $r$ with $r(\kappa) = p(\kappa) \cup q(\kappa)$ is below both. (Where one of the two is not defined we take the other one.) So if $p$ and $q$ are incompatible, then $\hat p$ and $\hat q$ are incompatible in $\operatorname{Fn}(I, 2, \lambda)$. An antichain in the lower part gives an antichain of the same size in $\operatorname{Fn}(I, 2, \lambda)$. By @cor:pcar-fn this size is at most $2^{<\lambda}$, and $2^{<\lambda} = \lambda$ by GCH.
:::

The proof of part 3 treats three kinds of $\lambda$ in one argument. For $\lambda = \omega$ the lower part has at most one coordinate, and its conditions are finite. For a successor cardinal $\lambda$ the support condition gives no work. For an inaccessible $\lambda$ the support condition is what makes $\hat p$ small. Behind @cor:pcar-fn stands the Δ-system lemma, and it needs $\lambda^{<\lambda} = \lambda$. This is the place where GCH in the ground model is used.

::: figure fig:east-split {fig=f9-east-split width=0.92}
The product $\mathbb{P}_E$ cut at $\lambda$. The lower part has the coordinates $\kappa \le \lambda$, and its conditions have size less than $\lambda$. It has the $\lambda^+$-cc. The upper part has the coordinates $\kappa > \lambda$, and it is $\lambda^+$-closed. All subsets of $\lambda$ in $M[G]$ come from the lower part.
:::

::: example ex:east-full-support (Why not full support?)
Suppose that we allow every set $X \subseteq \operatorname{dom}(E)$ as a support. Then part 2 of the lemma is still true. What happens to part 3?

Let GCH be true, let $\theta$ be the first inaccessible cardinal, and let $E(\kappa) = \kappa^{++}$ for all regular $\kappa < \theta$. Then $\operatorname{dom}(E)$ has $\theta$ elements. For each $d : \operatorname{dom}(E) \to 2$ let $p_d$ be the function with
$$ p_d(\kappa) = \{((0, 0), d(\kappa))\} \quad \text{for all } \kappa \in \operatorname{dom}(E) . $$
So $p_d$ says one bit at each coordinate. If $d \ne e$, then there is a $\kappa$ with $d(\kappa) \ne e(\kappa)$, and there $p_d$ and $p_e$ contradict each other. So the $p_d$ form an antichain of size $2^\theta = \theta^+$. The product with full support does not have the $\theta^+$-chain condition, and part 3 fails for $\lambda = \theta$. This does not show that a cardinal is lost. It shows that our proof has no way to protect $\theta^+$.

With an Easton support $p_d$ itself is not a condition, and only its restrictions to bounded sets are. For the bound $\gamma < \theta$ there are at most $2^{|\gamma|} < \theta$ such restrictions.
:::

::: check chk:east-product
1. Let $E$ have the domain $\{\aleph_0, \aleph_1\}$ and the values $\aleph_3$ and $\aleph_5$. Describe $\mathbb{P}_E$ with the posets of Section 8.3.
2. Is $E(\aleph_n) = \aleph_\omega$ for all $n \ge 1$ an Easton function? Is $E(\aleph_n) = \aleph_{\omega_n}$?
3. Let $E(\aleph_n) = \aleph_{n + 2}$ for all $n$. Describe the lower part at $\aleph_1$. Which chain condition does it have?
4. Why does the lemma put the coordinate $\lambda$ into the lower part, and not into the upper part?
:::
