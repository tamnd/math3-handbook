---
title: Closed and distributive posets
---

Chain conditions protect the cardinals from some point on. Now we protect the cardinals up to some point.

::: definition def:pcar-closed (Closed poset)
Let $\kappa$ be an infinite cardinal. A forcing poset $\mathbb{P}$ is **κ-closed** if for each ordinal $\beta < \kappa$ and each decreasing sequence $(p_\xi)_{\xi < \beta}$ in $\mathbb{P}$ there is a $q \in \mathbb{P}$ with $q \le p_\xi$ for all $\xi < \beta$. (Decreasing means that $p_\eta \le p_\xi$ for $\xi < \eta$.) An $\omega_1$-closed poset is also called *$\sigma$-closed*.
:::

Each poset is $\omega$-closed. In a $\sigma$-closed poset each decreasing sequence $p_0 \ge p_1 \ge \dots$ has a lower bound. @fig:pcar-closed shows how a longer sequence is built: a lower bound is taken at each limit step.

::: lemma lem:pcar-fn-closed (Partial functions)
If $\kappa$ is a regular infinite cardinal, then $\operatorname{Fn}(I, J, \kappa)$ is $\kappa$-closed.
:::

::: proof
Let $(p_\xi)_{\xi < \beta}$ be decreasing with $\beta < \kappa$, and let $q = \bigcup_{\xi < \beta} p_\xi$. Any two $p_\xi$ are parts of one function, so $q$ is a function. It is a union of fewer than $\kappa$ sets of size less than $\kappa$. Since $\kappa$ is regular, $|q| < \kappa$.
:::

::: figure fig:pcar-closed {fig=f9-pcar-closed width=0.92}
A decreasing sequence in a $\sigma$-closed poset, drawn from left to right. The condition $p_{n + 1}$ decides one more value of the function $\dot{f}$. The lower bound $p_\omega$ decides all values $\dot{f}(0), \dot{f}(1), \dots$ at the same time, and the sequence goes on below it.
:::

## New functions

What must a poset satisfy, so that no new function on a small ordinal appears? For a name $\dot{f}$, the conditions that decide $\dot{f}(\xi)$ form an open dense set $D_\xi$. A condition that decides all values is a member of each $D_\xi$. So we need common members of many open dense sets.

::: definition def:pcar-distributive (Distributive poset)
Let $\kappa$ be an infinite cardinal. A forcing poset $\mathbb{P}$ is **κ-distributive** if for each family $(D_\xi)_{\xi < \beta}$ of open dense sets with $\beta < \kappa$ the intersection $\bigcap_{\xi < \beta} D_\xi$ is dense.
:::

The intersection is also open. Not all books count in the same way: some use the name for $\kappa$ many sets, and we use it for fewer than $\kappa$.

::: proposition prop:pcar-distributive (Closed, distributive, no new functions)
Let $\kappa$ be an infinite cardinal of $M$, and let $\mathbb{P} \in M$ be a forcing poset.

1. If $\mathbb{P}$ is $\kappa$-closed in $M$, then it is $\kappa$-distributive in $M$.
2. Let $\mathbb{P}$ be $\kappa$-distributive in $M$, let $G$ be generic on $\mathbb{P}$ over $M$, let $\beta < \kappa$ and $B \in M$. Then each function $f: \beta \to B$ in $M[G]$ is in $M$.
3. If $\mathbb{P}$ is separative and the conclusion of part 2 is true for all $G$, $\beta < \kappa$ and $B$, then $\mathbb{P}$ is $\kappa$-distributive in $M$.
:::

::: proof
*Part 1.* We work in $M$. Let $(D_\xi)_{\xi < \beta}$ be open dense sets with $\beta < \kappa$, and let $p \in \mathbb{P}$. By recursion, using a choice function, we build a decreasing sequence $(p_\xi)_{\xi \le \beta}$. Let $p_0 = p$, and let $p_{\xi + 1} \le p_\xi$ be an element of $D_\xi$. If $\xi \le \beta$ is a limit ordinal, then the sequence $(p_\eta)_{\eta < \xi}$ has length $\xi < \kappa$, and we let $p_\xi$ be a lower bound of it. Then $p_\beta \le p_{\xi + 1} \in D_\xi$ for each $\xi < \beta$. Since $D_\xi$ is open, $p_\beta \in D_\xi$. So $p_\beta \le p$ is in the intersection.

*Part 2.* Let $\dot{f}$ be a name for $f$, and let $p \in G$ force that $\dot{f}$ is a function from $\check{\beta}$ to $\check{B}$. For $\xi < \beta$ let $D_\xi$ be the set of the $q \in \mathbb{P}$ such that $q \perp p$, or $q \le p$ and $q \Vdash \dot{f}(\check{\xi}) = \check{b}$ for some $b \in B$. By @thm:fnam-definability the sequence $(D_\xi)_{\xi < \beta}$ is in $M$. Each $D_\xi$ is open. It is dense: let $r \in \mathbb{P}$. If $r \perp p$, then $r \in D_\xi$. If not, take a common extension of $r$ and $p$, and extend it by @lem:fnam-decide to a condition that decides the value.

So $D = \bigcap_{\xi < \beta} D_\xi$ is dense, and there is a $q \in G \cap D$. Since $q$ and $p$ are both in $G$, they are compatible. So $q$ decides all values of $\dot{f}$. For each $\xi < \beta$ the value $f(\xi)$ is the unique $b \in B$ with $q \Vdash \dot{f}(\check{\xi}) = \check{b}$. This defines $f$ in $M$.

*Part 3.* Let $(D_\xi)_{\xi < \beta} \in M$ be open dense sets with $\beta < \kappa$, and let $p \in \mathbb{P}$. By @lem:fpos-maximal-antichain, choose in $M$ a maximal antichain $A_\xi \subseteq D_\xi$ for each $\xi$. Let $G$ be generic with $p \in G$. For each $\xi$ the set $G \cap A_\xi$ has exactly one element $f(\xi)$. The function $f: \beta \to \mathbb{P}$ is in $M[G]$, so it is in $M$. Some $r \in G$ with $r \le p$ forces $\check{f}(\check{\xi}) \in \dot{G}$ for all $\xi < \beta$. So each extension of $r$ is compatible with $f(\xi)$. Since $\mathbb{P}$ is separative, $r \le f(\xi) \in D_\xi$. Hence $r \in D_\xi$ for each $\xi < \beta$, and $r \le p$.
:::

So for separative posets, "$\kappa$-distributive" and "no new functions on ordinals below $\kappa$" are the same. Without "separative" this can fail. Let $\mathbb{P} = \{q_0, q_1, q_2, \dots\}$ with $q_0 > q_1 > q_2 > \dots$. This poset adds nothing, but the open dense sets $D_n = \{q_m : m \ge n\}$ have an empty intersection.

::: theorem thm:pcar-closed (Closed posets preserve cardinals up to κ)
Let $\kappa$ be an infinite cardinal of $M$, let $\mathbb{P} \in M$ be $\kappa$-closed in $M$, and let $G$ be generic on $\mathbb{P}$ over $M$.

1. If $\beta < \kappa$ is an ordinal, $B \in M$, and $f \in M[G]$ is a function from $\beta$ to $B$, then $f \in M$.
2. For each cardinal $\mu < \kappa$ of $M$ the models $M$ and $M[G]$ have the same subsets of $\mu$.
3. An ordinal $\mu \le \kappa$ is a cardinal of $M[G]$ if and only if it is a cardinal of $M$.
4. If $\lambda \in M$ is a limit ordinal with $\operatorname{cf}^M(\lambda) \le \kappa$, then $\operatorname{cf}^{M[G]}(\lambda) = \operatorname{cf}^M(\lambda)$.

All this is true for each poset that is $\kappa$-distributive in $M$.
:::

::: proof
*Part 1* is @prop:pcar-distributive. *Part 2* follows, since a subset of $\mu$ is given by a function from $\mu$ to $2$.

*Part 3.* Let $\mu \le \kappa$ be a cardinal of $M$, and suppose that in $M[G]$ there is a function $f$ from some $\beta < \mu$ onto $\mu$. Then $f \in M$ by part 1, and $\mu$ is not a cardinal of $M$. This is a contradiction. The other direction is clear from Section 7.1.

*Part 4.* Let $\beta = \operatorname{cf}^{M[G]}(\lambda)$. Then $\beta \le \operatorname{cf}^M(\lambda) \le \kappa$. If $\beta = \kappa$, then both are $\kappa$. If $\beta < \kappa$, then a cofinal function from $\beta$ to $\lambda$ in $M[G]$ is in $M$ by part 1. So $\operatorname{cf}^M(\lambda) \le \beta$.
:::

The case $\kappa = \omega_1$ contains part 1 of @thm:cnch-force-ch.

## New subsets of κ

Now we put both methods together. Fix a regular cardinal $\kappa$. The poset $\operatorname{Fn}(\lambda \times \kappa, 2, \kappa)$ adds $\lambda$ new subsets of $\kappa$. It is $\kappa$-closed, so cardinals up to $\kappa$ are safe. It has the $(2^{<\kappa})^+$-cc. If $2^{<\kappa} = \kappa$, then this is the $\kappa^+$-cc, and all cardinals from $\kappa^+$ on are safe too. The two parts meet, as in the first row of @fig:pcar-spectrum.

::: figure fig:pcar-spectrum {fig=f9-pcar-spectrum width=0.95}
The infinite cardinals of $M$ in a row. Closure protects the cardinals up to $\kappa$, and a chain condition protects the cardinals from $\theta$ on. Top: $\theta = \kappa^+$, and all cardinals survive. Bottom: $\theta = \kappa^{+3}$. The two cardinals in the gap are not protected, and there are posets that remove them.
:::

::: theorem thm:pcar-add-subsets (Adding λ subsets of κ)
Let $\kappa$ be an infinite regular cardinal of $M$ with $2^{<\kappa} = \kappa$ in $M$, and let $\lambda \ge \kappa$ be a cardinal of $M$. Let $\mathbb{P} = \operatorname{Fn}(\lambda \times \kappa, 2, \kappa)^M$, and let $G$ be generic on $\mathbb{P}$ over $M$.

1. $M$ and $M[G]$ have the same cardinals, and each limit ordinal of $M$ has the same cofinality in both models.
2. If $\mu < \kappa$ is a cardinal of $M$, then $\mu$ has the same subsets in $M$ and in $M[G]$.
3. $2^\kappa \ge \lambda$ is true in $M[G]$.
4. If $\lambda^\kappa = \lambda$ in $M$, then $2^\kappa = \lambda$ is true in $M[G]$.
:::

::: proof
*Parts 1 and 2.* We use @lem:pcar-fn-closed and @cor:pcar-fn in $M$. The poset is $\kappa$-closed, and it has the $\kappa^+$-cc, since $(2^{<\kappa})^+ = \kappa^+$. By @thm:pcar-closed the cardinals up to $\kappa$ stay cardinals, and so do cofinalities up to $\kappa$. By @thm:pcar-cc with $\theta = \kappa^+$ the same is true from $\kappa^+$ on. In $M$ there is no cardinal between $\kappa$ and $\kappa^+$. Part 2 is part 2 of @thm:pcar-closed.

*Part 3.* The function $g = \bigcup G$ goes from $\lambda \times \kappa$ to $2$. For $\alpha < \lambda$ let $g_\alpha(\xi) = g(\alpha, \xi)$. Let $\alpha \ne \beta$, and let $D_{\alpha \beta}$ be the set of the conditions $p$ for which there is a $\xi < \kappa$ with $p(\alpha, \xi) \ne p(\beta, \xi)$, both defined. It is in $M$. It is dense: $|p| < \kappa$, so for some $\xi < \kappa$ neither $(\alpha, \xi)$ nor $(\beta, \xi)$ is in $\operatorname{dom}(p)$, and we can add both with different values. So $g_\alpha \ne g_\beta$. In $M[G]$ there are $\lambda$ different functions from $\kappa$ to $2$.

*Part 4.* In $M$ each condition is empty or the range of a function from $\kappa$ to $(\lambda \times \kappa) \times 2$. So $|\mathbb{P}| \le \lambda^\kappa = \lambda$. By @prop:pcar-power-bound we have $2^\kappa \le |\lambda^\kappa| = \lambda$ in $M[G]$, where $\lambda^\kappa$ is computed in $M$.
:::

For $\kappa = \omega$ the condition $2^{<\omega} = \omega$ is always true, and we have @thm:cnch-not-ch and @thm:cnch-continuum again.

::: example ex:pcar-aleph-three (The value ℵ₃ for the power of ℵ₁)
Let GCH be true in $M$, and let $\mathbb{P} = \operatorname{Fn}(\omega_3 \times \omega_1, 2, \omega_1)^M$. So $\kappa = \omega_1$ and $\lambda = \omega_3$. We check the hypotheses in $M$. First, $2^{<\omega_1} = 2^{\aleph_0} = \aleph_1$ by CH. Second, $\aleph_3^{\aleph_1} = \aleph_3$ by @prop:cof-gch-powers, since $\aleph_1 < \operatorname{cf} \aleph_3$. So:

- $\mathbb{P}$ is closed under countable sequences, and it has the $\omega_2$-cc;
- $M$ and $M[G]$ have the same cardinals and the same reals, so CH is true in $M[G]$;
- $2^{\aleph_1} = \aleph_3$ in $M[G]$.

So $2^{\aleph_0} = \aleph_1$ does not decide $2^{\aleph_1}$. This is the first case of the theorem of Easton in Chapter 8.
:::

::: example ex:pcar-lost (The same poset over another model)
Now let $2^{\aleph_0} = \aleph_2$ in $M$, and take the same poset $\mathbb{P} = \operatorname{Fn}(\omega_3 \times \omega_1, 2, \omega_1)^M$. It is still $\sigma$-closed. So $\omega_1$ is preserved, and there are no new reals. But $2^{<\omega_1} = \aleph_2$, and we only get the $\omega_3$-cc. The cardinal $\aleph_2$ is in the gap.

It is lost. Let $x \in 2^\omega \cap M$. A condition $p$ is countable, so there is a limit ordinal $\gamma < \omega_1$ such that $p$ is not defined at any $(0, \gamma + n)$. We can extend $p$ such that $p(0, \gamma + n) = x(n)$ for all $n$. So in $M[G]$ each real $x$ occurs in the row $g_0$ at some limit ordinal $\gamma$, and $\gamma \mapsto (g_0(\gamma + n))_{n \in \omega}$ is a map from a subset of $\omega_1$ onto $2^\omega \cap M$. This set has $\aleph_2$ elements in $M$. So $|\omega_2^M| = \aleph_1$ in $M[G]$.

By the $\omega_3$-cc nothing else is lost. The first cardinals of $M[G]$ are $\omega$, $\omega_1^M$, $\omega_3^M$, $\omega_4^M$, and CH is true in $M[G]$. So part 1 of the theorem fails. The proof of part 3 still gives $\omega_3^M$ different subsets of $\omega_1$. But $\omega_3^M$ is now only $\omega_2$, so we learn no more than $2^{\aleph_1} \ge \aleph_2$. In general, for regular $\kappa$, the poset $\operatorname{Fn}(\kappa, 2, \kappa)$ makes $2^{<\kappa}$ an ordinal of size $\kappa$.
:::

::: check chk:pcar-closed
1. Why is $\operatorname{Fn}(I, 2, \aleph_\omega)$ with $I$ infinite and $|I| \ge \aleph_\omega$ not $\aleph_\omega$-closed?
2. Is a $\sigma$-closed poset with the ccc interesting? Use @exr:pcar-closed-antichain.
3. Let GCH be true in $M$. Which cardinals $\lambda$ satisfy the hypothesis of part 4 for $\kappa = \omega_2$ among $\aleph_3$, $\aleph_\omega$, $\aleph_{\omega + 1}$, $\aleph_{\omega_1}$ and $\aleph_{\omega_3}$?
4. Which new sets does the poset of @ex:pcar-aleph-three add, if there are no new reals?
:::
