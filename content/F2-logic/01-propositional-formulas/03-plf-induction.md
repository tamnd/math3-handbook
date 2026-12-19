---
title: Induction and recursion on formulas
---

The proofs of the last section all went the same way: check the atomic formulas, then show that the claim passes from $\psi$ to $\neg \psi$ and from $\psi$ and $\chi$ to $(\psi \circ \chi)$. This section makes that pattern a principle of proof. Its partner is a principle of definition. To define a function on all formulas, give its value on the atomic formulas, and say how the values of $\neg \psi$ and $(\psi \circ \chi)$ come from the values of the parts. The truth value of a formula in @sec:plf-valuations is the first function that we define this way.

## Induction on formulas

::: theorem thm:plf-induction-formulas (Induction on formulas)
Let $P$ be a property of formulas. Assume:

1. $P(\alpha)$ holds for each atomic formula $\alpha$;
2. for each formula $\psi$, if $P(\psi)$, then $P(\neg \psi)$;
3. for all formulas $\psi$ and $\chi$ and each binary connective $\circ$, if $P(\psi)$ and $P(\chi)$, then $P((\psi \circ \chi))$.

Then $P(\varphi)$ holds for each formula $\varphi$.
:::

::: proof
Let $Q(n)$ say that $P(\varphi)$ holds for each formula $\varphi$ of length $n$. We prove $Q(n)$ for all $n \geq 1$ by strong induction (@thm:strong-induction). Let $\varphi$ have length $n$, and assume $Q(m)$ for all $m < n$. By @lem:plf-forms, $\varphi$ is atomic, or $\neg \psi$, or $(\psi \circ \chi)$, where $\psi$ and $\chi$ are shorter than $\varphi$. In the first case assumption 1 gives $P(\varphi)$. In the other cases the hypothesis gives $P(\psi)$, and $P(\chi)$, and assumption 2 or 3 gives $P(\varphi)$.
:::

::: lean thm:plf-induction-formulas
:::

A proof that uses this theorem is a proof by **induction on formulas**. Assumption 1 is the base case, and assumptions 2 and 3 are the inductive steps, one for each way to build a formula. The proof of @lem:plf-parenthesis-count was one, written as an induction on length.

::: example ex:plf-length (The length of a formula)
Let $\varphi$ have $b$ occurrences of binary connectives and $m$ occurrences of $\neg$. We prove that $\varphi$ has $b + 1$ occurrences of atomic formulas and length $4b + m + 1$.

Base case. An atomic formula has $b = m = 0$, one atomic occurrence and length 1.

The step for $\neg$. If $\psi$ has $b$ binary connectives and $m$ negations, then $\neg \psi$ has $b$ and $m + 1$. It has the same atomic occurrences as $\psi$, which are $b + 1$, and its length is $(4b + m + 1) + 1 = 4b + (m + 1) + 1$.

The step for $\circ$. Let $\psi$ have $b_1$ and $m_1$, and $\chi$ have $b_2$ and $m_2$. Then $(\psi \circ \chi)$ has $b = b_1 + b_2 + 1$ and $m = m_1 + m_2$. Its atomic occurrences number $(b_1 + 1) + (b_2 + 1) = b + 1$, and its length is $(4b_1 + m_1 + 1) + (4b_2 + m_2 + 1) + 3 = 4b + m + 1$.
:::

## Recursion on formulas

A recursive definition on formulas gives a value to each atomic formula, and a rule for each connective. The recursion theorem of F1 (@thm:recursion-theorem) does the same for the natural numbers, which are built from 0 by one operation, the successor. Formulas are built from many atomic formulas by five operations, one with one argument and four with two.

::: theorem thm:plf-recursion-formulas (Recursion on formulas)
Let $X$ be a set. Let $a$ be a function from the atomic formulas to $X$, let $g_\neg \colon X \to X$, and for each binary connective $\circ$ let $g_\circ \colon X \times X \to X$. Then there is exactly one function $F$ from the formulas to $X$ such that, for all formulas $\psi$, $\chi$ and each binary connective $\circ$,
$$ F(\alpha) = a(\alpha) \text{ for } \alpha \text{ atomic}, \qquad F(\neg \psi) = g_\neg(F(\psi)), \qquad F((\psi \circ \chi)) = g_\circ(F(\psi), F(\chi)) . $$ {#eq:plf-recursion}
:::

::: proof
Uniqueness. Let $F$ and $F'$ both satisfy @eq:plf-recursion. By induction on formulas, $F(\varphi) = F'(\varphi)$ for each $\varphi$. The two agree with $a$ on atomic formulas. If they agree on $\psi$ and $\chi$, the equations give the same value for $\neg \psi$ and for $(\psi \circ \chi)$.

Existence. For each $n \geq 1$ we define a function $F_n$ on the formulas of length at most $n$ that satisfies @eq:plf-recursion for those formulas, such that $F_{n}$ extends $F_{n-1}$. Let $F_1 = a$, since the formulas of length 1 are the atomic ones. Given $F_{n-1}$, let $\varphi$ have length $n \geq 2$. By @thm:plf-unique-readability, $\varphi$ is $\neg \psi$ for exactly one $\psi$, or $(\psi \circ \chi)$ for exactly one triple $\psi$, $\circ$, $\chi$, and these parts are shorter than $\varphi$. So we may set $F_n(\varphi) = g_\neg(F_{n-1}(\psi))$ in the first case and $F_n(\varphi) = g_\circ(F_{n-1}(\psi), F_{n-1}(\chi))$ in the second. On the shorter formulas let $F_n = F_{n-1}$. Now define $F(\varphi) = F_n(\varphi)$ for $n$ the length of $\varphi$. Since the $F_n$ extend each other, $F$ satisfies @eq:plf-recursion.
:::

::: lean thm:plf-recursion-formulas
:::

Unique readability was used once, in the existence proof, and it is the whole point. The parts of $\varphi$ must be unique, or "the value of the parts" has no meaning. The next example shows what goes wrong without it.

::: example ex:plf-recursion-fails (A recursion that fails)
Build strings without parentheses: each variable is one, and if $\sigma$ and $\tau$ are such strings, so are $\sigma \wedge \tau$ and $\sigma \vee \tau$. Try to define a value $F$ by $F(p) = 1$, $F(q) = 1$, $F(r) = 0$, $F(\sigma \wedge \tau) = \min(F(\sigma), F(\tau))$ and $F(\sigma \vee \tau) = \max(F(\sigma), F(\tau))$. The string $p \vee q \wedge r$ is $\sigma \vee \tau$ with $\sigma = p$ and $\tau = q \wedge r$, so $F$ must give it $\max(1, 0) = 1$. It is also $\sigma \wedge \tau$ with $\sigma = p \vee q$ and $\tau = r$, so $F$ must give it $\min(1, 0) = 0$. No function satisfies both equations.
:::

A definition of this kind is a definition by *recursion on formulas*. Here are three that we use all through the book.

::: definition def:plf-subformula (Subformula, length, depth, variables)
The set $\operatorname{Sub}(\varphi)$ of the **subformulas** of $\varphi$ is defined by recursion:
$$ \operatorname{Sub}(\alpha) = \{\alpha\}, \quad \operatorname{Sub}(\neg \psi) = \{\neg \psi\} \cup \operatorname{Sub}(\psi), \quad \operatorname{Sub}((\psi \circ \chi)) = \{(\psi \circ \chi)\} \cup \operatorname{Sub}(\psi) \cup \operatorname{Sub}(\chi) . $$
The *depth* $d(\varphi)$ is defined by $d(\alpha) = 0$, $d(\neg \psi) = d(\psi) + 1$ and $d((\psi \circ \chi)) = \max(d(\psi), d(\chi)) + 1$. The set $\operatorname{var}(\varphi)$ of the variables of $\varphi$ is defined by $\operatorname{var}(p) = \{p\}$, $\operatorname{var}(\bot) = \varnothing$, $\operatorname{var}(\neg \psi) = \operatorname{var}(\psi)$ and $\operatorname{var}((\psi \circ \chi)) = \operatorname{var}(\psi) \cup \operatorname{var}(\chi)$.
:::

::: lean def:plf-subformula
:::

Each of these is an instance of @thm:plf-recursion-formulas. For $\operatorname{Sub}$, the set $X$ is the set of all finite sets of formulas, and $g_\circ(A, B) = \{(\psi \circ \chi)\} \cup A \cup B$. This $g_\circ$ depends on $\psi$ and $\chi$ too, and the theorem with values in pairs covers this case (@exr:plf-recursion-parts). In the tree, the subformulas of $\varphi$ are the strings of the subtrees, one for each node, and the depth is the length of the longest path from the root to a leaf. The length is the number of symbols, as before; by @ex:plf-length it is also given by a recursion.

::: example ex:plf-subformulas (Subformulas of a formula)
Let $\varphi = (\neg (p \wedge q) \leftrightarrow (\neg p \vee \neg q))$. Its tree in @fig:plf-subformulas has 10 nodes, and each node gives a subformula. The variables $p$ and $q$ each label two leaves, so $\varphi$ has 8 subformulas:
$$ \varphi, \quad \neg (p \wedge q), \quad (p \wedge q), \quad (\neg p \vee \neg q), \quad \neg p, \quad \neg q, \quad p, \quad q . $$
The depth is 3, the length is 16, and $\operatorname{var}(\varphi) = \{p, q\}$.
:::

::: figure fig:plf-subformulas {fig=f2-plf-subformulas width=0.9}
The tree of $(\neg (p \wedge q) \leftrightarrow (\neg p \vee \neg q))$, with each node labelled by the subformula that its subtree gives. The shaded subtree is the subformula $\neg (p \wedge q)$. The leaves $p$ and $q$ appear twice each, so 10 nodes give 8 subformulas.
:::

Proofs about defined functions go by induction on formulas. For example, if $\psi \in \operatorname{Sub}(\varphi)$, then $\operatorname{Sub}(\psi) \subseteq \operatorname{Sub}(\varphi)$. Fix $\psi$ and prove by induction on $\varphi$ the claim "$\psi \in \operatorname{Sub}(\varphi)$ implies $\operatorname{Sub}(\psi) \subseteq \operatorname{Sub}(\varphi)$". For atomic $\varphi$, $\psi = \varphi$. For $\varphi = \neg \varphi_1$, either $\psi = \varphi$, or $\psi \in \operatorname{Sub}(\varphi_1)$; in the second case, the hypothesis gives $\operatorname{Sub}(\psi) \subseteq \operatorname{Sub}(\varphi_1) \subseteq \operatorname{Sub}(\varphi)$. The binary case is the same.

In Lean, the equations of @eq:plf-recursion hold by definition for an inductive type, as F4 explains. For strings, the theorem above is what makes them hold.

::: check chk:plf-induction
1. List the subformulas of $((p \to q) \to (\neg p \vee r))$, and give its depth and its length.
2. Check @ex:plf-length on $(\neg (p \vee q) \leftrightarrow (\neg p \wedge \neg q))$.
3. Define by recursion the number $n(\varphi)$ of occurrences of $\neg$ in $\varphi$.
:::
