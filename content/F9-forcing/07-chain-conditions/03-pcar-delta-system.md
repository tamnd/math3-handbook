---
title: The general Δ-system lemma
---

How do we show that an antichain is small? In Chapter 6 we took an uncountable family of finite conditions and found an uncountable subfamily whose domains form a Δ-system (@def:cnch-delta-system): any two of them meet in the same root $R$. Two conditions that agree on $R$ are then compatible. Now the conditions have size less than $\kappa$, for some infinite cardinal $\kappa$. How large must a family be, so that the method still works?

It must be large compared with the number of *small* subsets of small sets. For cardinals $\lambda \ge 2$ and an infinite cardinal $\kappa$ let
$$ \lambda^{<\kappa} = \sup \{\lambda^\mu : \mu < \kappa \text{ is a cardinal}\} . $$ {#eq:pcar-weak-power}
For example, $\lambda^{<\omega} = \lambda$ if $\lambda$ is infinite, and $\lambda^{<\omega_1} = \lambda^{\aleph_0}$. Since $2^\mu > \mu$ for each $\mu < \kappa$, we always have $\lambda^{<\kappa} \ge \kappa$.

::: theorem thm:pcar-delta-system (Δ-system lemma, general form)
Let $\kappa$ be an infinite cardinal, and let $\theta > \kappa$ be a regular cardinal such that $|\alpha|^{<\kappa} < \theta$ for each $\alpha < \theta$. Let $(A_i)_{i \in I}$ be a family of sets with $|I| = \theta$ and $|A_i| < \kappa$ for each $i \in I$. Then there is a set $J \subseteq I$ with $|J| = \theta$ such that $(A_i)_{i \in J}$ is a Δ-system.
:::

For $\kappa = \omega$ the condition says $|\alpha|^{<\omega} < \theta$, and this is true for each uncountable regular $\theta$. So @lem:cnch-delta-system is the case $\kappa = \omega$, $\theta = \omega_1$.

The idea of the proof is to move everything onto the line $\theta$. Then each set $A_\delta$ has a part below $\delta$ and a part from $\delta$ on, as in @fig:pcar-delta-system. Fodor's lemma keeps the lower parts below one fixed ordinal $\gamma$. There are few small subsets of $\gamma$, so many lower parts are equal. The upper parts we separate one after the other. On a first reading you can skip the proof and go on with @cor:pcar-fn.

::: figure fig:pcar-delta-system {fig=f9-pcar-delta-system width=0.95}
The proof on the line $\theta$. Each row is a set $A_\delta$ for a point $\delta$ of the stationary set $S$. The part of $A_\delta$ below $\delta$ lies below $\gamma$, and it is the same set $R$ in each row. The next $\delta'$ is taken above all elements of $A_\delta$. So the upper parts have no common points.
:::

::: proof
The set $I$ is the union of the sets $I_\mu = \{i \in I : |A_i| = \mu\}$ with $\mu < \kappa$ a cardinal. These are at most $\kappa < \theta$ sets, and $\theta$ is regular. So some $I_\mu$ has size $\theta$. We drop the other indices, and we rename the rest: we have a family $(A_\delta)_{\delta < \theta}$ of sets of the same size $\mu < \kappa$. The union of all $A_\delta$ has at most $\theta \cdot \kappa = \theta$ elements (@thm:crd-union-bound). So we can also assume that $A_\delta \subseteq \theta$ for each $\delta$.

*A stationary set.* Let $\nu = \mu^+$ if $\mu$ is infinite, and $\nu = \omega$ if $\mu$ is finite. Then $\nu$ is a regular cardinal with $\mu < \nu \le \kappa < \theta$. Let
$$ S = \{\delta < \theta : \operatorname{cf} \delta = \nu\} . $$
$S$ is stationary in $\theta$. Let $C$ be a club, and let $c: \theta \to C$ be its increasing enumeration. Then $c(\nu) \in C$ is the supremum of the increasing sequence $(c(\xi))_{\xi < \nu}$, so its cofinality is $\operatorname{cf} \nu = \nu$.

*A bound for the lower parts.* Let $\delta \in S$. The set $A_\delta \cap \delta$ has at most $\mu < \operatorname{cf} \delta$ elements. So it is not cofinal in $\delta$, and it has an upper bound $f(\delta) < \delta$. By @thm:club-fodor there is a stationary set $S' \subseteq S$ on which $f$ has a constant value. So for some infinite $\gamma < \theta$ we have $A_\delta \cap \delta \subseteq \gamma$ for all $\delta \in S'$.

*The root.* A nonempty subset of $\gamma$ with at most $\mu$ elements is the range of a function from $\mu$ to $\gamma$. So $\gamma$ has at most $|\gamma|^\mu + 1$ subsets of this size. This number is less than $\theta$ by the condition on $\theta$. The stationary set $S'$ has size $\theta$. Since $\theta$ is regular, there are a set $R \subseteq \gamma$ and a set $S'' \subseteq S'$ of size $\theta$ with $A_\delta \cap \delta = R$ for all $\delta \in S''$.

*The upper parts.* Each $A_\delta$ has fewer than $\theta$ elements, so it is bounded in $\theta$. We choose $\delta_\xi \in S''$ by recursion on $\xi < \theta$: let $\delta_\xi$ be the least element of $S''$ that is larger than all $\delta_\eta$ and larger than all elements of $A_{\delta_\eta}$, for all $\eta < \xi$. It exists, since a union of fewer than $\theta$ bounded subsets of $\theta$ is bounded. Let $J = \{\delta_\xi : \xi < \theta\}$. For $\eta < \xi$ we have $A_{\delta_\eta} \subseteq \delta_\xi$. Therefore
$$ A_{\delta_\eta} \cap A_{\delta_\xi} = A_{\delta_\eta} \cap (A_{\delta_\xi} \cap \delta_\xi) = A_{\delta_\eta} \cap R = R . $$
So $(A_\delta)_{\delta \in J}$ is a Δ-system with the root $R$.
:::

The condition $|\alpha|^{<\kappa} < \theta$ is used at one place only, in the count of the possible roots. The regularity of $\theta$ is used everywhere. The cardinal $\kappa$ can be singular.

::: example ex:pcar-theta (Which θ is large enough?)
Let the sets $A_i$ be countable, so $\kappa = \omega_1$. The lemma needs $|\alpha|^{\aleph_0} < \theta$ for all $\alpha < \theta$. For $\theta = \omega_2$ this says $\aleph_1^{\aleph_0} < \aleph_2$, and it is true if and only if CH is true, since $\aleph_1^{\aleph_0} = 2^{\aleph_0}$. Without CH one can take $\theta = (2^{\aleph_0})^+$. In general $\theta = (\lambda^{<\kappa})^+$ is a good choice if $\kappa$ is regular and $\lambda \ge 2$, as the next proof shows.

GCH does not make each regular $\theta > \kappa$ large enough. Let $\kappa = \omega_1$ and $\theta = \omega_{\omega + 1}$. By @thm:cof-konig we have $\aleph_\omega^{\aleph_0} > \aleph_\omega$. So $\alpha = \omega_\omega$ is a counterexample to the condition.
:::

## Partial functions of size less than κ

::: corollary cor:pcar-fn (The chain condition of Fn(I, J, κ))
Let $\kappa$ be an infinite cardinal, and let $I$ and $J$ be sets with $|J| \ge 2$. Then $\operatorname{Fn}(I, J, \kappa)$ has the $(|J|^{<\kappa})^+$-cc.
:::

::: proof
Let $\lambda = |J|^{<\kappa}$ and $\theta = \lambda^+$. Then $\theta$ is regular, and $\theta > \lambda \ge \kappa$.

*Let $\kappa$ be regular.* First we show $\lambda^{<\kappa} = \lambda$. The set $H$ of all functions from an ordinal below $\kappa$ to $J$ has size $\kappa \cdot \lambda = \lambda$. Let $\mu < \kappa$ be a cardinal, and let $h: \mu \to H$. Since $\kappa$ is regular, the lengths of the functions $h(\xi)$ have a bound $\beta < \kappa$. For a fixed $\beta$, such an $h$ is given by $\mu$ functions from parts of $\beta$ to $J$. So there are at most $(|J| + 1)^{|\beta| \cdot \mu} \le \lambda$ of them (for finite $|J|$ note that $(|J| + 1)^\rho = 2^\rho$ for each infinite $\rho$). There are $\kappa$ choices of $\beta$. So $\lambda^\mu = |H|^\mu \le \kappa \cdot \lambda = \lambda$.

Each $\alpha < \theta$ has $|\alpha| \le \lambda$, so $|\alpha|^{<\kappa} \le \lambda < \theta$. We can use @thm:pcar-delta-system. Let $(p_i)_{i < \theta}$ be a family of conditions. There is a set $K \subseteq \theta$ of size $\theta$ such that the domains $\operatorname{dom}(p_i)$ with $i \in K$ form a Δ-system with a root $R$. Here $|R| < \kappa$. There are at most $|J|^{|R|} \le \lambda < \theta$ functions from $R$ to $J$. So there are $i \ne j$ in $K$ with $p_i \restriction R = p_j \restriction R$. Then $p_i \cup p_j$ is a function with fewer than $\kappa$ elements. It is a common extension of $p_i$ and $p_j$. So no antichain has size $\theta$.

*Let $\kappa$ be singular.* Let $(p_i)_{i < \theta}$ be a family of conditions. Since $\theta > \kappa$ is regular, there is an infinite cardinal $\mu < \kappa$ such that $|p_i| \le \mu$ for $\theta$ many $i$. These $p_i$ are conditions of $\operatorname{Fn}(I, J, \mu^+)$, and $\mu^+ < \kappa$ is regular. By the first case this poset has the $(|J|^\mu)^+$-cc, and $(|J|^\mu)^+ \le \theta$. So two of the $p_i$ are compatible.
:::

Three cases are used all the time.

- $\operatorname{Fn}(I, J)$ with $2 \le |J| \le \aleph_0$: here $|J|^{<\omega} = \aleph_0$, and we get the ccc again.
- $\operatorname{Fn}(I, 2, \omega_1)$: here $2^{<\omega_1} = 2^{\aleph_0}$, so the poset has the $(2^{\aleph_0})^+$-cc. Under CH this is the $\omega_2$-cc. The set $I$ can have any size.
- $\operatorname{Fn}(I, J, \kappa)$ with $|J| = \lambda \ge \kappa$: the poset has the $(\lambda^{<\kappa})^+$-cc.

This is close to the best possible bound. Let $|I| \ge \kappa$. For each $\mu < \kappa$ the functions with a fixed domain of size $\mu$ form an antichain of size $|J|^\mu$.

::: check chk:pcar-delta-system
1. What is the root of a Δ-system of pairwise disjoint sets? What does the proof do if all sets $A_\delta$ are equal?
2. Why does the proof use points $\delta$ of cofinality $\mu^+$, and not of cofinality $\omega$?
3. Assume GCH. For which $\theta$ does @cor:pcar-fn give the $\theta$-cc of $\operatorname{Fn}(\omega_7, 2, \omega_3)$?
4. The family $(A_\alpha)_{\alpha < \omega_1}$ with $A_\alpha = \alpha$ consists of countable sets. Does it have an uncountable subfamily that is a Δ-system?
:::
