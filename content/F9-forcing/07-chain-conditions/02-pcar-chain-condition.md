---
title: The θ-chain condition
---

Chapter 6 used posets whose antichains are countable. Now we replace "countable" by "of size less than $\theta$".

::: definition def:pcar-cc (θ-chain condition)
Let $\theta$ be an infinite cardinal. A forcing poset $\mathbb{P}$ satisfies the **θ-chain condition**, or *has the $\theta$-cc*, if each antichain in $\mathbb{P}$ has size less than $\theta$.
:::

The ccc of @def:cnch-ccc is the $\omega_1$-cc. If $\theta \le \theta'$, then the $\theta$-cc gives the $\theta'$-cc. A poset $\mathbb{P} \in M$ has the $\theta$-cc *in $M$* if $\theta$ is an infinite cardinal of $M$ and the definition is true in $M$: each antichain $A \in M$ of $\mathbb{P}$ satisfies $|A| < \theta$ in $M$. The name comes from Boolean algebras, where an antichain can be turned into a well-ordered chain.

The case $\theta = \omega$ is allowed. It says that all antichains are finite. @exr:pcar-finite shows that such a poset is of no use for forcing.

::: proposition prop:pcar-small (Small posets)
If $|\mathbb{P}| < \theta$, then $\mathbb{P}$ has the $\theta$-cc. So an infinite poset $\mathbb{P}$ has the $|\mathbb{P}|^+$-cc.
:::

::: proof
An antichain is a subset of $\mathbb{P}$.
:::

## Approximations

The next lemma contains @lem:cnch-approximation, which is the case $\theta = \omega_1$.

::: lemma lem:pcar-approximation (Approximation by small sets)
Let $\theta$ be an infinite cardinal of $M$, let $\mathbb{P} \in M$ have the $\theta$-cc in $M$, and let $G$ be generic on $\mathbb{P}$ over $M$. Let $A, B \in M$, and let $f \in M[G]$ be a function from $A$ to $B$. Then there is a function $F \in M$ with domain $A$ such that for each $a \in A$ we have $f(a) \in F(a) \subseteq B$, and $|F(a)| < \theta$ in $M$.
:::

::: proof
Let $\dot{f}$ be a name for $f$. By @thm:fnam-truth some $p \in G$ forces that $\dot{f}$ is a function from $\check{A}$ to $\check{B}$. For $a \in A$ let
$$ F(a) = \{b \in B : \text{there is a } q \le p \text{ with } q \Vdash \dot{f}(\check{a}) = \check{b}\} . $$
By @thm:fnam-definability the function $F$ is in $M$. Let $b = f(a)$. Some $r \in G$ forces $\dot{f}(\check{a}) = \check{b}$, and $p$ and $r$ have a common extension $q \in G$. So $b \in F(a)$.

We count $F(a)$ in $M$. For each $b \in F(a)$ choose a condition $q_b \le p$ with $q_b \Vdash \dot{f}(\check{a}) = \check{b}$. If $b \ne b'$, then $q_b \perp q_{b'}$ by @lem:fnam-decide. So $\{q_b : b \in F(a)\}$ is an antichain, and $b \mapsto q_b$ is one-to-one. Hence $|F(a)| < \theta$ in $M$.
:::

## Cofinalities and cardinals

A regular cardinal $\mu$ of $M$ stays regular if no function in $M[G]$ from a smaller ordinal is cofinal in $\mu$. We prove this for all $\mu \ge \theta$. The rest follows from it.

::: theorem thm:pcar-cc (The θ-chain condition preserves cardinals from θ on)
Let $\theta$ be an infinite regular cardinal of $M$, let $\mathbb{P} \in M$ have the $\theta$-cc in $M$, and let $G$ be generic on $\mathbb{P}$ over $M$.

1. If $\lambda \in M$ is a limit ordinal with $\operatorname{cf}^M(\lambda) \ge \theta$, then $\operatorname{cf}^{M[G]}(\lambda) = \operatorname{cf}^M(\lambda)$.
2. Each regular cardinal $\kappa \ge \theta$ of $M$ is a regular cardinal of $M[G]$.
3. An ordinal $\kappa \ge \theta$ is a cardinal of $M[G]$ if and only if it is a cardinal of $M$.
:::

::: proof
*Regular cardinals.* Let $\mu \ge \theta$ be a regular cardinal of $M$, let $\alpha < \mu$, and let $f \in M[G]$ be a function from $\alpha$ to $\mu$. We claim that $f$ is bounded in $\mu$. Take $F$ from @lem:pcar-approximation, and let
$$ U = \bigcup_{\xi < \alpha} F(\xi) \in M . $$
In $M$, each set $F(\xi)$ has size less than $\theta \le \mu$, so $\sup F(\xi) < \mu$ since $\mu$ is regular (@lem:cof-bounded). The map $\xi \mapsto \sup F(\xi)$ is in $M$, and it goes from $\alpha$ to $\mu$. By the regularity of $\mu$ it is bounded too. So $U$ is bounded in $\mu$. All values of $f$ are in $U$.

*Part 1.* Let $\mu = \operatorname{cf}^M(\lambda)$. It is a regular cardinal of $M$ with $\mu \ge \theta$. Let $c: \mu \to \lambda$ in $M$ be increasing and cofinal. Then $\operatorname{cf}^{M[G]}(\lambda) \le \mu$. Suppose that some $h \in M[G]$ is a cofinal function from an ordinal $\beta < \mu$ to $\lambda$. For $\xi < \beta$ let $f(\xi)$ be the least $\zeta < \mu$ with $c(\zeta) \ge h(\xi)$. Then $f: \beta \to \mu$ is in $M[G]$, and by the claim it has a bound $\zeta^* < \mu$. So $h(\xi) \le c(\zeta^*) < \lambda$ for all $\xi$. This contradicts the choice of $h$.

*Part 2.* Let $\kappa \ge \theta$ be regular in $M$. By part 1, $\operatorname{cf}^{M[G]}(\kappa) = \kappa$. An infinite ordinal that is equal to its cofinality is a regular cardinal.

*Part 3.* A cardinal of $M[G]$ is a cardinal of $M$, as Section 7.1 says. Let $\kappa \ge \theta$ be a cardinal of $M$. If it is regular in $M$, we use part 2. If it is singular in $M$, then it is a limit cardinal, and $\kappa > \theta$. So $\kappa$ is the supremum of the cardinals $\nu^+$ of $M$ with $\theta \le \nu < \kappa$. These are regular in $M$ (@thm:cof-successor-regular), so they are cardinals of $M[G]$. A supremum of cardinals is a cardinal.
:::

For $\theta = \omega_1$ this is @thm:cnch-ccc-cardinals. There $\operatorname{cf}^M(\lambda) = \omega$ is the only other case, and it causes no trouble. In general the theorem says nothing about cofinalities below $\theta$.

::: pitfall
The $\theta$-cc does not protect the cardinals below $\theta$. $\operatorname{Fn}(\omega, \omega_1)$ has size $\aleph_1$, so it has the $\omega_2$-cc, and it makes $\omega_1$ countable. The theorem does not say that something *happens* below $\theta$ either: each ccc poset has the $\omega_2$-cc as well.
:::

::: example ex:pcar-collapse-omega-one (The collapse of ω₁)
Let $\mathbb{P} = \operatorname{Fn}(\omega, \omega_1)^M$. In $M$ a condition is a finite subset of $\omega \times \omega_1$, so $|\mathbb{P}| = \aleph_1$ and $\mathbb{P}$ has the $\omega_2$-cc. By @thm:pcar-cc all cardinals of $M$ from $\omega_2^M$ on are cardinals of $M[G]$. By Section 7.1 the ordinal $\omega_1^M$ is countable in $M[G]$. No ordinal strictly between $\omega_1^M$ and $\omega_2^M$ is a cardinal of $M$. So $\omega_2^M$ is the first uncountable cardinal of $M[G]$, and everything moves by one step:

| cardinal of $M[G]$ | $\omega$ | $\omega_1$ | $\omega_2$ | $\omega_3$ | $\omega_\omega$ | $\omega_{\omega + 1}$ |
| --- | --- | --- | --- | --- | --- | --- |
| the same ordinal in $M$ | $\omega$ | $\omega_2^M$ | $\omega_3^M$ | $\omega_4^M$ | $\omega_\omega^M$ | $\omega_{\omega + 1}^M$ |

The first four infinite cardinals of $M[G]$ are $\omega$, $\omega_2^M$, $\omega_3^M$ and $\omega_4^M$. At $\omega_\omega$ the shift is no longer visible, since $1 + \omega = \omega$.
:::

## Counting subsets

In Chapter 6 we counted nice names (@def:fnam-nice-name) to find the value of $2^{\aleph_0}$. The same count works for each infinite cardinal.

::: proposition prop:pcar-power-bound (An upper bound for powers)
Let $\kappa$ be an infinite cardinal of $M$, let $\mathbb{P} \in M$ be infinite, and let $\mathbb{P}$ have the $\kappa^+$-cc in $M$. Let $\nu = |\mathbb{P}|^\kappa$, computed in $M$. Then $2^\kappa \le |\nu|$ is true in $M[G]$.
:::

::: proof
We work in $M$. An antichain has at most $\kappa$ elements. So each nonempty antichain is the range of a function from $\kappa$ to $\mathbb{P}$, and there are at most $\nu$ antichains. By @eq:fnam-nice-name a nice name for a subset of $\kappa$ is given by a function from $\kappa$ to the set of antichains. There are at most $\nu^\kappa = |\mathbb{P}|^{\kappa \cdot \kappa} = \nu$ of these. Let $(\sigma_\xi)_{\xi < \nu}$ be a list of all these names in $M$.

In $M[G]$ the map $\xi \mapsto (\sigma_\xi)_G$ is defined on $\nu$. By @prop:fnam-nice-names each subset of $\kappa$ in $M[G]$ is one of its values. So $|\mathcal{P}(\kappa)| \le |\nu|$ in $M[G]$.
:::

In fact $\nu$ is still a cardinal of $M[G]$. We have $\nu \ge 2^\kappa > \kappa$, and @thm:pcar-cc protects the cardinals from $\kappa^+$ on. But $\kappa$ itself is not protected. If it is no longer a cardinal in $M[G]$, then $2^\kappa$ stands for the size of $\mathcal{P}(\kappa)$.

::: check chk:pcar-chain-condition
1. Let $|\mathbb{P}| = \aleph_5$ in $M$. Which cardinals of $M$ are certainly cardinals of $M[G]$?
2. Where does the proof of @thm:pcar-cc use that $\theta$ is regular in $M$?
3. What are the first three infinite cardinals of $M[G]$ if $G$ is generic on $\operatorname{Fn}(\omega, \omega_2)^M$?
4. Let $\mathbb{P} \in M$ be countable in $M$ and infinite, and let $M$ satisfy GCH. Find $2^{\aleph_3}$ in $M[G]$.
:::
