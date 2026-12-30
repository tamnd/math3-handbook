---
title: Can we divide by ∂?
---

The Weyl algebra $A_1(k)$ is a domain (@thm:weya-simple). A commutative domain sits in its field of fractions, so we may hope for a division ring $D$ that contains $A_1(k)$. In $D$ the elements $x$ and $\partial$ have inverses, and $D$ contains $x^{-1} \partial$ and $\partial^{-1} x$. What is their sum?

## A common denominator

For numbers we write $\frac{a}{b} + \frac{c}{d} = \frac{ad + bc}{bd}$. This formula moves $b^{-1}$ past $c$ and $d^{-1}$ past $a$. In $D$ we cannot do that, since $x^{-1} \partial \neq \partial x^{-1}$. So we keep each denominator on the left of its numerator, and we look for one denominator for both fractions.

Suppose that $w = c x = d \partial$ is nonzero, with $c$ and $d$ in $A_1(k)$. Then $w^{-1} c x = 1$, so $x^{-1} = w^{-1} c$. In the same way $\partial^{-1} = w^{-1} d$. Hence
$$ x^{-1} \partial + \partial^{-1} x = w^{-1} c \partial + w^{-1} d x = w^{-1} (c \partial + d x) . $$ {#eq:oreq-sum-plan}
So the sum of two left fractions is a left fraction, as soon as the denominators have a nonzero common left multiple $c x = d \partial$.

In $A_1(k)$ we have $\partial x = x \partial + 1$ (@eq:weya-relations). So
$$ (x \partial - 1) x = x (\partial x) - x = x (x \partial + 1) - x = x^2 \partial . $$ {#eq:oreq-common-multiple}
Thus $w = x^2 \partial$ is a common left multiple, with $c = x \partial - 1$ and $d = x^2$, and @eq:oreq-sum-plan gives
$$ x^{-1} \partial + \partial^{-1} x = (x^2 \partial)^{-1} (x \partial^2 - \partial + x^3) . $$ {#eq:oreq-first-sum}
The left half of @fig:oreq-opening draws the identity. It is not the only one: our program finds also $\partial^2 x = (x \partial + 2) \partial$, and @sec:oreq-weyl-division-ring explains why such identities always exist.

This computation assumed that $D$ exists. @sec:oreq-localization builds rings of left fractions from such identities, with no division ring given in advance, and @sec:oreq-weyl-division-ring applies the construction to $A_1(k)$.

## Two letters with no common multiple

Now let $R = k\langle a, b \rangle$ be the free algebra on two letters (@def:talg-free-algebra). Its words form a basis. For $f \in R$, the product $f a$ is a combination of words that end in $a$, and $g b$ is a combination of words that end in $b$. No word ends in both letters. So $f a = g b$ forces $f a = 0 = g b$, and
$$ R a \cap R b = 0 . $$ {#eq:oreq-free-no-multiple}
This is the right half of @fig:oreq-opening.

What does @eq:oreq-free-no-multiple say about division rings? Suppose that $R$ lies in a division ring $D$. If $b a^{-1} = s^{-1} r$ with $r, s \in R$ and $s \neq 0$, then $s b = r a$ lies in $R a \cap R b$. So $s b = 0$, and $s = 0$, which is false. Hence $b a^{-1}$ is never a left fraction of elements of $R$. Such a $D$ may still exist: @sec:oreq-free-embeds builds one.

## The questions of the chapter

These two examples lead to the questions of this chapter.

1. Which sets of denominators give a ring of left fractions? The answer is the Ore condition with one more condition, reversibility (@sec:oreq-localization).
2. Which domains have a division ring of left fractions? Those in which any two nonzero elements have a nonzero common left multiple (@sec:oreq-ore-domains).
3. Which domains fail? Over a field, exactly those that hide a free algebra in a certain way (@sec:oreq-jategaonkar).
4. Can a domain that is not Ore sit inside a division ring? Yes (@sec:oreq-free-embeds). Can a domain sit in no division ring at all? Yes again (@sec:oreq-malcev).

::: check chk:oreq-opening

1. Check $\partial^2 x = (x \partial + 2) \partial$ in $A_1(k)$.
2. Write $x^{-1}$ and $\partial^{-1}$ as left fractions with the denominator $x^2 \partial$.
3. Find a nonzero common left multiple of $a b$ and $b$ in $k\langle a, b \rangle$.
:::
