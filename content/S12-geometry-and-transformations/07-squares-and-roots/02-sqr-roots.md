---
title: The square root
---

The side of a square of area 49 is 7, because $7^2 = 49$. The number $-7$ also has the square 49, but a side cannot be negative. So from the two numbers with the square 49, we choose the one that is not negative.

::: definition def:sqr-root (Square root)
Let $a \ge 0$. The **square root** of $a$ is the number that is 0 or positive and whose square is $a$. We write it $\sqrt{a}$. So $\sqrt{a} \ge 0$ and $\left(\sqrt{a}\right)^2 = a$.
:::

The sign $\sqrt{\phantom{a}}$ is the radical sign, and you read $\sqrt{a}$ as "the square root of $a$" or "root $a$". So $\sqrt{49} = 7$, $\sqrt{1} = 1$ and $\sqrt{0} = 0$. For each answer, check two things. The answer is not negative, and its square is the number under the sign.

::: example ex:sqr-roots (Square roots of fractions and decimals)
$\sqrt{\frac{9}{16}} = \frac{3}{4}$, because $\frac{3}{4} \ge 0$ and $\left(\frac{3}{4}\right)^2 = \frac{9}{16}$. In the same way $\sqrt{0.25} = 0.5$, $\sqrt{1.44} = 1.2$, $\sqrt{400} = 20$ and $\sqrt{0.0009} = 0.03$.
:::

If you want the negative number with the square 49, write $-\sqrt{49} = -7$. The sign $\sqrt{\phantom{a}}$ never gives a negative number by itself.

::: pitfall pit:sqr-plus-minus (The root of 9 is not "plus or minus 3")
The equation $x^2 = 9$ has two solutions, $3$ and $-3$. But $\sqrt{9}$ is one number, $3$. When you write $\sqrt{9} = -3$, the left side is 0 or positive and the right side is negative, so the sentence is false.
:::

What about $\sqrt{-4}$? By @prop:sqr-square-nonneg, no number has a negative square. So $\sqrt{a}$ has no meaning for $a < 0$ among the numbers of this book.

## Exactly one root

The definition says "the number", not "a number". This is a claim: for each $a \ge 0$, there is a number that is 0 or positive with the square $a$, and there is only one. We must prove it.

::: theorem thm:sqr-one-root (One square root)
For each number $a \ge 0$, there is exactly one number $x \ge 0$ with $x^2 = a$.
:::

::: proof
First, there is at most one such number. Take two different numbers $x \ge 0$ and $y \ge 0$, and call the smaller one $x$. Then $0 \le x < y$, and by @prop:sqr-order, $x^2 < y^2$. So $x^2$ and $y^2$ are not equal, and they cannot both be $a$.

Next, there is at least one such number. Draw a square of area $a$. Its side is a length, so its side is a number $x \ge 0$, and $x^2 = a$.
:::

The second part of the proof takes a fact from geometry: a square of each area exists, and its side has a length. @fig:sqr-exists shows the same fact with the graph of $y = x^2$. As $x$ goes from 0 to 8, the curve rises with no gaps from 0 to 64. So the curve crosses the line at the height 40 at some point. The first part of the proof says that it crosses this line only once. A later book proves the fact "with no gaps" from the properties of the number line.

::: figure fig:sqr-exists {fig=s12-sqr-exists width=0.6}
The curve $y = x^2$ for $x \ge 0$ rises with no gaps. It meets the line $y = 40$ at one point. This point lies over $\sqrt{40}$, a number between 6 and 7.
:::

The proof does not say that $\sqrt{a}$ is a whole number or a fraction. Often it is neither. Chapter 8 proves that $\sqrt{2}$ is not a fraction (@thm:irr-root-two).

## Squaring and taking the root

Squaring and taking the root undo each other, but only for numbers that are 0 or positive. @fig:sqr-machine shows two machines in a row. In (a), 7 goes into the squaring machine and 49 comes out. The root machine takes 49 back to 7. In (b), $-7$ goes in and 49 comes out, but the root machine gives 7, not $-7$.

::: figure fig:sqr-machine {fig=s12-sqr-machine width=0.95}
The first machine squares and the second takes the square root. (a) Start with 7, and 7 comes back. (b) Start with $-7$, and 7 comes out, not $-7$.
:::

So $\left(\sqrt{a}\right)^2 = a$ for every $a \ge 0$, and $\sqrt{x^2} = x$ for every $x \ge 0$. For a negative $x$, the root of $x^2$ is the opposite of $x$. The absolute value puts both cases into one formula.

::: proposition prop:sqr-root-abs (The root of a square)
For every number $x$, $\sqrt{x^2} = |x|$.
:::

::: proof
The number $|x|$ is 0 or positive. Its square is $x^2$. For $x \ge 0$, this is true because $|x| = x$. For $x < 0$, it is true because $|x| = -x$ and $(-x)^2 = x^2$. So $|x|$ is a number that is 0 or positive with the square $x^2$. By @thm:sqr-one-root, there is only one such number, and it is $\sqrt{x^2}$. So $\sqrt{x^2} = |x|$.
:::

The proof shows how to use @thm:sqr-one-root. To prove that $\sqrt{a} = b$, show that $b \ge 0$ and $b^2 = a$. Then $b$ must be the root. @fig:sqr-abs shows the graph of $y = \sqrt{x^2}$. It is the V of $y = |x|$, and it agrees with the line $y = x$ only on the right of 0.

::: figure fig:sqr-abs {fig=s12-sqr-abs width=0.55}
The graph of $y = \sqrt{x^2}$ is the graph of $y = |x|$. At $x = -3$ the value is 3. The dashed line $y = x$ goes below it on the left of 0.
:::

::: pitfall pit:sqr-root-square (The root of x squared is not always x)
The formula $\sqrt{x^2} = x$ is false for negative $x$. For $x = -5$, the left side is $\sqrt{25} = 5$, and the right side is $-5$. Write $\sqrt{x^2} = |x|$, or write $\sqrt{x^2} = x$ only after you know that $x \ge 0$.
:::

::: check chk:sqr-roots
1. Find $\sqrt{81}$, $\sqrt{\frac{4}{25}}$, $\sqrt{0.36}$ and $\sqrt{900}$.
2. Find $\sqrt{(-8)^2}$ and $\left(\sqrt{8}\right)^2$.
3. A learner says that $\sqrt{16} = -4$, because $(-4)^2 = 16$. What is wrong?
4. Does $\sqrt{-9}$ have a meaning? Explain.
:::
