---
title: Exercises
---

::: exercise exr:atk-josephus-values {level=1}
Use @prop:atk-josephus to compute $J(n)$ for $n = 17, 18, \dots, 24$, and $J(100)$ and $J(1000)$. Check $J(18)$ and $J(19)$ by playing the game.
:::

::: exercise exr:atk-handshake-small {level=1}
The Smiths invite three couples, and the seven people other than Mr Smith give seven different answers. Use @prop:atk-handshake to find how many hands Mrs Smith shook. Then draw a party that fits the conditions, with each person marked by the number of hands shaken, as in @fig:atk-handshake. How many hands did Mr Smith shake in your party?
:::

::: exercise exr:atk-complement-digits {level=1}
A code is a string of 4 decimal digits, from 0000 to 9999.

1. How many codes contain at least one digit 7?
2. How many codes contain at least two equal digits?
3. How many codes contain both a 3 and a 7? (Count the codes with no 3, the codes with no 7, and the codes with neither.)
:::

::: exercise exr:atk-bachet-small {level=1}
Two players start from 0 and take turns adding 1, 2 or 3 to a total. The player who says 30 wins. Work backwards, as in @ex:atk-bachet, to find the totals the winner says. Which player wins, and what is the first move?
:::

::: exercise exr:atk-josephus-binary {level=2}
Write $n$ in base 2.

1. Show that $J(n)$ is found by moving the first binary digit of $n$, which is a 1, to the end. For example, $n = 10 = (1010)_2$ gives $(0101)_2 = 5$.
2. Show that $J(n) \le n$, and that $J(n) = n$ exactly when $n = 2^k - 1$ for some $k \ge 1$.
3. Start from $n = 100$ and apply $J$ again and again. Where does it stop, and why does it always stop at an integer of the form $2^k - 1$?
:::

::: exercise exr:atk-balance-orders {level=2}
In the balance problem, fix the order in which the weights $1, 2, \dots, 2^{n-1}$ are placed, and call a weight a record if it is heavier than all weights placed before it. The first weight is a record.

1. Show that if the order has $r$ records, it can be completed to exactly $2^{n - r}$ valid placements.
2. For $n = 3$, list the 6 orders with their records, and check that the counts add up to $f(3) = 15$.
:::

::: exercise exr:atk-consecutive-square {level=2}
1. Show that $n(n + 1)(n + 2)(n + 3) + 1 = (n^2 + 3n + 1)^2$ for every integer $n$. (Multiply the outer two factors and the inner two factors first.)
2. Deduce that the product of four consecutive positive integers is never a perfect square.
:::

::: exercise exr:atk-bachet-general {level=2}
Two players start from 0 and take turns adding a whole number from 1 to $k$ to a total. The player who says $N$ wins. Show that the first player can make sure of winning if and only if $k + 1$ does not divide $N$, and describe the strategy of the winner in each case.
:::

::: exercise exr:atk-induction-gap {level=2}
A student writes this proof that $2^n > n^2$ for $n \ge 5$.

"For $n = 5$: $32 > 25$. Assume $2^n > n^2$. Then $2^{n+1} = 2 \cdot 2^n > 2n^2 > (n + 1)^2$. So the claim holds for all $n$."

1. Find the step that has no reason, and give the reason, with the values of $n$ for which it holds.
2. The last sentence says "for all $n$". Show that the claim is false for $n = 3$ and $n = 4$, and explain why the same proof, started at $n = 1$, would "prove" a false statement.
3. Write a correct proof in the form of Section 6.
:::

::: exercise exr:atk-strengthen-product {level=2}
Let $P_n = \frac{1}{2} \cdot \frac{3}{4} \cdots \frac{2n - 1}{2n}$.

1. Try to prove $P_n \le \frac{1}{\sqrt{3n}}$ by induction on $n$, and show that the induction step fails.
2. Prove the stronger bound $P_n \le \frac{1}{\sqrt{3n + 1}}$ by induction, and deduce the first bound.
:::

::: exercise exr:atk-greedy-split {level=2}
Build two sets from $\{1, 2, \dots, n\}$ greedily: take the numbers in the order $n, n - 1, \dots, 1$, and put each one into the set with the smaller sum so far, or into $A$ if the sums are equal. Show that for every $n \equiv 0$ or $3 \pmod 4$ the two sums come out equal. (Look at the difference of the sums after each block of four numbers.)
:::

::: exercise exr:atk-balance-code {level=2 compute=true}
Change the program `Balance` of Section 3 so that it takes any list of weights. Count the valid placements for the weights $1, 2, 3$, for $1, 3, 9$, for $1, 2, 3, 4$ and for $1, 3, 9, 27$. Which of these lists give the count $1 \cdot 3 \cdots (2n - 1)$, and what do they have in common?
:::

::: exercise exr:atk-lean {level=2 lean=true}
In Lean 4 with Mathlib, define the survivor function by the recursion of @lem:atk-josephus-rec and state @prop:atk-josephus as `J (2 ^ m + l) = 2 * l + 1` for `l < 2 ^ m`. Prove it by induction on `m`. Then check the values $R(n) = 1 + \binom{n}{2} + \binom{n}{4}$ of @prop:atk-circle-regions for $n \le 10$ with `decide`, using `Nat.choose`, and state @prop:atk-balance with the double factorial `Nat.doubleFactorial`, written `(2 * n - 1)‼`.
:::

::: exercise exr:atk-euler-regions {level=3}
Prove @prop:atk-circle-regions again, with Euler's formula $V - E + F = 2$ for connected plane graphs (@thm:euler-formula). Take as vertices the $n$ points on the circle and the $\binom{n}{4}$ crossing points, and as edges the arcs of the circle between neighbouring points and the pieces of the chords between vertices. Count $V$ and $E$, and find $F$.
:::

::: exercise exr:atk-josephus-three {level=3}
In a new game, every third person leaves: we skip 1 and 2, remove 3, skip 4 and 5, remove 6, and so on round the circle. Let $J_3(n)$ be the survivor.

1. Show that $J_3(1) = 1$ and $J_3(n) = \big((J_3(n - 1) + 2) \bmod n\big) + 1$ for $n \ge 2$, where $a \bmod n$ is the remainder of $a$ on division by $n$.
2. Compute $J_3(n)$ for $n \le 12$, and check $J_3(7)$ by playing the game.
3. In the table, the values go up by 3 for a while and then drop. Show from the recursion that $J_3(n) = J_3(n - 1) + 3$ when $J_3(n - 1) \le n - 3$, and find $J_3(n)$ in the other cases.
:::

::: exercise exr:atk-three-sets {level=3}
Find all positive integers $n$ such that $\{1, 2, \dots, n\}$ can be split into three sets with the same sum. Write the solution in the three parts of Section 6.
:::

::: exercise exr:atk-balance-superincreasing {level=3}
1. Let $w_1 < w_2 < \dots < w_n$ be weights such that each weight is heavier than all lighter ones together: $w_k > w_1 + \dots + w_{k-1}$ for $k \ge 2$. Show that the weights can be placed in exactly $1 \cdot 3 \cdots (2n - 1)$ ways, under the rule of @ex:atk-balance-problem.
2. Count by hand the valid placements of the weights $1, 2, 3$, which do not satisfy this condition. Sort the placements by the first weight placed.
:::

::: exercise exr:atk-circle-multiplicity {level=3}
Drop the condition "no three chords through one point" from @lem:atk-chords. Let $m$ chords of a circle be drawn, and for each point $P$ inside the disc where two or more chords meet, let $k_P$ be the number of chords through $P$.

1. Show that the chords cut the disc into $1 + m + \sum_P (k_P - 1)$ regions.
2. Apply this to the regular hexagon of @fig:atk-circle-six, and confirm the count of 30.
:::

::: exercise exr:atk-circle-polynomial {level=3}
1. Show that $1 + \binom{n}{2} + \binom{n}{4} = \binom{n-1}{0} + \binom{n-1}{1} + \binom{n-1}{2} + \binom{n-1}{3} + \binom{n-1}{4}$ for $n \ge 1$.
2. Deduce that $R(n) = 2^{n-1}$ for $n \le 5$ and $R(n) < 2^{n-1}$ for $n \ge 6$.
3. Show that $R(n)$ is the only polynomial in $n$ of degree at most 4 that takes the values $1, 2, 4, 8, 16$ at $n = 1, 2, 3, 4, 5$. So among the simple rules that fit the five values, the right answer is as natural as the wrong one.
:::

::: exercise exr:atk-no-prime-polynomial {level=3}
Let $p$ be a polynomial with integer coefficients that is not constant. Show that $p(n)$ is not a prime for some positive integer $n$.
:::

::: exercise exr:atk-josephus-general {level=4 source=graham1994}
Let $f(1) = \alpha$, $f(2n) = 2f(n) + \beta$ and $f(2n + 1) = 2f(n) + \gamma$ for $n \ge 1$. Show that $f(n) = 2^m \alpha + (2^m - 1 - l) \beta + l \gamma$ for $n = 2^m + l$ with $0 \le l < 2^m$, and check that this gives @prop:atk-josephus. (Find the three functions of $n$ that multiply $\alpha$, $\beta$ and $\gamma$ by trying simple choices of $f$, such as $f(n) = 1$ and $f(n) = n$.)
:::

## Talk about it

- Pólya's four phases are drawn as a loop in @fig:atk-polya-loop. Think of the last problem that took you more than an hour, in mathematics or elsewhere, and talk with a friend about where you went round the loop, and where you skipped a phase.
- The table of $R(n)$ fooled many people, and the table of $J(n)$ did not. Discuss what, before any proof, could make you trust one pattern more than another: the number of entries, a reason behind the pattern, or a test on a new entry.
- Section 6 says that a judge reads only the page. Swap a written solution with a friend, read each other's solution as a judge would, and mark each step that has no reason.
- Teach the handshake puzzle to someone who has not seen it. Let them try for ten minutes first, and then lead them to the answer with questions only, in the order of Section 1: what is given, what form the answer takes, and what the extreme answers tell us.
- A small project: write a program that draws $n$ random points on a circle, counts the regions with `CircleRegions` from `examples/D11/smallcases`, and compares the count with $1 + \binom{n}{2} + \binom{n}{4}$. Then put the points at the corners of a regular $n$-gon, and make a table of how many regions are lost, for $n$ from 6 to 12.
