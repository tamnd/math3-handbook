---
title: Proof by contradiction
---

A detective has two suspects. She assumes that the first one did it, and then she finds that he was in another town at the time. The assumption leads to something impossible, so she drops it. Mathematics uses the same move, with a strict rule: the impossible thing must be a statement that is false, such as $0 = 1$, or a statement together with its negation.

A **proof by contradiction** of a statement $P$ assumes $\neg P$ and derives a false statement from it. Then $\neg P$ cannot be true, so $P$ is true. In the language of Chapter 1: if $\neg P \Rightarrow F$ is true and $F$ is false, then $\neg P$ is false, by modus tollens.

To prove "if $P$, then $Q$" by contradiction, you assume $P$ and $\neg Q$ together, as in @fig:pf-proof-shapes (c). The negation of an implication is "$P$ and not $Q$", so this is the same rule.

::: example ex:pf-no-largest (No largest integer)
Claim: there is no largest integer.

Proof. Suppose that there is a largest integer $N$. Then $N \ge n$ for each integer $n$. Now $N + 1$ is an integer, so $N \ge N + 1$, and so $0 \ge 1$. That is false. So there is no largest integer.
:::

## Rational and irrational numbers

You know fractions from school. Here is the definition that we use in proofs.

::: definition def:pf-rational (Rational and irrational numbers)
A real number $x$ is a **rational number** if there are integers $p$ and $q$ with $q \ne 0$ and $x = \frac{p}{q}$. A real number that is not rational is an **irrational number**. We write $\mathbb{Q}$ for the set of the rational numbers.
:::

::: lean def:pf-rational
:::

So $\frac34$, $-5 = \frac{-5}{1}$ and $0.125 = \frac18$ are rational. One rational number has many forms: $\frac34 = \frac68 = \frac{-9}{-12}$. If $p$ and $q$ are both even, then we can cancel a 2 from both of them. The new denominator is half of the old one, so after some steps the cancelling stops. Then $p$ and $q$ are not both even. So each rational number is $\frac{p}{q}$ with integers $p$ and $q$ that are not both even.

Are there real numbers that are not rational? Draw a square with side 1, as in @fig:pf-square-diagonal. By the theorem of Pythagoras its diagonal $d$ has $d^2 = 1^2 + 1^2 = 2$. So $d = \sqrt2$. The second panel shows the same fact without Pythagoras: the square on the diagonal is made of four halves of the unit square.

::: figure fig:pf-square-diagonal {fig=f1-square-diagonal width=0.8}
(a) The unit square and its diagonal $d$. (b) The square on the diagonal is made of four triangles, each half of the unit square, so its area is $d^2 = 2$.
:::

::: theorem thm:no-rational-square-two (No rational square root of 2)
There is no rational number $x$ with $x^2 = 2$. So $\sqrt2$ is irrational.
:::

::: proof
Suppose, for a contradiction, that $x$ is rational and $x^2 = 2$. Write $x = \frac{p}{q}$ with integers $p$ and $q$, $q \ne 0$, that are not both even. Then $\frac{p^2}{q^2} = 2$, so
$$ p^2 = 2q^2 . $$
So $p^2$ is even. By @prop:square-even-iff, $p$ is even, say $p = 2k$ for an integer $k$. Then $4k^2 = 2q^2$, so $q^2 = 2k^2$. So $q^2$ is even, and by @prop:square-even-iff again $q$ is even. Now $p$ and $q$ are both even. This contradicts the choice of $p$ and $q$. So no rational $x$ has $x^2 = 2$.
:::

::: lean thm:no-rational-square-two
:::

Look at the shape of the proof. It needed a fact about all fractions: no fraction equals $\sqrt2$. A direct proof would have to check each fraction, which is impossible. The proof by contradiction takes one fraction, a general one, and shows that it cannot exist.

## A second proof, by descent

The Greeks had a proof with a picture. Suppose that $\sqrt2 = \frac{c}{a}$ with positive integers $a$ and $c$. Then there is an isosceles right triangle with legs $a$ and hypotenuse $c$, both whole numbers. Among all such triangles, take one with the smallest leg $a$.

Now fold the triangle as in @fig:pf-descent. Mark the point $D$ on the hypotenuse with $BD = a$, and draw the line at $D$ at a right angle to the hypotenuse. It cuts off a smaller isosceles right triangle $ADE$, with legs $c - a$ and hypotenuse $2a - c$.

::: figure fig:pf-descent {fig=f1-sqrt2-descent width=0.6}
The descent. If the large triangle has whole sides $a$ and $c$, then the shaded triangle has whole sides $c - a$ and $2a - c$, and it is smaller. This cannot go on forever.
:::

We check the claim with algebra, from $c^2 = 2a^2$. The new triangle is isosceles and right if $(2a - c)^2 = 2(c - a)^2$. The left side is $4a^2 - 4ac + c^2 = 6a^2 - 4ac$. The right side is $2c^2 - 4ac + 2a^2 = 6a^2 - 4ac$. They are equal. Since $1 < \sqrt2 < 2$, we have $a < c < 2a$, so the new leg $c - a$ is a positive integer smaller than $a$. This contradicts the choice of $a$ as the smallest leg.

So there is no such triangle, and $\sqrt2$ is not $\frac{c}{a}$. A proof of this kind is a proof by descent: from one example it makes a smaller one, and whole numbers cannot get smaller forever.

::: pitfall pit:pf-hidden-direct (A direct proof in disguise)
Some proofs say "suppose not $Q$", then prove $Q$ directly without using the assumption, and then say "contradiction". The assumption did no work. Delete it, and you have a shorter direct proof. Use contradiction when the assumption $\neg Q$ gives you something to work with.
:::

::: check chk:pf-contradiction
1. Prove by contradiction that there is no smallest positive rational number.
2. In the proof of @thm:no-rational-square-two, where does the proof use that $p$ and $q$ are not both even?
3. Which step of the proof fails if you try to prove in the same way that $\sqrt4$ is irrational?
:::
