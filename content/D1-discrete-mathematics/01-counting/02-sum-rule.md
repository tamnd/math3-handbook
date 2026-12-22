---
title: The sum rule
---

A cafe sells 4 hot drinks and 3 cold drinks, and you order one drink. You have $4 + 3 = 7$ choices, because each drink is either hot or cold, and no drink is both. If the cafe counted iced coffee as a hot drink and also as a cold one, the sum 7 would count it twice. The rule "add the counts of the parts" needs parts with no common element.

@fig:sum-rule shows why the rule holds. Number the hot drinks 1 to 4. Then number the cold drinks 5 to 7, by adding 4 to their own numbers. Together the two lists number the whole menu with 1 to 7, with no number used twice.

::: figure fig:sum-rule {fig=d1-sum-rule width=0.8}
The sum rule. (a) Two disjoint sets $A$ and $B$ with 4 and 3 elements. (b) A count of $A$ by 1 to 4, followed by a count of $B$ shifted by 4, is a count of $A \cup B$ by 1 to 7.
:::

::: theorem thm:sum-rule (The sum rule)
Let $A$ and $B$ be disjoint finite sets. Then $A \cup B$ is finite and
$$ \lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert . $$
More generally, if $A_1, \dots, A_k$ are finite sets and $A_i \cap A_j = \varnothing$ for all $i \ne j$, then $\lvert A_1 \cup \dots \cup A_k \rvert = \lvert A_1 \rvert + \dots + \lvert A_k \rvert$.
:::

::: proof
Let $m = \lvert A \rvert$ and $n = \lvert B \rvert$, with bijections $f \colon [m] \to A$ and $g \colon [n] \to B$. Define $h \colon [m + n] \to A \cup B$ by $h(i) = f(i)$ for $i \le m$ and $h(i) = g(i - m)$ for $i > m$. This is the count of @fig:sum-rule.

The map $h$ is surjective. An element of $A$ is $f(i)$ for some $i \le m$, so it is $h(i)$. An element of $B$ is $g(j)$ for some $j \le n$, so it is $h(m + j)$.

The map $h$ is injective. Let $h(i) = h(i')$. If $i$ and $i'$ are both at most $m$, then $f(i) = f(i')$, and $i = i'$ since $f$ is injective. If both are larger than $m$, then $g(i - m) = g(i' - m)$ and again $i = i'$. If $i \le m < i'$, then $h(i)$ lies in $A$ and $h(i')$ lies in $B$, so they differ because $A \cap B = \varnothing$. This case cannot happen.

So $h$ is a bijection and $\lvert A \cup B \rvert = m + n$. For $k$ sets we use induction on $k$. The case $k = 1$ has nothing to prove. For $k \ge 2$, the set $A_1 \cup \dots \cup A_{k-1}$ is disjoint from $A_k$, because $A_k$ is disjoint from each $A_i$ with $i < k$. The case of two sets and the case $k - 1$ give $\lvert A_1 \cup \dots \cup A_k \rvert = (\lvert A_1 \rvert + \dots + \lvert A_{k-1} \rvert) + \lvert A_k \rvert$.
:::

::: lean thm:sum-rule
:::

The theorem is the **sum rule**. In practice it says: to count a set, split it into cases that do not overlap and that leave nothing out, count each case, and add.

::: example ex:cnt-grid-squares (Squares in a grid)
How many squares of any size can you find in a $3 \times 3$ grid of unit squares? Split the squares by their side. There are 9 squares of side 1. A square of side 2 has its lower left corner at one of 4 grid points, and there is 1 square of side 3. No square has two sides, so the cases are disjoint, and the sum rule gives $9 + 4 + 1 = 14$ squares.
:::

::: example ex:cnt-repdigits (Numbers with equal digits)
How many positive integers below 1000 have all their digits equal? Split them by the number of digits. With one digit there are 9 of them, $1, \dots, 9$. With two digits, the number is $11d$ for a digit $d$ from 1 to 9, so again 9. With three digits it is $111d$, and 9 more. The total is $27$.
:::

A set and a subset of it give a second form of the rule. If $B \subseteq A$, then $A$ is the disjoint union of $B$ and $A \setminus B$.

::: corollary cor:cnt-complement (The rule of the complement)
Let $A$ be a finite set and $B \subseteq A$. Then $\lvert A \setminus B \rvert = \lvert A \rvert - \lvert B \rvert$.
:::

::: proof
The sets $B$ and $A \setminus B$ are disjoint and their union is $A$. By @thm:sum-rule, $\lvert A \rvert = \lvert B \rvert + \lvert A \setminus B \rvert$.
:::

::: lean cor:cnt-complement
:::

The complement helps when the objects you want are many and the others are few. Of the integers in $[100]$, the multiples of 5 are $5, 10, \dots, 100$, which is 20 numbers, so $100 - 20 = 80$ integers in $[100]$ are not multiples of 5. The next section uses the complement for numbers that contain a given digit.

::: pitfall pit:cnt-overlap (Cases that overlap)
In a class, 12 students learn French and 9 learn Spanish. The class need not have 21 students who learn a language: a student who learns both is in both counts. The sum rule needs disjoint cases. Chapter 5 gives the rule for sets that overlap, $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$, and its form for many sets.
:::

::: pitfall pit:cnt-missing-case (A case left out)
"Squares in a grid" also contains the tilted squares whose corners are grid points. In a $3 \times 3$ grid there are 6 of them, so the count of all squares with corners on the grid is 20, not 14. Before you add, say in words what the cases are, and check that each object falls in exactly one of them.
:::

::: check chk:cnt-sum
1. A shelf holds 5 novels, 7 books of poems and 3 atlases. In how many ways can you take one book?
2. How many squares with sides along the grid lines does a $4 \times 4$ grid of unit squares have?
3. How many integers in $[60]$ are not multiples of 4?
:::
