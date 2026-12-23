---
title: Sunflowers in the cube
---

## All sizes at once

Now the members may have any size, but the ground set is $[n]$. How many subsets of $[n]$ can we choose without a sunflower with $r$ petals? All $2^n$ subsets are too many when $n \ge r - 1$, since $\emptyset, \{1\}, \dots, \{r-1\}$ form a sunflower. For $r = 3$ and $n = 1, 2, 3, 4$ the largest families have 2, 3, 5 and 8 members, by a complete search.

::: example ex:sunf-cube-lower (A lower bound)
Let $n = 3q$, and divide $[n]$ into $q$ blocks of three points. Take all sets that contain exactly two points of every block. In one block these are three pairs, and they have no sunflower with three petals. By @prop:sunf-product the product of the $q$ families has none either. It has $3^q = 3^{n/3}$ members, and $3^{1/3} = 1.442\ldots$ So the largest family has at least $1.442^n$ members for these $n$.
:::

P. Erdős and E. Szemerédi conjectured that for each $r \ge 3$ there is a constant $c_r < 2$ such that a family of subsets of $[n]$ without a sunflower with $r$ petals has at most $c_r^n$ members, for all large $n$ [@erdosszemeredi1978]. They showed that this would follow from the sunflower conjecture. The next proposition is a version of this step with explicit numbers.

::: proposition prop:sunf-cube (From uniform families to the cube)
Let $r \ge 2$ and $C \ge 1$ be such that for each $w \ge 1$ every family of more than $C^w$ distinct $w$-sets has a sunflower with $r$ petals. Let $n \ge 1$, and let $\mathcal{F}$ be a family of subsets of $[n]$ without a sunflower with $r$ petals. Then
$$ \lvert \mathcal{F} \rvert \le 4 \cdot 2^{(1-c)n} , \qquad c = \min \Big( \frac{1}{6C}, \; 0.08 \Big) . $$ {#eq:sunf-cube}
:::

::: proof
Plan: for sizes $a$ in the middle, count the pairs of a member $A$ and a subset of $A$ with $a - w$ points. The link of the subset is a $w$-uniform family without a sunflower, so it is small. The other sizes give few sets in total.

*Step 1, the middle.* Let $\frac n3 \le a \le \frac{2n}{3}$, and let $\mathcal{F}_a$ be the family of the members of $\mathcal{F}$ with $a$ points. Let $w = \lfloor \frac{n}{6C} \rfloor$. Then $w \le \frac n6 \le a$. Suppose first that $w \ge 1$. We count the pairs $(S, A)$ with $S \subseteq A \in \mathcal{F}_a$ and $\lvert S \rvert = a - w$. Each $A$ belongs to $\binom aw$ pairs. For each $S$ the sets $A \setminus S$ form a $w$-uniform family without a sunflower with $r$ petals, so there are at most $C^w$ of them. Hence
$$ \lvert \mathcal{F}_a \rvert \binom aw \le \binom{n}{a-w} \, C^w . $$
The same count for all $a$-sets in $[n]$ gives $\binom na \binom aw = \binom{n}{a-w} \binom{n-a+w}{w}$, since each $S$ lies in $\binom{n-a+w}{w}$ sets with $a$ points. We divide and get
$$ \lvert \mathcal{F}_a \rvert \le \binom na \, \frac{C^w}{\binom{n-a+w}{w}} . $$ {#eq:sunf-cube-level}
The binomial coefficient in the denominator is the product of the numbers $\frac{n-a+i}{i}$ for $i = 1, \dots, w$. The smallest factor is the last one, and $n - a \ge \frac n3 \ge 2Cw$. So
$$ \binom{n-a+w}{w} \ge \Big( \frac{n-a+w}{w} \Big)^w \ge (2C)^w , $$
and $\lvert \mathcal{F}_a \rvert \le 2^{-w} \binom na$. For $w = 0$ this is trivially true. The sum over all $a$ in the middle is at most $2^{n-w}$. Since $w > \frac{n}{6C} - 1$, it is at most $2 \cdot 2^{(1-c)n}$.

*Step 2, the outer sizes.* For $a \le \frac n3$ we have $1 \le 2^{n/3 - a}$. So
$$ \sum_{0 \le a \le n/3} \binom na \le \sum_{a=0}^{n} \binom na \, 2^{n/3 - a} = 2^{n/3} \Big( \frac 32 \Big)^n = 2^{\beta n} , \qquad \beta = \log_2 3 - \frac 23 = 0.9182\ldots $$
The sizes $a \ge \frac{2n}{3}$ give the same, because $\binom na = \binom{n}{n-a}$. Together there are at most $2 \cdot 2^{\beta n} \le 2 \cdot 2^{(1-c)n}$ sets, since $1 - c \ge 0.92 > \beta$. The sum of the two steps is @eq:sunf-cube.
:::

The proof uses the hypothesis only for one $w$, and this $w$ is at most $n$. So we may put in the bound that we have.

::: corollary cor:sunf-cube-log (A bound that needs no conjecture)
Let $r \ge 2$ and $n \ge 1$. A family of subsets of $[n]$ without a sunflower with $r$ petals has at most
$$ 4 \cdot 2^{\, n - n / (192 \, r (\lfloor \log_2 n \rfloor + 1))} $$
members.
:::

::: proof
Let $C = 32 r (\lfloor \log_2 n \rfloor + 1)$. For $1 \le w \le n$ every family of more than $C^w$ distinct $w$-sets has a sunflower with $r$ petals, by @thm:sunf-log-bound. The proof of @prop:sunf-cube needs this only for $w = \lfloor \frac{n}{6C} \rfloor \le n$. Here $\frac{1}{6C} \le \frac{1}{384} < 0.08$, so $c = \frac{1}{6C}$.
:::

So the share of the chosen sets among all $2^n$ subsets tends to 0 faster than each power of $\frac 1n$, but the bound is not exponentially small. For small $n$ it says nothing: it is smaller than $2^n$ only for $n > 384 \, r \, (\lfloor \log_2 n \rfloor + 1)$, and for $r = 3$ this is false for all $n \le 16128$.

::: pitfall pit:sunf-cube-uniform (A bound for uniform families is not enough by itself)
One could try to add the bounds $f_r(a) \le C^a$ over all sizes $a \le n$. The sum is about $C^n$, and for $C \ge 2$ this is not better than $2^n$. The proof uses the bound only for the small size $w$ of the links, where $C^w$ is small compared with $\binom{n-a+w}{w}$.
:::

## Three petals and more

For three petals the conjecture is a theorem. E. Naslund and W. Sawin proved in 2017 with the polynomial method that such a family has at most $3(n+1) \sum_{k \le n/3} \binom nk$ members [@naslundsawin2017]. This is at most $(1.89 + o(1))^n$. Chapter 9 gives the proof (@thm:capm-naslund-sawin). It does not use sunflowers in uniform families at all, and it does not work for $r \ge 4$.

A preprint of M. Bucić, F. He and H. Lee, dated October 19, 2026, claims a proof of the conjecture of Erdős and Szemerédi for every $r \ge 3$ [@bucichelee2026]. It is not refereed at the time of writing, and this chapter does not use it. The sunflower conjecture for uniform families would also give it, by @prop:sunf-cube.

::: check chk:sunf-cube
1. Find a family of three subsets of $[2]$ without a sunflower with three petals, and show that all four subsets do not work.
2. In @prop:sunf-cube let $C = 10$. What is the bound, and for which $n$ is it smaller than $2^n$?
3. Which step of the proof of @prop:sunf-cube needs that all sets of the family in question have the same size?
:::
