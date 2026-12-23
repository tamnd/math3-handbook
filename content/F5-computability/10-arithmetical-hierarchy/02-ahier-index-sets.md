---
title: Index sets in the hierarchy
---

Chapter 8 showed that $\mathrm{Tot}$, $\overline{\mathrm{Tot}}$ and $\mathrm{Fin} = \{ e : W_e \text{ is finite} \}$ are not c.e. (@prop:cenum-tot). This section finds their levels.

::: definition def:ahier-complete (Complete set)
Let $\Gamma$ be $\Sigma_n$ or $\Pi_n$. A set $A$ in $\Gamma$ is **$\Gamma$-complete** if $B \le_m A$ for every $B$ in $\Gamma$.
:::

::: lean def:ahier-complete
:::

By @exr:rice-k-complete, $K$ is $\Sigma_1$-complete, so $\overline{K}$ is $\Pi_1$-complete. With $\mathrm{Cof} = \{ e : W_e \text{ is cofinite} \}$,
$$ \begin{aligned} e \in \mathrm{Tot} &\iff \forall x \, \exists s \, T(e, x, s), \\ e \in \mathrm{Fin} &\iff \exists n \, \forall x \, \forall s \, (x < n \vee \neg T(e, x, s)), \\ e \in \mathrm{Cof} &\iff \exists n \, \forall x \, \exists s \, (x < n \vee T(e, x, s)). \end{aligned} $$
So $\mathrm{Tot}$ is $\Pi_2$, $\mathrm{Fin}$ is $\Sigma_2$ after contraction, and $\mathrm{Cof}$ is $\Sigma_3$.

::: theorem thm:ahier-tot (Totality is $\Pi_2$-complete) {lean="none: the proof is long and is left to a later pass"}
$\mathrm{Tot}$ is $\Pi_2$-complete. So $\overline{\mathrm{Tot}}$ is $\Sigma_2$-complete.
:::

::: proof
Let $A$ be $\Pi_2$, with $x \in A \iff \forall y \, \exists z \, R(x, y, z)$ and $R$ decidable. The partial function $\psi(x, y) = \mu z \, R(x, y, z)$ is computable. By the s-m-n theorem (@thm:halt-smn) there is a total computable $f$ with $\varphi_{f(x)}(y) \simeq \psi(x, y)$. Then $\varphi_{f(x)}$ is total exactly when $x \in A$, so $A \le_m \mathrm{Tot}$ via $f$.
:::

@fig:ahier-tot runs the proof on $R(x, y, z) \iff x \cdot z = y$.

::: figure fig:ahier-tot {fig=f5-ahier-tot width=1.0}
Row $x$ shows $\varphi_{f(x)}(y)$, the least $z$ with $x \cdot z = y$, for $y = 0, \dots, 7$. For $x = 1$ every search ends. For $x = 0$ and $x = 2$ the search at $y = 1$ never ends.
:::

::: proposition prop:ahier-fin (Finiteness is $\Sigma_2$-complete) {lean="none: the proof is long and is left to a later pass"}
$\mathrm{Fin}$ is $\Sigma_2$-complete, and $\overline{\mathrm{Fin}}$ is $\Pi_2$-complete.
:::

::: proof
Let $A$ be $\Sigma_2$, with $x \in A \iff \exists y \, \forall z \, R(x, y, z)$ and $R$ decidable. By the s-m-n theorem there is a total computable $g$ such that $P_{g(x)}$ on input $n$ searches, for $y = 0, 1, \dots, n$ in turn, for a $z$ with $\neg R(x, y, z)$, and halts when all searches have ended. So $n \in W_{g(x)}$ exactly when $\forall y \le n \, \exists z \, \neg R(x, y, z)$.

If $x \in A$, take $y_0$ with $\forall z \, R(x, y_0, z)$. For $n \ge y_0$ the search for $y_0$ never ends, so $W_{g(x)} \subseteq \{ 0, \dots, y_0 - 1 \}$ is finite. If $x \notin A$, every $y$ has a $z$ with $\neg R(x, y, z)$, so $W_{g(x)} = \mathbb{N}$. Hence $x \in A \iff g(x) \in \mathrm{Fin}$.
:::

::: proposition prop:ahier-cof (Cofiniteness) {lean="none: the proof is long and is left to a later pass"}
$\mathrm{Cof}$ is $\Sigma_3$-complete.
:::

The form above puts $\mathrm{Cof}$ in $\Sigma_3$. The proof that every $\Sigma_3$ set reduces to it builds $W_{g(x)}$ in stages; see [@soare2016]. That $\mathrm{Tot}$ is not $\Sigma_2$ needs the hierarchy to be proper (@sec:ahier-post).

::: check chk:ahier-index-sets
1. Write $E = \{ e : W_e = \emptyset \}$ with quantifiers. What is its level?
2. In the proof of @prop:ahier-fin, what is $W_{g(x)}$ when $R(x, y, z)$ is false for all $y$ and $z$?
3. Why does the proof of @thm:ahier-tot not show that $\mathrm{Tot}$ is $\Sigma_2$-complete as well?
:::
