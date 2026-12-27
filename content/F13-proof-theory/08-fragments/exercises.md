---
title: Exercises
---

::: exercise exr:frag-six-classes {level=1}
Let $\theta$ and $\eta$ be bounded formulas. Find for each formula the smallest classes $\Sigma_s$ and $\Pi_p$ that the rules of @sec:frag-principles give. Where do you need collection?

1. $\exists y \, ( y \cdot y = x )$
2. $\forall y \, \exists z \, ( y < z \wedge \theta )$
3. $\neg \forall y \, \exists z \, \theta$
4. $\exists y \, \theta \rightarrow \exists z \, \eta$
5. $\exists x < a \; \forall y \, \theta$
6. $\forall x < a \; \forall y \, \theta$
:::

::: exercise exr:frag-zero-plus {level=1}
Derive $0 + x = x$ and then $S(y) + x = S(y + x)$ from $x + 0 = x$ and $x + S(y) = S(x + y)$. Use induction for equations only, and name the induction variable.
:::

::: exercise exr:frag-power-three {level=1}
Write down a $\Sigma_1$ formula of $\mathcal{L}_A$ for "$y$ is the $x$-th power of 3". Check that $c = 484$ and $d = 6$ are witnesses for $x = 2$ and $y = 9$.
:::

::: exercise exr:frag-omega-three {level=1}
Which is the first theory $\mathsf{I}\Sigma_n$ that proves that $F_{\omega \cdot 3}$ is total? Answer the same question for $F_7$, $F_{\omega^5 + 7}$ and $F_{\omega^{\omega^\omega}}$.
:::

::: exercise exr:frag-least-pi {level=2}
Let $\theta(x, z)$ be bounded, and let $A(x)$ be $\forall z \, \theta(x, z)$. Suppose that $A(a)$ holds and that there is no least $x$ with $A(x)$. Derive a contradiction in $\mathsf{I}\Sigma_1$ from one induction for the formula $\exists w \, \forall y < x \, \exists z \le w \, \neg \theta(y, z)$. Do not use collection.
:::

::: exercise exr:frag-two-bounds {level=2}
Let $\theta$ be bounded.

1. Show that $\forall x \le a \, \exists u \le b \, \exists y \, \theta(x, u, y)$ is $\Sigma_1$ in $\mathsf{B}\Sigma_1$. Write down the formula.
2. Let $a = 3$, $b = 2$, and let $\theta$ be $y + u = x \cdot x$. Find the least $w$ that bounds one witness $y$ for each $x$.
:::

::: exercise exr:frag-pigeonhole-map {level=2}
Let $\theta(x, y)$ be a $\Sigma_1$ formula. Suppose that for each $x \le a$ there is exactly one $y$ with $\theta(x, y)$, and that this $y$ is less than $a$. Show in $\mathsf{I}\Sigma_1$ that two different numbers $x, x' \le a$ have the same $y$. *Hint.* Code the map with @lem:frag-coding. Then use $\Pi_1$ induction on $m$ for "no code gives a one-to-one map from the numbers up to $m$ to the numbers below $m$".
:::

::: exercise exr:frag-power-total {level=2}
Let $P$ be the formula @eq:frag-power.

1. Show in $\mathsf{I}\Sigma_1$ that $\forall x \, \exists y \, P(x, y)$. Write the step with the codes: which sequence does @lem:frag-coding code?
2. Let $T(0) = 1$ and $T(S(x)) = 2^{T(x)}$. Is $T$ provably total in $\mathsf{I}\Sigma_1$? For which formula is the induction?
:::

::: exercise exr:frag-power-parity {level=2}
Let $E(x)$ be the formula "$2^x$ has the remainder 1 on division by 3", with $P$ of @eq:frag-power. Show that $E$ is $\Delta_1$ in $\mathsf{I}\Sigma_1$. Then show in $\mathsf{I}\Sigma_1$ that $E(x)$ holds if and only if $x$ is even.
:::

::: exercise exr:frag-one-cut {level=2}
Two sequents are given.
$$ \exists v \, ( v + v = x ), \; \exists u \, ( S(u + u) = x ) \qquad \text{and} \qquad \forall v \, \neg ( v + v = x ), \; \exists w \, ( w + w = x \cdot S(x) ) $$
Find witness functions for both. Then compute the functions $f_u$ and $f_w$ that @eq:frag-witness-cut gives for the conclusion of the cut. What are their values for $x = 6$ and $x = 5$, and which of them are witnesses?
:::

::: exercise exr:frag-own-consistency {level=2}
Show that $\mathsf{I}\Sigma_1$ does not prove $\mathrm{Con}_{\mathsf{I}\Sigma_1}$. Which properties of $\mathsf{I}\Sigma_1$ do you need, and where are they proved? Which step in the proof of @thm:frag-consistency fails if one tries it in $\mathsf{I}\Sigma_1$?
:::

::: exercise exr:frag-pa-no-fragment {level=2}
Show that for each $n$ there is a theorem of $\mathsf{PA}$ that $\mathsf{I}\Sigma_n$ does not prove. Can it have the form $\forall x \, \theta(x)$ with $\theta$ bounded?
:::

::: exercise exr:frag-boolean-least {level=3}
Let $n \ge 1$, and let $B(x)$ be made with $\neg$, $\wedge$ and $\vee$ from $\Sigma_n$ formulas $A_1(x), \dots, A_k(x)$. Show that $\mathsf{I}\Sigma_n$ proves the least number principle for $B$. Go in two steps.

1. Let $A$ be in $\Sigma_n$. Show that for each $a$ there is a number $s$ such that for all $x \le a$, the digit of $s$ for $2^x$ in base 2 is 1 if and only if $A(x)$. *Hint.* Look at the numbers $s < 2^{a + 1}$ all of whose digits 1 stand at places $x$ with $A(x)$, and take the largest one.
2. Replace $A_1, \dots, A_k$ by such numbers.
:::

::: exercise exr:frag-finite-extension {level=3}
Let $\sigma$ be a true sentence of $\mathcal{L}_A$. Show that $\mathsf{PA} + \sigma$ does not have a finite list of axioms. *Hint.* Choose $n$ with $\sigma$ in $\Sigma_n$, and show that $\mathsf{I}\Sigma_{n + 1} + \sigma$ proves the consistency of $\mathsf{I}\Sigma_n + \sigma$.
:::

::: exercise exr:frag-pi-one-gap {level=3}
Find a $\Pi_1$ sentence that $\mathsf{I}\Sigma_2$ proves and $\mathsf{I}\Sigma_1$ does not. Does $\mathsf{B}\Sigma_2$ prove it? Is there a function whose totality could show the same difference between $\mathsf{I}\Sigma_1$ and $\mathsf{I}\Sigma_2$?
:::

::: exercise exr:frag-pra-no-induction {level=4}
We show that $\mathsf{PRA}$ with full first-order logic does not prove induction for all $\Sigma_1$ formulas. Let $N$ be a structure in which all sentences of the language of $\mathsf{PRA}$ hold that are true in $\mathbb{N}$, with an element $a$ that is larger than all numerals. Such an $N$ exists by compactness. Let $M$ be the set of all $f(a)$, where $f$ is a function sign with one argument.

1. Show that $M$ is closed under all functions of $N$ and that $\mathsf{PRA}$ holds in $M$.
2. Let $f_0, f_1, \dots$ be a computable list of all primitive recursive functions with one argument. Let $T(e, x, w)$ be the primitive recursive relation "there is a complete computation of $f_e(x)$, with its value, with a code of at most $w$". Show that $f_e(x) \le w$ if $T(e, x, w)$ holds, and that for each fixed number $e$ there is a primitive recursive $t_e$ with $T(e, x, t_e(x))$ for all $x$.
3. Let $C(k)$ be $\exists w \, \forall e \le k \; T(e, a, w)$. Show that $C(k)$ holds in $M$ if $k$ is a numeral, and that $C(a)$ fails in $M$.
4. Show that an instance of $\Sigma_1$ induction fails in $M$. Why does this not contradict @thm:frag-parsons?
:::

::: exercise exr:frag-third-program {level=2 compute=true}
Let $D(x, w)$ say that $w$ is the quotient of $x$ on division by 3, that is, $3 w \le x < 3 w + 3$. Prove $\forall x \, \exists w \, D(x, w)$ by induction. The step has two cases, so your derivation has a cut on a formula without quantifiers. Find the function $g(y, v)$ of the step by hand. Then write the derivation with the package `fragments` and compute the witnesses for $x = 0, \dots, 7$ and $x = 100$.
:::

::: exercise exr:frag-lean-least {level=2 lean=true}
Let `Γ` be a set of predicates on `ℕ`. Suppose that `Γ` is closed under negation, that with `P` it contains the predicate `fun x => ∀ y < x, P y`, and that induction holds for each predicate in `Γ`. Prove in Lean from these three hypotheses that each `A` in `Γ` that holds for some number holds for a least number. Which hypothesis fails for the class $\Sigma_1$, and what does @thm:frag-induction-least do about it?
:::
