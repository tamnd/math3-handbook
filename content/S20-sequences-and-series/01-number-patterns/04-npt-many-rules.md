---
title: "Many rules fit the same start"
---

A puzzle asks: what is the next term of $1, 2, 4, \dots$? Ana says 8, because each term is twice the term before it. Minh says 7, because the steps are $+1$ and $+2$, so the next step is $+3$. Who is right?

## Two answers to one puzzle

Both rules are good rules. Ana's rule is $a_n = 2^{n-1}$. It continues $1, 2, 4, 8, 16, 32$. Minh's rule adds $1, 2, 3, \dots$ in turn. Its second differences are all 1, so by @thm:npt-second its formula is quadratic, and from the first three terms we find $b_n = \frac{n^2 - n + 2}{2}$. It continues $1, 2, 4, 7, 11, 16$. The two rules agree at $n = 1, 2, 3$ and part after that (@fig:npt-forks).

::: figure fig:npt-forks {fig=s20-npt-forks width=0.62}
Two rules with the same first three terms $1, 2, 4$. Doubling continues with 8, 16 and 32. Adding $1, 2, 3, \dots$ continues with 7, 11 and 16.
:::

The three terms do not decide between Ana and Minh. The puzzle has more than one answer, and in fact it has as many answers as we like.

## The next term can be any number

::: proposition prop:npt-any-next (The next term is free)
Let $f(n)$ be a formula, let $k \ge 1$ be a whole number, and let $c$ be any number. There is a formula $g(n)$ with $g(n) = f(n)$ for $n = 1, 2, \dots, k$ and with $g(k + 1) = c$.
:::

::: proof
Let $t$ be a number that we choose below, and let
$$ g(n) = f(n) + t\,(n - 1)(n - 2)\cdots(n - k). $$
For $n = 1, 2, \dots, k$, one of the factors $n - 1, \dots, n - k$ is 0. So the product is 0, and $g(n) = f(n)$.

For $n = k + 1$ the factors are $k, k - 1, \dots, 1$, and their product is $k! = 1 \cdot 2 \cdots k$. So $g(k + 1) = f(k + 1) + t \cdot k!$. We choose $t = \frac{c - f(k + 1)}{k!}$, and then $g(k + 1) = c$.
:::

The added product is 0 at the first $k$ positions, so it does not change the start. After that it is not 0, and it moves the terms. @fig:npt-wiggle shows this for $f(n) = 2n$ and $k = 3$.

::: figure fig:npt-wiggle {fig=s20-npt-wiggle width=0.55}
The sequences $2n$ and $2n + (n - 1)(n - 2)(n - 3)$. Both start $2, 4, 6$. At $n = 4$ the first gives 8 and the second gives 14.
:::

::: example ex:npt-odd-then
Find a formula whose first four terms are $1, 3, 5, 7$ and whose fifth term is 100.

Start from $f(n) = 2n - 1$, with $f(5) = 9$. We need $t \cdot 4! = 100 - 9$, so $t = \frac{91}{24}$. The formula
$$ g(n) = 2n - 1 + \frac{91}{24}(n - 1)(n - 2)(n - 3)(n - 4) $$
gives $1, 3, 5, 7$ and then $9 + \frac{91}{24} \cdot 24 = 100$.
:::

S17 gives a second proof. Take the $k + 1$ points $(1, a_1), \dots, (k, a_k)$ and $(k + 1, c)$. By @thm:rft-interpolation there is exactly one [[interpolating-polynomial]] through them, and its values at $1, 2, \dots, k + 1$ are the terms we want. @pit:rft-next-term of S17 makes the same point with the powers of 2.

So a puzzle "find the next term" never has only one correct answer. It asks for the rule that is the simplest, and "simplest" is a matter of taste, not of proof. A good answer gives the rule, and not only the next number.

## The regions of a circle

Here is a pattern from geometry that looks sure and fails. Put $n$ points on a circle, and join each pair of points by a straight chord. Place the points so that no three chords pass through one point inside the circle. Then count the regions into which the chords cut the disc.

One point gives 1 region, and two points give 2 regions. With 3, 4 and 5 points, @fig:npt-circles shows 4, 8 and 16 regions. The counts $1, 2, 4, 8, 16$ are the powers of 2, and most readers guess 32 for six points. But six points give 31 regions. The rule "the count doubles" is false, and the circle with six points is a [[counterexample]] to it.

::: figure fig:npt-circles {fig=s20-npt-circles width=1}
Points on a circle and all the chords between them. No three chords meet in one point. With 3, 4, 5 and 6 points there are 4, 8, 16 and 31 regions.
:::

The true count has a formula. Each chord and each crossing of two chords adds one region, and this gives
$$ r_n = \frac{n^4 - 6n^3 + 23n^2 - 18n + 24}{24}. $$
Its values for $n = 1, \dots, 6$ are $1, 2, 4, 8, 16, 31$. It is a polynomial of degree 4 in $n$, and it agrees with $2^{n-1}$ at five positions. By @thm:rft-interpolation, it is the polynomial of @pit:rft-next-term with $n - 1$ in place of $x$. Chapter 8 returns to patterns of this kind.

::: pitfall pit:npt-few-terms (A table is not a proof)
Lan checks a rule for the first five terms, and it fits each time. She writes "so the rule holds for all $n$". This is not a proof. The first terms fit many rules, and the circle shows that a rule can fit five terms and fail at the sixth. A proof needs a reason that holds for every $n$, as the chessboard colours of @sec:npt-differences give for the tiles.
:::

::: check chk:npt-many-rules
1. Give two rules that start $2, 4, \dots$ and differ at the third term.
2. Find a formula whose first three terms are $5, 5, 5$ and whose fourth term is 11.
3. Without the chords, how many regions does a circle with 1 point have? With 2 points and one chord?
4. Is the statement "every term of $1, 2, 4, 8, 16, 31, \dots$ is a power of 2" true? Give a reason.
:::
