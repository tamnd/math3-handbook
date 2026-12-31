---
title: "Congruence modular varieties"
---

Permuting congruences give modular congruence lattices (@cor:mlc-cp-modular). Modularity by itself holds in more varieties, and it too has a Mal'cev condition.

::: definition def:mlc-modular-variety (Congruence modular variety) {lean="none: Mathlib has IsModularLattice at commit fc4f59e577f, but no congruence lattice of an algebra; the tie waits for Math3/A14/Ch08Malcev.lean"}
A variety $\mathcal{V}$ is a **congruence modular variety** when $\operatorname{Con} A$ is a modular lattice (@def:mdi-modular) for each $A \in \mathcal{V}$.
:::

Each congruence permutable variety is congruence modular, by @cor:mlc-cp-modular. So the varieties of groups, rings, modules, quasigroups and Boolean algebras are congruence modular. The variety of lattices is congruence modular too. Indeed, Chapter 9 shows that the congruence lattice of each lattice is distributive. But this variety is not congruence permutable (@ex:mlc-chain-three).

The Mal'cev condition for modularity is due to Day. It uses terms in the four variables $x$, $y$, $z$ and $u$.

::: theorem thm:mlc-day (Day's theorem) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Let $\mathcal{V}$ be a variety. For $n \geq 1$, call terms $m_0, \dots, m_n \in T(\{x, y, z, u\})$ **Day terms** for $\mathcal{V}$ when $\mathcal{V}$ satisfies these identities:

$$ \begin{aligned} m_0(x, y, z, u) &\approx x, \qquad m_n(x, y, z, u) \approx u, \qquad m_i(x, y, y, x) \approx x \quad (0 \leq i \leq n), \\ m_i(x, y, y, u) &\approx m_{i+1}(x, y, y, u) \quad (i < n \text{ odd}), \\ m_i(x, x, u, u) &\approx m_{i+1}(x, x, u, u) \quad (i < n \text{ even}). \end{aligned} $$ {#eq:mlc-day}

1. If $\mathcal{V}$ is congruence modular, then $\mathcal{V}$ has Day terms for some $n \geq 1$.
2. If $\mathcal{V}$ has Day terms for some $n \geq 1$, then $\mathcal{V}$ is congruence modular.
:::

Day proved the theorem in 1969 [@day1969, Theorem 1, p. 168], and Freese and McKenzie give a proof [@freesemckenzie1987, Theorem 2.2, p. 16]. This book states it without proof, and no later proof here uses it. Day terms for $n$ give Day terms for $n + 1$ when we add $m_{n+1} = u$. So the identities @eq:mlc-day form a Mal'cev condition in the sense of @def:mlc-condition.

Gumm found another Mal'cev condition for modularity. His terms join a chain of Mal'cev-like terms to a chain of terms of the kind that Chapter 9 uses for distributivity [@lipparini2024, p. 8; @gumm1983]. This book did not open Gumm's memoir.

Gumm also made much use of the next lemma [@freesemckenzie1987, Lemma 2.4, p. 16, and p. 18].

::: proposition prop:mlc-shifting (Shifting lemma) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Let $A$ be an algebra with $\operatorname{Con} A$ modular, and let $\theta, \varphi, \psi \in \operatorname{Con} A$ with $\theta \wedge \varphi \leq \psi$. Let $a, b, c, d \in A$ with $a \mathrel{\theta} b$, $c \mathrel{\theta} d$, $a \mathrel{\varphi} c$, $b \mathrel{\varphi} d$ and $b \mathrel{\psi} d$. Then $a \mathrel{\psi} c$.
:::

::: proof
We have $a \mathrel{\theta} b$, then $b \mathrel{(\varphi \wedge \psi)} d$, then $d \mathrel{\theta} c$. So $(a, c) \in \theta \vee (\varphi \wedge \psi)$. Also $(a, c) \in \varphi$. Since $\varphi \wedge \psi \leq \varphi$, the modular law gives
$$
\varphi \wedge \bigl( \theta \vee (\varphi \wedge \psi) \bigr) = (\theta \wedge \varphi) \vee (\varphi \wedge \psi).
$$
Both terms of the right side lie below $\psi$, so $(a, c) \in \psi$.
:::

@fig:mlc-shifting draws the lemma. The $\psi$-link moves from the right side of the square to the left side.

::: figure fig:mlc-shifting {fig=a14-mlc-shifting width=0.5}
The shifting lemma. The horizontal sides are $\theta$-links and the vertical sides are $\varphi$-links. The right side is also a $\psi$-link, and modularity shifts it to the dashed left side.
:::

::: check chk:mlc-modular

1. Which varieties have Day terms with $n = 1$?
2. Prove the shifting lemma without modularity in the case $b = d$.
:::
