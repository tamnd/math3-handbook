---
title: Proofs by induction
---

A school teacher once asked a class to add the numbers from 1 to 100, to keep the class busy. A boy of nine, Carl Friedrich Gauss, wrote the answer 5050 at once. The story is told in many forms, and one way to get the answer is a picture. Build a staircase with columns of $1, 2, \dots, n$ squares. A second copy of it, turned upside down, fits on top of the first, and the two make a rectangle of $n$ by $n + 1$ squares, as in @fig:gauss-staircase. So twice the sum is $n(n + 1)$, and for $n = 100$ the sum is $100 \cdot 101 / 2 = 5050$.

::: figure fig:gauss-staircase {fig=f1-gauss-staircase width=0.4}
For $n = 5$: the shaded staircase has $1 + 2 + 3 + 4 + 5$ squares, and the white one is the same staircase upside down. Together they fill a rectangle of $5 \cdot 6 = 30$ squares, so $1 + 2 + 3 + 4 + 5 = 15$.
:::

The picture convinces, but it shows one value of $n$. Induction turns it into a proof for every $n$. This section proves formulas for sums, then inequalities, then divisibility facts and a fact about tilings, and it ends with a template for writing such proofs.

## Sums

::: proposition prop:gauss-sum (The sum of the first n numbers)
For each $n \geq 1$,
$$ 1 + 2 + \dots + n = \frac{n(n + 1)}{2} . $$
:::

::: proof
We use induction from $n = 1$ (@cor:ind-start-at-m). Let $P(n)$ be the equation of the proposition.

Base case. For $n = 1$ the left side is 1 and the right side is $1 \cdot 2 / 2 = 1$.

Inductive step. Let $k \geq 1$, and assume $1 + 2 + \dots + k = k(k + 1)/2$. Add $k + 1$ to both sides:
$$ 1 + 2 + \dots + k + (k + 1) = \frac{k(k + 1)}{2} + (k + 1) = \frac{k(k + 1) + 2(k + 1)}{2} = \frac{(k + 1)(k + 2)}{2} . $$
This is $P(k + 1)$. By induction, $P(n)$ holds for each $n \geq 1$.
:::

::: lean prop:gauss-sum
:::

The inductive step has a pattern that returns in most proofs about sums. The sum up to $k + 1$ is the sum up to $k$ plus one more term. The induction hypothesis replaces the sum up to $k$ by its formula, and then algebra brings the result into the form of the formula for $k + 1$. Write the target $P(k + 1)$ down before you start the algebra, so that you know where the algebra must arrive.

::: example ex:ind-odd-sum (The sum of the odd numbers)
We prove the pattern of @sec:natural-numbers: for each $n \geq 1$,
$$ 1 + 3 + 5 + \dots + (2n - 1) = n^2 . $$
Base case: for $n = 1$ both sides are 1. Inductive step: let $k \geq 1$ and assume $1 + 3 + \dots + (2k - 1) = k^2$. The next odd number is $2(k + 1) - 1 = 2k + 1$, and
$$ 1 + 3 + \dots + (2k - 1) + (2k + 1) = k^2 + 2k + 1 = (k + 1)^2 . $$
This is the claim for $k + 1$. @fig:odd-squares shows the step: the odd number $2k + 1$ is an L-shape that turns a square of side $k$ into a square of side $k + 1$.
:::

::: figure fig:odd-squares {fig=f1-odd-squares width=0.38}
The odd numbers as L-shapes. The L-shape with $2k + 1$ squares wraps a $k$ by $k$ square into a $(k + 1)$ by $(k + 1)$ square, so $1 + 3 + 5 + 7 + 9 = 5^2$.
:::

The next sum is the one behind compound interest, repeating decimals and the halving of a distance again and again.

::: proposition prop:finite-geometric-sum (The finite geometric sum)
Let $r$ be a real number with $r \neq 1$. For each $n \in \mathbb{N}$,
$$ 1 + r + r^2 + \dots + r^n = \frac{r^{n+1} - 1}{r - 1} . $$
:::

::: proof
Base case. For $n = 0$ the left side is $1$, and the right side is $(r - 1)/(r - 1) = 1$, since $r \neq 1$.

Inductive step. Let $k \in \mathbb{N}$, and assume the formula for $k$. Then
$$ 1 + r + \dots + r^k + r^{k+1} = \frac{r^{k+1} - 1}{r - 1} + r^{k+1} = \frac{r^{k+1} - 1 + r^{k+2} - r^{k+1}}{r - 1} = \frac{r^{k+2} - 1}{r - 1} , $$
which is the formula for $k + 1$. By induction, the formula holds for each $n \in \mathbb{N}$.
:::

For $r = 2$ the proposition gives $1 + 2 + 4 + \dots + 2^n = 2^{n+1} - 1$. For $r = \tfrac12$ it gives $1 + \tfrac12 + \dots + \tfrac{1}{2^n} = 2 - \tfrac{1}{2^n}$, which is less than 2 for every $n$, however large. A runner who covers half of the remaining distance in each minute never passes the finish line.

## Inequalities

Induction proves inequalities in the same way. The difference is that the inductive step has a chain of inequalities in place of a chain of equations, and each link of the chain needs a reason.

::: proposition prop:bernoulli-inequality (Bernoulli's inequality)
Let $x$ be a real number with $x \geq -1$. For each $n \in \mathbb{N}$,
$$ (1 + x)^n \geq 1 + nx . $$
:::

::: proof
Base case. For $n = 0$ both sides are 1.

Inductive step. Let $k \in \mathbb{N}$, and assume $(1 + x)^k \geq 1 + kx$. Since $x \geq -1$, the number $1 + x$ is at least 0, so we can multiply both sides of the induction hypothesis by it without changing the direction of the inequality:
$$ (1 + x)^{k+1} = (1 + x)^k (1 + x) \geq (1 + kx)(1 + x) = 1 + (k + 1)x + kx^2 \geq 1 + (k + 1)x . $$
The last step uses $kx^2 \geq 0$. This is the claim for $k + 1$.
:::

The proof uses the hypothesis $x \geq -1$ at one place, to multiply an inequality by $1 + x$. Without it the statement can fail: for $x = -3$ and $n = 5$ the left side is $(-2)^5 = -32$ and the right side is $1 - 15 = -14$.

## Divisibility

Recall that an integer $a$ divides an integer $b$ when $b = am$ for an integer $m$. Chapter 8 studies this relation. Here it gives a third kind of induction proof.

::: example ex:ind-divisibility (A divisibility fact)
We prove that 3 divides $4^n - 1$ for each $n \in \mathbb{N}$. The first values are $0, 3, 15, 63, 255$, and each is a multiple of 3.

Base case: $4^0 - 1 = 0 = 3 \cdot 0$.

Inductive step: let $k \in \mathbb{N}$, and assume $4^k - 1 = 3m$ for an integer $m$. We write $4^{k+1} - 1$ with the expression $4^k - 1$ inside it:
$$ 4^{k+1} - 1 = 4 \cdot 4^k - 1 = 4(4^k - 1) + 3 = 4 \cdot 3m + 3 = 3(4m + 1) . $$
So 3 divides $4^{k+1} - 1$.
:::

## A tiling

Induction is not only for formulas. Take a board of $2^n$ by $2^n$ squares and remove one square, anywhere. Can you cover the rest with L-shaped pieces of three squares, the L-trominoes, with no overlaps and no gaps?

::: proposition prop:ind-tromino (Tromino tilings)
For each $n \geq 1$ and each square of a board of $2^n$ by $2^n$ squares, the board with this square removed can be tiled by L-trominoes.
:::

::: proof
We use induction on $n$. Let $P(n)$ be the statement "for each square of the $2^n$ by $2^n$ board, the board without this square can be tiled".

Base case. A 2 by 2 board without one square is an L-tromino.

Inductive step. Let $k \geq 1$, and assume $P(k)$. Take a board of $2^{k+1}$ by $2^{k+1}$ squares with one square removed. Cut the board into four quarters of $2^k$ by $2^k$ squares. The removed square lies in one quarter. Place one tromino at the centre of the board so that it covers one square of each of the other three quarters, the square at the corner next to the centre. Now each of the four quarters is a $2^k$ by $2^k$ board with one square missing or covered. By the induction hypothesis, each quarter can be tiled. The four tilings and the centre tromino tile the board. This proves $P(k + 1)$.
:::

@fig:tromino-tiling shows the proof at work. The induction hypothesis is used four times, for holes in four different places. That is why $P(n)$ says "for each square". A weaker statement about a hole in one fixed corner would not give the quarters what they need, since three of their holes are at the centre of the board. Here a stronger statement is easier to prove than a weaker one, because it gives a stronger induction hypothesis.

::: figure fig:tromino-tiling {fig=f1-tromino-tiling width=1.0}
Tilings of boards with one square removed (black). (b) The board of 4 by 4 is cut into four quarters; the shaded tromino at the centre covers one square in each quarter without the hole, and each quarter is then case (a). (c) The board of 8 by 8 uses (b) four times. The board of $2^n$ by $2^n$ needs $(4^n - 1)/3$ trominoes, and @ex:ind-divisibility shows that this is a whole number.
:::

## How to write a proof by induction

A reader of an induction proof wants to see its parts without a search. We write each proof of this chapter in the same order.

1. Say that the proof is by induction, and on which variable. Write the statement $P(n)$ if it is not plain from the claim.
2. Base case: prove $P(0)$, or $P(m)$ for the first number $m$ of the claim.
3. Inductive step: "Let $k \geq m$, and assume $P(k)$." Write out what $P(k)$ says. Then prove $P(k + 1)$, and say where you use the induction hypothesis.
4. Conclude: "By induction, $P(n)$ holds for each $n \geq m$."

In the inductive step, $k$ is a fixed but arbitrary number. Do not assume the statement for all $k$, since that is the claim you want to prove.

::: pitfall pit:ind-horses
Here is a false proof that all horses have the same colour. Let $P(n)$ say: "in each set of $n$ horses, all the horses have the same colour". $P(1)$ is true. Assume $P(k)$, and take a set of $k + 1$ horses $h_1, \dots, h_{k+1}$. Without $h_{k+1}$ there are $k$ horses, which have one colour by $P(k)$. Without $h_1$ there are $k$ horses, which also have one colour. A horse in both groups ties the two colours together, so all $k + 1$ horses have one colour.

The step fails for $k = 1$. The two groups are $\{h_1\}$ and $\{h_2\}$, and they have no horse in common, as @fig:horses-flaw shows. The argument "a horse in both groups" needs $k \geq 2$. So the inductive step proves $P(k) \Rightarrow P(k + 1)$ for each $k \geq 2$, but not $P(1) \Rightarrow P(2)$, and the chain breaks at the first link. Test your inductive step on the smallest value of $k$ where you use it.
:::

::: figure fig:horses-flaw {fig=f1-horses-flaw width=0.8}
The two groups of the false proof. (a) With four horses, the group without $h_4$ (solid) and the group without $h_1$ (dashed) share $h_2$ and $h_3$. (b) With two horses the groups share no horse, so the step from one horse to two fails.
:::

::: check chk:ind-proofs
1. Use @prop:finite-geometric-sum to compute $1 + 3 + 9 + \dots + 3^6$.
2. Prove by induction that $2 + 4 + \dots + 2n = n(n + 1)$ for each $n \geq 1$. Then deduce it from @prop:gauss-sum without induction.
3. In the proof of @prop:bernoulli-inequality, where does the proof use $x \geq -1$?
4. How many trominoes tile a 16 by 16 board with one square removed?
:::
