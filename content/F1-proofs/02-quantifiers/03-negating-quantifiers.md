---
title: Negating quantified statements
---

A teacher says: "Every student passed the test." You know that this is not true. What do you know? Not that every student failed. You know only that at least one student did not pass. The negation of "every student passed" is "some student did not pass". In the same way, the negation of "some student got full marks" is not "some student did not get full marks". It is "no student got full marks", that is, "every student got less than full marks".

So a "not" in front of a quantifier changes "for all" to "there exists" and "there exists" to "for all", and it moves inside to the predicate. Here is the rule in symbols.

::: proposition prop:negate-forall (Negation of "for all")
Let $P(x)$ be a predicate on a domain $D$. Then $\neg \, \forall x \, P(x)$ and $\exists x \, \neg P(x)$ have the same truth value.
:::

::: proof
The statement $\forall x \, P(x)$ is false exactly when $P(a)$ is false for at least one object $a$ of $D$. That is the case exactly when $\neg P(a)$ is true for at least one $a$, which is the meaning of $\exists x \, \neg P(x)$.
:::

::: lean prop:negate-forall
:::

::: proposition prop:negate-exists (Negation of "there exists")
Let $P(x)$ be a predicate on a domain $D$. Then $\neg \, \exists x \, P(x)$ and $\forall x \, \neg P(x)$ have the same truth value.
:::

::: proof
The statement $\exists x \, P(x)$ is false exactly when there is no object $a$ of $D$ with $P(a)$ true. That is the case exactly when $P(a)$ is false for each $a$, that is, when $\neg P(a)$ is true for each $a$. This is the meaning of $\forall x \, \neg P(x)$.
:::

::: lean prop:negate-exists
:::

On the domain 1, 2, 3 the two propositions are De Morgan's laws of @prop:de-morgan-logic:
$$ \neg \bigl( P(1) \wedge P(2) \wedge P(3) \bigr) \equiv \neg P(1) \vee \neg P(2) \vee \neg P(3) , $$
and the same with "and" and "or" exchanged. So the swap rule is De Morgan's law for a long "and" and a long "or". @fig:quant-negation-swap draws it as a move of the sign $\neg$ from left to right, past each quantifier. At each step the quantifier changes.

::: figure fig:quant-negation-swap {fig=f1-negation-swap width=0.9}
The swap rule. The sign $\neg$ moves to the right past one quantifier at a time, and each quantifier that it passes changes: $\forall$ becomes $\exists$ and $\exists$ becomes $\forall$. At the end the sign stands before the predicate.
:::

## Negations in words

A negation is useful only when you can read it. Push the "not" as far in as it goes, and then say the result in plain words.

::: example ex:quant-negate-words (Negations of statements about numbers)
1. "Each prime number is odd." In symbols: $\forall n, \; n \text{ prime} \Rightarrow n \text{ odd}$. The negation is $\exists n, \; \neg(n \text{ prime} \Rightarrow n \text{ odd})$. By @ex:stmt-negate-implication, the negation of an implication is "the hypothesis and not the conclusion". So the negation is $\exists n, \; n \text{ prime} \wedge n \text{ even}$: "some prime number is even". This negation is true, and 2 is its witness. So the first statement is false.
2. "There is a largest natural number." In symbols: $\exists m \in \mathbb{N}, \; \forall n \in \mathbb{N}, \; n \le m$. The negation is $\forall m \in \mathbb{N}, \; \exists n \in \mathbb{N}, \; n > m$: "for each natural number there is a larger one". The negation is true: for each $m$, the number $m + 1$ is larger.
3. "Each real number $x > 0$ has a square root in $\mathbb{Q}$." The negation is "some real number $x > 0$ has no square root in $\mathbb{Q}$". Chapter 3 proves that $x = 2$ is such a number.
:::

In item 2 the sign $\neg$ passed two quantifiers, and both changed. That is the general rule: one swap for each quantifier. The predicate at the end is negated too, and with it each inequality: the negation of $n \le m$ is $n > m$.

## The condition stays

With a condition, such as in $\forall x > 0, \; P(x)$, the swap rule acts on the quantifier and on the predicate, but not on the condition. The statement $\forall x > 0, \; P(x)$ means $\forall x, \; x > 0 \Rightarrow P(x)$. Its negation is $\exists x, \; x > 0 \wedge \neg P(x)$, which is $\exists x > 0, \; \neg P(x)$. In the same way, the negation of $\exists x > 0, \; P(x)$ is $\forall x > 0, \; \neg P(x)$.

::: pitfall pit:quant-negate-condition (Do not negate the condition)
The negation of "for each $\varepsilon > 0$, $P(\varepsilon)$" is "for some $\varepsilon > 0$, not $P(\varepsilon)$". It is not "for some $\varepsilon \le 0$, not $P(\varepsilon)$". The condition $\varepsilon > 0$ tells you where the letter lives, and the negation does not move the letter to a new place.
:::

::: pitfall pit:quant-not-all (Not all is not none)
"Not all of the answers are right" is the negation of "all of the answers are right". It means that at least one answer is wrong. It does not mean that all of the answers are wrong. Everyday English blurs this: "all that glitters is not gold" means "not all that glitters is gold". In mathematics, write the "not" where it belongs, before or after the quantifier.
:::

::: check chk:quant-negation
1. Negate each statement, and push the "not" in as far as it goes. (a) $\forall x \in \mathbb{R}, \; x^2 > 0$. (b) $\exists n \in \mathbb{N}, \; n^2 = 2n$. (c) $\forall x > 0, \; \exists y > 0, \; y < x$.
2. Which statement of question 1 is true, its negation or the statement itself? Give a witness or a counterexample.
3. Negate "each student in the class has read at least one book by Tolstoy", in plain words.
:::
