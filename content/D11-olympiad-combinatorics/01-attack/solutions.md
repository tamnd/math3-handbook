---
title: Solutions
---

## Check yourself

::: answer chk:atk-read
1. There are ten people. A person does not shake their own hand or the partner's hand, so at most $10 - 2 = 8$ hands are left. To shake 9 hands, a person would have to shake the partner's hand.
2. Mrs Smith shook 3 hands, by @prop:atk-handshake with $n = 3$. The answers are $0, 1, \dots, 6$. As in the proof, the 6 and the 0 are partners; after they go home, the 5 and the 1 become the 4 and the 0 of the smaller party, so they are partners too. So the partner of the 6 is the 0, and the partner of the 5 is the 1.
3. No. With one invited couple, Ann and Bob, and no rule about partners, each person can shake up to 3 hands. If Ann shakes the hands of Bob and Mr Smith, the answers of Mrs Smith, Ann and Bob are $0, 2, 1$. If instead everyone shakes everyone's hand except that Ann and Bob do not shake, and Mr Smith does not shake Bob's hand, the answers are $3, 2, 1$. Mrs Smith said 0 in the first party and 3 in the second, so the question has no single answer. The rule about partners is used in the proof, at the step "the 8 and the 0 are partners".
:::

::: answer chk:atk-small-cases
1. $16 = 2^4 + 0$ gives $J(16) = 1$; $17 = 2^4 + 1$ gives $J(17) = 3$; $31 = 2^4 + 15$ gives $J(31) = 31$; $32 = 2^5 + 0$ gives $J(32) = 1$. In a game with 16 or 32 people, each trip round the circle removes half of them and the turn comes back to person 1, who is never removed.
2. Four points give 4 sides and 2 diagonals that cross once: $1 + 6 + 1 = 8$ regions. Five points in general position give $1 + 10 + 5 = 16$, by the rule quoted in the section.
3. The divisors of $n!$ number $1, 2, 4, 8, 16$ for $n = 1, \dots, 5$, which suggests 32 for $n = 6$. But $720 = 2^4 \cdot 3^2 \cdot 5$ has $(4 + 1)(2 + 1)(1 + 1) = 30$ divisors. Another pattern that stops at the sixth entry.
:::

::: answer chk:atk-guess-to-proof
1. $J(20) = 2J(10) - 1 = 9$ and $J(21) = 2J(10) + 1 = 11$. The formula agrees: $20 = 16 + 4$ and $21 = 16 + 5$.
2. The weight 1 can be inserted in 3 positions. First, where it must go left: "1 left, 4 left, 2 right". After the 4: "4 left, 1 left, 2 right" and "4 left, 1 right, 2 right". At the end: "4 left, 2 right, 1 left" and "4 left, 2 right, 1 right". In each of them the left pan holds the 4 from the moment it is placed, and the right pan never holds more than $2 + 1 = 3$. Before the 4 is placed, only the weight 1 is on the left pan. So all five are valid.
3. Three. The weight 1 goes left. If the 2 comes next, it is the heaviest weight on the balance, so it goes left, and then the 4 goes left too: 1 way. If the 4 comes next, it goes left, and the 2 can go on either pan: 2 ways.
:::

::: answer chk:atk-change
1. You want to say the totals $1, 12, 23, \dots, 89, 100$ that leave the remainder 1 on division by 11. As long as the opponent says these totals, you cannot say one. Suppose the opponent says a total $t$ that is not of this form. The next total of this form is at most 10 more than $t$, so you can say it. From then on you play the strategy of the first player and win.
2. There are $2^5 = 32$ strings and $F_7 = 13$ strings without two 1s in a row, so $32 - 13 = 19$ strings contain the block 11. The 13 strings are 00000; the five strings with one 1; the six strings with two 1s apart: 10100, 10010, 10001, 01010, 01001, 00101; and 10101.
3. By @prop:atk-consecutive-product with $k = 4$, the product is divisible by $4! = 24$. For $5 \cdot 6 \cdot 7 \cdot 8 = 1680$ the proof writes it as $24 \binom{8}{4} = 24 \cdot 70$.
:::

::: answer chk:atk-generalize
1. Let $t(n) = \frac{7}{4} - \frac{1}{n}$. For $n = 2$, $s(2) = \frac{5}{4} = t(2)$. If $s(n) \le t(n)$, then $s(n + 1) \le \frac{7}{4} - \frac{1}{n} + \frac{1}{(n+1)^2}$, and this is at most $t(n + 1)$ because $\frac{1}{(n+1)^2} < \frac{1}{n(n+1)} = \frac{1}{n} - \frac{1}{n+1}$. So $s(n) \le \frac{7}{4} - \frac{1}{n} < \frac{7}{4}$ for $n \ge 2$, and $s(1) = 1 < \frac{7}{4}$.
2. Seven. There are $m = 3$ chords and $c = 3$ crossings, so @lem:atk-chords gives $1 + 3 + 3 = 7$.
3. $R(7) = 1 + 21 + 35 = 57$ and $R(8) = 1 + 28 + 70 = 99$.
:::

::: answer chk:atk-write
1. $A = \{1, 4, 5, 8, 9, 12\}$ and $B = \{2, 3, 6, 7, 10, 11\}$. Both sums are 39, half of $78 = 1 + \dots + 12$.
2. The claim "the left side grows faster" is the whole difficulty, and it has no proof. It must be made exact, for instance as an induction step: if the inequality holds for $n$, it holds for $n + 1$. Three checked values add nothing to that.
3. "Mrs Smith shook 4 hands. A party with these conditions exists: it is drawn in @fig:atk-handshake. In every such party Mrs Smith shook 4 hands: by @prop:atk-handshake with $n = 4$, whose proof is ..." followed by the induction. The answer comes first, then the existence, then the proof that no other number is possible.
:::

## Exercises

::: solution exr:atk-josephus-values
Write $n = 2^m + l$. For $n = 17, \dots, 24$ we have $m = 4$ and $l = 1, \dots, 8$, so $J(n) = 3, 5, 7, 9, 11, 13, 15, 17$. For $100 = 64 + 36$, $J(100) = 73$. For $1000 = 512 + 488$, $J(1000) = 977$. For 18 people the first trip removes $2, 4, \dots, 18$ and comes back to 1, who is skipped. Then $3, 7, 11, 15, 1, 9, 17, 13$ leave in this order, and 5 stays: $J(18) = 5$. For 19 people the first trip removes $2, 4, \dots, 18$, then 19 is skipped and 1 leaves. Then $5, 9, 13, 17, 3, 11, 19, 15$ leave in this order, and 7 stays: $J(19) = 7$.
:::

::: solution exr:atk-handshake-small
Mrs Smith shook $n = 3$ hands. A party that fits: the couples are $6$ and $0$, $5$ and $1$, $4$ and $2$, and Mrs Smith, marked 3, with Mr Smith. Two people shake hands when they are not partners and their marks add up to at least 7, with Mr Smith counted as 3. Then the 6 shakes with $5, 4, 3, 2, 1$ and Mr Smith, the 5 with $6, 4, 3, 2$ and Mr Smith, and the 4 with $6, 5, 3$ and Mr Smith. Mrs Smith shakes with $6, 5, 4$, the 2 with $6$ and $5$, the 1 with $6$, and the 0 with nobody. The counts are $6, 5, 4, 3, 2, 1, 0$ as marked, and Mr Smith shook 3 hands: those of the 6, the 5 and the 4.
:::

::: solution exr:atk-complement-digits
1. There are $10^4$ codes, and $9^4 = 6561$ of them have no 7. So $10000 - 6561 = 3439$ contain a 7.
2. The codes with four different digits number $10 \cdot 9 \cdot 8 \cdot 7 = 5040$, so $10000 - 5040 = 4960$ codes have two equal digits.
3. Codes with no 3: $9^4$; with no 7: $9^4$; with neither: $8^4$. The codes that miss a 3 or a 7 number $2 \cdot 6561 - 4096 = 9026$, since those with neither are counted twice. So $10000 - 9026 = 974$ codes contain both.
:::

::: solution exr:atk-bachet-small
The player who says 30 wins. From 26 every move leads to 27, 28 or 29, and from each of these the next player can say 30. Going back 4 at a time, the winner says $30, 26, 22, \dots, 6, 2$: the totals that leave the remainder 2 on division by 4. The first player wins: say 2, and answer each move of $a$ by adding $4 - a$.
:::

::: solution exr:atk-josephus-binary
1. If $n = 2^m + l$ with $0 \le l < 2^m$, the binary digits of $n$ are a 1 followed by the $m$ digits of $l$, padded with zeros in front. Moving the 1 to the end gives the digits of $l$ followed by a 1, which is $2l + 1 = J(n)$.
2. $J(n) = 2l + 1 \le 2^m + l = n$ because $l + 1 \le 2^m$, with equality exactly when $l = 2^m - 1$, that is, $n = 2^{m+1} - 1$.
3. $100 = (1100100)_2$ gives $(1001001)_2 = 73$, then $(0010011)_2 = 19$, then $(00111)_2 = 7$, and $J(7) = 7$. Each step keeps the number of 1s among the digits and does not increase the number. It loses digits when zeros come to the front, and it stops when there is nothing to lose, which happens only when every digit is 1. So it stops at $2^k - 1$, where $k$ is the number of 1s in the binary digits of $n$.
:::

::: solution exr:atk-balance-orders
1. By @lem:atk-heaviest the placement is valid exactly when, at each step, the heaviest weight on the balance is on the left. A record is the heaviest weight on the balance when it is placed, so it must go left. A weight that is not a record comes after a heavier weight, which is on the left, and placing it on either pan does not change the heaviest weight. So it may go on either pan. The choices of the $n - r$ other weights are free, which gives $2^{n - r}$ placements.
2. The order $1, 2, 4$ has the records 1, 2 and 4, and 1 placement. The orders $1, 4, 2$ (records 1 and 4), $2, 1, 4$ and $2, 4, 1$ (records 2 and 4) have 2 placements each, and $4, 1, 2$ and $4, 2, 1$ (record 4 only) have 4 each. The sum is $1 + 2 + 2 + 2 + 4 + 4 = 15$.
:::

::: solution exr:atk-consecutive-square
1. $n(n + 3) = n^2 + 3n$ and $(n + 1)(n + 2) = n^2 + 3n + 2$. With $x = n^2 + 3n + 1$ the product is $(x - 1)(x + 1) = x^2 - 1$, so the product plus 1 is $x^2$.
2. For $n \ge 1$ the product is $x^2 - 1$ with $x = n^2 + 3n + 1 \ge 5$. It lies strictly between $(x - 1)^2 = x^2 - 2x + 1$ and $x^2$, since $2x - 1 > 1$. There is no square strictly between two neighbouring squares, so the product is not a square.
:::

::: solution exr:atk-bachet-general
Work backwards as in @ex:atk-bachet. The player who says $N$ wins; from $N - k - 1$ every move leads to a total from $N - k$ to $N - 1$, from which the next player says $N$. Going back $k + 1$ at a time, the totals to say are those congruent to $N$ modulo $k + 1$. Answering a move of $a$ by $k + 1 - a$, which is again from 1 to $k$, a player who has said such a total can say the next one.

If $k + 1$ does not divide $N$, let $r$ be the remainder of $N$ on division by $k + 1$, so $1 \le r \le k$. The first player says $r$ and keeps to the totals congruent to $N$, and wins. If $k + 1$ divides $N$, the marked totals are $0, k + 1, 2(k + 1), \dots, N$. The total 0 is already said, so the second player can follow the same strategy and win. The first player can never say a marked total, since they are $k + 1$ apart and a move adds at most $k$.
:::

::: solution exr:atk-induction-gap
1. The step $2n^2 > (n + 1)^2$ has no reason. It is equivalent to $n^2 > 2n + 1$, that is, $(n - 1)^2 > 2$, which holds for $n \ge 3$ and fails for $n = 1, 2$.
2. $2^3 = 8 < 9 = 3^2$ and $2^4 = 16 = 4^2$, so the claim fails for $n = 3$ and $n = 4$. Started at $n = 1$, where $2 > 1$ holds, the same text would conclude $2^n > n^2$ for all $n \ge 1$, which is false. The text does not use $n \ge 5$ anywhere in the step, and that is the sign of the gap.
3. **Claim.** $2^n > n^2$ for all integers $n \ge 5$. **Proof.** By induction on $n$. For $n = 5$, $32 > 25$. Let $n \ge 5$ and assume $2^n > n^2$. Then $2^{n+1} > 2n^2 = n^2 + n^2 \ge n^2 + 5n > n^2 + 2n + 1 = (n + 1)^2$, where $n^2 \ge 5n$ uses $n \ge 5$, and $5n > 2n + 1$ uses $n \ge 1$.
:::

::: solution exr:atk-strengthen-product
1. Suppose $P_n \le \frac{1}{\sqrt{3n}}$. Then $P_{n+1} = P_n \frac{2n + 1}{2n + 2} \le \frac{2n + 1}{(2n + 2)\sqrt{3n}}$, and the step needs this to be at most $\frac{1}{\sqrt{3n + 3}}$, that is, $(2n + 1)^2 (3n + 3) \le (2n + 2)^2 \cdot 3n$. Dividing by 3, the left side is $4n^3 + 8n^2 + 5n + 1$ and the right side is $4n^3 + 8n^2 + 4n$. The left side is larger by $n + 1$, so the step fails for every $n$.
2. For $n = 1$, $P_1 = \frac12 = \frac{1}{\sqrt4}$. If $P_n \le \frac{1}{\sqrt{3n + 1}}$, then $P_{n+1} \le \frac{2n + 1}{(2n + 2)\sqrt{3n + 1}}$, and this is at most $\frac{1}{\sqrt{3n + 4}}$ when $(2n + 1)^2 (3n + 4) \le (2n + 2)^2 (3n + 1)$. The left side is $12n^3 + 28n^2 + 19n + 4$ and the right side $12n^3 + 28n^2 + 20n + 4$, so the inequality holds, with room $n$. Finally $\frac{1}{\sqrt{3n + 1}} < \frac{1}{\sqrt{3n}}$. As in Section 5, the stronger statement gives the induction a stronger hypothesis to work with.
:::

::: solution exr:atk-greedy-split
Let $d$ be the sum of $A$ less the sum of $B$. Suppose $d = 0$ before the numbers $a + 3, a + 2, a + 1, a$, where $a \ge 1$. The sums are equal, so $a + 3$ goes into $A$ and $d = a + 3 > 0$. Then $a + 2$ goes into $B$ and $d = 1 > 0$. Then $a + 1$ goes into $B$ and $d = -a < 0$. Then $a$ goes into $A$ and $d = 0$. So after each block of four numbers the sums are equal again.

If $n = 4q$, the numbers from $n$ down to 1 form $q$ such blocks, with $a = n - 3, n - 7, \dots, 1$, and the sums end equal. If $n = 4q + 3$, the $q$ blocks with $a = n - 3, \dots, 4$ come first and leave $d = 0$; then 3 goes into $A$ ($d = 3$), 2 into $B$ ($d = 1$) and 1 into $B$ ($d = 0$). In both cases the sums are equal. The greedy split is the split of @prop:atk-equal-split, read from the other end.
:::

::: solution exr:atk-balance-code
Replace the weights $2^i$ by the entries of a slice `w`, and keep the rest: the recursion over the unused weights, the two pans, and the check that the right pan is not heavier. The counts are 17 for $1, 2, 3$; 15 for $1, 3, 9$; 115 for $1, 2, 3, 4$; and 105 for $1, 3, 9, 27$. The lists $1, 3, 9$ and $1, 3, 9, 27$ give $1 \cdot 3 \cdots (2n - 1)$, like the powers of 2. In these lists each weight is heavier than all lighter ones together, so the heaviest weight on the balance decides, as in @lem:atk-heaviest. @exr:atk-balance-superincreasing proves that this condition is enough.
:::

::: solution exr:atk-lean
A definition by the halving recursion needs a proof that $n / 2 < n$ for $n \ge 2$, which `omega` supplies in a `decreasing_by` clause. The induction on `m` then splits on the parity of `l`, as in the proof of @prop:atk-josephus, and rewrites `2 ^ (m + 1) + l` as twice `2 ^ m + l / 2`, or that plus 1. The values of $R(n)$ for $n \le 10$ are a finite computation, so `decide` checks them. The balance count is stated as `f n = (2 * n - 1)‼`.
:::

::: solution exr:atk-euler-regions
For $n = 1$ there are no chords and 1 region, so let $n \ge 2$. Each crossing point lies on exactly two chords, and each set of 4 of the $n$ points gives exactly one crossing, the crossing of the two diagonals of the quadrilateral they span. So $V = n + \binom{n}{4}$.

A chord with $c$ crossing points on it is cut into $c + 1$ pieces. Each crossing lies on two chords, so the crossing points on all chords add up to $2\binom{n}{4}$, and the chords give $\binom{n}{2} + 2\binom{n}{4}$ edges. The circle gives $n$ arcs. To avoid two edges with the same ends, put an extra vertex in the middle of each arc; this adds $n$ to $V$ and $n$ to $E$, and does not change $V - E$. Without the extra vertices,
$$ V - E = n + \binom{n}{4} - n - \binom{n}{2} - 2\binom{n}{4} = -\binom{n}{2} - \binom{n}{4} . $$
The graph is connected, since the arcs join all points of the circle and each crossing lies on a chord between two of them. Euler's formula gives $F = 2 - V + E = 2 + \binom{n}{2} + \binom{n}{4}$. One face is the outside of the circle, so the disc has $1 + \binom{n}{2} + \binom{n}{4}$ regions.
:::

::: solution exr:atk-josephus-three
1. With one person, that person survives. Let $n \ge 2$. Counting $1, 2, 3$ round the circle, the first person to leave is $q = (2 \bmod n) + 1$: person 3 if $n \ge 3$, and person 1 if $n = 2$. The count goes on from the person after $q$. Give the $n - 1$ people who are left the new names $1, \dots, n - 1$ in order round the circle, starting from the person after $q$. The game goes on exactly as a game with $n - 1$ people, and the new name $i$ belongs to the old person $((q + i - 1) \bmod n) + 1$. Since $q - 1 = 2 \bmod n$, this is $((i + 2) \bmod n) + 1$. The survivor of the small game has the new name $J_3(n - 1)$, so $J_3(n) = ((J_3(n - 1) + 2) \bmod n) + 1$.
2. $J_3(n) = 1, 2, 2, 1, 4, 1, 4, 7, 1, 4, 7, 10$ for $n = 1, \dots, 12$. With 7 people, the order of leaving is $3, 6, 2, 7, 5, 1$, and 4 remains.
3. If $J_3(n - 1) \le n - 3$, then $J_3(n - 1) + 2 < n$, so the remainder is $J_3(n - 1) + 2$ and $J_3(n) = J_3(n - 1) + 3$. Since $J_3(n - 1) \le n - 1$, the other cases are $J_3(n - 1) = n - 2$, which gives $J_3(n) = 1$, and $J_3(n - 1) = n - 1$, which gives $J_3(n) = 2$. So the values climb by 3 while they can and fall back to 1 or 2.
:::

::: hint exr:atk-josephus-three
After the first person leaves, rename the remaining people $1, \dots, n - 1$ starting from the person after the one who left. The new name $i$ belongs to the old person $i + 3$, counted round the circle.
:::

::: solution exr:atk-three-sets
**Answer.** The integers $n \ge 5$ with $n \equiv 0$ or $2 \pmod 3$.

**Nothing else works.** If the three sets have the same sum $s$, then $3s = n(n + 1)/2$, so 3 divides $n(n + 1)$, and $n \equiv 0$ or $2 \pmod 3$. The set that contains $n$ has sum at least $n$, so $n(n + 1)/6 \ge n$, and $n \ge 5$.

**These values work.** For $n = 5$: $\{5\}, \{1, 4\}, \{2, 3\}$. For $n = 6$: $\{1, 6\}, \{2, 5\}, \{3, 4\}$. For $n = 8$: $\{1, 3, 8\}, \{2, 4, 6\}, \{5, 7\}$, each with sum 12. For $n = 9$: $\{6, 9\}, \{7, 8\}, \{1, 2, 3, 4, 5\}$, each with sum 15. If $\{1, \dots, n\}$ splits, so does $\{1, \dots, n + 6\}$: the new numbers form the pairs $(n + 1, n + 6)$, $(n + 2, n + 5)$, $(n + 3, n + 4)$, each with the sum $2n + 7$, and we add one pair to each set. The numbers $n \ge 5$ with $n \equiv 0$ or $2 \pmod 3$ leave the remainder 5, 0, 2 or 3 on division by 6, and the smallest of each kind are 5, 6, 8 and 9. Adding 6 again and again from these reaches all of them.
:::

::: hint exr:atk-three-sets
The total $n(n + 1)/2$ must be divisible by 3, and each set must hold at least $n$. For the construction, find splits for $n = 5, 6, 8, 9$ by hand, and add six consecutive numbers at a time in three pairs with equal sums.
:::

::: solution exr:atk-balance-superincreasing
1. The proof of @lem:atk-heaviest used only that each weight is heavier than all lighter ones together. So the lemma holds for these weights too: a placement is valid exactly when the heaviest weight on the balance is always on the left. Now repeat the proof of @prop:atk-balance with $w_1$ in place of the weight 1. The weights $w_2, \dots, w_n$ again satisfy the condition, so by induction on $n$ (for all such lists at once) they can be placed in $1 \cdot 3 \cdots (2n - 3)$ ways. The weight $w_1$ can be inserted first, on the left, or after any of the other $n - 1$ steps, on either pan, which gives $2n - 1$ ways, and deleting it is the inverse map. So the count is $1 \cdot 3 \cdots (2n - 1)$.
2. There are 17 placements. If 3 is placed first, it goes left, and then the right pan never holds more than $1 + 2 = 3$, so the other two weights go in either order on either pan: 8 placements. If 2 is first, it goes left. Then "1 left, 3 left", "1 left, 3 right" (3 against 3), "1 right, 3 left", "3 left, 1 left" and "3 left, 1 right" are valid: 5 placements. But "1 right, 3 right" is not, and no placement that starts "3 right" is. If 1 is first, it goes left. Then "2 left, 3 left", "2 left, 3 right", "3 left, 2 left" and "3 left, 2 right" are valid: 4 placements. The total is $8 + 5 + 4 = 17$, not 15. The placement "1 left, 2 left, 3 right" is valid although the heaviest weight is on the right, so @lem:atk-heaviest fails for these weights.
:::

::: hint exr:atk-balance-superincreasing
For part 1, check which facts about powers of 2 the proofs of @lem:atk-heaviest and @prop:atk-balance use. For part 2, the right pan may equal the left pan.
:::

::: solution exr:atk-circle-multiplicity
1. Draw the chords one at a time. When a chord is drawn, the points where it meets the chords drawn before cut it into pieces. As in the proof of @lem:atk-chords, each piece splits one region into two, since the regions are convex. If the new chord meets the old ones at $t$ different points, it has $t + 1$ pieces and adds $t + 1$ regions. So the number of regions is $1 + \sum (t + 1) = 1 + m + \sum t$, where the sum runs over the chords. Now count $\sum t$ by the points: a point $P$ on $k_P$ chords is counted once for each of these chords except the first one drawn through it, so $k_P - 1$ times. Hence $\sum t = \sum_P (k_P - 1)$. When no three chords meet at a point, each $k_P = 2$, and the formula is @lem:atk-chords.
2. The regular hexagon has $m = 15$ chords. The three long diagonals meet at the centre, so $k_P = 3$ there. Every other pair of crossing chords meets at its own point: of the $\binom{6}{4} = 15$ crossings of pairs of chords, three are at the centre, and the other 12 are at 12 different points. So $\sum_P (k_P - 1) = 2 + 12 = 14$, and there are $1 + 15 + 14 = 30$ regions.
:::

::: hint exr:atk-circle-multiplicity
Repeat the proof of @lem:atk-chords, but count the points where the new chord meets the old ones, not the chords it crosses.
:::

::: solution exr:atk-circle-polynomial
1. By Pascal's rule, $\binom{n}{2} = \binom{n-1}{1} + \binom{n-1}{2}$ and $\binom{n}{4} = \binom{n-1}{3} + \binom{n-1}{4}$, and $1 = \binom{n-1}{0}$. Adding gives the identity.
2. $2^{n-1} = \sum_{k=0}^{n-1} \binom{n-1}{k}$. For $n \le 5$ the sum has no terms with $k > 4$, and it equals the sum in part 1. For $n \ge 6$ it has the extra positive terms $k = 5, \dots, n - 1$, so $2^{n-1} > R(n)$.
3. $R(n)$ is a polynomial in $n$ of degree 4 and takes the values $1, 2, 4, 8, 16$ by part 2. If $q$ is another polynomial of degree at most 4 with these values, then $R - q$ has degree at most 4 and the five roots $1, 2, 3, 4, 5$, so it is the zero polynomial.
:::

::: hint exr:atk-circle-polynomial
Use Pascal's rule $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$, and the binomial theorem for $2^{n-1} = (1 + 1)^{n-1}$. A nonzero polynomial of degree at most 4 has at most 4 roots.
:::

::: solution exr:atk-no-prime-polynomial
Suppose that $p(n)$ is prime for every positive integer $n$. Let $q = p(1)$, a prime. For every integer $k \ge 1$, the number $1 + kq$ is congruent to 1 modulo $q$, and so $p(1 + kq) \equiv p(1) \equiv 0 \pmod q$, since a polynomial with integer coefficients respects congruences. So $p(1 + kq)$ is a prime divisible by $q$, that is, $p(1 + kq) = q$ for all $k \ge 1$. Then the polynomial $p(x) - q$ has the infinitely many roots $1 + q, 1 + 2q, \dots$, so it is the zero polynomial, and $p$ is constant. This contradicts the assumption.
:::

::: hint exr:atk-no-prime-polynomial
Let $q = p(1)$, and look at $p(1 + kq)$ modulo $q$.
:::

::: hint exr:atk-josephus-general
The answer has the form $f(n) = \alpha A(n) + \beta B(n) + \gamma C(n)$, where $A$, $B$, $C$ do not depend on $\alpha, \beta, \gamma$. With $\beta = \gamma = 0$ the recursion gives $A(n) = 2^m$. The function $f(n) = 1$ satisfies the recursion with $\alpha = 1$, $\beta = \gamma = -1$, and $f(n) = n$ satisfies it with $\alpha = 1$, $\beta = 0$, $\gamma = 1$. This gives two equations for $B$ and $C$. Then prove the formula by induction on $m$, as in @prop:atk-josephus.
:::
