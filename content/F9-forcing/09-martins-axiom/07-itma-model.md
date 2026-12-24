---
title: A model of Martin's axiom
---

Now we build an extension in which the axiom is true and CH is false. The idea is simple to say. We go through $\kappa$ steps, and in each step we take one small ccc poset and add a generic filter for it. At the end every small ccc poset has had its turn. The difficulty is that most of these posets do not exist when we begin.

## Give everybody a turn

At step $\alpha$ we can see all posets of the model $M[G_\alpha]$, and there can be $\kappa$ of them. We treat one and must come back for the others, while new ones arrive at each step. So a task has two coordinates: the step $\beta$ at which it appears, and its number $\gamma$ in the list that we make at that step.

::: lemma lem:itma-bookkeeping (Bookkeeping)
Let $\kappa$ be an infinite cardinal. There is a function $\pi: \kappa \to \kappa \times \kappa$ such that

1. if $\pi(\alpha) = (\beta, \gamma)$, then $\beta \le \alpha$;
2. for each $(\beta, \gamma) \in \kappa \times \kappa$ there is an $\alpha$ with $\pi(\alpha) = (\beta, \gamma)$.
:::

::: proof
By @thm:crd-hessenberg there is a bijection $f$ from $\kappa$ onto $\kappa \times \kappa \times \kappa$. Let $f(\alpha) = (\beta, \gamma, \delta)$. If $\beta \le \alpha$, let $\pi(\alpha) = (\beta, \gamma)$, and otherwise let $\pi(\alpha) = (0, 0)$. This gives rule 1. For given $\beta$ and $\gamma$ there are $\kappa$ ordinals $\alpha$ for which $f(\alpha)$ has the form $(\beta, \gamma, \delta)$. Fewer than $\kappa$ of them are less than $\beta$. So there is one with $\alpha \ge \beta$, and then $\pi(\alpha) = (\beta, \gamma)$.
:::

Rule 1 says that no task is treated before it appears. Rule 2 says that each task gets a turn. For $\kappa = \omega$, @fig:itma-bookkeeping shows a function of this kind with a rule that a program can use. Section 9.9 studies it.

::: figure fig:itma-bookkeeping {fig=f9-itma-bookkeeping width=0.8}
The first 25 turns of a bookkeeping function on $\omega \times \omega$. The number in the cell $(\beta, \gamma)$ is the turn at which the task is treated. It is never smaller than $\beta$.
:::

## The construction

::: theorem thm:itma-solovay-tennenbaum (Solovay and Tennenbaum)
Let $M$ be a countable transitive model of ZFC, and let $\kappa$ be an uncountable regular cardinal of $M$ with $2^{<\kappa} = \kappa$ in $M$. Then there is a poset $\mathbb{P} \in M$ that has the ccc in $M$, such that for each generic filter $G$ on $\mathbb{P}$ over $M$ the model $M[G]$ has the same cardinals as $M$, and
$$ \mathrm{MA} \quad \text{and} \quad 2^{\aleph_0} = \kappa \quad \text{are true in } M[G] . $$
:::

The proof has three parts: a count, the choice of the names, and the check that the last model is as we want. On a first reading take the count for granted.

::: proof
*The count.* Work in $M$. Let $\mu < \kappa$ be an infinite cardinal. Since $\kappa$ is regular, each function from $\mu$ to $\kappa$ is bounded. So
$$ \kappa^\mu \le \sum_{\alpha < \kappa} |\alpha|^\mu \le \kappa \cdot 2^{<\kappa} = \kappa . $$ {#eq:itma-count}

We build a finite support iteration of length $\kappa$, and we take each $\dot{\mathbb{Q}}_\alpha$ to be the check name of a cardinal $\mu_\alpha$ with $0 < \mu_\alpha < \kappa$, with the largest element $\check{0}$. Only the order is a new name. Then $p(\alpha)$ is always $\check{\xi}$ for some $\xi < \mu_\alpha$. So a condition in $\mathbb{P}_\alpha$ is given by a finite subset of $\alpha$ and finitely many ordinals less than $\kappa$. Hence $|\mathbb{P}_\alpha| \le \kappa$ for each $\alpha \le \kappa$.

*The lists.* Suppose that $\mathbb{P}_\beta$ is defined and has the ccc. Consider all pairs $(\mu, \rho)$, where $\mu$ is a cardinal with $0 < \mu < \kappa$ and $\rho$ is a nice $\mathbb{P}_\beta$-name for a subset of $\mu \times \mu$. There are at most $\kappa^{\aleph_0} = \kappa$ countable subsets of $\mathbb{P}_\beta$. So by @eq:itma-count there are at most $\kappa$ names $\rho$ for each $\mu$, and at most $\kappa$ pairs. We fix a list of them, in which pairs can be repeated:
$$ (\mu_{\beta\gamma}, \rho_{\beta\gamma}) \quad \text{for } \gamma < \kappa . $$ {#eq:itma-list}

*The step.* Suppose that $\mathbb{P}_\alpha$ is defined and has the ccc, and let $\pi(\alpha) = (\beta, \gamma)$ with the function $\pi$ of @lem:itma-bookkeeping. Then $\beta \le \alpha$, so the list of step $\beta$ exists. Let $\mu_\alpha = \mu_{\beta\gamma}$. Let $\rho'$ be the $\mathbb{P}_\alpha$-name that we get from $\rho_{\beta\gamma}$ if we replace each condition $p \in \mathbb{P}_\beta$ in it by $i_{\beta\alpha}(p)$. By part 4 of @lem:itma-restriction the value of $\rho'$ for $G_\alpha$ is the value of $\rho_{\beta\gamma}$ for $G_\beta$. In each extension $M[G_\alpha]$ the following is true.

> There is a relation $R$ on $\mu_\alpha$ such that $(\mu_\alpha, R, 0)$ is a ccc poset, and if $(\mu_\alpha, \rho', 0)$ is a ccc poset, then $R = \rho'$.

For if $\rho'$ does not give a ccc poset, then we can take $R = \mu_\alpha \times \mu_\alpha$. In this poset all elements are compatible. By @lem:fnam-maximum there is one name $\dot{\le}_\alpha$ such that $\mathbb{1}$ forces that $R = \dot{\le}_\alpha$ has this property. This completes the step. By @thm:itma-ccc-iteration all $\mathbb{P}_\alpha$ with $\alpha \le \kappa$ have the ccc. Let $\mathbb{P} = \mathbb{P}_\kappa$.

*The last model: cardinals.* Let $G$ be generic on $\mathbb{P}$ over $M$. By @thm:cnch-ccc-cardinals $M[G]$ has the same cardinals as $M$. Each real of $M[G]$ is the value of a nice name for a subset of $\omega$. In $M$ there are at most $(\kappa^{\aleph_0})^{\aleph_0} = \kappa$ such names. So $2^{\aleph_0} \le \kappa$ in $M[G]$.

*The last model: the axiom.* Let $\lambda < \kappa$ be an infinite cardinal. We show $\mathrm{MA}(\lambda)$ in $M[G]$. By @lem:itma-small it is enough to look at a ccc poset of size $\mu \le \lambda$. We carry it over to the set $\mu$, with $0$ as the largest element. So let $(\mu, R, 0)$ be a ccc poset in $M[G]$, and let $(D_\xi)_{\xi < \lambda}$ be a family of dense sets in $M[G]$. Let
$$ E = \{(\xi, x) \in \lambda \times \mu : x \in D_\xi\} . $$
With pairing functions of $M$ we can code $R$ and $E$ by subsets of ordinals less than $\kappa$. So by @lem:itma-reals-last-stage there is a $\beta < \kappa$ with $R, E \in M[G_\beta]$.

By @prop:fnam-nice-names $R$ is the value of a nice $\mathbb{P}_\beta$-name. So there is a $\gamma < \kappa$ such that $\mu = \mu_{\beta\gamma}$ and $R$ is the value of $\rho_{\beta\gamma}$. By @lem:itma-bookkeeping there is an $\alpha$ with $\pi(\alpha) = (\beta, \gamma)$, and $\alpha \ge \beta$. The poset $(\mu, R, 0)$ has the ccc in $M[G_\alpha]$. For an uncountable antichain in $M[G_\alpha]$ would be an antichain in $M[G]$, and it would be uncountable there, since both models have the same $\omega_1$. So at step $\alpha$ the value of $\dot{\le}_\alpha$ is $R$. The model $M[G_{\alpha + 1}]$ contains a filter $H_\alpha$ that is generic on $(\mu, R, 0)$ over $M[G_\alpha]$. All sets $D_\xi$ are in $M[G_\beta] \subseteq M[G_\alpha]$. So $H_\alpha$ meets each of them.

Hence $\mathrm{MA}(\lambda)$ is true in $M[G]$ for each infinite $\lambda < \kappa$. By @prop:itma-bounds $\lambda < 2^{\aleph_0}$ for all these $\lambda$, so $2^{\aleph_0} \ge \kappa$. Together $2^{\aleph_0} = \kappa$, and $\mathrm{MA}$ is true.
:::

One turn for each task was enough. At its turn the poset may have more dense sets than at the step $\beta$ at which it appeared, and the generic filter $H_\alpha$ meets them all. Dense sets that appear after the turn $\alpha$ do no harm. If we want a filter for them, we take a later $\beta$, and there the same poset has a new name and a new number.

## Suslin's hypothesis

::: corollary cor:itma-suslin-independent (Independence of Suslin's hypothesis)
If ZFC is consistent, then so is ZFC with $\mathrm{MA}$ and $2^{\aleph_0} = \aleph_2$. So if ZFC is consistent, then ZFC does not prove Suslin's hypothesis, and it does not refute it.
:::

::: proof
By @thm:gchl-consistency ZFC with GCH is consistent. We use @thm:fnam-consistency for the base theory ZFC with GCH, as in Section 6.5. Let $M$ be a countable transitive model of enough axioms of this theory, and let $\kappa = \omega_2^M$. It is regular, and $2^{<\kappa} = 2^{\aleph_1} = \aleph_2 = \kappa$ in $M$. Then @thm:itma-solovay-tennenbaum gives an extension with $\mathrm{MA}$ and $2^{\aleph_0} = \aleph_2$. There $\mathrm{MA}(\aleph_1)$ is true, so there is no Suslin line (@thm:itma-suslin). Hence ZFC does not refute Suslin's hypothesis. By @cor:gchl-suslin-in-l it does not prove it.
:::

In the same model each set of $\aleph_1$ reals has measure zero and is meagre, by Section 9.3, although there are $\aleph_2$ reals. This answers the questions of Section 9.1 in one direction.

::: pitfall
The filters $H_\alpha$ are generic over the models $M[G_\alpha]$. A filter in $M[G]$ that is generic over $M[G]$ itself does not exist for an atomless poset. MA gives a filter for fewer than $2^{\aleph_0}$ dense sets, and never for all of them.
:::

::: check chk:itma-model
1. In the proof, why can we not make one list of all small ccc posets of $M$ at the start and treat only them?
2. Where do we use that the poset has the ccc in the *last* model?
3. What does the theorem say for $\kappa = \omega_1^M$?
4. Let GCH be true in $M$. Can we take $\kappa = \omega_\omega^M$? Can $\mathrm{MA}$ be true with $2^{\aleph_0} = \aleph_{\omega + 1}$ in some extension?
:::
