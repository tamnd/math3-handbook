---
title: "Congruence modular varieties"
---

Permuting congruences give modular congruence lattices (@cor:mlc-cp-modular). Modularity by itself holds in more varieties, and it too has a Mal'cev condition.

::: definition def:mlc-modular-variety (Congruence modular variety) {lean="none: Mathlib has IsModularLattice at commit fc4f59e577f, but no congruence lattice of a general algebra in the sense of Chapter 6; the tie waits for Math3/A14/Ch08Malcev.lean"}
A variety $\mathcal{V}$ is a **congruence modular variety** when $\operatorname{Con} A$ is a modular lattice (@def:mdi-modular) for each $A \in \mathcal{V}$.
:::

Each congruence permutable variety is congruence modular, by @cor:mlc-cp-modular. So the varieties of groups, rings, modules, quasigroups and Boolean algebras are congruence modular. The variety of lattices is congruence modular too. Indeed, Chapter 9 shows that the congruence lattice of each lattice is distributive. But this variety is not congruence permutable (@ex:mlc-chain-three).

Gumm found and named the next lemma, and it is central to his geometric approach [@freesemckenzie1987, Lemma 2.4, p. 16, and p. 18].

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

The Mal'cev condition for modularity is due to Day. It uses terms in the four variables $x$, $y$, $z$ and $u$. For $m \in T(\{x, y, z, u\})$ and terms $r_1, \dots, r_4$, we define $m(r_1, \dots, r_4)$ as in @sec:mlc-malcev, with four variables in place of three.

::: definition def:mlc-day-terms (Day terms) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Let $\mathcal{V}$ be a variety and $n \geq 1$. Terms $m_0, \dots, m_n \in T(\{x, y, z, u\})$ are **Day terms** for $\mathcal{V}$ when $\mathcal{V}$ satisfies these identities:

$$ \begin{aligned} m_0(x, y, z, u) &\approx x, \qquad m_n(x, y, z, u) \approx u, \qquad m_i(x, y, y, x) \approx x \quad (0 \leq i \leq n), \\ m_i(x, y, y, u) &\approx m_{i+1}(x, y, y, u) \quad (i < n \text{ odd}), \\ m_i(x, x, u, u) &\approx m_{i+1}(x, x, u, u) \quad (i < n \text{ even}). \end{aligned} $$ {#eq:mlc-day}
:::

Day terms for $n$ give Day terms for $n + 1$ when we add $m_{n+1} = u$. The new identity $m_{n+1}(x, y, y, x) \approx x$ holds, since $m_{n+1}$ takes the value of its fourth variable. Both sides of the new identity that links $m_n$ and $m_{n+1}$ reduce to $u$, by $m_n \approx u$. So the identities @eq:mlc-day form a Mal'cev condition in the sense of @def:mlc-condition.

Day terms give the shifting lemma in a stronger form. In it, a subuniverse of $A^2$ takes the place of $\theta$, and $\operatorname{Con} A$ need not be modular at the start.

::: lemma lem:mlc-day-shift (Shifting with Day terms) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Let $\mathcal{V}$ be a variety with Day terms $m_0, \dots, m_n$, and let $A \in \mathcal{V}$. Let $R$ be a subuniverse of $A^2$ that contains $(a, a)$ for each $a \in A$. Let $\varphi, \psi \in \operatorname{Con} A$ with $R \cap \varphi \subseteq \psi$. Let $a, b, c, d \in A$ with $a \mathrel{R} b$, $c \mathrel{R} d$, $a \mathrel{\varphi} c$, $b \mathrel{\varphi} d$ and $b \mathrel{\psi} d$. Then $a \mathrel{\psi} c$.
:::

::: proof
Write $m_i$ for $m_i^A$. For $0 \leq i \leq n$ put $a_i = m_i(a, a, c, c)$ and $b_i = m_i(a, b, d, c)$. The pairs $(a, a)$, $(a, b)$, $(c, d)$ and $(c, c)$ lie in $R$. By @prop:hsp-term-preserved (3) and (4), $R$ is closed under the term operations of $A^2$, and these act coordinate by coordinate. So
$$ (a_i, b_i) = m_i^{A^2}\bigl( (a, a), (a, b), (c, d), (c, c) \bigr) \in R . $$
The identity $m_i(x, y, y, x) \approx x$ gives $m_i(a, a, a, a) = a$ and $m_i(a, b, b, a) = a$. With $c \mathrel{\varphi} a$ and $d \mathrel{\varphi} b$, @prop:hsp-term-preserved (2) gives
$$ a_i = m_i(a, a, c, c) \mathrel{\varphi} m_i(a, a, a, a) = a = m_i(a, b, b, a) \mathrel{\varphi} m_i(a, b, d, c) = b_i . $$
So $(a_i, b_i) \in R \cap \varphi \subseteq \psi$ for each $i$.

Now let $i < n$. For even $i$, the last line of @eq:mlc-day gives $a_i = m_i(a, a, c, c) = m_{i+1}(a, a, c, c) = a_{i+1}$. For odd $i$, we use $d \mathrel{\psi} b$ and the second line of @eq:mlc-day:
$$ b_i = m_i(a, b, d, c) \mathrel{\psi} m_i(a, b, b, c) = m_{i+1}(a, b, b, c) \mathrel{\psi} m_{i+1}(a, b, d, c) = b_{i+1} . $$
With $a_i \mathrel{\psi} b_i$ and $a_{i+1} \mathrel{\psi} b_{i+1}$, this gives $a_i \mathrel{\psi} a_{i+1}$. So $a_i \mathrel{\psi} a_{i+1}$ for each $i < n$. Since $m_0 = x$ and $m_n = u$, we get $a = a_0 \mathrel{\psi} a_n = c$.
:::

When $R$ is a congruence, the lemma gives the conclusion of @prop:mlc-shifting, with $R$ in place of $\theta$.

::: theorem thm:mlc-day (Day's theorem) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Let $\mathcal{V}$ be a variety.

1. If $\mathcal{V}$ is congruence modular, then $\mathcal{V}$ has Day terms for some $n \geq 1$.
2. If $\mathcal{V}$ has Day terms for some $n \geq 1$, then $\mathcal{V}$ is congruence modular.
:::

::: proof
(1) Let $W = \{x, y, z, u\}$ and $F = F_{\mathcal{V}}(W)$. In $\operatorname{Con} F$, let $\alpha = \operatorname{Cg}^F(\bar{y}, \bar{z})$, $\beta = \operatorname{Cg}^F(\{ (\bar{x}, \bar{y}), (\bar{z}, \bar{u}) \})$ and $\gamma = \operatorname{Cg}^F(\{ (\bar{x}, \bar{u}), (\bar{y}, \bar{z}) \})$. Put $\psi = \alpha \vee (\beta \cap \gamma)$.

The four elements $\bar{x}, \bar{y}, \bar{u}, \bar{z}$ satisfy $\bar{x} \mathrel{\beta} \bar{y}$, $\bar{u} \mathrel{\beta} \bar{z}$, $\bar{x} \mathrel{\gamma} \bar{u}$ and $\bar{y} \mathrel{\gamma} \bar{z}$. Also $\beta \cap \gamma \leq \psi$, and $\bar{y} \mathrel{\psi} \bar{z}$ since $\alpha \leq \psi$. The algebra $F$ lies in $\mathcal{V}$ by @thm:hsp-free-universal (1), so $\operatorname{Con} F$ is modular. So @prop:mlc-shifting applies, with $\beta$ and $\gamma$ in place of $\theta$ and $\varphi$. It gives $\bar{x} \mathrel{\psi} \bar{u}$.

Joins in $\operatorname{Con} F$ are joins in $\operatorname{Eq}(F)$, by @thm:alc-con-algebraic (1). So by @sec:mlc-n-permutable, $\psi = (\beta \cap \gamma) \vee \alpha$ is the union of the relations $(\beta \cap \gamma) \circ_k \alpha$ for $k \geq 1$. Each element of $F$ is the class of a term. So for some $n \geq 1$ there are terms $m_0 = x, m_1, \dots, m_{n-1}, m_n = u$ in $T(W)$ with
$$ \bar{m}_i \mathrel{(\beta \cap \gamma)} \bar{m}_{i+1} \text{ for even } i , \qquad \bar{m}_i \mathrel{\alpha} \bar{m}_{i+1} \text{ for odd } i , \qquad 0 \leq i < n . $$
We read the identities of @eq:mlc-day off this path with @lem:mlc-substitution. A homomorphism $\tau \colon T(W) \to T(X_\omega)$ that sends $x, y, z, u$ to $r_1, \dots, r_4$ sends $m_i$ to $m_i(r_1, \dots, r_4)$.

First, $\alpha \subseteq \gamma$ and $\beta \cap \gamma \subseteq \gamma$. So each $\bar{m}_i$ lies in the $\gamma$-class of $\bar{m}_0 = \bar{x}$. Let $\tau_1$ send $x, y, z, u$ to $x, y, y, x$. It identifies $x$ with $u$ and $y$ with $z$, so it identifies the two generating pairs of $\gamma$. The lemma gives $\mathcal{V} \models x \approx m_i(x, y, y, x)$ for each $i$.

Second, let $i < n$ be even. Then $(\bar{m}_i, \bar{m}_{i+1}) \in \beta$. Let $\tau_2$ send $x, y, z, u$ to $x, x, u, u$. It identifies the two generating pairs of $\beta$, so $\mathcal{V} \models m_i(x, x, u, u) \approx m_{i+1}(x, x, u, u)$.

Third, let $i < n$ be odd. Then $(\bar{m}_i, \bar{m}_{i+1}) \in \alpha$. Let $\tau_3$ send $x, y, z, u$ to $x, y, y, u$. It identifies $y$ and $z$, so $\mathcal{V} \models m_i(x, y, y, u) \approx m_{i+1}(x, y, y, u)$. With $m_0 = x$ and $m_n = u$, the terms $m_0, \dots, m_n$ are Day terms for $\mathcal{V}$.

(2) Let $A \in \mathcal{V}$, and let $\alpha, \beta, \gamma \in \operatorname{Con} A$ with $\alpha \leq \gamma$. Put $\psi = \alpha \vee (\beta \cap \gamma)$. By @eq:mdi-modular-inequality and @def:mdi-modular, we must show $\gamma \cap (\alpha \vee \beta) \subseteq \psi$.

Let $R_0 = \beta$ and $R_{k+1} = R_k \circ \alpha \circ \beta$ for $k \geq 0$. So $R_k = \beta \circ_{2k+1} \alpha$. Also $\beta \circ_j \alpha \subseteq \beta \circ_{j+1} \alpha$ for each $j$: repeat the last point of a path. So by @sec:mlc-n-permutable, $\alpha \vee \beta$ is the union of the relations $R_k$. Each $R_k$ contains $\beta$ and all pairs $(a, a)$, since $\alpha$ and $\beta$ are reflexive.

Each $R_k$ is a subuniverse of $A^2$. Indeed, let $\rho$ and $\rho'$ be subuniverses of $A^2$, and let $f$ be a basic operation of arity $l$. If $a_j \mathrel{\rho} c_j \mathrel{\rho'} b_j$ for $1 \leq j \leq l$, then $f(a_1, \dots, a_l) \mathrel{\rho} f(c_1, \dots, c_l) \mathrel{\rho'} f(b_1, \dots, b_l)$. So $\rho \circ \rho'$ is a subuniverse of $A^2$, and induction on $k$ gives the claim.

We show $\gamma \cap R_k \subseteq \psi$ by induction on $k$. For $k = 0$, $\gamma \cap \beta \subseteq \psi$. Let $\gamma \cap R_k \subseteq \psi$, and let $(a, b) \in \gamma \cap R_{k+1}$. Then $a \mathrel{R_k} a' \mathrel{\alpha} b' \mathrel{\beta} b$ for some $a', b' \in A$. We apply @lem:mlc-day-shift with $R = R_k$, $\varphi = \gamma$, and the four elements $a, a', b, b'$. Its hypotheses hold:

- $a \mathrel{R_k} a'$, and $b \mathrel{R_k} b'$, since $b \mathrel{\beta} b'$ and $\beta \subseteq R_k$;
- $a \mathrel{\gamma} b$, and $a' \mathrel{\gamma} b'$, since $\alpha \leq \gamma$;
- $a' \mathrel{\psi} b'$, since $\alpha \leq \psi$.

The lemma gives $a \mathrel{\psi} b$. So $\gamma \cap R_{k+1} \subseteq \psi$. Hence $\gamma \cap (\alpha \vee \beta) \subseteq \psi$, and $\operatorname{Con} A$ is modular.
:::

Day proved the theorem in 1969 [@day1969, Theorem 1, p. 168]. Our proof follows Freese and McKenzie [@freesemckenzie1987, Theorem 2.2, pp. 16-18]. Part (1) uses modularity only through the shifting lemma in $F$. So three properties of a variety are equivalent: congruence modularity, the shifting lemma in each member, and the existence of Day terms. Freese and McKenzie report that Gumm proved the equivalence of the first two [@freesemckenzie1987, p. 18].

::: example ex:mlc-day-malcev (Day terms from a Mal'cev term)
Let $p$ be a Mal'cev term for $\mathcal{V}$. Put $n = 2$, $m_0 = x$, $m_1 = p(u, z, y)$ and $m_2 = u$. Then
$$ m_1(x, y, y, x) = p(x, y, y) \approx x , \qquad m_1(x, x, u, u) = p(u, u, x) \approx x , $$
and
$$ m_1(x, y, y, u) = p(u, y, y) \approx u . $$
The second identity is the case $i = 0$ of @eq:mlc-day, and the third is the case $i = 1$. The identities for $m_0$ and $m_2$ are immediate. So $m_0, m_1, m_2$ are Day terms. With @thm:mlc-day (2), this gives a second proof that congruence permutable varieties are congruence modular.
:::

Gumm found another Mal'cev condition for modularity. His terms join a chain of Mal'cev-like terms to a chain of terms of the kind that Chapter 9 uses for distributivity [@lipparini2024, p. 8; @gumm1983].

::: check chk:mlc-modular

1. Which varieties have Day terms with $n = 1$?
2. Prove the shifting lemma without modularity in the case $b = d$.
:::
