---
title: A sequence without a computable limit
---

A first course in analysis proves that a rising sequence of real numbers has a limit if it stays below some bound. The proof takes the set of all numbers that some member of the sequence exceeds, and it looks for the end of this set. Can a program do this work for us? We give it the sequence, and it gives us the limit, as exactly as we want.

This section has a sequence of fractions for which no program can do it.

## Adding when a program halts

In F5 the register programs are numbered as $P_0, P_1, P_2, \dots$, and $K$ is the set of all $e$ such that $P_e$ halts on the input $e$. No program decides which numbers belong to $K$ (@thm:halt-halting). But one can wait. Run $P_0, P_1, P_2, \dots$ on their own numbers side by side. As soon as $P_e$ halts, add $2^{-e - 1}$ to a sum. The sum after stage $s$ is

$$ c_s = \sum \{ 2^{-e - 1} : e \le s \text{ and } P_e \text{ halts on } e \text{ within } s \text{ steps} \} . $$ {#eq:soar-specker}

::: example ex:soar-eight-programs (Eight programs)
Here is a table for eight programs. We made it up, so that the times are different and small. (With the numbers of F5 most early programs halt within two steps, see @sec:soar-computing.)

| program $e$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| halts on $e$ after | 3 steps | never | 2 steps | 7 steps | never | 5 steps | never | never |
| its output | 1 | | 0 | 0 | | 4 | | |

Suppose that no later program halts. Then the sums are

| stage $s$ | 0, 1 | 2 | 3, 4 | 5, 6 | 7, 8, ... |
| --- | --- | --- | --- | --- | --- |
| new program | none | 2 | 0 | 5 | 3 |
| $c_s$ | $0$ | $\frac{1}{8}$ | $\frac{5}{8}$ | $\frac{41}{64}$ | $\frac{45}{64}$ |

Program 2 is the first to halt, and it brings $2^{-3}$. Program 0 brings the largest step. We shall come back to this table in each part of the chapter, and then the outputs will matter too.
:::

The sums never fall. They stay below 1, since $\frac{1}{2} + \frac{1}{4} + \dots + 2^{-s - 1} < 1$. So there is a limit $c$. But how near is $c_s$ to $c$? At stage 4 of the example nothing tells you that program 3 is still going to halt.

## The limit knows too much

Now suppose that somebody gives us the limit, here $c = \frac{45}{64}$. Then we can find out about program 1. At stage 3 the sum is $\frac{5}{8} = \frac{40}{64}$, so only $\frac{5}{64}$ is missing. If program 1 halted later, it would bring $\frac{1}{4}$, and the sum would jump over the limit. So program 1, which has not halted by stage 3, never halts.

This works for each program. Recall that a real number $c$ is *computable* if a program computes from $k$ a rational number $q_k$ with $|c - q_k| \le 2^{-k}$ (F5, @sec:kolm-prefix).

::: proposition prop:soar-specker (Specker's sequence) {lean="none: the statement needs a numbering of programs with halting times, which this library has not stated yet"}
A program computes from $s$ the rational number $c_s$ of @eq:soar-specker. The sequence never falls, and $c_s < 1$ for all $s$. Its limit $c$ is not computable.
:::

::: proof
To compute $c_s$, run $s + 1$ programs for at most $s$ steps each. We saw that the sequence does not fall and that it stays below 1.

Suppose that a program computes numbers $q_k$ with $|c - q_k| \le 2^{-k}$. We show how to decide if $P_e$ halts on $e$.

1. Compute $q = q_{e + 3}$. With $\varepsilon = 2^{-e - 3}$ we have $q - \varepsilon \le c \le q + \varepsilon$.
2. Compute $c_e, c_{e + 1}, c_{e + 2}, \dots$ until a stage $s \ge e$ has $c_s \ge q - 2 \varepsilon$. This happens, since the sums come as near as we want to $c$, and $c > q - 2 \varepsilon$.
3. Look if $P_e$ has halted on $e$ within $s$ steps. If yes, $e \in K$. If not, $e \notin K$.

Only the last answer needs a reason. At the stage of step 2 we have
$$ c - c_s \le (q + \varepsilon) - (q - 2 \varepsilon) = 3 \varepsilon < 4 \varepsilon = 2^{-e - 1} . $$
Suppose that $P_e$ halts on $e$ after more than $s$ steps. Then some later sum contains the term $2^{-e - 1}$, which $c_s$ does not have, although $e \le s$. So $c \ge c_s + 2^{-e - 1}$, a contradiction.

So a program decides $K$, and this contradicts @thm:halt-halting.
:::

E. Specker found a computable sequence of this kind in 1949 [@specker1949].

## What the theorem of analysis needs

The rule for the sequence is a program. The limit is not. Whoever says "each bounded rising sequence has a limit" claims that a number exists, and this number contains the answers to all questions $e \in K$. So the theorem needs a set that no program decides.

This is the subject of the chapter. We write down theories that speak about numbers and about *sets* of numbers. They differ in the sets that they claim to exist. Then we ask, for a theorem of analysis: which claim about sets does its proof need, and could a weaker one do?

There are five theories that come up again and again. This table says for each of them which sets it gives, in words that later sections make exact. Each theory proves all that the ones above it prove.

| Theory | From given sets it makes | Section |
| --- | --- | --- |
| $\mathsf{RCA}_0$ | the sets that a program decides, if it may ask about the given sets | 10.2, 10.3 |
| $\mathsf{WKL}_0$ | also a path through each infinite tree of zeros and ones | 10.5, 10.6 |
| $\mathsf{ACA}_0$ | also the halting problem of each set, and each set defined with quantifiers over numbers | 10.4 |
| $\mathsf{ATR}_0$ | also the result of such steps repeated along a well-order | 10.8 |
| $\Pi^1_1\text{-}\mathsf{CA}_0$ | also the sets defined with one quantifier "for all sets" | 10.8 |

The theorem on bounded rising sequences will turn out to need exactly $\mathsf{ACA}_0$.

::: check chk:soar-opening

1. In @ex:soar-eight-programs, suppose that program 6 halts after 9 steps. What is $c_9$?
2. Somebody claims that the limit is $\frac{45}{64}$, and at stage 5 the sum is $\frac{41}{64}$. Which of the programs 0 to 5 can still halt?
3. Where does the proof of @prop:soar-specker use the condition $s \ge e$?
:::
