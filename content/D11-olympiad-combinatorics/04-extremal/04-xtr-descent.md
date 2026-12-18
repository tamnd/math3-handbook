---
title: Infinite descent
---

The extremal principle has a form for statements about all natural numbers. Suppose that a statement fails for some $n$. The set of these counterexamples is a nonempty set of natural numbers, so it has a least element, a least counterexample. If we can show that every counterexample gives a smaller one, the least counterexample cannot exist, and the statement holds for every $n$. This is proof by induction in another dress. F1 Chapter 7 proves that the two methods are the same, through the well-ordering principle.

When the smaller counterexample is built from the larger one by a fixed rule, the rule could be applied again and again. It would give a falling sequence of natural numbers that never stops, which is impossible. This form of the argument is called infinite descent. P. de Fermat gave it this name in the seventeenth century, and used it for equations in whole numbers.

## The square root of 2 again

F1 Chapter 3 proves that $\sqrt{2}$ is irrational with even and odd numbers, and F1 Chapter 7 gives a second proof with a least denominator. We recall the second proof, since it is the model of this section.

Suppose that $\sqrt2 = a/b$ with positive integers $a$ and $b$, and take the least possible denominator $b$. Since $1 < \sqrt2 < 2$, we have $b < a < 2b$, so $0 < a - b < b$. Now $a^2 = 2b^2$, and
$$ (2b - a)^2 - 2(a - b)^2 = 4b^2 - 4ab + a^2 - 2a^2 + 4ab - 2b^2 = 2b^2 - a^2 = 0 . $$
So $\sqrt2 = (2b - a)/(a - b)$, a fraction with the smaller positive denominator $a - b$. This contradicts the choice of $b$.

The new fraction has a picture. A square of side $b$ has diagonal $a$. Mark off the side along the diagonal, and a smaller square appears, with side $a - b$ and diagonal $2b - a$. The same step applies to the small square, and to the next, for ever. As a descent, the proof says: from one fraction for $\sqrt2$ the rule makes another with a smaller positive denominator, so the denominators would fall for ever.

## The problem of 1988

::: example ex:xtr-imo1988 (IMO 1988, Problem 6)
Let $a$ and $b$ be positive integers such that $ab + 1$ divides $a^2 + b^2$. Show that
$$ \frac{a^2 + b^2}{ab + 1} $$
is the square of an integer.
:::

The problem is from the olympiad held in Canberra [@imo1988]. A small search shows what to expect. For $(a, b) = (2, 8)$ the quotient is $68/17 = 4$, and for $(8, 30)$ it is $964/241 = 4$. For $(3, 27)$ it is $738/82 = 9$. The squares come out every time, and the pairs seem to come in chains.

Fix the quotient $k$, so that
$$ a^2 + b^2 = k(ab + 1) , $$
and allow $a$ or $b$ to be 0. Think of the equation as a quadratic in $a$, with $b$ fixed: $a^2 - kb \cdot a + (b^2 - k) = 0$. If $a$ is one root, the other root is
$$ a' = kb - a = \frac{b^2 - k}{a} , $$
by the sum and the product of the roots. The first form shows that $a'$ is an integer. So $(a', b)$ is a new pair with the same $k$. Replacing $a$ by $a'$ is called a jump, and the method is often called Vieta jumping, after the formulas for the sum and product of roots. @fig:xtr-descent draws the jumps for $k = 4$.

::: figure fig:xtr-descent {fig=d11-xtr-descent}
The pairs with $a^2 + b^2 = 4(ab + 1)$ lie on two branches of a curve, which are mirror images in the line $a = b$. From $(30, 8)$ a jump keeps $b = 8$ and goes to $(2, 8)$. The two numbers are swapped to $(8, 2)$, and a second jump goes to $(0, 2)$. Then $k = 4 = 2^2$.
:::

::: proposition prop:xtr-imo1988 (The quotient is a square)
If $a$ and $b$ are positive integers and $k = (a^2 + b^2)/(ab + 1)$ is an integer, then $k$ is the square of an integer.
:::

::: proof
Fix $k$, and suppose that $k$ is not a square. Look at all pairs $(a, b)$ of natural numbers with $a^2 + b^2 = k(ab + 1)$. If $b = 0$ then $a^2 = k$, and if $a = 0$ then $b^2 = k$. So in every pair both numbers are positive. The pairs form a nonempty set, since the pair of the problem is one. Among them choose a pair with the least sum $a + b$, and by symmetry let $a \ge b$.

Let $a' = kb - a = (b^2 - k)/a$, the other root, an integer. We look at its sign.

- If $a' < 0$, then $a' b + 1 \le -b + 1 \le 0$, so $k(a'b + 1) \le 0$. But $(a', b)$ satisfies the equation, so $k(a'b + 1) = a'^2 + b^2 > 0$. This is impossible.
- If $a' = 0$, then $b^2 = k$, and $k$ is a square, against the assumption.
- So $a' > 0$, and $(a', b)$ is a pair of positive integers with the same $k$. Since $a \ge b$, we get $a' = (b^2 - k)/a < b^2/a \le a$. So $a' + b < a + b$, against the choice of the pair.

Each case gives a contradiction, so $k$ is a square.
:::

::: lean prop:xtr-imo1988
:::

The proof is a least counterexample: we chose the pair with the least sum among the pairs that would make $k$ a non-square. The same jump also gives the descent form. Start at any pair, jump the larger number down, and repeat. The sum falls at each jump, so the jumps stop, and by the cases of the proof they stop only when one number is 0 and the other is $\sqrt k$. For $(30, 8)$ the descent ends at $(0, 2)$, as @fig:xtr-descent shows. Run backwards, the jumps climb from $(\sqrt k, 0)$ or $(0, \sqrt k)$ and give every pair with quotient $k$.

## How descent goes wrong

A descent must fall in a set with no infinite falling sequence. The proof above measured the pair by $a + b$, a positive integer, and that is enough. A descent that falls in the positive rational numbers proves nothing, since $1, \frac12, \frac14, \dots$ never stops. The proof also had to rule out the case $a' < 0$, where the new pair would leave the set. A descent step must stay inside the set of counterexamples.

::: check chk:xtr-descent
1. Check that $(3, 27)$ and $(27, 240)$ satisfy $a^2 + b^2 = 9(ab + 1)$, and run the descent from $(27, 240)$.
2. For $k = 1$, find all pairs of natural numbers with $a^2 + b^2 = ab + 1$.
3. In the proof of @prop:xtr-imo1988, where did we use that $a \ge b$?
:::
