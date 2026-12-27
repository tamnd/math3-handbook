---
title: Exercises
---

::: exercise exr:dial-excluded-middle-negative {level=1}
Let $P$ be an equation. Write down $(P \vee \neg P)^N$, and derive it in intuitionistic logic.
:::

::: exercise exr:dial-swap {level=1}
Find evidence for $A \wedge B \rightarrow B \wedge A$: a number that realizes it if $A$ and $B$ are sentences, and the terms of a modified realizer. Which challenges does the interpretation of Gödel add?
:::

::: exercise exr:dial-realizer-types {level=1}
Let $P$, $Q$ and $R$ be equations. Which types do the modified realizers of these formulas have, and what are the levels? All variables have type $\mathbb{N}$.

1. $\forall x \, \exists y \, P(x, y)$
2. $\exists x \, \forall y \, P(x, y) \rightarrow \exists z \, Q(z)$
3. $\bigl( \forall x \, \exists y \, P(x, y) \rightarrow \exists z \, Q(z) \bigr) \rightarrow \exists w \, R(w)$
:::

::: exercise exr:dial-forall-exists {level=1}
Let $P$ be an equation. Compute $A^D$ for $A = \forall x \, \exists y \, P(x, y)$, and then $(\neg A)^D$. Say in words what a witness of $\neg A$ does.
:::

::: exercise exr:dial-equality-decidable {level=2}
Show that $\mathsf{HA} \vdash x = y \vee \neg \, x = y$. Use only @def:dial-heyting-arithmetic. First show by induction that each number is 0 or a successor. Then use one induction on $x$ for $\forall y \, (x = y \vee \neg \, x = y)$.
:::

::: exercise exr:dial-pa-not-ha {level=2}
Let $H(e)$ be the formula of @cor:dial-no-excluded-middle. Show that $\mathsf{PA}$ proves $\forall e \, \bigl( \neg H(e) \vee \neg \neg H(e) \bigr)$ and that $\mathsf{HA}$ does not.
:::

::: exercise exr:dial-exists-to-exists {level=2}
Let $P$ and $Q$ be equations. Compute $A^D$ for $A = \exists x \, P(x) \rightarrow \exists y \, Q(y)$. Compare it with the formula that says that a term modified realizes $A$. Then let $P(x)$ be $x \cdot x = n$ and $Q(y)$ be $y \cdot y \cdot y \cdot y = n \cdot n$, and find a witness.
:::

::: exercise exr:dial-both-arguments {level=2}
In the clause for $\rightarrow$ the term $X$ depends on $u$ and on $y$. Show that both are needed.

1. Give a true sentence $\neg A$ for which no $X$ that is independent of $u$ is a witness.
2. Let $f$ be a variable of type $\mathbb{N} \to \mathbb{N}$, and take $\forall x \, (f x = 0) \rightarrow \forall y \, (f y = 0)$. Find a witness that uses $y$. Then show that no closed term $X$ of System T satisfies $f(X f) = 0 \rightarrow f y = 0$ for all $f$ and $y$ in the standard model. Use the halting problem.
:::

::: exercise exr:dial-induction-realizer {level=2}
Write induction as one formula: $A(0) \wedge \forall x \, (A(x) \rightarrow A(S x)) \rightarrow \forall x \, A(x)$. Suppose that the realizers of $A(x)$ are single terms of type $\sigma$. Find a closed term that modified realizes the formula, and prove that it does.
:::

::: exercise exr:dial-choice-numbers {level=2}

1. Let $x$ and $y$ have type $\mathbb{N}$. Write out what it means that a list of terms modified realizes $\forall x \, \exists y \, A(x, y) \rightarrow \exists Y \, \forall x \, A(x, Y x)$, and check that the identity does it.
2. The language of $\mathsf{HA}$ has no functions as objects, but it can speak about programs. The thesis of Church is the scheme $\forall x \, \exists y \, A(x, y) \rightarrow \exists e \, \forall x \, \exists s \, \bigl( \mathrm{Run}(e, x, s) \wedge A(x, U(s)) \bigr)$. Show that each sentence of this form is realized in the sense of Kleene.
3. Conclude that $\mathsf{HA}$ with the thesis of Church is consistent, and that $\mathsf{PA}$ with it is not.
:::

::: exercise exr:dial-markov-modified {level=2}
Consider Markov's principle for the formula $\mathrm{Run}(e, e, s)$: $\forall e \, \bigl( \neg \neg \exists s \, \mathrm{Run}(e, e, s) \rightarrow \exists s \, \mathrm{Run}(e, e, s) \bigr)$. Show that no term of System T modified realizes this sentence. Conclude that $\mathsf{HA}^\omega$ with $\mathsf{AC}$ and $\mathsf{IP}_{\mathrm{ef}}$ does not prove it, and neither does $\mathsf{HA}$.
:::

::: exercise exr:dial-closed-or {level=2}
Let $A$ and $B$ be sentences with $\mathsf{HA} \vdash A \vee B$. Show that $A$ is realized or $B$ is realized, and that a program finds out from the derivation which case holds.
:::

::: exercise exr:dial-disjunction-property {level=3}
Change @def:dial-realizability in two places. The new relation is written $e \Vdash A$. In clause 4 require in addition that $\mathsf{HA} \vdash A \rightarrow B$, and in clause 5 that $\mathsf{HA} \vdash \forall x \, A(x)$.

1. Show: if $e \Vdash A$, then $\mathsf{HA} \vdash A$.
2. Go through the proof of @thm:dial-realizability and show that it holds for $\Vdash$. In which cases is there something new to check?
3. Conclude the *disjunction property*: if $\mathsf{HA} \vdash A \vee B$ for sentences $A$ and $B$, then $\mathsf{HA} \vdash A$ or $\mathsf{HA} \vdash B$. State and prove the same for $\exists$.
4. Show that $\mathsf{PA}$ does not have the disjunction property, if it is consistent.
:::

::: exercise exr:dial-fast-terms {level=3}
The functions $F_0(n) = n + 1$ and $F_{k + 1}(n) = F_k^{n + 1}(n)$ are the first ones of the fast-growing hierarchy of Chapter 5.

1. Find a closed term $G$ of type $(\mathbb{N} \to \mathbb{N}) \to \mathbb{N} \to \mathbb{N}$ that turns $F_k$ into $F_{k + 1}$, and write a term for $F_2$ with it. Compute $F_2(3)$.
2. Find a closed term for the function $(k, n) \mapsto F_k(n)$, which is not primitive recursive. Which recursor does it use?
3. The Ackermann function has the equations $\operatorname{ack}(0, n) = n + 1$, $\operatorname{ack}(m + 1, 0) = \operatorname{ack}(m, 1)$ and $\operatorname{ack}(m + 1, n + 1) = \operatorname{ack}(m, \operatorname{ack}(m + 1, n))$. Find a closed term for it and prove that it is right.
:::

::: exercise exr:dial-friedman-limit {level=3}
Let $B(e)$ be the formula $\exists y \, \forall z \, P$ with $P = \bigl( \mathrm{Run}(e, e, z) \rightarrow \mathrm{Run}(e, e, y) \bigr)$, as in @pit:dial-three-quantifiers.

1. Show that $\mathsf{HA} \vdash \neg \neg B(e)$.
2. Repeat the proof of @thm:dial-markov-rule with $C = B(e)$. Which implication would you need at the end?
3. Show that $\mathsf{HA}$ does not prove this implication, and find the step that is correct for one quantifier and fails here.
:::

::: exercise exr:dial-rising {level=4 source=kohlenbach2008}
Let $0 \le a_0 \le a_1 \le a_2 \le \cdots \le c$ be a rising sequence of rational numbers with a natural number $c$ as a bound, and let $k \ge 1$. A *move* is a pair $n < m$ with $a_m - a_n \ge 1/k$.

1. Let $n_1 < m_1 \le n_2 < m_2 \le \cdots \le n_r < m_r$ be a list of moves, one after the other. Show that $r \le c k$, and that for each $c$ and $k$ there is a sequence with $r = c k$.
2. Let $g \colon \mathbb{N} \to \mathbb{N}$ and $h(n) = n + g(n)$. Show that for one of the numbers $n = 0, h(0), \dots, h^{ck}(0)$ the pair $n, h(n)$ is no move.
3. Write a closed term $\Phi$ of System T such that $\Phi \, c \, k \, g$ is the bound $h^{ck}(0)$.
4. The function $g$ is often not known, but a function $g^*$ with $g(n) \le g^*(n)$ is, and $g^*$ does not fall. Show that $\Phi \, c \, k \, g^*$ is a bound for $g$ too.
5. Show that no bound can be independent of $g$: for $c = 1$, $k = 2$ and each $N$ find a sequence and a function $g$ such that all $n \le N$ are bad.
:::

::: exercise exr:dial-division {level=2 compute=true}
Prove by induction on $x$ that for all $x$ and $b$ there are $q$ and $r$ with $x = q \cdot (b + 1) + r$ and $r \le b$. Before you run anything, read the two recursive functions $q(x)$ and $r(x)$ from your proof. Then write the derivation with the functions of the package `extract` and let the program find the terms. Compare the values for $x = 23$ and $b = 4$ with your functions.
:::

::: exercise exr:dial-lean-implication {level=2 lean=true}
In the logic of Lean one can prove that a formula and its interpretation are equivalent. Let `U`, `X`, `V`, `Y` be types, `X` and `V` not empty, with `A : U → X → Prop` and `B : V → Y → Prop`. State and prove that `(∃ u, ∀ x, A u x) → ∃ v, ∀ y, B v y` holds if and only if there are functions `F : U → V` and `G : U → Y → X` such that `A u (G u y)` implies `B (F u) y` for all `u` and `y`. Which direction needs classical logic, and which step of @sec:dial-interpretation is behind each use?
:::
