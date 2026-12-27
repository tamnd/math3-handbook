---
title: Exercises
---

::: exercise exr:hilp-one-plus-two {level=1}
Write a derivation of $S0 + SS0 = SSS0$ in the calculus of @sec:hilp-opening. Name the rule and the earlier lines for each line.
:::

::: exercise exr:hilp-six-signs {level=1}
Let $c_n$ be the number of closed terms with exactly $n$ signs $0$, $S$ and $+$. Explain why
$$ c_{n + 1} = c_n + \sum_{i + j = n} c_i c_j \qquad (n \ge 1, \; i, j \ge 1) , $$
and compute $c_6$ from $c_1, \dots, c_5 = 1, 1, 2, 4, 9$.
:::

::: exercise exr:hilp-which-pi-one {level=1}
Which of these sentences are $\Pi_1$ sentences as they are written? For each of the others, find an equivalent $\Pi_1$ sentence if you can.

1. $\forall x \, \forall y \; x \cdot y = y \cdot x$
2. $\exists x \; x \cdot x = \bar{2}$
3. $\forall x \, \exists y < S(x) \; ( y + y = x \vee S(y + y) = x )$
4. $\forall x \, \exists y \; ( x < y \wedge \mathrm{Prime}(y) )$
5. $\neg \exists x \, \exists y \; ( \bar{0} < y \wedge x \cdot x = \bar{2} \cdot (y \cdot y) )$
:::

::: exercise exr:hilp-multiplication {level=1}
F5 defines multiplication by $\operatorname{Rec}(\operatorname{zero}, \operatorname{add} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_1))$ (@prop:prec-arithmetic).

1. Write the defining equations of all signs that take part, and derive $x \cdot 0 = 0$ and $x \cdot S(y) = x \cdot y + x$ in $\mathsf{PRA}$.
2. Prove $0 \cdot x = 0$ in $\mathsf{PRA}$.
:::

::: exercise exr:hilp-new-rule {level=2}
We add one rule to the calculus of @sec:hilp-opening.

1. Let the new rule go from $t + u = v$ to $t = v$. Derive $0 = S0$.
2. Let the new rule be $t + u = u + t$, without a premise. Show that $0 = S0$ still has no derivation. Do we get new equations?
:::

::: exercise exr:hilp-associative {level=2}
Prove $(x + y) + z = x + (y + z)$ in $\mathsf{PRA}$. Say what the induction formula is and which variables stay fixed.
:::

::: exercise exr:hilp-trichotomy {level=2}
The difference has the equations $\operatorname{pred}(0) = 0$, $\operatorname{pred}(S(x)) = x$, $x \mathbin{\dot -} 0 = x$ and $x \mathbin{\dot -} S(y) = \operatorname{pred}(x \mathbin{\dot -} y)$. Recall that $x < y$ means $y \mathbin{\dot -} x \ne 0$. Prove in $\mathsf{PRA}$, each time by induction on one variable for a formula without quantifiers:

1. $S(x) \mathbin{\dot -} S(y) = x \mathbin{\dot -} y$ and $(x + u) \mathbin{\dot -} x = u$;
2. $x \mathbin{\dot -} y = 0 \vee y + (x \mathbin{\dot -} y) = x$;
3. $x \mathbin{\dot -} y = 0 \rightarrow y = x + (y \mathbin{\dot -} x)$;
4. both $x \mathbin{\dot -} y = 0$ and $y \mathbin{\dot -} x = 0$ if and only if $x = y$;
5. exactly one of $x < y$, $x = y$, $y < x$ holds, and $x \mathbin{\dot -} y = 0$ if and only if $x < y$ or $x = y$.
:::

::: exercise exr:hilp-cases {level=2}
Let $A(\vec{x})$ be a formula of $\mathsf{PRA}$ without quantifiers, and let $f$ and $g$ be function signs. Find a function sign $h$ such that $\mathsf{PRA}$ proves
$$ ( A(\vec{x}) \rightarrow h(\vec{x}) = f(\vec{x}) ) \wedge ( \neg A(\vec{x}) \rightarrow h(\vec{x}) = g(\vec{x}) ) . $$
:::

::: exercise exr:hilp-twin-primes {level=2}
The twin prime conjecture says that there are infinitely many primes $y$ for which $y + 2$ is a prime too.

1. Write it as a sentence of $\mathcal{L}_A$ with the formula $\mathrm{Prime}$. Why is this sentence not of the form $\Pi_1$?
2. Suppose that somebody proves: for each $x$ there is such a $y$ with $x < y \le (x + 10) \cdot (x + 10)$. Which $\Pi_1$ sentence has then been proved?
3. Why does @prop:hilp-real-statements say nothing about a proof of the conjecture in set theory? What could be wrong, if set theory is consistent and proves it?
:::

::: exercise exr:hilp-from-lob {level=2}
The theorem of Löb (@thm:ginc-lob) says: if $T \vdash \Box_T A \rightarrow A$, then $T \vdash A$, for the theories $T$ of F5 that contain $\mathsf{PA}$. Derive from it that such a theory does not prove $\mathrm{Con}_T$ if it is consistent.
:::

::: exercise exr:hilp-compose {level=2}
Let $\iota$ be an interpretation of $S$ in $T$ with the domain $\delta$, and let $\kappa$ be an interpretation of $T$ in $U$ with the domain $\varepsilon$. The language of each of these theories has finitely many signs.

1. Define an interpretation of $S$ in $U$. What is its domain?
2. Show that $U$ proves the translation of each axiom of $S$.
3. Suppose that $\iota$ and $\kappa$ satisfy one of the conditions of @thm:hilp-relative. What does $\mathsf{PRA}$ prove about $S$ and $U$?
:::

::: exercise exr:hilp-finite-extension {level=2}
Let $T$ be a consistent theory and let $A$ be a sentence of its language.

1. Show: if $T$ does not prove $A$, then $T$ with the axiom $\neg A$ is consistent.
2. Let $A$ be independent of $T$: $T$ proves neither $A$ nor $\neg A$. Conclude that $T$ has two consistent extensions by one axiom that contradict each other.
3. Find a consistent theory that contains $\mathsf{PA}$ and proves a false $\Sigma_1$ sentence. Why does this not contradict @prop:hilp-real-statements?
:::

::: exercise exr:hilp-bare-interpretation {level=3}
Let $\mathsf{PA}^{+}$ be $\mathsf{PA}$ with the axiom $\mathrm{Con}_{\mathsf{PA}}$. Let $\alpha_n$ be the sentence $0 = 1$ if $n$ codes a proof of $0 = 1$ in $\mathsf{PA}^{+}$, and the sentence $0 = 0$ if not. The theory $S$ has the axioms of $\mathsf{PA}$ and all $\alpha_n$.

1. Show that the axioms of $S$ have a primitive recursive list, and that $S$ has the same theorems as $\mathsf{PA}$. So the translation that changes nothing is an interpretation of $S$ in $\mathsf{PA}$.
2. Show that $\mathsf{PRA} \vdash \mathrm{Con}_S \rightarrow \mathrm{Con}_{\mathsf{PA}^{+}}$.
3. Conclude that $\mathsf{PRA}$ does not prove $\mathrm{Con}_{\mathsf{PA}} \rightarrow \mathrm{Con}_S$. Which condition of @thm:hilp-relative fails?
:::

::: exercise exr:hilp-strange-axioms {level=3}
Let $\alpha$ be a primitive recursive list of the axioms of $\mathsf{PA}$. Let $\mathrm{Ax}^{*}(y)$ say: "there is a number $n$ such that $y = \alpha(n)$ and no derivation of $0 = 1$ uses only the axioms $\alpha(0), \dots, \alpha(n)$."

1. Show that $\mathrm{Ax}^{*}(y)$ is true for exactly the codes of the axioms of $\mathsf{PA}$.
2. Let $\mathrm{Con}^{*}$ say that no derivation whose open assumptions all satisfy $\mathrm{Ax}^{*}$ ends with $0 = 1$. Show that $\mathsf{PA}$ proves $\mathrm{Con}^{*}$. You can use that $\mathsf{PA}$ proves that no derivation without open assumptions ends with $0 = 1$.
3. Why does this not contradict @thm:hilp-second?
:::

::: exercise exr:hilp-least-number {level=3}
Let $A(y)$ be a formula of $\mathsf{PRA}$ without quantifiers. It may contain more variables, which stay fixed. The function $b$ has the recursion $b(0) = 1$, and $b(S(z)) = 1$ if $b(z) = 1$ and $\neg A(z)$, and $b(S(z)) = 0$ otherwise.

1. Define a function $c$ such that, for $b(z) = 0$, the value $c(z)$ is the smallest $y$ with $A(y)$. Write its recursion.
2. Prove in $\mathsf{PRA}$: $b(z) = 1$, or $c(z) < z$ and $A(c(z))$ and $b(c(z)) = 1$.
3. Prove in $\mathsf{PRA}$: if $b(z) = 1$ and $v < z$, then $\neg A(v)$. Conclude that $b(z) = 1$ is equivalent to $\forall v < z \, \neg A(v)$.
4. Prove the least number principle in $\mathsf{PRA}$: $A(z) \rightarrow \exists y \, ( A(y) \wedge \forall v < y \, \neg A(v) )$.
:::

::: exercise exr:hilp-pi-one-reflection {level=4 source=zach2007}
Let $T$ contain $\mathsf{PRA}$ and have a primitive recursive list of axioms. This exercise proves what Hilbert said in 1928: a finitary proof of consistency makes ideal proofs of real statements finitary. Let $\theta(x)$ be a formula of $\mathsf{PRA}$ without quantifiers, and suppose that $T \vdash \theta^{\circ}(x)$.

1. Find a function $k$ such that $\mathsf{PRA}$ proves that $k(x)$ is a proof of $\theta^{\circ}(\dot{x})$ in $T$.
2. Show that $\mathsf{PRA}$ proves: if $\neg \theta(x)$, then $T$ has a proof of $\neg \theta^{\circ}(\dot{x})$.
3. Conclude that $\mathsf{PRA} \vdash \mathrm{Con}_T \rightarrow \theta(x)$.
4. Let $T$ be $\mathsf{PA}$ with the axiom $\neg \mathrm{Con}_{\mathsf{PA}}$. Give a $\Sigma_1$ sentence that $T$ proves and that $\mathsf{PRA}$ with the axiom $\mathrm{Con}_T$ does not prove. You can use that $\mathsf{PRA}$ and $\mathrm{Con}_T$ are true in the natural numbers.
:::

::: exercise exr:hilp-seven-signs {level=2 compute=true}
Write a program that lists the closed terms with at most $n$ signs and applies the rules of @sec:hilp-opening until no new equation between these terms appears. How many equations does it find for $n = 6$ and $n = 7$? Compare with the number of pairs of terms that have the same number of signs $S$.
:::

::: exercise exr:hilp-lean-invariant {level=3 lean=true}
Write the calculus of @sec:hilp-opening in Lean: an inductive type `Tm` of closed terms, and an inductive family `Der : Tm → Tm → Prop` with one constructor for each of the eight rules. Define the number of signs $S$ of a term, prove that a derivable equation has the same number on both sides, and conclude that `Der zero (succ zero)` is false.
:::
