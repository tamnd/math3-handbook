---
title: Soundness
---

The rules of this chapter were chosen so that they keep truth. This section proves it. The proof is the proof of @thm:psc-soundness with structures and assignments in place of truth assignments, plus one case for each new rule. The cases for ${\forall}\mathrm{I}$ and ${\exists}\mathrm{E}$ show what the eigenvariable condition is for.

::: theorem thm:fnd-soundness (Soundness for first-order logic)
For each set $\Gamma$ of formulas and each formula $\varphi$ of a first-order language: if $\Gamma \vdash \varphi$, then $\Gamma \models \varphi$.
:::

This is the **soundness theorem for first-order logic**. The relation $\models$ is that of @def:fol-consequence: each structure and each assignment that satisfy all formulas of $\Gamma$ satisfy $\varphi$. For a set $T$ of sentences and a sentence $\sigma$, the theorem says that $T \vdash \sigma$ implies that each model of $T$ is a model of $\sigma$.

::: proof
For a derivation $D$, let $\mathrm{Open}(D)$ be the set of its open assumptions. We prove the stronger claim that $\mathrm{Open}(D) \models \varphi$ for each first-order derivation $D$ with the conclusion $\varphi$, by induction on derivations (@lem:pnd-induction-derivations). Then $\Gamma \vdash \varphi$ gives a derivation with $\mathrm{Open}(D) \subseteq \Gamma$, and $\Gamma \models \varphi$ follows.

Fix a structure $\mathfrak{A}$ and an assignment $s$ that satisfy each formula of $\mathrm{Open}(D)$. An assumption $\varphi$ is satisfied, since it is open in $D$. For the rules of Chapter 3 the cases are those of the proof of @thm:psc-soundness, with "$\mathfrak{A}$ and $s$ satisfy" in place of "the value under $v$ is $1$". The new cases follow.

${\forall}\mathrm{E}$ and ${\exists}\mathrm{I}$. These rules are the two parts of @cor:fol-instance read as rules. For ${\forall}\mathrm{E}$, the induction hypothesis gives $\mathfrak{A} \models \forall x \, \varphi [s]$, and the first part gives $\mathfrak{A} \models \varphi[t/x] [s]$. The case of ${\exists}\mathrm{I}$ uses the second part in the same way.

${\forall}\mathrm{I}$. Let $D$ end with ${\forall}\mathrm{I}$ from a derivation $D'$ of $\varphi$, so that $\mathrm{Open}(D) = \mathrm{Open}(D')$. Let $a \in A$. By the eigenvariable condition, $x$ is not free in any $\gamma \in \mathrm{Open}(D')$, so $s$ and $s(x \mid a)$ agree on $\operatorname{FV}(\gamma)$, and @thm:fol-coincidence gives $\mathfrak{A} \models \gamma [s(x \mid a)]$. The induction hypothesis for $D'$ with the assignment $s(x \mid a)$ gives $\mathfrak{A} \models \varphi [s(x \mid a)]$. This holds for each $a$, so $\mathfrak{A} \models \forall x \, \varphi [s]$. @fig:fnd-soundness-step shows the step.

${\exists}\mathrm{E}$. Let $D$ end with ${\exists}\mathrm{E}$ from a derivation $D_1$ of $\exists x \, \varphi$ and a derivation $D_2$ of $\psi$ in which the step discharges $\varphi$. By the induction hypothesis for $D_1$, $\mathfrak{A} \models \exists x \, \varphi [s]$, so $\mathfrak{A} \models \varphi [s(x \mid a)]$ for some $a \in A$. Each other open assumption $\gamma$ of $D_2$ is open in $D$, and $x$ is not free in it, so @thm:fol-coincidence gives $\mathfrak{A} \models \gamma [s(x \mid a)]$. The induction hypothesis for $D_2$ with the assignment $s(x \mid a)$ gives $\mathfrak{A} \models \psi [s(x \mid a)]$. Since $x$ is not free in $\psi$, @thm:fol-coincidence gives $\mathfrak{A} \models \psi [s]$.

${=}\mathrm{I}$. $t^{\mathfrak{A}}[s] = t^{\mathfrak{A}}[s]$, so $\mathfrak{A} \models t = t \, [s]$.

${=}\mathrm{E}$. The induction hypothesis gives $\mathfrak{A} \models t = u \, [s]$ and $\mathfrak{A} \models \varphi[t/x] [s]$. Let $b = t^{\mathfrak{A}}[s]$, which is also $u^{\mathfrak{A}}[s]$. By @thm:fol-substitution, used twice,
$$ \mathfrak{A} \models \varphi[t/x] [s] \iff \mathfrak{A} \models \varphi [s(x \mid b)] \iff \mathfrak{A} \models \varphi[u/x] [s] . $$
So $\mathfrak{A} \models \varphi[u/x] [s]$.
:::

::: lean thm:fnd-soundness
:::

::: figure fig:fnd-soundness-step {fig=f2-fnd-soundness-step width=0.9}
The case of ${\forall}\mathrm{I}$ in the proof of @thm:fnd-soundness. Left: the step from $\varphi$ to $\forall x \, \varphi$ with the open assumptions $\Gamma$, and the eigenvariable condition below it. Right: the assignment $s$ satisfies $\Gamma$; since $x$ is not free in $\Gamma$, so does $s(x \mid a)$ (coincidence). The induction hypothesis gives $\varphi$ under $s(x \mid a)$ for each $a$, and the clause for $\forall$ gives $\forall x \, \varphi$ under $s$.
:::

The two cases with an eigenvariable fail without the condition, as they must, since @fig:fnd-faulty-forall and @ex:fnd-exists-faulty give false conclusions. In the case of ${\forall}\mathrm{I}$, an open assumption $\gamma$ with $x$ free may hold under $s$ and fail under $s(x \mid a)$, and then the induction hypothesis says nothing about $s(x \mid a)$. In the case of ${\exists}\mathrm{E}$, the conclusion $\psi$ holds under $s(x \mid a)$ for one witness $a$, and with $x$ free in $\psi$ this says nothing about $s$.

## Proofs that a derivation does not exist

Soundness turns a question about all derivations into a question about one structure.

::: corollary cor:fnd-countermodel (Countermodels)
If a structure $\mathfrak{A}$ and an assignment $s$ satisfy each formula of $\Gamma$ and do not satisfy $\varphi$, then $\Gamma \nvdash \varphi$. In particular, $\nvdash \bot$.
:::

::: proof
If $\Gamma \vdash \varphi$, then $\Gamma \models \varphi$ by @thm:fnd-soundness, and $\mathfrak{A}$ and $s$ would satisfy $\varphi$. For $\nvdash \bot$, take any structure and any assignment.
:::

::: lean cor:fnd-countermodel
:::

The examples of this chapter give three uses. First, $P(x) \nvdash \forall x \, P(x)$: in the structure of @fig:fnd-faulty-forall with $s(x) = 0$, the assumption holds and the conclusion fails. Second, $\exists x \, P(x) \wedge \exists x \, Q(x) \nvdash \exists x \, (P(x) \wedge Q(x))$, by the structure with $P = \{0\}$ and $Q = \{1\}$ of @sec:fnd-exists. Third, $\forall y \, \exists x \, R(x, y) \nvdash \exists x \, \forall y \, R(x, y)$, by @fig:fnd-exchange. In each case a failed search for a derivation is only a hint, and the countermodel is the proof.

The converse of @thm:fnd-soundness is Gödel's completeness theorem, the subject of Chapter 7: if $\Gamma \models \varphi$, then $\Gamma \vdash \varphi$. With it, a formula has either a derivation or a countermodel. Unlike the propositional case, no algorithm decides which, and only the derivations can be listed by a program.

::: check chk:fnd-soundness
1. Which step of the case of ${\exists}\mathrm{E}$ fails for the derivation of @ex:fnd-exists-faulty?
2. Give a structure and an assignment that show $\exists x \, P(x) \nvdash P(x)$.
3. In the case of ${=}\mathrm{E}$, why must $t$ and $u$ be substitutable for $x$ in $\varphi$?
:::
