---
title: "The domino principle"
---

Stand dominoes in a long row. When does every domino fall? Two things are enough. The first domino falls. And the dominoes stand so close that each falling domino knocks over the next one. Then the first knocks over the second, the second knocks over the third, and so on, with no end. The method of this section turns this picture into a proof.

## Two conditions

@fig:dmn-dominoes shows the two conditions apart. In (a) the first domino falls, but there is a gap in the row, and the fall stops at the gap. In (b) there is no gap, but nobody pushes the first domino, and nothing falls. Only both conditions together knock over the whole row.

::: figure fig:dmn-dominoes {fig=s20-dmn-dominoes width=1}
(a) The first domino falls, but the gap after the fourth domino stops the fall. (b) The dominoes stand close, but nobody pushes the first one. (c) The first domino falls and each domino knocks over the next one, so all of them fall.
:::

Now let $P(n)$ be a statement about a whole number $n$, for example "$1 + 3 + \dots + (2n - 1) = n^2$". For each $n$ the statement is true or false. Think of $P(1), P(2), P(3), \dots$ as a row of dominoes, and of "$P(n)$ is true" as "domino $n$ falls".

::: theorem thm:dmn-principle (The principle of induction)
Let $P(n)$ be a statement for each whole number $n \ge 1$. Suppose that

1. $P(1)$ is true, and
2. for every $n \ge 1$, if $P(n)$ is true, then $P(n + 1)$ is true.

Then $P(n)$ is true for every whole number $n \ge 1$.
:::

::: proof
Suppose that $P(n)$ is false for some $n \ge 1$. Among the whole numbers for which $P$ is false, there is a least one; call it $m$. By condition 1, $P(1)$ is true, so $m \ne 1$ and $m \ge 2$. Then $m - 1 \ge 1$, and $P(m - 1)$ is true, because $m - 1$ is less than the least failing number. By condition 2 with $n = m - 1$, the statement $P(m)$ is true. This contradicts the choice of $m$. So no failing number exists, and $P(n)$ is true for every $n \ge 1$.
:::

The proof uses one fact about whole numbers: every non-empty set of whole numbers has a least element. A set of negative integers or of fractions can have no least element, and the proof does not work there. In F1 the principle and this fact are studied as two forms of one property of the whole numbers.

@fig:dmn-chain shows the principle as a chain. Condition 1 gives the first link. Condition 2 gives every arrow. To reach $P(100)$, follow 99 arrows from $P(1)$. The theorem replaces these 99 steps, and all the other chains, with one argument.

::: figure fig:dmn-chain {fig=s20-dmn-chain width=1}
The chain of statements $P(1) \Rightarrow P(2) \Rightarrow P(3) \Rightarrow \cdots$. The base case makes $P(1)$ true. The induction step gives each arrow, so the truth moves along the whole chain.
:::

## The words of a proof by induction

::: definition def:dmn-induction (Proof by induction)
A **proof by induction** of "$P(n)$ for every $n \ge 1$" has two parts.

- The **base case**: a proof that $P(1)$ is true.
- The **induction step**: a proof that $P(n)$ implies $P(n + 1)$, for an arbitrary $n \ge 1$. In this proof we assume $P(n)$; this assumption is the **induction hypothesis**.

Then @thm:dmn-principle gives $P(n)$ for every $n \ge 1$.
:::

The name has a history. It comes from the English word "induction", which means a general rule found from examples. But a proof by induction is not a guess from examples. It is a full proof, and the examples play no part in it. The notes at the end of the chapter tell where the name comes from.

## The Gauss sum a third time

Chapter 3 proved $1 + 2 + \dots + n = \frac{n(n + 1)}{2}$ with two rows (@thm:gau-sum), and Chapter 6 proved it with a telescoping sum. Here is a third proof.

::: theorem thm:dmn-gauss (The Gauss sum by induction)
For every whole number $n \ge 1$,
$$ 1 + 2 + \dots + n = \frac{n(n + 1)}{2}. $$
:::

::: proof
Let $P(n)$ be the statement of the theorem.

Base case. For $n = 1$, the left side is 1 and the right side is $\frac{1 \cdot 2}{2} = 1$. So $P(1)$ is true.

Induction step. Let $n \ge 1$ and assume $P(n)$, that is, $1 + 2 + \dots + n = \frac{n(n + 1)}{2}$. We must show $P(n + 1)$, that is, $1 + 2 + \dots + n + (n + 1) = \frac{(n + 1)(n + 2)}{2}$. The sum up to $n + 1$ is the sum up to $n$, plus the last term $n + 1$. By the induction hypothesis,
$$ 1 + 2 + \dots + n + (n + 1) = \frac{n(n + 1)}{2} + (n + 1) = \frac{n(n + 1) + 2(n + 1)}{2} = \frac{(n + 1)(n + 2)}{2}. $$
This is $P(n + 1)$. By @thm:dmn-principle, $P(n)$ is true for every $n \ge 1$.
:::

@fig:dmn-gauss-step shows the induction step in squares. A staircase of $1 + 2 + \dots + n$ squares, with one more column of $n + 1$ squares, is the staircase for $n + 1$. The formula must grow by the same column: from $\frac{n(n + 1)}{2}$ to $\frac{(n + 1)(n + 2)}{2}$ is a growth of $\frac{(n + 1)(n + 2 - n)}{2} = n + 1$.

::: figure fig:dmn-gauss-step {fig=s20-dmn-gauss-step width=0.42}
The induction step for the Gauss sum with $n = 5$. The staircase of $1 + 2 + 3 + 4 + 5 = 15$ squares is the induction hypothesis. One new column of $6$ squares, dark, makes the staircase of $1 + 2 + \dots + 6 = 21$ squares.
:::

## How to write the step

The induction step is a proof of an "if, then" statement. Write it in this order.

1. Name the statement: "Let $P(n)$ be the statement ...".
2. Prove the base case $P(1)$ by computation.
3. Write "Assume $P(n)$ for some $n \ge 1$" and copy $P(n)$ in full.
4. Write "We must show $P(n + 1)$" and copy $P(n + 1)$ in full. Put $n + 1$ in place of every $n$.
5. Start from one side of $P(n + 1)$, find $P(n)$ inside it, and use the induction hypothesis there. Then compute until you reach the other side.
6. End with "By induction, $P(n)$ is true for every $n \ge 1$."

Step 4 is the step that students skip most often. When the target is on the paper, the computation in step 5 has a direction. A two-column proof from S16 has the same plan: the given facts, the target, and the reasons between them.

::: pitfall pit:dmn-assume-target (Do not assume what you must show)
Tom writes "Assume $P(n + 1)$" in the induction step, or he starts from the equation $P(n + 1)$ and changes both sides until he gets $0 = 0$. This assumes the target. The induction step assumes $P(n)$ only, and it ends with $P(n + 1)$. Start from one side of $P(n + 1)$ and go to the other side.
:::

::: check chk:dmn-principle
1. In the principle of induction, what are the two conditions?
2. Let $P(n)$ be "$2 + 4 + \dots + 2n = n(n + 1)$". Write $P(1)$, $P(n)$ and $P(n + 1)$ in full.
3. Prove $P(n)$ of question 2 by induction.
4. A row of 1000 dominoes has a gap between domino 500 and domino 501. The first domino falls. Which dominoes fall?
:::
