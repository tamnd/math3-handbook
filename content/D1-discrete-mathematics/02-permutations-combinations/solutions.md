---
title: Solutions
---

## Check yourself

::: answer chk:sel-arrangements
1. An injection from {president, secretary} to the 10 members: $10^{\underline{2}} = 10 \cdot 9 = 90$ ways.
2. $6^{\underline{3}} = 6 \cdot 5 \cdot 4 = 120$, the arrangements of 3 out of 6. Also $7!/4! = 7 \cdot 6 \cdot 5 = 210 = 7^{\underline{3}}$, the arrangements of 3 out of 7.
3. The last ascent is $1 < 4$ at place 1. The last entry larger than 1 is the 2 at place 4. The swap gives 2431, and the reversal of the tail gives 2134.
:::

::: answer chk:sel-selections
1. $\binom{8}{3} = \frac{8 \cdot 7 \cdot 6}{6} = 56$, and $\binom{8}{5} = 56$ too: the complement is a bijection from the 3-subsets to the 5-subsets of $[8]$.
2. A pizza is a 3-subset of the 9 toppings, so there are $\binom{9}{3} = 84$ pizzas.
3. $\binom{6}{3} = 20$.
:::

::: answer chk:sel-repetition
1. A 5-multiset on 4 kinds of coins: $\binom{4 + 5 - 1}{5} = \binom{8}{3} = 56$ ways.
2. By @cor:sel-positive, $\binom{6}{2} = 15$.
3. No stars for kind 1, two for kind 2, four for kind 3, none for kind 4: $\mid \star \star \mid \star \star \star \star \mid$.
:::

::: answer chk:sel-multinomial
1. LEVEL has two L, two E and one V, so $\frac{5!}{2! \, 2! \, 1!} = 30$ anagrams.
2. $\binom{6}{2, 3, 1} = \frac{720}{2 \cdot 6 \cdot 1} = 60$.
3. A placement of 9 different objects into 3 labelled boxes with 3 in each: $\binom{9}{3, 3, 3} = \frac{9!}{3! \, 3! \, 3!} = 1680$.
:::

::: answer chk:sel-circular
1. $7! = 5040$.
2. The proof needs the $n$ turns of each object to be different. For a seating this holds since a fixed person goes to $n$ different seats. For the word 0000 all turns give the same word, and for 0101 only two different words appear.
3. 000, 001, 011 and 111, so 4 necklaces. The classes have sizes 1, 3, 3 and 1.
:::

::: answer chk:sel-twelvefold
1. Different balls (letters), different boxes (mailboxes), at least one per box: $3! \, S(4, 3)$. A split of 4 letters into 3 nonempty blocks has one block of 2, so $S(4, 3) = \binom{4}{2} = 6$, and the count is 36.
2. Identical balls (coins), different boxes (people), any placement: $\binom{3 + 8 - 1}{8} = \binom{10}{2} = 45$.
3. Identical balls and boxes, at most one per box: $[4 \le 4] = 1$.
:::

## Exercises

::: solution exr:sel-club
1. $12^{\underline{3}} = 12 \cdot 11 \cdot 10 = 1320$.
2. $\binom{12}{3} = 1320 / 6 = 220$.
3. Choose the committee, then its chair: $220 \cdot 3 = 660$. Or choose the chair, then 2 of the other 11: $12 \cdot \binom{11}{2} = 12 \cdot 55 = 660$.
:::

::: solution exr:sel-seatings
1. $6! = 720$.
2. Glue Ana and Ben into one block. The 5 blocks sit in a row in $5! = 120$ ways, and the two in the block in 2 orders, for 240 ways.
3. $5! = 120$ by @prop:sel-round-table.
:::

::: solution exr:sel-anagrams
1. BANANA has one B, three A and two N: $\frac{6!}{1! \, 3! \, 2!} = 60$.
2. LETTER has one L, two E, two T and one R: $\frac{6!}{2! \, 2!} = 180$.
3. After the B come the anagrams of ANANA: $\frac{5!}{3! \, 2!} = 10$.
:::

::: solution exr:sel-poker
1. Choose the rank of the four in 13 ways and the fifth card among the other 48: $13 \cdot 48 = 624$.
2. Choose the rank of the three (13 ways) and 3 of its 4 suits ($\binom{4}{3} = 4$), then the rank of the pair (12 ways) and 2 of its suits ($\binom{4}{2} = 6$): $13 \cdot 4 \cdot 12 \cdot 6 = 3744$.
3. A full house, since $3744 > 624$. The ranks of the three and of the pair play different roles: three kings and two fives is not three fives and two kings. So we multiply by 13 and by 12 and do not use $\binom{13}{2}$.
:::

::: solution exr:sel-paths-through
1. $\binom{10}{4} = 210$ by @prop:sel-lattice-paths.
2. A path through $(3, 2)$ is a path to $(3, 2)$, with 3 steps E and 2 steps N, followed by a path from $(3, 2)$ to $(6, 4)$, with 3 steps E and 2 steps N. The product rule gives $\binom{5}{2} \binom{5}{2} = 100$.
3. $210 - 100 = 110$.
:::

::: solution exr:sel-nonneg-solutions
1. $\binom{4 + 10 - 1}{3} = \binom{13}{3} = 286$.
2. $\binom{9}{3} = 84$ by @cor:sel-positive.
3. The solutions with $x_1 \ge 3$ correspond, by $y_1 = x_1 - 3$, to the nonnegative solutions of $y_1 + x_2 + x_3 + x_4 = 7$, which number $\binom{10}{3} = 120$. So $286 - 120 = 166$ solutions have $x_1 \le 2$.
:::

::: solution exr:sel-dice
1. One face: 6 results. Two faces: choose the face that appears twice (6 ways) and the other face (5 ways), for 30 results. Three faces: $\binom{6}{3} = 20$ results. Indeed $6 + 30 + 20 = 56$.
2. A result with one face comes from 1 coloured throw. A result such as 1, 1, 2 comes from 3, one for each colour of the die that shows 2. A result with three faces comes from $3! = 6$.
3. $6 \cdot 1 + 30 \cdot 3 + 20 \cdot 6 = 6 + 90 + 120 = 216$.
:::

::: solution exr:sel-couples
Seat the four men first, turns counting as the same: $3! = 6$ ways by @prop:sel-round-table. This fixes the table, so the four gaps between the men are now different seats, and the four women fill them in $4! = 24$ ways. The answer is $6 \cdot 24 = 144$.
:::

::: solution exr:sel-chair-identity
Let $X$ be the set of pairs (committee, chair) with a committee of $k$ people out of $n$ and a chair among its members. Choose the committee first and then the chair: $\lvert X \rvert = \binom{n}{k} \cdot k$. Choose the chair first, among $n$ people, and then the other $k - 1$ members among the $n - 1$ others: $\lvert X \rvert = n \binom{n - 1}{k - 1}$. The two counts are equal.
:::

::: solution exr:sel-no-consecutive
1. 135, 136, 137, 146, 147, 157, 246, 247, 257, 357, ten subsets.
2. Since $a_{i+1} \ge a_i + 2$, we get $b_{i+1} = a_{i+1} - i \ge a_i + 2 - i = b_i + 1$, so the $b_i$ increase. Also $b_1 = a_1 \ge 1$ and $b_k = a_k - k + 1 \le n - k + 1$. So $\{b_1, \dots, b_k\}$ is a $k$-subset of $[n - k + 1]$. The inverse sends a $k$-subset $\{b_1 < \dots < b_k\}$ of $[n - k + 1]$ to $\{b_i + i - 1\}$. Its elements satisfy $a_{i+1} - a_i = b_{i+1} - b_i + 1 \ge 2$ and $a_k \le n$, so it has no two consecutive elements, and the two maps undo each other.
3. By part 2 and @thm:count-combinations, $\binom{n - k + 1}{k}$. For $n = 7$ and $k = 3$ this is $\binom{5}{3} = 10$, as in part 1.
:::

::: solution exr:sel-multiset-shift
Let $c_i = a_i + i - 1$. Since $a_{i+1} \ge a_i$, we get $c_{i+1} = a_{i+1} + i \ge a_i + i = c_i + 1$, so the $c_i$ are different and increasing. Also $1 \le c_1$ and $c_k \le n + k - 1$. So the image is a $k$-subset of $[n + k - 1]$. Conversely, for a $k$-subset $c_1 < \dots < c_k$ of $[n + k - 1]$, put $a_i = c_i - i + 1$. Then $a_{i+1} - a_i = c_{i+1} - c_i - 1 \ge 0$, $a_1 \ge 1$ and $a_k \le n$, so $a_1 \le \dots \le a_k$ is a $k$-multiset on $[n]$. The two maps undo each other, so the number of $k$-multisets is $\binom{n + k - 1}{k}$.
:::

::: solution exr:sel-multinomial-recurrence
1. Let $W$ be the set of words with $k_i$ copies of $a_i$ for each $i$. Split $W$ by the first letter. The words that begin with $a_i$ are $a_i$ followed by a word of length $n - 1$ with $k_i - 1$ copies of $a_i$ and $k_j$ copies of $a_j$ for $j \ne i$. By @thm:multinomial-count there are $\binom{n - 1}{k_1, \dots, k_i - 1, \dots, k_m}$ of them. The sum rule gives the identity.
2. If $k_i = 0$, no word begins with $a_i$, so the term for $i$ must be dropped. With the convention that a multinomial coefficient with a negative entry is 0, the identity holds for all $k_i \ge 0$ with sum $n \ge 1$.
3. Here $k = (k_1, \dots, k_m)$ is a list of exponents, and $x^k = x_1^{k_1} \cdots x_m^{k_m}$. For $n = 0$ both sides are 1. Let $n \ge 1$ and let $s = x_1 + \cdots + x_m$. By induction, $s^{n-1}$ is the sum of $\binom{n-1}{j_1, \dots, j_m} x^{j}$ over the lists $j$ with sum $n - 1$, where $x^{j} = x_1^{j_1} \cdots x_m^{j_m}$. Multiply by $s$. The term $x^k$, with $k$ a list of sum $n$, arises from $x^{j} x_i$ exactly when $j$ is $k$ with $k_i$ lowered by 1. So the coefficient of $x^k$ in $s^n$ is the sum over $i$ with $k_i \ge 1$ of $\binom{n - 1}{k_1, \dots, k_i - 1, \dots, k_m}$, which is $\binom{n}{k_1, \dots, k_m}$ by parts 1 and 2.
:::

::: solution exr:sel-rooks
1. Each row holds exactly one rook, and the rook of row $i$ stands in column $\sigma(i)$, where $\sigma$ is a permutation of $[8]$. So there are $8! = 40\,320$ ways.
2. First way: choose the $k$ rows in $\binom{n}{k}$ ways and the $k$ columns in $\binom{n}{k}$ ways, then a bijection from the chosen rows to the chosen columns in $k!$ ways. Second way: choose the $k$ rows, and then, from the top row down, an injection from the chosen rows to the $n$ columns, in $n^{\underline{k}}$ ways. The two agree, since $\binom{n}{k} k! = n^{\underline{k}}$ by @thm:count-combinations. For example, 3 rooks on a $4 \times 4$ board stand in $16 \cdot 6 = 4 \cdot 24 = 96$ ways.
:::

::: solution exr:sel-lex-rank
1. The permutations that begin with 1 or 2 take places 1 to 12. Among those that begin with 3, the tails in order are 124, 142, 214, and so on, so 3142 is at place $12 + 2 = 14$.
2. The program prints 51342.
3. Each first letter starts a block of $(n - 1)!$ consecutive permutations, since the tails are the permutations of the other $n - 1$ letters. So place $r$ lies in block $\lfloor (r - 1)/(n - 1)! \rfloor$, counted from 0. For $n = 5$ and $r = 100$: $99 = 4 \cdot 24 + 3$, so the first letter is 5, and the tail is at place $3 + 1 = 4$ in the list of permutations of $\{1, 2, 3, 4\}$. Then $3 = 0 \cdot 6 + 3$ gives 1, $3 = 1 \cdot 2 + 1$ gives the second letter 3 of $\{2, 3, 4\}$, $1 = 1 \cdot 1 + 0$ gives the second letter 4 of $\{2, 4\}$, and 2 remains. So the permutation is 51342.
:::

::: solution exr:sel-injections-lean
```lean
import Mathlib

example : Fintype.card (Fin 3 ↪ Fin 8) = 336 := by
  rw [Fintype.card_embedding_eq, Fintype.card_fin, Fintype.card_fin]
  rfl

theorem card_injections (k n : ℕ) :
    Fintype.card (Fin k ↪ Fin n) = n.descFactorial k := by
  simp [Fintype.card_embedding_eq]
```
In the first proof, the rewrites turn the goal into `Nat.descFactorial 8 3 = 336`, which Lean checks by computing.
:::

::: solution exr:sel-burnside
1. If $t_r(w) = v$, then $t_{r - r_0}(w) = t_{-r_0}(t_r(w)) = t_{-r_0}(v) = w$, since $t_{-r_0}$ undoes $t_{r_0}$. The converse runs the same way. So the turns that take $w$ to $v$ are the $r_0 + s$ with $t_s(w) = w$, and there are $\operatorname{st}(w)$ of them. The $n$ turns split by the word $t_r(w)$ that they give, which runs over the $\lvert C \rvert$ words of $C$, and each word gets $\operatorname{st}(w)$ turns. So $n = \lvert C \rvert \operatorname{st}(w)$.
2. Let $P$ be the set of pairs $(r, w)$ with $t_r(w) = w$. Counting by $r$ gives $\lvert P \rvert = \sum_r \operatorname{fix}(r)$. Counting by $w$ gives $\lvert P \rvert = \sum_w \operatorname{st}(w) = \sum_w n / \lvert C_w \rvert$, where $C_w$ is the necklace of $w$. Group the words by necklace: a necklace $C$ adds $\lvert C \rvert \cdot n / \lvert C \rvert = n$. So $\lvert P \rvert = n N$, where $N$ is the number of necklaces, and $N = \frac1n \sum_r \operatorname{fix}(r)$.
3. Let $g = \gcd(r, n)$. The condition $w_{i+r} = w_i$ for all $i$ forces $w_i = w_j$ whenever $j - i$ is a multiple of $r$ mod $n$. The multiples of $r$ mod $n$ are exactly the multiples of $g$ mod $n$, by Bézout's identity (F1 Chapter 8). So the word must be constant on each of the $g$ classes of places mod $g$, and may take any colour there. Thus $\operatorname{fix}(r) = k^g$.
4. For $n = 4$: $\frac14 (2^4 + 2^1 + 2^2 + 2^1) = \frac{24}{4} = 6$, as in @fig:necklace-rotations. For $n = 6$: $\frac16 (2^6 + 2 + 2^2 + 2^3 + 2^2 + 2) = \frac{84}{6} = 14$.
5. For $r = 0$, $\operatorname{fix}(0) = k^p$. For $1 \le r < p$, $\gcd(r, p) = 1$ and $\operatorname{fix}(r) = k$. So there are $\frac1p \bigl(k^p + (p - 1) k\bigr) = \frac{k^p - k}{p} + k$ necklaces. This number is an integer, so $p$ divides $k^p - k$. This is Fermat's little theorem, proved by counting.
:::
