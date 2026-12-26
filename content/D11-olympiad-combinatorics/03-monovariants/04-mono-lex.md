---
title: Lexicographic order
---

Some processes stop for a reason that no single number captures. Here is an example. A bag holds balls, and each ball carries a label from 1 to 3. A move takes one ball out of the bag and puts in any finite number of new balls, each with a smaller label than the ball taken out. A ball with label 1 can only be removed, with nothing put in. Must the process stop?

The number of balls is no monovariant, since one ball with label 3 can be replaced by a million balls with label 2. The sum of the labels fails for the same reason. Still, the process stops. Count the balls with label 3. No move raises this count, and a move that takes out a ball with label 3 lowers it. While the count stays the same, the moves take out balls with labels 2 and 1, and then the count of balls with label 2 does not rise. The right monovariant is the list of the three counts, read from the top label down.

## Comparing lists

::: definition def:mono-lex (Lexicographic order)
Let $a = (a_1, \dots, a_k)$ and $b = (b_1, \dots, b_k)$ be lists of $k$ natural numbers, and let $a \ne b$. Let $i$ be the first place where they differ. Then $a < b$ in the lexicographic order if $a_i < b_i$.
:::

::: lean def:mono-lex
:::

This is the order of a dictionary, for words of the same length: the first letter decides, and later letters matter only when the earlier ones agree. So $(2, 9, 9) < (3, 0, 0)$ and $(3, 0, 5) < (3, 1, 0)$. Any two different lists are comparable, and the order is a [[total-order|total order]] on $\mathbb{N}^k$.

In the bag, write $c_j$ for the number of balls with label $j$, and take the list $(c_3, c_2, c_1)$. A move takes out a ball with label $j$, so $c_j$ falls by 1, and it changes only the counts $c_i$ with $i < j$, which come later in the list. The first place where the lists differ is the place of $c_j$, and there the new list is smaller. So the list falls strictly in the lexicographic order at every move.

A falling list of natural numbers is not like a falling natural number. From $(1, 0)$ one move can reach $(0, 1000)$, and from there 1000 more moves are possible. The second entry may jump up as far as it likes when the first entry falls. @fig:mono-lex draws such a chain in the grid of pairs. Does every falling chain still stop?

::: figure fig:mono-lex {fig=d11-mono-lex}
A falling chain of pairs in the lexicographic order: $(3, 2)$, $(3, 0)$, $(2, 7)$, $(2, 1)$, $(1, 8)$, $(1, 3)$, $(0, 5)$, $(0, 0)$. Inside a column the chain goes down. When it moves to the next column on the left, it may jump to any height.
:::

## No infinite falling chain

::: theorem thm:mono-lex-wellfounded (The lexicographic order has no infinite falling chain)
For every $k \ge 1$, there is no infinite sequence $t_1 > t_2 > t_3 > \cdots$ of lists in $\mathbb{N}^k$, in the lexicographic order.
:::

::: proof
We use [[proof-by-induction|induction]] on $k$. For $k = 1$ the lists are natural numbers, and the claim is @thm:mono-stops, by the [[well-ordering-principle|well-ordering principle]].

Let $k \ge 1$, assume the claim for lists of length $k$, and suppose that $t_1 > t_2 > \cdots$ is an infinite falling sequence in $\mathbb{N}^{k+1}$. Write $a_n$ for the first entry of $t_n$. If $a_{n+1} > a_n$ for some $n$, then $t_{n+1} > t_n$, since the first entry decides. So $a_1 \ge a_2 \ge a_3 \ge \cdots$. A sequence of natural numbers that never rises can fall only finitely often, each time by at least 1, so after some index $N$ all the $a_n$ are equal.

From $N$ on, the lists $t_N > t_{N+1} > \cdots$ agree in their first entry. Two such lists compare as their last $k$ entries compare. So the last $k$ entries form an infinite falling sequence in $\mathbb{N}^k$. This contradicts the claim for $k$, and so the claim holds for $k + 1$.
:::

::: lean thm:mono-lex-wellfounded
:::

With this theorem, the first half of the proof of @thm:mono-stops works for lists. If a move always lowers a list of natural numbers in the lexicographic order, every sequence of moves stops. The bag empties, whatever the moves.

The second half of @thm:mono-stops, the bound on the number of moves, does not carry over. From the bag with one ball of label 2, the first move decides the length of the run: put in $m$ balls of label 1, and the run has $m + 1$ moves. Every run stops, but no bound on the length holds for all runs from this start.

## Two warnings

The theorem needs lists of a fixed length $k$. In a dictionary, words of different lengths are also compared letter by letter, with a word coming before every longer word that begins with it. In that order the words
$$ \mathrm{b} , \ \mathrm{ab} , \ \mathrm{aab} , \ \mathrm{aaab} , \ \dots $$
fall for ever: each word comes before the word listed in front of it. For example, aab comes before ab, since the two words first differ in the second letter, where aab has an a and ab has a b. To use words of any length as a monovariant, compare them by their length first, and use the lexicographic order only for words of the same length.

The theorem also needs natural numbers, or any set with no infinite falling chain, in each place. For lists of integers the claim fails already for $k = 1$.

## Lists in other problems

A list is the right monovariant when a move makes progress on one part of the state and may make a mess of the parts that matter less. Read the parts in the order of their importance, and check that each move lowers the first part that it changes. Two common lists are the counts of objects of each kind, from the largest kind down, as in the bag, and a state written as a word, compared letter by letter. @exr:mono-lex-words uses words.

::: check chk:mono-lex
1. Put the lists $(1, 5, 2)$, $(1, 4, 9)$, $(0, 9, 9)$ and $(1, 5, 0)$ in lexicographic order.
2. Start with one ball of label 3 in the bag. Give a run of the process with exactly 5 moves, and a run with more than 100 moves.
3. A move on a pair of natural numbers $(a, b)$ either lowers $b$ by 1, or lowers $a$ by 1 and replaces $b$ by any natural number. Show that every run stops. Is there a bound on the number of moves from $(1, 0)$?
:::
