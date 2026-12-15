---
title: Groups of three digits
---

A long row of digits such as 245368107 is hard to read. Now look at $245\,368\,107$. The small spaces cut the row into groups of three digits.

## Ones, thousands, millions

We cut the places of a number into groups of three, from the right. Each group of three places is a **period**. Each period has a hundreds place, a tens place and a ones place, and each period has a name.

- The ones period has the ones, tens and hundreds.
- The thousands period has the thousands, ten thousands and hundred thousands.
- The millions period has the millions, ten millions and hundred millions.

@fig:s4-grp-periods shows the chart for $245\,368\,107$ with its three periods. Inside each period the places are again H, T and O: hundreds, tens and ones. The name of the period tells you what they count.

::: figure fig:s4-grp-periods {fig=s4-grp-periods width=1}
The place value chart for $245\,368\,107$. The nine places make three periods: millions, thousands and ones. In each period the places are hundreds (H), tens (T) and ones (O).
:::

So the 8 in $245\,368\,107$ is in the ones place of the thousands period. It counts 8 thousands, and it is worth 8000. The 4 is in the tens place of the millions period. It counts 4 ten millions, and it is worth $40\,000\,000$.

## Why groups of three?

Look again at @fig:s4-grp-places. Three hops to the left multiply by $10 \times 10 \times 10 = 1000$. So each period is worth 1000 of the period on its right.

::: proposition prop:grp-thousand (Each period is a thousand times the one on its right)
A one in the thousands period is 1000 ones. A one in the millions period is 1000 thousands. In the same way, every period counts things that are 1000 times as big as the things that the period on its right counts.
:::

::: proof (Why it works)
Each place is worth 10 of the place on its right. A period has three places, so to go from the ones place of one period to the ones place of the next period, you hop three places to the left, as in @fig:s4-grp-places. Each hop multiplies by 10, so three hops multiply by $10 \times 10 \times 10 = 1000$.
:::

So 1000 ones make one thousand, and 1000 thousands make one million. And 1000 millions make one billion, $1\,000\,000\,000$, a 1 with nine zeros. The billions are the next period to the left. In this book we stop at the millions.

## Cut from the right

To put spaces in a long number, start at the right end. Count three digits and put a space. Count three more and put a space. Go on until fewer than three digits are left. @fig:s4-grp-split shows the cuts for 3040500.

::: figure fig:s4-grp-split {fig=s4-grp-split width=1}
Cutting 3040500 into periods from the right. (a) Count three digits from the right: 500 is the ones period. (b) Count three more: 040 is the thousands period. (c) The digit that is left, 3, is the millions period.
:::

The left period can have one, two or three digits. All the other periods have three digits, also when some of them are zeros.

::: example ex:grp-cut (Put in the spaces)
Write 7500000, 64012 and 900800 with spaces between the periods.

*Answer.* Cut from the right each time. 7500000 has seven digits: $7\,500\,000$. 64012 has five digits: $64\,012$. 900800 has six digits: $900\,800$. The left period has one, two and three digits in turn.
:::

::: pitfall pit:grp-from-left (Do not cut from the left)
Ben cuts 3040500 from the left: 304 0500. Now the last group has four digits, and the 3 looks like 3 hundreds. Always cut from the right, because the ones place is at the right. Then every period except the left one has three digits.
:::

In many books a comma marks the periods: 3,040,500. In this book we use a small space, as many science books do.

::: check chk:grp-groups
1. Write 1250000 and 80706 with spaces between the periods.
2. In $9\,876\,543$, which digit is in the hundreds place of the thousands period?
3. How many thousands make one million?
:::
