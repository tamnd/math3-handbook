---
title: What lives where
---

Each set has a rank, so each object of mathematics, coded as a set, lives at some stage. The objects of daily mathematics live at low stages. To find them, we use two facts. A set of finite sets of rank below $n$ is a set of rank at most $n$, and a pair has a rank two above the larger of its two coordinates.

*The rank of a pair.* Let $a$ and $b$ be sets with $\rho = \max(\operatorname{rank}(a), \operatorname{rank}(b))$. The Kuratowski pair $(a, b) = \{\{a\}, \{a, b\}\}$ of @def:zrel-kuratowski-pair has rank $\rho + 2$. By @prop:cum-rank-properties, part 3, the set $\{a, b\}$ has rank $\rho + 1$, the set $\{a\}$ has rank at most $\rho + 1$, and the pair has rank $\rho + 2$.

*The natural numbers.* Each $n \in \omega$ has rank $n$, by @prop:cum-rank-properties, part 4. So $V_\omega$ contains each natural number, and $\omega \subseteq V_\omega$. The set $\omega$ has rank $\omega$, and $\omega \in V_{\omega + 1}$.

*The integers.* Section 2.7 built $\mathbb{Z}$ as a quotient of $\omega \times \omega$. A pair of natural numbers has finite rank. An integer is a class of pairs $(m, n)$ with a fixed difference $m - n$, an infinite set of pairs of unbounded finite rank. So each integer has rank $\omega$, and $\mathbb{Z}$ has rank $\omega + 1$.

*The rationals and the reals.* A pair of integers has rank $\omega + 2$, so a rational number, a class of such pairs, has rank $\omega + 3$, and $\mathbb{Q}$ has rank $\omega + 4$. A real number is a cut, a set of rationals, so it has rank $\omega + 4$, and $\mathbb{R}$ has rank $\omega + 5$. Then $\mathbb{R} \in V_{\omega + 6}$, and $\mathcal{P}(\mathbb{R})$ has rank $\omega + 6$. A function from $\mathbb{R}$ to $\mathbb{R}$ is a set of pairs of reals, so it has rank $\omega + 7$.

The exact numbers depend on the coding, and another coding gives other small numbers. @fig:cum-where places these sets in the hierarchy. Most of analysis and algebra lives below the stage $V_{\omega + \omega}$.

::: figure fig:cum-where {fig=f3-cum-where width=0.75}
Where some sets of mathematics live. The natural numbers are in $V_\omega$. The set $\omega$ first appears in $V_{\omega + 1}$, the set $\mathbb{R}$ in $V_{\omega + 6}$, and $\mathcal{P}(\mathbb{R})$ in $V_{\omega + 7}$. All of them lie below the stage $V_{\omega + \omega}$.
:::

How much of ZFC holds in a stage? A formula $\varphi$ is *true in* a class $M$, written $\varphi^M$, when it is true with each quantifier $\exists y$ and $\forall y$ read as $\exists y \in M$ and $\forall y \in M$. A class $M$ is a *model* of a list of axioms when each axiom is true in $M$. Zermelo's axioms of 1908 are the axioms of ZFC without replacement; we add foundation to them, as Zermelo did in 1930.

::: proposition prop:cum-zermelo-model (A model of Zermelo's axioms)
Let $\lambda > \omega$ be a limit ordinal. Then $V_\lambda$ is a model of all the axioms of ZFC except replacement. The stage $V_{\omega + \omega}$ is not a model of replacement.
:::

::: proof
We go through the axioms. Extensionality and foundation are true in each transitive set: two members of $V_\lambda$ with the same members in $V_\lambda$ have the same members, since $V_\lambda$ is transitive.

Separation: if $x \in V_\lambda$ and $y \subseteq x$, then $\operatorname{rank}(y) \le \operatorname{rank}(x) < \lambda$, so $y \in V_\lambda$. Pairing, union and power set: by @prop:cum-rank-properties, the sets $\{x, y\}$, $\bigcup x$ and $\mathcal{P}(x)$ have ranks at most $\max(\operatorname{rank}(x), \operatorname{rank}(y)) + 1$, $\operatorname{rank}(x)$ and $\operatorname{rank}(x) + 1$. Each is below $\lambda$, since $\lambda$ is a limit. Infinity: $\omega \in V_{\omega + 1} \subseteq V_\lambda$. Choice: a choice function on $x \in V_\lambda$ is a set of pairs of members of $x$ and members of their members. So its rank is at most $\operatorname{rank}(x) + 2$, and it is in $V_\lambda$.

For replacement, let $\lambda = \omega + \omega$. Each ordinal $\omega + n$ is in $V_{\omega + \omega}$, by @prop:cum-rank-properties, part 4. The map $n \mapsto \omega + n$ is defined by a formula whose quantifiers range over $V_{\omega + \omega}$. Its range is $\{\omega + n : n \in \omega\}$, which has rank $\omega + \omega$, so it is not in $V_{\omega + \omega}$.
:::

In ZFC, replacement proves that $\{\omega + n : n \in \omega\}$ is a set, and so that $\omega + \omega$ exists. Zermelo's axioms do not prove it. Without replacement there is no von Neumann ordinal $\omega + \omega$, and so no stage $V_{\omega + \omega}$ either.

::: check chk:cum-where
1. What is the rank of the pair $(\omega, 3)$?
2. Is $\mathbb{R} \times \mathbb{R}$ in $V_{\omega + 7}$?
3. Is $V_{\omega + 2}$ a model of the power set axiom? Which part of the proof of @prop:cum-zermelo-model fails?
:::
