---
title: Solutions
---

## Check yourself

::: answer chk:fnd-forall
1. Assume $[\forall x \, P(x)]^1$. ${\forall}\mathrm{E}$ with the term $f(c)$ gives $P(f(c))$, and ${\to}\mathrm{I}^1$ gives the claim. The term $f(c)$ has no variable, so it is substitutable.
2. Yes, a derivation from $\forall x \, R(x, x)$. ${\forall}\mathrm{E}$ uses the term $y$, and $y$ is not free in the open assumption, so ${\forall}\mathrm{I}$ on $y$ is allowed.
3. The term $y$ is not substitutable for $x$ in $\exists y \, R(x, y)$. In $\mathbb{N}$ with $R$ read as $<$, the assumption is true and $\exists y \, (y < y)$ is false.
:::

::: answer chk:fnd-exists
1. For $\exists x \, R(x, c)$: $\varphi = R(x, c)$ and $t = c$. For $\exists x \, R(x, x)$: $\varphi = R(x, x)$ and $t = c$. In both, $\varphi[c/x] = R(c, c)$.
2. Use ${\exists}\mathrm{E}$ with the assumption $[\forall y \, R(x, y)]^1$. ${\forall}\mathrm{E}$ with the term $x$ gives $R(x, x)$, and ${\exists}\mathrm{I}$ with $\varphi = R(x, x)$ and $t = x$ gives $\exists x \, R(x, x)$. In it $x$ is bound, and the minor derivation has no other open assumption.
3. No. The assumption that ${\exists}\mathrm{E}$ discharges is $\varphi$ itself, here $P(x) \wedge Q(x)$, and not $P(z) \wedge Q(z)$. To use $z$, first derive $\exists z \, (P(z) \wedge Q(z))$ by @prop:fnd-renaming.
:::

::: answer chk:fnd-equality
1. ${=}\mathrm{I}$ gives $f(f(x)) = f(f(x))$. ${=}\mathrm{E}$ with $x = y$ and the formula $f(f(x)) = f(f(z))$, with the marker $z$, gives $f(f(x)) = f(f(y))$. For the second claim, part 2 of @prop:fnd-equality-derived gives $t = v$, and part 1 gives $v = t$.
2. With the marker $z$: $R(x, z)$ gives $R(x, y)$, and $R(z, z)$ gives $R(y, y)$. The formula $R(z, x)$ gives $R(y, x)$ instead.
3. ${=}\mathrm{I}$ gives $x = x$. ${\exists}\mathrm{I}$ with $\varphi = (x = y)$ and the term $x$ for $y$ gives $\exists y \, (x = y)$, and ${\forall}\mathrm{I}$ on $x$ gives the claim, with no open assumption.
:::

::: answer chk:fnd-practice
1. ${\forall}\mathrm{E}$ with the term $x$ twice gives $R(x, x)$, and ${\forall}\mathrm{I}$ gives $\forall x \, R(x, x)$. For the second claim, ${\exists}\mathrm{E}$ with $[R(x, x)]^1$: ${\exists}\mathrm{I}$ with $\varphi = R(x, y)$ and the term $x$ for $y$ gives $\exists y \, R(x, y)$, and ${\exists}\mathrm{I}$ with the term $x$ gives $\exists x \, \exists y \, R(x, y)$.
2. $\mathrm{RAA}^1$ is above ${\forall}\mathrm{I}$ and discharges $\neg \varphi$. So $\neg \varphi$ is not open in the premise of ${\forall}\mathrm{I}$, and the only open assumption there is $\neg \exists x \, \neg \varphi$, in which $x$ is bound.
3. The new axiom gives $y \cdot e = y$ by one step of ${\forall}\mathrm{E}$, and the step ${\wedge}\mathrm{E}$ goes away. The rest is the same.
:::

::: answer chk:fnd-soundness
1. The last step: the induction hypothesis gives $P(x)$ under $s(x \mid a)$ for the witness $a$, and since $x$ is free in $P(x)$, the coincidence lemma does not carry this to $s$. With $P = \{0\}$ and $s(x) = 1$, the assumption $\exists x \, P(x)$ holds and $P(x)$ fails.
2. The universe $\{0, 1\}$, $P = \{0\}$ and $s(x) = 1$.
3. The substitution lemma needs substitutable terms. Without the condition, the example in @sec:fnd-equality gives true premises and the false conclusion $\forall y \, P(y)$.
:::

::: answer chk:fnd-theories
1. ${\exists}\mathrm{E}$ on $\exists x \, \neg P(x)$ with $[\neg P(x)]^1$: ${\forall}\mathrm{E}$ gives $P(x)$, and ${\to}\mathrm{E}$ gives $\bot$. Then ${\exists}\mathrm{E}^1$ concludes $\bot$, in which $x$ is not free.
2. It is consistent, since each structure with two elements is a model (@cor:fnd-consistent-if-model). It does not derive $\forall x \, \forall y \, (x = y)$, since that sentence is false in the same model.
3. If $T \vdash \sigma$, then ${\to}\mathrm{E}$ with $\neg \sigma$ gives $T \cup \{\neg \sigma\} \vdash \bot$. Conversely, @thm:fnd-deduction for the sentence $\neg \sigma$ gives $T \vdash \neg \sigma \to \bot$, and RAA gives $T \vdash \sigma$.
:::

::: answer chk:fnd-checking
1. `(allI {∀y ∃x R(x, y)} (exE 1 {∃x R(x, y)} (hyp 0 {∃x ∀y R(x, y)}) (exI {∃x R(x, y)} (allE {R(x, y)} (hyp 1 {∀y R(x, y)})))))`
2. At the root, before it visits a leaf: `nd: exE on x breaks the eigenvariable condition: x is free in the conclusion P(x)`.
3. For $P(x)$ and $P(y)$, the term $y$. For $R(x, x)$ and $R(c, y)$, no term: the two places of $x$ would need $c$ and $y$.
:::

## Exercises

::: solution exr:fnd-derive-basic
1. From the assumption, ${\forall}\mathrm{E}$ with the term $x$ and ${\wedge}\mathrm{E}$ give $P(x)$, and ${\forall}\mathrm{I}$ gives $\forall x \, P(x)$; the same for $Q$, and ${\wedge}\mathrm{I}$ joins them. The open assumption is a sentence.
2. ${\wedge}\mathrm{E}$ and ${\forall}\mathrm{E}$ give $P(x)$ and $Q(x)$, ${\wedge}\mathrm{I}$ gives $P(x) \wedge Q(x)$, and ${\forall}\mathrm{I}$ applies, since the assumption is a sentence.
3. ${\vee}\mathrm{E}$ on the assumption. In the first case, ${\exists}\mathrm{E}$ with $[P(x)]^2$: ${\vee}\mathrm{I}$ gives $P(x) \vee Q(x)$, and ${\exists}\mathrm{I}$ with the term $x$ gives $\exists x \, (P(x) \vee Q(x))$, in which $x$ is bound. The second case is the same.
4. Assume $[\exists x \, P(x)]^1$ and use ${\exists}\mathrm{E}$ with $[P(x)]^2$: ${\forall}\mathrm{E}$ gives $P(x) \to Q(c)$, and ${\to}\mathrm{E}$ gives $Q(c)$. The variable $x$ is not free in $Q(c)$ or in the other open assumption $\forall x \, (P(x) \to Q(c))$. Then ${\to}\mathrm{I}^1$.
:::

::: solution exr:fnd-find-fault
1. The term $y$ is not substitutable for $x$ in $\exists y \, R(x, y)$. Countermodel: $\mathbb{N}$ with $R$ read as $<$.
2. The first ${\forall}\mathrm{I}$: $x = c$ is open and $x$ is free in it. The conclusion is a sentence; it is false in $\{0, 1\}$ with $c = 0$, at $x = 0$.
3. The step ${\forall}\mathrm{I}$ in the first case: $P(x)$ is open there. Countermodel: $\{0, 1\}$ with $P = \{0\}$ and $Q = \{1\}$.
:::

::: solution exr:fnd-exists-forall
${=}\mathrm{I}$ gives $x = x$, and ${\exists}\mathrm{I}$ with the term $x$ gives $\exists x \, (x = x)$. For the second claim, ${\forall}\mathrm{E}$ with the term $z$ twice gives $R(z, z)$. ${\exists}\mathrm{I}$ with $\varphi = R(y, z)$ and the term $z$ for $y$ gives $\exists y \, R(y, z)$, and ${\exists}\mathrm{I}$ with $\varphi = \exists y \, R(y, x)$ and the term $z$ for $x$ gives the claim. Here $y$ cannot be the first term, since it is not substitutable for $x$ in $\forall y \, R(x, y)$. In both claims the step ${\exists}\mathrm{I}$ uses a variable as an element. In an empty universe, each $\exists$ sentence is false and each $\forall$ sentence is true.
:::

::: solution exr:fnd-equality-basic
1. ${\forall}\mathrm{E}$ with the terms $f(c)$ and $c$ gives $f(f(c)) = f(c)$ and $f(c) = c$. ${=}\mathrm{E}$ with $f(c) = c$ and $\varphi = (f(f(c)) = x)$ gives $f(f(c)) = c$.
2. ${\forall}\mathrm{E}$ with the term $c$ and ${\to}\mathrm{E}$ with $P(c)$ give $c = e$. No step of ${=}\mathrm{E}$ is needed.
3. Assume $[x = y]^1$; part 1 of @prop:fnd-equality-derived gives $y = x$, with $\varphi = (z = x)$. Then ${\to}\mathrm{I}^1$ and ${\forall}\mathrm{I}$ on $y$ and on $x$, with no open assumption.
:::

::: solution exr:fnd-negation-laws
Part 2: assume $[\forall x \, \varphi]^1$, and use ${\exists}\mathrm{E}$ on $\exists x \, \neg \varphi$ with $[\neg \varphi]^2$; ${\forall}\mathrm{E}$ gives $\varphi$, and ${\to}\mathrm{E}$ gives $\bot$. Then ${\to}\mathrm{I}^1$. Part 4: assume $[\exists x \, \varphi]^1$, use ${\exists}\mathrm{E}$ with $[\varphi]^2$; ${\forall}\mathrm{E}$ gives $\neg \varphi$, ${\to}\mathrm{E}$ gives $\bot$, then ${\to}\mathrm{I}^1$. In both, $\bot$ has no free variable and the other open assumption is a formula with $x$ bound. $\forall x \, \varphi \vdash \neg \exists x \, \neg \varphi$ is part 2 with the assumptions exchanged. For the last claim, RAA on $[\neg \varphi]^1$ gives $\varphi$ from $\neg \exists x \, \neg \varphi$ as in part 1 of @prop:fnd-quantifier-negation, and ${\forall}\mathrm{I}$ follows.
:::

::: solution exr:fnd-exists-monotone
Assume $[\forall x \, (\varphi \to \psi)]^1$ and $[\forall x \, \varphi]^2$; ${\forall}\mathrm{E}$ twice and ${\to}\mathrm{E}$ give $\psi$, ${\forall}\mathrm{I}$ gives $\forall x \, \psi$, since $x$ is bound in both assumptions; then ${\to}\mathrm{I}^2$ and ${\to}\mathrm{I}^1$. For the second claim, assume $[\forall x \, (\varphi \to \psi)]^1$ and $[\exists x \, \varphi]^2$, and use ${\exists}\mathrm{E}$ with $[\varphi]^3$: ${\forall}\mathrm{E}$, ${\to}\mathrm{E}$ and ${\exists}\mathrm{I}$ give $\exists x \, \psi$, and $x$ is bound in it and in the assumption 1. Countermodel: $\{0, 1\}$ with $P = \{0, 1\}$ and $Q = \{0\}$. Then $\exists x \, Q(x)$ is true, so the premise holds, and $P(1) \to Q(1)$ fails.
:::

::: solution exr:fnd-equality-rules
1. With the assumption $[\varphi[t/x]]^1$, ${=}\mathrm{E}$ gives $\varphi[u/x]$, and ${\to}\mathrm{I}^1$. For the converse, part 1 of @prop:fnd-equality-derived gives $u = t$, and ${=}\mathrm{E}$ works the same way. Then ${\wedge}\mathrm{I}$.
2. ${\exists}\mathrm{E}$ with $[\forall y \, (y = x)]^1$. ${\forall}\mathrm{E}$ with the terms $u$ and $v$ gives $u = x$ and $v = x$, and @prop:fnd-equality-derived gives $u = v$. ${\forall}\mathrm{I}$ on $v$ and $u$ is allowed, since neither is free in the assumption, and gives $\forall u \, \forall v \, (u = v)$, in which $x$ is not free. After ${\exists}\mathrm{E}^1$, renaming (@prop:fnd-renaming, twice) gives $\forall x \, \forall y \, (x = y)$. ${\forall}\mathrm{I}$ on $x$ inside ${\exists}\mathrm{E}$ would break the condition.
3. ${\forall}\mathrm{E}$ with the terms $c$ and $e$ gives $f(c) = f(e) \to c = e$, and ${\to}\mathrm{E}$.
:::

::: solution exr:fnd-countermodel
1. $\mathbb{N}$ with $R(x, y)$ read as $x > y$: each $y$ has $y + 1 > y$, and no $x$ has $x > x$.
2. $\{0, 1\}$ with $P = \{0\}$ and $Q = \{1\}$.
3. $\{0, 1\}$ with $P = \{0\}$.
4. $\mathbb{N}$ with $f(0) = 0$ and $f(n) = n - 1$ for $n \geq 1$: each $x$ is $f(x + 1)$, and $f(0) = f(1)$ with $0 \neq 1$. On a finite universe each function onto the universe is one to one, so the countermodel must be infinite.
:::

::: solution exr:fnd-inverse-unique
Assume $[y \cdot x = e \wedge x \cdot z = e]^1$. G2 and ${\forall}\mathrm{E}$ give $y \cdot e = y$ and $e \cdot z = z$, and G1 gives $(y \cdot x) \cdot z = y \cdot (x \cdot z)$. With the marker $w$, the steps of ${=}\mathrm{E}$ are: $x \cdot z = e$ in $(y \cdot x) \cdot z = y \cdot w$, which gives $(y \cdot x) \cdot z = y \cdot e$; $y \cdot x = e$ in $w \cdot z = y \cdot e$, which gives $e \cdot z = y \cdot e$; $y \cdot e = y$ in $e \cdot z = w$, which gives $e \cdot z = y$; and $e \cdot z = z$ in $w = y$, which gives $z = y$. Symmetry gives $y = z$. Then ${\to}\mathrm{I}^1$ and ${\forall}\mathrm{I}$ three times; the open assumptions G1 and G2 are sentences. G3 is not used.
:::

::: solution exr:fnd-prenex-derive
1. Left to right: ${\wedge}\mathrm{E}$, ${\forall}\mathrm{E}$, ${\wedge}\mathrm{I}$ and ${\forall}\mathrm{I}$, which is allowed because the assumption has no free $x$. Right to left: ${\forall}\mathrm{E}$ and ${\wedge}\mathrm{E}$ give $\varphi$ and $\psi$, then ${\forall}\mathrm{I}$ on $\varphi$. No RAA.
2. Left to right: assume $[\varphi]^1$, ${\exists}\mathrm{I}$ and ${\to}\mathrm{E}$ give $\psi$, ${\to}\mathrm{I}^1$, and ${\forall}\mathrm{I}$, since $x$ is not free in $\exists x \, \varphi \to \psi$. Right to left is part 4 of @exr:fnd-derive-basic in general form. No RAA.
3. Left to right needs RAA. Use excluded middle for $\psi$. If $\psi$, then $\exists x \, \varphi$, and ${\exists}\mathrm{E}$ with $[\varphi]$ gives $\psi \to \varphi$ by ${\to}\mathrm{I}$ with no discharge, then ${\exists}\mathrm{I}$. If $\neg \psi$, then $[\psi]$ gives $\bot$ and $\varphi$, so $\psi \to \varphi$ and ${\exists}\mathrm{I}$ with the term $x$, which uses the nonempty universe. Right to left: ${\exists}\mathrm{E}$ with $[\psi \to \varphi]$, then with $[\psi]$, ${\to}\mathrm{E}$ and ${\exists}\mathrm{I}$. No RAA.

These are the steps of @lem:fol-prenex-rules as derivations.
:::

::: solution exr:fnd-compute
Part 3 is `(allI {∀x ¬P(x)} (impI 1 {¬P(x)} (impE {⊥} (hyp 0 {¬∃x P(x)}) (exI {∃x P(x)} (hyp 1 {P(x)})))))`; the other two are in the test file of the package. The function $q$ is a recursion: $q(D)$ is the largest $q$ of the premises, plus $1$ at a step of `allI` or `exE`. The values are $1$, $2$ and $1$. For a broken condition, drop the step `impI` of part 3: in `(allI {∀x ⊥} (impE {⊥} (hyp 0 {¬∃x P(x)}) (exI {∃x P(x)} (hyp 1 {P(x)}))))` the leaf $P(x)$ is open, and the checker reports `nd: allI on x breaks the eigenvariable condition: x is free in the open assumption P(x)`.
:::

::: solution exr:fnd-soundness-rules
1. Sound. If $\mathfrak{A} \models \forall x \, \varphi [s]$ and $a \in A$, then $\mathfrak{A} \models \varphi [s(x \mid a)]$, and by @thm:fol-substitution with the term $y$ and the assignment $s(y \mid a)$, which agrees with $s(x \mid a)$ on the free variables of $\varphi$, we get $\mathfrak{A} \models \varphi[y/x] [s(y \mid a)]$.
2. Sound. The proof of the case ${\exists}\mathrm{E}$ works with the witness $a$ and the assignment $s(y \mid a)$, and @thm:fol-substitution turns $\varphi [s(x \mid a)]$ into $\varphi[y/x] [s(y \mid a)]$, since $y$ is not free in $\exists x \, \varphi$.
3. Not sound: @ex:fnd-exists-faulty.
:::

::: solution exr:fnd-deduction-free
1. $\{P(x)\}^{\forall} = \{\forall x \, P(x)\}$, which derives itself. The empty set has itself as $\varnothing^{\forall}$, and $P(x) \to \forall x \, P(x)$ fails in $\{0, 1\}$ with $P = \{0\}$ and $s(x) = 0$, so it has no derivation.
2. The closure of a sentence is the sentence, so $(\Gamma \cup \{\sigma\})^{\forall} = \Gamma^{\forall} \cup \{\sigma\}$, and @thm:fnd-deduction applies.
3. A structure that satisfies $\gamma$ under all assignments satisfies its closure. So it is a model of $\Gamma^{\forall}$, and @thm:fnd-soundness gives $\varphi$ under each assignment.
:::

::: solution exr:fnd-renaming
1. ${\forall}\mathrm{E}$ with the term $y$, which is substitutable since $y$ does not occur in $\varphi$, gives $\varphi[y/x]$, and ${\forall}\mathrm{I}$ on $y$ gives $\forall y \, \varphi[y/x]$; $y$ is not free in $\forall x \, \varphi$. Back: ${\forall}\mathrm{E}$ with the term $x$ gives $\varphi[y/x][x/y] = \varphi$, and ${\forall}\mathrm{I}$ on $x$. For $\exists$, ${\exists}\mathrm{E}$ on $x$ with $[\varphi]$ and ${\exists}\mathrm{I}$ with the term $x$; back, ${\exists}\mathrm{E}$ on $y$ with $[\varphi[y/x]]$ and ${\exists}\mathrm{I}$ with the term $y$.
2. From $\vdash \varphi \to \psi$ and the assumption $\forall x \, \varphi$, ${\forall}\mathrm{E}$, ${\to}\mathrm{E}$ and ${\forall}\mathrm{I}$ give $\forall x \, \psi$. For $\exists$, use ${\exists}\mathrm{E}$ and ${\exists}\mathrm{I}$. The derivation of $\varphi \to \psi$ has no open assumption, so no condition fails.
3. By induction on $\varphi$: the connective cases use the propositional replacement, and the quantifier cases use parts 1 and 2.
:::

::: solution exr:fnd-drinker-intuitionistic
At $w_0$ the only element is $a$, so $w_0$ forces the drinker formula only if it forces $D(a) \to \forall y \, D(y)$. It forces $D(a)$, but not $\forall y \, D(y)$, since $b$ is in the domain of $w_1$ and $D(b)$ is not a fact there. So $w_0$ does not force the formula, and by the soundness theorem for Kripke models it has no intuitionistic derivation. The double negation is forced at $w_0$: $w_1$ forces $D(b) \to \forall y \, D(y)$, since no world above $w_1$ forces $D(b)$. So each world above $w_0$ has a world above it that forces the drinker formula, and no world forces its negation.
:::

::: solution exr:fnd-hilbert
1. H1 to H3 as in Chapter 3. Q1 by ${\forall}\mathrm{E}$ and ${\to}\mathrm{I}$. Q2: assume $\forall x \, (\psi \to \varphi)$ and $\psi$; ${\forall}\mathrm{E}$ and ${\to}\mathrm{E}$ give $\varphi$, and ${\forall}\mathrm{I}$ is allowed since $x$ is not free in either assumption. E1 by ${=}\mathrm{I}$, E2 by ${=}\mathrm{E}$ with $\varphi$ and the marker $z$.
2. By induction on the Hilbert derivation, with ${\to}\mathrm{E}$ for modus ponens and ${\forall}\mathrm{I}$ for generalization, which has no open assumption to block it.
3. Generalization gives $\forall x \, P(x)$ from $P(x)$. In natural deduction, @cor:fnd-countermodel with $P = \{0\}$ in $\{0, 1\}$ and $s(x) = 0$.
4. By induction on the derivation, as in @thm:pnd-deduction. At a step of generalization from $\varphi$ to $\forall x \, \varphi$, the induction hypothesis gives $\sigma \to \varphi$, generalization gives $\forall x \, (\sigma \to \varphi)$, and Q2, which applies because $x$ is not free in $\sigma$, gives $\sigma \to \forall x \, \varphi$.
:::

::: solution exr:fnd-gentzen
1. A step of the variant from $\varphi$ to $\forall x \, \varphi[x/a]$ becomes ${\forall}\mathrm{I}$ on $a$, which gives $\forall a \, \varphi$, followed by the renaming of @prop:fnd-renaming; the condition on $a$ is the same. A step of ${\exists}\mathrm{E}$ of the variant becomes a renaming of $\exists x \, \varphi[x/a]$ to $\exists a \, \varphi$ and our ${\exists}\mathrm{E}$ on $a$.
2. Rename each bound occurrence to a variable from the list $x, y, \dots$ that occurs nowhere else, and each free variable to one from the list $a, b, \dots$. Then add the renaming steps where a quantifier rule needs them. The conditions of our rules give those of the variant, since renaming keeps "free in an open assumption".
3. In the exchange derivation the formulas are $\exists x \, \forall y \, \varphi$, $\forall y \, \varphi$, $\varphi$, $\exists x \, \varphi$ and $\forall y \, \exists x \, \varphi$, each a subformula of the assumption or the conclusion. The drinker derivation contains $\forall y \, D(y) \vee \neg \forall y \, D(y)$ and $\neg \exists y \, \neg D(y)$, which are not instances of subformulas of $\exists x \, (D(x) \to \forall y \, D(y))$.
:::

::: solution exr:fnd-vandalen
Induction on $\varphi$, for all $t$ and $u$ at once. The atomic case is the rule. For $\varphi = \neg \chi$, from $t = u$ and $\neg \chi[t/x]$ assume $\chi[u/x]$, get $\chi[t/x]$ by the induction hypothesis with $u = t$ (by symmetry, which uses ${=}\mathrm{E}_{\mathrm{at}}$ as in @prop:fnd-equality-derived), and $\bot$. The other connectives are similar. For $\varphi = \forall y \, \chi$ with $y$ not in $t$ or $u$, which renaming allows, ${\forall}\mathrm{E}$ with the term $y$ gives $\chi[t/x]$ and the induction hypothesis gives $\chi[u/x]$. Then ${\forall}\mathrm{I}$ on $y$ is allowed, since $y$ is not free in $t = u$ or in $\forall y \, \chi[t/x]$. The case $\exists$ uses ${\exists}\mathrm{E}$ on $y$ and ${\exists}\mathrm{I}$.
:::
