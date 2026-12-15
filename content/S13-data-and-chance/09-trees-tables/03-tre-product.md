---
title: The product rule
---

A tree with 2 first branches and 3 branches after each has $2 \times 3 = 6$ paths. A table with 6 rows and 6 columns has $6 \times 6 = 36$ cells. We can count outcomes of stages without drawing every path.

## Counting the outcomes of two stages

::: theorem thm:tre-product (The product rule for counting)
Suppose that the first stage of an experiment has $m$ results, and that after each of them the second stage has $n$ results. Then the experiment has $m \times n$ outcomes.
:::

::: proof
Draw the tree diagram. It has $m$ first branches. After each first branch come $n$ second branches, and each of these ends one path. So the paths fall into $m$ groups, one for each first branch, with $n$ paths in each group. Each path is one outcome, and the number of paths is $n + n + \ldots + n$ with $m$ terms, that is, $m \times n$.
:::

The number $n$ must be the same after each first result, but the results themselves may change. Without replacement from a bag of 3 counters, there are 3 first results and 2 second results after each, so $3 \times 2 = 6$ outcomes, as in @fig:tre-bag.

::: example ex:tre-lock (A lock with a letter and a digit)
A lock opens with a code: one of the letters A, B and C, then one of the digits 0 to 9. How many codes are there? Leo forgets the code and tries one code at random. Find the probability that the lock opens.

Step 1. The first stage has $m = 3$ results, and after each of them the second stage has $n = 10$ results.

Step 2. By @thm:tre-product there are $3 \times 10 = 30$ codes.

Step 3. One of the 30 equally likely codes opens the lock, so the probability is $\tfrac{1}{30}$.
:::

::: pitfall pit:tre-add-counts (Add or multiply?)
Mai says that the lock has $3 + 10 = 13$ codes. But each letter goes with each digit: A0, A1, ..., A9 are already 10 codes, and B and C give 10 more each. Counts of stages multiply, as rows times columns.
:::

## Multiplying probabilities

When the pairs of a two-stage experiment are equally likely, the product rule also gives the probability of "A at the first stage, then B at the second stage".

::: proposition prop:tre-multiply (Probabilities of two stages multiply)
Take a two-stage experiment with $m$ results at the first stage and $n$ at the second, and suppose that all the $m \times n$ pairs are equally likely. Let A be an event of the first stage and B an event of the second stage. Then
$$P(\text{A, then B}) = P(\text{A}) \times P(\text{B}).$$
:::

::: proof
Let A contain $a$ of the $m$ first results, and B contain $b$ of the $n$ second results. The pairs with the first result in A and the second in B form a two-stage experiment with $a$ and then $b$ results. By @thm:tre-product there are $a \times b$ of these pairs among the $m \times n$ equally likely pairs. So $P(\text{A, then B}) = \tfrac{a \times b}{m \times n} = \tfrac{a}{m} \times \tfrac{b}{n} = P(\text{A}) \times P(\text{B})$.
:::

At the school fair, $P(\text{head, then red}) = \tfrac{1}{2} \times \tfrac{1}{3} = \tfrac{1}{6}$, as the table of @fig:tre-opening showed. With two dice, $P(\text{two 6s}) = \tfrac{1}{6} \times \tfrac{1}{6} = \tfrac{1}{36}$, and $P(\text{two even numbers}) = \tfrac{1}{2} \times \tfrac{1}{2} = \tfrac{1}{4}$.

The rule also explains the simulation of Leo's penalties in Chapter 8. @fig:tre-penalties shows the tree of two penalties, with the pairs of digits from 00 to 99 that give each path.

::: figure fig:tre-penalties {fig=s13-tre-penalties width=0.9}
Two penalties, each a goal G with the probability 0.7 and a miss M with 0.3. A goal is one of the 7 digits 0 to 6. The leaves count the pairs of digits: 49 for GG, 21 for GM, 21 for MG and 9 for MM, 100 in all.
:::

::: example ex:tre-two-goals (Two goals)
The 100 pairs of digits are equally likely. A goal is one of 7 digits, so GG is one of $7 \times 7 = 49$ pairs, and $P(\text{GG}) = \tfrac{49}{100} = 0.7 \times 0.7 = 0.49$. Exactly one goal is GM or MG, with $21 + 21 = 42$ pairs, so its probability is 0.42. Check: $0.49 + 0.42 + 0.09 = 1$.
:::

::: example ex:tre-no-multiply (A non-example: without replacement)
A bag has 2 red counters and 1 blue counter, and Mai takes two counters without replacement. Leo multiplies: $P(\text{red}) \times P(\text{red}) = \tfrac{2}{3} \times \tfrac{2}{3} = \tfrac{4}{9}$. But @ex:tre-bag found $\tfrac{1}{3}$. @prop:tre-multiply does not apply, because the second stage depends on the first. After a red counter, only 1 of the 2 counters left is red.
:::

::: check chk:tre-product
1. A café offers 4 sandwiches and 3 drinks. How many choices of one sandwich and one drink are there?
2. Find the probability of a head and then a 5, with a coin and a die.
3. Leo scores a penalty with the probability 0.7. Find the probability that he misses two penalties.
4. A spinner has 5 equal parts, 2 of them red. It is spun twice. Find the probability of red both times.
:::
