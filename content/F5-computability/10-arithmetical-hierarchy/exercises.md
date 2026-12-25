---
title: Exercises
---

::: exercise exr:ahier-place {level=1}
Place each set as low in the hierarchy as you can.

1. The set of primes.
2. The set of $e$ such that $W_e$ is infinite.
3. The set of $e$ such that $\varphi_e(0) = 7$.
:::

::: exercise exr:ahier-one-quantifier {level=1}
Let $R$ be decidable. Write $\forall x \, \forall y \, R(x, y, z)$ with one quantifier. Write $\exists x \, \forall y \, \forall z \, \exists w \, R(x, y, z, w)$ with as few quantifiers as you can, and name its level.
:::

::: exercise exr:ahier-sigma-two {level=1}
Is every $\Sigma_1$ set $\Sigma_2$? Is every $\Sigma_2$ set $\Sigma_1$?
:::

::: exercise exr:ahier-both {level=1}
Write an oracle program that outputs $1$ when $x \in A$ and $x + 1 \in A$, and $0$ otherwise.
:::

::: exercise exr:ahier-rec {level=2}
Show that $\{ e : W_e \text{ is decidable} \}$ is $\Sigma_3$, using @thm:cenum-complement.
:::

::: exercise exr:ahier-eq {level=2}
Let $\mathrm{Eq} = \{ \pi(a, b) : \varphi_a = \varphi_b \}$, as in Chapter 7. Show that $\mathrm{Eq}$ is $\Pi_2$-complete, by $\mathrm{Tot} \le_m \mathrm{Eq}$.
:::

::: exercise exr:ahier-empty {level=2}
Show that $E = \{ e : W_e = \emptyset \}$ is $\Pi_1$-complete.
:::

::: exercise exr:ahier-delta-two {level=2}
Let $A = \{ 2x : x \in K \} \cup \{ 2x + 1 : x \notin K \}$. Show that $A$ is $\Delta_2$ and that $A$ is neither c.e. nor co-c.e.
:::

::: exercise exr:ahier-once {level=2}
Show that $A$ is c.e. if and only if there is a total computable $g$ with $g(x, 0) = 0$, $\chi_A(x) = \lim_s g(x, s)$, and at most one change of $g(x, s)$ in $s$ for each $x$.
:::

::: exercise exr:ahier-pairs-jump {level=2}
Let $A'_0 = \{ \pi(e, x) : \varphi^A_e(x) \downarrow \}$. Show that $A' \le_1 A'_0$ and $A'_0 \le_1 A'$, as in @prop:rice-k-k0.
:::

::: exercise exr:ahier-tot-jump {level=2}
Show that $\mathrm{Tot} \equiv_T \emptyset''$.
:::

::: exercise exr:ahier-two-changes {level=3}
Show that $A$ has a guess $g$ as in @exr:ahier-once but with at most two changes for each $x$ if and only if $A = C \setminus D$ for c.e. sets $C$ and $D$. Show that such an $A$ is $\Delta_2$.
:::

::: exercise exr:ahier-low {level=3}
A set $A$ is low if $A' \le_T \emptyset'$. Show that every decidable set is low, that every low set is $\Delta_2$, and that $\emptyset'$ is not low.
:::

::: exercise exr:ahier-limit-direct {level=3}
Prove ($3 \Rightarrow 2$) of @thm:ahier-limit without Post's theorem: from a guess $g$ for $A$, compute $\chi_A$ with the oracle $K$. Ask $K$ a $\Sigma_1$ question for $s = 0, 1, 2, \dots$ in turn.
:::

::: exercise exr:ahier-kleene1943 {level=4 source=kleene1943}
Kleene's route avoids oracles. For each $n \ge 1$ find a $\Sigma_n$ relation $U_n(e, x)$ such that every $\Sigma_n$ set is $\{ x : U_n(e, x) \}$ for some $e$. Use $\{ x : \neg U_n(x, x) \}$ to show $\Sigma_n \neq \Pi_n$.
:::

::: exercise exr:ahier-shoenfield1959 {level=4 source=shoenfield1959}
Shoenfield's limit lemma: show that $A \le_T B'$ if and only if $\chi_A(x) = \lim_s g(x, s)$ for some total $g$ computable in $B$. Deduce that $A \le_T \emptyset''$ if and only if $\chi_A(x) = \lim_s \lim_t h(x, s, t)$ for a total computable $h$.
:::

::: exercise exr:ahier-compute {level=2 compute=true}
Use the Go package `examples/F5/hier`.

1. Run `KStats(500, 100000)`. How many guesses for $K$ reach $1$, how many change, and when is the last change?
2. Which program makes the last change? Explain its halting time.
3. Run `GuessTot` on $P_{1298}$ for $s \le 60$ and on `Three` for $s \le 20$. Count the stages with guess $1$, and the changes with `Changes`.
:::

::: exercise exr:ahier-lean {level=2 lean=true}
In Lean with Mathlib, prove that the codes `c : Nat.Partrec.Code` with `(c.eval 0).Dom` form a c.e. set that is not computable, using `ComputablePred.halting_problem_re` and `ComputablePred.halting_problem`. Where is this set in the hierarchy?
:::

::: lean exr:ahier-lean
:::
