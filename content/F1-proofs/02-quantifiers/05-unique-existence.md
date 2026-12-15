---
title: Unique existence
---

The equation $2x + 1 = 7$ has a solution in $\mathbb{R}$, namely $x = 3$. It has more than that: it has exactly one solution. The equation $x^2 = 4$ also has a solution in $\mathbb{R}$, but it has two. Mathematics often needs to say "exactly one", for instance when it speaks of "the" solution of an equation or "the" largest element. The two quantifiers of @sec:for-all-there-exists can say it.

::: definition def:unique-existence (Unique existence)
Let $P(x)$ be a predicate on a domain $D$. The statement $\exists! \, x \, P(x)$, read "there exists exactly one $x$ with $P(x)$", means
$$ \exists x \, \bigl( P(x) \wedge \forall y \, (P(y) \Rightarrow y = x) \bigr) . $$
It is true when the truth set of $P$ has exactly one object. We call this statement the **unique existence** of an $x$ with $P(x)$.
:::

::: lean def:unique-existence
:::

The definition has two parts. The witness $x$ has the property $P$, and each $y$ with the property $P$ is equal to $x$. So there is one object with the property, and no second one. @fig:quant-unique-point shows the three cases that can occur for a truth set: no object, exactly one object, and more than one.

::: figure fig:quant-unique-point {fig=f1-unique-point width=1}
Three predicates on the number line, with their truth sets marked. (a) $x^2 = -1$: no point, so $\exists$ and $\exists!$ fail. (b) $2x + 1 = 7$: exactly one point, so $\exists!$ holds. (c) $x^2 = 4$: two points, so $\exists$ holds and $\exists!$ fails.
:::

## Existence and uniqueness

A proof of $\exists! \, x \, P(x)$ has two steps, and it is best to write them apart.

1. Existence: find an $a$ with $P(a)$.
2. Uniqueness: assume that $P(b)$ and $P(c)$ are both true, and prove that $b = c$.

The second step uses a second form of the definition: $\exists! \, x \, P(x)$ has the same truth value as
$$ \exists x \, P(x) \; \wedge \; \forall b \, \forall c \, \bigl( P(b) \wedge P(c) \Rightarrow b = c \bigr) . $$
The first part says that there is at least one object with the property. The second part says that two objects with the property are always the same object, so there is at most one. You prove that the two forms agree in @exr:quant-unique-forms.

::: example ex:quant-unique-linear (Exactly one solution)
We prove $\exists! \, x \in \mathbb{R}, \; 2x + 1 = 7$.

1. Existence: $x = 3$ gives $2 \cdot 3 + 1 = 7$.
2. Uniqueness: assume $2b + 1 = 7$ and $2c + 1 = 7$. Then $2b + 1 = 2c + 1$, so $2b = 2c$, and so $b = c$.

So the equation has exactly one real solution.
:::

::: example ex:quant-unique-domain (The domain decides again)
The statement $\exists! \, x \in \mathbb{R}, \; x^2 = 4$ is false, since 2 and $-2$ are two different solutions. The statement $\exists! \, x \in \mathbb{N}, \; x^2 = 4$ is true. Existence: $2^2 = 4$. Uniqueness: if $b^2 = 4$ and $c^2 = 4$ with $b, c \ge 0$, then $(b - c)(b + c) = b^2 - c^2 = 0$. So $b = c$, or $b + c = 0$, and in the second case $b = c = 0$, since neither is negative.
:::

## Not exactly one

The negation of $\exists! \, x \, P(x)$ follows from the second form and the rules of this chapter. It says: there is no $x$ with $P(x)$, or there are two different objects $b \ne c$ with $P(b)$ and $P(c)$. These are the panels (a) and (c) of @fig:quant-unique-point. So to show that an equation does not have exactly one solution, you show that it has no solution, or you find two.

Uniqueness without existence is a common statement too. "There is at most one $x$ with $P(x)$" is the second part of the second form, without the first part: $\forall b \, \forall c, \; P(b) \wedge P(c) \Rightarrow b = c$. It is true when the truth set is empty, as in panel (a).

::: pitfall pit:quant-uniqueness-one-solution (Uniqueness is not a second example)
To prove uniqueness, it is not enough to check that a second guess fails. That $x = 4$ does not solve $2x + 1 = 7$ says nothing about $x = 3.5$ or $x = \pi$. You must take two arbitrary solutions $b$ and $c$, with no values assumed, and prove $b = c$.
:::

::: check chk:quant-unique
1. Prove $\exists! \, x \in \mathbb{R}, \; 5x - 2 = 13$.
2. Is $\exists! \, x \in \mathbb{Z}, \; x^2 < 1$ true? And $\exists! \, x \in \mathbb{Z}, \; x^2 < 2$?
3. Write in words what it means that $\exists! \, n \in \mathbb{N}, \; P(n)$ is false.
:::
