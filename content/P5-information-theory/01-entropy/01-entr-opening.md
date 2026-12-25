---
title: Twenty questions
---

Eight horses run a race. Their chances to win are
$$ \frac12 , \quad \frac14 , \quad \frac18 , \quad \frac1{16} , \quad \frac1{64} , \quad \frac1{64} , \quad \frac1{64} , \quad \frac1{64} . $$
These numbers add up to 1. Your friend knows the winner and answers yes or no. You want to find the winner with few questions.

## Two methods

**Method A.** Number the horses from 1 to 8, and ask "is the number of the winner at most 4?" The answer leaves four horses. A second question leaves two, and a third leaves one. So three questions are always enough, whatever the chances are. For eight equally likely horses this is a good method.

**Method B.** Ask about horse 1, then about horse 2, horse 3 and horse 4, until an answer is yes. If all four answers are no, one of the four outsiders has won, and two more questions find it. This is the tree of @fig:entr-questions.

Method B needs 6 questions for an outsider, twice as many as method A. But outsiders seldom win. The table shows the number of questions for each winner.

| Winner | 1 | 2 | 3 | 4 | 5 to 8, each |
| --- | --- | --- | --- | --- | --- |
| Chance | 1/2 | 1/4 | 1/8 | 1/16 | 1/64 |
| Questions | 1 | 2 | 3 | 4 | 6 |

The mean number of questions is
$$ \frac12 \cdot 1 + \frac14 \cdot 2 + \frac18 \cdot 3 + \frac1{16} \cdot 4 + 4 \cdot \frac1{64} \cdot 6 = \frac12 + \frac12 + \frac38 + \frac14 + \frac38 = 2 . $$
Over many races, method B saves one question in three.

## What is special about 2?

Look at the table again. A horse with the chance $\frac12$ takes one question, a horse with the chance $\frac14$ takes two, and a horse with the chance $\frac1{64} = 2^{-6}$ takes six. In each case a horse with the chance $p$ takes $\log(1/p)$ questions, with the logarithm to the base 2. So the mean number of questions is
$$ \sum_{x} p(x) \log \frac1{p(x)} , $$
where the sum runs over the horses. This is the formula that Shannon called the entropy. It makes sense for each list of chances, also when the numbers $\log(1/p(x))$ are not whole.

Method B has one more property. At each question, both answers are equally likely. Before the first question the favourite has the chance $\frac12$. If the answer is no, horse 2 has the chance $\frac14$ in a remaining total of $\frac12$, which is again one half. The same holds at each later question. So each answer is like the flip of a fair coin, and no answer can be guessed. This suggests that no question is wasted, but it proves nothing. Is there a method C with a mean of 1.9 questions? There is none: in @ex:entr-no-fewer we prove that the mean number of questions is at least the sum above, for each method and for each list of chances. For eight horses with equal chances the sum is $\log 8 = 3$, and method A reaches it.

Method B has a second reading, which leads to the last section of this chapter. Let a fair coin give the answers. Then the tree of questions chooses a horse, and it chooses each horse with exactly its chance in the race. The mean number of flips is 2. So the number 2 measures two things: what it costs to find out the winner, and what it costs to make a winner.

::: check chk:entr-opening
1. The four outsiders never run, and the other chances are $\frac12$, $\frac14$, $\frac18$, $\frac18$. What is the mean number of questions of the best method you can find, and what is the value of the sum?
2. How many questions does method A need on the average for the eight horses of this section, and why does it waste some?
3. You ask first "is it one of the horses 5 to 8?" Why is this a poor first question?
:::
