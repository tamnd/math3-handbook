---
title: Inaccessible cardinals
---

The stage $V_{\omega + \omega}$ fails replacement because a set of size $\aleph_0$ has a range that climbs past the stage. A stage $V_\kappa$ is closed under replacement when the sets in it are small and $\kappa$ cannot be reached by fewer than $\kappa$ steps. The cardinals with these properties are the inaccessible cardinals.

::: definition def:cum-inaccessible (Inaccessible cardinal)
A cardinal $\kappa$ is an **inaccessible cardinal** if it is uncountable, regular (@def:cof-regular) and a strong limit (@def:cof-strong-limit): $2^\mu < \kappa$ for each cardinal $\mu < \kappa$.
:::

::: lean def:cum-inaccessible
:::

The cardinal $\aleph_0$ is regular and a strong limit, but it is countable; the definition asks for more. Under the generalized continuum hypothesis, $2^\mu = \mu^+$ for each infinite $\mu$, so every limit cardinal is a strong limit. Without it, an uncountable cardinal that is regular and a limit, but maybe not a strong limit, is called *weakly inaccessible*.

*The stages below an inaccessible are small.* Let $\kappa$ be inaccessible. We show that $|V_\alpha| < \kappa$ for each $\alpha < \kappa$, by induction on $\alpha$. For $\alpha = 0$, the stage is empty. If $|V_\alpha| = \mu < \kappa$, then $|V_{\alpha + 1}| = 2^\mu < \kappa$, since $\kappa$ is a strong limit. If $\alpha < \kappa$ is a limit, then $V_\alpha$ is a union of $|\alpha| < \kappa$ sets, each of size less than $\kappa$. The sizes have a supremum below $\kappa$ (@lem:cof-bounded), so the union has size less than $\kappa$ by @thm:crd-union-bound. Each $x \in V_\kappa$ is in some $V_\alpha$ with $\alpha < \kappa$, so $x \subseteq V_\alpha$ and $|x| < \kappa$. Finally, $V_\kappa$ is a union of $\kappa$ sets of size less than $\kappa$, and it includes $\kappa$, so $|V_\kappa| = \kappa$.

::: theorem thm:cum-inaccessible-model (Zermelo's models)
If $\kappa$ is an inaccessible cardinal, then $V_\kappa$ is a model of ZFC.
:::

::: proof
Since $\kappa$ is a limit ordinal above $\omega$, @prop:cum-zermelo-model gives all the axioms except replacement. Let $x \in V_\kappa$, and let $F$ be a function from $x$ into $V_\kappa$ that a formula defines in $V_\kappa$. The range of $F$ is a set by replacement in $V$, and we show that it is in $V_\kappa$. For each $y \in x$, let $\alpha_y = \operatorname{rank}(F(y)) < \kappa$. As we showed above, $|x| < \kappa$. A set of fewer than $\kappa$ ordinals below $\kappa$ is bounded below $\kappa$, since $\kappa$ is regular (@lem:cof-bounded). So there is $\beta < \kappa$ with $\alpha_y < \beta$ for each $y \in x$. Then the range of $F$ is a subset of $V_\beta$, and it is a member of $V_{\beta + 1} \subseteq V_\kappa$.
:::

@fig:cum-inaccessible shows the picture. Below $\kappa$, the universe is a small copy of the whole: a model of ZFC that is a set. This has a cost.

::: figure fig:cum-inaccessible {fig=f3-cum-inaccessible width=0.75}
The universe cut off at an inaccessible cardinal $\kappa$. The part $V_\kappa$, in colour, is a model of ZFC. Each stage $V_\alpha$ with $\alpha < \kappa$ has fewer than $\kappa$ members, so no set of $V_\kappa$ reaches the level $\kappa$.
:::

*ZFC does not prove that inaccessible cardinals exist, if ZFC is consistent.* Suppose that ZFC proves that an inaccessible $\kappa$ exists. Then ZFC proves that the set $V_\kappa$ is a model of ZFC, by @thm:cum-inaccessible-model. A theory with a model is consistent, and ZFC proves this fact too. So ZFC proves its own consistency. By Gödel's second incompleteness theorem (@thm:inc-second), ZFC is then inconsistent. So a consistent ZFC does not prove that inaccessible cardinals exist.

The statement that no inaccessible cardinal exists is also consistent with ZFC, if ZFC is. If a model of ZFC has no inaccessible cardinal, we are done. Otherwise let $\kappa$ be its least inaccessible cardinal. Then $V_\kappa$ contains all the subsets of its members, so it computes power sets and cofinalities below $\kappa$ correctly. So $V_\kappa$ is a model of ZFC in which no cardinal is inaccessible. The statement "an inaccessible cardinal exists" is the first of the axioms of *large cardinals*, which F9 meets again among the models of ZFC.

::: check chk:cum-inaccessible
1. Why is $\aleph_\omega$ not inaccessible? Why is $\aleph_1$ not inaccessible?
2. If $\kappa$ is inaccessible, is $\mathbb{R}$ a member of $V_\kappa$? Is $V_{\omega + \omega}$?
3. Where does the proof of @thm:cum-inaccessible-model use that $\kappa$ is regular? Where does it use that $\kappa$ is a strong limit?
:::
