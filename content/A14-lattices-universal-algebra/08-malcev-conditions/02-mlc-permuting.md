---
title: Permuting congruences
---

We keep the order of Chapter 6 for the relational product. For relations $\theta$ and $\varphi$ on a set $A$, a pair $(a, c)$ lies in $\theta \circ \varphi$ when $a \mathrel{\theta} b \mathrel{\varphi} c$ for some $b \in A$: first $\theta$, then $\varphi$. Mathlib's `Relation.Comp` uses the same order. The composite $g \circ f$ of two maps, as in A3, runs the other way: there $f$ acts first. The product is associative. For equivalence relations, the inverse of $\theta \circ \varphi$ is $\varphi \circ \theta$, as Chapter 6 notes in @sec:alc-factor-congruences. @fig:mlc-product shows a pair in $\theta \circ \varphi$.

::: figure fig:mlc-product {fig=a14-mlc-product width=0.6}
A pair $(a, c)$ in $\theta \circ \varphi$: a $\theta$-step from $a$ to $b$, then a $\varphi$-step from $b$ to $c$. When $\theta$ and $\varphi$ permute, a second path joins $a$ to $c$ through some $d$, with the $\varphi$-step first.
:::

::: definition def:mlc-permutable (Congruence permutable) {lean="none: Mathlib has Relation.Comp at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Two relations $\theta$ and $\varphi$ on a set *permute* when $\theta \circ \varphi = \varphi \circ \theta$, as in @sec:alc-factor-congruences. An algebra $A$ is *congruence permutable* when each two members of $\operatorname{Con} A$ permute. A variety is a **congruence permutable variety** when each of its members is congruence permutable.
:::

A simple algebra is congruence permutable, since $\Delta_A \circ \theta = \theta = \theta \circ \Delta_A$ and $\nabla_A \circ \nabla_A = \nabla_A$. So the lattice $\mathbf{2}$ is congruence permutable. The chain $\mathbf{3}$ is not, by @ex:mlc-chain-three. So the variety of lattices is not congruence permutable: the definition asks for all members of the variety, not only for its generators.

::: proposition prop:mlc-join (Permuting and the join) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Let $\theta$ and $\varphi$ be equivalence relations on a set $A$. Then $\theta \circ \varphi = \varphi \circ \theta$ exactly when $\theta \circ \varphi = \theta \vee \varphi$ in $\operatorname{Eq}(A)$.
:::

::: proof
Suppose that $\theta$ and $\varphi$ permute, and put $\tau = \theta \circ \varphi$. Both relations are reflexive, so $\tau$ contains $\theta$ and $\varphi$, and $\tau$ is reflexive. Its inverse is $\varphi \circ \theta = \tau$, so $\tau$ is symmetric. An equivalence relation $\rho$ has $\rho \circ \rho = \rho$. So
$$ \tau \circ \tau = \theta \circ (\varphi \circ \theta) \circ \varphi = \theta \circ \theta \circ \varphi \circ \varphi = \theta \circ \varphi = \tau , $$
and $\tau$ is transitive. So $\tau$ is an equivalence relation that contains $\theta$ and $\varphi$, and $\theta \vee \varphi \subseteq \tau$. A $\theta$-step and a $\varphi$-step join the two elements of each pair in $\tau$, so $\tau \subseteq \theta \vee \varphi$.

Conversely, suppose that $\theta \circ \varphi = \theta \vee \varphi$. Then $\theta \circ \varphi$ is symmetric, so it equals its inverse $\varphi \circ \theta$.
:::

By @thm:alc-con-algebraic (1), $\operatorname{Con} A$ is a sublattice of $\operatorname{Eq}(A)$, so joins of congruences are joins in $\operatorname{Eq}(A)$. Hence $A$ is congruence permutable exactly when $\theta \vee \varphi = \theta \circ \varphi$ for all $\theta, \varphi \in \operatorname{Con} A$. In general a join needs the paths of @eq:alc-join of any length. In a congruence permutable algebra, two steps suffice.

::: theorem thm:mlc-permutable-modular (Permuting relations form a modular lattice) {lean="none: Mathlib has IsModularLattice at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Let $L$ be a sublattice of $\operatorname{Eq}(A)$ in which each two members permute. Then $L$ is modular.
:::

::: proof
Let $\alpha, \beta, \gamma \in L$ with $\alpha \subseteq \gamma$. By @eq:mdi-modular-inequality and @def:mdi-modular, we must show $(\alpha \vee \beta) \cap \gamma \subseteq \alpha \vee (\beta \cap \gamma)$. Meets and joins in $L$ are those of $\operatorname{Eq}(A)$, and meets there are intersections.

Let $(a, c) \in (\alpha \vee \beta) \cap \gamma$. By @prop:mlc-join, $\alpha \vee \beta = \alpha \circ \beta$, so $a \mathrel{\alpha} b \mathrel{\beta} c$ for some $b$. Now $b \mathrel{\alpha} a$ gives $b \mathrel{\gamma} a$, since $\alpha \subseteq \gamma$. With $a \mathrel{\gamma} c$ this gives $b \mathrel{\gamma} c$. So $b \mathrel{(\beta \cap \gamma)} c$, and
$$ (a, c) \in \alpha \circ (\beta \cap \gamma) \subseteq \alpha \vee (\beta \cap \gamma) . $$
:::

::: corollary cor:mlc-cp-modular (Congruence permutable algebras are modular) {lean="none: Mathlib has IsModularLattice at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
If $A$ is congruence permutable, then $\operatorname{Con} A$ is a modular lattice.
:::

::: proof
$\operatorname{Con} A$ is a sublattice of $\operatorname{Eq}(A)$ by @thm:alc-con-algebraic (1), and each two of its members permute. Apply @thm:mlc-permutable-modular.
:::

The converse fails. The chain $\mathbf{3}$ is a distributive lattice, since each chain is one (@exr:mdi-chain). It has two join-irreducible elements, $1$ and $2$. So by @exr:alc-con-distributive, $\operatorname{Con} \mathbf{3}$ is a Boolean lattice with the four members $\Delta$, $\theta$, $\varphi$ and $\nabla$ of @ex:mlc-chain-three. It is modular, but $\theta$ and $\varphi$ do not permute. @exr:mlc-partitions gives a second example with no operations at all.

::: check chk:mlc-permuting

1. Let $\theta \subseteq \varphi$ be equivalence relations. Compute $\theta \circ \varphi$ and $\varphi \circ \theta$.
2. In @ex:mlc-chain-three, find $\theta \vee \varphi$. Is it equal to $\theta \circ \varphi$?
:::
