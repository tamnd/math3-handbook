---
title: The boxes again
---

D1 Chapter 4 stated the principle as a fact about functions. If $f \colon A \to B$ is a function between finite sets and $\lvert A \rvert > \lvert B \rvert$, then two different elements of $A$ have the same image (@thm:pigeonhole). In the general form, $m$ objects in $n$ boxes put at least $\lceil m/n \rceil$ objects into some box (@thm:pigeonhole-general). Here the elements of $A$ are the objects, the elements of $B$ are the boxes, and $f$ says which box each object goes into.

A proof by the principle answers three questions.

1. What are the objects? They are the things that we want two of: two numbers, two subsets, two points.
2. What are the boxes? Two objects in one box must give what the problem asks for. This is the hard part.
3. Why are there more objects than boxes? This is a count, often of both sides.

## Boxes that hold pairs

The boxes need not be single values. A box can hold two values that work together, as in the next example.

::: example ex:php-sum-difference (Sum or difference)
Among any seven integers, there are two whose sum or difference is divisible by 10. The objects are the seven integers. Sort them by their remainders modulo 10 into six boxes:
$$ \{0\}, \quad \{5\}, \quad \{1, 9\}, \quad \{2, 8\}, \quad \{3, 7\}, \quad \{4, 6\} . $$
Seven integers in six boxes put two integers $a$ and $b$ into one box. If $a$ and $b$ have the same remainder, then $10$ divides $a - b$. If they have the remainders $r$ and $10 - r$, then $10$ divides $a + b$. Six integers are not enough: in $0, 1, 2, 3, 4, 5$ every sum of two lies between 1 and 9, and so does every difference.
:::

With ten boxes, one for each remainder, the argument needs eleven integers. The pairs $\{r, 10 - r\}$ do the work of two boxes each, because a sum is as good as a difference. A good set of boxes uses everything that the problem allows.

## Subsets with equal sums

The next problem was the first problem of the olympiad of 1972, and D1 Chapter 4 solved a version of it with numbers from 1 to 100 (@ex:pig-equal-sums).

::: proposition prop:php-equal-sums (IMO 1972, Problem 1)
From any set of ten distinct two-digit numbers, one can select two disjoint nonempty subsets with the same sum [@imo1972].
:::

::: proof
The objects are the $2^{10} - 1 = 1023$ nonempty subsets of the ten numbers. The box of a subset is its sum. A two-digit number is at least 10, and the ten numbers are at most $90, 91, \dots, 99$, so every sum lies between 10 and
$$ 90 + 91 + \dots + 99 = 945 . $$
That gives $945 - 10 + 1 = 936$ boxes for 1023 objects. So two different subsets $S$ and $T$ have the same sum. Remove the common elements: the sets $S \setminus T$ and $T \setminus S$ are disjoint, and their sums are equal, since we took the same numbers from both sums. If $S \setminus T$ were empty, then $S$ would be a part of $T$, and $T \setminus S$ would be a nonempty set of positive numbers with sum 0, since $S \ne T$. That is impossible, so $S \setminus T$ is not empty, and in the same way $T \setminus S$ is not empty.
:::

::: lean prop:php-equal-sums
:::

The last step matters. Two subsets with equal sums may overlap, and the problem asks for disjoint ones. Removing the common part keeps the sums equal and keeps both sets nonempty.

## The proof as a program

The proof is a search. Go through the nonempty subsets one at a time, and keep a table of the sums seen so far. Since there are at most 936 sums, a sum must repeat by the 937th subset at the latest. The program examples/D11/subsetsum codes each subset as a mask: bit $i$ of the mask is 1 when the $i$-th number is in the subset.

```go file=examples/D11/subsetsum/subsetsum.go region=equalsums
seen := map[int]uint{} // a sum, and the first subset with that sum
for mask := uint(1); mask < 1<<len(nums); mask++ {
    looked++
    s := Sum(nums, mask)
    if old, found := seen[s]; found {
        common := old & mask
        return old &^ common, mask &^ common, looked, true
    }
    seen[s] = mask
}
return 0, 0, looked, false
```

The operation `old & mask` gives the common elements, and `&^` removes them. On the numbers of @fig:php-opening, the program stops at the 32nd subset, the set $\{57\}$, because the 17th subset was $\{12, 45\}$ with the same sum 57. The proof promises a repeat within 937 subsets. The tests run the program on 5000 random sets of ten two-digit numbers, and the largest number of subsets that it needed was 144. The count of the proof is far from tight, and the bars of @fig:php-opening show why: most sums are taken several times.

## When the count fails

With nine two-digit numbers there are $2^9 - 1 = 511$ nonempty subsets. Their sums can reach $91 + 92 + \dots + 99 = 855$, so there may be more boxes than objects, and the proof says nothing. The count is not the truth, only a tool. With eight numbers, the problem fails. The numbers
$$ 55, \ 75, \ 86, \ 92, \ 95, \ 97, \ 98, \ 99 $$
have 255 nonempty subsets with 255 different sums, and the program confirms it: it looks at all 255 subsets and returns no pair. Sets with all subset sums different are rare and hard to find, and @exr:php-distinct-sums asks why the numbers of such a set cannot be too small.

The lesson for problems is to count before you prove. If the objects outnumber the boxes by a wide margin, a rougher choice of boxes may still work. If the count is close, the boxes must be chosen with care, as in the next sections.

::: check chk:php-boxes
1. Find seven integers for which the only pair in @ex:php-sum-difference comes from the box $\{5\}$.
2. In the proof of @prop:php-equal-sums, why is a sum at least 10, and why at most 945?
3. Write 17 and 32 in base 2, and check that the masks 17 and 32 stand for the subsets $\{12, 45\}$ and $\{57\}$ of the numbers of @fig:php-opening.
:::
