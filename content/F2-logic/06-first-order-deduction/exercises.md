---
title: Exercises
---

::: exercise exr:fnd-derive-basic {level=1}
Give a derivation of each claim, and check the condition of each step of ${\forall}\mathrm{I}$ and ${\exists}\mathrm{E}$.

1. $\forall x \, (P(x) \wedge Q(x)) \vdash \forall x \, P(x) \wedge \forall x \, Q(x)$
2. $\forall x \, P(x) \wedge \forall x \, Q(x) \vdash \forall x \, (P(x) \wedge Q(x))$
3. $\exists x \, P(x) \vee \exists x \, Q(x) \vdash \exists x \, (P(x) \vee Q(x))$
4. $\forall x \, (P(x) \to Q(c)) \vdash \exists x \, P(x) \to Q(c)$
:::

::: exercise exr:fnd-find-fault {level=1}
Each tree below breaks a condition. Find the step and the condition, and give a structure and an assignment that satisfy the open assumptions and not the conclusion.

1. From $\forall x \, \exists y \, R(x, y)$, the rule ${\forall}\mathrm{E}$ with the term $y$ gives $\exists y \, R(y, y)$.
2. From the assumption $[x = c]^1$, the rule ${\forall}\mathrm{I}$ gives $\forall x \, (x = c)$, then ${\to}\mathrm{I}^1$ gives $x = c \to \forall x \, (x = c)$, and ${\forall}\mathrm{I}$ gives $\forall x \, (x = c \to \forall x \, (x = c))$.
3. From $\forall x \, (P(x) \vee Q(x))$, the rule ${\forall}\mathrm{E}$ gives $P(x) \vee Q(x)$. In the case $[P(x)]^1$, ${\forall}\mathrm{I}$ and ${\vee}\mathrm{I}$ give $\forall x \, P(x) \vee \forall x \, Q(x)$, the case $[Q(x)]^2$ is the same, and ${\vee}\mathrm{E}^{1,2}$ concludes $\forall x \, P(x) \vee \forall x \, Q(x)$.
:::

::: exercise exr:fnd-exists-forall {level=1}
Derive $\vdash \exists x \, (x = x)$ and $\forall x \, \forall y \, R(x, y) \vdash \exists x \, \exists y \, R(y, x)$. For each claim, give the step that uses the fact that a universe is not empty, and say why the claim is false for an empty universe.
:::

::: exercise exr:fnd-equality-basic {level=1}
Derive each claim, and give the formula $\varphi$ of each step of ${=}\mathrm{E}$.

1. $\forall x \, (f(x) = x) \vdash f(f(c)) = c$
2. $P(c), \forall x \, (P(x) \to x = e) \vdash c = e$
3. $\vdash \forall x \, \forall y \, (x = y \to y = x)$
:::

::: exercise exr:fnd-negation-laws {level=2}
Derive parts 2 and 4 of @prop:fnd-quantifier-negation without RAA. Then derive $\forall x \, \varphi \vdash \neg \exists x \, \neg \varphi$ without RAA, and $\neg \exists x \, \neg \varphi \vdash \forall x \, \varphi$ with RAA.
:::

::: exercise exr:fnd-exists-monotone {level=2}
Derive $\vdash \forall x \, (\varphi \to \psi) \to (\forall x \, \varphi \to \forall x \, \psi)$ and $\vdash \forall x \, (\varphi \to \psi) \to (\exists x \, \varphi \to \exists x \, \psi)$. Then give a countermodel to $(\exists x \, P(x) \to \exists x \, Q(x)) \to \forall x \, (P(x) \to Q(x))$.
:::

::: exercise exr:fnd-equality-rules {level=2}
Let $t$ and $u$ be substitutable for $x$ in $\varphi$.

1. Derive $t = u \vdash \varphi[t/x] \leftrightarrow \varphi[u/x]$.
2. Derive $\exists x \, \forall y \, (y = x) \vdash \forall x \, \forall y \, (x = y)$.
3. Derive $\forall x \, \forall y \, (f(x) = f(y) \to x = y), \ f(c) = f(e) \vdash c = e$.
:::

::: exercise exr:fnd-countermodel {level=2}
Show by a countermodel that no derivation exists.

1. $\nvdash \forall y \, \exists x \, R(x, y) \to \exists x \, \forall y \, R(x, y)$, with the natural numbers as the universe and a structure other than that of @fig:fnd-exchange.
2. $\nvdash \forall x \, (P(x) \vee Q(x)) \to \forall x \, P(x) \vee \forall x \, Q(x)$
3. $\nvdash \exists x \, P(x) \to \forall x \, P(x)$
4. $\nvdash \forall x \, \exists y \, (f(y) = x) \to \forall x \, \forall y \, (f(x) = f(y) \to x = y)$
:::

::: exercise exr:fnd-inverse-unique {level=2}
Derive $\mathrm{G1}, \mathrm{G2} \vdash \forall x \, \forall y \, \forall z \, ((y \cdot x = e \wedge x \cdot z = e) \to y = z)$, following the chain $y = y \cdot e = y \cdot (x \cdot z) = (y \cdot x) \cdot z = e \cdot z = z$. Give the formula $\varphi$ of each step of ${=}\mathrm{E}$. Which of G1, G2 and G3 does the derivation not use?
:::

::: exercise exr:fnd-prenex-derive {level=2}
Let $x$ be a variable that is not free in $\psi$. Derive the claims in both directions, and say which directions need RAA.

1. $\forall x \, \varphi \wedge \psi \vdash \forall x \, (\varphi \wedge \psi)$
2. $\exists x \, \varphi \to \psi \vdash \forall x \, (\varphi \to \psi)$
3. $\psi \to \exists x \, \varphi \vdash \exists x \, (\psi \to \varphi)$

Compare with the steps of @lem:fol-prenex-rules.
:::

::: exercise exr:fnd-compute {level=2 compute=true}
Write the derivations of part 3 of @prop:fnd-quantifier-negation, of @prop:fnd-exchange and of @prop:fnd-group-identity in the text format of @sec:fnd-checking, and check them with `CheckFO` of examples/F2/nd. Then write a function that computes the number $q$ of @prop:fnd-check for a derivation. Change one variable in each derivation so that a condition breaks, and read the message of the checker.
:::

::: exercise exr:fnd-soundness-rules {level=3}
Decide which rules keep truth, in the sense of the proof of @thm:fnd-soundness. Prove it, or give a counterexample.

1. From $\forall x \, \varphi$ infer $\forall y \, \varphi[y/x]$, for $y$ that does not occur in $\varphi$.
2. ${\exists}\mathrm{E}$ with a new variable: from $\exists x \, \varphi$ and a derivation of $\psi$ from $[\varphi[y/x]]$, infer $\psi$. Here $y$ is substitutable for $x$ in $\varphi$ and is not free in $\psi$, in $\exists x \, \varphi$ or in another open assumption of the second premise.
3. ${\exists}\mathrm{E}$ without the condition on $\psi$: $x$ is not free in another open assumption of the second premise, and may be free in $\psi$.
:::

::: exercise exr:fnd-deduction-free {level=3}
For a set $\Gamma$ of formulas, let $\Gamma^{\forall}$ be the set of the universal closures of its members, and write $\Gamma \vdash_{\mathrm{G}} \varphi$ when $\Gamma^{\forall} \vdash \varphi$. This reads each assumption as its universal closure.

1. Show that $P(x) \vdash_{\mathrm{G}} \forall x \, P(x)$ and $\nvdash_{\mathrm{G}} P(x) \to \forall x \, P(x)$. So the deduction theorem fails for $\vdash_{\mathrm{G}}$.
2. Prove that $\Gamma \cup \{\sigma\} \vdash_{\mathrm{G}} \varphi$ if and only if $\Gamma \vdash_{\mathrm{G}} \sigma \to \varphi$, for each sentence $\sigma$.
3. Prove: if $\Gamma \vdash_{\mathrm{G}} \varphi$, then each structure that satisfies each member of $\Gamma$ under all assignments satisfies $\varphi$ under all assignments.
:::

::: exercise exr:fnd-renaming {level=3}
1. Prove @prop:fnd-renaming.
2. Prove: if $\vdash \varphi \leftrightarrow \psi$, then $\vdash \forall x \, \varphi \leftrightarrow \forall x \, \psi$ and $\vdash \exists x \, \varphi \leftrightarrow \exists x \, \psi$.
3. Conclude, by induction on formulas, that renaming a bound variable inside a formula, as in @prop:fol-renaming, gives a formula $\varphi'$ with $\vdash \varphi \leftrightarrow \varphi'$.
:::

::: exercise exr:fnd-drinker-intuitionistic {level=3}
An intuitionistic first-order derivation uses no RAA. A *Kripke model* for the language $\{D\}$ has worlds $w_0 \leq w_1$, the domain $\{a\}$ at $w_0$ and $\{a, b\}$ at $w_1$, and the atomic facts $D(a)$ at $w_0$ and at $w_1$ and no others. Forcing is defined as follows. A world $w$ forces $D(d)$, written $w \Vdash D(d)$, when $D(d)$ is a fact at $w$. It forces $\varphi \to \psi$ when each $w' \geq w$ that forces $\varphi$ forces $\psi$. It forces $\forall y \, \varphi$ when each $w' \geq w$ forces $\varphi(d)$ for each $d$ in the domain of $w'$. It forces $\exists x \, \varphi$ when it forces $\varphi(d)$ for some $d$ in its own domain. Books on intuitionistic logic prove that a sentence with an intuitionistic derivation is forced at each world of each Kripke model; take this as given. Show that $w_0$ does not force the drinker formula, so that it has no intuitionistic derivation. Does $w_0$ force $\neg \neg \exists x \, (D(x) \to \forall y \, D(y))$?
:::

::: exercise exr:fnd-hilbert {level=3}
A Hilbert system for first-order logic has the formulas built with $\to$, $\bot$, $\forall$ and $=$. Its axioms are H1, H2 and H3 of @def:pnd-hilbert-system for these formulas, and four more. (Q1) is $\forall x \, \varphi \to \varphi[t/x]$ for $t$ substitutable for $x$ in $\varphi$. (Q2) is $\forall x \, (\psi \to \varphi) \to (\psi \to \forall x \, \varphi)$ for $x$ not free in $\psi$. (E1) is $x = x$, and (E2) is $x = y \to (\varphi[x/z] \to \varphi[y/z])$ for $x$ and $y$ substitutable for $z$ in $\varphi$. Its two rules are modus ponens and generalization, which infers $\forall x \, \varphi$ from $\varphi$ with no condition.

1. Derive each axiom in natural deduction.
2. Prove: if $\vdash_{\mathrm{H}} \varphi$, then $\vdash \varphi$.
3. Show that $P(x) \vdash_{\mathrm{H}} \forall x \, P(x)$ and $P(x) \nvdash \forall x \, P(x)$.
4. Prove the deduction theorem for $\vdash_{\mathrm{H}}$ in the form: if $\Gamma \cup \{\sigma\} \vdash_{\mathrm{H}} \varphi$ for a sentence $\sigma$, then $\Gamma \vdash_{\mathrm{H}} \sigma \to \varphi$.
:::

::: exercise exr:fnd-gentzen {level=4 source=gentzen1935}
In the calculus of [@gentzen1935], the free and the bound variables come from two disjoint lists, written $a, b, \dots$ and $x, y, \dots$. Take this variant of our calculus: ${\forall}\mathrm{I}$ infers $\forall x \, \varphi[x/a]$ from $\varphi$, where the eigenvariable $a$ does not occur in $\forall x \, \varphi[x/a]$ or in an open assumption of the premise, and ${\exists}\mathrm{E}$ changes in the same way.

1. Show that each step of ${\forall}\mathrm{I}$ and ${\exists}\mathrm{E}$ of the variant can be replaced by a few steps of our calculus, with @prop:fnd-renaming.
2. Show that $\Gamma \vdash \sigma$ in our calculus for sentences implies the same claim in the variant.
3. A derivation has the subformula property when each formula in it is an instance $\chi[t_1/x_1, \dots]$ of a subformula $\chi$ of the conclusion or of an open assumption. Check that the derivation of @prop:fnd-exchange has the property and that the derivation of @fig:fnd-drinker does not.
:::

::: exercise exr:fnd-vandalen {level=4 source=vandalen2013}
Compare the rules for equality with those of [@vandalen2013]. Let ${=}\mathrm{E}_{\mathrm{at}}$ be ${=}\mathrm{E}$ for atomic formulas $\varphi$ only. Prove that ${=}\mathrm{I}$ and ${=}\mathrm{E}_{\mathrm{at}}$, with the other rules of this chapter, derive each instance of ${=}\mathrm{E}$. Use induction on $\varphi$, and at a quantifier use @prop:fnd-renaming to keep $t$ and $u$ free of capture.
:::
