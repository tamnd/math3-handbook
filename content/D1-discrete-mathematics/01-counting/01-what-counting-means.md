---
title: What it means to count
---

Count the chairs in a room. You point at one chair and say "one", at another and say "two", and you go on until each chair has had a number and no chair has had two numbers. If the last number you say is 12, the room has 12 chairs. While you counted, you built a pairing between the numbers 1 to 12 and the chairs: each number goes to one chair, and each chair gets one number. In the words of F1 Chapter 5, you built a [[bijective|bijection]] from $\{1, 2, \dots, 12\}$ to the set of chairs.

So a count is a bijection with an initial piece of the positive integers. This is the definition that the whole volume rests on.

::: definition def:finite-count (The size of a finite set)
For an integer $n \ge 0$, let $[n] = \{1, 2, \dots, n\}$, with $[0] = \varnothing$. A set $A$ is [finite]{.idx} with $n$ elements if there is a bijection $f \colon [n] \to A$. The number $n$ is the [size]{.idx} of $A$, written $\lvert A \rvert$.
:::

::: lean def:finite-count
:::

The bijection $f$ is a list of the elements of $A$ with no repeats and no gaps: $f(1)$ is the first element, $f(2)$ the second, and so on. Many lists of $A$ exist, one for each order. They all have the same length. F1 Chapter 10 proves this: there is no bijection from $[m]$ to $[n]$ when $m \ne n$. So $\lvert A \rvert$ does not depend on the order in which you count, which is what everyone expects from a count, and which this volume takes from F1.

::: example ex:cnt-range (The numbers from 15 to 40)
How many integers $k$ satisfy $15 \le k \le 40$? The map $f \colon [26] \to \{15, 16, \dots, 40\}$ with $f(i) = i + 14$ is a bijection, with the inverse $k \mapsto k - 14$. So there are 26 such integers. In general, the integers from $a$ to $b$, with $a \le b$, number $b - a + 1$.
:::

::: example ex:cnt-multiples (Multiples of 7)
How many multiples of 7 lie between 100 and 1000? The smallest is $105 = 7 \cdot 15$ and the largest is $994 = 7 \cdot 142$. The multiples are $7j$ for $j = 15, 16, \dots, 142$, and the map $j \mapsto 7j$ is a bijection from $\{15, \dots, 142\}$ to the set of multiples. By @ex:cnt-range there are $142 - 15 + 1 = 128$ of them.
:::

The second example did not count the multiples directly. It found a bijection with a set whose size was already known. That step needs a small fact, which we use many times in this volume.

::: proposition prop:cnt-same-size (A bijection keeps the size)
Let $A$ be a finite set and let $g \colon A \to B$ be a bijection. Then $B$ is finite and $\lvert B \rvert = \lvert A \rvert$.
:::

::: proof
Let $n = \lvert A \rvert$ and let $f \colon [n] \to A$ be a bijection. The composition $g \circ f \colon [n] \to B$ is a bijection, since a composition of bijections is a bijection (F1 Chapter 5). So $B$ is finite with $n$ elements.
:::

::: lean prop:cnt-same-size
:::

Not every list is a count. The word MISSISSIPPI has 11 letters, but the set of its letters is $\{\mathrm{M}, \mathrm{I}, \mathrm{S}, \mathrm{P}\}$, with 4 elements. A list with repeats is not a bijection onto its set of values, so its length says nothing direct about the size of that set. In this chapter we keep the two apart: a set has no order and no repeats, and a word, in @sec:functions-subsets-words, has both.

::: pitfall pit:cnt-fencepost (One too few)
A fence 30 metres long with a post every 3 metres has 11 posts, not 10. The posts stand at $0, 3, \dots, 30$, which is $3j$ for $j = 0, 1, \dots, 10$. The same error hides in "the integers from 15 to 40": the difference $40 - 15 = 25$ counts the gaps between them, and the integers are one more than the gaps.
:::

::: check chk:cnt-meaning
1. How many integers lie in the range $37 \le k \le 213$?
2. How many multiples of 6 lie in $[500]$?
3. Give a bijection from $[50]$ to the set of odd numbers from 1 to 99, and its inverse.
:::
