---
title: Exercises
---

::: exercise exr:sel-club {level=1}
A club has 12 members.

1. In how many ways can it choose a president, a secretary and a treasurer, three different people?
2. In how many ways can it choose a committee of 3?
3. In how many ways can it choose a committee of 3 with one of them as chair?
:::

::: exercise exr:sel-seatings {level=1}
Six friends go to the cinema.

1. In how many ways can they sit in a row of 6 seats?
2. In how many ways, if Ana and Ben must sit next to each other?
3. In how many ways can they sit at a round table, turns counting as the same?
:::

::: exercise exr:sel-anagrams {level=1}
1. How many anagrams does BANANA have?
2. How many anagrams does LETTER have?
3. How many anagrams of BANANA begin with B?
:::

::: exercise exr:sel-poker {level=2}
A poker hand is a set of 5 of the 52 cards, which have 13 ranks in 4 suits.

1. A four of a kind has 4 cards of one rank and one other card. How many hands are four of a kind?
2. A full house has 3 cards of one rank and 2 of another rank. How many hands are a full house?
3. Which of the two is more likely when all hands are equally likely?
:::

::: exercise exr:sel-paths-through {level=2}
Consider the lattice paths from $(0, 0)$ to $(6, 4)$.

1. How many are there?
2. How many pass through the point $(3, 2)$?
3. How many do not pass through $(3, 2)$?
:::

::: exercise exr:sel-nonneg-solutions {level=2}
Consider the equation $x_1 + x_2 + x_3 + x_4 = 10$.

1. How many solutions does it have in nonnegative integers?
2. How many in positive integers?
3. How many in nonnegative integers with $x_1 \le 2$? (Hint: count the solutions with $x_1 \ge 3$ and use the complement.)
:::

::: exercise exr:sel-dice {level=2}
Three plain dice give 56 results (@ex:sel-dice), and three dice of different colours give 216.

1. Sort the 56 results by the number of different faces they show: 1, 2 or 3. How many results are in each group?
2. For a result in each group, how many coloured throws give it?
3. Check that the three groups together give $216$ coloured throws.
:::

::: exercise exr:sel-couples {level=2}
Four couples sit at a round table, turns counting as the same. In how many ways can they sit so that men and women alternate? (Hint: seat the men first, then put the women into the gaps.)
:::

::: exercise exr:sel-chair-identity {level=2}
Prove that $k \binom{n}{k} = n \binom{n-1}{k-1}$ for $1 \le k \le n$ by counting the committees of $k$ people with a chair, chosen from $n$ people, in two ways.
:::

::: exercise exr:sel-no-consecutive {level=3}
A subset of $[n]$ has no two consecutive elements if it does not contain both $i$ and $i + 1$ for any $i$.

1. List the 3-subsets of $[7]$ with no two consecutive elements.
2. For a $k$-subset $\{a_1 < a_2 < \dots < a_k\}$ of $[n]$ with no two consecutive elements, put $b_i = a_i - (i - 1)$. Show that $\{b_1, \dots, b_k\}$ is a $k$-subset of $[n - k + 1]$, and that this map is a bijection.
3. Conclude that there are $\binom{n - k + 1}{k}$ such subsets.
:::

::: exercise exr:sel-multiset-shift {level=3}
Give a second proof of @thm:stars-and-bars. Write a $k$-multiset on $[n]$ as $a_1 \le a_2 \le \dots \le a_k$, and send it to $\{a_1, a_2 + 1, a_3 + 2, \dots, a_k + k - 1\}$. Show that this is a bijection from the $k$-multisets on $[n]$ to the $k$-subsets of $[n + k - 1]$.
:::

::: exercise exr:sel-multinomial-recurrence {level=3}
1. Let $k_1, \dots, k_m \ge 1$ with sum $n$. Prove by counting words by their first letter that
$$ \binom{n}{k_1, \dots, k_m} = \sum_{i = 1}^{m} \binom{n - 1}{k_1, \dots, k_i - 1, \dots, k_m} . $$
2. Explain what changes when some $k_i$ are 0.
3. Prove the multinomial theorem (@thm:sel-multinomial-theorem) by induction on $n$, writing $(x_1 + \cdots + x_m)^n = (x_1 + \cdots + x_m)^{n-1} (x_1 + \cdots + x_m)$ and using part 1.
:::

::: exercise exr:sel-rooks {level=3}
A rook attacks along its row and its column. Rooks on a board are non-attacking if no two share a row or a column.

1. In how many ways can 8 non-attacking rooks stand on an $8 \times 8$ board?
2. Show in two ways that $k$ non-attacking rooks on an $n \times n$ board can stand in $\binom{n}{k}^2 k!$ ways and in $\binom{n}{k} n^{\underline{k}}$ ways, and check that the two answers agree.
:::

::: exercise exr:sel-lex-rank {level=2 compute=true}
Use `NextPermutation` from `examples/D1/permutations` to list the permutations of $[n]$ in lexicographic order, numbered from 1.

1. Find the place of 3142 in the list for $n = 4$.
2. Find the permutation at place 100 in the list for $n = 5$.
3. Explain why the permutation at place $r$ begins with the letter $1 + \lfloor (r - 1) / (n - 1)! \rfloor$, and use this to find the answer of part 2 by hand.
:::

::: exercise exr:sel-injections-lean {level=2 lean=true}
In Lean with Mathlib, `α ↪ β` is the type of injective functions from `α` to `β`, and `Nat.descFactorial n k` is $n^{\underline{k}}$. The theorem `Fintype.card_embedding_eq` says that `Fintype.card (α ↪ β) = (Fintype.card β).descFactorial (Fintype.card α)`.

1. Prove that the number of injections from `Fin 3` to `Fin 8` is 336.
2. State @thm:count-injections for `Fin k ↪ Fin n` and prove it.
:::

::: lean exr:sel-injections-lean
:::

::: exercise exr:sel-burnside {level=4 source=burnside1897}
Fix $n \ge 1$ and $k \ge 1$, and let $X$ be the set of words of length $n$ over $k$ colours, with places numbered $0, \dots, n - 1$. For $0 \le r < n$, the turn $t_r$ sends the word $w$ to the word whose letter at place $i + r$ (mod $n$) is $w_i$. A necklace is a class of words under turns, as in Section 5. Let $\operatorname{fix}(r)$ be the number of words with $t_r(w) = w$, and $\operatorname{st}(w)$ the number of $r$ with $t_r(w) = w$.

1. Let $w$ and $v$ be words in the same necklace, and let $t_{r_0}(w) = v$. Show that $t_r(w) = v$ exactly when $t_{r - r_0}(w) = w$, with $r - r_0$ taken mod $n$. Deduce that $\operatorname{st}(w) \cdot \lvert C \rvert = n$, where $C$ is the necklace of $w$.
2. Count the pairs $(r, w)$ with $t_r(w) = w$ in two ways, and prove Burnside's lemma: the number of necklaces is
$$ \frac{1}{n} \sum_{r = 0}^{n - 1} \operatorname{fix}(r) . $$
3. Show that $\operatorname{fix}(r) = k^{\gcd(r, n)}$, with $\gcd(0, n) = n$. (Hint: $t_r(w) = w$ means $w_i = w_{i + r}$ for all $i$, mod $n$; the places $i$ and $j$ are then forced to hold the same letter exactly when $i \equiv j$ mod $\gcd(r, n)$.)
4. Count the necklaces with 4 beads and with 6 beads in 2 colours, and compare with @fig:necklace-rotations.
5. Let $p$ be a prime. Show that there are $(k^p - k)/p + k$ necklaces with $p$ beads in $k$ colours, and deduce that $p$ divides $k^p - k$.
:::

## Talk about it

- Explain to a friend the difference between $26^3$ and $26 \cdot 25 \cdot 24$, with a lock code and a podium as the examples.
- The proof of @thm:count-combinations divides by $k!$, and the dice of Section 3 show that division can fail. Discuss what the two cases have in common and where they differ.
- Pick a cell of @fig:twelvefold-way and invent a problem from daily life that lands in it. Ask a partner to find the cell.
- Is the formula $\binom{n}{k} = n! / (k! \, (n-k)!)$ or the rule of Pascal a better definition of $\binom{n}{k}$? Discuss what each makes easy.
- Discuss why a program that lists all permutations is useful even when a formula gives their number.
