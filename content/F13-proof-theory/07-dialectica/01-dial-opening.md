---
title: The program in a proof
---

Take any function $f$ from numbers to numbers, and look at its values $f(0), f(1), f(2), \dots$ one after the other. They cannot go down forever. So somewhere there is a place where the next value is not smaller:
$$ \text{for each } f \colon \mathbb{N} \to \mathbb{N} \text{ there is an } i \text{ with } f(i) \le f(i + 1) . $$ {#eq:dial-no-descent}
Here are two proofs of this statement. Both are correct and both are short. Only one of them tells you where to look.

## Two proofs

*First proof.* The set of values of $f$ is not empty, so it has a smallest member $m$. Take a place $i$ with $f(i) = m$. The number $f(i + 1)$ is a value too, and so $f(i) = m \le f(i + 1)$.

*Second proof.* Look at $i = 0, 1, 2, \dots$ in turn, and stop at the first $i$ with $f(i) \le f(i + 1)$. As long as we do not stop, the value falls by at least 1 in each step. After $j$ steps it is at most $f(0) - j$. A value is never below 0, so we stop at one of the places $0, 1, \dots, f(0)$.

::: example ex:dial-two-proofs (The values 5, 3, 2, 2)
Let $f$ begin with the values $5, 3, 2, 2$. The second proof compares $5 \le 3$, then $3 \le 2$, then $2 \le 2$. The last comparison is true, so it stops with $i = 2$ after three comparisons. It knew before the start that six comparisons are enough, since $f(0) = 5$.

What does the first proof say? If all later values are 2 or more, then the smallest value is 2, and $i = 2$ is a possible answer. But four values do not show this. Suppose that $f(1000) = 0$ and that $f(n) = 2$ for all other $n \ge 2$. Then the smallest value is 0, and the only place that the first proof gives is $i = 1000$. To find it, you must look at a thousand values, and even then you cannot be sure that no later value is smaller.
:::

::: figure fig:dial-opening {fig=f13-dial-opening width=0.95}
A function with the values 5, 3, 2, 2 at the start and the value 0 much later. The second proof walks from the left and stops at $i = 2$. The first proof points to the place of the smallest value, which can be as far away as you like.
:::

The trouble with the first proof is not that the search takes long. There is no program for it at all.

::: proposition prop:dial-no-minimum (No program finds the smallest value) {lean="none: planned in math3-lean on Nat.Partrec.Code"}
There is no program that takes a program for a total function $f \colon \mathbb{N} \to \mathbb{N}$ and gives a place where $f$ has its smallest value.
:::

::: proof
For a program $e$ let $f_e(s) = 0$ if $e$ has halted on the input $e$ after at most $s$ steps, and $f_e(s) = 1$ if not. A program for $f_e$ can be computed from $e$. If $i$ is a place where $f_e$ has its smallest value, then $e$ halts on $e$ if and only if $f_e(i) = 0$. So a program that finds $i$ would decide the halting problem, and @thm:halt-halting says that this is impossible.
:::

## What is lost and what is kept

So the first proof makes use of something that no machine can find. But look at what it does with it. It takes a place $i$ with $f(i) \le f(k)$ for all $k$, and then uses this for one single $k$, the number $i + 1$. For this use we do not need a true place of the smallest value. We need a place that is good enough for the question that will be asked. If the question is a function $K$, which looks at $i$ and answers with a number $k = K(i)$, then we need only
$$ \text{for each } K \text{ there is an } i \text{ with } f(i) \le f(K(i)) . $$ {#eq:dial-weak-minimum}
Such an $i$ can be found. Begin with $i = 0$. If $f(K(i)) < f(i)$, go from $i$ to $K(i)$, and repeat. The value falls each time, so after at most $f(0)$ moves we stop at an $i$ that passes the test. For $K(i) = i + 1$ this is the program of the second proof.

This is the pattern of the chapter. A proof from the classical textbook uses an object that no program finds. We replace "there is an $i$ that is good for all $k$" by "for each way $K$ to ask, there is an $i$ that is good for the question of $K$". Then a program appears. In @sec:dial-computing a machine does this step by step, for the first proof as it is written above. The program that it finds is the walk that you have seen.

Can this work for each proof in Peano arithmetic? The answer is yes, and it needs two ideas.

- *Evidence.* Section 3.3 of F7 explained the reading of Brouwer, Heyting and Kolmogorov (@sec:cuho-bhk). Evidence for "for all $x$ there is a $y$" is a method that turns each $x$ into a $y$. Evidence for $A \rightarrow B$ is a method that turns evidence for $A$ into evidence for $B$. In this chapter the word "method" gets an exact meaning, three times. A method is first a program (@sec:dial-realizability), then a term of System T (@sec:dial-modified), and then a term together with a second term that produces counterexamples (@sec:dial-interpretation).
- *Translation.* Classical proofs, such as proofs by contradiction, do not give evidence in this sense. So we first translate them into intuitionistic proofs (@sec:dial-heyting). For sentences "for all $x$ there is a $y$ such that $P(x, y)$", where a program can check $P$, nothing is lost on the way (@sec:dial-friedman).

::: check chk:dial-opening
1. Let $f(n)$ be the number $(n - 4)^2$ for $n \le 4$ and $0$ for $n > 4$. Which $i$ does the second proof find? Which $i$ can come out of the first proof?
2. Run the walk for @eq:dial-weak-minimum with $K(i) = 2i + 1$ and the values $f = 7, 6, 9, 4, 8, 8, 8, 4, 4, \dots$
3. Why does the program $f_e$ in the proof of @prop:dial-no-minimum always halt, also when $e$ does not halt on $e$?
:::
