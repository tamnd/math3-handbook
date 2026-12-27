---
title: Numbers that are too long to write
---

How large can a number become if you start from $x$ and may only add and multiply? The size is large, but the number of digits stays small. This difference between size and length is the subject of the chapter.

## Lengths

In this section we count decimal digits, as on paper. Let $x$ have five digits. Then $x \cdot x$ has at most ten. The product $x \cdot x \cdot x$ has at most fifteen, and a sum of two numbers has at most one digit more than the longer one. So a term that is made from $x$ with $+$ and $\cdot$ makes $x$ longer by a constant factor, plus a constant. The constants depend on the term and not on $x$.

And $2^x$? For $x = 99999$ it has 30103 digits. For an $x$ with ten digits it can have more than three billion digits. No constant factor explains this.

::: example ex:barm-lengths (Four numbers)
From the next sections on we count *binary* digits, because machines do so. Here are both counts for three values of $x$. The number $x \mathbin{\#} x$ is new. It is $2^{n \cdot n}$, where $n$ is the number of binary digits of $x$, and @sec:barm-smash explains why we want it.

| $x$ | digits of | $x$ | $x \cdot x$ | $x \mathbin{\#} x$ | $2^x$ |
| --- | --- | --- | --- | --- | --- |
| 5 | binary | 3 | 5 | 10 | 6 |
| | decimal | 1 | 2 | 3 | 2 |
| 99 | binary | 7 | 14 | 50 | 100 |
| | decimal | 2 | 4 | 15 | 30 |
| 99999 | binary | 17 | 34 | 290 | 100000 |
| | decimal | 5 | 10 | 87 | 30103 |

For $x = 5$ the number $x \mathbin{\#} x$ is the largest of the four. For $x = 99$ this has changed.
:::

You can do long division or multiplication on numbers with 290 digits on a few sheets of paper. With 30103 digits you would give up, and for a somewhat larger $x$ a computer has to give up too.

## Can a weak theory speak of $2^x$?

Now think of a theory whose terms are made only with $+$ and $\cdot$. Can it speak of $2^x$ at all? There are two questions, and their answers differ.

The first one is about *saying*. Is there a formula that is true exactly if $y = 2^x$? Here the answer is yes, even if each quantifier must have a bound (@sec:barm-parikh). If somebody hands you both $x$ and $y$, you can check whether $y$ is the right power, and all numbers that the check needs are bounded by a term in $x$ and $y$.

The second one is about *proving*. Can the theory prove that for each $x$ there is such a $y$? If it has induction for all formulas $\exists y \, \theta$ with a bounded $\theta$, it can, as we saw in @ex:frag-witness-power. Suppose now that each formula in an induction must have a bound for each of its quantifiers. To speak of $2^x$ in an induction we need a bound for it, and we have no term that is large enough. This does not yet show that there is no proof, since another proof could get to $2^x$ by some detour. The theorem of Parikh in the next section excludes all detours at once.

## The theories of this chapter

A theory with such inductions is called a theory of **bounded arithmetic**. We shall meet a whole ladder of them. The first three are these. The last column says how long a number can be, if the theory proves that it exists for each $x$ with $n$ digits.

| Theory | Signs for | Induction | For which formulas | Length of values |
| --- | --- | --- | --- | --- |
| $\mathsf{I}\Delta_0$ | $0, S, +, \cdot$ | from $x$ to $x + 1$ | all bounded formulas | at most $c \cdot n + c$ |
| $\mathsf{S}^1_2$ | functions in polynomial time | from half of $x$ to $x$ | $\exists y \le t \; B$ | at most a polynomial in $n$ |
| $\mathsf{T}^1_2$ | functions in polynomial time | from $x$ to $x + 1$ | $\exists y \le t \; B$ | at most a polynomial in $n$ |

In the last two rows $B$ is a formula without quantifiers. $\mathsf{I}\Delta_0$ has the older idea: bound all quantifiers, and allow each induction that is left. The two other theories bound the number of quantifiers as well. They differ from each other in one thing only, the way in which the induction climbs. This is where the number of steps comes in: $\mathsf{S}^1_2$ needs $n$ steps for a number with $n$ digits, and $\mathsf{T}^1_2$ can need nearly $2^n$.

One function will come with us through the chapter besides these four numbers. It is the integer square root, the largest $y$ with $y \cdot y \le x$. Its value is short, so length is no problem. But if you try $y = 0, 1, 2, \dots$ in turn, the time is a problem. For an $x$ with 100 decimal digits you would have to try about $10^{50}$ numbers. We shall find a proof in $\mathsf{S}^1_2$ that the square root exists, and read a fast program from it.

::: check chk:barm-opening

1. The number $x$ has five decimal digits. How many digits can $(x \cdot x + x) \cdot x$ have at most?
2. Why does the first row of @ex:barm-lengths not contradict the claim that $2^x$ is longer than $x \mathbin{\#} x$ for large $x$?
3. An algorithm tries all numbers from 0 to $\sqrt{x}$. Is the number of its steps bounded by a polynomial in $x$? Is it bounded by a polynomial in the number of digits of $x$?
:::
