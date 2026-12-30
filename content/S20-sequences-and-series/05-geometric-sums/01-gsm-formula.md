---
title: "The sum of a geometric sequence"
---

An old sum of a geometric sequence is Problem 79 of the Rhind papyrus. The Egyptian scribe Ahmose copied this scroll of problems about 1650 BC, from older writings [@chace1927, p. 1]. Problem 79 lists five words with five numbers in one column: houses 7, cats 49, mice 343, spelt 2401, hekat 16807. Then it adds them, and the total is 19607 [@chace1927, p. 112]. @fig:gsm-rhind shows one reading of the words.

::: figure fig:gsm-rhind {fig=s20-gsm-rhind width=0.95}
One reading of Problem 79. There are 7 houses, each house has 7 cats, each cat eats 7 mice, each mouse would eat 7 ears of spelt, and each ear gives 7 measures (hekat) of grain. The picture follows one house, one cat and one mouse. Each level has 7 times as many as the level before.
:::

Each number in the list is 7 times the number before it, so the list is a [[geometric-sequence|geometric sequence]] with the first term 7 and the [[common-ratio|common ratio]] 7. Chace explains the words with this reading, but the scribe adds houses, cats and grain together. He cares about the numbers. In this section we find a short formula for such a sum.

## The formula

::: definition def:gsm-geometric-series (Geometric series)
A **geometric series** is the sum of the first $n$ terms of a geometric sequence:
$$ S_n = a + ar + ar^2 + \dots + ar^{n-1}. $$
The first term is $a$, the ratio is $r$, and the last term is $ar^{n-1}$. The exponent of the last term is $n - 1$, one less than the number of terms.
:::

In S18 you proved the sum $1 + m + m^2 + \dots + m^{n-1} = \frac{m^n - 1}{m - 1}$ for $m \ne 1$ (@prop:cmpd-sum). A geometric series is $a$ times such a sum.

::: theorem thm:gsm-sum (The sum of a geometric series)
Let $a$ and $r$ be numbers and let $n \ge 1$ be a whole number. If $r \ne 1$, then
$$ a + ar + \dots + ar^{n-1} = a \cdot \frac{r^n - 1}{r - 1} = a \cdot \frac{1 - r^n}{1 - r}. $$
If $r = 1$, then the sum is $na$.
:::

::: proof
Take $a$ out of each term: $S_n = a\left(1 + r + \dots + r^{n-1}\right)$. For $r \ne 1$, @prop:cmpd-sum with $m = r$ gives the first form. Multiply the top and the bottom of the fraction by $-1$ for the second form. For $r = 1$ all $n$ terms are equal to $a$, so the sum is $na$.
:::

The proof in S18 multiplies the sum by the ratio and subtracts. @fig:gsm-shift shows why this works. The terms of $rS_n$ are the terms of $S_n$ moved one place to the right. All terms cancel except the last term of $rS_n$ and the first term of $S_n$, so $rS_n - S_n = ar^n - a$.

::: figure fig:gsm-shift {fig=s20-gsm-shift width=0.95}
The sum $S_5 = 3 + 6 + 12 + 24 + 48$ in the top row, and $2S_5$ in the bottom row. Each term of $2S_5$ is the next term of $S_5$, so the rows share four terms. When we subtract, only $96$ and $3$ stay, and $2S_5 - S_5 = 96 - 3 = 93$.
:::

In words: the sum is the first term, times the ratio to the power of the number of terms minus 1, divided by the ratio minus 1. Use the form with $r^n - 1$ when $r > 1$, and the form with $1 - r^n$ when $r < 1$. Then the top and the bottom are both positive.

::: example ex:gsm-rhind (The scribe's numbers)
For Problem 79, $a = 7$, $r = 7$ and $n = 5$. So the sum is $7 \cdot \frac{7^5 - 1}{6} = 7 \cdot \frac{16\,806}{6} = 7 \cdot 2801 = 19\,607$.

The papyrus also finds the total as $2801 \cdot 7$ [@chace1927, p. 112]. The factor 2801 is the sum $1 + 7 + 49 + 343 + 2401$, and seven times this sum is the series of the problem. We do not know how the scribe found 2801.
:::

## Count the terms first

The formula needs the number of terms $n$. The last term $ar^{n-1}$ tells you $n$: find the power of $r$ in it, and add 1.

::: example ex:gsm-count (The sum $3 + 6 + 12 + \dots + 1536$)
The ratio is 2 and $\frac{1536}{3} = 512 = 2^9$. So the last term is $3 \cdot 2^9$, and there are $9 + 1 = 10$ terms. The sum is
$$ 3 \cdot \frac{2^{10} - 1}{2 - 1} = 3 \cdot 1023 = 3069. $$
:::

::: pitfall pit:gsm-count (The power is not the number of terms)
Tom sees $1536 = 3 \cdot 2^9$ and puts $n = 9$ in the formula. He gets $3(2^9 - 1) = 1533$, which leaves out the last term 1536. The first term is $3 \cdot 2^0$, so the powers run from 0 to 9, and there are 10 of them. Test the rule on a short sum: $3 + 6 = 9$ has the last term $3 \cdot 2^1$ and two terms, and $3(2^2 - 1) = 9$.
:::

## How the sums grow

The sums $S_1, S_2, S_3, \dots$ of a geometric sequence make a new sequence. @fig:gsm-sums compares two cases. For $r = 2$ the sums are $1, 3, 7, 15, \dots$ Each sum is twice the one before plus 1, so the sums grow without end. For $r = \frac12$ the sums $1, 1.5, 1.75, 1.875, \dots$ grow too, but they stay below 2. The formula shows why: $S_n = 2\left(1 - \frac{1}{2^n}\right)$, and the bracket is less than 1. Chapter 11 asks what happens when we add all the terms of such a sequence.

::: figure fig:gsm-sums {fig=s20-gsm-sums width=0.9}
The sums $S_n$ for $n = 1$ to 6. (a) The sequence $1, 2, 4, \dots$ with ratio 2: the sums $2^n - 1$ grow faster and faster. (b) The sequence $1, \frac12, \frac14, \dots$ with ratio $\frac12$: the sums $2 - \frac{1}{2^{n-1}}$ creep up to the dashed line at 2 and stay below it.
:::

For an arithmetic sequence the sums follow a quadratic rule (@prop:gau-quadratic). For a geometric sequence they follow a rule with a power.

::: proposition prop:gsm-sums-rule (The sums of a geometric sequence)
Let $r \ne 0$ and $r \ne 1$.

1. The sums of the geometric sequence with first term $a$ and ratio $r$ are $S_n = c\left(r^n - 1\right)$, with $c = \frac{a}{r - 1}$.
2. Conversely, let $c \ne 0$. If the sums of a sequence are $S_n = c\left(r^n - 1\right)$ for every $n \ge 1$, then the sequence is geometric, with the first term $c(r - 1)$ and the ratio $r$.
:::

::: proof
Part 1 is @thm:gsm-sum. For part 2, the first term is $a_1 = S_1 = c(r - 1)$. For $n \ge 2$ we get each term from two sums, as in Chapter 3:
$$ a_n = S_n - S_{n-1} = c\left(r^n - r^{n-1}\right) = c(r - 1)r^{n-1}. $$
This holds for $n = 1$ too. So $a_n = a_1 r^{n-1}$ with $a_1 = c(r - 1) \ne 0$, and the sequence is geometric with ratio $r$.
:::

For example, if $S_n = 5\left(3^n - 1\right)$, then $a_1 = 10$ and $r = 3$, and the sequence is $10, 30, 90, \dots$. Check: $S_2 = 5 \cdot 8 = 40 = 10 + 30$.

::: check chk:gsm-formula
1. Find $2 + 10 + 50 + \dots + 2 \cdot 5^7$. How many terms are there?
2. A geometric series has $a = 4$, $r = 3$ and $S_n = 4372$. Find $n$.
3. The sums of a sequence are $S_n = 2^{n+1} - 2$. Find $a_1$ and the ratio.
:::
