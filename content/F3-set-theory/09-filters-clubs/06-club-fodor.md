---
title: Fodor's lemma
---

A function on a set of ordinals that sends each point below itself presses the points down. On a stationary set, it cannot press them down to many different values. This is Fodor's lemma, and it is the reason that stationary sets matter.

::: definition def:club-regressive (Regressive function)
Let $S \subseteq \kappa$. A function $f : S \to \kappa$ is **regressive** if $f(\alpha) < \alpha$ for each $\alpha \in S$ with $\alpha > 0$.
:::

::: lean def:club-regressive
:::

For example, on the limit ordinals below $\omega_1$, the map that sends $\omega \cdot \beta + \omega$ to $\beta$ and each other limit to $0$ is regressive. On $\omega$, the map $n \mapsto n - 1$ on the positive numbers is regressive and injective. The next theorem says that on a stationary subset of a regular uncountable cardinal, no regressive function is injective, and much more.

::: theorem thm:club-fodor (Fodor's lemma)
Let $\kappa$ be a regular uncountable cardinal, let $S \subseteq \kappa$ be stationary, and let $f : S \to \kappa$ be regressive. Then there is $\gamma < \kappa$ such that the set $\{\alpha \in S : f(\alpha) = \gamma\}$ is stationary.
:::

We call this theorem **Fodor's lemma**, or the *pressing-down lemma*.

::: proof
Suppose not. Then for each $\gamma < \kappa$ the set $A_\gamma = \{\alpha \in S : f(\alpha) = \gamma\}$ is not stationary, and there is a club $C_\gamma$ with $C_\gamma \cap A_\gamma = \emptyset$. With the axiom of choice, we fix such a club for each $\gamma$. Let $C = \Delta_{\gamma < \kappa} C_\gamma$. It is a club by @prop:club-diagonal, and so is $C \setminus \{0\}$. As $S$ is stationary, there is $\alpha \in S \cap C$ with $\alpha > 0$. Let $\gamma = f(\alpha)$. Then $\gamma < \alpha$, since $f$ is regressive, and so $\alpha \in C_\gamma$, by the definition of $C$. But $\alpha \in A_\gamma$, and $C_\gamma \cap A_\gamma = \emptyset$. This is a contradiction.
:::

::: lean thm:club-fodor
:::

The proof is short because the diagonal intersection does the work. @fig:club-opening at the start of the chapter shows the statement. The theorem fails for $\kappa = \omega$, as the map $n \mapsto n - 1$ shows. There the proof breaks at @prop:club-diagonal, which needs $\operatorname{cf} \kappa > \omega$.

*Consequences on* $\omega_1$. A stationary set is unbounded (@exr:club-stationary-unbounded), and an unbounded subset of $\omega_1$ is uncountable. So Fodor's lemma gives these statements.

1. If $f$ is a regressive function on the nonzero countable limit ordinals, then $f$ takes some value $\gamma$ on an uncountable set.
2. No regressive function on a stationary subset of $\omega_1$ is injective.
3. Let $S \subseteq \omega_1$ be stationary, and let $S = \bigcup_{\gamma < \omega_1} S_\gamma$ with each $S_\gamma \subseteq \{\alpha : \alpha > \gamma\}$. Then some $S_\gamma$ is stationary. For $\alpha \in S$, let $f(\alpha)$ be the least $\gamma$ with $\alpha \in S_\gamma$, and apply the theorem to $f$.

For example, choose for each countable limit $\alpha > 0$ an ordinal $f(\alpha) < \alpha$. However you choose, uncountably many $\alpha$ receive the same $f(\alpha)$. Compare this with the countable case: each $n > 0$ can receive its own $n - 1$.

The converse holds too. If $S$ is not stationary, there is a regressive function on $S$ that is constant on no stationary set (@exr:club-fodor). So Fodor's lemma characterizes the stationary sets. For more on stationary sets, see Jech's book [@jech2003] and Kunen's [@kunen2011].

::: check chk:club-fodor
1. Is the map $\alpha \mapsto 0$ regressive on the nonzero countable ordinals? Which value has a stationary set of arguments?
2. Let $f$ be the regressive function of the example above. Find $f(\omega \cdot 5)$, $f(\omega^2 + \omega)$ and $f(\omega^2)$.
3. Which step of the proof of @thm:club-fodor uses that $S$ is stationary, and which uses that $f$ is regressive?
:::
