---
title: "Sums by induction"
---

Formulas for sums are the first home of induction. The sum up to $n + 1$ is the sum up to $n$ plus one more term, so the induction hypothesis always fits inside the target. This section proves old formulas in a new way, and then new formulas that we first guess.

## Odd numbers and squares

::: proposition prop:dmn-odd (Odd numbers by induction)
For every whole number $n \ge 1$, $1 + 3 + 5 + \dots + (2n - 1) = n^2$.
:::

::: proof
Let $P(n)$ be the statement.

Base case. For $n = 1$ both sides are 1.

Induction step. Assume $1 + 3 + \dots + (2n - 1) = n^2$ for some $n \ge 1$. We must show $1 + 3 + \dots + (2n - 1) + (2n + 1) = (n + 1)^2$. The last term for $n + 1$ is $2(n + 1) - 1 = 2n + 1$. By the induction hypothesis, the left side is $n^2 + (2n + 1) = (n + 1)^2$.

By induction, $P(n)$ is true for every $n \ge 1$.
:::

In the step, the odd number $2n + 1$ is the L-shaped strip that turns a square of side $n$ into a square of side $n + 1$, as in @fig:dmn-odd-step. Chapter 3 drew all the strips at once (@prop:gau-odd). The proof by induction draws one strip, but for every $n$.

::: figure fig:dmn-odd-step {fig=s20-dmn-odd-step width=0.32}
The induction step for the odd numbers with $n = 4$. The light square of $4^2 = 16$ is the induction hypothesis. The dark L-shaped strip has $2 \cdot 4 + 1 = 9$ squares, and it makes the square of $5^2 = 25$.
:::

## The geometric sum by induction

Chapter 5 found the [[geometric-sum]] by multiplying by $r$ and subtracting (@thm:gsm-sum). Induction gives a second proof.

::: proposition prop:dmn-geometric (The geometric sum by induction)
Let $r \ne 1$. For every whole number $n \ge 1$,
$$ 1 + r + r^2 + \dots + r^{n - 1} = \frac{r^n - 1}{r - 1}. $$
:::

::: proof
Base case. For $n = 1$ the left side is 1, and the right side is $\frac{r - 1}{r - 1} = 1$.

Induction step. Assume the formula for some $n \ge 1$. We must show $1 + r + \dots + r^{n - 1} + r^n = \frac{r^{n + 1} - 1}{r - 1}$. By the induction hypothesis, the left side is
$$ \frac{r^n - 1}{r - 1} + r^n = \frac{r^n - 1 + r^n(r - 1)}{r - 1} = \frac{r^{n + 1} - 1}{r - 1}. $$
By induction, the formula is true for every $n \ge 1$.
:::

With $r = 2$ the formula gives $1 + 2 + 4 + \dots + 2^{n - 1} = 2^n - 1$, the grains of the chessboard in S18 (@prop:dbl-sum).

## Halves of a strip

Cut a strip of length 1 in half, then cut the rest in half, and so on. @fig:dmn-halves shows the pieces $\frac12, \frac14, \frac18, \dots$ side by side. The sums are
$$ \frac12,\quad \frac34,\quad \frac78,\quad \frac{15}{16},\quad \frac{31}{32}. $$
Each time, the missing part is the last piece. So we guess that the sum of $n$ pieces is $1 - \frac{1}{2^n}$.

::: figure fig:dmn-halves {fig=s20-dmn-halves width=1}
A strip of length 1 cut into halves. The pieces $\frac12, \frac14, \frac18, \frac1{16}$ fill all of the strip except a gap of $\frac1{16}$, the same length as the last piece.
:::

::: proposition prop:dmn-halves (Halves)
For every whole number $n \ge 1$, $\frac12 + \frac14 + \dots + \frac1{2^n} = 1 - \frac1{2^n}$.
:::

::: proof
Base case. For $n = 1$ both sides are $\frac12$.

Induction step. Assume the formula for some $n \ge 1$. We must show $\frac12 + \dots + \frac1{2^n} + \frac1{2^{n + 1}} = 1 - \frac1{2^{n + 1}}$. By the induction hypothesis, the left side is
$$ 1 - \frac1{2^n} + \frac1{2^{n + 1}} = 1 - \frac2{2^{n + 1}} + \frac1{2^{n + 1}} = 1 - \frac1{2^{n + 1}}. $$
By induction, the formula is true for every $n \ge 1$.
:::

## Guess, then prove

Induction proves a formula. It does not find the formula. The usual plan is to compute the first values, guess a formula, and then prove the guess by induction.

::: example ex:dmn-guess (Guess and prove a sum of fractions)
Find a formula for $S_n = \frac1{1 \cdot 3} + \frac1{3 \cdot 5} + \frac1{5 \cdot 7} + \dots + \frac1{(2n - 1)(2n + 1)}$.

The first values are $S_1 = \frac13$, $S_2 = \frac13 + \frac1{15} = \frac25$, $S_3 = \frac25 + \frac1{35} = \frac37$ and $S_4 = \frac49$. The numerator is $n$, and the denominator is the odd number $2n + 1$. Guess: $S_n = \frac{n}{2n + 1}$.

Base case. $S_1 = \frac13 = \frac{1}{2 \cdot 1 + 1}$.

Induction step. Assume $S_n = \frac{n}{2n + 1}$ for some $n \ge 1$. We must show $S_{n + 1} = \frac{n + 1}{2n + 3}$. The last term of $S_{n + 1}$ is $\frac1{(2n + 1)(2n + 3)}$. By the induction hypothesis,
$$ S_{n + 1} = \frac{n}{2n + 1} + \frac1{(2n + 1)(2n + 3)} = \frac{n(2n + 3) + 1}{(2n + 1)(2n + 3)} = \frac{2n^2 + 3n + 1}{(2n + 1)(2n + 3)}. $$
The numerator factors as $(2n + 1)(n + 1)$, so $S_{n + 1} = \frac{n + 1}{2n + 3}$. By induction, $S_n = \frac{n}{2n + 1}$ for every $n \ge 1$.
:::

The same sum telescopes, since each term is $\frac12\left(\frac1{2k - 1} - \frac1{2k + 1}\right)$ (@thm:sig-telescope). The test of a guessed formula in @prop:sig-guess is an induction in disguise: it checks a start value and a step from $k - 1$ to $k$.

## The tower puzzle

Chapter 7 found the rule $M_1 = 1$ and $M_{n + 1} = 2M_n + 1$ for the least number of moves in the tower puzzle (@fig:rcs-hanoi). It proved the [[explicit-formula]] $M_n = 2^n - 1$ in @ex:rcs-hanoi-proof. In the words of this chapter, that proof is an induction.

- Base case: $M_1 = 1 = 2^1 - 1$.
- Induction step: if $M_n = 2^n - 1$, then $M_{n + 1} = 2(2^n - 1) + 1 = 2^{n + 1} - 1$.

The fact behind @prop:rcs-same-start, that equal terms pass from each index to the next, is the principle of @thm:dmn-principle.

A tower of 20 discs needs $2^{20} - 1 = 1\,048\,575$ moves. At one move each second, that is more than 12 days without a pause.

::: pitfall pit:dmn-last-term (The wrong last term)
Mai proves $1 + 3 + \dots + (2n - 1) = n^2$. In the step she adds $2n - 1$ to the sum up to $n$, and she gets $n^2 + 2n - 1$, which is not $(n + 1)^2$. The new term is the formula for the term with $n + 1$ in place of $n$, so it is $2(n + 1) - 1 = 2n + 1$. Write the last two terms of the sum up to $n + 1$ before you add.
:::

::: check chk:dmn-sums
1. Prove by induction that $2 + 4 + 8 + \dots + 2^n = 2^{n + 1} - 2$ for every $n \ge 1$.
2. What is the last term of $1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1)$ when $n$ is replaced with $n + 1$?
3. Compute $\frac1{1 \cdot 2} + \frac1{2 \cdot 3} + \frac1{3 \cdot 4}$ and compare with $\frac{n}{n + 1}$ for $n = 3$.
4. Compute $M_5$ for the tower puzzle in two ways: from the step rule and from the formula.
:::
