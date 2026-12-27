---
title: Two answers to one question
---

Are there irrational numbers $a$ and $b$ such that $a^b$ is rational? Try it before you read on. You may use that $\sqrt 2$ is irrational.

Here is a proof that there are such numbers. Look at $c = \sqrt 2^{\sqrt 2}$. If $c$ is rational, take $a = b = \sqrt 2$. If $c$ is irrational, take $a = c$ and $b = \sqrt 2$, since then
$$ a^b = \bigl(\sqrt 2^{\sqrt 2}\bigr)^{\sqrt 2} = \sqrt 2^{\sqrt 2 \cdot \sqrt 2} = \sqrt 2^{\,2} = 2. $$
In both cases we have two irrational numbers with a rational power.

The proof is correct, and it does not say which pair is right. But it does not leave us with nothing. It names two pairs, $(\sqrt 2, \sqrt 2)$ and $(\sqrt 2^{\sqrt 2}, \sqrt 2)$, and it shows that one of the two has the property. @fig:focl-opening shows the two cases.

::: figure fig:focl-opening {fig=f13-focl-opening width=1.0}
The two cases of the proof. The first case names the pair $(\sqrt 2, \sqrt 2)$ and the second the pair $(\sqrt 2^{\sqrt 2}, \sqrt 2)$. In the row of each case, the marked pair is a pair of irrational numbers with a rational power. In the first case the power of the second pair is rational too, but its first number is rational.
:::

## What the proof uses

Take away everything that the proof does not use. Let $s$ be a constant for $\sqrt 2$, let $p$ be a function symbol with $p(x, y)$ for $x^y$, and let $Q(x)$ say that $x$ is rational. The proof uses two facts about these symbols:
$$ \neg Q(s), \qquad Q(p(p(s, s), s)). $$
It proves the sentence $\exists x \, \exists y \, E(x, y)$, where $E(x, y)$ is the formula $\neg Q(x) \wedge \neg Q(y) \wedge Q(p(x, y))$. The two pairs are pairs of terms, $(s, s)$ and $(p(s, s), s)$. Under the two facts, $E(s, s)$ says the same as $Q(p(s, s))$, and $E(p(s, s), s)$ says the same as $\neg Q(p(s, s))$. So
$$ E(s, s) \vee E(p(s, s), s) $$ {#eq:focl-two-pairs}
follows from the two facts by a truth table with one free entry. No quantifier is left in it, and no property of the real numbers is needed.

No single pair of terms can replace the two. To see this, build structures from the terms: the universe is the set of all terms made from $s$ and $p$, and each term stands for itself. In the first structure, $Q$ holds for $p(p(s, s), s)$ only. The two facts are true, and $E(t, u)$ is true only if $p(t, u)$ is the term $p(p(s, s), s)$, so only for the pair $(p(s, s), s)$. In the second structure, $Q$ holds for each term that begins with $p$. The two facts are true again, and $E(t, u)$ needs $\neg Q(t)$ and $\neg Q(u)$, so $t = u = s$. A pair that is right in both structures does not exist. The proof could not give one answer, since its two facts do not decide which answer is right.

(For the real numbers the question is decided. A theorem of Gelfond and Schneider says that $\sqrt 2^{\sqrt 2}$ is irrational, and even transcendental [@gelfond1934]. So the second pair is right and the first is not. The proof of that theorem is much harder than the proof above.)

## The question of this chapter

Does each proof of an existence statement leave a finite list of candidates? The proof above was short, and we could read the list from it. A longer proof can use lemmas. It may prove $\forall x \, B(x)$ first and use $B(t)$ for a term $t$ that comes from another part of the proof. Then the list is not visible.

The plan is to remove such detours. In @sec:focl-calculus we choose a calculus in which a detour is one rule, the cut. In @sec:focl-elimination we remove the cuts and pay for it with a larger derivation. After that each term of the list stands in the derivation, and @sec:focl-herbrand reads it off. This is the theorem of Herbrand.

The answer needs two conditions. The hypotheses of the proof must be universal statements, as the two facts above are. A hypothesis such as $\exists x \, P(x)$ gives an object without a name, and then no term need be right. And the statement that we prove must have the form $\exists x \, A$ where $A$ has no quantifiers. For $\exists x \, \forall y \, A$ the list has another form, which @sec:focl-skolem finds.

::: check chk:focl-opening
1. Which two cases does the proof of the opening question distinguish? Which formula without quantifiers does it use as a case?
2. Let $c$ be a constant and $f$ a function symbol. Find a finite list of terms $t$ such that in each structure $P(t) \to P(f(t))$ is true for one of them. Is one term enough?
3. In each structure in which $\exists x \, P(x)$ is true, there is an element with the property $P$. Why does no closed term $t$ of the language $\{c, f, P\}$ satisfy $P(t)$ in all these structures?
:::
