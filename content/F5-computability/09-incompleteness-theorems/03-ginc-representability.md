---
title: Representability
---

F2 stated that every computable function is representable in $\mathsf{Q}$ (@prop:inc-representability), and built the diagonal lemma on it. This section proves it. A $\Sigma_1$ definition of the graph is not enough: $\mathsf{Q}$ proves $\mathrm{Graph}_P(\bar{n}, \bar{m})$ for the right $m$, but it must also rule out every other $y$, including the elements of nonstandard models. The trick is to ask for the least witness, and for that $\mathsf{Q}$ must compare an element with a numeral.

Write $x \preceq y$ for the formula $\exists v \, (v + x = y)$. In $\mathfrak{N}$ it says $x \leq y$. The variable $v$ stands on the left, where the axioms Q4 and Q5 of @def:pa-robinson can compute with a numeral on the right: $\mathsf{Q} \vdash a + \bar{n} = S^n(a)$ for each $n$, by induction on $n$ outside the theory.

::: lemma lem:ginc-order (Comparison with numerals) {lean="none: Mathlib has no proof system for first order logic"}
For each $n \in \mathbb{N}$:

1. $\mathsf{Q} \vdash x \preceq \bar{n} \to (x = \bar{0} \vee x = \bar{1} \vee \dots \vee x = \bar{n})$;
2. $\mathsf{Q} \vdash x \preceq \bar{n} \vee \bar{n} \preceq x$.
:::

::: proof
Work in a model of $\mathsf{Q}$ and use induction on $n$. For part 1 with $n = 0$, let $v + x = 0$. If $x \neq 0$, then $x = S(u)$ by Q3, and $v + S(u) = S(v + u) \neq 0$ by Q5 and Q1. For the step, let $v + x = S(\bar{n})$. If $x = 0$, we are done. Otherwise $x = S(u)$, so $S(v + u) = S(\bar{n})$ and $v + u = \bar{n}$ by Q2. By the hypothesis $u$ is one of $\bar{0}, \dots, \bar{n}$, so $x$ is one of $\bar{1}, \dots, \overline{n + 1}$.

For part 2 with $n = 0$, $x + 0 = x$ by Q4, so $\bar{0} \preceq x$. For the step, suppose $x \preceq \bar{n}$. Then $x = \bar{k}$ with $k \leq n$ by part 1, and $\overline{n + 1 - k} + \bar{k} = \overline{n + 1}$ by @prop:pa-numerals. Otherwise $v + \bar{n} = x$. If $v = 0$, then $x = \bar{n}$ and $\bar{1} + x = \overline{n + 1}$. If $v = S(u)$, then $x = S^{n+1}(u) = u + \overline{n + 1}$, so $\overline{n + 1} \preceq x$.
:::

::: theorem thm:ginc-representability (Representability theorem) {lean="none: Mathlib has no proof system for first order logic"}
Every total computable function $f : \mathbb{N}^k \to \mathbb{N}$ is representable in $\mathsf{Q}$, and so is every decidable set $R \subseteq \mathbb{N}^k$ (@def:inc-representable).
:::

::: proof
Take $k = 1$; more inputs change nothing. By @prop:ginc-graph, $f(n) = m$ exactly when $\mathfrak{N} \models \exists c \, \exists d \, \exists t \, \varphi[n, m]$ for a bounded $\varphi(x, y, c, d, t)$. Let $\theta(x, y, w)$ be
$$ y < S(w) \wedge \exists c < S(w) \, \exists d < S(w) \, \exists t < S(w) \; \varphi(x, y, c, d, t) . $$
It is bounded, and $f(n) = m$ exactly when $\theta(n, m, w)$ holds for some $w$, and then for every larger $w$. Let
$$ \psi(x, y) = \exists w \, \bigl( \theta(x, y, w) \wedge \forall z \, (z \preceq w \to \forall u \, (\theta(x, u, z) \to u = y)) \bigr) . $$
Fix $n$, let $m = f(n)$, and let $w_0$ satisfy $\theta(n, m, w_0)$.

First, $\mathsf{Q} \vdash \psi(\bar{n}, \bar{m})$ with the witness $\bar{w}_0$. The sentence $\theta(\bar{n}, \bar{m}, \bar{w}_0)$ is true and bounded, so $\mathsf{Q}$ proves it (@prop:pa-delta-zero-absolute). If $z \preceq \bar{w}_0$, then $z = \bar{j}$ with $j \leq w_0$ by @lem:ginc-order. If $\theta(\bar{n}, u, \bar{j})$, then $u < S(\bar{j})$, so $u = \bar{l}$ with $l \leq j$ by @prop:pa-numerals. For $l \neq m$ the bounded sentence $\theta(\bar{n}, \bar{l}, \bar{j})$ is false, and $\mathsf{Q}$ refutes it. So $u = \bar{m}$.

Second, $\mathsf{Q} \vdash \forall y \, (\psi(\bar{n}, y) \to y = \bar{m})$. Let $\psi(\bar{n}, b)$ hold in a model of $\mathsf{Q}$, with the witness $a$. By @lem:ginc-order, $\bar{w}_0 \preceq a$ or $a \preceq \bar{w}_0$. In the first case, take $z = \bar{w}_0$ and $u = \bar{m}$: then $\bar{m} = b$. In the second case, $a = \bar{j}$ for some $j \leq w_0$. Then $\theta(\bar{n}, b, \bar{j})$ gives $b = \bar{l}$ with $l \leq j$, and $\theta(\bar{n}, \bar{l}, \bar{j})$ is true, so $l = m$.

For a decidable $R$, let $\psi$ represent its indicator $\chi_R$. Then $\psi(x, \bar{1})$ represents $R$, since $\mathsf{Q} \vdash \bar{0} \neq \bar{1}$.
:::

So the diagonal lemma of F2 (@thm:inc-diagonal), and everything built on it there, now rests on proofs. The formula $\psi$ already contains the idea of the next section. It asks for a witness with no rival below it, and @lem:ginc-order lets $\mathsf{Q}$ compare the two.

For a partial computable function the same $\psi$ gives less. When $f(n)$ is undefined, $\mathsf{Q}$ proves no $\psi(\bar{n}, \bar{m})$, but it need not refute them either.

::: check chk:ginc-representability
1. Why does $\mathsf{Q}$ prove $a + \bar{2} = S(S(a))$? What would the same proof need for $\bar{2} + a$?
2. In the proof, why does $\theta$ contain the conjunct $y < S(w)$?
3. Use @lem:ginc-order to show $\mathsf{Q} \vdash x \preceq \bar{2} \vee \bar{3} \preceq x$.
:::
